"""Software-only tests for IQBRICK components, safety defaults, and quote math."""
from __future__ import annotations
import copy
import json
import math
import sys
import unittest
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from validate_catalog import read_parts,validate_parts,validate_kits
from quote import quote_part,quote_kit


class IQBrickTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.parts=read_parts()
        cls.kits=json.loads((ROOT/"examples"/"pilot_kits.json").read_text(encoding="utf-8"))
        cls.costs=json.loads((ROOT/"examples"/"illustrative_cost_inputs.json").read_text(encoding="utf-8"))

    def test_catalog_not_empty(self):
        self.assertGreaterEqual(len(self.parts),30)

    def test_no_catalog_errors(self):
        self.assertEqual(validate_parts(self.parts),[])

    def test_no_kit_errors(self):
        self.assertEqual(validate_kits(self.kits,self.parts),[])

    def test_everything_is_concept(self):
        self.assertTrue(all(p["status"]=="CONCEPT" for p in self.parts))
        self.assertFalse(self.kits["authorized_for_field_use"])

    def test_no_part_authorized(self):
        self.assertTrue(all(p["operation_authorized"]=="false" for p in self.parts))

    def test_no_printed_load_bearing(self):
        self.assertTrue(all(p["criticality"] in ("C0","C1")
                            for p in self.parts if p["strategy"]=="P"))

    def test_critical_print_only_rejected(self):
        p=copy.deepcopy(self.parts[0]);p["criticality"]="C3"
        self.assertTrue(any("printed-only" in e for e in validate_parts([p])))

    def test_excluded_cannot_be_printed(self):
        p=copy.deepcopy(next(p for p in self.parts if p["strategy"]=="X"))
        p["process_candidate"]="FFF"
        self.assertTrue(any("excluded product" in e for e in validate_parts([p])))

    def test_any_auto_authorization_rejected(self):
        p=copy.deepcopy(self.parts[0]);p["operation_authorized"]="true";p["status"]="RELEASED"
        self.assertTrue(any("unsupported" in e for e in validate_parts([p])))

    def test_duplicate_id_rejected(self):
        self.assertTrue(any("duplicate" in e
                          for e in validate_parts([self.parts[0],self.parts[0]])))

    def test_excluded_print_in_kit_rejected(self):
        k=copy.deepcopy(self.kits)
        excluded=next(p for p in self.parts if p["strategy"]=="X")
        k["kits"][0]["printed_parts"].append({"part_id":excluded["part_id"],"qty":1})
        self.assertTrue(any("prohibited" in e for e in validate_kits(k,self.parts)))

    def test_quote_known_part(self):
        first=self.kits["kits"][0]["printed_parts"][0]["part_id"]
        p=next(p for p in self.parts if p["part_id"]==first)
        result=quote_part(p,self.costs["part_estimates"][first])
        self.assertGreater(result["unit_eur_illustrative"],0)
        self.assertFalse(result["qualified"])

    def test_quote_refuses_excluded_part(self):
        x=next(p for p in self.parts if p["strategy"]=="X")
        with self.assertRaises(ValueError):
            quote_part(x,self.costs["part_estimates"]["IQB-AGR-001"])

    def test_quote_refuses_invalid_scrap(self):
        p=next(p for p in self.parts if p["part_id"]=="IQB-AGR-001")
        values=copy.deepcopy(self.costs["part_estimates"][p["part_id"]])
        values["scrap_fraction"]=1.0
        with self.assertRaises(ValueError):
            quote_part(p,values)

    def test_quote_refuses_negative_money(self):
        p=next(p for p in self.parts if p["part_id"]=="IQB-AGR-001")
        values=copy.deepcopy(self.costs["part_estimates"][p["part_id"]])
        values["machine_eur_per_hour"]=-1
        with self.assertRaises(ValueError):
            quote_part(p,values)

    def test_kit_price_is_incomplete(self):
        quote=quote_kit(self.kits["kits"][0],self.parts,self.costs)
        self.assertFalse(quote["purchase_allowed"])
        self.assertTrue(quote["excluded_costs"])
        self.assertEqual(quote["status"],"INCOMPLETE_ESTIMATE_NOT_A_COMMERCIAL_QUOTE")

    def test_kit_price_missing_part_rejected(self):
        bad=copy.deepcopy(self.costs);bad["part_estimates"].pop("IQB-AGR-001")
        with self.assertRaises(ValueError):
            quote_kit(self.kits["kits"][0],self.parts,bad)

    def test_cad_is_parametric_and_guarded(self):
        data=(ROOT/"cad"/"iqbrick_interface.scad").read_text(encoding="utf-8")
        self.assertIn('part = "assembly"',data)
        self.assertIn('P = 25',data)
        self.assertIn('assert(P >=',data)
        self.assertIn('module panel_100',data)
        self.assertIn('module fit_coupon',data)
        self.assertIn('NON-LOAD-BEARING',data)

    def test_all_material_candidates_registered(self):
        import csv
        with (ROOT/"catalog"/"materials.csv").open(encoding="utf-8") as f:
            mats={x["material_id"] for x in csv.DictReader(f)}
        self.assertTrue(all(p["material_candidate"] in mats for p in self.parts))

    def test_unique_kit_ids(self):
        ids=[k["assembly_id"] for k in self.kits["kits"]]
        self.assertEqual(len(ids),len(set(ids)))


if __name__=="__main__":
    unittest.main()
