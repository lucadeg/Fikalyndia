import { DatabaseSync } from 'node:sqlite';
import { createHash } from 'node:crypto';
import { salesApi, CommercialError } from './commercial.mjs';

const UUID=/^[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}$/i;
const REF=/^[a-f0-9]{64}$/;
const fail=code=>{throw new CommercialError(code);};
const id=x=>{if(typeof x!=='string'||!UUID.test(x))fail('invalid_id');return x;};
const ref=x=>{if(typeof x!=='string'||!REF.test(x))fail('invalid_reference');return x;};
const date=x=>{if(typeof x!=='string'||!Number.isFinite(Date.parse(x)))fail('invalid_date');return new Date(x).toISOString();};
const money=x=>{if(typeof x!=='number'||!Number.isFinite(x)||x<0||x>100000000||Math.abs(x*100-Math.round(x*100))>1e-5)fail('invalid_money');return Math.round(x*100);};
const digest=x=>createHash('sha256').update(JSON.stringify(x)).digest('hex');
const keys=(x,allowed)=>{if(!x||typeof x!=='object'||Array.isArray(x)||Object.keys(x).some(k=>!allowed.includes(k)))fail('invalid_input');};
const label=x=>{if(typeof x!=='string'||!/^[a-zA-Z0-9][a-zA-Z0-9 ._:/-]{0,119}$/.test(x))fail('invalid_evidence');return x;};
const kinds=['invoices','payments','shipments','returns'];

export function fulfillmentConfig(env,cfg,write=false){
  if(env.FIKA_FULFILLMENT_ENABLED!=='true'||!cfg.enabled||!env.OM_SALES_READ_TOKEN)fail('fulfillment_disabled');
  const result={...cfg,token:env.OM_SALES_READ_TOKEN};
  if(write){
    if(env.FIKA_FULFILLMENT_WRITE_ENABLED!=='true'||!env.OM_FULFILLMENT_WRITE_TOKEN||
       [env.OM_SALES_READ_TOKEN,env.OM_SALES_WRITE_TOKEN,env.OM_API_TOKEN].includes(env.OM_FULFILLMENT_WRITE_TOKEN))fail('fulfillment_write_disabled');
    Object.assign(result,{token:env.OM_FULFILLMENT_WRITE_TOKEN,write:true,
      orderStatus:id(env.OM_FULFILLMENT_ORDER_STATUS_ID),paymentStatus:id(env.OM_RECEIVED_PAYMENT_STATUS_ID),
      paymentMethod:id(env.OM_EXTERNAL_PAYMENT_METHOD_ID),shipmentStatus:id(env.OM_SHIPPED_STATUS_ID),
      shippingMethod:id(env.OM_EXTERNAL_SHIPPING_METHOD_ID)});
  }
  return result;
}

export function fulfillmentLedger(path){
  const db=new DatabaseSync(path);
  db.exec(`PRAGMA journal_mode=WAL; PRAGMA synchronous=FULL; PRAGMA busy_timeout=5000;
  CREATE TABLE IF NOT EXISTS fulfillment_operations (
    operation_id TEXT PRIMARY KEY, ref TEXT NOT NULL, kind TEXT NOT NULL,
    fingerprint TEXT NOT NULL, evidence_digest TEXT NOT NULL UNIQUE,
    state TEXT NOT NULL CHECK(state IN ('pending','confirmed')),
    native_id TEXT UNIQUE, updated_at INTEGER NOT NULL
  );`);
  const link=db.prepare("SELECT * FROM commercial_links WHERE ref=? AND state='order_ready'");
  const get=db.prepare('SELECT * FROM fulfillment_operations WHERE operation_id=?');
  const reserve=db.prepare("INSERT OR IGNORE INTO fulfillment_operations VALUES (?,?,?,?,?,'pending',NULL,?)");
  const save=db.prepare("UPDATE fulfillment_operations SET state='confirmed',native_id=?,updated_at=? WHERE operation_id=? AND state='pending'");
  return {link:r=>link.get(r),get:x=>get.get(x),reserve:(op,r,k,f,e)=>reserve.run(op,r,k,f,e,Date.now()).changes===1,
    save:(op,native)=>{if(save.run(native,Date.now(),op).changes!==1)fail('ledger_conflict');},close:()=>db.close()};
}

export function fulfillmentApi(cfg,transport=fetch){
  const sales=salesApi(cfg,transport);
  async function call(path,method='GET',body,version){
    const res=await transport(cfg.base+path,{method,headers:{Authorization:'Bearer '+cfg.token,Accept:'application/json','Content-Type':'application/json',
      ...(version?{'x-om-ext-optimistic-lock-expected-updated-at':version}:{})},redirect:'error',signal:AbortSignal.timeout(10000),...(body?{body:JSON.stringify(body)}:{})});
    if(!res.ok)fail('native_request_failed');
    return {status:res.status,data:await res.json()};
  }
  async function list(kind,order){
    if(!kinds.includes(kind))fail('invalid_kind');
    const {data}=await call('/api/sales/'+kind+'?'+new URLSearchParams({orderId:id(order),page:'1',pageSize:'100'}));
    if(!Array.isArray(data?.items)||!Number.isInteger(data.total)||data.total!==data.items.length||data.total>100)fail('incomplete_native_list');
    const seen=new Set();
    for(const row of data.items){
      id(row?.id);
      if(row.order_id!==order||seen.has(row.id))fail('record_scope_mismatch');
      seen.add(row.id);
    }
    return data.items;
  }
  async function create(kind,order,body,version){
    if(!cfg.write||!['payments','shipments'].includes(kind))fail('write_disabled');
    const {data,status}=await call('/api/sales/'+kind,'POST',{...body,orderId:id(order),tenantId:cfg.tenant,organizationId:cfg.organization},date(version));
    if(status!==201)fail('invalid_native_response');
    return id(data?.id);
  }
  return {order:(link)=>sales.document('orders',link.order_id,link.ref,link.customer),list,create};
}

export function fulfillmentService(cfg,ledger,api,now=Date.now){
  function linkFor(reference){
    const link=ledger.link(ref(reference));
    if(!link)fail('order_not_linked');
    return link;
  }
  async function snapshot(reference){
    const link=linkFor(reference),before=await api.order(link);
    const records=await Promise.all(kinds.map(kind=>api.list(kind,link.order_id)));
    const after=await api.order(link);
    if(date(before.updatedAt)!==date(after.updatedAt))fail('order_changed');
    if(after.currencyCode!=='EUR')fail('currency_mismatch');
    return {orderId:link.order_id,updatedAt:date(after.updatedAt),currency:'EUR',
      grossCents:money(after.grandTotalGrossAmount),paidCents:money(after.paidTotalAmount),
      refundedCents:money(after.refundedTotalAmount),outstandingCents:money(after.outstandingAmount),
      records:Object.fromEntries(kinds.map((kind,i)=>[kind,records[i].map(r=>({id:r.id,status:typeof r.status==='string'?r.status:null}))]))};
  }
  function normalize(input){
    keys(input,['reference','operationId','kind','expectedUpdatedAt','confirm','evidence']);
    if(!cfg.write)fail('write_disabled');
    const r=ref(input.reference),op=id(input.operationId),version=date(input.expectedUpdatedAt),e=input.evidence;
    let payload,proof;
    if(input.kind==='payments'){
      if(input.confirm!=='RECORD_RECEIVED_EXTERNAL_PAYMENT')fail('confirmation_required');
      keys(e,['reference','amountCents','receivedAt']);
      const amount=e.amountCents;
      if(!Number.isSafeInteger(amount)||amount<=0||amount>10000000000)fail('invalid_money');
      const when=date(e.receivedAt);if(Date.parse(when)>now())fail('future_evidence');
      const externalReference=label(e.reference);proof=externalReference.toLowerCase();
      payload={paymentReference:externalReference,amount:amount/100,capturedAmount:amount/100,refundedAmount:0,currencyCode:'EUR',
        receivedAt:when,capturedAt:when,paymentMethodId:cfg.paymentMethod,statusEntryId:cfg.paymentStatus};
    }else if(input.kind==='shipments'){
      if(input.confirm!=='RECORD_DISPATCHED_EXTERNAL_SHIPMENT')fail('confirmation_required');
      keys(e,['carrier','tracking','shippedAt','items']);
      const carrier=label(e.carrier),tracking=label(e.tracking),when=date(e.shippedAt);
      if(Date.parse(when)>now())fail('future_evidence');
      if(!Array.isArray(e.items)||!e.items.length||e.items.length>100)fail('invalid_items');
      const seen=new Set();
      const items=e.items.map(x=>{keys(x,['orderLineId','quantity']);const line=id(x.orderLineId);
        if(seen.has(line)||!Number.isSafeInteger(x.quantity)||x.quantity<1||x.quantity>100000)fail('invalid_items');
        seen.add(line);return {orderLineId:line,quantity:x.quantity};
      }).sort((a,b)=>a.orderLineId.localeCompare(b.orderLineId));
      proof=[carrier.toLowerCase(),tracking.toLowerCase()];
      payload={carrierName:carrier,trackingNumbers:[tracking],shippedAt:when,items,currencyCode:'EUR',shippingMethodId:cfg.shippingMethod,statusEntryId:cfg.shipmentStatus};
    }else fail('invalid_kind');
    const fingerprint=digest([r,input.kind,version,payload]);
    return {r,op,version,kind:input.kind,payload,fingerprint,evidenceDigest:digest([input.kind,proof])};
  }
  function matches(n,row){
    const p=n.payload;
    if(row.metadata?.fikalyndiaOperation!==n.op||row.metadata?.fikalyndiaReceipt!==n.r||
       row.metadata?.fikalyndiaDigest!==n.fingerprint||row.status_entry_id!==p.statusEntryId||row.currency_code!=='EUR')return false;
    if(n.kind==='payments')return row.payment_reference===p.paymentReference&&row.payment_method_id===p.paymentMethodId&&
      money(row.amount)===money(p.amount)&&money(row.captured_amount)===money(p.capturedAmount)&&money(row.refunded_amount)===0&&
      date(row.received_at)===p.receivedAt&&date(row.captured_at)===p.capturedAt;
    const items=row.items??row.items_snapshot;
    if(!Array.isArray(items))return false;
    const actual=items.map(x=>({orderLineId:id(x.orderLineId),quantity:x.quantity})).sort((a,b)=>a.orderLineId.localeCompare(b.orderLineId));
    return row.carrier_name===p.carrierName&&row.shipping_method_id===p.shippingMethodId&&
      JSON.stringify(row.tracking_numbers)===JSON.stringify(p.trackingNumbers)&&date(row.shipped_at)===p.shippedAt&&
      JSON.stringify(actual)===JSON.stringify(p.items);
  }
  async function confirm(n,link,expectedId){
    const rows=await api.list(n.kind,link.order_id);
    const candidates=rows.filter(x=>x.metadata?.fikalyndiaOperation===n.op);
    if(candidates.length!==1||!matches(n,candidates[0])||(expectedId&&candidates[0].id!==expectedId))fail('native_readback_mismatch');
    // Revalidate order scope after the native mutation.
    await api.order(link);
    ledger.save(n.op,candidates[0].id);
    return {state:'confirmed',nativeId:candidates[0].id};
  }
  async function record(input,reconcile=false){
    const n=normalize(input),link=linkFor(n.r),prior=ledger.get(n.op);
    if(prior){
      if(prior.ref!==n.r||prior.kind!==n.kind||prior.fingerprint!==n.fingerprint)fail('operation_conflict');
      if(prior.state==='confirmed'){
        await api.order(link);
        const rows=await api.list(n.kind,link.order_id);
        if(rows.filter(x=>x.metadata?.fikalyndiaOperation===n.op).length!==1||
          !rows.some(x=>x.id===prior.native_id&&matches(n,x)))fail('native_readback_mismatch');
        return {state:'confirmed',nativeId:prior.native_id};
      }
      if(!reconcile)return {state:'pending',reconciliationRequired:true};
      return confirm(n,link);
    }
    if(reconcile)fail('nothing_to_reconcile');
    const order=await api.order(link);
    if(order.currencyCode!=='EUR'||order.statusEntryId!==cfg.orderStatus||date(order.updatedAt)!==n.version)fail('order_not_eligible_or_changed');
    const rows=await api.list(n.kind,link.order_id);
    if(n.kind==='payments'&&money(n.payload.amount)>money(order.outstandingAmount))fail('amount_exceeds_outstanding');
    if(rows.some(x=>x.metadata?.fikalyndiaOperation===n.op||
      (n.kind==='payments'?typeof x.payment_reference==='string'&&x.payment_reference.toLowerCase()===n.payload.paymentReference.toLowerCase():
        Array.isArray(x.tracking_numbers)&&x.tracking_numbers.some(t=>typeof t==='string'&&t.toLowerCase()===n.payload.trackingNumbers[0].toLowerCase()))))fail('duplicate_evidence');
    if(!ledger.reserve(n.op,n.r,n.kind,n.fingerprint,n.evidenceDigest))fail('operation_already_claimed');
    try{
      const native=await api.create(n.kind,link.order_id,{...n.payload,metadata:{fikalyndiaOperation:n.op,fikalyndiaReceipt:n.r,fikalyndiaDigest:n.fingerprint}},n.version);
      return await confirm(n,link,native);
    }catch{return {state:'pending',reconciliationRequired:true};}
  }
  return {snapshot,record,reconcile:input=>record(input,true)};
}
