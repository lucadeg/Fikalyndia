"""Mesh and reproducible STL geometry tests for NON-LOAD-BEARING coupon."""
from __future__ import annotations
import math
import sys
import unittest
from collections import Counter
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from mesh_coupler_coupon import ring_triangles,stl_ascii,normal


def signed_volume(tris):
    s=0.
    for a,b,c in tris:
        cross=(b[1]*c[2]-b[2]*c[1],b[2]*c[0]-b[0]*c[2],
               b[0]*c[1]-b[1]*c[0])
        s+=(a[0]*cross[0]+a[1]*cross[1]+a[2]*cross[2])/6
    return s


class FitMesh(unittest.TestCase):
    def test_generated_triangle_count(self):
        self.assertEqual(len(ring_triangles()),192)

    def test_positive_volume(self):
        tris=ring_triangles()
        expected=0.5*24*(28**2-4.15**2)*math.sin(2*math.pi/24)*5
        self.assertAlmostEqual(signed_volume(tris),expected,places=4)

    def test_manifold_closed_edges(self):
        tris=ring_triangles()
        edges=Counter()
        for tri in tris:
            points=[tuple(round(c,6) for c in pt) for pt in tri]
            for i in range(3):
                a,b=points[i],points[(i+1)%3]
                edges[tuple(sorted((a,b)))]+=1
        self.assertEqual(len(edges),288)
        self.assertTrue(all(n==2 for n in edges.values()))

    def test_normal_defined_every_triangle(self):
        for tri in ring_triangles():
            n=normal(tri)
            self.assertAlmostEqual(sum(v*v for v in n),1,places=6)

    def test_bad_radii(self):
        with self.assertRaises(ValueError):
            ring_triangles(4,5,5)

    def test_bad_segments(self):
        with self.assertRaises(ValueError):
            ring_triangles(28,4,5,6)

    def test_bad_height(self):
        with self.assertRaises(ValueError):
            ring_triangles(28,4,0)

    def test_ascii_stl_label_unrated(self):
        x=stl_ascii(ring_triangles())
        self.assertTrue(x.startswith("solid IQB_TCOUPON_NON_LOAD_BEARING"))
        self.assertEqual(x.count("facet normal"),192)

    def test_committed_stl_is_complete(self):
        p=ROOT/"examples"/"tool_fit_annular_coupon_unrated.stl"
        data=p.read_text(encoding="utf-8")
        self.assertIn("NON_LOAD_BEARING",data)
        self.assertEqual(data.count("facet normal"),192)
        self.assertTrue(data.strip().endswith("endsolid IQB_TCOUPON_NON_LOAD_BEARING"))

    def test_stl_vertices_align(self):
        data=(ROOT/"examples"/"tool_fit_annular_coupon_unrated.stl").read_text(encoding="utf-8")
        points=[]
        for line in data.splitlines():
            s=line.strip()
            if s.startswith("vertex "):
                vals=[float(x) for x in s.split()[1:]]
                points.append(vals)
        self.assertEqual(len(points),576)
        self.assertAlmostEqual(min(p[2] for p in points),0.)
        self.assertAlmostEqual(max(p[2] for p in points),5.)
        self.assertTrue(all(math.hypot(x,y)<=28+1e-5 for x,y,z in points))

if __name__=="__main__":
    unittest.main()
