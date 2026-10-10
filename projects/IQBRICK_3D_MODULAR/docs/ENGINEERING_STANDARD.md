# IQBRICK — Engineering & Quality Standard v0.1
**Ambito:** indicazioni di sviluppo, non norma armonizzata né specifica certificata. I criteri di accettazione sotto sono **da finalizzare per applicazione reale**.

## A. Scomposizione funzionale
1. Identificare sistema originale: per esempio container di lavorazione, WaterHub, recinzione, riparo macchina, braccio robot.
2. Distinguere subassembly: telaio, involucro, attuazione, rete di distribuzione, controllo, finitura, interfaccia personale.
3. Per ogni subassembly: massa, ingombro, gravità di rottura, fluido/corrente/energia, tipo di manutenzione, requisiti legali.
4. Scegliere stampabile P, ibrido H o sostituzione proibita X.
5. Ridurre il numero di connessioni nel percorso di carico; usare giunti 3D come geometria accessoria anziché «forza certificata» non misurata.
6. Identificare batch critici per assemblaggio, polarizzazione e montaggio ripetuto.
7. Allegare i risultati di prova e release. Ogni cambiamento di spool, orientazione, macchina, slicer o pezzo avvia change impact analysis.

## B. Tecnologie candidate e applicabilità
| Processo | Possibile ruolo | Limite da studiare |
|---|---|---|
| FFF/FDM termoplastico | fit-test, cover, staffe non critiche, serie piccola | anisotropia Z, adesione layer, creep, calore, UV, tempi macchina |
| SLS / MJF (PA) | geometrie con incastri e cavità, lotti piccoli-medi | rugosità, tolleranze, invecchiamento, costo service |
| SLA / DLP | precisione prototipi e attrezzi modellistici | fragilità, aging, resine e contatto ambientale |
| Pellet large-format extrusion | pannelli grandi e strumenti/forme | deformazione, costo finitura, isotropia non garantita |
| FDM compositi fibra corta | rigidezza potenziale maggiore in alcune direzioni | usura ugello, adesione layer, creep, fragilità in giunti |
| Stampa metallo AM | componenti complessi specializzati | costi elevati, controlli metallurgici, trattamento, ispezione e qualifica |
| CNC/lamiera/estrusi standard | strutture, staffaggi e alberi metallici | produzione non additiva, ma economicamente e strutturalmente preferibile |
| Injection / stampaggio | parti standard ad alto volume | stampi e lead time, possibile minor costo unitario a lotti grandi |

Non assegnare "resistenza aumentata" alle fibre senza scheda materiale/processo e test nella direzione di carico. La stabilità UV per ASA o altri termoplastici va dimostrata nel sistema pigmentazione + stabilizzanti + fabbricazione.

## C. Scelta preliminare dei materiali
- PLA: prototipazione, dima indoor, esposizione e temperature limitate; non default outdoor.
- PETG: pezzi indoor/moderati, buona processabilità; verifica creep e temperatura.
- ASA: candidato outdoor con verifica UV, termica e non fragilità; non prova automatica di resistenza.
- PA12: candidato per componenti stampati SLS/MJF e giunti non critici; assorbimento acqua e variabilità da testare.
- PA-CF / PET-CF: candidati ibridi non strutturali prima di test fatigue, layer, notch sensitivity.
- TPU: guarnizioni/protezioni di contatto, ma non certificazione tenuta per fluido e pressione.
- PEEK/PEKK/PEI: materiali high performance con processi specializzati, economics e standard dedicati; non acquistare come primo investimento.
- Plastica riciclata: specifiche e test per partita; non stampare componenti critici/food-contact a partire da materiale incerto.

Condizioni di test: temperatura minima/massima, umidità, esposizione agenti chimici/agricoli/UV, cicli carico, polvere, rischio biologico, pulizia e incendio.

## D. Meccanica, dimensionamento e modelli
**Le formule non sono prove**: per ciascun componente design load (carico di progetto) è fissato da norme applicabili e analisi rischio. Determinare:
- carichi statici principali e secondari, impulsi e urti, vibrazioni, torsione, taglio, estrazione;
- modulo e snervamento campioni stampati con orientazioni diverse, comportamento non lineare, tenacità e fatica;
- deformazione in servizio e creep a temperatura d'uso, stabilità termo-meccanica;
- resistenza reale filettature/inserti e pull-out, barre filettate, bulloni, coppia di serraggio;
- tolleranze post-stampa e accumulo su stack di pannelli;
- FEA anisotropa correlata a test fisici, con criteri di accettazione formalizzati da professionista competente;
- classificazione delle conseguenze del cedimento e fattori di sicurezza stabiliti da progettista, non valori arbitrari.

Esempi di classi di rischio:
- C0: errore puramente estetico/organizzativo → prova dimensionale e funzionale.
- C1: rottura causa solo fermo non pericoloso → carico funzionale, endurance e ricambi.
- C2: rottura con possibilità di danno a macchinari/contaminazione prodotto → qualifica estesa.
- C3: possibile lesione/persona, incendio, caduta, cedimento edilizio → **P non ammesso come sostituto** senza progetto e certificazione dedicati; default X/H e specialisti.

## E. Giunti e tolleranze
- Cerniere dinamiche: asse/perno di metallo e boccole idonee; prototipi stampati solo bench.
- Clip a scatto: evitare sottosquadri di difficile manutenzione; test 100/1000/5000 cicli in base al servizio atteso e revisionare la curva forza di inserimento nel tempo.
- Sistemi a incastro: l'incastro non può essere l'unica barriera safety se fallisce un vincolo certificabile.
- Braccetti robotici: vietare snap-to-snap sulla catena cinematica portante senza qualifica; progettare bracci guscio e guide con giunti meccanici verificati.
- Dati dimensionali: campioni per qualifica stampante A/B/C e materiali A/B; provini standard con giochi da 0,15 a 0,40 mm iniziali *soltanto da sperimentare*.
- Resistenza outdoor: test cicli UVA, freddo/caldo e igro-termici appropriati all'ambiente e classe di rischio.
- Tenuta all'acqua: giunto con guarnizione commerciale e prova IP pertinente; i vuoti di layer non garantiscono impermeabilità.

## F. Politica alimentare, acqua ed elettrico
- **Food-contact:** niente interfacce porose FFF a contatto diretto con alimenti senza dimostrazione documentata di conformità MOCA per oggetto e processo, inclusa migrazione quando pertinente e GMP; preferire contenitori certificati o inox per superfici bagnate e prodotto.
- **Acqua potabile:** nessun giunto stampato tra tubo in pressione e rete sanitaria senza documentazione specifica della destinazione d'uso; seguire prodotti/materiali qualificati.
- **Quadri elettrici:** stampa per cover indoor non sostitutive dei requisiti di enclosure (IP, fuoco, isolamento, propagazione fiamma) e installatore qualificato.
- **Ripari di macchine:** non confondere carter estetici con barriere di sicurezza; ISO 14120 e interblocchi esigono progetto specifico.

## G. Test plan qualificazione per famiglia
| Test ID | Oggetto | Metodo/piano | DoD prima di rilascio |
|---|---|---|---|
| T-01 | Precisione dimensionale | calibri, CMM/gauge, distribuzione campioni | tolleranza su tutti i datum, rapportata alla stampa |
| T-02 | Accoppiamento e reversibilità | monta-smonta e misurazione forze | nessuna rottura e gioco nei limiti |
| T-03 | Carico statico | fixture strumentata e curva forza-deformazione | proprietà misurate e fattore di sicurezza progettuale |
| T-04 | Fatica/vibrazioni | cicli alla forza target | vita e modalità guasto registrate |
| T-05 | Creep | tempi/temperature/carico di esercizio | perdita preload/deformazione accettata |
| T-06 | UV/ambiente | cicli termoigrometrici e UV appropriati | proprietà residue misurate |
| T-07 | Chimici e pulizia | fluidi usati in esercizio, test ciclici | nessuna contaminazione/degrado non accettabile |
| T-08 | Fuoco | classificazione e prova di prodotto secondo destinazione | non sostituire materiale certificato senza prove |
| T-09 | Fallimento sicuro | sabotaggio controllato guasto parte | la rottura di accessorio non crea pericolo |
| T-10 | Trasporto | vibrazione, urto, imballaggio e tracking | integrità contenuti e etichette |
| T-11 | Processo produttivo | variazioni FDM per lotto e orientazione | documentazione process-window e controlli |
| T-12 | Manutenzione | sostituzione in opera e confronto baseline | costo e tempo reali senza degradare safety |

**No pass automatico**: esito PENDING fino a evidenza (prova numerata, strumento calibrato, data, revisione, operatore, foto/dati, non conformità).

## H. Traceability + production traveller
Job record minimo:
`{part_id,revision,batch,material_lot,printer_id,print_method,slicer_version,orientation,toolpath_hash,process_params_hash,build_datetime,operator,inspection_values,disposition,assembly_id}`.
Stato unico: DRAFT → DESIGN_REVIEW → PROTOTYPE → QUALIFICATION → RELEASED → SUSPENDED/RETIRED. Una parte PROTOTYPE non può essere venduta con prestazione certificata.

## I. Conformità UE: applicabilità da determinare per SKU
- Il regolamento prodotti da costruzione UE 2024/3110 si applica secondo il calendario e le categorie previste: definire status del sistema e requisiti di dichiarazione/ETA/DoP con un consulente specializzato.
- Robot industriali: ISO 10218-1/2:2025, analisi EN ISO 12100, safety integration, regolamento macchine UE 2023/1230 in applicazione generale dal 20/01/2027.
- Ripari di macchine: ISO 14120:2015 e dispositivi di interblocco con norma specifica.
- Componenti per alimenti: MOCA 1935/2004, GMP 2023/2006, plastiche 10/2011 e norme applicabili aggiornate.
- Produzione additiva industriale: ISO/ASTM 52900:2021 e 52920:2023 come basi terminologiche e procedurali.
- IP, REACH/CLP, emissioni da stampanti e salute dei lavoratori, polveri, V.O.C., fumi, incendio delle farm di stampa: gestione secondo processo e sostanze realmente usate.
Nessuno di questi riferimenti, da solo, qualifica un prodotto IQBRICK.

## J. Supplier & sustainability qualification
- Spool/pellet/print machine serializzati, certificati materiale e dichiarazioni composizione; trasporto e stoccaggio controllati.
- Materiale riciclato: percentuale reale in massa e proprietà per lotto; non contare regrind nello stesso ciclo due volte.
- Analisi stampabilità e difettosità, consumo kWh per parte approvata, tempo operatore e tempo post-processing.
- LCA comparativa con componente convenzionale (confini e vita utile comparabile). Riparabilità e riuso misurati da eventi manutentivi.
- Second source e assemblaggio senza utensili proprietari.
