import { configFromEnv } from './gateway.mjs';
import { CommercialError } from './commercial.mjs';
import { fulfillmentConfig, fulfillmentLedger, fulfillmentApi, fulfillmentService } from './fulfillment.mjs';

async function main(){
  process.umask(0o077);
  const action=process.argv[2];
  if(!['snapshot','record','reconcile'].includes(action))throw new CommercialError('invalid_action');
  const cfg=fulfillmentConfig(process.env,configFromEnv(process.env),action!=='snapshot');
  let size=0;const chunks=[];
  for await(const chunk of process.stdin){size+=chunk.length;if(size>16384)throw new CommercialError('input_too_large');chunks.push(chunk);}
  const input=JSON.parse(Buffer.concat(chunks).toString('utf8'));
  const ledger=fulfillmentLedger(cfg.dbPath);
  try{
    const service=fulfillmentService(cfg,ledger,fulfillmentApi(cfg));
    const result=await (action==='snapshot'?service.snapshot(input.reference):service[action](input));
    console.log(JSON.stringify(result));
    if(result.reconciliationRequired)process.exitCode=2;
  }finally{ledger.close();}
}
main().catch(e=>{console.error(JSON.stringify({error:e instanceof CommercialError?e.code:'operation_failed'}));process.exitCode=1;});
