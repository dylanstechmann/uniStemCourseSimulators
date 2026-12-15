# Case Analysis: Model Discrimination and Parameter Identifiability in Synthetic Mechanical Systems

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Non-Uniqueness and Parameter Degeneracies in Single-Point Measurements

Matching one scalar measurement at a single operating condition does not uniquely identify a dynamical model's internal physical parameters. Three canonical degeneracies arise across engineering dynamics:
1. **Stiffness–damping degeneracy in forced SDOF response:** Measuring a single steady-state displacement amplitude $X(\omega_1)$ at one excitation frequency $\omega_1$ constrains only the single scalar combination $\sqrt{(k - m\omega_1^2)^2 + (c\omega_1)^2} = F_0 / X(\omega_1)$. Pairs $(k_1, c_1)$ and $(k_2, c_2)$ with higher stiffness and lower damping—or vice versa—can match the exact same $X(\omega_1)$ while behaving very differently near resonance or in transmissibility.
2. **Rolling-inertia vs. friction degeneracy:** Observing a single linear speed $v_G$ after rolling down height $h$ cannot separate centroidal inertia $I_G$ from kinetic friction loss $\mu_k$ unless angular velocity $\omega$ (confirming $v_G = \omega R$) or slip distance is also measured.
3. **Gyroscopic spin–inertia degeneracy:** A single steady precession torque measurement $M = I_a\omega_s\omega_p$ identifies only the angular-momentum product $I_a\omega_s$, never $I_a$ and $\omega_s$ separately without an independent tachometer or inertia swing test.

## 2. Designing Orthogonal Perturbations to Break Degeneracies

Breaking model degeneracy requires **orthogonal perturbations** that probe distinct functional sensitivities:
- **Sweeping frequency across $\omega_n$ and measuring phase $\phi$:** Changing $\omega$ moves $(k - m\omega^2)$ through zero at $\omega = \omega_n = \sqrt{k/m}$ (where $\phi = 90^\circ$), decoupling $k$ from $c$, while the resonance peak height $F_0/(c\omega_n)$ or free-decay logarithmic decrement $\delta$ isolates $\zeta$.
- **Measuring transmissibility $T_R$ alongside amplitude $X$:** In the isolation band ($r > \sqrt{2}$), a higher-damping mount exhibits noticeably larger $T_R$ even if its displacement amplitude $X$ matches a stiffer, lightly damped mount.
- **Multi-geometry / rate checks:** Verifying $v_G / \omega = R$ separates pure rolling from slip, and measuring spin speed $\omega_s$ directly breaks the $I_a\omega_s$ gyroscopic product.

## 3. Worked Example: Separating Two Synthetic SDOF Isolators ($M_1$ vs. $M_2$)

Consider two synthetic mounts of identical mass $m = 20.0\text{ kg}$ under harmonic force $F_0 = 50.0\text{ N}$:
- **Model $M_1$:** $k_1 = 8000\text{ N/m}$ ($\omega_{n,1} = 20.00\text{ rad/s}$), $\zeta_1 = 0.15$.
- **Model $M_2$:** $k_2 = 9000\text{ N/m}$ ($\omega_{n,2} = 21.213\text{ rad/s}$), $\zeta_2 = 0.10$.

At $\omega = 30.0\text{ rad/s}$ ($r_1 = 1.500$, $r_2 = 1.4142$):
1. **Displacement amplitudes:**
   $$X_1 = \frac{50.0/8000}{\sqrt{(1 - 1.50^2)^2 + (0.450)^2}} = \frac{6.250\text{ mm}}{1.3285} = 4.704\text{ mm},$$
   $$X_2 = \frac{50.0/9000}{\sqrt{(1 - 1.4142^2)^2 + (0.28284)^2}} = \frac{5.556\text{ mm}}{1.0392} = 5.346\text{ mm}.$$
2. **Transmissibilities:** $T_{R,1} = \frac{\sqrt{1 + 0.450^2}}{1.3285} = 0.8254$ whereas $T_{R,2} = \frac{\sqrt{1 + 0.28284^2}}{1.0392} = 1.0000$ (sitting right on the $r = \sqrt{2}$ crossover!). Stepping $\omega$ across $20\text{–}22\text{ rad/s}$ and checking phase $\phi = 90^\circ$ cleanly distinguishes $\omega_{n,1}$ from $\omega_{n,2}$ and $\zeta_1$ from $\zeta_2$.

## 4. Model Assumptions and Scope Boundaries

Identifiability checks here evaluate noise-free synthetic algebraic models. Real experimental system identification requires spectral coherence, sensor-noise covariance analysis, and formal uncertainty quantification, and nothing in this case study constitutes industrial hardware certification or safety approval.
