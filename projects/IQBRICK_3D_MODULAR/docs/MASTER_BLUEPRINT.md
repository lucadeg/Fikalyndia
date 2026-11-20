# IQBRICK — MASTER BLUEPRINT v0.1
**Settore:** produzione additiva modulare, componenti industriali ibridi, agritech, costruzioni reversibili. **Campo pilota:** IQube × Fikalyndia (1 ettaro di Opuntia in superficie con possibilità futura di strutture ipogee idonee).

## 1. Problema, proposta di valore e antisoluzioni
Il modello IQube originale tende a ipotizzare moduli completi di grandi dimensioni, con trasporto e manutenzione onerosi. IQBRICK scompone ogni attrezzatura in **subassembly sostituibili**, adottando una griglia di interfacce e un registro univoco dei pezzi. Flessibilità, rapidità di riparazione, trasportabilità, riciclabilità, personalizzazione e riuso sono **obiettivi da misurare**, non benefici garantiti.

**Non è l'obiettivo:** «stampare l'intero fabbricato sotterraneo in blocchetti FDM», riprodurre LEGO con copia del marchio, creare un robot industriale con snodi plasticamente incastrati, stampare recipienti in pressione, omologare «food safe» sulla base del solo materiale, installare recinzioni anticaduta plastiche non provate o affermare che il nuovo sistema costi sempre meno di prefabbricati e stampaggio a iniezione.

## 2. Architettura funzionale a quattro livelli
- **Layer 0 / fondazioni e sicurezza:** acciaio, alluminio o elementi strutturali conformi, opere civili e supporti verificati, con design/permessi esterni al presente prototipo.
- **Layer 1 / backbone universale:** profili standard commerciali, traverse, fissaggi, ancoraggi, giunti metallici, griglie di riferimento; tutti i carichi nominali passano per vie di carico certificate/verificate, non per snap fit plastici.
- **Layer 2 / IQBRICK kit:** clip, morsetti non portanti, coperture, panelli cosmetici, supporti per canaline, staffe leggere, cassette e vassoi non food-contact, custodie sensori, dime, ricambi.
- **Layer 3 / sistemi:** micro-laboratorio, WaterHub, EnergyHub, fence, robot arm, warehouse bins, agriculture kit, interior fit-out ipogeo e infrastrutture in espansione.

Le interfacce comuni consentono cambiare L2 e L3 senza cambiare necessariamente L0–L1. Almeno due fornitori per hardware ordinario, CAD sorgente parametrico e possibilità di fabbricazione non additiva.

## 3. Interface Contract (IQB-IF-001) — sperimentale, non strutturale
- **Griglia nominale modulare primaria:** P = 25 mm; taglie involucro 1P=25 mm, 2P=50 mm, 4P=100 mm e pannello 8P=200 mm; sono solo coordinate di allineamento, NON compatibilità a carico.
- **Origine:** asse X lungo l'estruso, Y trasversale, Z normale pannello; unità millimetri; datum A superfici di appoggio, datum B foro di riferimento, datum C asse secondario.
- **Interfaccia prototipo:** piastre a 2 fori e pannelli decorativi con pin di allineamento NON portanti; viti/passanti commerciali o inserti qualificati per fissaggio a telaio, disaccoppiare centraggio e sostegno.
- **Differenziare:** snap non portante, vite a coppia controllata, dado imperdibile, clip sostituibile, cerniera con perno metallico, quick-release industriale certificato dove richiesto; NO aggancio plastico solo per contenimento di persone/carichi.
- **Tolleranze iniziali:** gioco nominale da provare 0,15–0,40 mm secondo geometria/processo/materiale/orientamento; non rappresentano accoppiamenti garantiti. Validazione per lotto con provini a passo distinto e gauge GO/NO-GO.
- **Impermeabilità:** guarnizioni con materiali noti, cordoni e percorsi drenaggio; nessuna tenuta affidata alla porosità FFF. Parete esterna deve essere verificata al vento, acqua e fuoco; no impiego edilizio diretto senza test.
- **Trasporto:** ogni SKU ha involucro massimo stampante, massa, bounding box e contenitore; pezzi piatti e nestable, istruzioni con numerazione, distinta hardware e sequenza reversible.
- **Assemblaggio:** modulare a subassembly; compatibilità fra revisioni solo dichiarata dopo test mating e retrofit.
- **Interfacce impiantistiche:** circuiti acqua, elettricità, telecom e aria compressa restano linee/prodotti qualificati e con identificazione; i connettori IQBRICK possono ordinarne il supporto, non sostituire raccordi in pressione o giunti elettrici certificati.

## 4. Tre modalità di costruzione
### A. Print-only (P): accessori non critici
Parti riparabili su richiesta, micro-supporti, cover, cappucci, dima, gestione cavi, casette meteo non a contatto con alimento. Processi candidati FFF/FDM, SLS/MJF quando geometria/volume lo richiedono.

### B. Hybrid (H): design-printed e capacità ingegnerizzata
Profili di alluminio/strutture metalliche con angolari stampati di centraggio, pannelli 3D a scopo di rivestimento, giunti con bulloneria e spine metalliche dimensionate, telai robot commerciali con carter personalizzati, fence con pali verificati e giunti 3D come accessori. La parte stampata può essere funzionale ma la sua rottura non deve causare perdita di funzione di sicurezza senza specifica qualifica.

### C. Excluded substitution (X): non sostituire con FFF senza nuovo progetto
Travi, telai primari dei container, colonne, opere di contenimento terra, solette interrate, serbatoi a pressione, distributori o componenti food-contact non certificati, ganci di sollevamento, sistemi di ritenzione persone, freni robot, assi robot portanti senza qualifica, attuatori e circuiti safety.

## 5. Mappatura dei sottosistemi IQube → componenti IQBRICK
### 5.1 Container e laboratori
- Interni assemblabili: doghe/pannelli estetici modulari, zoccoli, canaline, supporti rete, pannelli di servizio e portelli non fire-rated.
- Pareti e isolamento: pannelli sandwich standard/commerciali con fissaggi approvati + coperture stampate sostituibili; gli incastri devono essere ispezionabili, impermeabilizzati e non impiegati su partizioni tagliafuoco se non qualificati.
- Livelli e accessi ipogei: cavedi, alloggiamenti sensori, marcatori tubazione e canalette stampate nei locali asciutti; non stampare direttamente la struttura primaria della camera ipogea.
- Modularità geometrica: pannelli 200×200 mm come dimostratore di interfaccia; pannellature industriali reali ottimizzate per costo/m² e tempo assemblaggio, non tappezzate di microscopici pezzi inefficaci.
- Infrastruttura esterna: piedini antivibrazione certificati, telai e staffaggi dimensionati; IQBRICK per schermature e guide, non sostituzione dei supporti critici.
- Pulizia: raccordi smontabili e superfici ispezionabili; eliminare interstizi in aree igieniche a rischio.

### 5.2 Impianto agricolo fico d'India
- Clip etichettatura filare, supporti datalogger, protezioni irrigazione non in pressione, custodie di sensori, guide per tubi, dime per raccolta e cesti componibili non food contact.
- Non forzare i supporti sulla pianta; evitare strozzamento, lesioni e accumulo d'acqua; i materiali esposti a UV e calore devono superare test di invecchiamento.
- La recinzione esterna è un **sistema ibrido**: pali e rete conformi, elementi stampati per guide, clip e copripali. Se deve trattenere persone/animali, resistere a spinta/vento o fungere da parapetto, tutte le connessioni sono sottoposte a dimensionamento/verifica specifici.

### 5.3 Magazzino e movimentazione
- Cassette con griglie modulari, divisori per pezzi, cassetti piccoli, porteetichette e piedini protettivi non portanti.
- Scaffalatura metallica certificata: contorni, guide e portetichette stampati; nessuna dichiarazione di portata dei ripiani stampati senza qualifica.
- Sistemi AGV/AMR: carter, protezione elettronica e alloggiamenti sensori; organi di sicurezza, ruote motrici, freni e componenti portanti verificati separatamente.

### 5.4 WaterHub ed EnergyHub
- **Printables P:** identificatori di tubo, clip di organizzazione, cover, supporti telemetria e canaline non obbligatorie al contenimento antincendio.
- **Hybrid H:** cassette strumentazione con inserti metallici, bracket di montaggio, collettori solo se progettati per pressione/temperatura e certificati per il fluido previsto.
- **X:** vessel pressurizzati, batterie, quadri con specifici requisiti normativi, moduli di sicurezza, componenti a contatto con acqua potabile senza conformità.

### 5.5 Robotica, bracci e end effectors
- Gamme robotiche candidate: (i) *educational/demo* (basso carico, spazio protetto); (ii) end effector industriale su robot certificato; (iii) sistemi robotici nuovi solo dopo iter tecnico-regolatorio completo.
- Print-only candidate: gusci, carter, supporti telecamera, guide cavi, adattatori di presa a basso rischio/forza con verifica.
- Hybrid: dita gripper sostituibili con inserti e sensori, link con rinforzi e cinematica calcolata, cerniere metalliche, riduttori/attuatori commerciali, encoder e freni certificati.
- Esclusi per stampa FFF senza qualifica: robot industriale autonomo con personale vicino, assi dinamici portanti, freni di sicurezza, spine anticaduta e controllo safety PLC.
- Per ogni link: carico nominale + emergenza, momenti, cicli, temperature, orientazione build, deformazione a lungo termine, vita a fatica e test; rischio rottura = fail-safe.
- In spazio sotterraneo, valutare anche ventilazione, vie di fuga, igiene, rumore e guasti; la sola ISO 10218 non copre automaticamente ambienti sotterranei/igienici.

### 5.6 Riciclo e laboratorio di stampa
- Produzione additiva con materiale tracciato; valutare rigenerazione scarti con controllo MFI/umidità/composizione e degrado meccanico.
- Riciclabile **in potenza** non significa ciclo chiuso dimostrato. Quantificare massa di materiale nuovo/riciclato, scarti, consumo macchine, trasporto e fine vita.
- Post-processi: pulizia, finitura, inserimento inserti, ispezione dimensionale, imballaggio, etichettatura QR; tempi e rischio infortuni inclusi.

## 6. Distinte funzionali e formati digitali
**Ogni SKU**: part_id, revision, description, domain, strategy=P/H/X, application, hazard_class, material_candidate, process_candidate, interface, max_envelope_mm, max_mass_g (quando misurata), load_case, acceptance_test, replacement_group, manufacturing_status, supplier_traceability, estimated_print_hours, expected_reuse_cycles (solo prova), end_of_life, ECNs.

**Ogni assembly**: assembly_id, revision, version constraints, bill of material (part_id, qty, fixed hardware & spec), instructions, tools, torque values solo da specifica tecnica, PPE, quality gates, serialization.

**Digital thread**: richiesta → URS → part CAD source → export STEP/STL/3MF → orientation/slicer → spool lot → job trace → inspections → assembly trace → FAT/SAT → maintenance/event → recyclability. L'STL è output geometrico, non la sola fonte di verità. Versioning CAD e configuration management obbligatori.

## 7. Logistica di kit e montaggio sul campo
- Target: pezzi stampabili con macchine disponibili localmente; interfacce a griglia per accoppiare pannelli oltre il volume di stampa.
- **Kit standard** per famiglie: blister/fascette sigillate, scomparti, ID pezzo e revisione, distinta quantità, attrezzi necessari, passaggi assemblaggio, verifica sicurezza.
- Test di trasporto: vibrazione, caduta, polvere, temperatura, packaging riutilizzabile; misurare difetti su campione.
- Il design preferisce *fewer, larger assemblies* dove il numero di giunti incrementa rischio, costo o manutenzione. Non scomporre tutto in pezzi da 25 mm.
- Mantenere interfaccia «biunivoca» a default non adatta a componenti polarizzati: chiavi non simmetriche per impedire montaggi sbagliati.
- Ricambi locali: file firmato, stampa autorizzata in macchina/filamento qualificati, ispezione e rilascio; le revisioni incompatibili devono essere bloccate.

## 8. Prestazioni e acceptance a livello industriale
Senza criteri misurabili l'aggettivo «resistente» non ha significato. Misurare per uso:
- carico massimo, carico di prova, deformazione elastica, slittamento giunti, resistenza estrazione,
- creep a 24h/7d/30d/90d per carichi permanenti, resistenza ciclica e all'impatto,
- ripetibilità dimensionale batch, finitura, stabilità UV/umidità/agenti agricoli,
- temperatura operativa e transitori, comportamento al fuoco secondo destinazione,
- resistenza a pulizia chimica, per food-contact: migrazione, pulibilità e quadro MOCA,
- compatibilità bulloneria, corrosione galvanica, condensa e protezione dall'acqua,
- durata sostituzione singolo componente, tempo montaggio e smontaggio kit,
- LCA kgCO₂eq/assembly e €/anno su vita utile, non riduzione teorica non misurata.

**Regola:** per pezzi critici, qualifica all'intero processo (macchina + materiale + software + parametri + orientazione + post-processing), non soltanto la forma CAD.

## 9. Catalogo delle interfacce approvate (solo concetti)
| Famiglia | Interfaccia | Uso consentito in prototipo | Criticità |
|---|---|---|---|
| IQB-P25 | passo 25 mm, piastre/dime | allineamento e accessori | no carichi |
| IQB-H25 | griglia P25 + profilo metallico | integrazione con telaio idoneo | richiede prova bulloneria e telaio |
| IQB-P50 | pannelli modulari con overlay 50 mm | parete cosmetica smontabile | non load-bearing |
| IQB-TUBE | clip guida tubo non pressurizzato | organizzazione | no giunto idrico |
| IQB-WIRE | clip marcatori cavi | codifica e organizzazione | no sostituzione canalina fire-rated |
| IQB-EOAT | flangia adattamento robot, verificata | soltanto mockup | no robot operativo prima di safety case |

## 10. Rapporto con campus ipogeo Fikalyndia
Trattare l'opera ipogea come sistema edilizio autonomo sotto diritto edilizio/ambientale. I moduli stampabili possono ridurre la complessità degli impianti interni, ma NON dimostrano la convenienza o l'autorizzabilità di scavi sotto l'intero ettaro. Per ogni lotto ipogeo:
- tenuta e struttura primaria progettate separatamente;
- supporti, pannelli, griglie e cablaggi stampati solo dove materiali e risposta al fuoco sono qualificati;
- sostituzione senza compromettere impianti antincendio e ventilazione;
- il costo totale degli attacchi e dei giunti non deve superare l'alternativa prefabbricata convenzionale;
- nessun materiale riciclato di origine ignota negli spazi con requisiti di reazione al fuoco o igienico-sanitari.

## 11. Architettura tecnica software per sviluppo futuro
- **Catalog service:** anagrafe revisioni e materiali, interfacce, alternative e provenienza.
- **Configurator:** carichi/ambiente/funzione → proposte ammissibili, X da escludere, distinta e preventivo.
- **CAD automation:** parametricità FreeCAD/OpenSCAD, input validati, output STEP/3MF dove tool lo supporta.
- **Slicing/print manager:** flotta stampanti, parametri qualificati, spool tracking, controllo qualità (senza sostituire operatori).
- **Digital BOM & MES:** produzione, assemblaggio, no duplicate serial numbers, ricerca recall.
- **ERP/WMS/FarmOS:** ricambi per modulo, costo reale, riordino, manutenzione predittiva dopo raccolta dati.
- **Data governance:** audit trail, signed release, schema versioning, intervallo accettazione, accesso per ruolo.
Nella prima PR vengono implementati solo un catalogo e un prototipo di modello/interfaccia, non l'intera piattaforma SaaS.

## 12. Prima unità produttiva da prototipare
**Demo KIT-A (non strutturale):** pannello 100×100 mm, giunto 25 mm, clip di allineamento, supporto sensore; confronto con clip da ferramenta commerciale. Il kit deve essere assemblato da una persona senza utensili specialistici ma non deve sostenere persone, liquidi pressurizzati o protezioni macchine.

**Dimostratore KIT-B (ibrido):** 2 pannelli di tamponamento di una struttura profilata in alluminio con bulloneria commerciale; misurare montaggio ripetuto, deformazione termica, vibrazione e uso outdoor solo dopo test.

**Dimostratore KIT-C (robotica):** guscio/link ornamentale e dita gripper prototipo di laboratorio a forze basse, su banco chiuso e testato. Non dichiarare portata o velocità per impiego operativo.

## 13. Sicurezza e conformità da includere nei dossier
- ISO/ASTM 52900:2021 terminologia; ISO/ASTM 52920:2023 qualificazione di processo produzione additiva.
- Reg. UE 2024/3110 sui prodotti da costruzione: identificazione famiglia prodotto, dichiarazioni e requisiti applicabili; non è via automatica per conformità della struttura.
- Reg. UE 2023/1230 sulle macchine (applicazione generale dal 20 gennaio 2027); ISO 10218-1/2:2025 per i robot industriali nell'ambito di applicazione; ISO 14120:2015 per ripari di macchine.
- MOCA: Reg. CE 1935/2004 + Reg. CE 2023/2006 + Reg. UE 10/2011 e successive modifiche per plastiche quando applicabile.
- Disegno/interazione con impianti strutturali/antincendio/edilizia: progettisti abilitati e norme di prodotto specifiche.
I riferimenti sono principi di compliance, non dichiarazioni di conformità o testo completo degli standard.

## 14. Definizione di completamento (DoD)
- **D0**: catalogo con ogni SKU classificato P/H/X, blocco informatico su X → stampa sostitutiva, test automatici e CAD prototipo senza ambiguità.
- **D1**: tre kit stampati realmente, tracciamento lotti, accoppiamento 95%+ (obiettivo, non risultato), ispezione e istruzioni.
- **D2**: prove ambientali e ripetibilità per materiali, costi reali e comparativa con ricambi commerciali.
- **D3**: documentazione e prove safety nel contesto d'uso, classificazione legale per prodotto; nessun claim industriale non supportato.
- **D4**: progetto pilota Fikalyndia con ROI misurato, tempo di sostituzione, rifiuti evitati e manutenzione registrata.

## 15. Sviluppo della proprietà intellettuale
Progettare interfacce originali; verificare brevetti, design, marchi e freedom-to-operate prima della commercializzazione. «LEGO-like» è un riferimento concettuale soltanto; la piattaforma IQBRICK non deve usare loghi o presentarsi come prodotto ufficiale LEGO. Tenere separati repository CAD open e file proprietari con licenze esplicite, governance delle licenze dei modelli importati.
