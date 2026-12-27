import test from 'node:test';
import assert from 'node:assert/strict';
import { mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';
import { openLedger, server } from './gateway.mjs';
import { commercialConfig, commercialLedger, commercialService, salesApi } from './commercial.mjs';
import { createHash } from 'node:crypto';
const ids=Array.from({length:9},(_,i)=>String(i+1).repeat(8)+'-1111-4111-8111-111111111111');
const [tenant,organization,channel,customer,product,deal,quote,draft,accepted]=ids;
const cfg={enabled:true,base:'https://erp.example.invalid',origin:'https://site.example.invalid',products:{succo:product,amaro:product},token:'synthetic',tenant,organization,channel,draft,accepted,allowConversion:true};
const receipt='a'.repeat(64),ref=createHash('sha256').update(receipt).digest('hex'),version='2026-12-27T00:00:00.000Z';
const input={reference:ref,customerId:customer,lines:[{key:'succo',quantity:2,unitPriceNet:4,taxRateId:ids[1],quantityUnit:'piece'}]};
function fixture(opts={}){
 const folder=mkdtempSync(join(tmpdir(),'fika-test-')),path=join(folder,'ledger.db');
 const base=openLedger(path);base.claim(ref,'synthetic');base.complete(ref,deal);
 const ledger=commercialLedger(path);let quoteDoc,orderDoc,quoteWrites=0,orderWrites=0,lockHeader;
 const transport=async(url,opt)=>{
  const u=new URL(url),p=u.pathname;
  if(p==='/api/customers/deals/'+deal)return Response.json({deal:{id:deal,source:'fikalyndia-website',tenantId:tenant,organizationId:organization,description:JSON.stringify({kind:'reservation',receiptReference:ref,adult:false})},linkedCompanyIds:[customer]});
  if(p==='/api/catalog/products')return Response.json({items:[{id:product,is_active:true,is_quote_only:false,channelIds:[channel]}]});
  if(p==='/api/sales/quotes'&&opt.method==='POST'){
   quoteWrites++;const data=JSON.parse(opt.body);assert.deepEqual([data.tenantId,data.organizationId,data.channelId],[tenant,organization,channel]);assert.equal(data.lines[0].productId,product);
   quoteDoc={id:quote,organizationId:organization,tenantId:tenant,channelId:channel,customerEntityId:customer,metadata:data.metadata,statusEntryId:draft,currencyCode:'EUR',lineItemCount:data.lines.length,grandTotalGrossAmount:10,updatedAt:version};
   if(opts.lostQuote)throw Error('response lost');return Response.json({id:quote},{status:201});
  }
  if(p==='/api/sales/quotes')return Response.json({items:quoteDoc?[{...quoteDoc,...(opts.crossScope?{tenantId:product}:{})}]:[]});
  if(p==='/api/sales/quotes/convert'){
   orderWrites++;lockHeader=opt.headers['x-om-ext-optimistic-lock-expected-updated-at'];assert.equal(JSON.parse(opt.body).orderId,quote);
   orderDoc={...quoteDoc};quoteDoc=null;if(opts.lostOrder)throw Error('response lost');
   return Response.json({orderId:quote});
  }
  if(p==='/api/sales/orders')return Response.json({items:orderDoc?[orderDoc]:[]});
  if(p==='/api/sales/invoices')return Response.json({items:[{order_id:quote,private:'not public'}]});
  if(p==='/api/sales/payments')return Response.json({items:[]});
  if(p==='/api/sales/shipments')return Response.json({items:[{order_id:opts.badShipment?product:quote,trackingNumbers:['private']}]});
  throw Error('unexpected route '+p);
 };
 const api=salesApi(cfg,transport),service=commercialService(cfg,ledger,api);
 return {base,ledger,service,api,approve(){quoteDoc.statusEntryId=accepted;},get writes(){return [quoteWrites,orderWrites]},get lock(){return lockHeader},close(){ledger.close();base.close();rmSync(folder,{recursive:true,force:true});}};
}
const conversion={reference:ref,quoteId:quote,expectedUpdatedAt:version,confirm:'CONVERT_ACCEPTED_QUOTE'};
test('phase 2 is opt-in and separates sales read/write credentials',()=>{
 assert.equal(commercialConfig({},cfg),null);
 assert.throws(()=>commercialConfig({FIKA_COMMERCIAL_ENABLED:'true'},cfg));
 assert.throws(()=>commercialConfig({FIKA_COMMERCIAL_ENABLED:'true',OM_SALES_READ_TOKEN:'x',OM_SALES_WRITE_TOKEN:'x',OM_QUOTE_DRAFT_STATUS_ID:draft,OM_QUOTE_ACCEPTED_STATUS_ID:accepted},cfg,{operator:true}));
});
test('native quote then approved conversion, optimistic lock and minimal downstream readback',async()=>{
 const f=fixture();try{
  assert.deepEqual(await f.service.createQuote(input),{state:'quote_ready',quoteId:quote});
  assert.equal((await f.service.snapshot(ref)).stage,'quote_registered');
  assert.equal((await f.service.createQuote(input)).state,'quote_ready');
  assert.deepEqual(f.writes,[1,0]);
  await assert.rejects(f.service.convertQuote(conversion),/quote_not_accepted/);
  f.approve();
  await assert.rejects(f.service.convertQuote({...conversion,expectedUpdatedAt:'2026-12-26T00:00:00Z'}),/quote_not_accepted_or_changed/);
  assert.deepEqual(await f.service.convertQuote(conversion),{state:'order_ready',orderId:quote});
  assert.equal(f.lock,version);
  assert.equal((await f.service.convertQuote(conversion)).state,'order_ready');
  assert.deepEqual(f.writes,[1,1]);
  assert.deepEqual(await f.service.snapshot(ref),{stage:'order_registered',invoice:'recorded',payment:'not_recorded',shipment:'recorded'});
 }finally{f.close();}
});
test('unqualified customer, injected payload, and alcohol without declaration cannot create quote',async()=>{
 const f=fixture();try{
  await assert.rejects(f.service.createQuote({...input,customerId:product}),/customer_not_qualified/);
  await assert.rejects(f.service.createQuote({...input,tenantId:tenant}),/invalid_input/);
  await assert.rejects(f.service.createQuote({...input,lines:[{...input.lines[0],key:'amaro'}]}),/adult_declaration_required/);
  assert.deepEqual(f.writes,[0,0]);
 }finally{f.close();}
});
test('lost quote response remains pending until verified reconciliation, never repeated',async()=>{
 const f=fixture({lostQuote:true});try{
  assert.equal((await f.service.createQuote(input)).state,'quote_pending');
  assert.equal((await f.service.createQuote(input)).state,'quote_pending');
  await assert.rejects(f.service.createQuote({...input,lines:[{...input.lines[0],quantity:3}]}),/quote_conflict/);
  assert.equal((await f.service.snapshot(ref)).stage,'commercial_reconciliation');
  assert.equal((await f.service.reconcile({reference:ref,documentId:quote})).state,'quote_ready');
  assert.deepEqual(f.writes,[1,0]);
 }finally{f.close();}
});
test('lost conversion response is reconciled by deterministic order ID',async()=>{
 const f=fixture({lostOrder:true});try{
  await f.service.createQuote(input);f.approve();
  assert.equal((await f.service.convertQuote(conversion)).state,'order_pending');
  assert.equal((await f.service.convertQuote(conversion)).state,'order_pending');
  await assert.rejects(f.service.reconcile({reference:ref,documentId:product}),/order_id_mismatch/);
  assert.equal((await f.service.reconcile({reference:ref,documentId:quote})).state,'order_ready');
  assert.deepEqual(f.writes,[1,1]);
 }finally{f.close();}
});
test('cross-tenant quote response fails closed and never marks ready',async()=>{
 const f=fixture({crossScope:true});try{assert.equal((await f.service.createQuote(input)).state,'quote_pending');await assert.rejects(f.service.reconcile({reference:ref,documentId:quote}),/document_scope_mismatch/);}finally{f.close();}
});
test('public status requires actual receipt and projects no IDs, amounts or personal data',async()=>{
 const f=fixture({badShipment:true});const s=server(cfg,f.base,{status:async()=> 'received'},f.service);
 try{
  await f.service.createQuote(input);f.approve();await f.service.convertQuote(conversion);
  await new Promise(r=>s.listen(0,'127.0.0.1',r));
  const url='http://127.0.0.1:'+s.address().port+'/api/fikalyndia/status';
  assert.equal((await fetch(url)).status,401);
  assert.equal((await fetch(url,{headers:{Authorization:'Bearer '+'b'.repeat(64)}})).status,404);
  const r=await fetch(url,{headers:{Authorization:'Bearer '+receipt}});
  assert.deepEqual(await r.json(),{state:'received',commercial:{stage:'order_registered',invoice:'recorded',payment:'not_recorded',shipment:'unavailable'}});
  assert.equal((await fetch(url,{method:'POST',headers:{Authorization:'Bearer '+receipt}})).status,404);
 }finally{await new Promise(r=>s.close(r));f.close();}
});
