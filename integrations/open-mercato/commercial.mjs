import { DatabaseSync } from 'node:sqlite';
import { createHash } from 'node:crypto';

const UUID=/^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$/i;
const REF=/^[a-f0-9]{64}$/;
export class CommercialError extends Error {
  constructor(code){super(code);this.code=code;}
}
const fail=code=>{throw new CommercialError(code);};
const requireId=v=>{if(typeof v!=='string'||!UUID.test(v))fail('invalid_id');return v;};
const requireRef=v=>{if(typeof v!=='string'||!REF.test(v))fail('invalid_reference');return v;};
const iso=v=>{if(typeof v!=='string'||!Number.isFinite(Date.parse(v)))fail('invalid_version');return new Date(v).toISOString();};
const checkKeys=(v,keys)=>{if(!v||typeof v!=='object'||Array.isArray(v)||Object.keys(v).some(k=>!keys.includes(k)))fail('invalid_input');};
const fingerprint=v=>createHash('sha256').update(JSON.stringify(v)).digest('hex');

export function commercialConfig(env,cfg,{operator=false}={}){
  if(env.FIKA_COMMERCIAL_ENABLED!=='true')return null;
  if(!cfg.enabled||!env.OM_SALES_READ_TOKEN)fail('commercial_not_configured');
  const draft=env.OM_QUOTE_DRAFT_STATUS_ID,accepted=env.OM_QUOTE_ACCEPTED_STATUS_ID;
  if(operator){
    requireId(draft);requireId(accepted);
    if(draft===accepted||!env.OM_SALES_WRITE_TOKEN||env.OM_SALES_WRITE_TOKEN===env.OM_SALES_READ_TOKEN)fail('operator_not_configured');
  }
  return {...cfg,token:operator?env.OM_SALES_WRITE_TOKEN:env.OM_SALES_READ_TOKEN,draft,accepted,
    allowConversion:operator&&env.FIKA_ALLOW_ORDER_CONVERSION==='true'};
}

export function commercialLedger(path){
  const db=new DatabaseSync(path);
  db.exec(`PRAGMA journal_mode=WAL; PRAGMA synchronous=FULL; PRAGMA busy_timeout=5000;
  CREATE TABLE IF NOT EXISTS commercial_links (
    ref TEXT PRIMARY KEY, customer TEXT NOT NULL, fingerprint TEXT NOT NULL,
    state TEXT NOT NULL CHECK(state IN ('quote_pending','quote_ready','order_pending','order_ready')),
    quote_id TEXT UNIQUE, order_id TEXT UNIQUE, quote_version TEXT, order_expected TEXT,
    updated_at INTEGER NOT NULL
  );`);
  const receipt=db.prepare('SELECT state,deal FROM receipts WHERE key=?');
  const get=db.prepare('SELECT * FROM commercial_links WHERE ref=?');
  const reserve=db.prepare("INSERT OR IGNORE INTO commercial_links VALUES (?,?,?,'quote_pending',NULL,NULL,NULL,NULL,?)");
  const saveQuote=db.prepare("UPDATE commercial_links SET quote_id=?,state='quote_ready',updated_at=? WHERE ref=? AND state='quote_pending'");
  const reserveOrder=db.prepare("UPDATE commercial_links SET state='order_pending',quote_version=?,order_expected=?,updated_at=? WHERE ref=? AND state='quote_ready' AND quote_id=?");
  const saveOrder=db.prepare("UPDATE commercial_links SET order_id=?,state='order_ready',updated_at=? WHERE ref=? AND state='order_pending' AND quote_id=?");
  return {receipt:ref=>receipt.get(ref),get:ref=>get.get(ref),
    reserve:(ref,customer,digest)=>reserve.run(ref,customer,digest,Date.now()).changes===1,
    saveQuote:(ref,id)=>{if(saveQuote.run(id,Date.now(),ref).changes!==1)fail('ledger_conflict');},
    reserveOrder:(ref,id,version,expected)=>reserveOrder.run(version,expected,Date.now(),ref,id).changes===1,
    saveOrder:(ref,quote,id)=>{if(saveOrder.run(id,Date.now(),ref,quote).changes!==1)fail('ledger_conflict');},
    close:()=>db.close()};
}

export function salesApi(cfg,transport=fetch){
  const scope={organizationId:cfg.organization,tenantId:cfg.tenant};
  async function call(path,method='GET',body,headers={}){
    const res=await transport(cfg.base+path,{method,headers:{Authorization:'Bearer '+cfg.token,Accept:'application/json','Content-Type':'application/json',...headers},redirect:'error',signal:AbortSignal.timeout(10000),...(body?{body:JSON.stringify(body)}:{})});
    if(!res.ok)fail('native_request_failed');
    return {data:await res.json(),status:res.status};
  }
  async function deal(id,ref){
    const {data}=await call('/api/customers/deals/'+requireId(id));
    const d=data?.deal;
    if(d?.id!==id||d.source!=='fikalyndia-website'||d.tenantId!==cfg.tenant||d.organizationId!==cfg.organization)fail('scope_mismatch');
    let desc;try{desc=JSON.parse(d.description);}catch{fail('receipt_mismatch');}
    if(desc?.receiptReference!==ref)fail('receipt_mismatch');
    return {linked:[...(Array.isArray(data.linkedPersonIds)?data.linkedPersonIds:[]),...(Array.isArray(data.linkedCompanyIds)?data.linkedCompanyIds:[])],description:desc};
  }
  async function document(kind,id,ref,customer){
    if(!['quotes','orders'].includes(kind))fail('invalid_kind');
    const query=new URLSearchParams({id:requireId(id),channelId:cfg.channel,pageSize:'1'});
    const {data}=await call('/api/sales/'+kind+'?'+query);
    if(!Array.isArray(data?.items)||data.items.length!==1)fail('document_not_found');
    const d=data.items[0];
    if(d.id!==id||d.organizationId!==cfg.organization||d.tenantId!==cfg.tenant||d.channelId!==cfg.channel||d.customerEntityId!==customer||d.metadata?.fikalyndiaReceipt!==ref)fail('document_scope_mismatch');
    return d;
  }
  async function product(key){
    const id=cfg.products[key];requireId(id);
    const query=new URLSearchParams({id,channelId:cfg.channel,isActive:'true',pageSize:'1'});
    const {data}=await call('/api/catalog/products?'+query);
    if(!Array.isArray(data?.items)||data.items.length!==1)fail('product_not_found');
    const p=data.items[0];
    if(p.id!==id||p.is_active!==true||!Array.isArray(p.channelIds)||!p.channelIds.includes(cfg.channel)||p.is_quote_only===true)fail('product_not_eligible');
    return id;
  }
  async function records(kind,id){
    if(!['invoices','payments','shipments'].includes(kind))fail('invalid_kind');
    // Existence only; nothing is inferred about payment settlement or delivery.
    const {data}=await call('/api/sales/'+kind+'?'+new URLSearchParams({orderId:requireId(id),pageSize:'1'}));
    if(!Array.isArray(data?.items)||data.items.length>1)fail('invalid_native_response');
    if(data.items.some(r=>(r.order_id??r.orderId)!==id))fail('order_scope_mismatch');
    return data.items.length>0;
  }
  return {deal,document,product,records,
    async quote(ref,customer,lines,quoteDigest){
      const result=await call('/api/sales/quotes','POST',{...scope,customerEntityId:customer,channelId:cfg.channel,currencyCode:'EUR',statusEntryId:requireId(cfg.draft),metadata:{fikalyndiaReceipt:ref,fikalyndiaQuoteDigest:quoteDigest},lines});
      if(result.status!==201)fail('invalid_native_response');
      return requireId(result.data?.id);
    },
    async convert(quoteId,version){
      const result=await call('/api/sales/quotes/convert','POST',{quoteId:requireId(quoteId),orderId:quoteId},{'x-om-ext-optimistic-lock-expected-updated-at':iso(version)});
      if(result.status!==200||result.data?.orderId!==quoteId)fail('invalid_native_response');
      return quoteId;
    }};
}

export function commercialService(cfg,ledger,api){
  async function source(ref,customer){
    requireRef(ref);requireId(customer);
    const row=ledger.receipt(ref);
    if(row?.state!=='received')fail('request_not_received');
    const native=await api.deal(row.deal,ref);
    if(!native.linked.includes(customer))fail('customer_not_qualified');
    return native.description;
  }
  async function createQuote(input){
    checkKeys(input,['reference','customerId','lines']);
    const ref=requireRef(input.reference),customer=requireId(input.customerId);
    if(!Array.isArray(input.lines)||!input.lines.length||input.lines.length>14)fail('invalid_lines');
    const seen=new Set(),normalized=input.lines.map(line=>{
      checkKeys(line,['key','quantity','unitPriceNet','taxRateId','quantityUnit']);
      if(typeof line.key!=='string'||!Object.hasOwn(cfg.products,line.key)||seen.has(line.key)||typeof line.quantity!=='number'||!Number.isFinite(line.quantity)||line.quantity<=0||line.quantity>100000||typeof line.unitPriceNet!=='number'||!Number.isFinite(line.unitPriceNet)||line.unitPriceNet<0||line.unitPriceNet>1000000||typeof line.quantityUnit!=='string'||!line.quantityUnit.trim()||line.quantityUnit.length>25)fail('invalid_line');
      seen.add(line.key);
      return {key:line.key,quantity:line.quantity,unitPriceNet:line.unitPriceNet,taxRateId:requireId(line.taxRateId),quantityUnit:line.quantityUnit};
    }).sort((a,b)=>a.key.localeCompare(b.key));
    const desc=await source(ref,customer);
    if(!['reservation','cultivation','contact'].includes(desc.kind))fail('invalid_request_kind');
    if(normalized.some(x=>['fermentato','birra-bottiglia','birra-lattina','amaro'].includes(x.key))&&desc.adult!==true)fail('adult_declaration_required');
    const digest=fingerprint(normalized),prior=ledger.get(ref);
    if(prior){
      if(prior.customer!==customer||prior.fingerprint!==digest)fail('quote_conflict');
      return {state:prior.state,quoteId:prior.quote_id,orderId:prior.order_id};
    }
    const lines=await Promise.all(normalized.map(async l=>({kind:'product',productId:await api.product(l.key),quantity:l.quantity,quantityUnit:l.quantityUnit,unitPriceNet:l.unitPriceNet,priceMode:'net',taxRateId:l.taxRateId,currencyCode:'EUR'})));
    if(!ledger.reserve(ref,customer,digest))fail('operation_already_claimed');
    try{
      const id=await api.quote(ref,customer,lines,digest);
      const q=await api.document('quotes',id,ref,customer);
      if(q.metadata?.fikalyndiaQuoteDigest!==digest||q.statusEntryId!==cfg.draft||q.currencyCode!=='EUR'||q.lineItemCount!==lines.length)fail('quote_readback_mismatch');
      ledger.saveQuote(ref,id);
      return {state:'quote_ready',quoteId:id};
    }catch{ return {state:'quote_pending',reconciliationRequired:true}; }
  }
  async function convertQuote(input){
    checkKeys(input,['reference','quoteId','expectedUpdatedAt','confirm']);
    const ref=requireRef(input.reference),quote=requireId(input.quoteId),version=iso(input.expectedUpdatedAt);
    if(!cfg.allowConversion||input.confirm!=='CONVERT_ACCEPTED_QUOTE')fail('conversion_disabled');
    const row=ledger.get(ref);
    if(row?.quote_id!==quote)fail('quote_not_linked');
    if(row.state==='order_ready'||row.state==='order_pending')return {state:row.state,orderId:row.order_id};
    if(row.state!=='quote_ready')fail('quote_not_ready');
    await source(ref,row.customer);
    const q=await api.document('quotes',quote,ref,row.customer);
    if(q.statusEntryId!==cfg.accepted||iso(q.updatedAt)!==version||q.currencyCode!=='EUR'||!(q.lineItemCount>0))fail('quote_not_accepted_or_changed');
    if(q.validUntil&&Date.parse(q.validUntil)<Date.now())fail('quote_expired');
    const expected=fingerprint([q.currencyCode,q.grandTotalGrossAmount,q.lineItemCount,q.metadata?.fikalyndiaQuoteDigest]);
    if(q.metadata?.fikalyndiaQuoteDigest!==row.fingerprint)fail('quote_digest_mismatch');
    if(!ledger.reserveOrder(ref,quote,version,expected))fail('operation_already_claimed');
    try{
      const order=await api.convert(quote,version);
      const o=await api.document('orders',order,ref,row.customer);
      if(fingerprint([o.currencyCode,o.grandTotalGrossAmount,o.lineItemCount,o.metadata?.fikalyndiaQuoteDigest])!==expected)fail('order_readback_mismatch');
      ledger.saveOrder(ref,quote,order);
      return {state:'order_ready',orderId:order};
    }catch{return {state:'order_pending',reconciliationRequired:true};}
  }
  async function reconcile(input){
    checkKeys(input,['reference','documentId']);
    const ref=requireRef(input.reference),id=requireId(input.documentId),row=ledger.get(ref);
    if(!row||!['quote_pending','order_pending'].includes(row.state))fail('nothing_to_reconcile');
    await source(ref,row.customer);
    if(row.state==='quote_pending'){
      const d=await api.document('quotes',id,ref,row.customer);
      if(d.metadata?.fikalyndiaQuoteDigest!==row.fingerprint||d.statusEntryId!==cfg.draft||d.currencyCode!=='EUR'||!(d.lineItemCount>0))fail('quote_readback_mismatch');
      ledger.saveQuote(ref,id);
      return {state:'quote_ready',quoteId:id};
    }
    if(id!==row.quote_id)fail('order_id_mismatch');
    const d=await api.document('orders',id,ref,row.customer);
    if(fingerprint([d.currencyCode,d.grandTotalGrossAmount,d.lineItemCount,d.metadata?.fikalyndiaQuoteDigest])!==row.order_expected)fail('order_readback_mismatch');
    ledger.saveOrder(ref,row.quote_id,id);
    return {state:'order_ready',orderId:id};
  }
  async function snapshot(ref){
    const row=ledger.get(requireRef(ref));
    if(!row)return null;
    if(row.state.endsWith('_pending'))return {stage:'commercial_reconciliation'};
    try{
      // Readback validates owner, scope, channel, customer and receipt binding on every poll.
      if(row.state==='quote_ready'){
        await api.document('quotes',row.quote_id,ref,row.customer);
        return {stage:'quote_registered'};
      }
      await api.document('orders',row.order_id,ref,row.customer);
      const records=await Promise.all(['invoices','payments','shipments'].map(async kind=>{
        try{return await api.records(kind,row.order_id)?'recorded':'not_recorded';}catch{return 'unavailable';}
      }));
      return {stage:'order_registered',invoice:records[0],payment:records[1],shipment:records[2]};
    }catch{return {stage:'commercial_unavailable'};}
  }
  return {createQuote,convertQuote,reconcile,snapshot};
}
