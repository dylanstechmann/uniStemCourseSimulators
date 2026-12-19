# Differential Kinematics: Geometric Jacobians, Manipulability, and Singularities

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. The Manipulator Differential Velocity Map

Differential kinematics establishes the instantaneous linear map between joint rates $\dot{q} \in \mathbb{R}^n$ and end-effector motion. In classical geometric form, end-effector linear velocity $v_{\text{tip}}$ and angular velocity $\omega_{\text{tip}}$ obey:

$$\begin{bmatrix} v_{\text{tip}} \\ \omega_{\text{tip}} \end{bmatrix} = \begin{bmatrix} J_v(q) \\ J_\omega(q) \end{bmatrix} \dot{q} = J_{\text{geo}}(q)\,\dot{q},$$

where revolute joint $i$ (unit axis $\hat{\omega}_i(q)$ passing through $p_i(q)$) contributes column $\bigl(\hat{\omega}_i \times (p_{\text{tip}} - p_i),\; \hat{\omega}_i\bigr)^T$, and prismatic joint $i$ (sliding along unit direction $\hat{u}_i(q)$) contributes $(\hat{u}_i,\; 0)^T$. In screw-theoretic coordinates, the same relationship connects $\dot{q}$ to the 6D spatial twist $\mathcal{V}_s = (\omega_s, v_s)^T = J_s(q)\,\dot{q}$ or body twist $\mathcal{V}_b = (\omega_b, v_b)^T = J_b(q)\,\dot{q}$.

## 2. First-Principles Derivation

### 2.1 Space Jacobian $J_s(\theta)$ from the Product of Exponentials

Differentiate the space-frame PoE forward kinematics $T(\theta) = e^{[\mathcal{S}_1]\theta_1} e^{[\mathcal{S}_2]\theta_2}\cdots e^{[\mathcal{S}_n]\theta_n} M$ using the product rule and right-multiply by $T(\theta)^{-1} = M^{-1} e^{-[\mathcal{S}_n]\theta_n}\cdots e^{-[\mathcal{S}_1]\theta_1}$:

$$[\mathcal{V}_s] = \dot{T} T^{-1} = \sum_{i=1}^n \left(e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_{i-1}]\theta_{i-1}}\right) [\mathcal{S}_i]\,\dot{\theta}_i \left(e^{[\mathcal{S}_i]\theta_i}\cdots e^{[\mathcal{S}_n]\theta_n} M\right) \left(M^{-1} e^{-[\mathcal{S}_n]\theta_n}\cdots e^{-[\mathcal{S}_1]\theta_1}\right).$$

Every distal exponential from $i$ to $n$ cancels its inverse identically, leaving pure matrix conjugation by the proximal prefix transform $T_{0,i-1}(\theta) = e^{[\mathcal{S}_1]\theta_1}\cdots e^{[\mathcal{S}_{i-1}]\theta_{i-1}}$:

$$[\mathcal{V}_s] = \sum_{i=1}^n \left(T_{0,i-1}\,[\mathcal{S}_i]\,T_{0,i-1}^{-1}\right)\dot{\theta}_i \quad \Longrightarrow \quad \mathcal{V}_s = J_s(\theta)\,\dot{\theta}, \qquad J_{s,i}(\theta) = \left[\text{Ad}_{T_{0,i-1}(\theta)}\right]\,\mathcal{S}_i,$$

with $J_{s,1} = \mathcal{S}_1$ fixed in space. Physically, column $J_{s,i}(\theta)$ is simply joint $i$'s instantaneous screw axis displaced by all upstream joints $1, \dots, i-1$ and expressed in the fixed space frame. Because $\mathcal{V}_s = [\text{Ad}_{T_{sb}(\theta)}]\,\mathcal{V}_b$ holds for every $\dot{\theta}$, the space and body Jacobians obey the exact similarity relation:

$$J_s(\theta) = \left[\text{Ad}_{T_{sb}(\theta)}\right]\,J_b(\theta), \qquad J_b(\theta) = \left[\text{Ad}_{T_{bs}(\theta)}\right]\,J_s(\theta).$$

Since $[\text{Ad}_{T_{sb}}]$ is everywhere invertible ($\det[\text{Ad}_T] = (\det R)^2 = +1$), $J_s(\theta)$, $J_b(\theta)$, and $J_{\text{geo}}(\theta)$ always share identical rank and identical kinematic singularities.

### 2.2 SVD Manipulability Ellipsoid and Yoshikawa Index

Let $J \in \mathbb{R}^{m \times n}$ ($m \le n$) have singular value decomposition $J = U \Sigma V^T$, where $U = [u_1, \dots, u_m] \in O(m)$, $V = [v_1, \dots, v_n] \in O(n)$, and $\Sigma$ carries nonnegative singular values $\sigma_1 \ge \sigma_2 \ge \dots \ge \sigma_m \ge 0$. Map the unit Euclidean ball of joint velocities $\|\dot{\theta}\|_2^2 = \dot{\theta}^T \dot{\theta} \le 1$ into task velocity space $v = J\dot{\theta}$. Assuming full row rank ($\sigma_m > 0$), the minimum-norm joint velocity achieving $v$ is $\dot{\theta} = J^T (J J^T)^{-1} v$, so $\|\dot{\theta}\|_2^2 \le 1$ becomes the **velocity manipulability ellipsoid**:

$$v^T \left(J J^T\right)^{-1} v \le 1 \quad \Longleftrightarrow \quad \sum_{k=1}^m \frac{\left(u_k^T v\right)^2}{\sigma_k^2} \le 1.$$

Thus the ellipsoid's principal semi-axes point along the left singular vectors $u_k$ with exact lengths $\sigma_k$. Because the volume of an $m$-dimensional ellipsoid is $c_m \prod_{k=1}^m \sigma_k$ (with geometric constant $c_m$ depending only on $m$) and the eigenvalues of $J J^T = U \Sigma \Sigma^T U^T$ are $\sigma_k^2$, **Yoshikawa's manipulability index** is:

$$w(\theta) = \sqrt{\det\bigl(J(\theta)\,J(\theta)^T\bigr)} = \prod_{k=1}^m \sigma_k.$$

For square manipulators ($m = n$), this simplifies directly to $w(\theta) = |\det J(\theta)|$.

### 2.3 Condition Number $\kappa(J)$, Velocity Amplification, and Planar 2R Spectrum

Ellipsoid volume $w(\theta)$ alone cannot detect severe anisotropy where one direction is overly agile ($\sigma_1 \gg 1$) while an orthogonal direction approaches collapse ($\sigma_m \ll 1$). The **Jacobian condition number** bounds worst-case relative velocity amplification when inverting $v = J\dot{\theta}$:

$$\kappa(J) = \frac{\sigma_{\max}(J)}{\sigma_{\min}(J)} \ge 1, \qquad \frac{\|\delta\dot{\theta}\|_2}{\|\dot{\theta}\|_2} \le \kappa(J)\,\frac{\|\delta v\|_2}{\|v\|_2}.$$

Along the weakest task direction $u_{\min}$, a unit desired velocity demands joint speed $\|\dot{\theta}\|_2 = 1/\sigma_{\min}$, which diverges to infinity as $\sigma_{\min} \to 0$ at any singularity ($\text{rank}(J) < m$). Conversely, $\kappa(J) = 1$ defines an **isotropic configuration** where the velocity ellipsoid is a perfect sphere.

For a planar 2R manipulator ($L_1, L_2$), factoring out the base rotation gives $J(q) = R_z(q_1)\,J_0(q_2)$, where:

$$J_0(q_2) = \begin{bmatrix} -L_2 \sin q_2 & -L_2 \sin q_2 \\ L_1 + L_2 \cos q_2 & L_2 \cos q_2 \end{bmatrix}, \qquad \det J(q) = L_1 L_2 \sin q_2.$$

Because $R_z(q_1)$ is orthogonal, the singular values depend solely on elbow angle $q_2$ through the eigenvalues of the $2 \times 2$ Gram matrix $G_J = J_0^T J_0$:

$$G_J = \begin{bmatrix} L_1^2 + L_2^2 + 2 L_1 L_2 \cos q_2 & L_2^2 + L_1 L_2 \cos q_2 \\ L_2^2 + L_1 L_2 \cos q_2 & L_2^2 \end{bmatrix}.$$

Its trace and determinant are $\text{tr}(G_J) = L_1^2 + 2 L_2^2 + 2 L_1 L_2 \cos q_2$ and $\det(G_J) = L_1^2 L_2^2 \sin^2 q_2$, yielding closed-form squared singular values:

$$\sigma_{\max,\min}^2 = \frac{\text{tr}(G_J) \pm \sqrt{\text{tr}(G_J)^2 - 4\det(G_J)}}{2}, \qquad \kappa(J) = \frac{\sigma_{\max}}{\sigma_{\min}}.$$

Setting $G_J = c I_2$ for perfect isotropy ($\kappa = 1$) requires the off-diagonal entry to vanish ($\cos q_2 = -L_2/L_1$) and the diagonal entries to match ($L_1^2 + L_2^2 - 2 L_2^2 = L_2^2 \implies L_1 = \sqrt{2}\,L_2$, $q_2 = \pm 135^\circ$). Hence an equal-link arm ($L_1 = L_2$) can NEVER achieve $\kappa(J) = 1$; even at $q_2 = 90^\circ$ where $w = L^2$ is maximized, $\sigma_{\max}/\sigma_{\min} = (3 + \sqrt{5})/2 \approx 2.618$ (the squared golden ratio).

## 3. Quantitative Scaling & Regime Comparison

| Kinematic Regime | Singular Value Signature | Condition Number $\kappa(J)$ | Physical Velocity & Static Force Consequence | Classical Example |
| --- | --- | --- | --- | --- |
| Isotropic point | $\sigma_1 = \sigma_2 = \dots = \sigma_m$ | $\kappa(J) = 1$ | Uniform velocity and force sensitivity in all directions | Planar 2R with $L_1 = \sqrt{2} L_2$ at $q_2 = \pm 135^\circ$ |
| Well-conditioned workspace | $\sigma_{\min}$ moderate, $w$ near peak | $1 < \kappa(J) \lesssim 5$ | Bounded joint speeds and clean numerical IK convergence | 2R arm around $q_2 \in [60^\circ, 135^\circ]$ |
| Near-singular boundary | $\sigma_{\min} \ll \sigma_{\max}$ | $\kappa(J) \gtrsim 10\text{–}100$ | Radial speed commands demand huge $\dot{q} \propto 1/\sigma_{\min}$ | 2R elbow approaching $q_2 \to 0$ or $\pi$ |
| Exact singularity | $\sigma_{\min} = 0$, $w = 0$ | $\kappa(J) \to \infty$ | Lost velocity DOF in $\text{null}(J^T)$; infinite structural force gain | Wrist pitch $q_5 = 0$; shoulder over waist $z_1$ |
| Redundant arm ($n > m$) | $n - m$ zero right-singular modes | Computed over $m$ task modes | Nonzero $\text{null}(J)$ permits posture optimization around singularities | 7-DOF anthropomorphic manipulator |

## 4. Worked Example: Planar 2R Manipulability, Tip Velocity, and Condition Number

Consider a planar 2R arm with $L_1 = 0.50\text{ m}$ and $L_2 = 0.40\text{ m}$:

1. **Manipulability and tip velocity at $q_1 = 0$, $q_2 = \pi/3\text{ rad}$ ($60^\circ$):**
   - Yoshikawa index: $w = |\det J| = 0.50 \times 0.40 \times \sin(\pi/3) = 0.1732\text{ m}^2$ (versus peak $0.200\text{ m}^2$ at $q_2 = \pi/2$).
   - With $\dot{q}_1 = 1.20\text{ rad/s}$ and $\dot{q}_2 = -0.50\text{ rad/s}$ ($\dot{q}_1 + \dot{q}_2 = 0.70\text{ rad/s}$):
     $$v_x = -0.40\sin\frac{\pi}{3}\,(0.70) = -0.2425\text{ m/s}, \qquad v_y = 0.50(1.20) + 0.40\cos\frac{\pi}{3}\,(0.70) = 0.7400\text{ m/s}.$$
2. **Exact condition number degradation at $q_2 = \pi/6\text{ rad}$ ($30^\circ$):** Even though $w = 0.200 \times 0.50 = 0.100\text{ m}^2$ remains half of peak, the Gram invariants are:
   $$\text{tr}(G_J) = 0.50^2 + 2(0.40)^2 + 2(0.50)(0.40)\cos\frac{\pi}{6} = 0.25 + 0.32 + 0.34641 = 0.91641\text{ m}^2,$$
   $$\det(G_J) = (0.100)^2 = 0.01000\text{ m}^4.$$
   Solving the quadratic gives $\sigma_{\max}^2 = 0.90536\text{ m}^2$ ($\sigma_{\max} = 0.9515\text{ m/rad}$) and $\sigma_{\min}^2 = 0.01105\text{ m}^2$ ($\sigma_{\min} = 0.1051\text{ m/rad}$), so $\kappa(J) = 0.9515 / 0.1051 = 9.054$. Commanding a $0.30\text{ m/s}$ radial velocity along $u_{\min}$ already requires $\|\dot{q}\|_2 = 0.30 / 0.1051 = 2.85\text{ rad/s}$—over nine times the joint speed needed along $u_{\max}$.

## 5. Model Breakdown & Hardware Confounders

- **Dimensional inhomogeneity of full $6 \times n$ Jacobians:** Stacking translational rows ($\text{m/rad}$) with rotational rows (dimensionless) makes singular values and $\kappa(J)$ depend on length units (meters vs. centimeters). Rigorous 6D conditioning separates $J_v$ and $J_\omega$ or scales translational rows by a physical characteristic length $L_{\text{char}}$ (such as tool radius).
- **Actuator velocity-cap anisotropy:** The Euclidean ball $\|\dot{q}\|_2 \le 1$ assumes identical joint speed limits and ignores gear ratios. Real robots have rectangular box constraints $|\dot{q}_i| \le \dot{q}_{i,\max}$, requiring a weighted Jacobian $\tilde{J} = J\,\text{diag}(\dot{q}_{1,\max}, \dots, \dot{q}_{n,\max})$ to reflect true velocity polyhedra.
- **Dynamic inertia and hard stops near singularities:** Purely kinematic manipulability ignores configuration-dependent link inertia (which shifts peak acceleration axes in the dynamic manipulability ellipsoid) and ignores mechanical joint stops that truncate theoretically reachable branches. No physical safeguarding or robot safety certification is implied by kinematic conditioning metrics.
