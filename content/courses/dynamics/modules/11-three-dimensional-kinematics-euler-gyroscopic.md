# Three-Dimensional Rigid-Body Kinematics, Inertia Tensor, Principal Axes, and Euler Gyroscopic Equations

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Three-Dimensional Rotational Kinematics and Dynamic Unbalance

In three dimensions, finite spatial rotations do **not** commute—rotating a rigid body $90^\circ$ about $x$ then $90^\circ$ about $y$ yields a different final attitude than reversing the order—yet instantaneous angular velocity vectors add strictly linearly: $\boldsymbol{\omega} = \boldsymbol{\omega}_1 + \boldsymbol{\omega}_2$. Applying the Transport Theorem (Module 7) in a rotating frame $\mathcal{R}$ turning at $\boldsymbol{\Omega}$ yields absolute angular acceleration $\boldsymbol{\alpha} = \left.\frac{d\boldsymbol{\omega}}{dt}\right|_R + \boldsymbol{\Omega}\times\boldsymbol{\omega}$.

Unlike planar rotation about a symmetry axis, a 3D rigid body spinning about a non-principal axis has an angular momentum vector $\mathbf{H}_G$ that is **not parallel** to $\boldsymbol{\omega}$. As $\mathbf{H}_G$ sweeps around in space with the spinning body, $\dot{\mathbf{H}}_G = \boldsymbol{\omega}\times\mathbf{H}_G \neq \mathbf{0}$ demands a continuous rotating **dynamic bearing couple** even when the center of mass $G$ lies exactly on the shaft centerline (static balance without dynamic balance).

## 2. First-Principles Derivation: 3D Angular Momentum, Euler's Equations, Gyroscopic Precession, and Dzhanibekov Instability

### 2.1 Derivation of 3D Angular Momentum $\mathbf{H}_G = \mathbf{I}_G\boldsymbol{\omega}$

Integrate the moment of momentum of every mass element $dm$ at offset $\boldsymbol{\rho} = (x, y, z)$ from center of mass $G$ (where $\mathbf{v}_{\text{rel}} = \boldsymbol{\omega}\times\boldsymbol{\rho}$):

$$\mathbf{H}_G = \int_m \boldsymbol{\rho} \times \left(\boldsymbol{\omega} \times \boldsymbol{\rho}\right) dm.$$

Expand the vector triple product via the BAC–CAB identity $\boldsymbol{\rho}\times(\boldsymbol{\omega}\times\boldsymbol{\rho}) = \rho^2\boldsymbol{\omega} - (\boldsymbol{\rho}\cdot\boldsymbol{\omega})\boldsymbol{\rho}$, where $\rho^2 = x^2 + y^2 + z^2$:

$$H_{G,x} = \omega_x \int_m (y^2 + z^2)\,dm - \omega_y \int_m xy\,dm - \omega_z \int_m xz\,dm = I_{xx}\omega_x - P_{xy}\omega_y - P_{xz}\omega_z.$$

Writing the cyclic $y$ and $z$ components in matrix form yields the linear tensor relation $\mathbf{H}_G = \mathbf{I}_G\,\boldsymbol{\omega}$, where the symmetric inertia tensor $\mathbf{I}_G$ has positive diagonal moments $(I_{xx}, I_{yy}, I_{zz})$ and off-diagonal entries $I_{xy} = -P_{xy} = -\int xy\,dm$ (and cyclic $I_{xz}, I_{yz}$). For a dynamically unbalanced rotor spinning at $\boldsymbol{\omega} = \omega\hat{\mathbf{k}}'$ with nonzero $P_{xz} = \int xz\,dm$, $\mathbf{H}_G = -P_{xz}\omega\,\hat{\mathbf{i}}' + I_{zz}\omega\,\hat{\mathbf{k}}'$, requiring bearing couple $\mathbf{M}_{\text{dyn}} = \boldsymbol{\omega}\times\mathbf{H}_G = -P_{xz}\omega^2\,\hat{\mathbf{j}}'$ and dynamic bearing reactions $R_{\text{dyn}} = |P_{xz}|\omega^2 / L_b$.

### 2.2 Euler's Rotational Equations of Motion in Principal Body Axes

Because $\mathbf{I}_G$ is real and symmetric ($\mathbf{I}_G^T = \mathbf{I}_G$), the spectral theorem guarantees an orthonormal body-fixed triad of **principal axes** $(\hat{\mathbf{e}}_1, \hat{\mathbf{e}}_2, \hat{\mathbf{e}}_3)$ in which all products of inertia vanish and $\mathbf{I}_G = \operatorname{diag}(I_1, I_2, I_3)$ stays **constant in time** inside the body frame $\mathcal{B}$. Thus $\mathbf{H}_G = I_1\omega_1\hat{\mathbf{e}}_1 + I_2\omega_2\hat{\mathbf{e}}_2 + I_3\omega_3\hat{\mathbf{e}}_3$.

Apply the Transport Theorem to Newton–Euler's rotational law $\sum\mathbf{M}_G = \left.\frac{d\mathbf{H}_G}{dt}\right|_I$ using the body frame rotating at $\boldsymbol{\omega}$:

$$\sum \mathbf{M}_G = \left.\frac{d\mathbf{H}_G}{dt}\right|_B + \boldsymbol{\omega} \times \mathbf{H}_G.$$

Evaluating the component-wise cross product $\boldsymbol{\omega}\times\mathbf{H}_G = (I_3 - I_2)\omega_2\omega_3\hat{\mathbf{e}}_1 + (I_1 - I_3)\omega_3\omega_1\hat{\mathbf{e}}_2 + (I_2 - I_1)\omega_1\omega_2\hat{\mathbf{e}}_3$ yields **Euler's Equations of Motion**:

$$\sum M_1 = I_1\dot{\omega}_1 - (I_2 - I_3)\omega_2\omega_3,$$

$$\sum M_2 = I_2\dot{\omega}_2 - (I_3 - I_1)\omega_3\omega_1,$$

$$\sum M_3 = I_3\dot{\omega}_3 - (I_1 - I_2)\omega_1\omega_2.$$

Notice the nonlinear gyroscopic coupling terms $(I_j - I_k)\omega_j\omega_k$: even with zero external moments, spinning around two non-equal principal axes transfers angular velocity continuously into the third axis. In **torque-free motion** ($\sum\mathbf{M}_G = \mathbf{0}$), two exact first integrals survive simultaneously: rotational kinetic energy $T = \frac{1}{2}(I_1\omega_1^2 + I_2\omega_2^2 + I_3\omega_3^2)$ and squared angular momentum $|\mathbf{H}_G|^2 = I_1^2\omega_1^2 + I_2^2\omega_2^2 + I_3^2\omega_3^2$.

### 2.3 Steady Gyroscopic Precession ($\mathbf{M} = \boldsymbol{\Omega}_p \times \mathbf{H}$) vs. Torque-Free Nutation

Consider an axisymmetric rotor or gyroscope ($I_1 = I_2 = I_t$ transverse, $I_3 = I_a$ axial symmetry axis) spinning at rate $\omega_s$ about its symmetry axis $\hat{\mathbf{e}}_3$, which is held at constant nutation angle $\theta$ from the fixed vertical $\hat{\mathbf{K}}$ while precessing steadily around $\hat{\mathbf{K}}$ at angular rate $\omega_p$. Choose a precessing intermediate frame $\mathcal{P}$ whose axis $\hat{\mathbf{e}}_3$ stays aligned with the rotor spin axis and whose axis $\hat{\mathbf{e}}_1$ remains horizontal perpendicular to the vertical–spin plane (so $\mathcal{P}$ rotates at $\boldsymbol{\Omega}_p = \omega_p\hat{\mathbf{K}} = \omega_p\sin\theta\,\hat{\mathbf{e}}_2 + \omega_p\cos\theta\,\hat{\mathbf{e}}_3$).

Because the rotor is axisymmetric about $\hat{\mathbf{e}}_3$, its principal inertia components $(I_t, I_t, I_a)$ remain constant in frame $\mathcal{P}$! Total rotor angular velocity is $\boldsymbol{\omega} = \boldsymbol{\Omega}_p + \omega_s\hat{\mathbf{e}}_3 = \omega_p\sin\theta\,\hat{\mathbf{e}}_2 + (\omega_s + \omega_p\cos\theta)\hat{\mathbf{e}}_3$, giving constant components of $\mathbf{H}$ in frame $\mathcal{P}$:

$$\mathbf{H} = I_t\omega_p\sin\theta\,\hat{\mathbf{e}}_2 + I_a\left(\omega_s + \omega_p\cos\theta\right)\hat{\mathbf{e}}_3.$$

Because $\left.\frac{d\mathbf{H}}{dt}\right|_P = \mathbf{0}$ in steady precession ($\dot{\theta} = \dot{\omega}_p = \dot{\omega}_s = 0$), the Transport Theorem collapses to $\sum\mathbf{M} = \boldsymbol{\Omega}_p \times \mathbf{H}$, yielding the **exact steady-precession moment** purely along horizontal axis $\hat{\mathbf{e}}_1$:

$$M_1 = \left\{I_a\omega_s + (I_a - I_t)\omega_p\cos\theta\right\}\omega_p\sin\theta.$$

Two regimes separate cleanly from this exact relation:
- **Rapid-spin gyroscopic approximation ($\omega_s \gg \omega_p$) or horizontal spin ($\theta = 90^\circ$):** The second term vanishes, leaving $\mathbf{M} \approx \boldsymbol{\Omega}_p \times (I_a\boldsymbol{\omega}_s)$ with scalar magnitude $M = I_a \omega_s \omega_p \sin\theta$. Notice the counterintuitive right-hand-rule response: applying a torque about horizontal axis $\hat{\mathbf{e}}_1$ causes the spin axis to precess *orthogonally* toward the applied moment vector $\mathbf{M}$ rather than tipping in the plane of the force!
- **Torque-free precession ($M_1 = 0$, $\sin\theta \neq 0$):** Setting the bracket to zero gives $\omega_p = \frac{I_a\omega_s}{(I_t - I_a)\cos\theta}$, demonstrating that a thrown football or torque-free axisymmetric satellite naturally sweeps a steady precession cone even with zero external moment, whereas real tops launched with zero initial $\omega_p$ exhibit **nutation**—a rapid sinusoidal bobbing of $\theta(t)$ superimposed on steady precession at nutation frequency $\omega_{\text{nut}} \approx I_a\omega_s / I_t$.

### 2.4 Proof of the Dzhanibekov (Intermediate-Axis) Instability

Order the distinct principal inertias of an asymmetric torque-free rigid body as $I_1 < I_2 < I_3$. Test linear stability of steady rotation at $\Omega_0 > 0$ about the **intermediate axis** ($2$) by introducing small perturbations $\boldsymbol{\omega}(t) = (\epsilon_1(t),\, \Omega_0 + \epsilon_2(t),\, \epsilon_3(t))$ with $|\epsilon_k| \ll \Omega_0$. Substitute into torque-free Euler equations and drop quadratic $\mathcal{O}(\epsilon^2)$ products:

$$I_1\dot{\epsilon}_1 = (I_2 - I_3)\Omega_0\,\epsilon_3, \qquad I_2\dot{\epsilon}_2 \approx 0, \qquad I_3\dot{\epsilon}_3 = (I_1 - I_2)\Omega_0\,\epsilon_1.$$

Differentiate the first equation with respect to time and substitute $\dot{\epsilon}_3$ from the third:

$$\ddot{\epsilon}_1 = \frac{(I_2 - I_3)(I_1 - I_2)}{I_1 I_3}\,\Omega_0^2\,\epsilon_1 = +\frac{(I_3 - I_2)(I_2 - I_1)}{I_1 I_3}\,\Omega_0^2\,\epsilon_1 \equiv +\lambda^2\,\epsilon_1.$$

Because $I_1 < I_2 < I_3$, both differences $(I_3 - I_2) > 0$ and $(I_2 - I_1) > 0$ are strictly positive! Therefore the characteristic roots are real and opposite ($\pm \lambda$), with strictly positive exponential **Dzhanibekov growth rate**:

$$\lambda = \Omega_0\sqrt{\frac{(I_2 - I_1)(I_3 - I_2)}{I_1 I_3}} > 0.$$

Any microscopic perturbation grows exponentially as $e^{+\lambda t}$ until nonlinear coupling flips the body nearly $180^\circ$ repeatedly (the classic tennis-racket / wing-nut flip). Repeating the identical linearization about axis $1$ ($I_1 < I_2, I_3$) or axis $3$ ($I_3 > I_1, I_2$) yields a **negative** coefficient $-\omega_{\text{wob}}^2$ because the two inertia differences carry opposite signs—producing strictly bounded harmonic wobble ($\ddot{\epsilon} + \omega_{\text{wob}}^2\epsilon = 0$) and neutral Lyapunov stability!

## 3. Quantitative Scaling and Regime Comparison

| 3D Rotational Regime | Governing Equation | Stability / Frequency Scaling | Dominant Physical Mechanism | Breakdown / Non-Ideal Effect |
| --- | --- | --- | --- | --- |
| Dynamic rotor unbalance | $R_{\text{dyn}} = |P_{xz}|\omega^2 / L_b$ | Bearing loads scale as $\omega^2$ | Rotating cross-product $\boldsymbol{\omega}\times\mathbf{H}_G$ | Shaft flexibility triggers critical whirling speeds |
| Rapid-spin precession | $M = I_a\omega_s\omega_p\sin\theta$ | $\omega_p \propto M / (I_a\omega_s)$ | Orthogonal torque-to-precession deflection | Slow spin ($\omega_s \sim \omega_p$) adds $(I_a - I_t)\omega_p^2\cos\theta$ |
| Gyroscopic nutation | $\omega_{\text{nut}} \approx I_a\omega_s / I_t$ | Fast oscillation in $\theta(t)$ | Mismatch between launch $\omega_p$ and steady root | Pivot friction damps nutation into steady precession |
| Spin about $I_1$ or $I_3$ | $\ddot{\epsilon} + \omega_{\text{wob}}^2\epsilon = 0$ | Neutrally stable wobble | Conservation of $T$ and $|\mathbf{H}_G|$ | Internal energy dissipation destabilizes $I_1$ (Explorer 1!) |
| Spin about intermediate $I_2$ | $\ddot{\epsilon} - \lambda^2\epsilon = 0$ | Unstable; $\lambda = \Omega_0\sqrt{\frac{(I_2-I_1)(I_3-I_2)}{I_1 I_3}}$ | Saddle point on Poinsot energy–momentum intersection | Periodic nonlinear $180^\circ$ Dzhanibekov flips |

## 4. Worked Example: Steady Precession, Dynamic Unbalance, and Intermediate-Axis Growth

First, an axisymmetric flywheel ($I_a = 0.0500\text{ kg}\cdot\text{m}^2$) spins horizontally ($\theta = 90^\circ$) at $\omega_s = 100\text{ rad/s}$ while precessing steadily at $\omega_p = 3.00\text{ rad/s}$. The required horizontal torque is $M = I_a\omega_s\omega_p = 0.0500(100)(3.00) = 15.0\text{ N}\cdot\text{m}$.

Second, suppose two point masses $m_p = 0.40\text{ kg}$ each sit at opposite ends of a massless crossbar ($r = 0.25\text{ m}$) tilted at $\alpha_0 = 30.0^\circ$ to a vertical shaft spanning bearings $L_b = 0.80\text{ m}$ apart at $\omega = 50.0\text{ rad/s}$. The product of inertia is $|P_{xz}| = 2 m_p r^2 \sin\alpha_0\cos\alpha_0 = 2(0.40)(0.0625)(0.500)(0.8660) = 0.02165\text{ kg}\cdot\text{m}^2$, generating rotating dynamic bearing reactions:

$$R_{\text{dyn}} = \frac{|P_{xz}|\omega^2}{L_b} = \frac{0.02165(2500)}{0.80} = 67.66\text{ N}.$$

Third, a torque-free synthetic satellite with $(I_1, I_2, I_3) = (1.00, 2.00, 4.00)\text{ kg}\cdot\text{m}^2$ spun about intermediate axis $I_2$ at $\Omega_0 = 5.00\text{ rad/s}$ exhibits instability growth rate $\lambda = 5.00\sqrt{(1.00)(2.00)/(1.00 \times 4.00)} = 5.00/\sqrt{2} = 3.536\text{ s}^{-1}$ (amplifying small misalignment $e$-fold every $0.283\text{ s}$).

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 5.1 Model Breakdown and Experimental Confounders

1. **Internal energy dissipation destabilizes minimum-inertia spin ($I_1$):** Rigid-body Euler equations predict that spin about *both* $I_1$ and $I_3$ is stable. However, if a real spacecraft or rotor has flexible antennas or liquid fuel slosh that dissipates kinetic energy $T = H^2 / (2 I_{\text{eff}})$ while conserving $|\mathbf{H}|$, the body must drift toward the *minimum-energy* state—maximizing $I_{\text{eff}}$—so only **maximum-inertia ($I_3$) major-axis spin** stays asymptotically stable (the famous Explorer 1 satellite lesson).
2. **Precession-vs.-nutation sensor aliasing:** On a benchtop gyroscope with finite bearing friction, transient nutation $\theta(t)$ overlaps slow steady precession $\omega_p$; measuring only a short average torque or single-axis rate conflates nutation inertia $I_t\ddot{\theta}$ with steady precession $I_a\omega_s\omega_p$.
3. **Shaft flexibility and gyroscopic whirling:** Elastic shafts bend under dynamic unbalance couples $|P_{xz}|\omega^2$, causing critical speed splitting into forward and backward whirl modes that rigid-rotor models miss entirely.
4. **Two-plane balancing necessity:** Adding a single static trim weight eliminates center-of-mass eccentricity ($e = 0$) but can worsen $P_{xz}$; eliminating both static and dynamic bearing reactions always requires two axially separated correction planes.

### 5.2 Scope Boundaries

Euler equations above assume strictly rigid rotors without shaft flexibility, fluid slosh, or bearing clearance. Rotorcraft/machinery operational sign-offs, industrial turbine balancing certifications, and spacecraft quaternion attitude control laws are explicitly excluded.
