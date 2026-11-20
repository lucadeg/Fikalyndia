#!/usr/bin/env python3
"""IQBRICK ARM feasibility screening and geometry-only URDF generation.

NOT robot safety software, not rated torque or actuator selection, not a
mechanical layout or validation of reach / collisions / singularities.
Pure standard-library model: intentionally refuses operational authorization.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
from xml.etree import ElementTree as ET

ROOT = Path(__file__).resolve().parents[1]
G = 9.81


def parse_config(path: Path | None = None) -> dict:
    p = path or (ROOT / "config" / "arm_variants.json")
    data = json.loads(p.read_text(encoding="utf-8"))
    validate_config(data)
    return data


def positive(v: object, name: str) -> float:
    if not isinstance(v, (float, int)) or isinstance(v, bool):
        raise ValueError(f"{name}: expected numeric")
    if not math.isfinite(v) or v <= 0:
        raise ValueError(f"{name}: expected finite positive")
    return float(v)


def validate_config(data: dict) -> None:
    if data.get("motion_enable") is not False or data.get("commissioned") is not False:
        raise ValueError("Design configuration cannot enable motion or commissioning")
    joints = data.get("joints")
    if not isinstance(joints, list) or len(joints) != 6:
        raise ValueError("Exactly six serial joints are required in this concept")
    if [j.get("id") for j in joints] != [f"J{x}" for x in range(1, 7)]:
        raise ValueError("Joints must be J1..J6, in order")
    if [j.get("axis") for j in joints] != ["z", "y", "y", "x", "y", "x"]:
        raise ValueError("Axes must match conceptual six-DOF topology")
    for j in joints:
        l, u = j.get("lower_deg"), j.get("upper_deg")
        if not all(isinstance(x, (float, int)) and not isinstance(x, bool)
                   and math.isfinite(x) for x in (l, u)):
            raise ValueError("Joint bounds must be finite")
        if not -360 <= l < u <= 360:
            raise ValueError(f"Incorrect joint limits for {j.get('id')}")
    variants = data.get("variants")
    if not isinstance(variants, dict) or set(variants) != {"LITE6", "WORK6"}:
        raise ValueError("Only explicit LITE6/WORK6 variants accepted")
    fields = ("supply_v", "reach_m", "payload_kg", "upper_m", "forearm_m",
              "wrist_m", "upper_mass_kg", "forearm_mass_kg", "wrist_mass_kg",
              "tool_mass_kg", "tool_cg_extra_m", "payload_cg_extra_m",
              "screening_factor", "nominal_top_speed_rad_s")
    for name, p in variants.items():
        for field in fields:
            # Nominal tool extra CG can be zero if directly at flange, other values positive
            if field in {"tool_cg_extra_m", "payload_cg_extra_m"}:
                val = p.get(field)
                if not isinstance(val, (float, int)) or isinstance(val, bool) or not math.isfinite(val) or val < 0:
                    raise ValueError(f"{name}/{field} must be nonnegative finite")
            else:
                positive(p.get(field), f"{name}/{field}")
        if p["screening_factor"] < 1:
            raise ValueError("Screening factor cannot be < 1")
        if not math.isclose(p["upper_m"] + p["forearm_m"] + p["wrist_m"],
                            p["reach_m"], abs_tol=1e-10):
            raise ValueError(f"{name}: reach is inconsistent with link geometry")


def gravity_torque_screen(p: dict) -> dict:
    u, f, w = (p["upper_m"], p["forearm_m"], p["wrist_m"])
    uc, fc, wc = p["upper_mass_kg"], p["forearm_mass_kg"], p["wrist_mass_kg"]
    tool, payload = p["tool_mass_kg"], p["payload_kg"]
    # All arms horizontal, simplifying 1D CoG offsets:
    torq_j2 = G * (
        uc*u/2 + fc*(u+f/2) + wc*(u+f+w)
        + tool*(u+f+w+p["tool_cg_extra_m"])
        + payload*(u+f+w+p["payload_cg_extra_m"])
    )
    torq_j3 = G * (
        fc*f/2 + wc*(f+w) +
        tool*(f+w+p["tool_cg_extra_m"]) +
        payload*(f+w+p["payload_cg_extra_m"])
    )
    return {
        "joint2_static_nm":round(torq_j2, 4),
        "joint3_static_nm":round(torq_j3, 4),
        "joint2_screening_nm":round(torq_j2*p["screening_factor"],4),
        "joint3_screening_nm":round(torq_j3*p["screening_factor"],4),
        "not_included":[
            "robot joint cartridge masses outside selected CG assumptions",
            "dynamic inertia and acceleration and crash impulses",
            "motor torque-speed/current curves and drive efficiency",
            "gear life fatigue backlash stiffness thermal effects and safety factors",
            "gripper off-axis effects collision and torque on J1/J4/J5/J6",
            "brake/counterbalance loss-of-power retention and structural FEA"
        ],
        "not_a_rated_actuator_requirement":True
    }


def dc_voltage_drop(voltage: float, current_a: float, length_m: float,
                    cross_section_mm2: float, rho_ohm_mm2_per_m: float = 0.0175) -> dict:
    positive(voltage, "voltage")
    positive(current_a, "current")
    positive(length_m, "length")
    positive(cross_section_mm2, "cross-section")
    positive(rho_ohm_mm2_per_m, "resistivity")
    vdrop = 2 * length_m * current_a * rho_ohm_mm2_per_m / cross_section_mm2
    return {
        "voltage_drop_v": round(vdrop, 5),
        "voltage_drop_percent": round(100*vdrop/voltage, 5),
        "sizing_not_complete": True,
        "warning":"Only DC copper at assumed resistivity; excludes heating, harmonics, derating, PE, fusing, fault, bends, EMC"
    }


def add_link(robot: ET.Element, name: str, mass: float, xyz: tuple[float,float,float],
             visual: tuple[float,float,float]) -> None:
    # Visual and inertias are placeholders, deliberately not a valid CAD mass model.
    link=ET.SubElement(robot,"link",{"name":name})
    inertial=ET.SubElement(link,"inertial")
    ET.SubElement(inertial,"origin",{"xyz":f"{xyz[0]} {xyz[1]} {xyz[2]}","rpy":"0 0 0"})
    ET.SubElement(inertial,"mass",{"value":str(mass)})
    ET.SubElement(inertial,"inertia",{"ixx":"0.001","ixy":"0","ixz":"0","iyy":"0.001","iyz":"0","izz":"0.001"})
    v=ET.SubElement(link,"visual")
    ET.SubElement(v,"origin",{"xyz":f"{visual[0]/2} 0 0","rpy":"0 0 0"})
    geo=ET.SubElement(v,"geometry")
    ET.SubElement(geo,"box",{"size":f"{visual[0]} {visual[1]} {visual[2]}"})


def urdf_tree(data: dict, variant: str) -> ET.ElementTree:
    validate_config(data)
    if variant not in data["variants"]:
        raise ValueError(f"Unsupported variant {variant}")
    p=data["variants"][variant]
    robot=ET.Element("robot",{"name":f"iqbrick_{variant.lower()}_geometry_only"})
    add_link(robot,"base_link",4.0,(0,0,0),(0.1,0.1,0.1))
    link_masses=[0.6,p["upper_mass_kg"],p["forearm_mass_kg"],
                 p["wrist_mass_kg"]*0.5,p["wrist_mass_kg"]*0.5,p["tool_mass_kg"]]
    link_lengths=[0.1,p["upper_m"],p["forearm_m"],
                  p["wrist_m"]*0.5,p["wrist_m"]*0.5,0.04]
    for i, (mass, length) in enumerate(zip(link_masses, link_lengths),1):
        add_link(robot, f"link_{i}", mass, (length*0.5,0,0), (length,0.045,0.045))
    origins=[
        (0,0,0.1),(0,0,0),(p["upper_m"],0,0),
        (p["forearm_m"],0,0),(p["wrist_m"]/2,0,0),(p["wrist_m"]/2,0,0)
    ]
    for i,(spec,org) in enumerate(zip(data["joints"],origins),1):
        j=ET.SubElement(robot,"joint",{"name":spec["id"],"type":"revolute"})
        ET.SubElement(j,"parent",{"link":"base_link" if i==1 else f"link_{i-1}"})
        ET.SubElement(j,"child",{"link":f"link_{i}"})
        ET.SubElement(j,"origin",{"xyz":" ".join(str(v) for v in org),"rpy":"0 0 0"})
        ET.SubElement(j,"axis",{"xyz":{"x":"1 0 0","y":"0 1 0","z":"0 0 1"}[spec["axis"]]})
        ET.SubElement(j,"limit",{
            "lower":str(math.radians(spec["lower_deg"])),
            "upper":str(math.radians(spec["upper_deg"])),
            "effort":"1","velocity":str(p["nominal_top_speed_rad_s"])
        })
    fixed=ET.SubElement(robot,"joint",{"name":"tool0_fixed","type":"fixed"})
    ET.SubElement(fixed,"parent",{"link":"link_6"})
    ET.SubElement(fixed,"child",{"link":"tool0"})
    ET.SubElement(fixed,"origin",{"xyz":"0.04 0 0","rpy":"0 0 0"})
    ET.SubElement(robot,"link",{"name":"tool0"})
    return ET.ElementTree(robot)


def summary(data:dict) -> dict:
    validate_config(data)
    return {
        "status":"FEASIBILITY_SCREENING_ONLY",
        "commissioned":False,
        "variants":{
            name:{
                "target_reach_m":p["reach_m"],
                "target_payload_kg":p["payload_kg"],
                "supply_v":p["supply_v"],
                **gravity_torque_screen(p)
            } for name,p in data["variants"].items()
        },
        "dc_example":dc_voltage_drop(48,20,3,2.5)
    }


def output_allowed(path: Path) -> bool:
    return ".hermes" in [p.lower() for p in path.resolve().parts]


def main() -> int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--variant",choices=["LITE6","WORK6"],default="WORK6")
    ap.add_argument("--urdf-out",type=Path,help="Generate geometry-only URDF within .hermes")
    ap.add_argument("--urdf-stdout",action="store_true",help="Emit URDF XML for tools that write files safely")
    ap.add_argument("--config",type=Path)
    a=ap.parse_args()
    data=parse_config(a.config)
    if a.urdf_stdout:
        tree = urdf_tree(data, a.variant)
        ET.indent(tree, space="  ")
        print(ET.tostring(tree.getroot(), encoding="unicode"))
    elif a.urdf_out:
        if not output_allowed(a.urdf_out):
            raise ValueError("Outputs allowed only inside device-user .hermes")
        if not a.urdf_out.parent.is_dir():
            raise ValueError("Output directory missing; use existing .hermes tree")
        tree = urdf_tree(data, a.variant)
        ET.indent(tree, space="  ")
        tree.write(a.urdf_out, encoding="unicode", xml_declaration=True)
        print("Geometry-only URDF saved. No kinematic/safety validation.")
    else:
        print(json.dumps(summary(data),indent=2))
    return 0


if __name__=="__main__":
    raise SystemExit(main())
