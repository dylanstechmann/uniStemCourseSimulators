# Cumulative Quantitative Synthesis: Coupled Kinematics, Kinetics, Impact, and Vibration Limits

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. End-to-End Conservation and Dynamical Auditing

Complex mechanical systems rarely obey a single isolated formula; instead, sequential events transition across impact, constrained rigid-body swing, rotating-frame forces, and steady-state vibration isolation. A disciplined dynamics audit chains the exact governing law appropriate to each interval while checking units, signs, and asymptotic limiting cases:
1. **Impulsive interval ($\Delta t \to 0$):** Finite weights and springs contribute zero impulse; apply linear or angular momentum conservation ($\mathbf{H}_O$ about a fixed pivot) together with coefficient of restitution $e$, never mechanical energy conservation unless $e = 1$ and constraints do zero work.
2. **Finite post-impact swing:** Once smooth constraints hold with conservative gravity/springs and no further impact, mechanical energy $T + V$ determines peak angle or velocity, while Newton–Euler equations ($\sum\mathbf{F} = m\mathbf{a}_G$, $\sum M_O = I_O\alpha$) resolve instantaneous hinge or track reactions.
3. **Continuous harmonic operation:** Linearized SDOF equations govern steady oscillation amplitude $X$, phase lag $\phi$, and transmitted base force $F_T = F_0 T_R$.

## 2. Dimensional Consistency and Asymptotic Limiting Checks

Before accepting any symbolic or numerical answer, verify physical scaling and boundary asymptotes:
- **Rolling-inertia limit ($I_G \to 0$):** A point-mass slider on a frictionless incline recovers $a_G = g\sin\theta$, while a hollow hoop ($I_G = mR^2$) slows to $\frac{1}{2}g\sin\theta$.
- **Eccentric-impact rigid-wall limit ($m_r \to \infty$):** Angular speed $\omega \to 0$ and impact energy loss approaches $\frac{1}{2}m_c v_c^2(1 - e^2)$.
- **High-frequency isolation asymptote ($r \to \infty$):** With $\zeta = 0$, $T_R \sim 1/r^2$, whereas with $\zeta > 0$, $T_R \sim 2\zeta / r$ (slower roll-off because dashpot force scales linearly with velocity $\omega X$).
- **Static limit ($r \to 0$):** $T_R \to 1$ and $X \to F_0/k$ (quasi-static spring deflection), while rotating unbalance amplitude $X \to 0$.

## 3. Worked Example: Chained Ballistic Impact, Swing Reaction, and Rotor Isolation

Consider a synthetic uniform slender bar ($m_r = 2.00\text{ kg}$, $L = 1.00\text{ m}$) hanging vertically from a frictionless pin $O$. A projectile ($m_b = 0.50\text{ kg}$, $v_b = 8.00\text{ m/s}$) strikes horizontally and embeds at the bottom end ($d = L$, $g = 9.81\text{ m/s}^2$):
1. **Post-impact angular speed:** $I_{\text{tot}} = \frac{1}{3}m_r L^2 + m_b L^2 = 0.6667 + 0.5000 = 1.1667\text{ kg}\cdot\text{m}^2$, giving $\omega_0 = \frac{0.50(8.00)(1.00)}{1.1667} = 3.429\text{ rad/s}$.
2. **Maximum upward CM rise:** Post-impact kinetic energy $T_0 = \frac{1}{2}(1.1667)(3.429)^2 = 6.857\text{ J}$ converts into potential rise of the composite weight $(m_r + m_b)g\Delta y_{\text{cm}} = (2.00\cdot\frac{0.50}{1} + 0.50\cdot 1.00)(9.81)(1 - \cos\theta_{\max})$, yielding $1 - \cos\theta_{\max} = \frac{6.857}{1.50(9.81)} = 0.4660$ ($\theta_{\max} = 57.72^\circ$).
3. **Bottom vertical pin tension immediately after impact:** Combining weights with normal centripetal force $m_i \omega_0^2 r_i$:
   $$O_y = (m_r + m_b)g + \left(m_r\frac{L}{2} + m_b L\right)\omega_0^2 = 24.525 + 1.00(11.755) = 36.28\text{ N}.$$

Separately, an SDOF isolator ($M = 25.0\text{ kg}$, $k = 10{,}000\text{ N/m}$, $\zeta = 0.15$) under unbalance $m_e e = 0.010\text{ kg}\cdot\text{m}$ at $\omega = 50.0\text{ rad/s}$ ($\omega_n = 20.0\text{ rad/s}$, $r = 2.50$) gives $T_R = 0.2335$ and transmitted force $F_T = (0.010 \times 2500)(0.2335) = 5.838\text{ N}$.

## 4. Model Assumptions and Scope Boundaries

Chained algebraic audits assume ideal rigid bodies, instantaneous point impacts, and decoupled linear vibration mounts. Full coupled flexible-multibody finite-element simulations and physical safety certifications remain outside this package.
