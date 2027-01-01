# Fikalyndia B2B prospect batch — CRM intake

**Batch:** fikalyndia-b2b-2026-12-27-v4  
**Status:** proposed intake only; no CRM writes, no outreach.  
**Scope:** Campania and Apulia, prospective premium food buyers (hospitality, restaurants, distributors and related businesses).

The exact 42-column CSV is held in the owner's private workspace, not in this public repository. Obtain version 4 of the named file from the owner through an access-controlled channel. Do not commit it, put it in website assets, publish a download URL, or upload it to public CI logs/artifacts. The manifest identifies the exact file by byte count and SHA-256 without exposing records.

## Intake validation

From this directory, run Python 3 (standard library only):

`python validate.py /path/to/private/Fikalyndia_Prospect_B2B_Puglia_Campania_2026-12-27.csv`

The validator is read-only and outputs only counts. Integrity PASS does not establish that the contacts are active, legally contactable, or unique companies. This snapshot contains 2,212 source rows, 1,982 with both primary contact channels, 2,208 with at least one channel including registry alternatives, and 107 with every required source field present. Missing primary contacts must remain missing; registry PEC is not an ordinary marketing email.

## Proposed mapping (not a confirmed CRM API contract)

| Source columns | Proposed CRM destination |
| --- | --- |
| lead_id, tipo_record, codice_struttura | source external ID, record type, facility identifier |
| denominazione_sociale, nome_commerciale, partita_iva | company legal/trading name, VAT ID (string; preserve leading zero) |
| fatturato_eur, anno_fatturato | revenue amount and fiscal year; no estimates or zero imputation |
| nome_titolare_o_rappresentante_pubblico, ruolo | public business representative and role; access restricted |
| email_aziendale, telefono_aziendale, sito | company channels and website |
| email_alternativa_registro, telefono_alternativo_registro | separate registry channels, never silently promoted |
| regione, provincia, comune | territory |
| segmento, priorita, linea_fikalyndia, evidenza_premium, classificazione | qualification tags and targeting evidence |
| stato_completezza, campi_mancanti, verifica_piva, verifica_fatturato, stato_verifica, metodo_verifica, confidenza_fonte, riscontro_registro_guida, note_verifica | source quality flags, verification notes |
| fonte_identita, fonte_fatturato, fonte_contatti, fonte_ruolo, fonte_target, fonte_riscontro, fonti_ricerca, data_aggiornamento_fonte, data_ricerca | provenance and timestamps |
| consenso_marketing | source consent evidence only; campaign eligibility initially false |

Preserve original values separately from normalized values. Canonicalize telephone formatting (including spreadsheet apostrophe) and VAT representation without guessing. Parse revenue/year only after checking locale and missing values. Use external source ID plus batch namespace for idempotent staging. Resolve duplicate legal entities by validated VAT, then review possible matches by legal name and location; do not merge distinct facilities just because they share contacts. Empty fields must not overwrite previously verified CRM values.

## Acceptance checklist

- [x] Exact source version, schema, integrity and source counts locally reconciled; original/altered digest, schema and metrics checks passed (4/4).
- [ ] Identify actual authorized CRM instance, entity schema, import access and retention policy; map the proposed fields to real fields.
- [ ] Approve applicable data handling and outreach rules; enforce restricted access, opt-out and suppression. No bulk outreach or consent inferred from public availability.
- [ ] Dry-run the private source against existing CRM records, produce only aggregate create/update/conflict/reject counts, reconcile branch/facility relationships and incomplete records.
- [ ] Owner approves dry-run and import; transactional/idempotent import with rollback, no automated marketing.
- [ ] Read back actual record IDs/aggregate counts in the authorized CRM, reconcile errors, and update FOS project records only with verified native evidence.

The FOS project identity is documented in the existing governance dossier. No live FOS state or CRM schema was verified in this change, and no FOS status or production data was changed.
