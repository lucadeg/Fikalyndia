"""Independent tests: electrical screening and documentation gate remain fail-closed."""
import copy
import json
import math
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from power_regen_screen import headroom,kinetic_joules,ideal_capacitor_voltage,regen_budget
from release_audit import inspect
from arm_design_checks import parse_config
from dynamics6 import inertia_matrix


class PowerAndRelease(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.reg=json.loads((ROOT/"config"/"qualification_register.json").read_text(encoding="utf-8"))
        cls.p=parse_config()["variants"]["WORK6"]

    def test_headroom_s1_verified_nameplate(self):
        v=headroom(48.,50.5)
        self.assertEqual(v["unloaded_headroom_v"],2.5)
        self.assertFalse(v["safety_approval"])

    def test_voltage_threshold_rejects_above(self):
        self.assertTrue(headroom(51,50.5)["over_device_ceiling_at_nominal"])

    def test_voltage_invalid_numbers(self):
        with self.assertRaises(ValueError):headroom(48,float("nan"))

    def test_capacitor_zero_energy(self):
        self.assertAlmostEqual(ideal_capacitor_voltage(48,0.002,0),48)

    def test_capacitor_rise(self):
        self.assertGreater(ideal_capacitor_voltage(48,.002,1),48)

    def test_voltage_rise_capacitance_monotonicity(self):
        self.assertLess(ideal_capacitor_voltage(48,.01,1),
                        ideal_capacitor_voltage(48,.002,1))

    def test_regen_status_never_release(self):
        r=regen_budget(48,50.5,.002,1)
        self.assertEqual(r["status"],"REQUIRES_VALIDATED_REGEN_SOLUTION")
        self.assertFalse(r["motion_or_hardware_release"])

    def test_regen_exceeds_small_bus(self):
        self.assertTrue(regen_budget(48,50.5,.002,1)["idealized_bus_limit_exceeded"])

    def test_invalid_capacitance(self):
        with self.assertRaises(ValueError):regen_budget(48,50.5,0,1)

    def test_positive_kinetic_energy(self):
        M=inertia_matrix(self.p,[0]*6)
        self.assertGreater(kinetic_joules(M,[0.,.5,.3,0.,0.,0.]),0.)

    def test_kinetic_energy_quadratic(self):
        M=inertia_matrix(self.p,[0]*6)
        v=[0.,.4,.3,0.,0.,0.]
        self.assertAlmostEqual(kinetic_joules(M,[2*x for x in v]),
                               4*kinetic_joules(M,v))

    def test_kinetic_energy_invalid(self):
        M=inertia_matrix(self.p,[0]*6)
        with self.assertRaises(ValueError):kinetic_joules(M,[1]*5)

    def test_register_blocked(self):
        out=inspect(self.reg)
        self.assertEqual(out["status"],"BLOCKED")
        self.assertFalse(out["machine_release_allowed"])
        self.assertEqual(out["open_gates"],15)

    def test_register_forged_motion_refused(self):
        forged=copy.deepcopy(self.reg);forged["hardware_motion_approved"]=True
        self.assertTrue(any("cannot self-authorize" in s for s in inspect(forged)["blockers"]))
        self.assertFalse(inspect(forged)["machine_release_allowed"])

    def test_register_fake_close_rejected(self):
        forged=copy.deepcopy(self.reg)
        forged["items"][0]["status"]="CLOSED_BY_AUTHORITY"
        self.assertTrue(any("status without evidence" in s for s in inspect(forged)["blockers"]))

    def test_register_duplicate_gate_detected(self):
        forged=copy.deepcopy(self.reg)
        forged["items"][1]["id"]=forged["items"][0]["id"]
        self.assertTrue(any("gate IDs" in s for s in inspect(forged)["blockers"]))

    def test_register_without_independent_signoff_never_approves(self):
        forged=copy.deepcopy(self.reg)
        forged["qualification_owner_assigned"]=True
        forged["site_specific_environment_approved"]=True
        for gate in forged["items"]:
            gate["status"]="CLOSED_BY_AUTHORITY"
            gate["evidence"]=[{"id":"demo","sha256":"a"*64}]
            gate["reviewed_by"]="placeholder"
        # Even a filled-in register cannot assert real safety validity.
        self.assertFalse(inspect(forged)["machine_release_allowed"])

if __name__=="__main__":
    unittest.main()
