const UUID=/^[a-f0-9]{8}(?:-[a-f0-9]{4}){3}-[a-f0-9]{12}$/i;
export function pricingConfig(env,cfg){
  if(env.FIKA_PUBLIC_PRICING_ENABLED!=='true')return null;
  const kind=env.FIKA_PUBLIC_PRICE_KIND_ID, ids=JSON.parse(env.FIKA_PUBLIC_PRICE_IDS||'{}');
  if(!cfg.enabled||!UUID.test(kind||'')||!ids||typeof ids!=='object'||Array.isArray(ids)||Object.entries(ids).some(([k,id])=>!Object.hasOwn(cfg.products,k)||!UUID.test(id))||!Object.keys(ids).length||new Set(Object.values(ids)).size!==Object.keys(ids).length)throw Error('Invalid public price configuration');
  return {kind,ids};
}
const nowValid=(v,now,after)=>v===null||(typeof v==='string'&&Number.isFinite(Date.parse(v))&&(after?Date.parse(v)<=now:Date.parse(v)>=now));
// Exact, allowlisted product-level public price only. Never return private pricing or imply stock.
export async function publicPrice(config,pricing,call,key,product,now=Date.now()){
  const approved=pricing?.ids[key];
  if(!approved||product.is_quote_only!==false||product.is_active!==true||product.id!==config.products[key]||
     !Array.isArray(product.channelIds)||!product.channelIds.includes(config.channel)||
     typeof product.default_unit!=='string'||!product.default_unit.trim()||product.default_unit.length>50||
     product.default_sales_unit!==product.default_unit)return null;
  const query=new URLSearchParams({productId:product.id,channelId:config.channel,priceKindId:pricing.kind,currencyCode:'EUR',quantity:'1',quantityUnit:product.default_unit,pageSize:'100'});
  try{
    const {data}=await call('/api/catalog/prices?'+query);
    if(!Array.isArray(data?.items)||!Number.isInteger(data.total)||data.total!==data.items.length||data.items.length>100)return null;
    const matches=data.items.filter(r=>r.id===approved);
    if(matches.length!==1)return null;
    const p=matches[0];
    if(p.product_id!==product.id||p.channel_id!==config.channel||p.price_kind_id!==pricing.kind||p.currency_code!=='EUR'||
       ['variant_id','offer_id','user_id','user_group_id','customer_id','customer_group_id'].some(k=>p[k]!==null)||
       typeof p.min_quantity!=='number'||p.min_quantity<0||p.min_quantity>1||
       !(p.max_quantity===null||(typeof p.max_quantity==='number'&&p.max_quantity>=1))||
       !nowValid(p.starts_at,now,true)||!nowValid(p.ends_at,now,false)||
       typeof p.unit_price_gross!=='number'||!Number.isFinite(p.unit_price_gross)||p.unit_price_gross<=0||p.unit_price_gross>1000000)return null;
    return {amountGross:p.unit_price_gross,currency:'EUR',unit:product.default_unit,indicative:true};
  }catch{return null;}
}
