# Euler-Lagrange Manipulator Dynamics: Inertia Matrix, Coriolis, and Gravity Terms

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Rigid-Body Energy Formulation for Serial Chains

Whereas kinematics describes feasible motion geometry, manipulator dynamics governs the joint actuator torques $\tau \in \mathbb{R}^n$ needed to produce accelerations $\ddot{q}$ against link inertia, velocity-dependent centrifugal and Coriolis coupling, and gravitational loading. For an $n$-link open chain whose link $i$ has mass $m_i$, center-of-mass Jacobian $J_{v,i}(q)$, angular Jacobian $J_{\omega,i}(q)$, rotation $R_i(q)$, and body-frame centroidal inertia tensor $\mathcal{I}_i$, summing translational and rotational kinetic energies yields a quadratic form in joint velocity $\dot{q}$:

$$K(q, \dot{q}) = \frac{1}{2}\dot{q}^T M(q)\,\dot{q} = \frac{1}{2}\sum_{j=1}^n \sum_{k=1}^n M_{jk}(q)\,\dot{q}_j \dot{q}_k,$$

$$M(q) = \sum_{i=1}^n \left(m_i J_{v,i}(q)^T J_{v,i}(q) + J_{\omega,i}(q)^T R_i(q)\,\mathcal{I}_i\,R_i(q)^T J_{\omega,i}(q)\right).$$

Because kinetic energy is strictly positive for any nonzero $\dot{q}$, the mass/inertia matrix $M(q) \in \mathbb{R}^{n \times n}$ is symmetric and uniformly positive definite ($M(q) = M(q)^T \succ 0$) everywhere. Total gravitational potential energy depends purely on configuration $q$ via link center-of-mass positions $p_{c,i}(q)$ and gravity vector $\mathbf{g}_0$:

$$P(q) = -\sum_{i=1}^n m_i\,\mathbf{g}_0^T p_{c,i}(q).$$

## 2. First-Principles Derivation

### 2.1 Euler–Lagrange Equations and the Canonical Manipulator Equation

Form the Lagrangian $\mathcal{L}(q, \dot{q}) = K(q, \dot{q}) - P(q)$. For each generalized coordinate $q_i$ ($i = 1, \dots, n$) driven by generalized actuator torque $\tau_i$, Hamilton's variational principle yields the **Euler–Lagrange equations**:

$$\frac{d}{dt}\left(\frac{\partial \mathcal{L}}{\partial \dot{q}_i}\right) - \frac{\partial \mathcal{L}}{\partial q_i} = \tau_i.$$

Evaluate each partial derivative explicitly using symmetry $M_{ij} = M_{ji}$:

$$\frac{\partial \mathcal{L}}{\partial \dot{q}_i} = \frac{\partial K}{\partial \dot{q}_i} = \sum_{j=1}^n M_{ij}(q)\,\dot{q}_j, \qquad \frac{\partial \mathcal{L}}{\partial q_i} = \frac{1}{2}\sum_{j=1}^n \sum_{k=1}^n \frac{\partial M_{jk}}{\partial q_i}\,\dot{q}_j \dot{q}_k - \frac{\partial P}{\partial q_i}.$$

Differentiating the generalized momentum $\sum_j M_{ij}(q)\,\dot{q}_j$ with respect to time applies both the product rule and the chain rule $\dot{M}_{ij} = \sum_{k=1}^n \frac{\partial M_{ij}}{\partial q_k}\dot{q}_k$:

$$\frac{d}{dt}\left(\frac{\partial \mathcal{L}}{\partial \dot{q}_i}\right) = \sum_{j=1}^n M_{ij}(q)\,\ddot{q}_j + \sum_{j=1}^n \sum_{k=1}^n \frac{\partial M_{ij}}{\partial q_k}\,\dot{q}_j \dot{q}_k.$$

Symmetrizing the double sum in indices $(j, k)$ splits $\frac{\partial M_{ij}}{\partial q_k}\dot{q}_j\dot{q}_k = \frac{1}{2}\left(\frac{\partial M_{ij}}{\partial q_k} + \frac{\partial M_{ik}}{\partial q_j}\right)\dot{q}_j\dot{q}_k$. Substituting into the Euler–Lagrange equation and defining gravitational torque $g_i(q) = \frac{\partial P}{\partial q_i}$ yields:

$$\sum_{j=1}^n M_{ij}(q)\,\ddot{q}_j + \sum_{j=1}^n \sum_{k=1}^n c_{ijk}(q)\,\dot{q}_j \dot{q}_k + g_i(q) = \tau_i,$$

where the **Christoffel symbols of the first kind** are:

$$c_{ijk}(q) = \frac{1}{2}\left(\frac{\partial M_{ij}}{\partial q_k} + \frac{\partial M_{ik}}{\partial q_j} - \frac{\partial M_{jk}}{\partial q_i}\right).$$

Defining matrix entries $C_{ij}(q, \dot{q}) = \sum_{k=1}^n c_{ijk}(q)\,\dot{q}_k$ writes the full $n$-DOF dynamics compactly as the **manipulator equation**:

$$M(q)\,\ddot{q} + C(q, \dot{q})\,\dot{q} + g(q) = \tau.$$

Terms with $j = k$ ($\dot{q}_j^2$) are **centrifugal torques** (radial outward pull on outer links), while cross terms with $j \neq k$ ($\dot{q}_j \dot{q}_k$) are **Coriolis coupling torques** arising when an inner joint rotates while an outer joint changes radial inertia.

### 2.2 Proof of Skew-Symmetry of $\dot{M} - 2C$ and Mechanical Passivity

Although many distinct matrices $C(q, \dot{q})$ generate the same vector $C(q, \dot{q})\dot{q}$, the Christoffel factorization guarantees a decisive structural property used in Lyapunov stability proofs. Define $N(q, \dot{q}) = \dot{M}(q) - 2 C(q, \dot{q})$ and evaluate entry $N_{ij}$ directly:

$$N_{ij} = \dot{M}_{ij} - 2 C_{ij} = \sum_{k=1}^n \frac{\partial M_{ij}}{\partial q_k}\dot{q}_k - \sum_{k=1}^n \left(\frac{\partial M_{ij}}{\partial q_k} + \frac{\partial M_{ik}}{\partial q_j} - \frac{\partial M_{jk}}{\partial q_i}\right)\dot{q}_k = \sum_{k=1}^n \left(\frac{\partial M_{jk}}{\partial q_i} - \frac{\partial M_{ik}}{\partial q_j}\right)\dot{q}_k.$$

Swapping indices $i \leftrightarrow j$ negates the bracket identically ($N_{ji} = -N_{ij}$), proving that $N(q, \dot{q}) = \dot{M}(q) - 2C(q, \dot{q})$ is strictly **skew-symmetric** ($N^T = -N$), so $x^T(\dot{M} - 2C)x = 0$ for every vector $x \in \mathbb{R}^n$.

Now differentiate total mechanical energy $H = K + P = \frac{1}{2}\dot{q}^T M(q)\dot{q} + P(q)$ along any trajectory of the manipulator equation:

$$\dot{H} = \dot{q}^T M\ddot{q} + \frac{1}{2}\dot{q}^T \dot{M}\dot{q} + \dot{q}^T g(q) = \dot{q}^T\bigl(\tau - C\dot{q} - g\bigr) + \frac{1}{2}\dot{q}^T \dot{M}\dot{q} + \dot{q}^T g = \dot{q}^T \tau + \frac{1}{2}\dot{q}^T\bigl(\dot{M} - 2C\bigr)\dot{q} = \dot{q}^T \tau.$$

Integrating over $[0, T]$ gives $H(T) - H(0) = \int_0^T \dot{q}^T \tau\,dt$, proving **passivity** of the rigid manipulator map $\tau \mapsto \dot{q}$: Coriolis and centrifugal forces perform zero net work and can neither create nor dissipate energy.

### 2.3 Explicit Planar 2R Christoffel Derivation

For a planar 2R arm ($m_1, L_1, l_{c1}, I_1$; $m_2, L_2, l_{c2}, I_2$), set $\alpha = I_1 + m_1 l_{c1}^2 + I_2 + m_2(L_1^2 + l_{c2}^2)$, $\beta = m_2 L_1 l_{c2}$, and $\delta = I_2 + m_2 l_{c2}^2$. Then $M_{11}(q_2) = \alpha + 2\beta\cos q_2$, $M_{12}(q_2) = M_{21}(q_2) = \delta + \beta\cos q_2$, and $M_{22} = \delta$. Since $M$ depends only on $q_2$, let $h(q_2) = -\beta\sin q_2$. Computing the Christoffel symbols gives $c_{112} = c_{121} = c_{122} = h$ and $c_{211} = -h$ (all other $c_{ijk} = 0$), yielding:

$$C(q, \dot{q}) = \begin{bmatrix} h\dot{q}_2 & h(\dot{q}_1 + \dot{q}_2) \\ -h\dot{q}_1 & 0 \end{bmatrix}, \qquad C(q, \dot{q})\dot{q} = \begin{bmatrix} h(2\dot{q}_1\dot{q}_2 + \dot{q}_2^2) \\ -h\dot{q}_1^2 \end{bmatrix}.$$

Direct subtraction verifies:

$$\dot{M} - 2C = \begin{bmatrix} 2h\dot{q}_2 & h\dot{q}_2 \\ h\dot{q}_2 & 0 \end{bmatrix} - \begin{bmatrix} 2h\dot{q}_2 & 2h(\dot{q}_1 + \dot{q}_2) \\ -2h\dot{q}_1 & 0 \end{bmatrix} = \begin{bmatrix} 0 & -(2h\dot{q}_1 + h\dot{q}_2) \\ 2h\dot{q}_1 + h\dot{q}_2 & 0 \end{bmatrix},$$

which is strictly skew-symmetric for every state $(q, \dot{q})$! Notice also a second foundational structural property: although the manipulator equation is strongly nonlinear in joint angles $q$ and quadratic in joint velocities $\dot{q}$, every term $M(q)\ddot{q} + C(q, \dot{q})\dot{q} + g(q)$ is **strictly linear in the physical inertial parameters** $\pi_i = (m_i,\; m_i p_{c,i},\; \mathcal{I}_i)$ when expressed about link frames:

$$M(q)\,\ddot{q} + C(q, \dot{q})\,\dot{q} + g(q) = Y(q, \dot{q}, \ddot{q})\,\pi.$$

This regressor linearity allows least-squares system identification of unknown payload parameters from joint-torque and encoder trajectories and underlies adaptive robot control laws. Meanwhile, in high-rate embedded firmware ($1\text{–}4\text{ kHz}$), engineers evaluate the identical inverse dynamics in $O(n)$ arithmetic operations via the **Recursive Newton–Euler Algorithm (RNEA)**—propagating velocities and accelerations outward from base to tip and wrench balances inward from tip to base—rather than expanding symbolic $O(n^4)$ Christoffel sums.

## 3. Quantitative Scaling & Regime Comparison

| Dynamic Term | Velocity / Acceleration Scaling | Dominant Operating Regime | Energy / Passivity Role | Control Implication |
| --- | --- | --- | --- | --- |
| Inertial torque $M(q)\ddot{q}$ | Linear in $\ddot{q}$; varies with $\cos q_2$ | Fast point-to-point slews & reversals | Stores/releases kinetic energy $K$ | Shifts loop natural frequency $\propto M^{-1/2}$ |
| Centrifugal torque $c_{ijj}\dot{q}_j^2$ | Quadratic in joint rate ($\propto \dot{q}^2$) | High-speed continuous waist/shoulder swings | Gyroscopic / workless inside $\dot{M}-2C$ | Uncompensated outward elbow pull at high speed |
| Coriolis torque $c_{ijk}\dot{q}_j\dot{q}_k$ | Bilinear cross-axis velocity ($\dot{q}_j\dot{q}_k$) | Simultaneous multi-joint slewing | Transfers kinetic energy between links | Causes cross-axis path deviation without feedforward |
| Gravity torque $g(q)$ | Independent of $\dot{q}, \ddot{q}$ | Low-speed holding & horizontal reach | Conservative potential $P(q)$ | Causes steady PD droop; dominates thermal RMS load |
| Formulation cost (Lagrangian vs. RNEA) | $O(n^4)$ symbolic vs. $O(n)$ recursive | Analytical insight vs. real-time $1\text{ kHz}$ loop | Identical equations of motion | Use Euler–Lagrange for proofs; RNEA in firmware |

## 4. Worked Example: Planar 2R Inertia, Gravity, and Christoffel Coupling Torques

Consider a planar 2R arm with $m_1 = 2.0\text{ kg}$, $L_1 = 0.50\text{ m}$, $l_{c1} = 0.25\text{ m}$, $I_1 = 0.040\text{ kg}\cdot\text{m}^2$, and $m_2 = 1.5\text{ kg}$, $L_2 = 0.40\text{ m}$, $l_{c2} = 0.20\text{ m}$, $I_2 = 0.020\text{ kg}\cdot\text{m}^2$, giving coupling constant $\beta = m_2 L_1 l_{c2} = 1.5(0.50)(0.20) = 0.150\text{ kg}\cdot\text{m}^2$:

1. **Inertia and gravity at $q_1 = 0$, $q_2 = \pi/2\text{ rad}$ ($\cos q_2 = 0$, $\sin q_2 = 1$):**
   - $M_{11}(\pi/2) = 0.040 + 2.0(0.25^2) + 0.020 + 1.5(0.50^2 + 0.20^2) = 0.6200\text{ kg}\cdot\text{m}^2$, $M_{12}(\pi/2) = 0.020 + 1.5(0.20^2) = 0.0800\text{ kg}\cdot\text{m}^2$.
   - $g_1(0, \pi/2) = (2.0 \times 0.25 + 1.5 \times 0.50)(9.81)\cos(0) = 12.263\text{ N}\cdot\text{m}$.
   - Elbow centrifugal torque at $\dot{q}_1 = 2.00\text{ rad/s}$: $(C\dot{q})_2 = -h\dot{q}_1^2 = +0.150(1)(4.00) = 0.600\text{ N}\cdot\text{m}$.
2. **Shoulder Coriolis + centrifugal torque at $q_2 = \pi/3\text{ rad}$ ($\sin q_2 = 0.86603$), $\dot{q}_1 = 2.00\text{ rad/s}$, $\dot{q}_2 = -1.50\text{ rad/s}$:**
   $$h = -0.150\sin\frac{\pi}{3} = -0.12990\text{ kg}\cdot\text{m}^2, \qquad 2\dot{q}_1\dot{q}_2 + \dot{q}_2^2 = 2(2.00)(-1.50) + (-1.50)^2 = -3.75\text{ rad}^2/\text{s}^2,$$
   $$(C\dot{q})_1 = h(2\dot{q}_1\dot{q}_2 + \dot{q}_2^2) = (-0.12990)(-3.75) = +0.4871\text{ N}\cdot\text{m}.$$

## 5. Model Breakdown & Hardware Confounders

- **Reflected motor-rotor dominance:** In high-ratio geared industrial arms ($N \sim 50\text{–}120$), diagonal rotor inertia $N^2 J_m$ often dwarfs configuration-varying off-diagonal link coupling $M_{ij}(q)$, making axes behave nearly decoupled dynamically while introducing nonlinear gearbox friction.
- **Unmodeled joint friction and compliance:** Coulomb breakaway stiction, Stribeck velocity softening, and harmonic-drive torsional spring modes ($k_j$) violate ideal rigid-body passivity and create non-collocated vibration modes between motor encoder and link tip.
- **Payload uncertainty and inertia identification:** Real payloads alter $m_n$, $p_{c,n}$, and $\mathcal{I}_n$ linearly in dynamic regressor parameters, but full parameter identification requires persistently exciting multi-axis trajectories rather than low-speed moves. No physical robot safety certification is implied.
