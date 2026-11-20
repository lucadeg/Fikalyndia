"""Additional torque and gearbox screening regressions; not drive qualification."""
import copy
import json
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from arm_design_checks import parse_config
from actuator_sizing import gear_screen,all_scenarios

class Screening(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config=parse_config()
        cls.assumptions=json.loads((ROOT/"examples"/"gear_scenarios.json").read_text(encoding="utf-8"))
    def test_valid_scenarios(self):
        r=all_scenarios(self.config,self.assumptions)
        self.assertEqual(r["status"],"PRELIMINARY_UNRATED_SCREENING")
        self.assertEqual(set(r["variants"]),{"LITE6","WORK6"})
    def test_torque_decreases_with_ratio_if_otherwise_equal(self):
        self.assertLess(gear_screen(50,100,.75,.6)["motor_torque_nm_illustrative"],
                        gear_screen(50,50,.75,.6)["motor_torque_nm_illustrative"])
    def test_higher_ratio_increases_motor_rpm(self):
        self.assertGreater(gear_screen(50,100,.75,.6)["motor_speed_rpm_illustrative"],
                           gear_screen(50,50,.75,.6)["motor_speed_rpm_illustrative"])
    def test_efficiency_bounded(self):
        with self.assertRaises(ValueError):gear_screen(50,50,1.2,.6)
    def test_zero_ratio_rejected(self):
        with self.assertRaises(ValueError):gear_screen(50,0,.75,.6)
    def test_negative_torque_rejected(self):
        with self.assertRaises(ValueError):gear_screen(-50,70,.75,.6)
    def test_no_approved_motor_claim(self):
        self.assertTrue(gear_screen(50,80,.75,.6)["not_a_motor_rating"])
    def test_missing_joint_rejected(self):
        bad=copy.deepcopy(self.assumptions);bad["variants"]["WORK6"].pop("J3")
        with self.assertRaises(ValueError):all_scenarios(self.config,bad)
    def test_unverified_status_must_remain(self):
        bad=copy.deepcopy(self.assumptions);bad["status"]="APPROVED"
        with self.assertRaises(ValueError):all_scenarios(self.config,bad)
    def test_toolchanger_coupon_clear_limits(self):
        cad=(ROOT/"cad"/"toolchanger_alignment_coupon.scad").read_text(encoding="utf-8")
        self.assertIn("NON LOAD-BEARING",cad)
        self.assertIn('part = "display"',cad)
        self.assertIn("not a safety latch",cad.lower())

if __name__=="__main__":
    unittest.main()
