#!/usr/bin/env python3
"""Illustrative IQBRICK cost calculator. No actual shop quotations."""
from __future__ import annotations

import argparse
import json
import math
from pathlib import Path

from validate_catalog import ROOT, read_parts, validate_parts, validate_kits


def non_negative_float(d: dict, k: str, *, strictly_positive: bool = False) -> float:
    v = d.get(k)
    if not isinstance(v,(float,int)) or not math.isfinite(v):
        raise ValueError(f"{k} must be finite numeric")
    if v < 0 or (strictly_positive and v <= 0):
        raise ValueError(f"{k} out of permitted range")
    return float(v)


def quote_part(spec: dict, cost: dict) -> dict:
    if spec.get("strategy") == "X":
        raise ValueError(f"{spec['part_id']} cannot be quoted as printed replacement")
    mass = non_negative_float(cost,"mass_g")
    hours = non_negative_float(cost,"print_hours")
    labour = non_negative_float(cost,"operator_hours")
    material_eur_kg = non_negative_float(cost,"material_eur_per_kg")
    printer_eur_hour = non_negative_float(cost,"machine_eur_per_hour")
    operator_eur_hour = non_negative_float(cost,"operator_eur_per_hour")
    consumables = non_negative_float(cost,"consumables_eur")
    quality = non_negative_float(cost,"qa_eur")
    finishing = non_negative_float(cost,"postprocessing_eur")
    scrap = non_negative_float(cost,"scrap_fraction")
    if scrap >= 1:
        raise ValueError("scrap_fraction must be < 1")
    price = (mass/1000*material_eur_kg/(1-scrap) + hours*printer_eur_hour +
             labour*operator_eur_hour + consumables+quality+finishing)
    return {
        "part_id":spec["part_id"],
        "strategy":spec["strategy"],
        "unit_eur_illustrative":round(price,4),
        "gross_material_g":round(mass/(1-scrap),3),
        "machine_hours":hours,
        "calculated_only":True,
        "qualified":False
    }


def quote_kit(k: dict, catalog: list[dict], options: dict) -> dict:
    parts = {x["part_id"]:x for x in catalog}
    estimates = options.get("part_estimates",{})
    entries=[]
    total=0.
    for item in k["printed_parts"]:
        pid=item["part_id"]
        if pid not in parts:
            raise ValueError(f"Unknown component {pid}")
        if pid not in estimates:
            raise ValueError(f"Missing hypothetical cost inputs for {pid}")
        q=quote_part(parts[pid],estimates[pid])
        qty=item["qty"]
        total+=q["unit_eur_illustrative"]*qty
        entries.append(dict(q,qty=qty,line_eur_illustrative=round(q["unit_eur_illustrative"]*qty,4)))
    return {
        "assembly_id":k["assembly_id"],
        "status":"INCOMPLETE_ESTIMATE_NOT_A_COMMERCIAL_QUOTE",
        "subtotal_printed_parts_eur":round(total,2),
        "entries":entries,
        "excluded_costs":[
            "certified purchased external hardware and frames",
            "installation commissioning and legal approvals",
            "freight taxes customs warranties recalls",
            "design engineering test and material qualification amortization",
            "overheads commercial margins financing maintenance"
        ],
        "purchase_allowed":False
    }


def main()->int:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--inputs", type=Path, required=True,
                        help="JSON price and process estimates supplied by the user")
    parser.add_argument("--kit",required=True,help="One IQB-KIT-A/B/C name")
    args=parser.parse_args()
    parts=read_parts()
    kitdata=json.loads((ROOT/"examples"/"pilot_kits.json").read_text(encoding="utf-8"))
    issues=validate_parts(parts)+validate_kits(kitdata,parts)
    if issues:
        raise ValueError("Catalog not valid: "+"; ".join(issues))
    kits={k["assembly_id"]:k for k in kitdata["kits"]}
    if args.kit not in kits:
        raise ValueError(f"Unknown kit {args.kit}")
    inputs=json.loads(args.inputs.read_text(encoding="utf-8"))
    result=quote_kit(kits[args.kit],parts,inputs)
    print(json.dumps(result,ensure_ascii=False,indent=2))
    return 0


if __name__=="__main__":
    raise SystemExit(main())
