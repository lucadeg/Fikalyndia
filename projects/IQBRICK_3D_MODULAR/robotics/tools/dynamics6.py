#!/usr/bin/env python3
"""IQBRICK ARM 6-axis 3D rigid-body feasibility model (stdlib only).

Forward kinematics, centre-of-mass Jacobians, approximate kinetic energy
inertia, gravity and numerically derived Coriolis terms. Deliberately
excludes motor+gearbox/cartridge inertias, friction, compliance, impacts,
backlash, bearings, cables, thermal and controller limits. Models use
assumed masses/geometries and ARE NOT safe actuator sizing or a robot driver.
"""
from __future__ import annotations

import argparse
import json
import math
from dataclasses import dataclass
from pathlib import Path

from arm_design_checks import parse_config, validate_config

G = 9.81
V = tuple[float, float, float]
MAT = tuple[tuple[float, float, float], tuple[float, float, float], tuple[float, float, float]]
IDENTITY = ((1.0,0.0,0.0),(0.0,1.0,0.0),(0.0,0.0,1.0))
ZERO = (0.0,0.0,0.0)


def add(a: V, b: V) -> V: return (a[0]+b[0],a[1]+b[1],a[2]+b[2])
def sub(a: V, b: V) -> V: return (a[0]-b[0],a[1]-b[1],a[2]-b[2])
def scale(a: V, k:float) -> V: return (a[0]*k,a[1]*k,a[2]*k)
def dot(a: V,b: V) -> float: return sum(x*y for x,y in zip(a,b))
def cross(a: V,b:V) -> V:
    return (a[1]*b[2]-a[2]*b[1], a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])
def matvec(M:MAT, a:V)->V: return tuple(dot(r,a) for r in M) # type: ignore
def matmul(A:MAT,B:MAT)->MAT:
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)) for i in range(3)) # type: ignore
def transpose(A:MAT)->MAT:
    return tuple(tuple(A[j][i] for j in range(3)) for i in range(3)) # type: ignore


def axis_rotation(axis:str,a:float)->MAT:
    c,s=math.cos(a),math.sin(a)
    if axis=="x": return ((1.,0.,0.),(0.,c,-s),(0.,s,c))
    if axis=="y": return ((c,0.,s),(0.,1.,0.),(-s,0.,c))
    if axis=="z": return ((c,-s,0.),(s,c,0.),(0.,0.,1.))
    raise ValueError("unsupported axis")


@dataclass(frozen=True)
class Joint:
    origin:V
    axis:V
    R:MAT


@dataclass(frozen=True)
class Body:
    mass:float
    com:V
    R:MAT
    length:float
    radius:float
    last_joint:int
    name:str


def scene(p:dict, q:list[float])->tuple[list[Joint],list[Body],V]:
    if len(q)!=6 or any(not isinstance(a,(int,float)) or not math.isfinite(a) for a in q):
        raise ValueError("six finite radian positions required")
    u,f,w=(p[k] for k in ("upper_m","forearm_m","wrist_m"))
    transforms=[
        (0.,0.,0.1),
        (0.,0.,0.),
        (u,0.,0.),
        (f,0.,0.),
        (w/2.,0.,0.),
        (w/2.,0.,0.)
    ]
    axes=["z","y","y","x","y","x"]
    joints:list[Joint]=[]
    R=IDENTITY; t=ZERO
    for i,(offset,axis,theta) in enumerate(zip(transforms,axes,q)):
        t=add(t,matvec(R,offset))
        unit={"x":(1.,0.,0.),"y":(0.,1.,0.),"z":(0.,0.,1.)}[axis]
        axis_world=matvec(R,unit)
        R=matmul(R,axis_rotation(axis,theta))
        joints.append(Joint(t,axis_world,R))
    b=[
        Body(p["upper_mass_kg"],add(joints[1].origin,matvec(joints[1].R,(u/2,0.,0.))),joints[1].R,u,.025,1,"upper"),
        Body(p["forearm_mass_kg"],add(joints[2].origin,matvec(joints[2].R,(f/2,0.,0.))),joints[2].R,f,.020,2,"forearm"),
        Body(p["wrist_mass_kg"],joints[5].origin,joints[5].R,w,.035,5,"wrist"),
        Body(p["tool_mass_kg"],add(joints[5].origin,matvec(joints[5].R,(p["tool_cg_extra_m"],0.,0.))),joints[5].R,.06,.025,5,"tool"),
        Body(p["payload_kg"],add(joints[5].origin,matvec(joints[5].R,(p["payload_cg_extra_m"],0.,0.))),joints[5].R,.07,.03,5,"payload")
    ]
    tcp=add(joints[5].origin,matvec(joints[5].R,(p["payload_cg_extra_m"],0.,0.)))
    return joints,b,tcp


def inertia_world(b:Body)->MAT:
    # Homogeneous solid cylinder about its longitudinal X axis; surrogate shape only.
    Ixx=.5*b.mass*b.radius**2
    Iyy=b.mass*(3*b.radius**2+b.length**2)/12
    diagonal=((Ixx,0.,0.),(0.,Iyy,0.),(0.,0.,Iyy))
    return matmul(matmul(b.R,diagonal),transpose(b.R))


def body_jacobian(joints:list[Joint], b:Body)->tuple[list[V],list[V]]:
    Jv=[];Jw=[]
    for i,j in enumerate(joints):
        if i<=b.last_joint:
            Jv.append(cross(j.axis,sub(b.com,j.origin)))
            Jw.append(j.axis)
        else:
            Jv.append(ZERO); Jw.append(ZERO)
    return Jv,Jw


def inertia_matrix(p:dict,q:list[float])->list[list[float]]:
    joints,bodies,_=scene(p,q)
    M=[[0. for _ in range(6)] for _ in range(6)]
    for b in bodies:
        I=inertia_world(b)
        Jv,Jw=body_jacobian(joints,b)
        for i in range(6):
            for j in range(i,6):
                term=b.mass*dot(Jv[i],Jv[j])+dot(Jw[i],matvec(I,Jw[j]))
                M[i][j]+=term
                if i!=j: M[j][i]+=term
    return M


def gravity_torques(p:dict,q:list[float])->list[float]:
    joints,bodies,_=scene(p,q)
    out=[0.]*6
    for b in bodies:
        Jv,_=body_jacobian(joints,b)
        for i in range(6):
            out[i] += -b.mass*dot((0.,0.,-G),Jv[i])
    return out


def coriolis_vector(p:dict,q:list[float],qd:list[float], step:float=1e-5)->list[float]:
    if len(qd)!=6 or any(not isinstance(x,(int,float)) or not math.isfinite(x) for x in qd):
        raise ValueError("six finite joint velocities required")
    if step<=0: raise ValueError("positive finite step required")
    # dM[k][i][j] = derivative d M_ij / d q_k
    dM=[]
    for k in range(6):
        plus=q.copy(); minus=q.copy()
        plus[k]+=step;minus[k]-=step
        a,b=inertia_matrix(p,plus),inertia_matrix(p,minus)
        dM.append([[(a[i][j]-b[i][j])/(2*step) for j in range(6)] for i in range(6)])
    C=[0.]*6
    for i in range(6):
        for j in range(6):
            for k in range(6):
                gamma=.5*(dM[k][i][j]+dM[j][i][k]-dM[i][j][k])
                C[i]+=gamma*qd[j]*qd[k]
    return C


def inverse_dynamics_screen(p:dict, q:list[float], qd:list[float], qdd:list[float])->dict:
    if len(qdd)!=6 or any(not isinstance(x,(float,int)) or not math.isfinite(x) for x in qdd):
        raise ValueError("six finite accelerations required")
    M=inertia_matrix(p,q)
    c=coriolis_vector(p,q,qd)
    g=gravity_torques(p,q)
    inertial=[sum(M[i][j]*qdd[j] for j in range(6)) for i in range(6)]
    tau=[inertial[i]+c[i]+g[i] for i in range(6)]
    return {
        "status":"UNRATED_RIGID_BODY_SCREENING",
        "q_rad":q,
        "qd_rad_s":qd,
        "qdd_rad_s2":qdd,
        "joint_torque_nm":{f"J{i+1}":round(x,5) for i,x in enumerate(tau)},
        "gravity_nm":{f"J{i+1}":round(x,5) for i,x in enumerate(g)},
        "inertial_nm":{f"J{i+1}":round(x,5) for i,x in enumerate(inertial)},
        "velocity_coupling_nm":{f"J{i+1}":round(x,5) for i,x in enumerate(c)},
        "symmetric_mass_matrix":[[round(x,7) for x in row] for row in M],
        "excluded":[
            "joint motor/gearbox/cartridge rotor mass and reflected inertia",
            "friction, backlash, bending compliance and cable forces",
            "impact, emergency stop transients and contact forces",
            "gear efficiency and variable temperature/duty-cycle limits",
            "real CAD masses, orientations, COM measurements and material fatigue",
            "ISO 12100/10218 safety design and engineering signoff"
        ],
        "not_a_procurement_or_safety_release":True
    }


def main()->int:
    a=argparse.ArgumentParser(description=__doc__)
    a.add_argument("--variant",choices=["LITE6","WORK6"],default="WORK6")
    a.add_argument("--q",type=str,default="0,0,0,0,0,0",help="joint positions in degrees")
    a.add_argument("--qd",type=str,default="0,0,0,0,0,0",help="joint velocity rad/s")
    a.add_argument("--qdd",type=str,default="0,0,0,0,0,0",help="joint acceleration rad/s^2")
    x=a.parse_args()
    def parse(s:str)->list[float]:
        out=[float(y) for y in s.split(",")]
        if len(out)!=6 or not all(math.isfinite(y) for y in out): raise ValueError("six finite fields required")
        return out
    conf=parse_config()
    q=[math.radians(z) for z in parse(x.q)]
    p=conf["variants"][x.variant]
    result=inverse_dynamics_screen(p,q,parse(x.qd),parse(x.qdd))
    print(json.dumps(result,indent=2))
    return 0

if __name__=="__main__":
    raise SystemExit(main())
