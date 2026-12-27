# Fikalyndia ↔ Open Mercato integration (phase 1)

## Scope and evidence

The existing GitHub Pages site creates local drafts. This change adds a same-origin API gateway and opt-in client for its contact, non-binding reservation, and cultivation request forms. The existing drafts remain available when the gateway is disabled or absent. No ERP instance has been selected or deployed, no CRM records or orders have been written, and no credentials are included.

Native Open Mercato contracts were inspected in the owner repositories:
- POST /api/customers/deals (201, id); scope, source, title and description are validated by the native CRM.
- GET /api/customers/deals/{id} (deal object with id, organizationId, tenantId, source, status, closureOutcome).
- GET /api/catalog/products (items; id, channelId, isActive query filters, public projection from explicitly allowlisted product IDs only).

One deal per submitted request is created, with details in the deal description for manual qualification. No automatic company/person creation, consent grant, accepted order, invoice, payment, stock allocation or fulfillment. No full ERP synchronization is claimed. Catalog fields intentionally exclude pricing, quantities, costs and private metadata until channel and commercial qualification are approved. Receipt status is limited to received/review_closed/reconciliation_required. Closing a deal never means an accepted order.

## API contract

All paths are relative to the approved HTTPS website origin. No arbitrary upstream API proxy. No CORS cross-origin access. No ERP token in any browser response.

| Method | Path | Contract |
|---|---|---|
| GET | /api/fikalyndia/capabilities | disabled by default; when enabled, approved privacy URL and version |
| POST | /api/fikalyndia/requests | JSON request; same Origin; Authorization: Bearer [64 random hex characters]; 201 received, 200 replay, 202 reconciliation_required, 409 different payload for same receipt |
| GET | /api/fikalyndia/status | Authorization: Bearer [same secret]; 200 minimal state, 401/404 without valid receipt |
| GET | /api/fikalyndia/catalog | allowlisted active products in configured sales channel; key, SKU, title, quoteOnly |

Request types: contact (name/email/topic/message), reservation (name/email/customer/items/nonbinding, age declaration for alcohol), cultivation (name/email/company/location/frequency/model/items or custom crop+quantity/nonbinding). Optional company, phone and notes are validated; all requests require the current privacyVersion. Client-provided price, scope, arbitrary IDs and other unknown fields are rejected. Maximum body 16 KiB. No automatic marketing. The browser only submits after an explicit separate click and acknowledgment of the online privacy notice.

## Configure and deploy (owner approval required)

Runtime: Node 24, built-in HTTP/fetch/SQLite, no external dependencies. Listen on loopback behind the approved HTTPS reverse proxy. Serve the existing website and /api/fikalyndia/* on the **same origin**; GitHub Pages alone cannot run this backend. The current public Pages site remains draft-only (capabilities route absent). Do not enable until an actual HTTPS origin, controller/privacy notice, deployment secrets, retention, spam controls and tenant organization have been approved.

Environment variables (values intentionally omitted):
- FIKA_ERP_ENABLED (default false; explicit true only after gates)
- FIKA_PUBLIC_ORIGIN (exact HTTPS origin)
- FIKA_PRIVACY_URL (approved same-origin HTTPS online processing notice)
- FIKA_PRIVACY_VERSION (immutable notice version)
- OM_BASE_URL (exact HTTPS ERP origin)
- OM_TENANT_ID, OM_ORGANIZATION_ID, OM_CHANNEL_ID (verified UUIDs)
- OM_API_TOKEN (dedicated service credential, scoped to only customers.deals.view/manage and catalog.products.view; store in server secret manager)
- FIKA_PUBLIC_PRODUCTS (JSON of website product keys to verified product UUIDs)
- FIKA_DB_PATH (private persistent SQLite file, permissions 0600; secure directory and backups)
- FIKA_RECEIPT_SECRET (server secret at least 32 characters; stable across restarts)
- PORT (default 8787), HOST (default 127.0.0.1)

Run from this directory: `node gateway.mjs`. Integrate a single-instance gateway behind the reverse proxy; set request body/time limits and external IP/bot throttling there. Built-in throttling uses socket IP and is defense-in-depth, not a distributed limiter. No payload logging, including proxy/APM. Set approved ledger retention and access policy; receipt secrets are bearer capabilities and should not be shared. The ledger contains only keyed digests, receipt state, internal deal ID and creation time, not request payloads. Storage must remain persistent and backed up. For uncertain writes, search native CRM for the recorded reference in deal description and reconcile privately before retrying; do not clear pending rows blindly. The current code deliberately has no public replay/administrative endpoint.

## Tests

`node --test gateway.test.mjs` — deterministic contract, validation and loopback HTTP tests using a synthetic upstream; not a live ERP test. `node --check ../../website/erp-client.js` — browser script syntax, not browser E2E.

## Remaining acceptance gates

- Pin the actual Open Mercato deployment and verify service principal, tenant/org/channel and source/response contracts in staging.
- Verify reverse proxy, online privacy/legal wording and rate/abuse controls; test actual browser forms, offline fallback, expired/stale notices and ERP outages.
- Implement authenticated account/customer workflow and native customer deduplication (including private 2,212 prospect batch via PR #15), quotes, accepted orders, catalog prices, stock/lot traceability, invoices, payment, fulfillment and event/webhook reconciliation. These are not enabled in phase 1.
- Add native reconciliation tooling, durable retention enforcement, load/availability testing and operational monitoring before production activation.
- UI strings use local i18n dictionary (Italian/English only, existing site language Italian). Other 38 locales and responsive browser tests remain open. No layout redesign.
- FOS live project read blocked (401); no governance state has been modified.

## Phase 2 — native quote/order workflow (controlled operator and readback)

The same gateway now optionally projects a receipt-bound commercial stage in GET /api/fikalyndia/status. An operator-only CLI qualifies the request against an existing, explicitly linked CRM customer, creates a draft quote with native product IDs, and converts an accepted quote to an order only after an explicit operator confirmation and version check. There are no public sales mutation routes. Existing phase-1 behavior is unchanged when disabled.

Verified native source contracts (owner Open Mercato fork):
- POST /api/sales/quotes → 201 {id}; GET /api/sales/quotes?id=...&channelId=... → scoped document projection.
- POST /api/sales/quotes/convert → 200 {orderId}; this native command replaces the quote with an order, copies metadata and uses the quote ID as the order ID when specified. It checks the quote version under a pessimistic lock using the x-om-ext-optimistic-lock-expected-updated-at header.
- GET /api/sales/orders?id=...&channelId=... → scoped document projection.
- GET /api/sales/{invoices,payments,shipments}?orderId=... → existence checks; if IDs cannot be verified or an API is unavailable, the corresponding value is unavailable.

Additional environment variables:
- FIKA_COMMERCIAL_ENABLED=true (separate feature gate; false by default).
- OM_SALES_READ_TOKEN (dedicated scoped readback credential; sales.quotes.view, sales.orders.view; invoice GET requires sales.invoices.manage in the inspected native version, so omit that permission unless explicitly approved; invoice status becomes unavailable).
- OM_SALES_WRITE_TOKEN (distinct private operator credential; required only by CLI; native quote/order permissions and scoped catalog/deal reads).
- OM_QUOTE_DRAFT_STATUS_ID, OM_QUOTE_ACCEPTED_STATUS_ID (distinct verified native status dictionary UUIDs; do not invent).
- FIKA_ALLOW_ORDER_CONVERSION=true (operator-only opt-in; enable only with verified native optimistic lock enabled and accepted commercial/legal conditions). Never enable automatically.

Run CLI in the private operator environment with JSON on stdin (never put credentials in the command line). The reference is the hashed receiptReference stored in the native deal description, not the customer's bearer receipt. Use the existing CRM to qualify and link customer/company to the deal before issuing the quote.

```
node commercial-cli.mjs quote < private-quote-input.json
node commercial-cli.mjs convert < private-convert-input.json
node commercial-cli.mjs reconcile < private-reconciliation-input.json
```

Quote input: reference, customerId, lines [{key,quantity,unitPriceNet,taxRateId,quantityUnit}]. The line price and approved tax rate are provided by the authorized operator, not by the website; only active, non-quote-only allowlisted products in the configured channel may be used. No local VAT/tax calculation. The native ERP calculates totals. Alcohol requires a recorded adult declaration, which alone is not a legal sales qualification.

Conversion input: reference, quoteId, expectedUpdatedAt, confirm (exact string CONVERT_ACCEPTED_QUOTE). The native quote must be in the configured accepted status, still valid, and have the exact version. A separate operator must verify true acceptance, legal/commercial eligibility, totals, stock and fulfillment before running this mutation; this code cannot prove those conditions from the dictionary status alone. No automatic checkout. This native command removes the original quote; preserve the native audit history.

Reconciliation input: reference, documentId. The command performs readback and updates only the private linkage ledger; no native sales mutation. Pending quote requests cannot automatically be recreated; locate the native quote by its exact receipt and quote digest metadata, then reconcile that ID. Conversion has a deterministic order ID; after an ambiguous response verify the existing order and reconcile. Never blindly retry the native conversion. Native quotes/orders are authoritative and the private SQLite ledger is only a receipt-to-document index plus operation-state guard. Preserve it together with phase 1; take encrypted backups and restrict operator access.

Website projection: quote_registered, order_registered, commercial_reconciliation or commercial_unavailable. It never includes ERP IDs, customer identity, prices, tracking numbers or internal status codes. For an order, presence of invoice/payment/shipment records is reported independently as recorded/not_recorded/unavailable; presence is not payment settlement, a legally issued invoice or delivered shipment. No create-payment, issue-invoice, reserve-stock or ship operation was added.

Testing: `node --test gateway.test.mjs commercial.test.mjs` — 14/14 pass locally; uses temporary SQLite and synthetic native responses, including version conflict, lost responses, cross-tenant readback and unauthorized receipt. Actual deployment and browser-device E2E remain open. Local Italian/English strings preserve existing layout; 38 other locales remain open.

Remaining phase 3: qualified bulk prospect import and customer deduplication (PR #15); inventory/lot availability, approved channel pricing, invoice issuance (including applicable fiscal workflow), payment provider and settlement, dispatch, delivery/returns, webhooks with durable event outbox/replay, and real staging verification. These remain unimplemented; no production write was performed.

## Phase 3 — private prospect intake and qualified ERP public pricing

### Prospect batch

The independently published PR #15 is the source of the manifest. The exact private v4 CSV was recovered and verified against SHA-256 and all 42 column headers; the complete CSV is deliberately **not** in Git. The source remains in the owner's private archive. The offline audit (no network) yielded 2,212 source records, 912 conservative create candidates, and 1,300 held: 1,194 incomplete legal identity/VAT, 79 incomplete or invalid primary contact pairs, 23 shared identity/contact signals, and 4 possible inactive/liquidation records. Categories are mutually exclusive by first matching rule. Candidate is not proof of active VAT registration or an approved marketing contact. 0 marketing opt-ins.

`prospect_import.py` performs three separate operations:
- audit: exact source integrity and classification, aggregate only; no ERP access.
- plan: paginated scoped native company identity reconciliation, no mutation. Native exact reference/VAT, legal/trading name, business email and phone signals are used. Existing matches (other than an exact previously imported reference) are held for manual review; no merge or overwrite. The digest binds exact scope, field mapping, full native identity snapshot and candidate decisions.
- apply: explicit opt-in, separate write credential, approved plan digest, local single-writer SQLite lock, maximum 25 create-only candidates per run. Rechecks the plan after acquiring the lock and the candidate immediately before each create. Confirms native ID, VAT, source reference, email and phone on readback. On any uncertain write, the ledger stays pending, further writes stop, and only verified native readback can reconcile. No automatic retry or deletion. Use one controlled importer and prevent parallel native company imports/edits during this process; local lock is not a distributed ERP lock.
- reconcile: read-only native lookup and private ledger update when the exact reference/VAT/contacts resolve uniquely. A crash can leave a writer lock: an operator must check processes/native receipts before clearing that local lock. No blind clearing, deletion or mass overwrite.

Native routes/source validated: GET/POST /api/customers/companies, native companyCreateSchema, company profile custom-field handling (customFields and cf_ readback), scope and pagination. The table must return an explicit stable total and scope on every item; otherwise fail closed. No personal representative is automatically split into first/last names or created; no inferred revenue, consent, campaigns, or contact enrichment. The source retains all raw fields privately.

Configuration: OM_BASE_URL (HTTPS), OM_TENANT_ID, OM_ORGANIZATION_ID, OM_PROSPECT_READ_TOKEN (customers.companies.view); for apply, separate OM_PROSPECT_WRITE_TOKEN (manage + view, tenant/org scoped), FIKA_PROSPECT_IMPORT_ENABLED=true. OM_PROSPECT_VAT_FIELD and OM_PROSPECT_REFERENCE_FIELD must be actual existing string custom field keys on the native company profile; provision and confirm them in staging first, including existing VAT coverage. Never use a broad administrator token. Store private SQLite path outside website/repository with restricted permissions and backup. Explicit owner approval after the real dry-run is required before importing.

Commands (paths are private):
```
python prospect_import.py /private/source.csv
python prospect_import.py /private/source.csv --mode plan
python prospect_import.py /private/source.csv --mode apply --approve-plan APPROVED_SHA256 --ledger /private/intake.sqlite --limit 10
python prospect_import.py /private/source.csv --mode reconcile --reference PRIVATE_BATCH_REFERENCE --ledger /private/intake.sqlite
```
No real native dry-run or write has occurred here. Source audit is real; unit tests use synthetic records/native responses. No status is asserted for the 912 candidates in an actual CRM.

### Public catalog pricing

Native GET /api/catalog/prices supports productId, channelId, currencyCode, priceKindId, quantity and quantityUnit. The gateway now optionally reads an explicitly allowlisted product-level price ID with an approved price kind. It requires the exact active product and channel, EUR, explicit public-only null audience/variant/offer selectors, an effective date range, quantity 1 and identical base/sales unit. Incomplete pages, duplicate IDs, missing fields, discounts/tier ambiguity, wrong audience or upstream errors hide the price. Return only gross amount, currency, unit and indicative flag, not internal IDs, tax costs, margins or private metadata. The existing landing shows the ERP indicative price alongside the catalog list; it does not overwrite local draft totals or accept payment.

FIKA_PUBLIC_PRICING_ENABLED=true (separate feature gate; false by default), FIKA_PUBLIC_PRICE_KIND_ID (approved public price-kind UUID), FIKA_PUBLIC_PRICE_IDS (JSON website key -> individually approved price UUID). Verify actual native response and pricing law/commercial qualification before activating; actual product/price IDs are not supplied here. Stock availability is **not** inferred from active catalog or price records. No verified inventory/lot endpoint was located in the inspected fork, so stock reservation/availability remains blocked rather than fabricated.

Tests: `python -m unittest prospect_import_test.py` and `node --test gateway.test.mjs commercial.test.mjs pricing.test.mjs`: 8 Python + 18 Node PASS locally (26 total). Real v4 offline audit passes. Browser syntax passes; live ERP, actual instance credentials, responsive browser E2E, other 38 languages, FOS reconciliation and production release remain open.

## Phase 4 — private fulfillment and financial-record reconciliation

The same receipt/quote/order link is used for private operator operations. The
native routes were checked against the owner Open Mercato source, including
payment and shipment create commands, invoice creation, order document factory,
and the invoice/payment/shipment/return list routes. The payment and shipment
commands enforce a parent-order optimistic version; shipment validation locks
and checks order lines. No stock or batch API is assumed.

- `fulfillment-cli.mjs snapshot`: input `{"reference":"<receipt hash>"}`. Reads the
  scoped linked order and its invoices, payments, shipments and returns. Outputs
  private record IDs/statuses and EUR totals in integer cents. Rejects incomplete
  lists (maximum 100 records per type), duplicate IDs, wrong order or an order
  version change during the read. This is a bounded reconciliation read, not a
  transactional snapshot across the ERP.
- `record`: explicitly records an external payment already received or an
  external shipment already dispatched. Does not initiate a payment, charge a
  card, buy a shipping label, reserve inventory or send an invoice.
- `reconcile`: accepts the exact original input and only reads the native
  records. A durable unique operation ID and evidence hash prevent replay;
  metadata includes the request hash, operation ID and normalized payload
  digest. On timeout or divergent readback, the operation stays pending and
  no POST is automatically retried. Recovered records must match exact
  evidence values, native ID if known, parent order and status.

Configuration (all values are supplied privately by the deployment operator):
`FIKA_FULFILLMENT_ENABLED=true`, `OM_SALES_READ_TOKEN` for snapshots.
For write/reconciliation, additionally `FIKA_FULFILLMENT_WRITE_ENABLED=true`,
`OM_FULFILLMENT_WRITE_TOKEN` (distinct from CRM and commercial tokens),
`OM_FULFILLMENT_ORDER_STATUS_ID`, `OM_RECEIVED_PAYMENT_STATUS_ID`,
`OM_EXTERNAL_PAYMENT_METHOD_ID`, `OM_SHIPPED_STATUS_ID`,
`OM_EXTERNAL_SHIPPING_METHOD_ID`. These dictionary and method IDs must be
qualified in the actual tenant before enabling. The private write token should
have only the native scoped permissions needed to read the order and create
payments/shipments (native manage permissions also grant broader actions;
never expose the token). The CLI itself offers no update or delete actions.

Example input schema (placeholders, not production data):

```json
{
  "reference": "<64 hex receipt hash>",
  "operationId": "<unique UUID>",
  "kind": "payments",
  "expectedUpdatedAt": "<native order updatedAt>",
  "confirm": "RECORD_RECEIVED_EXTERNAL_PAYMENT",
  "evidence": {
    "reference": "<external bank or settlement reference>",
    "amountCents": 2500,
    "receivedAt": "<actual ISO timestamp>"
  }
}
```

For shipments, use `kind: "shipments"`,
`confirm: "RECORD_DISPATCHED_EXTERNAL_SHIPMENT"`, and evidence
`{carrier, tracking, shippedAt, items: [{orderLineId, quantity}]}`. Quantities
must be whole units for this native endpoint. Native order-line validation
remains authoritative. Payment amount may not exceed native outstanding balance.
The operator is responsible for authenticating the external evidence before
recording; this adapter does not validate bank or carrier credentials.

Invoice/return records are read-only here: native invoice creation defaults to
zero amounts if lines are omitted and does not derive order totals, so automated
invoice writes are intentionally excluded pending a verified line/tax mapping and
fiscal issuance flow. Native stock/batches, carrier/provider webhooks, actual
payment initiation, electronic invoicing and live end-to-end testing remain
unqualified. The public website continues to expose only non-sensitive
registered-record indications through its existing receipt status API; private
record IDs, payment amounts, tracking and evidence never reach the landing page.

Tests: `node --test *.test.mjs` (28 cases) and
`python -m unittest prospect_import_test.py` (8 cases). Tests use synthetic
native responses and SQLite, not actual ERP transactions.
