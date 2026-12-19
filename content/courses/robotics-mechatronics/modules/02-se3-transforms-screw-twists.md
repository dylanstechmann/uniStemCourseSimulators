# Homogeneous Transforms ($SE(3)$), Screw Twists, and Exponential Coordinates

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. The Special Euclidean Group $SE(3)$

Representing complete rigid-body pose combines orientation $R_{ab} \in SO(3)$ with origin translation $p_{ab} \in \mathbb{R}^3$ inside a $4 \times 4$ homogeneous matrix $T_{ab} \in SE(3)$:

$$T_{ab} = \begin{bmatrix} R_{ab} & p_{ab} \\ 0_{1 \times 3} & 1 \end{bmatrix}, \qquad T_{ab}^{-1} = T_{ba} = \begin{bmatrix} R_{ab}^T & -R_{ab}^T p_{ab} \\ 0_{1 \times 3} & 1 \end{bmatrix}.$$

Keeping the bottom row fixed at $[0, 0, 0, 1]$ separates points in $\mathbb{R}^3$ (augmented with $1$, $\tilde{p}_b = [p_b^T, 1]^T$) from free direction or velocity vectors (augmented with $0$, $\tilde{d}_b = [d_b^T, 0]^T$). Thus $T_{ab}\tilde{p}_b = [ (R_{ab}p_b + p_{ab})^T, 1 ]^T$ rotates and translates points, while $T_{ab}\tilde{d}_b$ rotates vectors without translation. Notice that $T_{ab}^{-1}$ expresses $-p_{ab}$ in frame $\{b\}$ via $-R_{ab}^T p_{ab}$ rather than negating $p_{ab}$ directly. Composition obeys $T_{ac} = T_{ab} T_{bc} = (R_{ab} R_{bc},\; R_{ab} p_{bc} + p_{ab})$, forming a six-dimensional non-abelian Lie group.

## 2. First-Principles Derivation

### 2.1 Spatial and Body Twists in $\mathfrak{se}(3)$

For a smooth pose trajectory $T_{sb}(t) = (R(t), p(t)) \in SE(3)$, right- or left-multiplying $\dot{T}_{sb}$ by $T_{sb}^{-1}$ defines the spatial and body $4 \times 4$ velocity matrices in the Lie algebra $\mathfrak{se}(3)$:

$$[\mathcal{V}_s] = \dot{T}_{sb} T_{sb}^{-1} = \begin{bmatrix} \dot{R} R^T & \dot{p} - \dot{R} R^T p \\ 0_{1 \times 3} & 0 \end{bmatrix} = \begin{bmatrix} [\omega_s]_\times & v_s \\ 0_{1 \times 3} & 0 \end{bmatrix},$$

$$[\mathcal{V}_b] = T_{sb}^{-1} \dot{T}_{sb} = \begin{bmatrix} R^T \dot{R} & R^T \dot{p} \\ 0_{1 \times 3} & 0 \end{bmatrix} = \begin{bmatrix} [\omega_b]_\times & v_b \\ 0_{1 \times 3} & 0 \end{bmatrix}.$$

Crucially, $v_s = \dot{p} - \omega_s \times p$ is not the body-origin velocity $\dot{p}$; it is the instantaneous linear velocity of the body-fixed point passing through the space origin $\{s\}$ at instant $t$, whereas $v_b = R^T \dot{p}$ is the body-origin velocity resolved into body axes. Stacking angular and linear components forms the 6D twist $\mathcal{V} = (\omega, v)^T \in \mathbb{R}^6$.

### 2.2 Chasles' Screw-Axis Exponential $e^{[\mathcal{S}]\theta}$

By **Chasles' theorem**, every rigid displacement $T \in SE(3)$ equals a rotation through $\theta$ about a fixed screw axis $\hat{\omega}$ passing through $q \in \mathbb{R}^3$ combined with axial translation $h\theta$, where helical pitch $h = (\omega \cdot v)/\|\omega\|_2^2$ has units of meters per radian. For $\|\hat{\omega}\|_2 = 1$, the normalized screw axis is:

$$\mathcal{S} = \begin{bmatrix} \hat{\omega} \\ v \end{bmatrix} = \begin{bmatrix} \hat{\omega} \\ -\hat{\omega} \times q + h\hat{\omega} \end{bmatrix}, \qquad [\mathcal{S}] = \begin{bmatrix} [\hat{\omega}]_\times & v \\ 0_{1 \times 3} & 0 \end{bmatrix}.$$

Pure revolute joints have $h = 0$ ($v = -\hat{\omega} \times q$); pure prismatic joints have $\omega = 0$, $\|\hat{v}\|_2 = 1$, and linear travel $\theta$.

Compute powers of $[\mathcal{S}]$ to derive $\exp([\mathcal{S}]\theta)$ from first principles:

$$[\mathcal{S}]^k = \begin{bmatrix} [\hat{\omega}]_\times^k & [\hat{\omega}]_\times^{k-1} v \\ 0_{1 \times 3} & 0 \end{bmatrix} \quad (k \ge 1).$$

Substituting into $I_4 + \sum_{k=1}^{\infty} \frac{\theta^k}{k!}[\mathcal{S}]^k$ yields top-left rotation $e^{[\hat{\omega}]_\times\theta}$ and top-right translation $p(\theta) = G(\theta)\,v$, where:

$$G(\theta) = \sum_{k=1}^{\infty} \frac{\theta^k}{k!}\,[\hat{\omega}]_\times^{k-1} = \int_0^\theta e^{[\hat{\omega}]_\times s}\,ds = I_3 \theta + \frac{\theta^2}{2!}[\hat{\omega}]_\times + \frac{\theta^3}{3!}[\hat{\omega}]_\times^2 + \frac{\theta^4}{4!}[\hat{\omega}]_\times^3 + \cdots$$

Applying $[\hat{\omega}]_\times^3 = -[\hat{\omega}]_\times$ and $[\hat{\omega}]_\times^4 = -[\hat{\omega}]_\times^2$ sums the trigonometric series cleanly:

$$G(\theta) = I_3\theta + (1 - \cos\theta)\,[\hat{\omega}]_\times + (\theta - \sin\theta)\,[\hat{\omega}]_\times^2, \qquad e^{[\mathcal{S}]\theta} = \begin{bmatrix} e^{[\hat{\omega}]_\times \theta} & G(\theta)\,v \\ 0_{1 \times 3} & 1 \end{bmatrix}.$$

Because $G(\theta)\hat{\omega} = \theta\hat{\omega}$ and $-G(\theta)[\hat{\omega}]_\times = I_3 - e^{[\hat{\omega}]_\times\theta}$, the translation evaluates geometrically to $p(\theta) = (I_3 - e^{[\hat{\omega}]_\times\theta})q + h\theta\,\hat{\omega}$. When $\omega = 0$ and $\|\hat{v}\|_2 = 1$, $[\mathcal{S}]^2 = 0$, so $e^{[\mathcal{S}]\theta} = \begin{bmatrix} I_3 & \hat{v}\theta \\ 0 & 1 \end{bmatrix}$. Inverting the map (the matrix logarithm on $SE(3)$) recovers $(\hat{\omega}, \theta)$ first from $R$ via Rodrigues' trace/skew equations and then solves the linear system $v = G^{-1}(\theta)\,p$, where:

$$G^{-1}(\theta) = \frac{1}{\theta}I_3 - \frac{1}{2}[\hat{\omega}]_\times + \left(\frac{1}{\theta} - \frac{1}{2}\cot\frac{\theta}{2}\right)[\hat{\omega}]_\times^2 \qquad (\theta \in (0, 2\pi)),$$

confirming that every finite rigid displacement admits an exact screw factorization up to the $2\pi$ periodicity of $SO(3)$.

### 2.3 Adjoint Velocity Transformation and Wrench Duality

Conjugating $[\mathcal{V}_b]$ by $T_{sb} = (R, p)$ relates spatial and body twists directly:

$$[\mathcal{V}_s] = \dot{T}_{sb} T_{sb}^{-1} = T_{sb}\left(T_{sb}^{-1}\dot{T}_{sb}\right)T_{sb}^{-1} = \begin{bmatrix} R[\omega_b]_\times R^T & -R[\omega_b]_\times R^T p + R v_b \\ 0_{1 \times 3} & 0 \end{bmatrix}.$$

Using $R[\omega_b]_\times R^T = [R\omega_b]_\times$ and $-[R\omega_b]_\times p = [p]_\times (R\omega_b)$ defines the $6 \times 6$ **adjoint matrix** $[\text{Ad}_{T_{sb}}]$:

$$\mathcal{V}_s = [\text{Ad}_{T_{sb}}]\,\mathcal{V}_b, \qquad [\text{Ad}_{T_{sb}}] = \begin{bmatrix} R_{sb} & 0_{3 \times 3} \\ [p_{sb}]_\times R_{sb} & R_{sb} \end{bmatrix}, \qquad [\text{Ad}_{T_{sb}}]^{-1} = [\text{Ad}_{T_{bs}}] = \begin{bmatrix} R_{sb}^T & 0_{3 \times 3} \\ -R_{sb}^T [p_{sb}]_\times & R_{sb}^T \end{bmatrix}.$$

Because $[\text{Ad}_{T_{ac}}] = [\text{Ad}_{T_{ab}}][\text{Ad}_{T_{bc}}]$, adjoint operators form a faithful group homomorphism from $SE(3)$ into $GL(6, \mathbb{R})$ with unit determinant everywhere. For a 6D spatial wrench $\mathcal{F} = (m, f)^T$, frame invariance of mechanical power $\mathcal{P} = \mathcal{F}^T \mathcal{V} = m^T\omega + f^T v$ yields:

$$\mathcal{F}_b^T \mathcal{V}_b = \mathcal{F}_s^T [\text{Ad}_{T_{sb}}]\,\mathcal{V}_b \quad \forall\,\mathcal{V}_b \quad \Longrightarrow \quad \mathcal{F}_b = [\text{Ad}_{T_{sb}}]^T \mathcal{F}_s,$$

giving $f_b = R_{sb}^T f_s$ and $m_b = R_{sb}^T(m_s + f_s \times p_{sb})$ (equivalently $m_s = R_{sb} m_b + p_{sb} \times (R_{sb} f_b)$).

## 3. Quantitative Scaling & Regime Comparison

| Screw / Motion Regime | Pitch $h = (\omega \cdot v)/\|\omega\|_2^2$ | Exponential Block $p(\theta) = G(\theta)\,v$ | Physical Mechanism | Kinematic Scaling Behavior |
| --- | --- | --- | --- | --- |
| Pure revolute joint | $h = 0$ | $(I_3 - R(\theta))\,q$ | Hinge, shoulder, elbow, wrist | Point travel bounded by $2\|q_\perp\|_2$ |
| Pure prismatic joint ($\omega = 0$) | $h \to \infty$ ($\|\hat{v}\|_2 = 1$) | $\hat{v}\,\theta$ | Linear rail, gantry, piston | Unbounded linear stroke $\propto \theta$ |
| General helical screw | $0 < |h| < \infty$ | $(I_3 - R(\theta))\,q + h\theta\hat{\omega}$ | Leadscrew, bolt, threaded tap | Axial advance $h\theta$ coupled to rotation |
| Small perturbation ($\|\theta\| \ll 1$) | Finite $h$ | $v\theta + \frac{1}{2}(\hat{\omega}\times v)\theta^2 + O(\theta^3)$ | Incremental Jacobian / EKF step | Linearization error scales as $O(\theta^2)$ |
| Wrench lever transport | Static ($\mathcal{V} = 0$) | Moment shift $\Delta m = p_{ab} \times f_a$ | Wrist F/T sensor to tool tip | Moment error grows linearly with $\|p_{ab}\|_2$ |

## 4. Worked Example: Point Mapping, Inverse Pose, and Screw Exponential

1. **Point map and inverse pose:** Let $T_{ab} \in SE(3)$ have $R_{ab} = R_z(\pi/2)$ and $p_{ab} = (0.40, -0.20, 0.15)^T\text{ m}$. Because $R_z(\pi/2)$ maps $(x, y, z)^T \mapsto (-y, x, z)^T$:
   - Body point $p_b = (0.30, 0.10, 0)^T\text{ m}$ maps to $p_a = (-0.10, 0.30, 0)^T + (0.40, -0.20, 0.15)^T = (0.30, 0.10, 0.15)^T\text{ m}$.
   - Inverse translation is $-R_{ab}^T p_{ab} = -R_z(-\pi/2)\,(0.40, -0.20, 0.15)^T = (0.20, 0.40, -0.15)^T\text{ m}$.
2. **Helical pitch and $SE(3)$ exponential:** For $\omega = (0, 0, 2.00)^T\text{ rad/s}$ and $v = (0.40, -0.60, 0.30)^T\text{ m/s}$, $h = (2.00 \times 0.30)/2.00^2 = 0.150\text{ m/rad}$. Next, take $\hat{\omega} = (0, 0, 1)^T$ through $q = (0.60, 0.20, 0)^T\text{ m}$ with pitch $h = 0.20\text{ m/rad}$, giving $v = -\hat{\omega}\times q + h\hat{\omega} = (0.20, -0.60, 0.20)^T$. Rotating by $\theta = \pi/3\text{ rad}$ yields:
   $$G(\pi/3) = \begin{bmatrix} 0.86603 & -0.50000 & 0 \\ 0.50000 & 0.86603 & 0 \\ 0 & 0 & 1.04720 \end{bmatrix}, \qquad p(\pi/3) = G(\pi/3)\,v = \begin{bmatrix} 0.4732 \\ -0.4196 \\ 0.2094 \end{bmatrix}\text{ m},$$
   with Euclidean norm $\|p(\pi/3)\|_2 = 0.6662\text{ m}$, matching $(I_3 - R_z(\pi/3))\,q + (0, 0, h\pi/3)^T$.

## 5. Model Breakdown & Hardware Confounders

- **Mixed-unit scaling in $\mathfrak{se}(3)$:** A 6D twist mixes angular rate ($\text{rad/s}$) and linear velocity ($\text{m/s}$), so norms $\|\mathcal{V}\|_2$ depend on an arbitrary characteristic length $L_{\text{char}}$ (switching meters to millimeters changes relative weighting by $10^6$).
- **Lever-arm F/T noise amplification:** In $[\text{Ad}_T]^T$, mounting a wrist F/T cell $\|p\| = 0.35\text{ m}$ behind the tool tip magnifies small force bias $\delta f$ into apparent tip torque error $\|p \times \delta f\|$.
- **Backlash, compliance, and scope boundary:** Ideal $SE(3)$ algebra omits radial bearing play, leadscrew lash, and elastic link bending under load, and conveys no physical robot safety certification or operational qualification.
