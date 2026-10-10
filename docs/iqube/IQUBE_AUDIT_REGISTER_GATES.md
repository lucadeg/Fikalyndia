# IQUBE × FIKALYNDIA — Registro correzioni, rischi e decision gate
Data: 10/10/2026. **Sorgente invariato:** [Mr Vinx IQube.docx](../incoming/Mr%20Vinx%20IQube.docx). **Revisione:** [Masterplan 1 ha](IQUBE_FIKALYNDIA_1HA_MASTERPLAN_v2.md).

Convenzioni: **BLOCKER** impedisce la progettazione/costruzione/decisione di investimento; **HIGH** causa possibile perdita economica o rischio operativo; **MED** richiede verifica tecnica. Stato "OPEN / PROPOSTA" = NON risolto nel mondo reale; "CORRETTO NEL MODELLO" = logica e calcolo ridisegnati, non impianto costruito. I valori del sorgente sono dichiarazioni originali, non preventivi validati.

## A. Criticità documentali e aritmetiche

| ID | Severità | Osservazione nel sorgente IQube | Correzione/criterio oggettivo | Stato |
|---|---|---|---|---|
| IQ-001 | BLOCKER | 120.000 piantine/anno × €0,25–0,45 riportate come €300–540 mila/anno | Il ricavo corretto è €30–54 mila/anno; rifare P&L, confrontare €205 mila OPEX indicati | CORRETTO NEL MODELLO |
| IQ-002 | BLOCKER | Irrigazione, semina, QC, robotica, HVAC in un solo 40' HC da 28 m² | CAD 1:50, sagoma apparati, manutenzione, flussi sporco/pulito, uscite, accessibilità | OPEN / PROPOSTA |
| IQ-003 | BLOCKER | Somma zone A–D 3+3,5+2,5+3 = 12 m su 12,03 m interni | Mancano pareti, filtri, accessi e tolleranze: ridistribuire in moduli diversi | CORRETTO CON APPROCCIO MULTIMODULO |
| IQ-004 | BLOCKER | 60 kWp FV dichiarati sul tetto della camera di germinazione singola | Verificare m² STC: tetto 40' ≈ 30 m² lordi, non basta | CORRETTO NEL MODELLO |
| IQ-005 | BLOCKER | PowerHub: 120 kWp su tetto da 180 m² più 35 kWp pareti | Ricalcolo Wp/m² + ingombri; usare coperture reali o aree esterne autorizzabili | CORRETTO NEL MODELLO |
| IQ-006 | BLOCKER | PowerHub contenitore 4,5 m con livelli complessi e produzione biogas/H2 | Progettazione edificio dedicato, separazione antincendio, sezioni e manutenzione | OPEN / PROPOSTA |
| IQ-007 | BLOCKER | WaterHub 4,0+2,0+2,3 = 8,3 m di livelli in contenitore alto 4,5 m | Rigettare impilamento; riformulare moduli di trattamento orizzontali | CORRETTO CON APPROCCIO MULTIMODULO |
| IQ-008 | BLOCKER | WaterHub 45 m³ serbatoi/45 t acqua nel modulo | Fondazioni e volumi su progetto strutturale; preferire serbatoi fuori dal container | OPEN / PROPOSTA |
| IQ-009 | BLOCKER | Magazzino 2.400 posti pallet in 180 m² e altezza 9,5 m | Verificare capacità da dimensioni pallet, rack, uscite, corsie e mezzi | OPEN / PROPOSTA |
| IQ-010 | BLOCKER | 3.600 cassetti 600×400×300 mm = 259,2 m³ solo di volumi nominali | Con altri pallet e movimenti supera la capienza utile proposta | OPEN / PROPOSTA |
| IQ-011 | HIGH | WaterTech AWG fino a 2.000 L/die, 5.000 L/die a 20% RH | Bilancio psicrometrico, temperatura/UR mensili, kWh/L, test e costo netto | OPEN / PROPOSTA |
| IQ-012 | HIGH | Solar storage 100 kWh = 48 ore; PowerHub 800 kWh = 5 giorni | Bilancio carichi orario, potenze di picco, SOC/BMS, degrado, backup | CORRETTO NEL MASTERPLAN |
| IQ-013 | BLOCKER | 50–80 m³ biogas/giorno e turbina 25 kW continui | Potenziale a 60% CH4 ≈ 90–144 kWh elettrici/die al 30% rendimento, non 600 | CORRETTO CON ESCLUSIONE IMPIANTO |
| IQ-014 | HIGH | 650 MWh/anno energia e 580 MWh autoconsumo senza simulazione oraria | Modello 8.760 ore delle diverse utenze, meteo, energia importata | OPEN / PROPOSTA |
| IQ-015 | BLOCKER | LCOE €0,048/kWh con €1,725m CAPEX e 650 MWh/anno | Test grezzo 20 anni: (€1,725m/20 + €65k)/650MWh ≈ €0,233/kWh senza WACC | CORRETTO NEL DOCUMENTO |
| IQ-016 | HIGH | WaterHub 98% efficienza e "zero sprechi" | Contatori, bilancio soluti, salamoie, fanghi, qualità e limiti di riuso | OPEN / PROPOSTA |
| IQ-017 | HIGH | Carbon negative/carbon neutral e carbon footprint non verificati | LCA ISO appropriate, baseline e scope verificati da terzi | OPEN / PROPOSTA |
| IQ-018 | HIGH | ROI 150–500% di colture alternative assunto come dato di vendita | Annullare come input bancabile; sperimentazione e domanda documentata | CORRETTO CON GATE FUTURE |
| IQ-019 | HIGH | Usi "farmaceutici", WFI e GMP introdotti con linea food | Segmentare classificazioni, standard e regolatori; eliminare dalla fase base | CORRETTO CON SEPARAZIONE |
| IQ-020 | HIGH | Controlli automatici AI chiamati a governare rischi di processo | Safety PLC, interblocchi, manual override, test fail-safe separati dall'AI | OPEN / PROPOSTA |

## B. Rischi specifici dell'ettaro coltivato e degli spazi ipogei

| ID | Severità | Rischio | Gate/mitigazione |
|---|---|---|---|
| GH-001 | BLOCKER | Il terreno può non essere edificabile per volumi industriali sotterranei | CDU, PUG/PRG, PPTR, PAI/PGRA e parere tecnico comunale prima del layout |
| GH-002 | BLOCKER | Cavità carsiche, falda, interfacce idrauliche e cedimenti | Geologo e geotecnico, indagini in sito, monitoraggi, PAI |
| GH-003 | BLOCKER | Excavation sotto impianto frutticolo produce collasso/lesione radicale | Survey radici; preferire fascia accessi; nessuna promessa di frutti durante lavori |
| GH-004 | BLOCKER | Solette non progettate per terreno saturo e mezzi | NTC, progetto strutturale, carichi combinati, waterproofing/soil cover |
| GH-005 | BLOCKER | Vie di esodo ipogee, radon, areazione e incendio | Verifiche Art.65 D.Lgs.81/2008, VV.F. e L.R. radon Puglia |
| GH-006 | BLOCKER | Utilizzo di ISO container come involucro portante contro spinta terreno | Vietare default progettuale; involucro strutturale indipendente e moduli amovibili |
| GH-007 | HIGH | Allagamento ipogeo, risalita e guasto pompa | Drenaggi, valvole anti-riflusso, sensori, pompa ridondata, percorso acqua sicuro |
| GH-008 | HIGH | Spazio superficiale già impegnato dall'orchard impedisce accessi mezzi | Bilancio 10.000 m² chiuso e piano logistica off-site alternativo |
| GH-009 | HIGH | Costi aggiuntivi del pompaggio, ventilazione, illuminazione e scale | Net-benefit e modello termico/energetico prima di investimento |
| GH-010 | HIGH | Doppio conteggio dei risparmi: raffreddamento e valore spazio | Baseline firmata, benefici univoci, analisi cash-flow |
| GH-011 | HIGH | Valore di 1 ha frutteto non paga da solo l'asset industriale | P&L agricolo e alimentare separati, conferimenti esterni solo su contratti |
| GH-012 | HIGH | Trasformazione fresca deperibile magazzinata troppo a lungo | Curve shelf-life e qualità per SKU, no giorni stock arbitrari |
| GH-013 | HIGH | Riuso reflui con contaminazione crociata alimento/suolo | Reti separate, test qualità, norme e impianti autorizzati |
| GH-014 | HIGH | Carico/scarico blocca raccolta nel periodo di picco | Test flussi, percorso mezzi, misure di saturazione e finestre logistiche |
| GH-015 | MED | Viabilità, esodo e impianti occupano superfici agrarie | alternative in area servizi, servitù, impianti esterni, eventuale riduzione campo |
| GH-016 | HIGH | Interferenza di scavi futuri con camere già in esercizio | giunti, compartimentazione, vibrazioni e fasizzazione certificata |
| GH-017 | HIGH | Colture idroponiche sotterranee assorbono luce e HVAC senza margini | LCOG €/kg, ore lampade, DLI, energia e confronto serra, clienti paganti |
| GH-018 | MED | Obsolescenza tecnologica prima di ammortizzare infrastruttura | moduli rimovibili e piattaforma standard, nessuna dipendenza vendor unica |

## C. Investimenti originali indicati: solo archivio fonti

| Sistema citato | Investimento IQube |
|---|---:|
| Semina e germinazione | €520.000 |
| Crescita/maturazione/raccolta | €895.000 |
| Trasformazione alimentare | €450.000 |
| Chimica/bioraffineria | €1.080.000 |
| WaterTech Hub | €930.000 |
| PowerHub | €1.725.000 |
| Magazzino AI | €2.205.000 |
| **Totale indicato (senza scavi e infrastrutture esterne non incluse)** | **€7.805.000** |

Questi costi originali NON sono un nuovo budget revisionato. Nessun modulo è automaticamente ordinabile. Occorrono preventivi comparabili per CAPEX installed, OPEX a 10–20 anni, disponibilità sito e valore economico. **Il programma iniziale Fikalyndia di €50.000 non viene sostituito né esteso artificiosamente**.

## D. DoD per chiudere i rischi
- BLOCKER non chiuso con sola documentazione narrativa: servono rilievi, calcoli ingegneristici, preventivi, pareri vincolanti o test fisici pertinenti.
- Correzione matematica ≠ prova di capacità industriale; correlare ogni valore a input misurato e data.
- Dopo il commissioning: FAT+SAT firmati, prove allergeni/microbiologia/shelf-life, tracciabilità end-to-end e collaudo accessi/sicurezza.
- Nuovo scavo: autorizzazione edilizia, geotecnica, radon, acque, sicurezza lavoro, esodo e sostenibilità economica **tutti** verdi, non una media dei semafori.
- Nuova coltura: **zero interferenze** con Opuntia oppure convenienza incrementale del cambio di destinazione giustificata; domanda, benchmark OPEX, ROI risk-adjusted.
- Il registro va riaperto se cambiano area coltivata, clima, quota falda, classe di rischio, tecnologia, utenza o normativa.

## E. Evidenze verificabili
Fonti primarie: DOCX IQube (sezioni semina, food, WaterTech, PowerHub, magazzino); Master FIKALYNDIA v2.2 (roadmap e Tavola 35).
Norme e riferimenti: elenco commentato nel [Masterplan revisionato](IQUBE_FIKALYNDIA_1HA_MASTERPLAN_v2.md#17-fonti-verificabili-e-limiti).

**Nessun rischio geologico, edilizio, agronomico o di sicurezza può essere chiuso senza il luogo preciso, l'identità catastale, le indagini e le competenze tecniche abilitate.**
