# 3D Rotations ($SO(3)$), Euler Angles, Gimbal Lock, and Unit Quaternions

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. The Special Orthogonal Group $SO(3)$

Describing rigid-body orientation attaches an orthonormal right-handed body frame $\{b\}$ to a link or chassis and expresses its unit basis vectors $(\hat{x}_b, \hat{y}_b, \hat{z}_b)$ in a fixed inertial frame $\{s\}$. Arranging these column vectors side by side yields a $3 \times 3$ rotation matrix $R_{sb}$ in the special orthogonal Lie group:

$$SO(3) = \left\{ R \in \mathbb{R}^{3 \times 3} \;\middle|\; R^T R = I_3, \quad \det(R) = +1 \right\}.$$

Orthogonality preserves Euclidean lengths and inner products ($\|Rp\|_2 = \|p\|_2$), while $\det(R) = +1$ excludes reflections. Because $R_{sb}^{-1} = R_{sb}^T = R_{bs}$, frame inversion requires no matrix factorization. Although $R$ holds nine entries, the symmetric condition $R^T R = I_3$ imposes six independent scalar constraints, leaving three rotational degrees of freedom. Unlike planar $SO(2)$ rotations, finite 3D rotations about distinct axes do not commute ($R_1 R_2 \neq R_2 R_1$): left-multiplication acts about fixed space axes, whereas right-multiplication acts about moving body axes.

## 2. First-Principles Derivation

### 2.1 Matrix Exponential on $SO(3)$ and Rodrigues' Formula

For a smooth trajectory $R(t) \in SO(3)$, differentiating $R(t) R(t)^T = I_3$ gives $\dot{R} R^T + R \dot{R}^T = 0$, so $\dot{R} R^T = -(\dot{R} R^T)^T$ is skew-symmetric in the Lie algebra $\mathfrak{so}(3)$. Defining spatial angular velocity $\omega_s \in \mathbb{R}^3$ via the cross-product matrix $[\omega_s]_\times\,p = \omega_s \times p$:

$$[\omega_s]_\times = \begin{bmatrix} 0 & -\omega_z & \omega_y \\ \omega_z & 0 & -\omega_x \\ -\omega_y & \omega_x & 0 \end{bmatrix}, \qquad \dot{R}(t) = [\omega_s]_\times\,R(t), \qquad [\omega_b]_\times = R^T \dot{R} = R^T [\omega_s]_\times R.$$

Hold the rotation axis fixed along unit vector $\hat{\omega}$ ($\|\hat{\omega}\|_2 = 1$) from $R(0) = I_3$. Integrating $\frac{dR}{d\theta} = [\hat{\omega}]_\times R$ gives the matrix exponential:

$$R(\hat{\omega}, \theta) = \exp\bigl([\hat{\omega}]_\times \theta\bigr) = \sum_{k=0}^{\infty} \frac{\theta^k}{k!}\,[\hat{\omega}]_\times^k.$$

By the vector triple product, $[\hat{\omega}]_\times^2\,p = \hat{\omega} \times (\hat{\omega} \times p) = (\hat{\omega}\hat{\omega}^T - I_3)p$, so $[\hat{\omega}]_\times^2 = \hat{\omega}\hat{\omega}^T - I_3$. Multiplying by $[\hat{\omega}]_\times$ and using $[\hat{\omega}]_\times \hat{\omega} = 0$ yields the Cayley–Hamilton identities $[\hat{\omega}]_\times^3 = -[\hat{\omega}]_\times$ and $[\hat{\omega}]_\times^4 = -[\hat{\omega}]_\times^2$. Grouping odd and even powers collapses the infinite series into **Rodrigues' rotation formula**:

$$R(\hat{\omega}, \theta) = I_3 + \left(\theta - \frac{\theta^3}{3!} + \cdots\right)[\hat{\omega}]_\times + \left(\frac{\theta^2}{2!} - \frac{\theta^4}{4!} + \cdots\right)[\hat{\omega}]_\times^2 = I_3 + \sin\theta\,[\hat{\omega}]_\times + (1 - \cos\theta)\,[\hat{\omega}]_\times^2.$$

Acting directly on $p \in \mathbb{R}^3$ produces $p' = p\cos\theta + (\hat{\omega} \times p)\sin\theta + \hat{\omega}(\hat{\omega}\cdot p)(1 - \cos\theta)$. Taking the trace ($\text{tr}([\hat{\omega}]_\times^2) = -2$) recovers the matrix logarithm angle via $\text{tr}(R) = 1 + 2\cos\theta$ and axis via $\frac{1}{2}(R - R^T) = \sin\theta\,[\hat{\omega}]_\times$ for $\theta \in (0, \pi)$.

### 2.2 Unit-Quaternion Double Cover, Angular-Velocity Kinematics, and SLERP

Unit quaternions embed rotations on the unit 3-sphere $S^3 \subset \mathbb{R}^4$ with one constraint:

$$q = (q_w, \mathbf{q}_v) = \left(\cos\frac{\theta}{2},\; \hat{\omega}\sin\frac{\theta}{2}\right), \qquad q_w^2 + \|\mathbf{q}_v\|_2^2 = 1.$$

Hamilton multiplication obeys $(p_w, \mathbf{p}_v) \otimes (r_w, \mathbf{r}_v) = (p_w r_w - \mathbf{p}_v \cdot \mathbf{r}_v,\; p_w \mathbf{r}_v + r_w \mathbf{p}_v + \mathbf{p}_v \times \mathbf{r}_v)$ with inverse $q^* = (q_w, -\mathbf{q}_v)$. The sandwich map $p' = q \otimes (0, p) \otimes q^*$ reproduces Rodrigues' formula via half-angle identities; negating $q \mapsto -q$ multiplies the sandwich product by $(-1)^2 = +1$, proving that $+q$ and $-q$ denote the identical orientation ($2$-to-$1$ double cover $S^3 \to SO(3)$).

Composing $q(t)$ on the right by infinitesimal body rotation $\delta q \approx \bigl(1,\; \frac{1}{2}\omega_b\,dt\bigr)$ yields the globally nonsingular quaternion rate equation:

$$\dot{q} = \frac{1}{2}\,q \otimes (0, \omega_b) \quad \Longleftrightarrow \quad \dot{q}_w = -\frac{1}{2}\,\mathbf{q}_v \cdot \omega_b, \qquad \dot{\mathbf{q}}_v = \frac{1}{2}\left(q_w \omega_b + \mathbf{q}_v \times \omega_b\right).$$

Because $q \cdot \dot{q} = 0$ identically and $\|\dot{q}\|_2 = \frac{1}{2}\|\omega_b\|_2$, $\dot{q}$ remains strictly tangent to $S^3$ everywhere. In space coordinates, $\dot{q} = \frac{1}{2}(0, \omega_s) \otimes q$. For constant-angular-velocity geodesic interpolation between $q_0$ and $q_1$ (sign-aligned so $q_0 \cdot q_1 = \cos\Omega \ge 0$), **SLERP** gives:

$$q(s) = q_0 \otimes \left(q_0^* \otimes q_1\right)^s = \frac{\sin\bigl((1-s)\Omega\bigr)}{\sin\Omega}\,q_0 + \frac{\sin(s\Omega)}{\sin\Omega}\,q_1, \qquad s \in [0, 1].$$

### 2.3 Euler-Angle Gimbal Lock Singularity

For $Z$-$Y$-$X$ (yaw–pitch–roll) Euler angles $(\psi, \theta, \phi)$, $R = R_z(\psi) R_y(\theta) R_x(\phi)$ maps Euler rates to body angular velocity $\omega_b = E(\theta, \phi)\,(\dot{\phi}, \dot{\theta}, \dot{\psi})^T$:

$$\omega_b = \begin{bmatrix} 1 & 0 & -\sin\theta \\ 0 & \cos\phi & \cos\theta\sin\phi \\ 0 & -\sin\phi & \cos\theta\cos\phi \end{bmatrix} \begin{bmatrix} \dot{\phi} \\ \dot{\theta} \\ \dot{\psi} \end{bmatrix}, \qquad \det E(\theta, \phi) = \cos\theta.$$

Inverting $E$ yields $\dot{\psi} = (\omega_{b,y}\sin\phi + \omega_{b,z}\cos\phi)\sec\theta$ and $\dot{\phi} = \omega_{b,x} + (\omega_{b,y}\sin\phi + \omega_{b,z}\cos\phi)\tan\theta$. At pitch $\theta = \pm\pi/2$, $\det E = \cos\theta = 0$: the outer yaw axis $z_s$ aligns collinearly with inner roll axis $x_b$, collapsing $\text{rank}(E)$ from $3$ to $2$ (**gimbal lock**). Physical orientation $R \in SO(3)$ remains nonsingular, yet finite body rates demand unbounded Euler rates ($\propto \sec\theta$). Because $SO(3) \cong \mathbb{RP}^3$ is non-homeomorphic to $\mathbb{R}^3$, every three-angle chart has a singularity.

## 3. Quantitative Scaling & Regime Comparison

| Representation | Parameters / Constraints | Topology & Singularity | Composition Cost | Integration Drift Mode | Primary Engineering Role |
| --- | --- | --- | --- | --- | --- |
| Rotation matrix $R \in SO(3)$ | $9$ / $6$ | Nonsingular; $1$-to-$1$ | $45$ FLOPs | Orthogonality loss ($R^T R \neq I_3$) | Frame transforms, Jacobians, inertia tensors |
| Unit quaternion $q \in S^3$ | $4$ / $1$ | Nonsingular; $2$-to-$1$ ($\pm q$) | $28$ FLOPs | Norm drift ($q \leftarrow q/\|q\|$) | Attitude EKF, SLERP, fast kinematics |
| Axis–angle $(\hat{\omega}, \theta)$ | $3$ / $0$ | Non-unique at $\theta = 0, 2\pi k$ | Trig conversion | Tangent linearization error | Screw axes, PoE chains, geodesic error |
| $Z$-$Y$-$X$ Euler $(\psi, \theta, \phi)$ | $3$ / $0$ | Gimbal lock at $\theta = \pm\pi/2$ | Trig chain | Rate blow-up $\propto \sec\theta$ | Operator display away from vertical pitch |

## 4. Worked Example: Rodrigues Rotation, Quaternion Rate, and Gimbal Amplification

1. **Rodrigues rotation and unit quaternion:** Rotate $p = (1.00, 0, 0)^T\text{ m}$ by $\theta = \pi/3\text{ rad}$ ($60^\circ$) about unit axis $\hat{u} = (0, 0.60, 0.80)^T$. With $\hat{u}\cdot p = 0$ and $\hat{u}\times p = (0, 0.80, -0.60)^T$:
   $$p' = \begin{bmatrix} 1 \\ 0 \\ 0 \end{bmatrix}\cos\frac{\pi}{3} + \begin{bmatrix} 0 \\ 0.80 \\ -0.60 \end{bmatrix}\sin\frac{\pi}{3} = \begin{bmatrix} 0.5000 \\ 0.6928 \\ -0.5196 \end{bmatrix}\text{ m}, \qquad \|p'\|_2 = 1.000\text{ m}.$$
   At half-angle $\theta/2 = \pi/6\text{ rad}$, $q_w = \cos(\pi/6) = 0.86603$ and $\mathbf{q}_v = (0, 0.3000, 0.4000)^T$ ($q_w^2 + \|\mathbf{q}_v\|_2^2 = 1.000$).
2. **Quaternion angular-velocity kinematics:** For $q = (0.50, 0.50, 0.50, 0.50)$ and body rate $\omega_b = (1.40, -0.60, 2.20)^T\text{ rad/s}$, $\dot{q} = \frac{1}{2}\,q \otimes (0, \omega_b)$ gives $\dot{q}_w = -\frac{1}{2}(0.70 - 0.30 + 1.10) = -0.750\text{ s}^{-1}$, $\mathbf{q}_v \times \omega_b = (1.40, -0.40, -1.00)^T$, and $\dot{\mathbf{q}}_v = \frac{1}{2}\bigl((0.70, -0.30, 1.10)^T + (1.40, -0.40, -1.00)^T\bigr) = (1.050, -0.350, 0.050)^T\text{ s}^{-1}$, verifying $q\cdot\dot{q} = 0$ and $\|\dot{q}\|_2 = \frac{1}{2}\|\omega_b\|_2 = 1.338\text{ s}^{-1}$.
3. **Gimbal-lock amplification:** At $\theta = 85^\circ$ ($\cos 85^\circ = 0.08716$) and $\phi = 0$, $\omega_{b,z} = 0.50\text{ rad/s}$ requires $\dot{\psi} = 5.74\text{ rad/s}$ ($11.5\times$ amplification), whereas $\|\dot{q}\|_2 = 0.25\text{ s}^{-1}$.

## 5. Model Breakdown & Hardware Confounders

- **Discrete integration drift:** Euler steps $q_{k+1} = q_k + \dot{q}_k T_s$ drift off $S^3$ by $O(\|\omega_b\|^2 T_s^2)$ per cycle, and $R_{k+1} = R_k(I + [\omega_b]_\times T_s)$ breaks orthogonality. Firmware must integrate on the Lie group ($q_{k+1} = q_k \otimes \exp(\frac{1}{2}\omega_b T_s)$) or renormalize $q \leftarrow q/\|q\|_2$ every tick.
- **Quaternion unwinding:** Because $\pm q$ encode the same pose, naive feedback on $q_{\text{des}} - q$ when $q_{\text{des}} \cdot q < 0$ rotates through $360^\circ - \theta$ instead of $\theta$; enforce hemisphere alignment ($q_0 \cdot q_1 \ge 0$).
- **Vibration-induced coning:** Out-of-phase dual-axis oscillation rectifies into third-axis rotation via $SO(3)$ non-commutativity, biasing single-sample gyro integration unless coning compensation is applied.
- **Scope boundary:** Rigid $SO(3)$ models neglect link torsion and bearing play, and provide no physical robot safety certification or operational qualification.
