# Contact Mechanics & Robotic Grasping: Coulomb Friction Cones, Force-Closure Grasp Matrices & Linear Complementarity (LCP)

## Learning aims

Impedance control in Lesson 10 governed smooth continuous contact against an elastic fixture. Picking up, reorienting, and assembling objects introduces far richer unilateral geometry: fingertips can **push** on an object's surface but can **never pull** (zero adhesion), tangential grip relies strictly on finite **Coulomb static friction** before slip triggers, multi-finger grasps must resist arbitrary 6D external disturbance wrenches in every direction (**force closure**), and rigid bodies make and break contact discontinuously without ever interpenetrating.

This module establishes the rigorous mathematical mechanics of robotic grasping and unilateral rigid contact: 2D and 3D **Coulomb friction cones** and their linear-programming **inscribed friction pyramids**, the **grasp matrix** $G$ and **Nguyen / Ferrari–Canny force-closure** criteria, and the **Signorini–Coulomb Linear Complementarity Problem (LCP)** and velocity–impulse time-stepping solvers that eliminate the classic **Painlevé acceleration paradox** in modern robotics simulators.

## Unilateral contact geometry and Coulomb friction cones

At contact point $i$ on an object surface, orient a local right-handed contact frame with unit inward surface normal $\hat{n}_i$ and orthogonal surface tangents $(\hat{t}_{i,1}, \hat{t}_{i,2})$. Express the contact force applied by the fingertip onto the object as $f_i = [f_{t1},\, f_{t2},\, f_n]^\top$. A rigid non-adhesive frictional point contact obeys the **3D Coulomb friction cone** $\mathcal{F}_i$:

$$
f_n \ge 0, \qquad \sqrt{f_{t1}^2 + f_{t2}^2} \le \mu_s\,f_n,
$$

where $\mu_s > 0$ is the coefficient of static friction. Geometrically, $\mathcal{F}_i$ is a circular second-order cone centered on $\hat{n}_i$ with **friction-cone half-angle**:

$$
\theta_f = \arctan(\mu_s).
$$

Any contact force vector lying strictly inside $\mathcal{F}_i$ maintains **sticking** contact without slip; define the **friction-cone slip safety factor**:

$$
\mathrm{SF}_{\mathrm{slip}} = \frac{\mu_s\,f_n}{\sqrt{f_{t1}^2 + f_{t2}^2}} \ge 1.
$$

Because quadratic second-order cone constraints slow down fast linear and quadratic grasp optimizers, robotics planners routinely approximate the circular cone conservatively using an **inscribed $k$-sided polyhedral friction pyramid**. For the simplest 4-facet inscribed square pyramid ($|f_{t1}| + |f_{t2}| \le \mu_s f_n$), every face is a linear inequality in $(f_{t1}, f_{t2}, f_n)$ guaranteed to lie inside the true circle—at a worst-case directional conservatism along the $45^\circ$ diagonal ($f_{t1} = f_{t2}$) where $\sqrt{2}\,f_t \le \mu_s f_n$, capping tangential capacity at:

$$
f_{t,\max}^{(\mathrm{4-pyr})} = \frac{\mu_s\,f_n}{\sqrt{2}} \approx 0.7071\,\mu_s f_n.
$$

Increasing to an 8-facet inscribed octagon trims worst-case conservatism from $29.3\%$ down to just $7.6\%$ while staying purely linear!

## Derivation: grasp matrix, force closure, and Signorini–Coulomb LCP contact

### 1. Grasp matrix $G$ and force closure

Let contact point $i$ sit at position vector $r_i \in \mathbb{R}^3$ relative to the grasped object's center of mass. Summing forces and moments ($r_i \times f_i$) across $N_c$ fingertips maps the stacked contact force vector $f = [f_1; \dots; f_{N_c}]$ to the net 6D **object wrench** $w_{\mathrm{obj}} = [F_{\mathrm{net}};\, \tau_{\mathrm{net}}] \in \mathbb{R}^6$ through the **grasp matrix** $G$:

$$
w_{\mathrm{obj}} = G\,f = \sum_{i=1}^{N_c} \begin{bmatrix} I_3 \\ [r_i]_\times \end{bmatrix} R_i\,f_i,
$$

where $[r_i]_\times$ is the skew-symmetric cross-product matrix ($[r_i]_\times v = r_i \times v$) and $R_i$ rotates local contact frame $i$ into object coordinates.

A grasp achieves **force closure** if fingertips can generate contact forces inside their friction cones ($f_i \in \mathcal{F}_i$) to balance **every possible external disturbance wrench** $w_{\mathrm{ext}} \in \mathbb{R}^6$ (or $\mathbb{R}^3$ in the plane). Mathematically, force closure holds if and only if the nonnegative linear combinations (positive convex cone) of all friction-cone edge wrenches mapped through $G$ span the entire wrench space with the **origin strictly in the interior** of the convex hull of normalized primitive wrenches (the largest inscribed ball radius in wrench space defines the **Ferrari–Canny $Q_1$ grasp quality metric**).

For a **planar two-finger grasp**, Nguyen's classic geometric theorem simplifies force closure cleanly: two frictional point contacts achieve planar force closure **if and only if** the straight line segment connecting contact points $p_1$ and $p_2$ lies **strictly inside both friction cones** (**antipodal grasp**). When two parallel jaws lift mass $m$ vertically with equal normal pinch forces $F_n$, each finger supports half the weight ($m g / 2$) in tangential shear, demanding minimum normal force:

$$
2\,\mu_s\,F_n \ge \mathrm{SF} \cdot m g \implies F_n = \frac{\mathrm{SF} \cdot m g}{2\,\mu_s}.
$$

Notice that frictionless jaws ($\mu_s = 0$) collapse the friction cones to zero-width rays and can never lift a smooth vertical block by parallel clamping!

### 2. Unilateral rigid contact as a Linear Complementarity Problem (LCP)

How do physics engines and contact-implicit planners simulate making and breaking contact without stiff penalty springs? Let $\phi(q) \ge 0$ denote the signed separation gap between two rigid bodies and $\lambda_n \ge 0$ denote the compressive normal contact impulse (or force). Unilateral non-penetration and non-adhesion satisfy the **Signorini complementarity conditions**:

$$
\phi \ge 0, \qquad \lambda_n \ge 0, \qquad \phi\,\lambda_n = 0 \qquad \bigl(\text{written compactly: } 0 \le \phi \perp \lambda_n \ge 0\bigr).
$$

Either the bodies are separated ($\phi > 0$) so normal force is identically zero ($\lambda_n = 0$), OR they are touching ($\phi = 0$) and normal force can take any nonnegative compressive value ($\lambda_n \ge 0$). Adding polyhedral Coulomb friction creates a coupled **Linear Complementarity Problem (LCP)**—find $z \ge 0$ such that $w = M_{\mathrm{LCP}} z + q_{\mathrm{LCP}} \ge 0$ and $z^\top w = 0$.

Crucially, writing rigid Coulomb contact at the **acceleration level** ($\ddot{\phi}, f_n$) runs into the famous **Painlevé paradox** at high friction: sliding rods can reach configurations where *no* finite contact force satisfies Newton's laws (or multiple incompatible solutions exist), signaling an instantaneous jamming impulse! Modern robotics simulators (Stewart–Trinkle and Anitescu–Potra time-stepping schemes) therefore formulate the LCP directly in **velocity–impulse coordinates** over finite step $h$, guaranteeing existence of solutions across simultaneous impacts, stick–slip switches, and multi-body jamming without event-by-event mode enumeration!

## Fully worked example

Verify five grasping and contact-mechanics calculations matching our Module 11 practice bank:

1. **Symmetric two-finger antipodal lift ($m = 1.20\ \mathrm{kg}$, $g = 9.81\ \mathrm{m/s^2}$, $\mu_s = 0.600$, $\mathrm{SF} = 1.50$):**
   Each finger carries $m g / 2 = 5.886\ \mathrm{N}$ shear, requiring minimum clamping force:
   $$
   F_n = \frac{1.50(1.20)(9.81)}{2(0.600)} = \frac{17.658}{1.20} = 14.715\ \mathrm{N}.
   $$
   (For $m = 0.800\ \mathrm{kg}$, $\mu_s = 0.400$, $\mathrm{SF} = 2.00$, $F_n = 2.00(7.848) / 0.800 = 19.62\ \mathrm{N}$.)

2. **3D Coulomb friction-cone safety factor ($f_n = 16.0\ \mathrm{N}$, $f_{t1} = 3.00\ \mathrm{N}$, $f_{t2} = 4.00\ \mathrm{N}$, $\mu_s = 0.500$):**
   Resultant tangential load is $f_t = \sqrt{3.00^2 + 4.00^2} = 5.00\ \mathrm{N}$ against cone limit $\mu_s f_n = 8.00\ \mathrm{N}$:
   $$
   \mathrm{SF}_{\mathrm{slip}} = \frac{8.00}{5.00} = 1.60.
   $$

3. **4-facet inscribed friction pyramid worst-case diagonal capacity ($\mu_s = 0.600$, $f_n = 20.0\ \mathrm{N}$):**
   Circular cone limit is $12.0\ \mathrm{N}$; along $45^\circ$:
   $$
   f_{t,\max}^{(\mathrm{4-pyr})} = \frac{12.0}{\sqrt{2}} = 8.485\ \mathrm{N}.
   $$

4. **Pure grasping couple torque ($y_1 = +0.0500\ \mathrm{m}$, $y_2 = -0.0500\ \mathrm{m}$, $f_{1x} = +4.00\ \mathrm{N}$, $f_{2x} = -4.00\ \mathrm{N}$):**
   Net linear force sums to zero while pure torque magnitude is:
   $$
   |\tau_z| = |(-y_1) f_{1x} + (-y_2) f_{2x}| = (0.100)(4.00) = 0.400\ \mathrm{N\cdot m}.
   $$

5. **Friction-cone half-angle ($\mu_s = 0.500$):**
   $$
   \theta_f = \arctan(0.500) = 0.4636\ \mathrm{rad} \quad (26.57^\circ).
   $$

## Regimes and model breakdown

Four physical realities complicate idealized rigid Coulomb grasping:
- **Soft-finger torsional friction:** Compliant elastomeric fingertips deform over a finite contact patch, supporting a fourth wrench component (spinning torque about $\hat{n}_i$ bounded by an elliptical limit surface) that lets two soft fingers hold 3D objects in force closure!
- **Uncertain friction coefficient $\mu_s$:** Dust, skin oils, or machining coolant can cut $\mu_s$ in half instantaneously, requiring conservative safety factors ($\mathrm{SF} \ge 1.5\text{–}2.0$) and tactile slip sensing.
- **Velocity-dependent Stribeck / stick–slip transitions:** Because kinetic friction $\mu_k < \mu_s$, the instant a finger slips, traction drops abruptly and excites stick–slip vibration (seen in Lesson 13 Lab 3 row `C6`).
- **Non-convex grasp synthesis:** Choosing contact locations $(p_1, \dots, p_{N_c})$ on curved 3D meshes simultaneously with contact forces is strongly nonconvex, relying on sampling or contact-implicit optimization.

All compliant-manipulation models, datasets, QDD BOM figures, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
