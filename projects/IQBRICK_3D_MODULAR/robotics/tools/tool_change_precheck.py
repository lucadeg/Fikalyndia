#!/usr/bin/env python3
"""OFFLINE tool-change prerequisites audit. NEVER drives latches, motors or safety IO."""
from __future__ import annotations
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
REQUIRED_TRUE=(
    "at_designated_rack",
    "stationary",
    "tool_mechanically_supported",
    "motor_safe_state_confirmed_by_qualified_system",
    "switched_tool_power_isolated",
    "pneumatic_vacuum_energy_isolated",
    "latch_physically_verified",
    "tool_id_read",
    "tool_geometry_and_mass_verified",
    "tcp_calibration_valid",
    "authorized_operator_acknowledged"
)

def tool_precheck(plan: dict, manifest: dict) -> dict:
    errors=[]
    for key in REQUIRED_TRUE:
        if plan.get(key) is not True:
            errors.append(f"Prerequisite missing: {key}")
    known={t["id"]:t for t in manifest.get("tools",[])}
    selected=plan.get("new_tool_id")
    if selected not in known:
        errors.append("Unknown new tool ID")
    elif known[selected].get("initial_phase_excluded") is True:
        errors.append("Tool excluded from initial phase")
    if manifest.get("status") != "CONCEPT_ONLY":
        errors.append("Manifest has unexpected status; qualified release handling absent")
    if plan.get("robot_motion_enable") is True:
        errors.append("Tool-change plan cannot directly enable robot motion")
    return {
        "reference_prerequisites_ok": not errors,
        "real_safety_function_achieved":False,
        "hardware_release_allowed":False,
        "requires_validated_safety_system":True,
        "errors":errors
    }

def load_manifest()->dict:
    return json.loads((ROOT/"config"/"tools.json").read_text(encoding="utf-8"))

if __name__=="__main__":
    example={
        **{k:True for k in REQUIRED_TRUE},
        "new_tool_id":"TOOL-GRIP2",
        "robot_motion_enable":False
    }
    print(json.dumps(tool_precheck(example,load_manifest()),indent=2))
