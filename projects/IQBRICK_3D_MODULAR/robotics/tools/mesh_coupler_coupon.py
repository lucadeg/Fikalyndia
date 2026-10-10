#!/usr/bin/env python3
"""Generate an ASCII STL circular print-fit coupon (NOT a toolchanger).

Two-dimensional annular fit-gauge for calibration only. NOT load bearing,
not a robot flange, no keyed safety latch, no machine installation.
Pure Python, independent of OpenSCAD (remote mini-pc1 lacks that executable).
"""
from __future__ import annotations
import argparse
import math
from typing import Iterator

V = tuple[float,float,float]
Triangle = tuple[V,V,V]


def ring_triangles(outer_r_mm:float=28.,inner_r_mm:float=4.15,
                   height_mm:float=5.,segments:int=24)->list[Triangle]:
    numbers=(outer_r_mm,inner_r_mm,height_mm)
    if any(not isinstance(v,(float,int)) or isinstance(v,bool) or not math.isfinite(v) for v in numbers):
        raise ValueError("Radii/height must be finite numbers")
    if not (outer_r_mm>inner_r_mm>0 and height_mm>0):
        raise ValueError("Require outer>inner>0 and height>0")
    if not isinstance(segments,int) or isinstance(segments,bool) or not (12<=segments<=256):
        raise ValueError("Segments must be integer in 12..256")
    facets=[]
    def Vp(r:float,t:float,z:float)->V:
        return (r*math.cos(t),r*math.sin(t),z)
    for i in range(segments):
        t=2*math.pi*i/segments
        tn=2*math.pi*(i+1)/segments
        ob0=Vp(outer_r_mm,t,0)
        ob1=Vp(outer_r_mm,tn,0)
        ot0=Vp(outer_r_mm,t,height_mm)
        ot1=Vp(outer_r_mm,tn,height_mm)
        ib0=Vp(inner_r_mm,t,0)
        ib1=Vp(inner_r_mm,tn,0)
        it0=Vp(inner_r_mm,t,height_mm)
        it1=Vp(inner_r_mm,tn,height_mm)
        # exterior normals; watertight segmented ring
        facets.extend([
            (ot0,ot1,it1),(ot0,it1,it0),       # top
            (ob0,ib1,ob1),(ob0,ib0,ib1),       # bottom (reverse)
            (ob0,ob1,ot1),(ob0,ot1,ot0),       # outer
            (ib0,it1,ib1),(ib0,it0,it1)        # inner
        ])
    return facets


def normal(triangle:Triangle)->V:
    a,b,c=triangle
    x=(b[0]-a[0],b[1]-a[1],b[2]-a[2])
    y=(c[0]-a[0],c[1]-a[1],c[2]-a[2])
    cross=(x[1]*y[2]-x[2]*y[1],
           x[2]*y[0]-x[0]*y[2],
           x[0]*y[1]-x[1]*y[0])
    l=math.sqrt(sum(t*t for t in cross))
    if l<=1e-12: raise ValueError("Degenerate facet")
    return (cross[0]/l,cross[1]/l,cross[2]/l)


def stl_ascii(tris:list[Triangle],solid_name:str="IQB_TCOUPON_NON_LOAD_BEARING")->str:
    if not tris: raise ValueError("Empty mesh")
    if not solid_name.replace("_","").isalnum() or solid_name[0].isdigit():
        raise ValueError("Solid name must be alphanumeric underscore")
    out=[f"solid {solid_name}"]
    for tri in tris:
        n=normal(tri)
        out.append("  facet normal "+" ".join(f"{x:.9g}" for x in n))
        out.append("    outer loop")
        for p in tri:
            out.append("      vertex "+" ".join(f"{x:.9g}" for x in p))
        out.append("    endloop")
        out.append("  endfacet")
    out.append(f"endsolid {solid_name}")
    return "\n".join(out)+"\n"


def main()->int:
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("--outer-radius",type=float,default=28.)
    p.add_argument("--inner-radius",type=float,default=4.15)
    p.add_argument("--height",type=float,default=5.)
    p.add_argument("--segments",type=int,default=24)
    p.add_argument("--stdout",action="store_true",help="Print ASCII STL for authorized file writer")
    a=p.parse_args()
    facets=ring_triangles(a.outer_radius,a.inner_radius,a.height,a.segments)
    if a.stdout:
        print(stl_ascii(facets),end="")
    else:
        print(f"Generated {len(facets)} facets as a purely theoretical fitting gauge. "
              f"Use --stdout for STL text. NO INDUSTRIAL USE.")
    return 0


if __name__=="__main__":
    raise SystemExit(main())
