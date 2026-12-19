# Serial Manipulator Forward Kinematics: Standard DH and Product of Exponentials

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Forward Kinematics Objective

Forward kinematics computes the end-effector pose $T_{0n}(q) \in SE(3)$ as an explicit deterministic function of the $n$ joint coordinates $q = (q_1, \dots, q_n)^T$ (joint angles $\theta_i$ for revolute joints and linear displacements $d_i$ for prismatic joints). Two complementary geometric formulations dominate robotics practice and research: the classical four-parameter **Denavit–Hartenberg (DH)** link-frame convention, which places a constrained coordinate frame on every link, and the coordinate-free **Product of Exponentials (PoE)** formulation, which represents each joint globally as an $SE(3)$ screw axis relative to a single home configuration.

## 2. First-Principles Derivation

### 2.1 Minimal Four-Parameter Denavit–Hartenberg Chain

A general rigid transform between two arbitrary link frames requires six parameters (three rotations and three translations). Denavit and Hartenberg eliminated two degrees of freedom per link by enforcing two geometric placement rules for frame $\{i\}$ relative to frame $\{i-1\}$:
1. Axis $x_i$ must intersect axis $z_{i-1}$ orthogonally ($x_i \perp z_{i-1}$).
2. Axis $z_{i-1}$ lies along actuation axis $i$, while $x_i$ lies along the common normal directed from $z_{i-1}$ to $z_i$.

With these two constraints satisfied, stepping from $\{i-1\}$ to $\{i\}$ requires exactly four elementary $SE(3)$ screw motions: rotation $\theta_i$ about $z_{i-1}$, translation $d_i$ along $z_{i-1}$, translation $a_i$ along $x_i$, and link twist $\alpha_i$ about $x_i$. Because $\text{Rot}_z(\theta_i)$ and $\text{Trans}_z(d_i)$ commute (both act along $z_{i-1}$), and $\text{Trans}_x(a_i)$ and $\text{Rot}_x(\alpha_i)$ commute (both act along $x_i$), the homogeneous link transform is uniquely:

$$A_i(q_i) = \text{Rot}_z(\theta_i)\,\text{Trans}_z(d_i)\,\text{Trans}_x(a_i)\,\text{Rot}_x(\alpha_i) = \begin{bmatrix} c_{\theta_i} & -s_{\theta_i}c_{\alpha_i} & s_{\theta_i}s_{\alpha_i} & a_i c_{\theta_i} \\ s_{\theta_i} & c_{\theta_i}c_{\alpha_i} & -c_{\theta_i}s_{\alpha_i} & a_i s_{\theta_i} \\ 0 & s_{\alpha_i} & c_{\alpha_i} & d_i \\ 0 & 0 & 0 & 1 \end{bmatrix},$$

where $c_\phi = \cos\phi$ and $s_\phi = \sin\phi$. Notice that for a revolute joint $\theta_i$ is the sole variable while $(d_i, a_i, \alpha_i)$ are constant link parameters; for a prismatic joint $d_i$ is variable while $(\theta_i, a_i, \alpha_i)$ are constant. Chaining all $n$ links sequentially from base $\{0\}$ to tool $\{n\}$ produces:

$$T_{0n}(q) = A_1(q_1)\,A_2(q_2)\cdots A_n(q_n).$$

### 2.2 Inductive Derivation of the Product of Exponentials (PoE) Formula

The PoE formulation requires only two frames: a fixed inertial space frame $\{s\}$ and an end-effector body frame $\{b\}$. Record the end-effector pose at the chosen zero configuration $q = 0$ as the home matrix $M = T_{sb}(0) \in SE(3)$, and record each joint $i$'s unit screw axis $\mathcal{S}_i = (\omega_i, v_i)$ in frame $\{s\}$ at $q = 0$.

Derive $T_{sb}(q)$ inductively from the distal joint backward to the base:
1. **Actuate joint $n$ alone ($q_1 = \dots = q_{n-1} = 0$):** Because all proximal joints remain at zero, joint $n$'s axis sits at its home screw $\mathcal{S}_n$. Moving joint $n$ by $q_n$ left-multiplies the home pose $M$ in space coordinates: $T^{(n)} = e^{[\mathcal{S}_n]q_n} M$.
2. **Actuate joint $n-1$ next:** Joint $n-1$'s axis has not moved when joint $n$ rotated, so its spatial screw is still $\mathcal{S}_{n-1}$. Displacing joint $n-1$ by $q_{n-1}$ rigidly carries the entire distal subchain (link $n$ and tool pose $T^{(n)}$) around space axis $\mathcal{S}_{n-1}$, left-multiplying again: $T^{(n-1)} = e^{[\mathcal{S}_{n-1}]q_{n-1}} e^{[\mathcal{S}_n]q_n} M$.
3. **Repeat to joint $1$:** Continuing inward to the base yields the **space-frame PoE formula**:

$$T_{sb}(q) = e^{[\mathcal{S}_1]q_1}\,e^{[\mathcal{S}_2]q_2}\cdots e^{[\mathcal{S}_n]q_n}\,M.$$

To derive the equivalent **body-frame PoE formula**, insert $M M^{-1} = I_4$ between consecutive exponentials and apply the matrix-exponential similarity identity $M^{-1} e^{[\mathcal{S}_i]q_i} M = \exp(M^{-1}[\mathcal{S}_i]M\,q_i) = \exp([\mathcal{B}_i]q_i)$:

$$T_{sb}(q) = M \left(M^{-1} e^{[\mathcal{S}_1]q_1} M\right)\cdots\left(M^{-1} e^{[\mathcal{S}_n]q_n} M\right) = M\,e^{[\mathcal{B}_1]q_1}\,e^{[\mathcal{B}_2]q_2}\cdots e^{[\mathcal{B}_n]q_n},$$

where each body-frame screw axis at $q = 0$ is $\mathcal{B}_i = [\text{Ad}_{M^{-1}}]\,\mathcal{S}_i$.

### 2.3 Joint-Zero Calibration Sensitivity and DH Parallel-Axis Fragility

Kinematic calibration identifies small geometric discrepancies between the nominal CAD model and the physical arm. First, consider encoder zero-offset errors $\delta q = (\delta q_1, \dots, \delta q_n)^T$ in PoE. Differentiating $T_{sb}(q + \delta q)$ to first order gives the spatial twist perturbation:

$$\delta T\,T^{-1} \approx \sum_{i=1}^n \left[\mathcal{S}'_i(q)\right]\,\delta q_i, \qquad \mathcal{S}'_i(q) = \left[\text{Ad}_{e^{[\mathcal{S}_1]q_1}\cdots e^{[\mathcal{S}_{i-1}]q_{i-1}}}\right]\,\mathcal{S}_i.$$

For a planar 2R arm with tip radius $r(q_2) = \sqrt{L_1^2 + L_2^2 + 2 L_1 L_2 \cos q_2}$, a shoulder encoder zero bias $\delta q_1$ swings the tip rigidly through arc error $\|\delta p\|_2 \approx r(q_2)\,|\delta q_1|$, growing proportionally with arm reach.

Now contrast parameter sensitivity when two nominally parallel axes $z_{i-1}$ and $z_i$ separated by link length $a$ suffer a tiny coplanar machining misalignment $\delta\alpha$ in the $x$-$z$ plane. Place $z_{i-1}$ along $(0, 0, t_1)$ and tilt $z_i$ through $(a, 0, 0)$ along $(\sin\delta\alpha, 0, \cos\delta\alpha)$, giving line $(a + t_2\sin\delta\alpha,\; 0,\; t_2\cos\delta\alpha)$. Because the two coplanar axes are no longer parallel, they intersect at $a + t_2\sin\delta\alpha = 0 \implies t_2 = -a/\sin\delta\alpha$, forcing the standard DH common-normal origin to jump vertically by:

$$|d_{\text{shift}}| = |t_2\cos\delta\alpha| = \frac{a}{\tan(\delta\alpha)} \approx \frac{a}{\delta\alpha}.$$

A microscopic $0.0080\text{ rad}$ ($0.46^\circ$) tilt on a $0.36\text{ m}$ link catapults the standard DH offset $d_i$ from $0\text{ m}$ to $45.0\text{ m}$! Conversely, in PoE, the screw axis $\mathcal{S}_i = (\hat{\omega}_i, -\hat{\omega}_i \times q_i)$ varies smoothly as $O(\delta\alpha)$ with zero singularity, which is why industrial kinematic calibration adopts either PoE or Hayati's five-parameter modified DH extension.

## 3. Quantitative Scaling & Regime Comparison

| Modeling Criterion | Standard Denavit–Hartenberg (DH) | Product of Exponentials (PoE) | Quantitative Impact on Calibration & Control |
| --- | --- | --- | --- |
| Intermediate frames required | One constrained frame $\{i\}$ per link | Zero intermediate frames (only $\{s\}$ and $\{b\}$) | Eliminates frame-assignment ambiguity on branched/redundant chains |
| Parameters per joint | $4$ ($\theta_i, d_i, a_i, \alpha_i$) | $6$ (screw $\mathcal{S}_i$) with $2$ normalization constraints | Identical $4$ intrinsic DOFs per revolute axis; $6$ for $M$ |
| Nearly parallel axes ($\delta\alpha \ll 1$) | Singular common-normal jump $|d_{\text{shift}}| = a/\tan(\delta\alpha)$ | Smooth $O(\delta\alpha)$ perturbation in $(\hat{\omega}_i, v_i)$ | Prevents ill-conditioned Jacobian in least-squares calibration |
| Direct link to differential kinematics | Requires extracting $z_{i-1}, p_{i-1}$ from partial products | Space Jacobian columns are directly $[\text{Ad}_{T_{0,i-1}}]\,\mathcal{S}_i$ | Unifies forward kinematics, Jacobians, and dynamics |
| Joint-zero offset sensitivity | Shifted into $\theta_{i,0}$ offset | Linear perturbation $\sum \mathcal{S}'_i\,\delta q_i$ | Tip position error scales linearly as $r_{\text{lever}}\,|\delta q_i|$ |

## 4. Worked Example: Planar 2R Reconciliation, Body Screws, and DH Misalignment Jump

Consider a planar 2R arm in the $x$-$y$ plane with $L_1 = 0.60\text{ m}$ and $L_2 = 0.40\text{ m}$ at $q_1 = \pi/6\text{ rad}$ ($30^\circ$) and $q_2 = \pi/3\text{ rad}$ ($60^\circ$):

1. **Standard DH evaluation:** With $a_1 = 0.60\text{ m}$, $a_2 = 0.40\text{ m}$, $d_i = 0$, $\alpha_i = 0$, multiplying $A_1(q_1) A_2(q_2)$ places the tip at:
   $$x = 0.60\cos\frac{\pi}{6} + 0.40\cos\frac{\pi}{2} = 0.5196\text{ m}, \qquad y = 0.60\sin\frac{\pi}{6} + 0.40\sin\frac{\pi}{2} = 0.7000\text{ m},$$
   with radial reach $r = \sqrt{0.5196^2 + 0.7000^2} = 0.8718\text{ m}$.
2. **Space-frame and body-frame PoE equivalence:** At $q = 0$, $M = (I_3,\; (1.00, 0, 0)^T)$. Space screws are $\mathcal{S}_1 = (0, 0, 1, 0, 0, 0)^T$ and $\mathcal{S}_2 = (0, 0, 1, 0, -0.60, 0)^T$ (since $-\hat{z} \times (0.60, 0, 0)^T = (0, -0.60, 0)^T$). Transforming $\mathcal{S}_2$ via $[\text{Ad}_{M^{-1}}]$ with $p_{M^{-1}} = (-1.00, 0, 0)^T$ gives body screw $v_{b2} = p_{M^{-1}} \times \hat{z} + v_2 = (0, +1.00, 0)^T + (0, -0.60, 0)^T = (0, +0.40, 0)^T$, matching $-\hat{z} \times (-0.40, 0, 0)^T$ directly measured in $\{b\}$. Both $e^{[\mathcal{S}_1]q_1} e^{[\mathcal{S}_2]q_2} M$ and $M e^{[\mathcal{B}_1]q_1} e^{[\mathcal{B}_2]q_2}$ reproduce $(x, y) = (0.5196, 0.7000)\text{ m}$ and tip orientation $\pi/2\text{ rad}$.
3. **DH common-normal jump:** If link length $a = 0.36\text{ m}$ experiences a coplanar axis tilt $\delta\alpha = 0.0080\text{ rad}$, the intersection shifts by $|d_{\text{shift}}| = 0.36 / \tan(0.0080) = 45.00\text{ m}$ ($125\times$ the link length).

## 5. Model Breakdown & Hardware Confounders

- **Non-geometric compliance errors:** Rigid forward kinematics (both DH and PoE) predicts static pose solely from encoder angles; harmonic-drive torsional windup ($\Delta\theta = \tau / k_{\text{gear}}$) and gravity-induced link bending can exceed pure geometric link-length errors by an order of magnitude under heavy end-effector payloads.
- **Thermal expansion and backlash hysteresis:** Aluminum links ($\alpha_{\text{Al}} \approx 2.3 \times 10^{-5}\text{ K}^{-1}$) grow by $\sim 0.46\text{ mm}$ per meter over a $20\text{ K}$ workshop swing, while bidirectional gear backlash makes apparent joint zero depend on approach direction.
- **Unobservable calibration parameters:** Measuring only end-effector position (ignoring orientation) with a laser tracker leaves tool-frame rotation offsets partially unobservable unless multiple wrist-reoriented poses span $SO(3)$. These idealized kinematic models provide no collision checking, physical safeguarding, or robot safety certification.
