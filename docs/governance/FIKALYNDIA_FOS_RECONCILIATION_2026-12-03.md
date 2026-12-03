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
| Project epics | 10 |
| Scoped Kanban tasks | 10, all `todo` with partial progress only where source evidence exists |
| Legally provisioned Kanban tasks | 9, all still open; 19 Kanban tasks total |
| Sprint notes | 6 indices, phase unchanged from `0`; not calendar deadlines |
| Checklist sections | 4 |
| Checklist items | 30: 12 verified and marked done, 18 pending |
| Project-hub documents | 4 total, including three reconciliation/handoff/decision records written during this action |
| FOS health | `/api/health` HTTP 200 |
| Data integrity | SQLite `PRAGMA quick_check=ok` |
| Project native chats | 0; `externalSync=not_configured` (not silently imported) |

A previously registered and **separate** FOS project `IPOGEO-2026` exists: `IPOGEO - Ufficio innovazione demaniale`, stage `DISCOVERY`, 18 pre-existing Kanban tasks, 1 gate/DoD checklist. That record and its scope were **not altered**. A written authorization/architectural crosswalk is required before sharing area, cost, source data or completion status between the projects.

## Internal task ↔ epic ↔ sprint matrix

| FOS task | Epic | Sprint note | Task progress | Blocking acceptance |
|---|---|---:|---:|---|
| `FIKA-MASTER` | `E-FIKA-MASTER` | S0 | 40% | Binary DOCX original plus image evidence absent on GitHub |
| `FIKA-FINANCE` | `E-FIKA-FINANCE` | S0 | 0% | Grants, HACCP, suppliers, revenue and liquidity not verified |
| `FIKA-IP01` | `E-FIKA-IP01` | S1 | 40% | Pilot, site, finance and release; GitHub PR #1 **Draft** |
| `FIKA-IP02` | `E-FIKA-IP02` | S1 | 40% | Rack yield, energy, market, site; GitHub PR #2 **Draft** |
| `FIKA-IP03` | `E-FIKA-IP03` | S1 | 40% | Botanical sourcing, dryer, permits; GitHub PR #3 **Draft** |
| `FIKA-IPLINK` | `E-FIKA-IPINTEGRATION` | S1 | 25% | Authenticated mapping to `IPOGEO-2026` and cost allocations |
| `FIKA-IQUBE` | `E-FIKA-IQUBE` | S2 | 40% | Runnable tests on current SHA, real-site engineering and costs |
| `FIKA-IQBRICK` | `E-FIKA-IQBRICK` | S2 | 40% | Test logs, qualified prototypes, structural/safety evidence |
| `FIKA-GDOC` | `E-FIKA-GDOC` | S3 | 25% | Read permission, full content and identity vs Mr Vinx IQube |
| `FIKA-FOS` | `E-FIKA-FOS` | S4 | 50% initial* | Full native chat sync, release-gate closure and evidence |

*The FOS task progress was based on 2/4 original subtasks at first creation; sprint/checklist/document reconciliation later completed, but **overall project release remains NO-GO**. Any final task-progress readjustment must use FOS task-version optimistic concurrency and avoid claiming native chat integration. No task has been closed.*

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
**R03.** Execute the IQUBE and IQBRICK Python test suites on the exact `main` SHA; record logs and test outcomes, separate failing implementation from unexecuted tests.  
**R04.** Complete site-specific feasibility for P01–P03 and common infrastructure, then update the pre-existing FOS IPOGEO only after a formally verified crosswalk.  
**R05.** Obtain grant/credit/market evidence and complete the legal and engineering DoDs before requesting PR merge/release.  
**R06.** Reconcile each FOS project task progress and checklist completion by actual evidence, and read back epics, sprint notes, linked docs and dependencies after changes.

**No background sync, independent owner approvals, permits, 3D prototypes, paid customers or grant awards have been claimed.**
