# IQBRICK — Prima stampa dimostrativa, assembly test e acquisizione dati
**Uso consentito:** solo banco prova didattico/non strutturale. Vietato installare come parte di macchine/impianti in esercizio prima di prove e autorizzazione applicativa.

## I. Generare le geometrie
La fonte CAD è `cad/iqbrick_interface.scad`. Esporta separatamente `part="panel"`, `part="joiner"`, `part="coupon"` da OpenSCAD o un software CAD compatibile. **Non viene dichiarata l'esecuzione di OpenSCAD su mini-pc1:** il binario non è risultato disponibile durante la preparazione del progetto.

Esempi per una macchina di sviluppo che disponga di OpenSCAD, usando un terminale dalla cartella del progetto:
```powershell
openscad -o panel.stl -D 'part="panel"' cad/iqbrick_interface.scad
openscad -o joiner.stl -D 'part="joiner"' cad/iqbrick_interface.scad
openscad -o fit_coupon.stl -D 'part="coupon"' cad/iqbrick_interface.scad
```
Generare gli STL nello spazio di lavoro autorizzato; mai confondere esportazione STL con manufacturing release.

## II. Orientamento e materiale
- Stampa di pannello e coupon piatti, senza supporti se la macchina consente orientazione idonea; verificare slice preview e coesione dei layer.
- PLA è candidato per provini di laboratorio; PETG per il confronto indoor; ASA per successivi outdoor se qualificato.
- Le impostazioni di larghezza layer/perimetri/infill/temperatura e ventilazione sono **variabili di prova** da annotare; nessun profilo di stampa è già qualificato.
- Non stampare esternamente con materiale riciclato sconosciuto né esporre subito a UV/inverno/soluzioni aggressive.
- Evitare montaggio a pressione sulle piante di Opuntia e contatto con alimenti.

## III. Collaudo «Lego-like» da banco
1. Stampare 3 coupon identici con un solo lotto materiale; misurare X/Y/Z e diametri.
2. Registrare seriale macchina, nozze, materiale, data, ora, firma, slicer version, orientazione e hash dei file.
3. Test di fitting di pin con coppie nominali e gioco 0,15/0,30/0,40 mm; non interpretare il gioco nominale CAD come effettivo.
4. Montare/smontare almeno 30 volte per un primissimo screening non certificante; registrare rotture, giochi, forza manuale indicativa, usura.
5. Misurare dopo 24 ore e dopo condizionamento termico definito in un test plan formale.
6. Confrontare tempo e costo assemblaggio vs soluzione commerciale equivalente senza intasare la linea di produzione.
7. Registrare difetti e cambiare la revisione CAD in caso di correzioni.

### Template di verbale
| Campo | Valore |
|---|---|
| project / part_id / CAD rev | |
| serial printed part / lot | |
| machine / nozzle / slicer version | |
| material trade-name / spool lot | |
| layer orientation / temp / humidity | |
| output mass / support mass / scrap mass | |
| dimensions measured and gauge ID | |
| test date / operator | |
| number of mating cycles / insertion force | |
| deformation / fractures | |
| PASS/FAIL/RETEST, non conformities | |
| destination and restrictions | |
| approver name + evidence link | |

## IV. Test on-site soltanto dopo autorizzazione
Se il coupon e i primi kit danno risultati dimensionali accettabili, progettare un campo prova con involucro sensore esterno a circuito di sicurezza, recinzione ornamentale o portatarghe. Dispositivi che cadendo causano lesioni, che possono contaminare il prodotto o che sono soggetti a stress significativo vanno esclusi dal trial senza specifica risk assessment e prove adeguate.

## V. Criteri di stop
- interfaccia troppo fragile o incastro non prevedibile;
- creep o deformazione incompatibili con gioco e funzione;
- screpolatura/rottura dopo cicli;
- disallineamento fra macchine/lotti;
- perdita di tracciabilità;
- temperatura e comportamento al fuoco incompatibili con l'uso;
- costo completo superiore all'alternativa senza beneficio dimostrabile.

**Il primo prototipo deve dimostrare il metodo di produzione e controllo, non il conseguimento di certificazioni o l'equivalenza con parti portanti convenzionali.**
