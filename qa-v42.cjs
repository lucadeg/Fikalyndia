const fs=require('node:fs'),path=require('node:path'),os=require('node:os'),http=require('node:http'),{spawn}=require('node:child_process');
const root=path.join(__dirname,'website'),profile=fs.mkdtempSync(path.join(os.tmpdir(),'fika-qa-')),downloads=fs.mkdtempSync(path.join(os.tmpdir(),'fika-download-'));
const chrome=process.env.CHROME_PATH||'C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe';
const mime={'.html':'text/html; charset=utf-8','.css':'text/css','.js':'application/javascript','.png':'image/png','.webp':'image/webp','.jpg':'image/jpeg','.json':'application/json'};
const server=http.createServer((req,res)=>{const u=new URL(req.url,'http://127.0.0.1'),p=path.resolve(root,'.'+(u.pathname==='/'?'/index.html':u.pathname));if(!p.startsWith(root+path.sep)||!fs.existsSync(p)||!fs.statSync(p).isFile()){res.writeHead(404);res.end();return}res.setHeader('Content-Type',mime[path.extname(p)]||'application/octet-stream');fs.createReadStream(p).pipe(res)});
const sleep=ms=>new Promise(r=>setTimeout(r,ms));let proc,socket,seq=0,pending=new Map(),errors=[],passes=0,base,requests=[];
function assert(cond,label){if(!cond)throw Error(label);console.log('PASS '+label);passes++}
function send(method,params={}){return new Promise((resolve,reject)=>{const id=++seq;pending.set(id,{resolve,reject});socket.send(JSON.stringify({id,method,params}))})}
async function ev(expression){const r=await send('Runtime.evaluate',{expression,returnByValue:true,awaitPromise:true});if(r.exceptionDetails)throw Error(JSON.stringify(r.exceptionDetails));return r.result.value}
async function nav(page,w){await send('Emulation.setDeviceMetricsOverride',{width:w,height:900,deviceScaleFactor:1,mobile:false});await send('Page.navigate',{url:base+page});for(let i=0;i<60;i++){let done=false;try{done=await ev("document.readyState==='complete' && location.pathname+"+JSON.stringify('')+"==="+JSON.stringify('/'+page.split('?')[0]))}catch{}if(done)return;await sleep(100)}throw Error('navigate '+page)}
async function checkEml(part,subject,expected){
 let filename;for(let i=0;i<60;i++){filename=fs.readdirSync(downloads).find(f=>f.includes(part)&&f.endsWith('.eml'));if(filename)break;await sleep(100)}
 assert(!!filename,'actual EML download '+part);
 const raw=fs.readFileSync(path.join(downloads,filename),'utf8'),split=raw.indexOf('\r\n\r\n'),headers=raw.slice(0,split),body=Buffer.from(raw.slice(split+4).replace(/\s/g,''),'base64').toString('utf8');
 assert(split>0&&headers.split('\r\n').includes('To:')&&headers.includes('X-Unsent: 1')&&headers.includes('Subject: '+subject)&&body.includes(expected)&&!headers.includes('test@example.invalid'),'recipient-free EML payload '+part);
}
(async()=>{
 await new Promise(r=>server.listen(0,'127.0.0.1',r));base='http://127.0.0.1:'+server.address().port+'/';
 proc=spawn(chrome,['--headless=new','--disable-gpu','--no-first-run','--no-sandbox','--remote-debugging-port=0','--user-data-dir='+profile,'about:blank'],{stdio:'ignore',windowsHide:true});
 let port;for(let i=0;i<80;i++){try{port=fs.readFileSync(path.join(profile,'DevToolsActivePort'),'utf8').split(/\r?\n/)[0];break}catch{await sleep(250)}}if(!port)throw Error('DevTools port missing');
 const tabs=await (await fetch('http://127.0.0.1:'+port+'/json/list')).json();socket=new WebSocket(tabs.find(t=>t.type==='page').webSocketDebuggerUrl);
 await new Promise((res,rej)=>{socket.addEventListener('open',res,{once:true});socket.addEventListener('error',rej,{once:true})});
 socket.addEventListener('message',e=>{const m=JSON.parse(e.data);if(m.id){const p=pending.get(m.id);pending.delete(m.id);if(p){m.error?p.reject(Error(JSON.stringify(m.error))):p.resolve(m.result)}}else if(m.method==='Runtime.exceptionThrown'){errors.push(m.params.exceptionDetails.text)}else if(m.method==='Network.requestWillBeSent'){requests.push(m.params.request.url)}});
 await send('Page.enable');await send('Runtime.enable');await send('Network.enable');await send('Browser.setDownloadBehavior',{behavior:'allow',downloadPath:downloads});
 const pages=fs.readdirSync(root).filter(x=>x.endsWith('.html'));
 assert(pages.length===28,'28 HTML pages');
 for(const page of pages){for(const w of [320,390,768,1280]){await nav(page,w);const data=await ev("(async()=>{const imgs=[...document.images];for(const im of imgs)im.loading='eager';await Promise.all(imgs.map(im=>im.decode().catch(()=>{})));return {broken:imgs.filter(im=>!im.naturalWidth).map(im=>im.src),width:document.documentElement.scrollWidth,client:document.documentElement.clientWidth,h1:document.querySelectorAll('h1').length,links:[...document.querySelectorAll('a[href]')].map(e=>e.getAttribute('href')),bad:/docx-iqube|iqbrick/i.test(document.body.innerHTML)}})()");assert(data.h1===1&&data.broken.length===0&&!data.bad&&data.width<=data.client+1,page+' '+w+'px images/heading/overflow');for(const l of data.links){if(l.startsWith('http')||l.startsWith('#'))continue;const target=l.split(/[?#]/)[0];if(!fs.existsSync(path.join(root,target)))throw Error('broken link '+page+' '+l)} }}
 for(const w of [1920,3840]){await nav('index.html',w);assert(await ev('document.documentElement.scrollWidth<=document.documentElement.clientWidth+1'),'home '+w+'px')}
 await nav('index.html',390);
 assert(await ev("document.querySelectorAll('.pillar-card').length===2 && document.getElementById('primary-pala').getBoundingClientRect().top < document.getElementById('secondary-greenhouse').getBoundingClientRect().top"),'two primary pillars above greenhouse branch');
 await nav('frutto.html',390);
 assert(await ev("document.querySelectorAll('#frutto-product-grid .product').length===6 && document.querySelectorAll('.product').length===7"),'fruit 6 plus complementary honey');
 assert(await ev("document.querySelector('[data-flt=dispensa]').click();[...document.querySelectorAll('#frutto-product-grid .product')].filter(x=>!x.hidden).length===2"),'filter pantry');
 assert(await ev("document.querySelector('[data-flt=beverage]').click();[...document.querySelectorAll('#frutto-product-grid .product')].filter(x=>!x.hidden).length===4"),'filter beverages');
 await ev("document.querySelector('[data-flt=all]').click();document.querySelector('[data-select=succo]').click()");
 await nav('prenotazioni.html?prodotto=fermentato',390);
 assert(await ev("document.getElementById('q-succo').value==='1'&&document.getElementById('q-fermentato').value==='1'&&document.getElementById('selection-count').textContent==='2'"),'cross-page selection');
 assert(await ev("!document.getElementById('adult-row').hidden&&document.querySelector('[name=adult]').required"),'adult declaration required');
 assert(await ev("document.getElementById('generate').click();document.getElementById('draft-result').hidden"),'invalid form blocked');
 const start=requests.length;
 await ev("let f=document.getElementById('reservation-form');f.elements.name.value='Test <script>';f.elements.email.value='test@example.invalid';f.elements.adult.checked=true;f.elements.read.checked=true;f.elements.nonbinding.checked=true;document.getElementById('generate').click()");
 assert(await ev("!document.getElementById('draft-result').hidden&&document.getElementById('draft-text').textContent.includes('Test <script>')&&document.querySelectorAll('#draft-text script').length===0"),'local draft and escaped text');
 assert(requests.length===start,'no network requests in local generation');
 await ev("document.getElementById('download').click()");for(let i=0;i<40&&!fs.readdirSync(downloads).some(f=>f.endsWith('.txt'));i++)await sleep(100);
 assert(fs.readdirSync(downloads).some(f=>f.endsWith('.txt')&&fs.readFileSync(path.join(downloads,f),'utf8').includes('Fermentato di fico d’India: 1')),'actual download');
 await ev("document.getElementById('discard').click()");
 assert(await ev("document.getElementById('draft-result').hidden&&document.querySelector('[name=name]').value===''&&document.getElementById('q-fermentato').value==='0'"),'discard clears form');
 await nav('contatti.html?tema=b2b',390);
 assert(await ev("document.querySelector('[name=topic]').value==='b2b'"),'B2B prefill');
 await ev("let c=document.getElementById('contact-form');c.elements.name.value='Test Contact';c.elements.email.value='test@example.invalid';c.elements.message.value='Richiesta test';c.elements.read.checked=true;document.getElementById('generate').click()");
 assert(await ev("document.getElementById('draft-text').textContent.includes('Richiesta test')&&!document.getElementById('draft-result').hidden"),'contact draft');
 await ev("document.querySelector('[data-eml-draft=contact]').click()");
 await checkEml('bozza-contatto','FIKALYNDIA - Richiesta di contatto','Richiesta test');
 await nav('cookie.html',390);await ev("document.getElementById('clear-selection').click()");
 assert(await ev("document.getElementById('selection-count').textContent==='0'"),'clear session selection');
 
 await nav('frutto.html',1280);
 assert(await ev("document.querySelectorAll('.product-price').length===7 && document.body.textContent.includes('34,90') && !/catalogo in sviluppo|nessuna vendita attiva|non in vendita/i.test(document.body.textContent)"),'commercial catalogue prices and copy');
 await nav('prenotazioni.html?prodotto=amaro',390);
 assert(await ev("document.getElementById('order-estimate').textContent.includes('39,90')"),'retail estimate uses correct price');
 await nav('cookie.html',390);await ev("document.getElementById('clear-selection').click()");
 await nav('pala.html',390);
 await ev("(async()=>{for(const x of document.images)x.loading='eager';await Promise.all([...document.images].map(x=>x.decode().catch(()=>{})))})()");
 assert(await ev("document.querySelectorAll('#pala-product-grid .product').length===7 && new Set([...document.querySelectorAll('#pala-product-grid img')].map(e=>e.src)).size===7 && [...document.querySelectorAll('#pala-product-grid img')].every(e=>e.naturalWidth===1100&&e.naturalHeight===825)"),'seven individual cladode images');
 assert(await ev("document.querySelector('[data-flt=cosmetica]').click();[...document.querySelectorAll('.product')].filter(e=>!e.hidden).length===3"),'cosmetics filter');
 assert(await ev("document.querySelector('[data-flt=agronomia]').click();[...document.querySelectorAll('.product')].filter(e=>!e.hidden).length===4"),'agronomy filter');
 await ev("document.querySelector('[data-flt=all]').click();document.querySelector('[data-select=crema-viso]').click();document.querySelector('[data-select=biomassa]').click()");
 await nav('prenotazioni.html',390);
 assert(await ev("document.querySelectorAll('[data-qty]').length===14&&document.getElementById('q-crema-viso').value==='1'&&document.getElementById('q-biomassa').value==='1'&&document.getElementById('order-estimate').textContent.includes('29,90')&&document.getElementById('order-estimate').textContent.includes('preventivo')&&document.getElementById('adult-row').hidden"),'cladode reservation and quote exclusion');
 await ev("let f=document.getElementById('reservation-form');f.elements.name.value='QA Cladode';f.elements.email.value='test@example.invalid';f.elements.read.checked=true;f.elements.nonbinding.checked=true;document.getElementById('generate').click()");
 assert(await ev("!document.getElementById('draft-result').hidden&&document.getElementById('draft-text').textContent.includes('Biomassa di pala per filiere industriali: 1 unità (1 t) — su preventivo')&&document.getElementById('draft-text').textContent.includes('29,90')"),'quote draft without fictitious price');
 await ev("document.querySelector('[data-eml-draft=reservation]').click()");
 await checkEml('bozza-preordine','FIKALYNDIA - Richiesta di preordine','Biomassa di pala per filiere industriali');
 await nav('cookie.html',390);await ev("document.getElementById('clear-selection').click()");
 await nav('prenotazioni.html?prodotto=fertilizzante-liquido',390);
 assert(await ev("document.getElementById('q-fertilizzante-liquido').value==='1'&&document.getElementById('order-estimate').textContent.includes('19,90')"),'fertiliser prefill and indicative price');
 await nav('contatti.html?tema=pala',390);
 assert(await ev("document.querySelector('[name=topic]').value==='pala'"),'cladode contact prefill');
 await nav('cookie.html',390);await ev("document.getElementById('clear-selection').click()");
 await nav('colture-premium.html',390);
 await ev("(async()=>{for(const x of document.images)x.loading='eager';await Promise.all([...document.images].map(x=>x.decode().catch(()=>{})))})()");
 assert(await ev("document.querySelectorAll('.crop-card').length===6 && new Set([...document.querySelectorAll('.crop-card img')].map(e=>e.src)).size===6 && [...document.querySelectorAll('.crop-card img')].every(e=>e.naturalWidth===1100&&e.naturalHeight===825)"),'six individual crop images 1100x825');
 assert(await ev("document.querySelectorAll('.crop-card .product-price').length===6"),'six professional price points');
 await nav('b2b.html',1280);
 assert(await ev("document.querySelectorAll('.spec-grid .product-price').length===3 && document.querySelectorAll('a[href=\"colture-premium.html\"]').length>=1"),'B2B service canons and navigation');
 await nav('richiesta-colture.html?coltura=zafferano',390);
 assert(await ev("document.querySelector('[name=q-zafferano]').value==='1'&&document.getElementById('crop-estimate').textContent.includes('26,00')"),'crop prefill and estimate');
 await ev("document.getElementById('crop-generate').click()");
 assert(await ev("document.getElementById('draft-result').hidden"),'invalid crop request blocked');
 await ev("let g=document.getElementById('cultivation-form');g.elements.company.value='Ristorante QA';g.elements.name.value='Chef QA';g.elements.email.value='test@example.invalid';g.elements.location.value='Taranto';g.elements.frequency.selectedIndex=1;g.elements.model.selectedIndex=1;g.elements.nonbinding.checked=true;g.elements.read.checked=true;g.elements['q-zafferano'].value='2';g.elements['q-microgreens'].value='3';g.elements['v-microgreens'].value='Pisello';g.elements.custom.value='Mizuna rossa';g.elements.customQuantity.value='2 kg';g.elements['q-microgreens'].dispatchEvent(new Event('input',{bubbles:true}));");
 assert(await ev("document.getElementById('crop-estimate').textContent.includes('74,50')"),'crop estimate quantity arithmetic');
 const cropStart=requests.length;
 await ev("document.getElementById('crop-generate').click()");
 assert(await ev("!document.getElementById('draft-result').hidden&&document.getElementById('draft-text').textContent.includes('Mizuna rossa')&&document.getElementById('draft-text').textContent.includes('74,50')"),'crop draft with custom variety and price');
 assert(requests.length===cropStart,'no network in crop draft');
 await ev("document.getElementById('crop-download').click()");
 for(let i=0;i<40&&!fs.readdirSync(downloads).some(f=>f.includes('piano-colturale'));i++)await sleep(100);
 assert(fs.readdirSync(downloads).some(f=>f.includes('piano-colturale')&&fs.readFileSync(path.join(downloads,f),'utf8').includes('Zafferano in pistilli: 2')),'actual crop draft download');
 await ev("document.querySelector('[data-eml-draft=cultivation]').click()");
 await checkEml('bozza-piano-colturale','FIKALYNDIA - Richiesta piano colturale B2B','Mizuna rossa');
 await ev("document.getElementById('crop-discard').click()");
 assert(await ev("document.getElementById('draft-result').hidden&&document.querySelector('[name=company]').value===''&&document.getElementById('crop-estimate').textContent.includes('0,00')"),'crop discard clears local data');
 assert(errors.length===0,'no uncaught browser errors');
 console.log('TOTAL '+passes+' PASS');
})().catch(e=>{console.error(e);process.exitCode=1}).finally(()=>{socket?.close();proc?.kill();server.close()});
