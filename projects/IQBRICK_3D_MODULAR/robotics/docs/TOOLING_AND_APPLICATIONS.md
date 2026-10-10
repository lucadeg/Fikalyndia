# IQBRICK ARM — Toolchanger e sistema multiutensile
**Stato**: concept, nessun utensile approvato per servizio. Dimensioni di flange e coppie di serraggio verranno definite solo da progetto meccanico ed esatta distinta OEM.

## Interface layers
1. **Meccanica**: piastra di accoppiamento metallica a datum ripetibile, chiave polarizzata, blocco a ritenuta positiva, guarnizione e supporto utensile in parcheggio; evitare clip polimeriche portanti.
2. **Potenza**: 24 Vdc limitati e commutati dopo accoppiamento, contatti protetti, fusibili, tool power disabled prima dello sgancio. Il toolchanger non porta il bus motorio 48 V.
3. **I/O**: CAN FD o segnale tool digitale, presenza e latch con due canali di diagnostica, identificazione via EEPROM/ID tag; non costituiscono sistema safety certificato.
4. **Fluidica**: raccordi commerciali per vuoto/aria, sistemi anti-perdita e scarico sicuro, nessun raccordo plastico generico per alta pressione.
5. **Software**: verifica ID+revisione+tool mass/TCP+calibrazione, configurazione whitelist e permessi; nessun cambio utensile fuori rack o mentre la base è in movimento.
6. **Safety**: interblocchi di sgancio e protezione caduta carico gestiti da hardware e procedure validate, non dalla sola logica PC.
7. **Manutenzione**: controlli usura con numero cicli, inspect tool latch, pulizia con metodologia approvata.

## Catalogue
| Tool ID | Tool | Componenti principali | Collegamenti | Perimetro iniziale |
|---|---|---|---|---|
| TOOL-GRIP2 | pinza parallela | gripper OEM elettrico, dita metalliche e pad TPU/PA12 candidate | 24V, CAN/IO | merci confezionate leggere in cella |
| TOOL-SOFT | presa delicata | gripper compliant OEM e coperture idonee | 24V/pneumatica | frutti solo dopo test alimentari |
| TOOL-VAC | ventose | pompa/eiettore, filtro, valvola, vacuum switch, ventose qualificate | 24V e tubazioni | imballi sigillati, trattenimento su perdita vuoto |
| TOOL-VIS | telecamera | camera global shutter, ottica, LED, carter | 24V e dati | rilevamento difetti, check visivo |
| TOOL-SCAN | barcode/QR | lettore industriale con identificazione lotti | 24V seriale/Ethernet | gestione magazzino |
| TOOL-PROBE | sonda contatto | switch + protezione elasticizzata, eventuale force transducer | 24V e I/O | prove a bassa forza |
| TOOL-BRUSH | spazzola | spazzola morbida con attuatore limitato e ripari | 24V e feedback | pulizia non alimentare |
| TOOL-CUT | testa taglio | utensile/robot cell acquistati e qualificati | industriale | ESCLUSO dalla prima fase; nuovo risk case |

Ogni utensile richiede dati mass, CoG, inertia, TCP, ingombro, forze, accelerazioni, pulibilità, connessioni, schema e collaudo. L'utensile «universale» è il sistema di interfacce: non esiste portata uguale per tutti gli utensili.

## Sequenza change-over proposta (MODELLO LOGICO, non funzione certificata)
REQUEST → PARK_ROBOT → SAFE_MOTION_HALT → REMOVE_TOOL_ENERGY → CONFIRM_TOOL_SUPPORT → UNLOCK → REMOVE → INSERT_TOOL → LOCK → CONFIRM_RETENTION → READ_ID → CHECK_TOOL_MANIFEST → VERIFY_TCP_AND_TASK → HUMAN_OR_VALIDATED_SYSTEM_APPROVAL → REENABLE.

- Fail-closed su identità sconosciuta, mancato bloccaggio, mismatch TCP, caduta pressione, contatto aperto, movimento richiesto in fase di sgancio.
- L'utensile deve restare trattenuto in assenza di alimentazione e il rack sostenerlo prima del rilascio.
- Ogni ricetta industriale è vincolata a tool + payload + velocità + reach + temperature + rischi ambientali.
- Automated quick-change solo dopo dimostrazione del manual quick-change, endurance, interblocchi e mitigazione dropped load.

## Assembly e interfacce
Usare flangia selezionata dal modello OEM e dalla norma ISO 9409-1 pertinente; questa norma copre la compatibilità geometrica ma non assegna portate automaticamente. La coppia di serraggio, quantità e classe delle viti saranno derivate dal disegno reale. Preferire inserti metallici e chiavi di posizionamento verificati. Non affidare giunti portanti ad anelli stampati FFF.

## Test gate per utensile
- Functional I/O + short/open fault;
- latch cyclic tests, fail power loss, tool-drop restraint;
- wrist static + dynamic moment, worst centre-of-gravity;
- cleaning, dust and sanitary test for specific application;
- TCP zero/recalibration and wrong-tool interlock;
- inventory serial and traceable part revision.
Tutte le prove fisiche sono PENDING.
