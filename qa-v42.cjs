const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),{spawn}=require('node:child_process'),{pathToFileURL}=require('node:url');
const root=path.join(__dirname,'website'),profile=fs.mkdtempSync(path.join(os.tmpdir(),'fika-qa-'));
const chrome='C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const proc=spawn(chrome,['--headless=new','--disable-gpu','--no-first-run','--remote-debugging-port=0','--user-data-dir='+profile,'about:blank'],{stdio:'ignore',windowsHide:true});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));
let socket,seq=0,pending=new Map(),errors=[],passes=0;
function assert(condition,label){if(!condition)throw Error(label);console.log('PASS '+label);passes++}
function send(method,params={}){return new Promise((resolve,reject)=>{const id=++seq;pending.set(id,{resolve,reject});socket.send(JSON.stringify({id,method,params}))})}
async function ev(expression){const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value}
(async()=>{
 let port;for(let i=0;i<80;i++){try{port=fs.readFileSync(path.join(profile,'DevToolsActivePort'),'utf8').split(/\r?\n/)[0];break}catch{await sleep(250)}}if(!port)throw Error('DevTools port missing');
 const tabs=await (await fetch('http://127.0.0.1:'+port+'/json/list')).json();socket=new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);
 await new Promise((res,rej)=>{socket.addEventListener('open',res,{once:true});socket.addEventListener('error',rej,{once:true})});
 socket.addEventListener('message',e=>{const m=JSON.parse(e.data);if(m.id){const p=pending.get(m.id);pending.delete(m.id);if(p){m.error?p.reject(Error(JSON.stringify(m.error))):p.resolve(m.result)}}else if(m.method==='Runtime.exceptionThrown'){errors.push(m.params.exceptionDetails.text)}});
 await send('Page.enable');await send('Runtime.enable');
 for(const w of [320,390,768,1280,1920,3840]){
  await send('Emulation.setDeviceMetricsOverride',{width:w,height:900,deviceScaleFactor:1,mobile:false});
  await send('Page.navigate',{url:pathToFileURL(path.join(root,'index.html')).href});
  for(let i=0;i<40;i++){if(await ev("document.readyState==='complete' && document.querySelectorAll('.tv-prod').length===7"))break;await sleep(200)}
  const data=await ev("(async()=>{const imgs=[...document.images];for(const im of imgs)im.loading='eager';await Promise.all(imgs.map(im=>im.decode().catch(()=>{})));return {n:document.querySelectorAll('.tv-prod').length,broken:imgs.filter(im=>!im.naturalWidth).map(im=>im.src),width:document.documentElement.scrollWidth,client:document.documentElement.clientWidth,ids:['linee','catalogo','processo','serre','area'].every(id=>document.getElementById(id)),bad:/docx-iqube|iqbrick/i.test(document.body.innerHTML)}})()");
  assert(data.n===7&&data.broken.length===0&&data.ids&&!data.bad,'catalog, images and sections '+w+'px');
  assert(data.width<=data.client+1,'no horizontal overflow '+w+'px ('+data.width+'/'+data.client+')');
  assert(await ev("document.querySelector('[data-flt=dispensa]').click();[...document.querySelectorAll('.tv-prod')].filter(x=>!x.hidden).length===3"),'filter dispensa '+w);
  assert(await ev("document.querySelector('[data-flt=beverage]').click();[...document.querySelectorAll('.tv-prod')].filter(x=>!x.hidden).length===4"),'filter beverage '+w);
  assert(await ev("document.querySelector('[data-flt=all]').click();document.querySelector('[data-select=succo]').click();document.getElementById('cartCnt').textContent==='1'"),'select item '+w);
  assert(await ev("document.getElementById('openCart').click();!document.getElementById('cartDrawer').hidden && document.getElementById('cartItems').textContent.includes('Succo')"),'drawer opens '+w);
  assert(await ev("document.getElementById('clearSelection').click();document.getElementById('cartCnt').textContent==='0'"),'clear selection '+w);
  assert(await ev("document.getElementById('closeCart').click();document.getElementById('cartDrawer').hidden"),'drawer closes '+w);
  if(w===390||w===1280){await ev("window.scrollTo(0,0)");const shot=await send('Page.captureScreenshot',{format:'png'});fs.writeFileSync(path.join(__dirname,'qa-'+w+'.png'),Buffer.from(shot.data,'base64'))}
 }
 assert(errors.length===0,'no uncaught browser errors');
 console.log('TOTAL '+passes+' PASS');
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>{socket?.close();proc.kill()});
