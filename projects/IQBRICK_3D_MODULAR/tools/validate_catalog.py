#!/usr/bin/env python3
"""IQBRICK catalog guardrails. These are software validations, not conformity assessments."""
from __future__ import annotations

import argparse
import csv
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED = ("part_id","domain","name","strategy","criticality","status",
            "interface","material_candidate","process_candidate",
            "intended_use","risk_note","operation_authorized")
STRATEGIES = {"P","H","X"}
CRITICALITY = {"C0","C1","C2","C3"}
STATES = {"CONCEPT","PROTOTYPE","QUALIFICATION","RELEASED","SUSPENDED","RETIRED"}
PREFIX = {"STRUCTURE":"STR","UNDERGROUND":"UND","AGRICULTURE":"AGR",
          "FOOD":"FOO","WATER":"WAT","ENERGY":"ENE","LOGISTICS":"LOG",
          "ROBOTICS":"ROB","FENCE":"FEN","GENERAL":"GEN"}
INTERFACES = {"IQB-P25","IQB-H25","IQB-P50","IQB-TUBE","IQB-WIRE","IQB-EOAT","NONE"}


def read_parts(path: Path = ROOT / "catalog" / "parts.csv") -> list[dict[str,str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        missing = set(REQUIRED).difference(reader.fieldnames or ())
        if missing:
            raise ValueError(f"Catalog missing fields: {sorted(missing)}")
        return list(reader)


def validate_parts(rows: list[dict[str,str]]) -> list[str]:
    issues: list[str] = []
    if not rows:
        return ["Parts catalog empty"]
    seen: set[str] = set()
    for i, p in enumerate(rows, 2):
        ident = p.get("part_id", "")
        prefix = PREFIX.get(p.get("domain",""))
        if not prefix or not re.fullmatch(rf"IQB-{prefix}-\d{{3}}", ident):
            issues.append(f"row {i} invalid part_id/domain")
        if ident in seen:
            issues.append(f"row {i} duplicate id {ident}")
        seen.add(ident)
        if p.get("strategy") not in STRATEGIES:
            issues.append(f"{ident} invalid strategy")
        if p.get("criticality") not in CRITICALITY:
            issues.append(f"{ident} invalid criticality")
        if p.get("status") not in STATES:
            issues.append(f"{ident} invalid status")
        if p.get("interface") not in INTERFACES:
            issues.append(f"{ident} invalid interface")
        if not p.get("name") or not p.get("intended_use") or not p.get("risk_note"):
            issues.append(f"{ident} missing narrative")
        if p.get("operation_authorized") not in {"true","false"}:
            issues.append(f"{ident} authorization must be boolean text")
        if p.get("strategy") == "P" and p.get("criticality") not in {"C0","C1"}:
            issues.append(f"{ident} critical product cannot default to printed-only")
        if p.get("strategy") == "X":
            if p.get("process_candidate") in {"FFF","SLS","MJF","SLA","DLP"}:
                issues.append(f"{ident} excluded product cannot default to polymer AM")
            if p.get("interface") != "NONE":
                issues.append(f"{ident} excluded substitution should not advertise printable interface")
        if p.get("operation_authorized") == "true":
            # Catalog has no signed safety/qualification artifacts; use external release register first.
            issues.append(f"{ident} authorized use unsupported: release evidence not integrated")
    return issues


def validate_kits(kits: dict, catalog_rows: list[dict]) -> list[str]:
    issues: list[str] = []
    by_id = {p["part_id"]:p for p in catalog_rows}
    if kits.get("authorized_for_field_use") is not False:
        issues.append("Kit catalog must remain concept-only until physical QA")
    if kits.get("status") != "CONCEPT_ONLY":
        issues.append("Kit status must be CONCEPT_ONLY")
    ids = set()
    for k in kits.get("kits", []):
        a = k.get("assembly_id", "")
        if a in ids or not re.fullmatch(r"IQB-KIT-[A-Z]", a):
            issues.append(f"invalid or duplicate assembly id {a}")
        ids.add(a)
        if k.get("status") != "CONCEPT":
            issues.append(f"{a} not CONCEPT")
        if not k.get("printed_parts"):
            issues.append(f"{a} has no printed parts")
        for item in k.get("printed_parts", []):
            ident = item.get("part_id","")
            p = by_id.get(ident)
            if p is None:
                issues.append(f"{a} uses unknown {ident}")
            elif p.get("strategy") == "X":
                issues.append(f"{a} includes prohibited print replacement {ident}")
            if not isinstance(item.get("qty"),int) or item.get("qty",0) <= 0:
                issues.append(f"{a} invalid quantity for {ident}")
        for item in k.get("external_items", []):
            if item.get("qualified_supplier_required") is not True:
                issues.append(f"{a} external hardware lacks supplier gate")
    if not ids:
        issues.append("No kits defined")
    return issues


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--catalog",type=Path,default=ROOT / "catalog" / "parts.csv")
    parser.add_argument("--kits",type=Path,default=ROOT / "examples" / "pilot_kits.json")
    args=parser.parse_args()
    try:
        rows=read_parts(args.catalog)
        kit_data=json.loads(args.kits.read_text(encoding="utf-8"))
        problems=validate_parts(rows)+validate_kits(kit_data,rows)
    except (ValueError,OSError,KeyError,json.JSONDecodeError) as e:
        print("CATALOG ERROR:",e)
        return 2
    for p in problems:
        print("ERROR:",p)
    print(f"Catalog {len(rows)} parts; {len(kit_data.get('kits', []))} kits; {len(problems)} validation errors")
    return 1 if problems else 0


if __name__=="__main__":
    raise SystemExit(main())
