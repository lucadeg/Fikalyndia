#!/usr/bin/env python3
"""Fail-closed design evidence audit, NOT a hardware safety certification.

Even all entries set to CLOSED cannot release the machine automatically:
independent real-world machine safety acceptance is always mandatory.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REQUIRED={f"G{x:02d}" for x in range(1,16)}
SHA256=re.compile(r"^[0-9a-f]{64}$")


def inspect(register:dict)->dict:
    blockers=[]
    if register.get("commissioned") is not False or register.get("hardware_motion_approved") is not False:
        blockers.append("register cannot self-authorize hardware motion")
    if register.get("overall_status")!="BLOCKED_NO_REAL_WORLD_VALIDATION":
        blockers.append("unsafe status change without independent review")
    if register.get("qualification_owner_assigned") is not True:
        blockers.append("named qualification authority not yet assigned")
    if register.get("site_specific_environment_approved") is not True:
        blockers.append("use environment not accepted")
    rows=register.get("items")
    if not isinstance(rows,list):
        return {"status":"BLOCKED","blockers":blockers+["no item records"],"machine_release_allowed":False}
    ids=[x.get("id") for x in rows if isinstance(x,dict)]
    if set(ids)!=REQUIRED or len(ids)!=len(REQUIRED):
        blockers.append("gate IDs missing, unexpected or duplicated")
    for x in rows:
        if not isinstance(x,dict):
            blockers.append("malformed gate");continue
        ident=x.get("id")
        status=x.get("status")
        if status not in {"OPEN","EVIDENCE_SUBMITTED","CLOSED_BY_AUTHORITY"}:
            blockers.append(f"{ident}: illegal gate status");continue
        if status=="OPEN":
            blockers.append(f"{ident}: evidence missing")
        if status!="OPEN":
            evidence=x.get("evidence",[])
            if not isinstance(evidence,list) or not evidence:
                blockers.append(f"{ident}: status without evidence")
                continue
            for item in evidence:
                if not isinstance(item,dict) or not SHA256.fullmatch(str(item.get("sha256",""))):
                    blockers.append(f"{ident}: evidence lacks SHA256 fingerprint")
                if not isinstance(item,dict) or not str(item.get("id","")).strip():
                    blockers.append(f"{ident}: evidence lacks record id")
            if status=="CLOSED_BY_AUTHORITY" and not str(x.get("reviewed_by","")).strip():
                blockers.append(f"{ident}: authority signature absent")
    return {
        "status":"BLOCKED" if blockers else "EVIDENCE_REGISTER_READY_FOR_INDEPENDENT_REVIEW",
        "total_gates":len(rows),
        "open_gates":sum(x.get("status")=="OPEN" for x in rows if isinstance(x,dict)),
        "blockers":blockers,
        # This is only a documentation audit; real machine safety is physically separate.
        "machine_release_allowed":False,
        "physical_safety_validation_performed":False,
        "qualification_decision_must_remain_offline":True
    }


def main()->int:
    ap=argparse.ArgumentParser()
    ap.add_argument("--register",type=Path,default=ROOT/"config"/"qualification_register.json")
    args=ap.parse_args()
    data=json.loads(args.register.read_text(encoding="utf-8"))
    print(json.dumps(inspect(data),indent=2))
    return 0  # A blocked gate is an expected assessment result, not a parser failure.


if __name__=="__main__":
    raise SystemExit(main())
