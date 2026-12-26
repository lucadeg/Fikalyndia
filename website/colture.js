'use strict';
(()=>{
 const form=document.getElementById('cultivation-form'); if(!form)return;
 const rows=[...form.querySelectorAll('[data-crop]')];
 const cropMap={
  'zafferano': ['Zafferano in pistilli','g per lotto'],
  'microgreens':['Microgreens selezionati','vaschette per consegna'],
  'fiori-eduli':['Fiori eduli da cucina','fiori per consegna'],
  'aromatiche':['Aromatiche e botaniche speciali','mazzetti per consegna'],
  'pomodori-gourmet':['Pomodori gourmet multicolore','kg per consegna'],
  'ortaggi-baby':['Ortaggi baby e baby leaf','kg per consegna']
 };
 const cents = {"zafferano": 2600, "microgreens": 750, "fiori-eduli": 45, "aromatiche": 490, "pomodori-gourmet": 850, "ortaggi-baby": 1200};
 const money = n => (n/100).toLocaleString('it-IT',{style:'currency',currency:'EUR'});
 function estimate(){return rows.reduce((sum,row)=>sum+Math.round((Number(row.querySelector('[data-amount]').value)||0)*cents[row.dataset.crop]),0)}
 function updateEstimate(){document.getElementById('crop-estimate').textContent='Totale indicativo colture selezionate: '+money(estimate())+'*'}
 const cropParam=new URLSearchParams(location.search).get('coltura');
 if(Object.hasOwn(cropMap,cropParam)){
  const input=form.elements.namedItem('q-'+cropParam);if(input)input.value='1';
 }
 updateEstimate();
 const error=document.getElementById('crop-error'), result=document.getElementById('draft-result'), preview=document.getElementById('draft-text');
 let draft='', date='';
 function val(key){return String(form.elements.namedItem(key)?.value||'').trim()}
 function showError(text, target){error.textContent=text;error.hidden=false;target?.focus()}
 function generate(e){
  e?.preventDefault();
  error.hidden=true;
  if(!form.reportValidity())return;
  for(const field of ['company','name','location']){
   if(!val(field)){showError('Compila ristorante, referente e comune di consegna.',form.elements.namedItem(field));return}
  }
  const chosen=rows.filter(row=>Number(row.querySelector('[data-amount]').value)>0);
  const custom=val('custom'), customQuantity=val('customQuantity');
  if(!!custom!==!!customQuantity){showError('Per la coltura personalizzata indica sia specie o cultivar sia quantitativo con unità.',form.elements.namedItem(custom?'customQuantity':'custom'));return}
  if(!chosen.length&&!custom){showError('Indica almeno una quantità positiva o una coltura personalizzata con quantità e unità.',rows[0].querySelector('[data-amount]'));return}
  date=new Date().toISOString();
  const lines=[
   'FIKALYNDIA — BOZZA DI PIANO COLTURALE PREMIUM',
   'Manifestazione di interesse B2B non vincolante — documento NON TRASMESSO.',
   'Data: '+date,
   'Riferimento locale: '+(globalThis.crypto?.randomUUID?.()||date),
   '',
   'RISTORANTE / ORGANIZZAZIONE',
   'Organizzazione: '+val('company'),
   'Referente: '+val('name'),
   'Email: '+val('email'),
   'Telefono: '+(val('phone')||'Non indicato'),
   'Comune di consegna: '+val('location'),
   'Coperti medi per servizio: '+(val('covers')||'Non indicati'),
   'Tipo di cucina / impiego: '+(val('cuisine')||'Da concordare'),
   '',
   'COLTURE RICHIESTE (quantità indicative per consegna o lotto)'
  ];
  for(const row of chosen){const id=row.dataset.crop,[name,unit]=cropMap[id];lines.push('- '+name+': '+val('q-'+id)+' '+unit+' — '+money(cents[id])+' per unità*; varietà / specifiche: '+(val('v-'+id)||'Da concordare'))}
  lines.push('Totale indicativo delle colture di catalogo*: '+money(estimate())+' (IVA e trasporto esclusi).');
  if(custom)lines.push('- Coltura personalizzata: '+custom+'; quantità: '+customQuantity+'; specifiche: '+(val('customSpec')||'Da concordare'));
  lines.push('','CALENDARIO E SERVIZIO','Frequenza desiderata: '+val('frequency'),'Periodo indicativo: '+(val('start')||'Da concordare'),'Modello di fornitura: '+val('model'),'Budget indicativo per consegna: '+(val('budget')?val('budget')+' EUR':'Non indicato'),'Note: '+(val('notes')||'Nessuna'),'','CONDIZIONI PRELIMINARI','Valutazione agronomica, sicurezza, qualità, campionatura, capacità di serra e calendario da qualificare. Lo zafferano segue un ciclo colturale distinto; il suo lotto non è automaticamente associato a una frequenza settimanale.','Prezzi, IVA, quantità, date, confezionamento, logistica e responsabilità non confermati. Nessuna riserva di superficie o prodotto, nessun pagamento, ordine, firma o obbligo.','Un futuro accordo richiede conferma esplicita, specifiche e condizioni negoziate fra operatori identificati.','Dati elaborati esclusivamente nel browser; documento non inviato.');
  draft=lines.join('\n'); preview.textContent=draft;result.hidden=false;result.setAttribute('tabindex','-1');result.focus();result.scrollIntoView({block:'start'});
 }
 form.addEventListener('submit',generate);
 form.addEventListener('input',()=>{error.hidden=true;updateEstimate()});
 document.getElementById('crop-generate').addEventListener('click',generate);
 document.getElementById('crop-download').addEventListener('click',()=>{
  if(!draft)return;const url=URL.createObjectURL(new Blob([draft],{type:'text/plain;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download='FIKALYNDIA-piano-colturale-'+date.slice(0,10)+'.txt';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000);
 });
 document.getElementById('crop-print').addEventListener('click',()=>{if(draft)window.print()});
 document.getElementById('crop-discard').addEventListener('click',()=>{draft='';date='';form.reset();for(const row of rows)row.querySelector('[data-amount]').value='0';preview.textContent='';result.hidden=true;error.hidden=true;updateEstimate();form.elements.namedItem('company').focus()});
})();
