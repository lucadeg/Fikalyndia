# IQBRICK ARM — MASTER ENGINEERING SPECIFICATION v0.2
**Data:** 2026-10-10. **Perimetro:** bracci robotici multifunzione a sei assi, modulari e riparabili, per la filiera Opuntia, IQube e future lavorazioni ipogee. **Maturità:** concept ingegneristico con modello preliminare e test software; NON robot costruito, collaudato, validato, certificato o pronto per lavoro accanto a persone.

## 0 — Strategia e decisioni
Sviluppare **due varianti che condividono interfacce, software e sistema multiutensile**, ma NON condividono implicitamente la stessa capacità portante:
- **ARM-LITE6**: banco prototipi in cella protetta, target concettuale 0,5 kg al TCP, raggio di lavoro nominale orientativo 0,45 m, 6 DOF, alimentazione attuatori a 24 Vdc; peso e portata NON validati.
- **ARM-WORK6**: candidato per manipolazioni leggere in ambiente controllato, target concettuale 2,0 kg al TCP + utensile ≤0,45 kg, reach indicativo 0,65 m, alimentazione attuatori a 48 Vdc; i valori sono design targets, NON payload rated.
- **ARM-X**: eventuale estensione industriale >2 kg, braccio lungo o robot mobile; non derivabile dalla variante WORK6 moltiplicando le parti stampate. Reingegnerizzare carichi, drives, trasmissioni, sicurezza e costo.
- **Toolchanger IQB-TC-01:** interfaccia modulare con carico trasferito da flangia metallica e accoppiamento positivo; stampa 3D limitata a cover, guarnizioni o dime, a meno di prove e qualifica specifiche.
- **Primo impiego Fikalyndia:** identificazione lotti, manipolazione cassette leggere e posizionamento sensori/attrezzi in cella protetta; niente raccolta automatica Opuntia o cutter autonomi in fase iniziale.

**Ordine di priorità:** robustezza e rischio > costo totale > manutenzione e modularità > percentuale stampata > estetica. Ogni riduttore, vite, sensore e contatto viene selezionato con condizioni di esercizio e prove, non mediante marchi generici.

## 1 — Robot architecture (6 DOF seriale)
| Articolazione | Tipo / asse cinematico prototipo | Modulo smontabile | Funzione |
|---|---|---|---|
| J1 | base yaw, asse Z | BASE-A1 | orientazione attorno alla base |
| J2 | spalla pitch, asse Y | SHOULDER-A2 | sollevamento braccio superiore |
| J3 | gomito pitch, asse Y | ELBOW-A3 | flessione avanbraccio |
| J4 | roll avanbraccio, asse X | FOREARM-A4 | roll polso |
| J5 | pitch polso, asse Y | WRIST-A5 | orientazione TCP |
| J6 | roll flangia, asse X | TOOL-A6 | angolo utensile e toolchanger |

**Assi e limiti prototipali (non meccanici o safety):** J1 ±170°, J2 ±110°, J3 ±135°, J4 ±175°, J5 ±115°, J6 ±175°. Il firmware non deve usare queste cifre come unico dispositivo di limitazione: serve posizione assoluta credibile, hard-stops, finecorsa/safety appropriately engineered e una envelope di lavoro verificata. Non passare inesorabilmente cavi attraverso J6 senza slip-ring o un meccanismo di limite/cable-management.

### Geometria preliminare
- Lite: upper arm ≈0,20 m, forearm ≈0,17 m, wrist offset ≈0,08 m. WORK: 0,30 + 0,25 + 0,10 m. Base e quote al suolo escluse dall'envelope definito.
- Ogni giunto monta una **joint cartridge** indipendente: housing, cuscinetti/gear support, BLDC (o servomotore integrato), riduttore, sensore assoluto uscita giunto, sensore velocità lato motore, finecorsa/homing ridondante dove necessario, controllo termico e attacchi con datums.
- Proprietà importanti: niente riduttori stampati portanti per uso industriale; joint casing stampato solo nelle aree non primarie. Preferire collegamenti metallici facilmente rimovibili, bulloneria prescritta e separazione della cover dal load path.
- Il servomotore può essere BLDC con FOC; motori stepper e servocomandi hobby solo su dimostratore a bassa energia, senza valore di sicurezza.

## 2 — Esercizio e scenari d'uso prioritizzati
| Use case | Destinazione | Utensile | Vincolo operativo |
|---|---|---|---|
| UC-01 sorting confezionati | magazzino/linea, cella protetta | parallel gripper | dimensione, peso e superfici verificati |
| UC-02 QR/lotti | QC e tracciabilità | scanner/camera | niente contatto alimentare |
| UC-03 pick & place cassette leggere | lab container | parallel jaw / soft gripper | sicurezza anti-caduta merce |
| UC-04 aspirazione confezionati | imballaggio | suction cup | perdita vuoto gestita senza cadute pericolose |
| UC-05 test aghi/spine Opuntia | camera test protetta | visione + probe non tagliente | evitare lesioni e danni alla pianta |
| UC-06 pulizia non alimentare | manutenzione non energizzata | spazzola morbida | nessun contatto food o macchina attiva |
| UC-07 manutenzione attrezzature | solo cella protetta | porta-sensore/fixture | mai usare come safety/tool per hot work |
| UC-08 cutting/peeling | futuro, cella food segregata | testa lama OEM approvata | richiede nuova hazard analysis, ripari, igiene e conformità |
| UC-09 recinto accessorio | non operare fuori cella | tool di prova | safety barriera e outdoor da qualificare |
| UC-10 ipogeo | futuro, solo sito autorizzato | stessi tool qualificati singolarmente | ISO 10218 da sola NON copre impiego ipogeo o requisiti igienici |

Il robot NON è dichiarato collaborativo. Necessari ripari, accessi controllati, velocità/percorso sicuri per applicazione e analisi d'integrazione specifica.

## 3 — Joint design e carichi (design targets, non rated)
**Prima selezione**: J2 e J3 dimensionati su casi peggiori statici, poi inerzia accelerata, urti, sfasamenti, efficienza riduttore, comportamento termico e fatica. Il torque utile all'uscita è diverso dalla coppia motore per ratio ed efficienza; un rapporto 80:1 non equivale a precisione, rigidezza o irreversibilità, né è un freno di sicurezza.

WORK6 baseline *ipotetica*, braccio tutto orizzontale:
- upper length 0,30 m e massa 1,4 kg al baricentro 0,15 m;
- forearm length 0,25 m e massa 1,0 kg al baricentro 0,425 m dalla spalla;
- wrist offset 0,10 m e massa 0,7 kg a 0,65 m;
- tool mass 0,45 kg a 0,68 m e payload 2 kg a 0,71 m;
- J2: τ = 9,81×(1,4×0,15 + 1,0×0,425 + 0,7×0,65 + 0,45×0,68 + 2×0,71) ≈ **27,6 Nm statici**;
- applicando fattore **preliminare arbitrario di screening** 2,0 si ottengono ~55,2 Nm; non è coefficiente di sicurezza sufficiente né prescrizione di taglia azionamento;
- J3 in stesso schema: distanze 0,125/0,35/0,38/0,41 m per forearm/wrist/tool/payload → ~13,35 Nm, screening ~26,7 Nm;
- J1 e i rotanti polso richiedono verifica di momenti dinamici, inerzie, accelerazioni, giunto di rinvio, carichi fuori asse, cavi e collegamenti;
- J2/J3 con inclinazione orizzontale devono considerare **perdita alimentazione**, eventuale inerzia durante arresto e soluzione di trattenimento meccanico/braking con design safety.

[Calcolatore eseguibile e test](../tools/arm_design_checks.py) con baseline parametrica JSON. I risultati sono **screening** e non disegni per costruzione.

### Riduttori e collegamenti
- J1/J2/J3: considerare strain-wave, cycloidal o planetary/turntable combinati, con caratteristiche reali su gioco, torque, efficienza, rigidezza e fattore di servizio. Planetari economici possono non soddisfare backlash desiderato.
- J4/J5/J6: riduttori compatibili con coppie dinamiche e massa al polso; ridurre massa periferica prima di aumentare payload nominale.
- Cuscinetti per carichi radiali/assiali/coppie e precarico appropriato; NON scaricare carichi di flessione sul solo albero del motore.
- Bracci: estrusi/tubi Al 6061/6082 o compositi qualificati e attacchi metallici; cover con ASA/PA12/PETG previa qualifica ambientale. L'interfaccia "Lego-like" serve per pannelli e ricambi, non per un giunto che trattiene 2 kg in movimento.
- Filettature ed inserti: metallizzazione, frena-filetti consentito, protezione corrosione, witness mark, coppie su specifica del costruttore **non inventate**; procedure di ispezione e sostituzione.

## 4 — Standardizzazione modulare
- Classe T0 prototipi: disegni non per uso operativo.
- Classe T1 flangia tool in alluminio con datum/fissaggio meccanico, geometria progettata al carico reale; considerare ISO 9409-1:2004 per flange meccaniche robot industriali, **norma che non assegna di per sé una portata**.
- Classe T2 toolchanger manuale protetto con disattivazione energia prima dell'apertura, latch positivo e verifica meccanica; almeno due sensori di presenza/chiusura per diagnostica, senza rivendicazioni safety PL.
- Classe T3 quickchange automatizzato solo dopo hardware di tool retention qualificato, connessioni sequenziate, posizioni parcheggio e safe-failure dimostrato; supervisione e interblocco di sicurezza indipendente.

**Ciclo cambio utensile (non motion firmware):** richiesta → completamento movimento e parcheggio → safe torque off o stato sicuro progettato → isolamento 24V tool/pneumatica/vuoto → assenza energia verificata → sblocco → tool release con sostegno meccanico → ritiro tool → nuovo inserimento con allineamento → latch confermato → identificazione tool e verifica whitelist/revisione → controllo I/O e pressione → ripristino controllato → ripartenza dopo autorizzazione; ogni incongruenza produce interlock con diagnosi, non retry incontrollato.

## 5 — Testabilità e engineering gates
**Gate ARM-0**: URS di 10 use case, joint/cartilidge specification, tool ID, layout cavi, rischi per asse, CAD revisionato.
**Gate ARM-1**: modello multibody/URDF con geometrie, masse e limiti, test statici e cinetica di base; simulazione non sostituisce prova.
**Gate ARM-2**: prototipo 1 giunto a banco in enclosure, corrente limitata e misure temperatura/efficienza/rigidezza/encoder; prima di costruire 6 assi.
**Gate ARM-3**: 6DOF prototipo con end effector non pericoloso; homing, tracking, safe-stop, collision zones, logging.
**Gate ARM-4**: endurance industriale, materiali e fatica, EMC, elettrico e safety dossier, FAT/SAT firmati per applicazione.
**Gate ARM-5**: celle protette Fikalyndia / IQube e tool per ognuna, dimensionamento economico e throughput reale, acquisto solo con NPV e convenienza.
**Gate ARM-6**: ipogeo/food/outdoor con verifiche aggiuntive su igiene, radon, umidità, esodo, incendio; impossibile assumere copertura della sola ISO 10218.

**Status tutti i gate fisici:** OPEN. Software/SCAD/URDF qui sono soltanto prove progettuali.
