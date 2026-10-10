# IQUBE × FIKALYNDIA — MASTERPLAN INDUSTRIALE CORRETTO v2.0
## Lotto di 1 ettaro: fico d'India in superficie, moduli ipogei multilevel condizionati
**Data:** 10 ottobre 2026. **Stato:** prefattibilità con assunzioni e decision gate; NON progetto edilizio esecutivo, perizia geologica, autorizzazione o promessa di risultato economico.

**Documenti di riferimento:** documento originale immutato [Mr Vinx IQube.docx](../incoming/Mr%20Vinx%20IQube.docx); [Fikalyndia Master v2.2](../master/FIKALYNDIA_Master_Project_v2.2_2026-10-07_ESTRAZIONE_TESTUALE.md), in particolare fasi 0–4, Tavole 31–37 e Tavola 35 "Sviluppo ipogeo". Modello parametrico: [engineering/iqube_one_hectare_model.py](../../engineering/iqube_one_hectare_model.py).

**Regola primaria:** la coltivazione, la trasformazione, la conservazione, la sicurezza e la vendita del **fico d'India** consumano per primi tutte le risorse e tutto il budget. Nuove colture, idroponica commerciale, chimica fine, bioraffineria, biogas, idrogeno, distillazione e robotica non ottengono CAPEX se non superano decision gate misurabili e non competono con il business primario.

### 0. Decisioni irrevocabili di impostazione
1. Il terreno ha **10.000 m² catastali di superficie lorda dichiarata**. Mancano perimetro, quote, mappale, proprietà, vincoli, suolo, falda, stato agronomico, accessi e distanze.
2. L'ettaro in superficie rimane prioritariamente destinato a *Opuntia ficus-indica*. NON è corretto promettere simultaneamente 10.000 m² netti di coltivazione e accessi, vie di esodo, pozzi aria, rampe di mezzi, drenaggio, cabine e impianti sulla stessa superficie senza sottrarne gli ingombri.
3. Lo spazio sotto l'ettaro è una **opzione di espansione verticale condizionata**: geometricamente fino a 10.000 m² lordi per orizzonte, ma superficie legalmente e strutturalmente utilizzabile = **ignota** finché non viene completata la prefattibilità sito-specifica.
4. Non impiegare container marittimi standard come muri di sostegno del terreno o solette portanti dell'oliveto/cactus. Utilizzarli, se conveniente, solo come moduli interni rimovibili, a fronte di una struttura esterna ingegnerizzata in calcestruzzo/acciaio impermeabilizzata e dimensionata secondo progetto.
5. Distinguere rigorosamente **volume interrato**, **locale di lavoro interrato**, **locale tecnico accessibile solo per manutenzione**, **serbatoio**, **deposito di alimenti**, **cella frigo**, **impianto alimentare**: non condividono automaticamente le stesse regole.
6. Niente assunzione di indipendenza energetica/idrica al 100%, di resa per ettaro garantita, di recupero reflui universale, di ROI assicurato o di riduzione consumi senza baseline.
7. Fase agevolata da €50.000 del Master Fikalyndia **immutata**: la produzione agricola primaria è distinta dalla trasformazione. Nessuna escavazione multilevel è finanziata automaticamente dal voucher.

### 1. Valutazione agronomica del lotto
La FAO descrive impianti per frutto con sesti 4–5 m fra file e 2,5–3 m sulla fila; 4×2,5 m = 1.000 piante/ha e 5×2,5 m = 800 piante/ha per superficie interamente impiantata. Il sesto effettivo dipende da cultivar, allevamento, meccanizzazione, pendenze, irrigazione e perimetro. Fonte: https://www.fao.org/4/y5182e/y5182e08.htm

Non si assume che il terreno sia già piantumato o in piena produzione. Occorre sopralluogo: rilievo vegetazione, varietà, età, stato sanitario, impollinazione, fertilità, infiltrazione, erosione, portanza, viabilità e disponibilità d'acqua. Se esiste un impianto consolidato, qualunque escavazione sotto le radici o deviazione di ruscellamento è vietata in via progettuale fino a dimostrazione del mantenimento della produttività.

**Budget di suolo indicativo, non layout catastale né concessione edilizia:**

| Superficie | m² | Funzione | Criticità da verificare |
|---|---:|---|---|
| Coltivazione con filari e spazio di manovra agronomico interno | 8.700 | produzione prioritaria | layout per specie, bordure, macchine, falda |
| Percorsi permeabili e accessi agricoli comuni | 650 | manutenzione e raccolta | non impedire aerazione e captazione terreno |
| Servizi tecnici superficiali | 250 | reti, pozzetti, ventilazione e allacci | titolo, impatto sul suolo |
| Piazzola logistica/carico | 250 | ritiro frutti e consegne | semirimorchi e antincendio possono richiedere più spazio |
| Raccolta meteoriche, fascia di sicurezza/biodiversità | 150 | drenaggio e protezione | non è un dimensionamento idraulico |
| **Totale** | **10.000** | bilancio chiuso | da ridisegnare con CAD e autorizzazioni |

Se le esigenze logistiche richiedono più di 250 m² si devono ridurre altre superfici oppure impiegare un hub off-site, senza inventare spazio. La geometria 100×100 m è unicamente riferimento per scala; la sagoma reale non è conosciuta.

Sesto 5×3 m su 8.700 m² = **580 posizioni teoriche**. I margini e i vincoli possono abbassare il numero; non equivalgono a 580 piante produttive attuali.

### 2. Tre scenari di resa, senza predizioni fittizie
**Ipotesi illustrate a regime**: 5/10/20 tonnellate di frutto fresco per ettaro di superficie netta produttiva; NON sono rese misurate né contratti di approvvigionamento. 0,87 ettari agricoli effettivi restituiscono 4,35/8,70/17,40 t annue. Considerare anche zero raccolto, eventi estremi e anni di entrata in produzione.

| Scenario | Kg frutto proprio/anno | 75% raccolto in 40 giorni: kg/giorno | Prodotto ipotetico al 70%: kg/anno |
|---|---:|---:|---:|
| Avverso | 4.350 | 81,56 | 3.045 |
| Centrale | 8.700 | 163,13 | 6.090 |
| Alto | 17.400 | 326,25 | 12.180 |

Questi sono **bilanci di scala**, non promesse agronomiche. I 40 giorni e il 75% sono ipotesi di stress stagionale modificabili; occorrono calendario colturale locale, raccolta e prezzi per cultivar, inventario colture, scarti e conferimenti.

**Conclusione di dimensionamento:** il solo ettaro non richiede il complesso IQube da milioni di euro né un impianto da 150 t/anno. Una micro-linea adattabile da circa 50–150 kg/h nominali può essere candidata alla richiesta di offerta, non ordinata, solo dopo prove di processo. Il modello-base testa 100 kg/h × 6 ore produttive/giorno × OEE 65% = 390 kg/giorno teorici; una finestra di picco da 326 kg/giorno rientra nell'ipotesi, ma richiede manutenzione, HACCP, logistica e prove su frutti reali.

Le quantità conferite da altri coltivatori costituiscono un volume industriale **separato**: accettabili solo con LOI/contratti, specifiche di qualità, costo di acquisto, continuità e capacità di vendita finali. Non contare due volte prodotto interno ed esterno.

### 3. FIKALYNDIA first: filiera reale e zoning funzionale
Flusso unidirezionale verificabile:
1. Programma campo, sensoristica minimale, DPI per raccolta e gestione spine/glochidi.
2. Raccolta, contenitori igienici, registrazione lotto/data/parcella.
3. Accettazione a livello superficie, pesatura, controllo anomalie, eventuale selezione.
4. Stoccaggio molto breve del fresco secondo temperatura e shelf life validate, NON lunga permanenza ipogea non refrigerata.
5. Lavaggio controllato e preparazione; separazione polpa/semi/buccia, rese di massa misurate.
6. Produzione iniziale prioritizzata dal Master Fikalyndia (purea, conserve, semilavorati B2B, successive linee se validate).
7. Trattamento termico/altro processo di conservazione validato, igienizzazione, confezionamento e codifica del lotto.
8. Controllo CCP/OPRP secondo analisi dei pericoli, rilascio lotto e registrazione tracciabilità.
9. Deposito secco o freddo con FEFO e conservazione verificata; spedizione B2B/D2C.
10. Recupero semi/bucce solo se legalmente e igienicamente separabili; successiva valorizzazione previa vendita test e business case.
11. Acque di lavaggio e CIP: misura, separazione, trattamento e scarico conforme; niente ricircolo alimentare senza validazione.

Produzione e banchina restano **preferibilmente in superficie** o in un piccolo fabbricato esistente idoneo, con impianti ipogei destinati principalmente a immagazzinamento selettivo, eventuali serbatoi e distribuzione reti non pericolose. In assenza di titolo per fabbricati sul terreno agricolo, elaborare in alternativa un hub di trasformazione off-site in area idonea; il lotto resta il nodo agricolo e sensoristico.

### 4. Filosofia dei moduli: standard funzionali, non scatole standard a tutti i costi
**Modulo M0 – agronomia**: sensori meteo e umidità, contalitri, registrazione trattamenti e raccolta; area terra senza cementificazione estesa.
**Modulo M1 – ricezione e preparazione**: area igienica di ingresso/sporco, pesatura, controllo materia prima, accesso veicoli esterno.
**Modulo M2 – food line**: macchine dimensionate su kg/h reali, lavaggio, selezione, separazione, eventuale pastorizzazione, riempimento, cleaning CIP; separazione pulito/sporco.
**Modulo M3 – QC base**: Brix, pH, temperatura, pesatura e campionamenti; microbiologia affidata a laboratorio competente.
**Modulo M4 – conservazione/WMS**: magazzino finito in condizioni validate, inventario/FEFO, registri lotti, allarmi.
**Modulo M5 – utilities**: acqua, elettricità, riscaldamento/raffreddamento, compressori; preferibilmente locale ispezionabile esterno e condiviso.
**Modulo M6 – scarti e R&D**: frazionamento prova semi/buccia, stoccaggi separati, verifica sottoprodotto-rifiuto, chimica separata da food.
**Modulo M7 – ipogeo**: camere modulari asciutte, accessi e distribuzioni progettati su una struttura portante autonoma, da realizzare solo dopo i gate.
**Modulo M8 – nuovi prodotti/colture**: disattivato fino a saturazione processi Fikalyndia e analisi di marginalità incrementale.

Per ogni modulo: scheda requisiti URS → layout → tecnologie alternative → bilancio → HAZID → CAPEX/OPEX con RFQ → permessi → FAT/SAT → KPI → acceptance.

### 5. Ipogeo multilevel: massimizzare la disponibilità, non scavare alla cieca
La superficie lorda massima geometrica teorica per un piano sotto il lotto è 10.000 m², ma questo non è un diritto edificatorio. Gli ingombri di sostegni, distanze dai confini e fondamenta, parcheggi, rampe, pozzi di ventilazione, accessi, idraulica, radici e fasce di protezione riducono l'utilizzabile. Le autorità potrebbero non consentire alcun volume ipogeo produttivo.

**Configurazione proposta per gate, dimensioni indicative e NON autorizzate:**

| Stadio | Involucro ipogeo aggiuntivo | Impiego prioritario | Presupposto |
|---|---:|---|---|
| U0 | 0 m² | hub alimentare esterno e opzioni superficie | validazione produzione e mercato |
| U1 | 150–300 m² lordi di prova, lato accessi | storage secco finito, reti non pericolose, eventuale test climatico | rapporto geologico+geotecnico, titolo e ΔNPV > 0 |
| U2 | +250–500 m², porzione contigua | capacità logistica o celle secondo domanda misurata | saturazione U1, test radon/acqua, ROI incrementale |
| U3 | +500–1.000 m² e/o **secondo livello parziale** | infrastrutture logistiche avanzate ad alta rotazione | progetto strutturale e incendio multilevel, margini e utilizzazione |
| U4 | ulteriore ampliamento verso la superficie potenzialmente utilizzabile dell'ettaro | solo capacità realmente necessaria a scala industriale | tutte le verifiche rinnovate, senza limiti dimensionali presunti |

Le quote non sono autorizzazioni, impegni di costruzione o obiettivi obbligatori. Se una delle opzioni non supera un gate, fermarla e preferire prefabbricato in superficie oppure logistica conto terzi.

**Masterplan di espansione sotterranea:** predisporre, solo a valle di fattibilità, un **corridoio tecnico principale** modulare con nodi futuri; ogni camera è un compartimento isolabile con passaggi orizzontali, drenaggi, sensori, ventilazione ed esodi verificati. Gli innesti sono predisposti senza costruire oggi i volumi futuri. Garantire sempre manutenzione di tubazioni e cablaggi senza scavare la coltivazione.

**Copertura coltivabile strutturale:** il sovraccarico statico da terreno saturo vale approssimativamente profondità × peso per unità di volume. Esempio non progettuale: 1,5 m × 20 kN/m³ = **30 kN/m²**, prima di carichi coltura, macchine, acqua, neve, azioni sismiche, spinta laterale e combinazioni di verifica. Questo dimostra perché è improprio appoggiare un frutteto su un tetto di container commerciale. Profondità effettiva di terreno vegetale, sviluppo radicale, sostenibilità agronomica e impermeabilizzazione sono oggetto di progettazione integrata.

**Movimenti terra:** una camera ipotetica 300 m² × 4 m = 1.200 m³ in situ; con rigonfiamento 1,3 sono 1.560 m³, cioè circa 104 viaggi in uscita con camion da 15 m³, non conteggiando accessi/rampe/fondazioni. Scavo di 10.000 m² × 4 m = 40.000 m³ in situ (circa 52.000 m³ da trasportare nell'ipotesi 1,3). Questo intervento minaccerebbe profondamente la continuità agricola e richiederebbe una valutazione economica ambientale e di traffico dedicata.

### 6. Accessi e sequenziamento delle opere
Prima misure topografiche, geologiche e agronomiche. Verificare se si può realizzare un primo comparto dal confine o dalla fascia servizi senza intaccare radici e stabilità di piante esistenti. Se la coltura è già presente, usare metodologia costruttiva con impatto radicale misurato, oppure considerare un sito produttivo esterno; non pianificare demolizione/reimpianto tacitamente.

L'accesso persone non può dipendere dal solo montacarichi. Servono esodi separati, compartimentazione e sistemi antincendio progettati. Rampa merci veicolare solo se la geometria e gli ingombri risultano sostenibili; altrimenti magazzino di superficie con trasferimenti limitati via montacarichi tecnici. Dimensionare le rampe sulle pendenze e sui mezzi reali, non su immagini.

### 7. Impianti idrici: WaterHub proporzionato
Il WaterTech IQube da €930.000 e 45 m³ di accumulo non è motivato dal solo frutteto/impianto microfood. Le qualità d'acqua differenziate sono necessarie, ma NON richiedono automaticamente osmosi inversa multistadio, acqua WFI, AWG da migliaia di litri/die o perfetto ciclo chiuso.

Schema consigliato:
- Acqua di processo alimentare: fonte idonea e controllo ai requisiti per produzione; serbatoio tamponamento SOLO se la continuità dei servizi lo richiede, senza ristagno.
- Acqua irrigua: contatore dedicato e eventuale riserva per soccorso idrico, definita dal fabbisogno agronomico e bilancio stagionale, non dal marketing.
- Acqua tecnica: lavaggi o raffreddamenti non a contatto solo dove segregazione e approvazione consentono; blocco fisico contro i riflussi.
- Reflui: separazione di primo lavaggio, CIP e processi; caratterizzazione COD/BOD/sali/microbiologia; prediligere smaltimento/trattamento autorizzato o accordi esterni finché il recupero interno non ripaga l'impianto.

Caso parametrico: 250 m² di coperture idonee, 600 mm pioggia/anno ipotizzata e coefficiente di raccolta 70% danno **105 m³/anno teorici**, non domanda garantita né risorsa disponibile durante l'estate. La pioggia che infiltra nel terreno del fico d'India NON è automaticamente acqua da sottrarre al suolo per farla scorrere in cisterna. Occorrono curve mensili, qualità e diritti di captazione.

Il rapporto esemplificativo di 5 L/kg frutto processato produce **43,5 m³/anno di acqua variabile di processo** nello scenario centrale, esclusi CIP, pulizia, personale, evaporazione e altri usi. Non usare il rapporto come standard normativo o preventivo. Aumentare o ridurre solo sulla base di prove e specifiche macchinari.

L'acqua recuperata da condense non è per definizione potabile. I reflui industriali non possono essere riutilizzati in agricoltura invocando genericamente il Reg. (UE) 2020/741, che riguarda specificamente il riuso di reflui urbani trattati per irrigazione agricola e impone permessi e piani di rischio quando applicabile.

### 8. Energia e climatizzazione
Il PowerHub originale da €1.725.000, 120 kWp "su un container", biogas da 50–80 m³/die per 25 kWe continui, idrogeno a 350 bar, fuel cells e 800 kWh per cinque giorni viene **scartato come specifica esecutiva**. In prima fase usare:
- fornitura elettrica affidabile e misuratore bidirezionale se previsto;
- sotto-contatori su ogni linea, datalogger e allarmi;
- recupero calore frigoriferi e pompe di calore se simultaneità termica utile;
- illuminazione efficiente e carichi commutabili;
- studio di 10–40 kWp su superficie disponibile qualificata solo con calcolo ombre, inclinazioni e fattori reali, non promessa di installazione;
- BESS solo se tariffe, potenza di picco, continuità e costi lo giustificano;
- UPS selettivo su controllo e sicurezza con autonomia progettata sui carichi critici, senza alimentare automaticamente l'intera fabbrica.

Assunzione illustrativa del modello: 250 m² copertura * 210 Wp/m² * 75% area utilizzabile = **39,375 kWp STC**. Questo dato NON equivale a energia annua né implica che la copertura sia edificabile o disponibile. Non coprire la parte superiore con pannelli che tolgono luce alle piante senza LCA/agronomia.

L'effetto termico dell'ipogeo è da **simulare**: maggiore inerzia del terreno, ma servono ventilazione meccanica, deumidificazione, radon mitigation, isolamento, gestione perdite e controllo falda. La cella fredda deve comunque produrre freddo. Un laboratorio agricolo totalmente illuminato con LED deve dimostrare un vantaggio sul costo dell'energia per kg di prodotto, rispetto a serra o campo naturale.

**Biomassa:** la massa di frutti, pale, bucce e residui agricoli disponibile nell'ettaro va pesata e classificata; valutare servizi di co-digestione esterni. Nessun digestore, gasificatore o produzione di idrogeno installati prima di bilanci dell'energia della biomassa, qualità feedstock, autorizzazioni e redditività indipendenti. L'eventuale calore di scarto si usa alla temperatura corretta senza convertire ogni unità termica in "energia recuperabile" universale.

### 9. Freddo e magazzino: ottimizzare i giorni inventario
Tre stock separati: (a) fresco, alta deperibilità e rotazione veloce; (b) semilavorati, temperatura/shelf-life definita dal processo; (c) confezionati finiti, FEFO, temperatura e umidità da specifica del prodotto. Per il frutto fresco **non** dimensionare il deposito moltiplicando il picco per 30 giorni senza verificare shelf-life e scarto.

Il WMS deve includere codice lotto, origini agricole, produttore, campionamenti, resa, trasformazioni, non conformità, scadenza, posizione, temperatura, resi e recall drill. QR/GS1 e barcode prima di RFID/RTLS/AGV; robotica in presenza di ore/uomo realmente recuperabili.

Preferenza sito: ricezione e spedizione in superficie; deposito finito compatibile in ipogeo SOLO se risulta meno oneroso, tenendo conto della movimentazione verticale, accessi e ventilazione. Per volumi modesti il contratto con un magazzino conto terzi può battere la costruzione in sito.

### 10. Audit economico vincolante e non doppio conteggio
Nel sorgente IQube: 120.000 piantine × €0,25–0,45 = **€30.000–54.000**, non €300.000–540.000. I costi dichiarati di €205.000/anno non sono coperti da tali ricavi. Gli altri business case dipendono da prezzi, volumi, costi finanziari e disponibilità di incentivi non verificati.

Nel modello base per Fikalyndia:
- Fico d'India di proprietà: input centrale 8.700 kg/anno (ipotesi di resa).
- Output alimentare vendibile al 70%: 6.090 kg/anno (ipotesi, cambia con SKU).
- Prezzo netto ipotetico €5/kg prodotto; ricavi **€30.450/anno**.
- Costo opportunità/trasferimento frutto €0,80/kg raw = €6.960.
- Costo variabile processo+confezione €1,40/kg output = €8.526.
- Costi fissi cash ipotetici €24.000/anno.
- Margine operativo illustrativo prima di ammortamenti, interessi, imposte e CAPEX = **–€9.036/anno**.

I prezzi NON sono listini osservati. La trasformazione da un unico ettaro, con i parametri scelti, può quindi essere **economicamente insufficiente**: risolvere tramite riduzione dei fissi/outsourcing, mix prodotti ad alto valore verificato, contratti di conferimento esterno e maggiore rotazione; non tramite fabbrica ipogea sovradimensionata.

La contribuzione unitaria lorda prima dei fissi è: 0,70 × (€5–€1,40) – €0,80 = **€1,72/kg di materia prima**. Break-even operativo ipotetico a €24.000/€1,72 = **13.953,49 kg/anno di materia prima**, esclusi ammortamenti, interessi e imposte. Il livello centrale proprio di 8.700 kg è insufficiente di circa 5.253 kg. Ciò NON significa che acquisire volumi terzi sia già profittevole: diverso prezzo di acquisto e diverso mix modificano la contribuzione.

La domanda Fikalyndia e la capacità di vendita devono essere provate **prima** del CAPEX esteso, con listini effettivi e prove di riordino.

### 11. Business case incrementale dell'ipogeo
Confrontare obbligatoriamente:
A. Lavorazione e storage su sito esistente fuori terra;
B. Prefabbricato in superficie nello stesso lotto, se urbanisticamente ammissibile;
C. Mini-ipogeo 150–300 m²;
D. Ipogeo modulare multilevel;
E. Outsourcing servizi e cold chain a operatore terzo.

Per C e D:
- ΔCAPEX = (scavi, sostegni, membrane, antincendio, impianti, montacarichi, accessi, monitoraggi, decommissioning) – CAPEX dell'alternativa comparabile.
- ΔBeneficio annuo lordo = costi logistici eliminati + spazi alternativi evitati + minori consumi reali + margine incrementale di ordini *effettivi* + minor scarto osservato.
- ΔOPEX = ventilazione, pompaggio acque, illuminazione, deumidificazione, manutenzione sistemi, controlli radon, personale e assicurazioni addizionali.
- Payback semplice = ΔCAPEX / (ΔBeneficio – ΔOPEX), solo se denominatore >0. In aggiunta: NPV, IRR, DSC/DSCR, prove di sensitività e worst case.

**Stress test puramente ipotetico**: extra CAPEX ipogeo €400.000; benefici €20.000/anno e maggiori OPEX €8.000/anno: vantaggio netto €12.000/anno, payback semplice **33,33 anni**, quindi **NO-GO** su un limite investor di 12 anni. Per rispettare 12 anni occorrerebbe un beneficio lordo incrementale documentato di almeno **€41.333/anno**, e resterebbero i gate normativi e i costi di capitale. Non sono prezzi di mercato o stime del sito.

**Vincolo contrattuale**: una valutazione "conveniente" non è sufficiente; il progetto deve avere rischi di costo, riserva imprevisti, domanda e sicurezza tali che lo scenario negativo non minacci il business di trasformazione alimentare.

### 12. Sicurezza, norme, autorizzazioni e vincoli: gate a due livelli
**Livello giuridico sito**: catastale, titolo di disponibilità, certificato di destinazione urbanistica, PUG/PRG comunale, PPTR, PAI/PGRA, vincoli idrogeologici, paesaggistici, beni e cavità, rete falda, scarichi, radon, protezione di terreni agricoli, normativa edilizia e geotecnica. Scavare sotto terreno agricolo non aggira limiti di destinazione d'uso/volumetria. Senza coordinate/particelle non si può attestare l'autorizzabilità.

**Livello lavoro e prodotto**:
- Art. 65 D.Lgs. 81/2008: uso lavorativo di locali sotterranei o semisotterranei soggetto alla disciplina e alle condizioni specifiche, incluse comunicazioni INL e compatibilità dei titoli edilizi, quando applicabile.
- Normativa radon vigente e prescrizioni della Puglia, misura e mitigazione.
- Reg. CE 852/2004: igiene locali, layout, prevenzione contaminazioni, acqua e locali condizionati; Reg. CE 178/2002: tracciabilità e sicurezza alimentare.
- D.Lgs. 18/2023: acqua destinata al consumo umano; Reg. (UE) 2020/741 soltanto per i casi nel suo perimetro.
- Disciplina prevenzione incendi, attività soggette, rischio elettrico, gas, pressione, movimentazione, soccorso, vie d'esodo e impianti.
- Conformità dispositivi/macchine, aspetti collegati al Reg. UE 2023/1230, sicurezza funzionale, CE e installazione.

No CO₂ arricchita, ozono, alte pressioni, gas, idrogeno, ATEX e laboratori con solventi condivisi con food o collocati in ipogeo occupato senza valutazioni separate, tecnologia pertinente e permessi.

### 13. Pianificazione progressiva (milestone, non scadenze certe)
**Gate G0 – titolo e suolo (prima di progettare lo scavo):** particella e cartografia, destinazione, geologia, idrogeologia, survey piante, rilievo topografico e rischi, alternative fuori terra. Output: site due diligence.
**Gate G1 – produzione agricola:** censimento piante, biomassa e qualità, analisi acqua, curva stagionale, rese misurate; niente produzione acquisita senza evidenze.
**Gate G2 – domanda:** due SKU alimentari sicuri e validati, prezzo unitario reale, prime vendite e riordini; capacità produttiva programmata.
**Gate G3 – contratto di servizio vs CAPEX:** RFQ per outsourcing, microprocessing, service area e freddo; confronto TCO completo.
**Gate G4 – volume ipogeo U1:** solo quando layout, edificabilità, sicurezza, suolo, rischi falda, LCC e modello economico hanno pareri e dati a supporto; no scavi prima del gate.
**Gate G5 – espansione U2/U3:** saturazione documentata, convenienza del nuovo volume e nessun peggioramento della coltivazione sul tetto.
**Gate G6 – nuove colture:** saldo capacità positivo nel core, clienti, margine netto positivo dopo costo opportunità del terreno, acqua/energia e personale. Colture specializzate non sostituiscono l'Opuntia sul tetto senza decisione esplicita e nuova valutazione.
**Gate G7 – R&D/bioraffineria:** natura giuridica di sottoprodotti/reflui, mercati di output, prove pilota, permessi separati e finanziabilità.

### 14. Digital stack minimo e separazione safety/AI
- Tracciabilità campo → raccolta → ricezione → lotti → processo → controllo qualità → magazzino → ordine.
- FarmOS/ERP/WMS condividono ID lotti e registri immodificabili o con audit trail; non blockchain obbligatoria.
- PLC e circuiti di sicurezza indipendenti da cloud, modelli AI o telemetria.
- Data provenance, calibrature, allarmi persistenti offline, backups e recovery test, segregazione IT/OT.
- Analytics per kWh/kg, m³/kg, resa, scarto, lotti rifiutati, tempi di ciclo, margine/kg e portafoglio ordini; niente dati fittizi.
- Autorizzare automazioni a impatto sui processi soltanto dopo FAT/SAT, fail-safe e prova con personale.

### 15. KPI prioritari e DoD
KPI coltivazione: m² realmente coltivati, piante produttive, kg raccolti, resa per pianta, grado Brix, scarti e costo/kg frutto.
KPI food: resa prodotto vendibile, kg/h netti, tempi CIP, temperatura lotto, conformità HACCP, kWh/kg, L/kg, scarti, shelf-life verificata.
KPI economicità: ricavo netto/kg, contribuzione/kg, saturazione settimanale, riordini, DSO, stock aging, margine per SKU, cassa a 13 settimane.
KPI ipogeo: infiltrazioni/anno, radon misurato, umidità, energia HVAC/m², accessi, incidenti e near-miss, tempo di uscita progettuale, fermate allagamento, TCO €/pallet/giorno.
DoD fase 0: produzione reale e vendite con lotti rintracciabili, senza dichiarare operativi gli spazi futuri.
DoD gate U1: localizzazione autorizzabile, verifiche antincendio e radon, relazione geotecnica firmata, costo totale, via di esodo, collaudi, scenario avverso, migliore alternativa ed evidenza economica.
DoD nuova coltura: coltura compatibile, prove almeno stagionali pertinenti, domanda pagante, marginalità dopo costi condivisi, nessuna interferenza con il core.

### 16. Documenti necessari prima di autorizzare lavori
Rilievo e georeferenziazione, CDU, PPTR/PAI, relazione botanica/agronomica, piano delle interferenze radicali, geologia/geotecnica/sismica, falda e idrologia, studio fattibilità urbanistica, masterplan aree/viabilità, URS food, layout HACCP, process flow diagram, bilancio massa/acqua/calore, analisi carichi elettrici, schemi idrico/termici, studio antincendio/esodo, confronto scenari e analisi finanziaria risk-adjusted, richieste d'offerta firmate.

### 17. Fonti verificabili e limiti
- FAO: https://www.fao.org/4/y5182e/y5182e08.htm — sesti di impianto, dati di riferimento NON locali.
- Invitalia, attività Resto al Sud 2.0: https://www.invitalia.it/incentivi-e-strumenti/resto-al-sud-20/cosa-si-puo-fare
- Invitalia, spese Resto al Sud 2.0: https://www.invitalia.it/incentivi-e-strumenti/resto-al-sud-20/spese-ammissibili
- PPTR Puglia: https://pugliacon.regione.puglia.it/web/sit-puglia-sit/pptr-piano-paesaggistico-territoriale-regionale
- PAI e rischio idraulico Puglia: https://www.distrettoappenninomeridionale.it/piano-stralcio-assetto-idrogeologico-rischio-idraulico/uom-regionale-puglia-e-interregionale-ofanto/
- Art. 65 D.Lgs.81/2008: https://www.normattiva.it/uri-res/N2Ls?urn:nir:stato:decreto.legislativo:2008-04-09;81~art65
- Nota INL 811/2025: https://www.ispettorato.gov.it/files/2025/01/inlavoro.INL-DCVIG.REGISTRO-UFFICIALEU.0000811.29-01-2025-1.pdf
- Radon ARPA Puglia: https://www.arpa.puglia.it/pagina3040_legge-regionale-radon.html
- Reg. (CE) 852/2004: https://eur-lex.europa.eu/eli/reg/2004/852
- Reg. (UE) 2020/741: https://eur-lex.europa.eu/eli/reg/2020/741/oj/eng

**Conclusione esecutiva di prefattibilità:** il campus sotterraneo **resta un'opzione strategica**, non un presupposto finanziario o urbanistico. La prima priorità è misurare la redditività della filiera Opuntia su un ettaro e completare la trasformazione con infrastrutture proporzionate. Ogni modulo futuro acquista il diritto a essere progettato e finanziato soltanto attraverso gate quantitativi e giuridici.
