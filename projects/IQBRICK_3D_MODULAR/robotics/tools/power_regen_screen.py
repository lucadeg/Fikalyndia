#!/usr/bin/env python3
"""Simple DC bus/regeneration risk envelope — NOT a power electronics design.

Assumes all kinetic energy could return into a single ideal DC capacitor.
Deliberately conservative for one scenario, but ignores gravity, losses,
DC supply backfeeding, switch and transient behavior. A 'pass' is never
an electrical, thermal or functional safety release.
"""
from __future__ import annotations
import argparse
import json
import math
from pathlib import Path
from arm_design_checks import parse_config
from dynamics6 import inertia_matrix,scene,G


ROOT=Path(__file__).resolve().parents[1]


def positive(n:float,label:str)->float:
    if not isinstance(n,(int,float)) or isinstance(n,bool) or not math.isfinite(n) or n<=0:
        raise ValueError(f"{label} must be finite positive")
    return float(n)


def headroom(nominal_v:float, ceiling_v:float)->dict:
    positive(nominal_v,"nominal_v");positive(ceiling_v,"ceiling_v")
    return {
        "nominal_bus_v":nominal_v,
        "drive_absolute_operating_ceiling_v":ceiling_v,
        "unloaded_headroom_v":round(ceiling_v-nominal_v,4),
        "over_device_ceiling_at_nominal":nominal_v>=ceiling_v,
        "safety_approval":False
    }


def kinetic_joules(M:list[list[float]], velocity:list[float])->float:
    if len(M)!=6 or any(len(r)!=6 for r in M) or len(velocity)!=6:
        raise ValueError("Six-DOF matrix and velocity required")
    v=.5*sum(M[i][j]*velocity[i]*velocity[j] for i in range(6) for j in range(6))
    if not math.isfinite(v) or v<0: raise ValueError("Invalid kinetic result")
    return v


def ideal_capacitor_voltage(nominal_v:float, capacitance_f:float, energy_return_j:float)->float:
    positive(nominal_v,"nominal_v")
    positive(capacitance_f,"capacitance_f")
    if not isinstance(energy_return_j,(int,float)) or not math.isfinite(energy_return_j) or energy_return_j<0:
        raise ValueError("Invalid braking energy")
    return math.sqrt(nominal_v**2+2*energy_return_j/capacitance_f)


def regen_budget(nominal_v:float,max_v:float,capacitance_f:float,energy_j:float)->dict:
    positive(max_v,"max_v")
    v=ideal_capacitor_voltage(nominal_v,capacitance_f,energy_j)
    return {
        **headroom(nominal_v,max_v),
        "assumed_bus_capacitance_f":capacitance_f,
        "assumed_deceleration_energy_j":round(energy_j,4),
        "idealized_voltage_peak_v":round(v,4),
        "idealized_bus_limit_exceeded":v>=max_v,
        "max_ideal_capacitor_absorbable_energy_j":round(max(0,.5*capacitance_f*(max_v*max_v-nominal_v*nominal_v)),4),
        "status":"REQUIRES_VALIDATED_REGEN_SOLUTION",
        "motion_or_hardware_release":False,
        "exclusions":[
            "gravity potential during descent and externally driven loads",
            "motor and drive control strategy and actual regenerated fraction",
            "resistor/chopper design and switching dynamics and current limit",
            "supply regeneration capability and reverse current protection",
            "capacitor tolerance ESR thermal derating and peak current",
            "motor circuit braking on loss of power and safety PLr"
        ]
    }


def main()->int:
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--variant",choices=["LITE6","WORK6"],default="WORK6")
    ap.add_argument("--joint-speed-rad-s",type=float,default=1.0)
    ap.add_argument("--bus-capacitance-mf",type=float,default=2.0)
    ap.add_argument("--nominal-v",type=float,default=48.0)
    ap.add_argument("--drive-max-v",type=float,default=50.5)
    args=ap.parse_args()
    positive(args.joint_speed_rad_s,"joint_speed_rad_s")
    p=parse_config()["variants"][args.variant]
    # Upper and elbow dynamic model, horizontal canonical test pose.
    vel=[0,args.joint_speed_rad_s,args.joint_speed_rad_s,0,0,0]
    E=kinetic_joules(inertia_matrix(p,[0]*6),vel)
    result=regen_budget(args.nominal_v,args.drive_max_v,args.bus_capacitance_mf/1000,E)
    result["source_device_spec"]="https://docs.odriverobotics.com/v/latest/hardware/s1-datasheet.html"
    result["model_warning"]="Hypothetical capacitive energy capture, not a design or actual transient prediction"
    print(json.dumps(result,indent=2))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
