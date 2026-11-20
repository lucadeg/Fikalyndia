# IQBRICK — Registro rischi e DoD
Legenda: P0 = BLOCKER per uso industriale/esterno, P1 = rischio maggiore; OPEN = non verificato; PLAN = intervento definito ma non testato. Nessuna chiusura per sole promesse tecniche.

| ID | Priority | Area | Rischio | Mitigazione e DoD | Stato |
|---|---|---|---|---|---|
| R01 | P0 | Strutturale | Lego plastic snaps come sostegno principale | separare centering e load path, struttura certificata | OPEN |
| R02 | P0 | Ipogeo | Container FDM sepolto usato come muro controterra | involucro strutturale autonomo progettato da abilitati | OPEN |
| R03 | P0 | Robotica | rottura asse/braccio o pinza causa incidente | FMEA, ISO 10218, componenti critici non FDM default | OPEN |
| R04 | P0 | Food-contact | falso claim «food-grade filament» | dossier MOCA, pulibilità, migrazione, GMP | OPEN |
| R05 | P0 | Protezione persone | recinzione parapetto/guardrail non qualificata | utilizzare recinzioni idonee, validare elementi decorativi | OPEN |
| R06 | P0 | Elettrico/fuoco | cover stampata in sostituzione di quadro/canale fire-rated | famiglia di componenti e reazione al fuoco verificata | OPEN |
| R07 | P0 | Qualità | caratteristiche isotrope presunte per FFF | test orientazioni, process window, qualifiche | OPEN |
| R08 | P0 | Giunti | creep e calore fanno cedere staffe caricate | test longitudinali e ambientali, no carico permanente non studiato | OPEN |
| R09 | P1 | UV | outdoor degrada materiali | weathering e colori/composizioni per lotto | OPEN |
| R10 | P1 | Corrosione | metallo/polimero con attacco chimico/condensa | verifica corrosione, accessibilità, cicli pulizia | OPEN |
| R11 | P1 | Sicurezza lavoro | emissioni/particolati e incendio printer farm | ventilazione, valutazione esposizione, valutazione incendio | OPEN |
| R12 | P1 | Economia | stampa più lenta/cara di acquisto standard | quote parametric + benchmark vero €/uso | PLAN |
| R13 | P1 | Logistica | troppe microcomponenti aumentano errori montaggio | poka-yoke, seriali, subassembly e test campo | PLAN |
| R14 | P1 | IP | interfacce copiano disegni tutelati | FTO e progetto indipendente, niente branding LEGO | OPEN |
| R15 | P1 | Riciclo | feedstock riciclato non qualificato | lot tracking, composizione, prove, LCA | OPEN |
| R16 | P1 | Interoperabilità | revisione nuova incompatibile con precedente | compatibility matrix ed ECN | PLAN |
| R17 | P1 | Supply | un singolo printer/materiale/vendor blocca filiera | 2nd-source, process window e geometrie portability | OPEN |
| R18 | P1 | Test | simulatori CAD scambiati per collaudo fisico | test fisico documentato e acceptance misurata | PLAN |
| R19 | P0 | Ricambi | pezzo stampato difforme entra in un impianto reale | firma release, qualità, campo d'uso e blocco PR | OPEN |
| R20 | P1 | Privacy/cyber | CAD o toolpath alterato | hash e autorizzazione file, audit trail | PLAN |
| R21 | P1 | Ambiente | emissioni carbonio ridotte per dichiarazione | LCA baseline a parità funzionale e vita utile | OPEN |
| R22 | P1 | UX | componenti montati al contrario | index key, color coding, gauge, assembly instructions | PLAN |

## Quality gates
D0 catalogo: ogni SKU con classe P/H/X, stato CONCEPT, interfaccia e uso previsto.
D1 prototipo: coupon e almeno tre pezzi reali con numerazione, misure e foto prove.
D2 pre-release: prove per funzione, hazard review, confronto con prodotto alternativo.
D3 produzione: tracciabilità manufacturing lot, SPC e sistema NC/correzioni.
D4 impiego industriale: tutta la compliance pertinente e documentata; nessun rilascio basato su test Python.
D5 prodotto commerciale: dossier, garanzie, manuale, service e processi richiamo.

## Open risk policy
Una simulazione numerica o una revisione Markdown può solo passare PLAN. Il proprietario della sicurezza deve risultare dall'organigramma prima di qualunque deployment produttivo.
