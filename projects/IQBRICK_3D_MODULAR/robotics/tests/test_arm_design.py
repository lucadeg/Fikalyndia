"""IQBRICK ARM concept regression tests — NOT functional safety or physical tests."""
import copy
import csv
import json
import math
import sys
import tempfile
import unittest
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from arm_design_checks import (parse_config,validate_config,gravity_torque_screen,
                               dc_voltage_drop,urdf_tree,output_allowed,summary)
from tool_change_precheck import tool_precheck,load_manifest,REQUIRED_TRUE


class ARMTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.config=parse_config()
        cls.tools=load_manifest()

    def test_explicit_variants(self):
        self.assertEqual(set(self.config["variants"]),{"LITE6","WORK6"})

    def test_default_flags_fail_closed(self):
        self.assertIs(self.config["motion_enable"],False)
        self.assertIs(self.config["commissioned"],False)

    def test_six_validated_joint_axes(self):
        self.assertEqual([j["axis"] for j in self.config["joints"]],["z","y","y","x","y","x"])

    def test_reach_matches_geometry(self):
        for x in self.config["variants"].values():
            self.assertAlmostEqual(x["upper_m"]+x["forearm_m"]+x["wrist_m"],x["reach_m"])

    def test_static_joint2_work(self):
        v=gravity_torque_screen(self.config["variants"]["WORK6"])
        self.assertAlmostEqual(v["joint2_static_nm"],27.625,delta=0.08)
        self.assertAlmostEqual(v["joint3_static_nm"],13.35,delta=0.08)

    def test_screen_factor(self):
        v=gravity_torque_screen(self.config["variants"]["WORK6"])
        self.assertAlmostEqual(v["joint2_screening_nm"],2*v["joint2_static_nm"],delta=0.001)
        self.assertTrue(v["not_a_rated_actuator_requirement"])

    def test_gravity_payload_monotonicity(self):
        p=copy.deepcopy(self.config["variants"]["WORK6"])
        low=gravity_torque_screen(p)["joint2_static_nm"]
        p["payload_kg"]+=1
        self.assertGreater(gravity_torque_screen(p)["joint2_static_nm"],low)

    def test_variant_arm_light(self):
        small=gravity_torque_screen(self.config["variants"]["LITE6"])
        large=gravity_torque_screen(self.config["variants"]["WORK6"])
        self.assertLess(small["joint2_static_nm"],large["joint2_static_nm"])

    def test_48v_drop_example(self):
        r=dc_voltage_drop(48,20,3,2.5)
        self.assertAlmostEqual(r["voltage_drop_v"],0.84)
        self.assertAlmostEqual(r["voltage_drop_percent"],1.75)
        self.assertTrue(r["sizing_not_complete"])

    def test_invalid_cable_zero(self):
        with self.assertRaises(ValueError):
            dc_voltage_drop(48,20,3,0)

    def test_invalid_cable_negative(self):
        with self.assertRaises(ValueError):
            dc_voltage_drop(48,-1,3,2.5)

    def test_bad_joint_limit_rejected(self):
        c=copy.deepcopy(self.config);c["joints"][0]["lower_deg"]=200
        with self.assertRaises(ValueError):
            validate_config(c)

    def test_bad_joint_count_rejected(self):
        c=copy.deepcopy(self.config);c["joints"].pop()
        with self.assertRaises(ValueError):
            validate_config(c)

    def test_bad_axis_rejected(self):
        c=copy.deepcopy(self.config);c["joints"][0]["axis"]="x"
        with self.assertRaises(ValueError):
            validate_config(c)

    def test_negative_mass_rejected(self):
        c=copy.deepcopy(self.config);c["variants"]["WORK6"]["wrist_mass_kg"]=-3
        with self.assertRaises(ValueError):
            validate_config(c)

    def test_malformed_reach_rejected(self):
        c=copy.deepcopy(self.config);c["variants"]["WORK6"]["reach_m"]=1.0
        with self.assertRaises(ValueError):
            validate_config(c)

    def test_enable_true_rejected(self):
        c=copy.deepcopy(self.config);c["motion_enable"]=True
        with self.assertRaises(ValueError):
            validate_config(c)

    def test_summary_explicit_warning(self):
        r=summary(self.config)
        self.assertEqual(r["status"],"FEASIBILITY_SCREENING_ONLY")
        self.assertFalse(r["commissioned"])

    def test_urdf_has_six_serial_joints(self):
        for name in ("LITE6","WORK6"):
            root=urdf_tree(self.config,name).getroot()
            rev=[x for x in root.findall("joint") if x.attrib["type"]=="revolute"]
            self.assertEqual(len(rev),6)
            self.assertEqual([x.attrib["name"] for x in rev],[f"J{i}" for i in range(1,7)])
            self.assertIsNotNone(root.find(".//link[@name='tool0']"))
            self.assertEqual(len(root.findall("joint")),7)

    def test_urdf_xml_serializable(self):
        tree=urdf_tree(self.config,"WORK6")
        parsed=ET.fromstring(ET.tostring(tree.getroot(),encoding="utf-8"))
        self.assertEqual(parsed.tag,"robot")

    def test_urdf_positive_inertial_mass(self):
        tree=urdf_tree(self.config,"WORK6")
        self.assertTrue(all(float(m.attrib["value"])>0 for m in tree.findall(".//inertial/mass")))

    def test_output_not_authorized_outside_hermes(self):
        self.assertFalse(output_allowed(Path("C:/temp/out.urdf")))
        with tempfile.TemporaryDirectory() as d:
            allowed = Path(d)/".hermes"/"examples"/"arm_work6_preview.urdf"
            allowed.parent.mkdir(parents=True)
            self.assertTrue(output_allowed(allowed))

    def test_tool_manifest_concept(self):
        self.assertEqual(self.tools["status"],"CONCEPT_ONLY")
        self.assertGreaterEqual(len(self.tools["tools"]),8)

    def test_tool_precheck_denies_missing_conditions(self):
        plan={"new_tool_id":"TOOL-GRIP2"}
        r=tool_precheck(plan,self.tools)
        self.assertFalse(r["reference_prerequisites_ok"])
        self.assertFalse(r["hardware_release_allowed"])
        self.assertGreater(len(r["errors"]),3)

    def test_tool_precheck_never_certifies_hardware(self):
        plan={k:True for k in REQUIRED_TRUE}
        plan.update({"new_tool_id":"TOOL-GRIP2","robot_motion_enable":False})
        r=tool_precheck(plan,self.tools)
        self.assertTrue(r["reference_prerequisites_ok"])
        self.assertFalse(r["hardware_release_allowed"])
        self.assertFalse(r["real_safety_function_achieved"])

    def test_toolchange_moving_rejected(self):
        plan={k:True for k in REQUIRED_TRUE}
        plan.update({"stationary":False,"new_tool_id":"TOOL-GRIP2"})
        self.assertFalse(tool_precheck(plan,self.tools)["reference_prerequisites_ok"])

    def test_toolchange_wants_enable_rejected(self):
        plan={k:True for k in REQUIRED_TRUE}
        plan.update({"new_tool_id":"TOOL-GRIP2","robot_motion_enable":True})
        self.assertFalse(tool_precheck(plan,self.tools)["reference_prerequisites_ok"])

    def test_toolchange_cutter_excluded(self):
        plan={k:True for k in REQUIRED_TRUE};plan["new_tool_id"]="TOOL-CUT"
        self.assertFalse(tool_precheck(plan,self.tools)["reference_prerequisites_ok"])

    def test_toolchange_unlisted_rejected(self):
        plan={k:True for k in REQUIRED_TRUE};plan["new_tool_id"]="TOOL-UNKNOWN"
        self.assertFalse(tool_precheck(plan,self.tools)["reference_prerequisites_ok"])

    def test_bom_has_unique_unapproved_lines(self):
        with (ROOT/"bom"/"arm_candidates.csv").open(encoding="utf-8",newline="") as f:
            rr=list(csv.DictReader(f))
        self.assertGreaterEqual(len(rr),55)
        self.assertEqual(len(set(x["item_id"] for x in rr)),len(rr))
        self.assertTrue(all(x["release_status"]=="UNAPPROVED" for x in rr))
        self.assertTrue(any(x["candidate_or_reference"]=="STM32G474RE candidate" for x in rr))

    def test_bom_drive_options_exclusive(self):
        with (ROOT/"bom"/"arm_candidates.csv").open(encoding="utf-8",newline="") as f:
            rr=list(csv.DictReader(f))
        groups={x["selection_group"] for x in rr}
        self.assertIn("VENDOR_DRIVE",groups)
        self.assertIn("CUSTOM_DRIVE",groups)
        self.assertIn("SAFETY",groups)

    def test_robot_cad_no_approved_mechanics(self):
        content=(ROOT/"cad"/"iqbrick_arm6_concept.scad").read_text(encoding="utf-8")
        self.assertIn('part="assembly"',content)
        self.assertIn("Bolt pattern intentionally OMITTED",content)
        self.assertIn("NOT printable as a rated robotic link",content)


if __name__=="__main__":
    unittest.main()
