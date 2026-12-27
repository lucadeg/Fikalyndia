'use strict';
(()=>{
 const types=Object.freeze({
  contact:{subject:'FIKALYNDIA - Richiesta di contatto',file:'bozza-contatto'},
  reservation:{subject:'FIKALYNDIA - Richiesta di preordine',file:'bozza-preordine'},
  cultivation:{subject:'FIKALYNDIA - Richiesta piano colturale B2B',file:'bozza-piano-colturale'}
 });
 const btn=document.querySelector('[data-eml-draft]');
 if(!btn)return;
 btn.addEventListener('click',()=>{
  const result=document.getElementById('draft-result'),body=document.getElementById('draft-text')?.textContent;
  const kind=types[btn.dataset.emlDraft];
  if(!kind||!result||result.hidden||!body)return;
  const bytes=new TextEncoder().encode(body.replace(/\r?\n/g,'\r\n'));
  const binary=Array.from(bytes,b=>String.fromCharCode(b)).join('');
  const encoded=btoa(binary).match(/.{1,76}/g).join('\r\n');
  const message=['X-Unsent: 1','To:','Subject: '+kind.subject,'MIME-Version: 1.0','Content-Type: text/plain; charset=UTF-8','Content-Transfer-Encoding: base64','',encoded,''].join('\r\n');
  const url=URL.createObjectURL(new Blob([message],{type:'message/rfc822'}));
  const link=document.createElement('a');link.href=url;link.download='FIKALYNDIA-'+kind.file+'-'+new Date().toISOString().slice(0,10)+'.eml';document.body.append(link);link.click();link.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
 });
})();
