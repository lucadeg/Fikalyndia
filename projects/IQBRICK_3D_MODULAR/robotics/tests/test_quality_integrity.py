"""Document and traceability controls; NEVER qualifies an actual robot."""
import csv
import json
import sys
import unittest
from pathlib import Path

R=Path(__file__).resolve().parents[1]
REPO=R.parents[2]


class QualityIntegrity(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        with (R/"bom"/"fat_sat_test_matrix.csv").open(encoding="utf-8",newline="") as f:
            cls.tests=list(csv.DictReader(f))
        with (R/"bom"/"verified_candidate_sources.csv").open(encoding="utf-8",newline="") as f:
            cls.vendors=list(csv.DictReader(f))
        cls.register=json.loads((R/"config"/"qualification_register.json").read_text(encoding="utf-8"))

    def test_test_matrix_is_complete_and_unique(self):
        self.assertEqual(len(self.tests),25)
        self.assertEqual(len(set(x["test_id"] for x in self.tests)),25)

    def test_all_physical_tests_not_run(self):
        self.assertTrue(all(x["state"]=="NOT_RUN" for x in self.tests))

    def test_test_matrix_has_evidence_criteria_and_owner(self):
        self.assertTrue(all(x["evidence_required"] and x["acceptance_criteria_to_define"]
                            and x["owner_role"] for x in self.tests))

    def test_vendor_references_have_source_and_unapproved(self):
        self.assertGreaterEqual(len(self.vendors),5)
        self.assertTrue(all(x["primary_manufacturer_url"].startswith("https://") for x in self.vendors))
        self.assertTrue(all(x["release_state"]=="UNAPPROVED" for x in self.vendors))

    def test_vendor_safety_reference_not_48v_selection(self):
        x=next(x for x in self.vendors if x["id"]=="KOLLMORGEN-AKD2G-FS1")
        self.assertEqual(x["selection_role"],"REFERENCE_NOT_48V_SELECTED")

    def test_odrive_max_voltage_explicit(self):
        x=next(x for x in self.vendors if x["id"]=="ODRIVE-S1")
        self.assertIn("50.5",x["manufacturer_verified_detail"])
        self.assertIn("regen",x["constraints_and_open_checks"].lower())

    def test_mcu_not_a_drive_or_safety(self):
        x=next(x for x in self.vendors if x["id"]=="ST-STM32G474RE")
        self.assertIn("not 3-phase",x["constraints_and_open_checks"])

    def test_quality_register_fail_closed(self):
        self.assertEqual(self.register["overall_status"],"BLOCKED_NO_REAL_WORLD_VALIDATION")
        self.assertTrue(all(x["status"]=="OPEN" for x in self.register["items"]))
        self.assertEqual(len(self.register["items"]),15)

    def test_ci_workflow_present(self):
        workflow=R/"ci"/"iqbrick-robotics-ci.template.yml"
        self.assertTrue(workflow.exists(),workflow)
        code=workflow.read_text(encoding="utf-8")
        self.assertIn("validate_catalog.py",code)
        self.assertIn("fail-closed",code.lower())

    def test_qualification_docs_exist(self):
        names=["DYNAMICS_MECHANICAL_VALIDATION.md","ELECTRICAL_DRIVE_REVIEW.md",
               "PROCUREMENT_RFQ_PLAN.md","FAT_SAT_EXECUTION_PROTOCOL.md",
               "CAD_RELEASE_AND_INTERFACE_DRAWINGS.md","ENGINEERING_EXECUTION_BACKLOG.md"]
        self.assertTrue(all((R/"docs"/x).is_file() for x in names))

    def test_robotics_cad_is_not_approved_production(self):
        text=(R/"docs"/"CAD_RELEASE_AND_INTERFACE_DRAWINGS.md").read_text(encoding="utf-8")
        self.assertIn("cannot be finalized",text)
        self.assertIn("not a ready-to-market component",text)

    def test_mechanical_approval_not_claimed(self):
        x=(R/"docs"/"DYNAMICS_MECHANICAL_VALIDATION.md").read_text(encoding="utf-8")
        self.assertIn("not a calibrated",x)

if __name__=="__main__":
    unittest.main()
