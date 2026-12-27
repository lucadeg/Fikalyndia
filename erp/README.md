# FIKALYNDIA ERP

Branch `erp/open-mercato-fikalyndia` dedicato al gestionale, indipendente dal sito e da GitHub Pages.

Il codice applicativo Open Mercato è versionato come submodule Git reale in `erp/open-mercato`, sul fork pubblico autorizzato [lucadeg/open-mercato](https://github.com/lucadeg/open-mercato/tree/fikalyndia/erp).
Il submodule è fissato al commit `028ae6a9dfd6e0e960f11d2b9b6cccac9daa262d` (base 0.10.0, `f0dc966f204dd8389c31cac770f5f1d63803f789`). Non si usa il branch upstream mobile come versione di produzione.

## Checkout riproducibile

```bash
git clone --branch erp/open-mercato-fikalyndia --recurse-submodules https://github.com/lucadeg/Fikalyndia.git
cd Fikalyndia
git submodule status
cd erp/open-mercato
git rev-parse HEAD
```

SHA atteso: `028ae6a9dfd6e0e960f11d2b9b6cccac9daa262d`. Seguire [guida FIKALYNDIA ERP](https://github.com/lucadeg/open-mercato/blob/028ae6a9dfd6e0e960f11d2b9b6cccac9daa262d/docs/fikalyndia/README.md) per inizializzazione isolata, configurazione, localizzazione, test e gate di rilascio.

## Perimetro iniziale

| Filiera | Riferimenti di progetto |
|---|---:|
| Frutto: succo, confettura, fermentato, birre, amaro | 6 |
| Pala: cosmetica, fertilizzante, ammendante, biochar e biomassa | 7 |
| Apicoltura complementare | 1 |
| Coltivazioni dedicate B2B in serra | 6 |

Il modulo applicativo implementa 10 registri operativi con accesso per entità e tenant, profilo commerciale e localizzazione italiana, icona del brand v4.2, base native CRM/catalogo/preventivi/ordini/WMS e altri moduli Open Mercato. I prezzi sono riferimenti indicativi, non transazioni; nessun dato cliente o fattura è inserito. La localizzazione precedente riusa 16.588 chiavi compatibili; le altre hanno fallback inglese.

## Verifica e integrazione

- Test locali del modello di riferimento e schema: 3/3 PASS (Node 24.24.0, prima del commit).
- Installazione dipendenze, generazione, typecheck, build e test runtime con database separato: da eseguire sul commit fissato. Le operazioni di sito e ERP restano distinte.
- Importazione nel catalogo vendibile, configurazione EUR/IVA, API tra sito e gestionale, relazioni vincolanti fra lotti, integrazione contabile/SDI: prossimi gate, non dichiarati pronti.
- Non attivare CI GitHub Actions o servizi produttivi senza specifica autorizzazione. Non commitare dati personali o segreti.
