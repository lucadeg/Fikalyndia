# IQBRICK ARM — Dynamic model, strength verification and mechanical acceptance

## Model status
Added standard-library 3D rigid-body screening in tools/dynamics6.py. It is **not a calibrated inverse dynamics model** or signed FEA. It uses the previously defined LITE6 / WORK6 nominal link geometry and lumped mass hypotheses, with COM modeled along link axes.

### Equations and conventions
- Six joints (Z, Y, Y, X, Y, X) chained through the documented translations.
- Position of each body centre and joint axes from homogeneous rotation/translation chains; translational Jacobian column Jv_ij = axis_i × (COM_j - origin_i).
- Angular Jacobian column Jw_ij = joint axis in world frame for the downstream body.
- Approximate rigid-body mass matrix M(q) = sum[m_j * Jv_j^T Jv_j + Jw_j^T R I_com R^T Jw_j].
- Gravity g(q) = minus sum[m_j Jv_j^T (0,0,-9.81)].
- Coriolis/centrifugal C(q,qdot)qdot from numerical central derivatives of M and Christoffel symbols; checks verify energy identity.
- Nominal inverse dynamics tau = M(q) qdd + C(q,qd) qd + g(q).

**This model explicitly omits:** all joint cartridge/motor/gearbox masses, rotor and reflected inertia, drive efficiency, gear compliance/friction/backlash, bearings, structural flexure, cabling, tool inertia tensor validation, transient impacts and emergency stops. Rotational inertias are based on a surrogate solid cylinder, NOT native CAD measured data; the existing URDF examples have placeholder inertias.

### Release-blocking design variables
| Variable | Engineering evidence required |
|---|---|
| Link masses and CoGs | Final design measured and bounded for each production revision, each tool, each payload |
| Inertia tensor | CAD plus weighing/inertial measurement comparison; add gear rotor reflected inertia |
| Kinematic parameters | Toleranced frame references, actual joint offsets and tool TCP; ROS2 and CAD consistency |
| Joint torque-speed | All q/qd/qdd within task, continuous/peak and regenerative operating regimes |
| Fatigue / gearbox life | Duty spectrum, load spectrum, bearing L10 and reducer vendor service life |
| Deflection/accuracy | Beam bending, torsion, clearance, bearing and thermal distortion, uncertainty stack |
| Braking on power loss | Tool and payload retention, independent brakes/counterbalance and test |
| Environmental | UV/temperature/washdown/corrosion and contamination as appropriate |
| Structural mount | Base anchor overturning, bolt preload, foundation and tip safety |

### Minimum mechanical calculations
- Upper link / forearm peak bending from Cartesian forces including moments and joint-side mass; stress and local bearing-seat concentrations.
- Deflection for beam screening delta≈F L³/(3 E I) for cantilever simplifying assumption; refine by stiffness of whole manipulator and joints.
- Shaft torsion phi≈T L/(G J), von Mises for combined bending/shear in final geometry, signed factor-of-safety per relevant application.
- Bearing radial/axial/tilt and cage life with static/dynamic factor and lubrication specification.
- Fasteners/keys: shear bearing, loosening, galvanic corrosion and required locking, operator inspection access.
- Robot base: overturning moment and anchor group vs environment, handling and tip risk; not a CAD-only answer.
- External tools: force/torque and CoG worst cases, collision contact loads, holding after sudden power loss.
- Harmonic/planetary reducers are NOT guaranteed to be self-locking: independent brake and retention validation where required.

### Worked result discipline
Current gravity-screening at q=zero WORK6: J2 magnitude ~27.625 Nm, J3 ~13.351 Nm under highly simplified horizontal arms, presumed tool mass 0.45kg and payload 2kg. The new dynamics model reproduces those magnitudes and adds acceleration/velocity-coupling terms, but its results may remain *underestimates* when the missing joint cartridges and drive effects are introduced.

### Test suite
tests/test_dynamics6.py: analytical zero-pose cross-check, mass matrix symmetry and positive kinetic energy, finite-difference COM Jacobian, gravity alignment, energy consistency of velocity terms, input rejection, payload sensitivity. Passing means the mathematical implementation is self-consistent for these assumptions, NOT that the robot moves accurately or safely.

### Path to usable model
M0: interface and frame freeze; M1: 3D CAD of links/joints using chosen vendor component STEP files; M2: extract COM and inertia; M3: update URDF physically measured inertias and generate collision meshes; M4: bench joint validation incl thermal current and braking; M5: instrumented motion against predicted position/torque; M6: bounded uncertainty and safety validation; M7: assembly drawings signed and released. Any difference requires an engineering change and retest.
