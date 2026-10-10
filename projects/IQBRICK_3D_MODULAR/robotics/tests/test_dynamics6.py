"""Physics invariants for deliberately approximate 6DOF rigid-body model.

No claim of real robot dynamics validation. Includes independent analytic
checks, symmetry/positivity and consistency of Coriolis with mass matrix.
"""
from __future__ import annotations
import copy
import math
import sys
import unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"tools"))
from arm_design_checks import parse_config,gravity_torque_screen
from dynamics6 import (axis_rotation,matvec,scene,inertia_matrix,gravity_torques,
                       coriolis_vector,inverse_dynamics_screen,
                       body_jacobian,sub,dot)


class DynamicsTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.p=parse_config()["variants"]["WORK6"]
        cls.zeros=[0.]*6

    def test_reproduces_simple_static_legacy(self):
        old=gravity_torque_screen(self.p)
        g=gravity_torques(self.p,self.zeros)
        self.assertAlmostEqual(abs(g[1]),old["joint2_static_nm"],places=3)
        self.assertAlmostEqual(abs(g[2]),old["joint3_static_nm"],places=3)

    def test_joint1_gravity_axis_vertical(self):
        for v in (0.,.4,1.1):
            q=[v,.1,-.3,.1,.7,-.5]
            self.assertAlmostEqual(gravity_torques(self.p,q)[0],0.,places=7)

    def test_aligned_vertical_links_gravity_torque_zero(self):
        q=[0,math.pi/2,0,0,0,0]
        result=gravity_torques(self.p,q)
        self.assertAlmostEqual(result[1],0.,places=6)
        self.assertAlmostEqual(result[2],0.,places=6)

    def test_positive_definite_mass_approx(self):
        q=[.1,-.4,.2,.05,-.1,.7]
        M=inertia_matrix(self.p,q)
        for v in [[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,0,1],
                  [1,-2,3,1,.3,-.9]]:
            energy=sum(v[i]*M[i][j]*v[j] for i in range(6) for j in range(6))
            self.assertGreater(energy,0.)

    def test_mass_matrix_symmetric(self):
        M=inertia_matrix(self.p,[.8,-.5,.6,.2,.3,-.9])
        for i in range(6):
            for j in range(6):
                self.assertAlmostEqual(M[i][j],M[j][i],places=10)

    def test_com_jacobian_matches_numeric_difference(self):
        q=[.4,.2,-.7,.1,.6,-.3]
        js,bods,_=scene(self.p,q)
        J,_=body_jacobian(js,bods[1])
        h=1e-6
        for i in range(6):
            xp=q.copy();xm=q.copy()
            xp[i]+=h;xm[i]-=h
            p_plus=scene(self.p,xp)[1][1].com
            p_minus=scene(self.p,xm)[1][1].com
            fd=tuple((p_plus[k]-p_minus[k])/(2*h) for k in range(3))
            for k in range(3):
                self.assertAlmostEqual(fd[k],J[i][k],places=6)

    def test_coriolis_zero_at_zero_velocity(self):
        c=coriolis_vector(self.p,[.2,-.3,.7,.2,.5,.3],[0.]*6)
        self.assertTrue(all(abs(x)<1e-12 for x in c))

    def test_coriolis_quadratic_velocity_scaling(self):
        q=[.3,-.5,.2,.8,-.2,.9]
        qd=[.1,.2,-.4,.3,-.6,.2]
        a=coriolis_vector(self.p,q,qd)
        b=coriolis_vector(self.p,q,[x*2 for x in qd])
        for i in range(6):
            self.assertAlmostEqual(b[i],4*a[i],delta=1e-6)

    def test_energy_consistency_coriolis(self):
        q=[.2,-.1,.3,.5,-.4,.6]
        qd=[.12,-.31,.23,.18,-.06,.1]
        h=1e-5
        qp=[q[i]+h*qd[i] for i in range(6)]
        qm=[q[i]-h*qd[i] for i in range(6)]
        Mp,Mm=inertia_matrix(self.p,qp),inertia_matrix(self.p,qm)
        half_qdot_Mdot_q=.25*sum(qd[i]*(Mp[i][j]-Mm[i][j])/h*qd[j] for i in range(6) for j in range(6))
        c=coriolis_vector(self.p,q,qd)
        self.assertAlmostEqual(dot(tuple(qd),tuple(c)),half_qdot_Mdot_q,delta=1e-5)

    def test_inv_dynamics_static(self):
        q=[0,.1,-.3,.2,-.5,.5]
        result=inverse_dynamics_screen(self.p,q,[0.]*6,[0.]*6)
        for i in range(6):
            self.assertAlmostEqual(result["joint_torque_nm"][f"J{i+1}"],
                                   round(gravity_torques(self.p,q)[i],5))

    def test_payload_increases_gravity_torque(self):
        p=copy.deepcopy(self.p)
        low=abs(gravity_torques(p,self.zeros)[1])
        p["payload_kg"]=3.0
        high=abs(gravity_torques(p,self.zeros)[1])
        self.assertGreater(high,low)

    def test_nonzero_speed_changes_inverse_dynamics(self):
        q=[0,.2,-.3,.4,.1,-.5]
        base=inverse_dynamics_screen(self.p,q,[0.]*6,[0.]*6)
        moving=inverse_dynamics_screen(self.p,q,[.1,.2,-.3,.1,.5,-.3],
                                      [.2,-.4,.5,0.,0.,-.1])
        self.assertTrue(any(base["joint_torque_nm"][k]!=moving["joint_torque_nm"][k]
                            for k in base["joint_torque_nm"]))

    def test_invalid_q_length(self):
        with self.assertRaises(ValueError):scene(self.p,[0.]*5)

    def test_invalid_qd_length(self):
        with self.assertRaises(ValueError):coriolis_vector(self.p,[0.]*6,[0.]*4)

    def test_invalid_qdd_length(self):
        with self.assertRaises(ValueError):inverse_dynamics_screen(self.p,[0.]*6,[0.]*6,[0.]*5)

    def test_exclusions_explicit(self):
        r=inverse_dynamics_screen(self.p,[0.]*6,[0.]*6,[0.]*6)
        self.assertTrue(r["not_a_procurement_or_safety_release"])
        self.assertGreaterEqual(len(r["excluded"]),5)

if __name__=="__main__":
    unittest.main()
