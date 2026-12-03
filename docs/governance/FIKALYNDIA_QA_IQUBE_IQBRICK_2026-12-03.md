# FIKALYNDIA — verified IQUBE / IQBRICK Python QA evidence

**Date:** 2026-12-03 • **Device:** `Laptop_3lucadeg`, Windows • **Runtime:** Python 3.13.17.  
**Exact tested source commit:** `cf0b072c8093c6bd1587c5b39635a29ede8b65de` ([GitHub permalink](https://github.com/lucadeg/Fikalyndia/commit/cf0b072c8093c6bd1587c5b39635a29ede8b65de)).  
**Checkout path (one worktree, inside user rule):** `C:\Users\Deglu\.hermes\Fikalyndia`  
**Working tree before test:** clean, `git status --porcelain` empty.

## Verified execution results (real local run)

| Suite | Exact command and relative execution directory | Result |
|---|---|---|
| IQUBE economic/engineering parameters | repository root: `python -B -m unittest discover -s tests -p test_iqube_one_hectare_model.py -v` | **15/15 PASS**, exit 0 |
| IQBRICK catalog validator | `projects/IQBRICK_3D_MODULAR`: `python -B tools/validate_catalog.py` | **56 parts, 3 kits, 0 validation errors**, exit 0 |
| IQBRICK core and safe defaults | `projects/IQBRICK_3D_MODULAR`: `python -B -m unittest discover -s tests -p test_iqbrick.py -v` | **20/20 PASS**, exit 0 |
| IQBRICK robotics concept and safeguards | `projects/IQBRICK_3D_MODULAR`: `python -B -m unittest discover -s robotics/tests -p test_*.py -v` | **97/97 PASS**, exit 0 |
| **Total Python tests** | three `unittest` suites | **132 passed, 0 failed, 0 skipped** |

The test results assert software/catalog behavior and *fail-closed safety defaults*, and explicitly **do not** certify load-bearing parts, operational robots, commercial machine safety, food-contact quality, the geological site, excavation, or underground construction.

## Original laptop log evidence and SHA-256

All QA files are **in the user's `.hermes` folder**, not the repository checkout.

Directory: `C:\Users\Deglu\.hermes\staging\fikalyndia-qa-20261203`

| Log | SHA-256 |
|---|---|
| `iq_model.log` | `81447b573a181a6da52360c6b6c873e138cd20d4abf26c5f8ce2a6c0ba743b0b` |
| `iqbrick_catalog.log` | `407476e8f25c7bbb3be1d1d2e904feaf6b2dd8e639a338c6d4514a1cc27ae531` |
| `iqbrick_unit.log` | `d4f873e0e832cb61fb01afeeb24f0d1365704b38980f9818a0dece69f55c83e1` |
| `iqbrick_robotics.log` | `456f758171e88152c18f72bbd3dc6a0ffc15f357f670e842f87d0f213cdb1cd2` |

Exact runner script in `.hermes\staging\fikalyndia-qa-20261203.cmd`, not checked into the repository. No edits to tracked project sources were necessary to make these suites pass.

## Acceptance and release consequences

- **PASS:** IQUBE computational unit tests and IQBRICK catalog/core/robotics **software** unit tests on the exact SHA.
- **PENDING:** physical prototypes, mechanical testing, structural calculations signed by a responsible engineer, machine safety certification, regulatory permits, buyer qualification, real site/soil data.
- **PENDING:** direct authenticated access and source identity of the external Google Doc.
- **PENDING:** original FIKALYNDIA DOCX binary v2.2 (37 original high-resolution boards) published on GitHub and SHA-256 readback.
- **PENDING:** IPOGEO Draft PR #1, #2 and #3 production acceptance and release gates.

**DoD rule:** Successful unit tests must not be used to advance project governance beyond `DISCOVERY` or to mark construction/robotic commissioning approved.

## FOS reconciliation

Intended FOS project: `prj_fikalyndia`. The specific software test DoD can be marked complete in `FIKA-IQUBE` and `FIKA-IQBRICK` with this source-head and log evidence. The overall task remains incomplete until site-specific, physical, and legal gates are met. Preserve all due dates, priorities, and assignees unchanged.
