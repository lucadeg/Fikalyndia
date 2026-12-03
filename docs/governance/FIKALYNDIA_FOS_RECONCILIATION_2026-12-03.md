# FIKALYNDIA — FOS / GitHub reconciliation and restart dossier

**As-of:** 2026-12-03, Europe/Rome.  
**Source-of-truth:** live FOS backend `mini-pc1:3001` plus verified GitHub repository `lucadeg/Fikalyndia`.  
**Evidence state:** document-preservation and work planning; **NO-GO** for permits, production, project-finance approvals or any underground construction.

## Identity and record ownership

| Control | Verified |
|---|---|
| FOS project ID | `prj_fikalyndia` |
| FOS governance | stage `DISCOVERY`, risk `UNKNOWN`, owner `UNASSIGNED`, budget €0 **not a claim that investments cost zero** |
| Repository | https://github.com/lucadeg/Fikalyndia |
| GitHub `main` inspected commit | `950c3c539d767b7f0268e3deca1875ba78b41344` (before this reconciliation commit) |
| Project goals | 4 |
| Project epics | 11, including `E-FIKA-LEGAL` for the 9 legally provisioned tasks |
| Scoped Kanban tasks | 10, all `todo` with partial progress only where source evidence exists |
| Legally provisioned Kanban tasks | 9, all still open; 19 Kanban tasks total |
| Sprint notes | 6 indices, phase unchanged from `0`; not calendar deadlines |
| Checklist sections | 5, including legal compliance section with 0/9 completed |
| Checklist items | 39: **14 verified done, 25 pending**. The 9 legal sign-offs are all open. |
| Project-hub documents | 5 total, including original audit/handoff/decision log and exact-head QA evidence. |
| FOS health | `/api/health` HTTP 200 |
| Data integrity | SQLite `PRAGMA quick_check=ok` |
| Project native chats | 0; `externalSync=not_configured` (not silently imported) |

A previously registered and **separate** FOS project `IPOGEO-2026` exists: `IPOGEO - Ufficio innovazione demaniale`, stage `DISCOVERY`, 18 pre-existing Kanban tasks, 1 gate/DoD checklist. That record and its scope were **not altered**. A written authorization/architectural crosswalk is required before sharing area, cost, source data or completion status between the projects.

## Internal task ↔ epic ↔ sprint matrix

| FOS task | Epic | Sprint note | Task progress | Blocking acceptance |
|---|---|---:|---:|---|
| `FIKA-MASTER` | `E-FIKA-MASTER` | S0 | 60% | Binary DOCX original plus image evidence absent on GitHub |
| `FIKA-FINANCE` | `E-FIKA-FINANCE` | S0 | 0% | Grants, HACCP, suppliers, revenue and liquidity not verified |
| `FIKA-IP01` | `E-FIKA-IP01` | S1 | 40% | Pilot, site, finance and release; GitHub PR #1 **Draft** |
| `FIKA-IP02` | `E-FIKA-IP02` | S1 | 40% | Rack yield, energy, market, site; GitHub PR #2 **Draft** |
| `FIKA-IP03` | `E-FIKA-IP03` | S1 | 40% | Botanical sourcing, dryer, permits; GitHub PR #3 **Draft** |
| `FIKA-IPLINK` | `E-FIKA-IPINTEGRATION` | S1 | 25% | Authenticated mapping to `IPOGEO-2026` and cost allocations |
| `FIKA-IQUBE` | `E-FIKA-IQUBE` | S2 | 60% | **15/15 unit tests PASS** at `cf0b072`; real-site engineering and costs still open |
| `FIKA-IQBRICK` | `E-FIKA-IQBRICK` | S2 | 60% | **20/20 core + 97/97 robotics PASS**, catalog 56 parts; qualified prototypes, structural/safety evidence still open |
| `FIKA-GDOC` | `E-FIKA-GDOC` | S3 | 25% | Read permission, full content and identity vs Mr Vinx IQube |
| `FIKA-FOS` | `E-FIKA-FOS` | S4 | 75% | Checklist, epic, sprint and dossier records verified. **External chat sync and physical release gates** remain open |

*The task percentages indicate **documented acceptance substeps only**, not overall project completion. FIKA-FOS now has 3/4 substeps (75%). All 10 project tasks and 9 auto legal tasks remain `todo`, no physical/release gates closed. Updates used optimistic concurrency task-version and live readback.*

**Dependency policy:** recorded task dependency IDs all resolve within `prj_fikalyndia`; goal↔epic IDs read back after writing. Do not equate project-development sprint descriptions with physical construction schedules.

## Sources and discrepancies

1. **Main Master:** `README.md` and `docs/master/FIKALYNDIA_Master_Project_v2.2_2026-10-07_ESTRAZIONE_TESTUALE.md` are accessible. Original DOCX of **71,036,241 bytes**, 37 embedded media, SHA-256 `f7830136249524f3e63280ef767c75a62837fd68b89b059bb52a0688f91940a9` was verified from the ChatGPT conversation attachment (valid ZIP/OOXML). **It is not a GitHub file yet.** The text-only Markdown is not a substitute for the 37 illustrations.
2. **IPOGEO 01–03:** PR [#1](https://github.com/lucadeg/Fikalyndia/pull/1), [#2](https://github.com/lucadeg/Fikalyndia/pull/2), [#3](https://github.com/lucadeg/Fikalyndia/pull/3) all open and Draft when checked. Their documents are in branch, not in `main`. Their figures, grants and yields are prefattibilità assumptions, not operating results.
3. **IQUBE:** original `docs/incoming/Mr Vinx IQube.docx`, revised documents `docs/iqube`, parametric engineering model and tests are on `main`. PR [#4](https://github.com/lucadeg/Fikalyndia/pull/4) is verified **merged**; this is not proof of construction authorization.
4. **IQBRICK:** `projects/IQBRICK_3D_MODULAR` contains docs, OpenSCAD, BOM, safety defaults and Python tests on `main`; PR [#5](https://github.com/lucadeg/Fikalyndia/pull/5) is verified **merged**. Physical qualification remains open.
5. **External Google Doc:** https://docs.google.com/document/d/1lvV7CmB9OqQm7XltfwNewiOGXacfwDaGtwpmwOXrmyw/edit . Previous attempt recorded 403 Docs / 404 Drive / 401 unauthenticated export. **Identity with `Mr Vinx IQube.docx` remains unverified.** No conjectural content imported from this URL.
6. **FOS transient incident:** Kanban POST returned HTTP 500, incident `beade440-5cf6-4837-a56f-f573295c0ee2` during task creation. Subsequent **idempotent retry** completed all task inserts and GET readback; internal root cause was not isolated. Do not claim a backend defect fix.

## Decision log

- D01 — Preserve FIKALYNDIA v2.2 as authoritative business-plan text; source is *not* full visual document in GitHub until original DOCX is uploaded and SHA-256 read back.
- D02 — Keep `IPOGEO-2026` distinct. Cross-link to IPOGEO modules via explicit IDs and a future cost-center map; no stage/priority/deadline/assignee modification.
- D03 — Release remains **NO-GO**. Never merge Draft PR #1–#3 or close site/food-safety/finance DoDs without actual acceptance evidence.
- D04 — Treat IQUBE and IQBRICK merged **documentation and code**, not validated buildings/machines.
- D05 — External chat is not synchronized natively; FOS project-hub handoff document is a management summary, not a chat-import substitute.
- D06 — No automatic tasks, existing assignments, due dates, priorities or automations were modified.

## Resume sequence and acceptance checks

**R01.** Publish the complete DOCX using an authorized binary transfer to GitHub; validate remote bytes against the SHA-256 and 37 media, then correct its README reference and FOS checklist.  
**R02.** Resolve Google Docs ACL in the connected Google account; retrieve the exact source and decide whether it is the already-preserved IQube document or distinct.  
**R03.** **Completed (software-only):** IQUBE 15/15, IQBRICK core 20/20, robotics 97/97, catalog 56 parts/3 kits/0 errors. Tests were executed on a clean Windows laptop checkout of exact commit `cf0b072c8093c6bd1587c5b39635a29ede8b65de` with Python 3.13.17. Results, reproducible commands and log checksums are recorded in [QA report](FIKALYNDIA_QA_IQUBE_IQBRICK_2026-12-03.md). Physical testing is still unexecuted.  
**R04.** Complete site-specific feasibility for P01–P03 and common infrastructure, then update the pre-existing FOS IPOGEO only after a formally verified crosswalk.  
**R05.** Obtain grant/credit/market evidence and complete the legal and engineering DoDs before requesting PR merge/release.  
**R06.** Reconcile each FOS project task progress and checklist completion by actual evidence, and read back epics, sprint notes, linked docs and dependencies after changes.

**No background sync, independent owner approvals, permits, 3D prototypes, paid customers or grant awards have been claimed.**

## Final live FOS readback — after engineering QA and legal traceability

Final authoritative state at 2026-12-03 after readback:

| Validation | Result |
|---|---|
| FOS project | `prj_fikalyndia`, still `DISCOVERY` |
| Goals / epics | **4 / 11** |
| Kanban tasks | **19**: 10 project + 9 auto legal; **all 19 linked to valid epic IDs**, all `todo` |
| Legal governance | Epic `E-FIKA-LEGAL` attached to goal `G-FIKA-GOV`; 9 `LEGAL-AUDIT-V1-*` tasks remain `HOLD_PENDING_REVIEW` with pre-existing board IDs and unchanged priority, owner, dates |
| Project checklists | **5 sections / 39 items / 14 done**, 25 pending; dedicated legal section 0/9 done |
| Sprint | Six notes S0–S5, phase `0` unchanged; legal gates mapped to S5, unit-test evidence to S2 |
| Documents | **5** project-hub documents, including QA test evidence; handoff and audit docs updated with verifiable markers |
| Native chat / external ChatGPT sync | **0** / `not_configured`: source conversation not imported |
| Integrity | All scoped task→epic and dependency IDs resolved; FOS readback passed; SQLite `PRAGMA quick_check=ok` |

### Exact-source software test evidence

Tested **one clean checkout** on `Laptop_3lucadeg`, SHA `cf0b072c8093c6bd1587c5b39635a29ede8b65de`: **15/15 IQUBE, 20/20 IQBRICK, 97/97 robotics Python unit tests, 132/132 PASS**, plus **56 catalog parts, 3 kits, 0 validation errors**. Exit status 0 for each process. Log files (not repository source): `C:\Users\Deglu\.hermes\staging\fikalyndia-qa-20261203\`. Signed SHA-256 sums recorded in [exact-head QA report](FIKALYNDIA_QA_IQUBE_IQBRICK_2026-12-03.md). Source code was not modified to obtain PASS.

### Preserved open risks and incidents

- **No native FOS chat synchronization.** An internal project-hub handoff document preserves the summary and project identities, not the original chat transcript.
- **Master DOCX** original binary and 37 media not in GitHub; local ChatGPT upload integrity verified but cannot be treated as repository source until remote-byte check succeeds.
- **Google Doc URL** cannot be authenticated in the connected Google workspace; identity against existing `Mr Vinx IQube.docx` remains open.
- **IPOGEO PR #1–#3** remain Draft/Open and outside `main`; **IQUBE PR #4 and IQBRICK PR #5** are already merged. No construction/permit/food-law/financial acceptance obtained.
- **Intermittent FOS Kanban HTTP 500**, incident `beade440-5cf6-4837-a56f-f573295c0ee2` at first submission, followed by verified successful idempotent retry; **root cause not proven or fixed**. Follow-up root-cause analysis needs backend logging/reproduction, not arbitrary status changes.

**Final decision: NO-GO for physical deployment or finance commitments.** The FOS Kanban/epic/checklist/sprint/document **record reconciliation itself is complete and read back**. Production compliance and external chat/document access are independent pending gates.
