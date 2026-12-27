import { configFromEnv } from './gateway.mjs';
import { commercialConfig, commercialLedger, commercialService, salesApi, CommercialError } from './commercial.mjs';

// Private operator process only. No public admin HTTP routes or tokens in arguments.
async function main(){
  process.umask(0o077);
  const cfg=commercialConfig(process.env,configFromEnv(process.env),{operator:true});
  if(!cfg)throw new CommercialError('commercial_disabled');
  const action=process.argv[2];
  if(!['quote','convert','reconcile'].includes(action))throw new CommercialError('invalid_action');
  let size=0;const chunks=[];
  for await(const chunk of process.stdin){size+=chunk.length;if(size>16384)throw new CommercialError('input_too_large');chunks.push(chunk);}
  const input=JSON.parse(Buffer.concat(chunks).toString('utf8'));
  const ledger=commercialLedger(cfg.dbPath);
  try{
    const service=commercialService(cfg,ledger,salesApi(cfg));
    const result=await ({quote:service.createQuote,convert:service.convertQuote,reconcile:service.reconcile}[action])(input);
    console.log(JSON.stringify(result));
    if(result.reconciliationRequired||result.state.endsWith('_pending'))process.exitCode=2;
  }finally{ledger.close();}
}
main().catch(e=>{console.error(JSON.stringify({error:e instanceof CommercialError?e.code:'operation_failed'}));process.exitCode=1;});
