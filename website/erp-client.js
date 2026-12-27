'use strict';
(() => {
  const request = async (path, method='GET', receipt, payload) => {
    const response = await fetch('/api/fikalyndia/'+path, {
      method, credentials:'omit', cache:'no-store', redirect:'error',
      headers:{Accept:'application/json',...(receipt?{Authorization:'Bearer '+receipt}:{}),...(payload?{'Content-Type':'application/json'}:{})},
      ...(payload?{body:JSON.stringify(payload)}:{}),signal:AbortSignal.timeout(15000)
    });
    if(!response.ok) throw Error('request_unavailable');
    return response.json();
  };
  const labels = {
    it:{privacy:'Ho letto l’informativa per l’invio online',send:'Invia richiesta non vincolante',status:'Controlla stato',received:'Richiesta ricevuta nel CRM; nessun ordine è stato accettato.',review_closed:'Valutazione conclusa. Non costituisce accettazione di ordine.',reconciliation_required:'Esito in verifica. Non inviare una nuova richiesta.',error:'Servizio non disponibile. Conserva la bozza e riprova con lo stesso codice.',receipt:'Codice privato di verifica (conservalo; non condividerlo)',catalog:'Prodotti abilitati nel catalogo ERP',indicativePrice:'Prezzo indicativo ERP',changed:'La richiesta è cambiata. Verifica prima lo stato della precedente.',required:'Leggi l’informativa online e completa i campi richiesti.',quote_registered:'Preventivo registrato; da confermare nel canale commerciale.',order_registered:'Ordine registrato nell’ERP.',commercial_reconciliation:'Documento commerciale in verifica.',commercial_unavailable:'Stato commerciale temporaneamente non disponibile.',invoice:'Fatturazione',payment:'Registrazione pagamenti',shipment:'Spedizione',recorded:'presente nell’ERP',not_recorded:'non registrato',unavailable:'non verificabile'},
    en:{privacy:'I have read the online request privacy notice',send:'Send non-binding request',status:'Check status',received:'Request received in CRM; no order has been accepted.',review_closed:'Review closed. This is not order acceptance.',reconciliation_required:'Outcome under reconciliation. Do not send a new request.',error:'Service unavailable. Keep the draft and retry with the same code.',receipt:'Private verification code (keep it; do not share)',catalog:'ERP-enabled catalog products',indicativePrice:'Indicative ERP price',changed:'The request has changed. Check the previous request first.',required:'Read the online privacy notice and complete the required fields.',quote_registered:'Quote registered; confirmation remains in the sales channel.',order_registered:'Order registered in ERP.',commercial_reconciliation:'Commercial document under reconciliation.',commercial_unavailable:'Commercial status temporarily unavailable.',invoice:'Invoicing',payment:'Payment records',shipment:'Shipment',recorded:'record exists in ERP',not_recorded:'not recorded',unavailable:'not verified'}
  };
  const copy=labels[document.documentElement.lang.split('-')[0]]||labels.en;
  const el=(tag,txt)=>{const n=document.createElement(tag);if(txt)n.textContent=txt;return n;};
  function formPayload(form,kind,privacyVersion) {
    const f=new FormData(form), get=k=>String(f.get(k)||'');
    const out={kind,privacyVersion,name:get('name'),email:get('email'),company:get('company'),phone:get('phone')};
    if(kind==='contact') return {...out,topic:get('topic'),message:get('message')};
    const items=[...form.querySelectorAll(kind==='reservation'?'[data-qty]':'[data-crop]')].map(n=>kind==='reservation'
      ?{key:n.dataset.qty,quantity:Number(n.value)}
      :{key:n.dataset.crop,quantity:Number(n.querySelector('[data-amount]').value),variety:get('v-'+n.dataset.crop)}).filter(x=>x.quantity>0);
    Object.assign(out,{items,notes:get('notes'),nonbinding:f.has('nonbinding')});
    if(kind==='reservation') return {...out,customer:get('customer'),period:get('period'),adult:f.has('adult')};
    for(const k of ['location','frequency','model','custom','customQuantity','customSpec','start','cuisine','covers','budget']) out[k]=get(k);
    return out;
  }
  async function init(){
    const form=document.querySelector('#contact-form,#reservation-form,#cultivation-form');
    if(!form || location.protocol!=='https:')return;
    let cap;
    try{cap=await request('capabilities');if(cap.enabled!==true||typeof cap.privacyVersion!=='string'||new URL(cap.privacyUrl).origin!==location.origin)return;}catch{return;}
    const kind=form.id.replace('-form','');
    const panel=el('section'); panel.className='draft';
    const label=el('label');label.className='check';const consent=el('input');consent.type='checkbox';
    const link=el('a',copy.privacy);link.href=cap.privacyUrl;link.target='_blank';link.rel='noopener noreferrer';
    label.append(consent,link);
    const send=el('button',copy.send);send.type='button';send.className='btn';send.dataset.i18n='erp.send';
    const lookup=el('button',copy.status);lookup.type='button';lookup.className='btn secondary';lookup.dataset.i18n='erp.status';
    const receiptLabel=el('label',copy.receipt), receiptInput=el('input');receiptInput.type='text';receiptInput.autocomplete='off';receiptInput.maxLength=64;receiptLabel.append(receiptInput);
    const output=el('p');output.setAttribute('role','status');output.setAttribute('aria-live','polite');
    panel.append(label,send,receiptLabel,lookup,output);form.after(panel);
    let key='', previous='';
    send.addEventListener('click',async()=>{
      if(!consent.checked||!form.reportValidity()){output.textContent=copy.required;return;}
      const payload=formPayload(form,kind,cap.privacyVersion),serialized=JSON.stringify(payload);
      if(previous&&serialized!==previous){output.textContent=copy.changed;return;}
      if(!key){key=Array.from(crypto.getRandomValues(new Uint8Array(32)),x=>x.toString(16).padStart(2,'0')).join('');previous=serialized;}
      receiptInput.value=key;send.disabled=true;
      try{const response=await request('requests','POST',key,payload);output.textContent=copy[response.state]||copy.error;}
      catch{output.textContent=copy.error;}finally{send.disabled=false;}
    });
    lookup.addEventListener('click',async()=>{
      lookup.disabled=true;
      try{const result=await request('status','GET',receiptInput.value.trim());output.textContent=copy[result.state]||copy.error;
        const commercial=result.commercial;
        if(commercial&&Object.hasOwn(copy,commercial.stage)){
          const parts=[copy[commercial.stage]];
          for(const k of ['invoice','payment','shipment'])if(['recorded','not_recorded','unavailable'].includes(commercial[k]))parts.push(copy[k]+': '+copy[commercial[k]]);
          output.textContent+=' '+parts.join(' · ');
        }}
      catch{output.textContent=copy.error;}finally{lookup.disabled=false;}
    });
    if(kind!=='contact')try{
      const data=await request('catalog');
      if(Array.isArray(data.items)&&data.items.length){
        const list=el('ul');for(const item of data.items)if(typeof item.title==='string'){
          const li=el('li',item.title),p=item.price;
          if(p?.indicative===true&&p.currency==='EUR'&&typeof p.amountGross==='number'&&Number.isFinite(p.amountGross)&&p.amountGross>0&&typeof p.unit==='string'){
            const amount=new Intl.NumberFormat(document.documentElement.lang||'en',{style:'currency',currency:'EUR'}).format(p.amountGross);
            li.append(el('small',' · '+copy.indicativePrice+': '+amount+' / '+p.unit));
          }
          list.append(li);
        }
        panel.append(el('h2',copy.catalog),list);
      }
    }catch{/* Draft workflow is independent of ERP availability. */}
  }
  if(document.readyState==='loading')document.addEventListener('DOMContentLoaded',init,{once:true});else init();
})();
