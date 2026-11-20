#!/usr/bin/env python3
"""Screen motor/gearbox combinations: NOT dynamic design or order approval."""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
from arm_design_checks import parse_config,gravity_torque_screen

ROOT=Path(__file__).resolve().parents[1]


def gear_screen(required_output_nm:float, ratio:float, efficiency:float,
                output_speed_rad_s:float)->dict:
    values=(required_output_nm,ratio,efficiency,output_speed_rad_s)
    if any(not isinstance(x,(float,int)) or isinstance(x,bool) or
           not math.isfinite(x) or x<=0 for x in values):
        raise ValueError("All sizing parameters must be positive finite numbers")
    if efficiency>1:
        raise ValueError("Efficiency cannot exceed unity")
    shaft_tau=required_output_nm/(ratio*efficiency)
    motor_rad_s=output_speed_rad_s*ratio
    return {
        "motor_torque_nm_illustrative":round(shaft_tau,4),
        "motor_speed_rpm_illustrative":round(motor_rad_s*60/(2*math.pi),2),
        "output_power_w_illustrative":round(required_output_nm*output_speed_rad_s,3),
        "minimum_ideal_input_mechanical_w":round(required_output_nm*output_speed_rad_s/efficiency,3),
        "not_a_motor_rating":True,
        "missing":["peak motor curve and drive current","dynamic inertia, acceleration and crash load",
                   "thermal steady state and gearbox fatigue/service factor",
                   "mechanical flexibility, backlash, braking and holding",
                   "available motor torque at commanded speed and bus voltage"]
    }


def all_scenarios(config:dict, assumptions:dict)->dict:
    if assumptions.get("status")!="SCENARIO_ASSUMPTIONS_NOT_VENDOR_SELECTION":
        raise ValueError("Scenario data cannot be represented as qualified")
    if set(assumptions.get("variants",{}))!=set(config["variants"]):
        raise ValueError("Missing variants")
    out={"status":"PRELIMINARY_UNRATED_SCREENING","variants":{}}
    for variant,p in config["variants"].items():
        joints=assumptions["variants"][variant]
        if set(joints)!={"J2","J3"}:
            raise ValueError("Only defined gravity-screened joints J2 and J3 are considered")
        tor=gravity_torque_screen(p)
        out["variants"][variant]={}
        for key,prefix in (("J2","joint2"),("J3","joint3")):
            g=joints[key]
            out["variants"][variant][key]=gear_screen(
                tor[prefix+"_screening_nm"],g["ratio"],g["efficiency"],
                p["nominal_top_speed_rad_s"]
            )
    return out


def main()->int:
    arg=argparse.ArgumentParser(description=__doc__)
    arg.add_argument("--assumptions",type=Path,
                     default=ROOT/"examples"/"gear_scenarios.json")
    o=arg.parse_args()
    data=json.loads(o.assumptions.read_text(encoding="utf-8"))
    print(json.dumps(all_scenarios(parse_config(),data),indent=2))
    return 0


if __name__=="__main__":
    raise SystemExit(main())
