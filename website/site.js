'use strict';
const names = {"succo": "Succo di fico d’India", "confettura": "Confettura di fico d’India", "miele": "Miele del paesaggio pugliese", "fermentato": "Fermentato di fico d’India", "birra-bottiglia": "Birra al fico d’India · bottiglia", "birra-lattina": "Birra al fico d’India · lattina", "amaro": "Amaro al fico d’India", "crema-viso": "Crema viso alla pala di fico d’India", "gel-corpo": "Gel corpo alla mucillagine di pala", "balsamo": "Balsamo corpo alla pala di fico d’India", "fertilizzante-liquido": "Fertilizzante liquido da pala di fico d’India", "ammendante": "Ammendante da residui di pala", "biochar": "Biochar da biomassa di cladodi", "biomassa": "Biomassa di pala per filiere industriali"};
const retailCents = {"succo": 650, "confettura": 950, "miele": 1290, "fermentato": 3490, "birra-bottiglia": 690, "birra-lattina": 590, "amaro": 3990, "crema-viso": 2990, "gel-corpo": 2590, "balsamo": 2790, "fertilizzante-liquido": 1990, "ammendante": 1490, "biochar": 2490, "biomassa": null};
const formats = {"succo": "250 ml", "confettura": "220 g", "miele": "250 g", "fermentato": "500 ml", "birra-bottiglia": "330 ml", "birra-lattina": "330 ml", "amaro": "500 ml", "crema-viso": "50 ml", "gel-corpo": "100 ml", "balsamo": "50 ml", "fertilizzante-liquido": "1 L", "ammendante": "5 kg", "biochar": "5 kg", "biomassa": "1 t"};
const money = cents => (cents/100).toLocaleString('it-IT',{style:'currency',currency:'EUR'});
const alcohol = new Set(['fermentato','birra-bottiglia','birra-lattina','amaro']);
const validId = id => Object.hasOwn(names,id);
const key='fikalyndia-selection-v43';
let selected=new Set();
try{const stored=JSON.parse(sessionStorage.getItem(key)||'[]');if(Array.isArray(stored))selected=new Set(stored.filter(validId))}catch{}
function renderSelection(){
 try{sessionStorage.setItem(key,JSON.stringify([...selected]))}catch{}
 const count=document.querySelector('#selection-count');if(count)count.textContent=String(selected.size);
 for(const btn of document.querySelectorAll('[data-select]')){const on=selected.has(btn.dataset.select);btn.setAttribute('aria-pressed',String(on));btn.textContent=on?'Rimuovi dalla selezione':'Aggiungi alla selezione'}
}
document.querySelectorAll('[data-select]').forEach(btn=>btn.addEventListener('click',()=>{const id=btn.dataset.select;if(!validId(id))return;selected.has(id)?selected.delete(id):selected.add(id);renderSelection()}));
document.querySelectorAll('[data-flt]').forEach(btn=>btn.addEventListener('click',()=>{const cat=btn.dataset.flt;document.querySelectorAll('[data-flt]').forEach(x=>x.setAttribute('aria-pressed',String(x===btn)));document.querySelectorAll('[data-category]').forEach(x=>x.hidden=cat!=='all'&&x.dataset.category!==cat)}));
document.getElementById('clear-selection')?.addEventListener('click',()=>{selected.clear();renderSelection();document.getElementById('clear-status').textContent='Selezione cancellata.'});
renderSelection();
const form=document.querySelector('#reservation-form,#contact-form');
if(form){
 const reservation=form.id==='reservation-form',result=document.getElementById('draft-result'),preview=document.getElementById('draft-text');
 const params=new URLSearchParams(location.search);
 const quantities=[...form.querySelectorAll('[data-qty]')];
 const adultRow=document.getElementById('adult-row'), adult=form.elements.namedItem('adult');
 const updateEstimate=()=>{if(!reservation)return;const cents=quantities.reduce((sum,x)=>sum+(Number(x.value)||0)*(retailCents[x.dataset.qty]??0),0);const el=document.getElementById('order-estimate');const quote=quantities.some(x=>retailCents[x.dataset.qty]===null&&Number(x.value)>0);if(el)el.textContent='Totale indicativo: '+money(cents)+'*'+(quote?' + prodotti su preventivo (esclusi dal totale)':'');};
 const updateAdult=()=>{if(!reservation)return;const any=quantities.some(x=>alcohol.has(x.dataset.qty)&&Number(x.value)>0);adultRow.hidden=!any;adult.required=any;if(!any)adult.checked=false};
 if(reservation){const product=params.get('prodotto');if(validId(product)){selected.add(product);renderSelection()}for(const x of quantities)x.value=selected.has(x.dataset.qty)?'1':'0';quantities.forEach(x=>x.addEventListener('input',()=>{updateAdult();updateEstimate();document.getElementById('qty-error').hidden=true}));updateAdult();updateEstimate()}
 else if(['b2b','pala'].includes(params.get('tema')))form.elements.namedItem('topic').value=params.get('tema');
 let draft='';let stamp='';
 // The page cannot submit through network. Even pressing Enter invokes local generation only.
 form.addEventListener('submit',e=>{e.preventDefault();generate()});
 document.getElementById('generate').addEventListener('click',generate);
 function generate(){
  if(!form.reportValidity())return;
  const f=new FormData(form), val=k=>String(f.get(k)||'').trim();
  const items=quantities.filter(x=>validId(x.dataset.qty)&&Number(x.value)>0);
  if(reservation&&!items.length){const error=document.getElementById('qty-error');error.hidden=false;quantities[0].focus();return}
  stamp=new Date().toISOString();
  const lines=[reservation?'FIKALYNDIA — BOZZA PRECONTRATTUALE NON VINCOLANTE':'FIKALYNDIA — BOZZA DI CONTATTO', 'Documento personale generato sul dispositivo, NON TRASMESSO.', 'Data: '+stamp, 'Riferimento locale: '+(globalThis.crypto?.randomUUID?.()||stamp), '', 'Richiedente: '+val('name'), 'Email: '+val('email'), 'Organizzazione: '+(val('company')||'Non indicata'), 'Telefono: '+(val('phone')||'Non indicato')];
  if(reservation){lines.push('Tipologia: '+val('customer'),'Periodo richiesto: '+(val('period')||'Da concordare'),'','PRODOTTI (unità richieste, non confermate)',...items.map(x=>names[x.dataset.qty]+': '+Number(x.value)+' unità ('+formats[x.dataset.qty]+') — '+(retailCents[x.dataset.qty]===null?'su preventivo':money(retailCents[x.dataset.qty])+' cad.*')), 'Totale indicativo*: '+money(items.reduce((sum,x)=>sum+Number(x.value)*(retailCents[x.dataset.qty]??0),0)), 'Prodotti su preventivo esclusi dal totale. Prezzi indicativi al pubblico, IVA inclusa se dovuta; trasporto e disponibilità da confermare.', '', 'Note: '+(val('notes')||'Nessuna'),'','CONDIZIONI PRELIMINARI','Prezzo finale, imposte, formato definitivo, disponibilità, quantità accettata, consegna, eventuali costi e condizioni applicabili: da definire in un futuro accordo.','Nessun ordine, pagamento, firma, accettazione o riserva. Nessun obbligo per le parti.','Eventuale contratto separato, con dati legali dell’operatore e condizioni complete.');if(items.some(x=>alcohol.has(x.dataset.qty)))lines.push('Il richiedente dichiara maggiore età.')}
  else lines.push('Motivo: '+form.elements.namedItem('topic').selectedOptions[0].textContent,'','Messaggio: '+val('message'));
  lines.push('','Dati elaborati nel browser. Nessun destinatario ufficiale verificato e nessuna trasmissione automatica.');
  draft=lines.join('\n');preview.textContent=draft;result.hidden=false;result.scrollIntoView({block:'start'});result.setAttribute('tabindex','-1');result.focus();
 }
 document.getElementById('download').addEventListener('click',()=>{if(!draft)return;const url=URL.createObjectURL(new Blob([draft],{type:'text/plain;charset=utf-8'}));const a=document.createElement('a');a.href=url;a.download='FIKALYNDIA-'+(reservation?'bozza-prenotazione':'bozza-contatto')+'-'+stamp.slice(0,10)+'.txt';document.body.append(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(url),1000)});
 document.getElementById('print').addEventListener('click',()=>{if(draft)window.print()});
 document.getElementById('discard').addEventListener('click',()=>{draft='';stamp='';preview.textContent='';result.hidden=true;form.reset();if(reservation){quantities.forEach(x=>x.value='0');updateAdult();updateEstimate();document.getElementById('qty-error').hidden=true}form.querySelector('input,select')?.focus()});
}
