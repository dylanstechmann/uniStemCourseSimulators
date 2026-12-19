# Case Analysis: Model Discrimination, Parameter Identifiability, and EKF Consistency

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Non-Identifiability and Collinearity in Mechatronic Models

Matching a scalar measurement at a single operating condition rarely identifies internal physical parameters uniquely. In steady-state DC motor operation at constant speed $\omega_m$ and effective shaft load $\tau_{\text{eff}}$, current obeys:

$$I(\omega_m, \tau_{\text{eff}}) = \frac{\tau_{\text{eff}} + b_{\text{eff}}\omega_m}{K_t} = \left(\frac{1}{K_t}\right)\tau_{\text{eff}} + \left(\frac{b_{\text{eff}}}{K_t}\right)\omega_m.$$

At any single pair $(\omega_m, \tau_{\text{eff}})$, one observed scalar current $I$ imposes a single linear constraint on two unknowns $(K_t, b_{\text{eff}})$, leaving an entire one-dimensional manifold of parameter pairs indistinguishable. Similarly, a constant-velocity trajectory ($\ddot{q} = 0$) causes the inertial term $J_{\text{eff}}\ddot{q}$ to vanish identically from the equation of motion, rendering link and rotor inertia completely unidentifiable without nonzero acceleration excitation.

## 2. EKF Kalman Gain Degeneracy and Normalized Innovation Squared (NIS)

An analogous scale degeneracy occurs in scalar and vector Extended Kalman Filters. For scalar $H = 1$, Kalman gain $K = P_{\text{pred}} / (P_{\text{pred}} + R)$ depends solely on the covariance ratio $P_{\text{pred}}/R$. Multiplying both $P_{\text{pred}}$ and $R$ by a common factor $\alpha > 0$ leaves $K$ and posterior mean updates $\hat{x}_{k|k}$ completely unchanged while scaling innovation variance $S = P_{\text{pred}} + R$ by $\alpha$. Breaking this degeneracy requires testing **Normalized Innovation Squared (NIS)**:

$$\epsilon_k = y_k^T S_k^{-1} y_k, \qquad y_k = z_k - h(\hat{x}_{k|k-1}), \qquad S_k = H_k P_{k|k-1} H_k^T + R_k.$$

For a properly calibrated $m$-dimensional Gaussian innovation sequence, $\mathbb{E}[\epsilon_k] = m$; persistent $\epsilon_k \gg m$ reveals underestimated $Q$ or $R$ (filter overconfidence), whereas $\epsilon_k \ll m$ reveals overly conservative covariance inflation.

## 3. Worked Example: Breaking Actuator and EKF Degeneracies

1. **Actuator multi-speed discrimination:** Consider two candidate drive models: $D_1$ ($K_t = 0.200\text{ N}\cdot\text{m/A}$, $b_{\text{eff}} = 2.00 \times 10^{-3}\text{ N}\cdot\text{m}\cdot\text{s/rad}$) and $D_2$ ($K_t = 0.220\text{ N}\cdot\text{m/A}$, $b_{\text{eff}} = 2.75 \times 10^{-3}\text{ N}\cdot\text{m}\cdot\text{s/rad}$). At $\omega_m = 40.0\text{ rad/s}$ and $\tau_{\text{eff}} = 0.220\text{ N}\cdot\text{m}$, both predict identical current:
   $$I_{D_1}(40) = \frac{0.220 + 0.080}{0.200} = 1.500\text{ A}, \qquad I_{D_2}(40) = \frac{0.220 + 0.110}{0.220} = 1.500\text{ A}.$$
   Probing at $\omega_m = 100.0\text{ rad/s}$ under the same load splits the predictions cleanly:
   $$I_{D_1}(100) = \frac{0.220 + 0.200}{0.200} = 2.100\text{ A}, \qquad I_{D_2}(100) = \frac{0.220 + 0.275}{0.220} = 2.250\text{ A},$$
   separating the models by $0.150\text{ A}$ because their slopes $b_{\text{eff}}/K_t$ differ ($0.0100$ vs. $0.0125\text{ A}\cdot\text{s/rad}$).
2. **EKF covariance scale check:** Two filters $E_1$ ($P_{\text{pred}} = 0.080\text{ m}^2$, $R = 0.020\text{ m}^2$) and $E_2$ ($P_{\text{pred}} = 0.160\text{ m}^2$, $R = 0.040\text{ m}^2$) yield identical gain $K = 0.800$, yet on innovation residual $y = 0.300\text{ m}$, $E_1$ reports $\text{NIS} = 0.300^2 / 0.100 = 0.900$ (consistent with $\mathbb{E}[\text{NIS}] = 1$) whereas $E_2$ reports $\text{NIS} = 0.300^2 / 0.200 = 0.450$.

## 4. Scope Boundaries and Non-Certification Disclaimer

Mathematical model identifiability and NIS consistency verify only algebraic and stochastic agreement within synthetic equations. They never substitute for physical robot safety certification, ISO 10218 / ISO/TS 15066 / ANSI/RIA R15.06 safeguarding validation, IEC 61508 SIL / ISO 13849 PL functional safety assessment, UL/CE machinery approval, or clinical device regulatory clearance.
