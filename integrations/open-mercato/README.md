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
