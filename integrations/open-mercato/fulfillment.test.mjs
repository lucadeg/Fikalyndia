import test from 'node:test';
import assert from 'node:assert/strict';
import { DatabaseSync } from 'node:sqlite';
import { mkdtempSync,rmSync } from 'node:fs';
import { join } from 'node:path';
import { tmpdir } from 'node:os';
import { fulfillmentLedger,fulfillmentService,fulfillmentApi,fulfillmentConfig } from './fulfillment.mjs';
const u=n=>'00000000-0000-4000-8000-'+String(n).padStart(12,'0');
const reference='a'.repeat(64),version='2026-01-01T10:00:00.000Z',when='2026-01-01T09:00:00.000Z';
const cfg={enabled:true,write:true,token:'private-test',base:'https://example.test',tenant:u(1),organization:u(2),channel:u(3),
  orderStatus:u(4),paymentStatus:u(5),paymentMethod:u(6),shipmentStatus:u(7),shippingMethod:u(8)};
const orderId=u(10),customer=u(11),nativeId=u(12);
const input={reference,operationId:u(13),kind:'payments',expectedUpdatedAt:version,confirm:'RECORD_RECEIVED_EXTERNAL_PAYMENT',evidence:{reference:'Bank-001',amountCents:2500,receivedAt:when}};
const shipment={reference,operationId:u(14),kind:'shipments',expectedUpdatedAt:version,confirm:'RECORD_DISPATCHED_EXTERNAL_SHIPMENT',
 evidence:{carrier:'Carrier',tracking:'Track-1',shippedAt:when,items:[{orderLineId:u(15),quantity:2}]}};
function fixture(t){
  const dir=mkdtempSync(join(tmpdir(),'fika-fulfillment-')),path=join(dir,'ledger.sqlite');
  const db=new DatabaseSync(path);
  db.exec('CREATE TABLE commercial_links(ref TEXT,order_id TEXT,customer TEXT,state TEXT)');
  db.prepare('INSERT INTO commercial_links VALUES (?,?,?,?)').run(reference,orderId,customer,'order_ready');
  db.close();
  const ledger=fulfillmentLedger(path);
  t.after(()=>{ledger.close();rmSync(dir,{recursive:true,force:true});});
  const order={id:orderId,updatedAt:version,currencyCode:'EUR',statusEntryId:cfg.orderStatus,grandTotalGrossAmount:100,paidTotalAmount:0,refundedTotalAmount:0,outstandingAmount:100};
  const records={payments:[],shipments:[],invoices:[],returns:[]};let calls=0,mode='ok';
  const api={order:async()=>({...order}),list:async k=>records[k],create:async(k,o,p,v)=>{
    calls++;assert.equal(o,orderId);assert.equal(v,version);
    const row={id:nativeId,order_id:o,metadata:p.metadata,currency_code:'EUR',status_entry_id:p.statusEntryId};
    if(k==='payments')Object.assign(row,{payment_reference:p.paymentReference,payment_method_id:p.paymentMethodId,amount:p.amount,captured_amount:p.capturedAmount,refunded_amount:0,received_at:p.receivedAt,captured_at:p.capturedAt});
    else Object.assign(row,{carrier_name:p.carrierName,shipping_method_id:p.shippingMethodId,tracking_numbers:p.trackingNumbers,shipped_at:p.shippedAt,items:p.items});
    records[k].push(row);
    if(mode==='timeout')throw Error('timeout');
    if(mode==='mismatch')row.currency_code='USD';
    return nativeId;
  }};
  return {ledger,order,records,api,service:fulfillmentService(cfg,ledger,api,()=>Date.parse(version)),calls:()=>calls,mode:m=>mode=m};
}
test('records external payment and verifies replay without second write',async t=>{
  const f=fixture(t);assert.deepEqual(await f.service.record(input),{state:'confirmed',nativeId});
  assert.deepEqual(await f.service.record(input),{state:'confirmed',nativeId});assert.equal(f.calls(),1);
});
test('uncertain response is pending until explicit verified reconciliation',async t=>{
  const f=fixture(t);f.mode('timeout');assert.equal((await f.service.record(input)).state,'pending');
  assert.equal((await f.service.record(input)).state,'pending');assert.equal(f.calls(),1);
  assert.equal((await f.service.reconcile(input)).state,'confirmed');assert.equal(f.calls(),1);
});
test('wrong currency readback remains pending',async t=>{
  const f=fixture(t);f.mode('mismatch');assert.equal((await f.service.record(input)).state,'pending');
  await assert.rejects(f.service.reconcile(input),/native_readback_mismatch/);assert.equal(f.calls(),1);
});
test('blocks excess amount, stale version, missing confirmation and wrong scope',async t=>{
  const f=fixture(t);
  await assert.rejects(f.service.record({...input,evidence:{...input.evidence,amountCents:10001}}),/amount_exceeds/);
  await assert.rejects(f.service.record({...input,expectedUpdatedAt:when}),/order_not_eligible/);
  await assert.rejects(f.service.record({...input,confirm:'yes'}),/confirmation_required/);
  await assert.rejects(f.service.record({...input,reference:'b'.repeat(64)}),/order_not_linked/);assert.equal(f.calls(),0);
});
test('blocks duplicate native evidence and changed operation payload',async t=>{
  const f=fixture(t);await f.service.record(input);
  await assert.rejects(f.service.record({...input,evidence:{...input.evidence,amountCents:2600}}),/operation_conflict/);
  await assert.rejects(f.service.record({...input,operationId:u(24)}),/duplicate_evidence/);assert.equal(f.calls(),1);
});
test('records shipment and validates exact item quantities',async t=>{
  const f=fixture(t);assert.equal((await f.service.record(shipment)).state,'confirmed');
  f.records.shipments[0].items=[{orderLineId:u(15),quantity:1}];
  await assert.rejects(f.service.record(shipment),/native_readback_mismatch/);
  assert.equal(f.calls(),1);
});
test('rejects invalid shipment quantities and future payment evidence',async t=>{
  const f=fixture(t);
  await assert.rejects(f.service.record({...shipment,evidence:{...shipment.evidence,items:[{orderLineId:u(15),quantity:1.2}]}}),/invalid_items/);
  await assert.rejects(f.service.record({...input,evidence:{...input.evidence,receivedAt:'2027-01-01'}}),/future_evidence/);
  assert.equal(f.calls(),0);
});
test('private snapshot reports records, totals and rejects inconsistent order version',async t=>{
  const f=fixture(t);const result=await f.service.snapshot(reference);
  assert.equal(result.outstandingCents,10000);assert.deepEqual(Object.keys(result.records),['invoices','payments','shipments','returns']);
  let i=0;f.api.order=async()=>({...f.order,updatedAt:i++?when:version});
  await assert.rejects(f.service.snapshot(reference),/order_changed/);
});
test('native adapter validates pagination, scope, token and optimistic header',async()=>{
  let response={items:[{id:nativeId,order_id:orderId}],total:1},last;
  const api=fulfillmentApi(cfg,async(url,opts)=>{last={url,opts};return new Response(JSON.stringify(response),{status:opts.method==='POST'?201:200});});
  assert.equal((await api.list('payments',orderId)).length,1);assert.match(last.url,/orderId=/);
  response={items:[],total:1};await assert.rejects(api.list('payments',orderId),/incomplete_native_list/);
  response={items:[{id:nativeId,order_id:u(99)}],total:1};await assert.rejects(api.list('payments',orderId),/record_scope_mismatch/);
  response={id:nativeId};assert.equal(await api.create('payments',orderId,{amount:1},version),nativeId);
  assert.equal(last.opts.headers['x-om-ext-optimistic-lock-expected-updated-at'],version);
  assert.equal(last.opts.headers.Authorization,'Bearer private-test');assert.equal(JSON.parse(last.opts.body).tenantId,cfg.tenant);
  await assert.rejects(api.create('invoices',orderId,{},version),/write_disabled/);
});
test('config fails closed with no flag or reused token',()=>{
  assert.throws(()=>fulfillmentConfig({},cfg),/fulfillment_disabled/);
  assert.throws(()=>fulfillmentConfig({FIKA_FULFILLMENT_ENABLED:'true',OM_SALES_READ_TOKEN:'r',FIKA_FULFILLMENT_WRITE_ENABLED:'true',OM_FULFILLMENT_WRITE_TOKEN:'r'},cfg,true),/fulfillment_write_disabled/);
});
