# Cumulative Quantitative Synthesis: End-to-End Load-to-Life Audit

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp or qualification certification.

## 1. End-to-End Conservation Across Mechanical Interfaces

Complete drivetrain design chains power conservation ($T = 30{,}000\,P_{\text{kW}}/(\pi n)$), involute force kinematics ($W_t = 2000\,T/d_p$), beam equilibrium ($M_{\max} = W_t L / 4$ for a central spur gear on a simply supported span $L$), distortion-energy fatigue ($n_f$), subcritical LEFM crack propagation ($N_f$), fastener preload partitioning ($C = k_b/(k_b+k_m)$), and cubic-mean rolling bearing endurance.

When a rolling bearing operates across multiple discrete duty-cycle blocks spending time fraction $f_i$ under equivalent radial load $P_i$ at constant speed, Palmgren–Miner life summation yields the **cubic mean equivalent load** (for ball bearings, $a = 3$):

$$P_{\text{eq,Miner}} = \left(\sum_{i} f_i\,P_i^3\right)^{1/3}, \qquad L_{10,\text{hr}} = \frac{10^6}{60\,n}\left(\frac{C_{10}}{P_{\text{eq,Miner}}}\right)^3.$$

Notice why high-load peaks dominate: spending just $30\%$ of operating time at $5.0\text{ kN}$ contributes $0.30 \times 125 = 37.5\text{ kN}^3$, nearly double the $0.70 \times 27 = 18.9\text{ kN}^3$ contributed by the remaining $70\%$ of time at $3.0\text{ kN}$!

## 2. Asymptotic Physical Limit Checks

Every chained calculation should survive boundary-limit sanity tests:
- **Zero preload ($F_i \to 0$):** Separation factor $n_0 \to 0$ and stiffness fraction jumps instantaneously to $C = 1.0$, placing $100\%$ of cyclic tension directly on the bolt threads.
- **Infinitely stiff clamped plates ($k_m / k_b \to \infty$):** $C \to 0$, isolating the bolt completely from fluctuating load amplitude prior to separation.
- **Zero initial crack ($a_i \to 0$ in Paris law with $m > 2$):** Predicted propagation cycles diverge ($N_f \to \infty$), signaling that smooth-specimen crack nucleation (Marin/Basquin) governs rather than pre-existing macro-crack LEFM.
- **Equal-load blocks ($P_1 = P_2 = P$):** Cubic mean load collapses identically to $P$.

## 3. Worked Example: Chained Shaft, Bearing Duty, and Paris Check

For $P = 20.0\text{ kW}$ at $1000\text{ rpm}$ ($d_p = 80.0\text{ mm}$, $L = 240\text{ mm}$ central gear, $d_s = 40.0\text{ mm}$, $K_f = 1.50, S_e = 250\text{ MPa}, S_{ut} = 720\text{ MPa}$):

1. **Torque, mesh load & bending moment:** $T = 190.99\text{ N}\cdot\text{m}$, $W_t = 4774.6\text{ N}$, $M_a = W_t(0.240)/4 = 286.48\text{ N}\cdot\text{m}$, giving DE-Goodman shaft factor $n_f = 3.224$.
2. **Two-stage bearing duty ($30\%$ at $5.0\text{ kN}$, $70\%$ at $3.0\text{ kN}$, $C_{10} = 36.0\text{ kN}$, $1200\text{ rpm}$):**
   $$P_{\text{eq}} = (0.30(125) + 0.70(27))^{1/3} = 3.835\text{ kN}, \qquad L_{10,\text{hr}} = 13.889 \left(\frac{36.0}{3.835}\right)^3 = 11489\text{ h}.$$

## 4. Model Assumptions and Scope Boundaries

Chaining lumped models propagates multiplicative uncertainty: a $\pm 10\%$ uncertainty in friction or stress concentration $K_f$ compounds into $\sim 30\%$–$100\%$ swings in Basquin/Paris cycle life due to power-law exponents. All synthetic synthesis audits are pedagogical tools, not safety certifications.
