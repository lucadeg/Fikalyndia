import http from 'node:http';
import { createHash, createHmac } from 'node:crypto';
import { DatabaseSync } from 'node:sqlite';
import { pathToFileURL } from 'node:url';
import { commercialConfig, commercialLedger, commercialService, salesApi } from './commercial.mjs';
import { pricingConfig, publicPrice } from './pricing.mjs';

const uuid = /^[a-f0-9]{8}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{4}-[a-f0-9]{12}$/i;
const receiptPattern = /^[a-f0-9]{64}$/;
const kinds = ['contact', 'reservation', 'cultivation'];
const hash = value => createHash('sha256').update(value).digest('hex');
const digest = (key, value) => createHmac('sha256', key).update(value).digest('hex');
class Fault extends Error { constructor(status, code) { super(code); this.status = status; } }
const invalid = () => { throw new Fault(400, 'invalid_request'); };
function str(v, max, required = false) {
  if (v === undefined && !required) return '';
  if (typeof v !== 'string' || v.length > max || (required && !v.trim()) || /[\x00-\x08\x0b\x0c\x0e-\x1f]/.test(v)) invalid();
  return v.trim();
}
const productKeys = ['succo','confettura','fermentato','birra-bottiglia','birra-lattina','amaro','crema-viso','gel-corpo','balsamo','fertilizzante-liquido','ammendante','biochar','biomassa','miele'];
const cropKeys = ['zafferano','microgreens','fiori-eduli','aromatiche','pomodori-gourmet','ortaggi-baby'];
export function normalize(raw, privacyVersion) {
  if (!raw || typeof raw !== 'object' || Array.isArray(raw)) invalid();
  const allowed = ['kind','name','email','company','phone','topic','message','customer','period','notes','adult','nonbinding','privacyVersion','items','location','frequency','model','custom','customQuantity','customSpec','start','cuisine','covers','budget'];
  if (Object.keys(raw).some(k => !allowed.includes(k)) || !kinds.includes(raw.kind) || raw.privacyVersion !== privacyVersion) invalid();
  const name = str(raw.name,120,true), email = str(raw.email,200,true);
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) invalid();
  const out = {kind:raw.kind,name,email,company:str(raw.company,150,raw.kind==='cultivation'),phone:str(raw.phone,40)};
  if (raw.kind === 'contact') {
    out.topic = str(raw.topic,60,true);
    if (!['prodotti','campioni','b2b','ricerca','altro','pala'].includes(out.topic)) invalid();
    out.message = str(raw.message,3000,true);
  } else {
    if (raw.nonbinding !== true || !Array.isArray(raw.items) || raw.items.length > 14) invalid();
    const seen = new Set();
    out.items = raw.items.map(item => {
      if (!item || Object.keys(item).some(k=>!['key','quantity','variety'].includes(k))) invalid();
      const keys = raw.kind==='reservation'?productKeys:cropKeys;
      if (!keys.includes(item.key) || seen.has(item.key) || !Number.isFinite(item.quantity) || item.quantity<=0 || item.quantity>100000) invalid();
      if (raw.kind==='reservation' && !Number.isInteger(item.quantity)) invalid();
      seen.add(item.key);
      return {key:item.key,quantity:item.quantity,variety:raw.kind==='cultivation'?str(item.variety,160):''};
    }).sort((a,b)=>a.key.localeCompare(b.key));
    out.notes = str(raw.notes,2000);
    if (raw.kind==='reservation') {
      if (!out.items.length || !['privato','azienda'].includes(raw.customer)) invalid();
      if (out.items.some(x=>['fermentato','birra-bottiglia','birra-lattina','amaro'].includes(x.key)) && raw.adult!==true) invalid();
      out.customer=raw.customer; out.period=str(raw.period,20); out.adult=raw.adult===true;
    } else {
      out.location=str(raw.location,120,true); out.frequency=str(raw.frequency,100,true); out.model=str(raw.model,100,true);
      out.custom=str(raw.custom,160); out.customQuantity=str(raw.customQuantity,80); out.customSpec=str(raw.customSpec,500);
      if ((!out.items.length && !(out.custom && out.customQuantity)) || (!!out.custom!==!!out.customQuantity)) invalid();
      for (const [k,max] of [['start',20],['cuisine',200],['covers',10],['budget',20]]) out[k]=str(raw[k],max);
    }
  }
  out.privacyVersion=privacyVersion;
  return out;
}

export function configFromEnv(env) {
  const enabled=env.FIKA_ERP_ENABLED==='true';
  if (!enabled) return {enabled:false};
  const origin=new URL(env.FIKA_PUBLIC_ORIGIN), base=new URL(env.OM_BASE_URL);
  const privacy=new URL(env.FIKA_PRIVACY_URL);
  const secure = u => u.protocol==='https:' && !u.username && !u.password && !u.search && !u.hash;
  if (![origin,base,privacy].every(secure) || origin.pathname!=='/' || base.pathname!=='/' || privacy.origin!==origin.origin ||
      !uuid.test(env.OM_TENANT_ID||'') || !uuid.test(env.OM_ORGANIZATION_ID||'') || !uuid.test(env.OM_CHANNEL_ID||'') ||
      !env.OM_API_TOKEN || !env.FIKA_PRIVACY_VERSION || !env.FIKA_DB_PATH || (env.FIKA_RECEIPT_SECRET||'').length<32) throw Error('Invalid production configuration');
  const products=JSON.parse(env.FIKA_PUBLIC_PRODUCTS||'{}');
  if (Object.entries(products).some(([k,id])=>![...productKeys,...cropKeys].includes(k)||!uuid.test(id)) || Object.keys(products).length>20 || new Set(Object.values(products)).size!==Object.keys(products).length) throw Error('Invalid product allowlist');
  const cfg={enabled,origin:origin.origin,base:base.origin,privacyUrl:privacy.href,privacyVersion:env.FIKA_PRIVACY_VERSION,
    tenant:env.OM_TENANT_ID,organization:env.OM_ORGANIZATION_ID,channel:env.OM_CHANNEL_ID,token:env.OM_API_TOKEN,
    secret:env.FIKA_RECEIPT_SECRET,dbPath:env.FIKA_DB_PATH,products};
  return {...cfg,pricing:pricingConfig(env,cfg)};
}

export function openLedger(path) {
  const db=new DatabaseSync(path);
  db.exec('PRAGMA journal_mode=WAL; PRAGMA synchronous=FULL; PRAGMA busy_timeout=5000; CREATE TABLE IF NOT EXISTS receipts (key TEXT PRIMARY KEY, digest TEXT NOT NULL, state TEXT NOT NULL, deal TEXT, created_at INTEGER NOT NULL)');
  const get=db.prepare('SELECT digest,state,deal FROM receipts WHERE key=?');
  const insert=db.prepare("INSERT OR IGNORE INTO receipts VALUES (?,?,'pending',NULL,?)");
  const done=db.prepare("UPDATE receipts SET state='received',deal=? WHERE key=? AND state='pending'");
  return {get:key=>get.get(key), claim:(key,d)=>insert.run(key,d,Date.now()).changes===1,
    complete:(key,id)=>{ if(done.run(id,key).changes!==1) throw Error('Receipt state conflict'); }, close:()=>db.close()};
}

export function mercato(cfg, transport=fetch) {
  async function call(path,method='GET',body) {
    const response=await transport(cfg.base+path,{method,headers:{Authorization:'Bearer '+cfg.token,'Content-Type':'application/json',Accept:'application/json'},redirect:'error',signal:AbortSignal.timeout(10000),...(body?{body:JSON.stringify(body)}:{})});
    if (!response.ok) throw new Fault(502,'upstream_unavailable');
    const data=await response.json();
    return {data,status:response.status};
  }
  return {
    async create(input, ref) {
      // No stock allocation, payment, accepted order or marketing subscription.
      const description=JSON.stringify({...input,receiptReference:ref,notice:'Non-binding website inquiry'});
      const result=await call('/api/customers/deals','POST',{title:'Fikalyndia website '+input.kind+' '+ref.slice(0,12),description,source:'fikalyndia-website',tenantId:cfg.tenant,organizationId:cfg.organization});
      if(result.status!==201 || !uuid.test(result.data?.id||'')) throw new Fault(502,'upstream_unavailable');
      return result.data.id;
    },
    async status(id) {
      const {data}=await call('/api/customers/deals/'+encodeURIComponent(id));
      const d=data?.deal;
      if(d?.id!==id || d.tenantId!==cfg.tenant || d.organizationId!==cfg.organization || d.source!=='fikalyndia-website') throw new Fault(502,'scope_mismatch');
      return d.status==='won' || d.status==='lost' || ['won','lost'].includes(d.closureOutcome)?'review_closed':'received';
    },
    async catalog() {
      const items=await Promise.all(Object.entries(cfg.products).map(async ([key,id])=>{
        const search=new URLSearchParams({id,channelId:cfg.channel,isActive:'true',pageSize:'1'});
        const {data}=await call('/api/catalog/products?'+search);
        if(!Array.isArray(data?.items)) throw new Fault(502,'upstream_unavailable');
        const p=data.items.find(x=>x.id===id && x.is_active===true && Array.isArray(x.channelIds) && x.channelIds.includes(cfg.channel));
        if(!p||typeof p.title!=='string'||typeof p.sku!=='string')return null;
        const price=await publicPrice(cfg,cfg.pricing,call,key,p);
        return {key,sku:p.sku,title:p.title,quoteOnly:p.is_quote_only===true,...(price?{price}:{})};
      }));
      return items.filter(Boolean);
    }
  };
}
async function body(req) {
  if(req.headers['content-type']?.split(';')[0]!=='application/json') throw new Fault(415,'unsupported_media_type');
  let chunks=[],size=0;
  for await (const chunk of req) { size+=chunk.length; if(size>16384) throw new Fault(413,'payload_too_large'); chunks.push(chunk); }
  try{return JSON.parse(Buffer.concat(chunks).toString('utf8'));}catch{invalid();}
}
export function server(cfg, ledger, om, commercial=null) {
  const limits=new Map();
  function rate(req,method) {
    const now=Date.now(), key=req.socket.remoteAddress+':'+method;
    for(const [k,v] of limits) if(v.end<now) limits.delete(k);
    if(limits.size>10000&&!limits.has(key))throw new Fault(429,'rate_limited');
    const v=limits.get(key)||{end:now+60000,count:0};
    limits.set(key,v);
    if(++v.count>(method==='POST'?10:60)) throw new Fault(429,'rate_limited');
  }
  return http.createServer(async(req,res)=>{
    const send=(status,value)=>{res.writeHead(status,{'Content-Type':'application/json; charset=utf-8','Cache-Control':'no-store','X-Content-Type-Options':'nosniff'});res.end(JSON.stringify(value));};
    try {
      const path=req.url;
      if(path==='/api/fikalyndia/capabilities' && req.method==='GET') return send(200,cfg.enabled?{enabled:true,privacyUrl:cfg.privacyUrl,privacyVersion:cfg.privacyVersion}:{enabled:false});
      if(!cfg.enabled) throw new Fault(503,'disabled');
      if(req.headers.origin && req.headers.origin!==cfg.origin) throw new Fault(403,'origin_denied');
      rate(req,req.method);
      if(path==='/api/fikalyndia/catalog' && req.method==='GET') return send(200,{items:await om.catalog()});
      const match=/^Bearer ([a-f0-9]{64})$/.exec(req.headers.authorization||'');
      if(path==='/api/fikalyndia/requests' && req.method==='POST') {
        if(req.headers.origin!==cfg.origin || !match || !receiptPattern.test(match[1])) throw new Fault(403,'origin_or_receipt_denied');
        const input=normalize(await body(req),cfg.privacyVersion);
        const key=hash(match[1]), fingerprint=digest(cfg.secret,JSON.stringify(input));
        if(!ledger.claim(key,fingerprint)) {
          const prior=ledger.get(key);
          if(prior.digest!==fingerprint) throw new Fault(409,'receipt_conflict');
          // An uncertain write is never repeated automatically.
          return send(prior.state==='received'?200:202,{state:prior.state==='received'?'received':'reconciliation_required'});
        }
        try { const id=await om.create(input,key); ledger.complete(key,id); return send(201,{state:'received'}); }
        catch {return send(202,{state:'reconciliation_required'});}
      }
      if(path==='/api/fikalyndia/status' && req.method==='GET') {
        if(!match) throw new Fault(401,'receipt_required');
        const row=ledger.get(hash(match[1]));
        if(!row) throw new Fault(404,'not_found');
        const state=row.state==='received'?await om.status(row.deal):'reconciliation_required';
        const details=row.state==='received'&&commercial?await commercial.snapshot(hash(match[1])):null;
        return send(200,{state,...(details?{commercial:details}:{})});
      }
      throw new Fault(404,'not_found');
    }catch(e){if(!res.headersSent)send(e instanceof Fault?e.status:502,{error:e instanceof Fault?e.message:'upstream_unavailable'});}
  });
}

if(process.argv[1] && import.meta.url===pathToFileURL(process.argv[1]).href){
  const cfg=configFromEnv(process.env);
  process.umask(0o077);
  const ledger=cfg.enabled?openLedger(cfg.dbPath):null;
  const sales=cfg.enabled?commercialConfig(process.env,cfg):null;
  const salesLedger=sales?commercialLedger(cfg.dbPath):null;
  const instance=server(cfg,ledger,cfg.enabled?mercato(cfg):null,sales?commercialService(sales,salesLedger,salesApi(sales)):null);
  instance.listen(Number(process.env.PORT||8787),process.env.HOST||'127.0.0.1');
}
