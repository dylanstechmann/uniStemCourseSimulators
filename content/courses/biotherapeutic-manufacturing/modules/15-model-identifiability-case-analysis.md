# Case Analysis: Model Identifiability, Scaling Ambiguity, and Non-Operational Boundaries

**Course:** Biotherapeutic Manufacturing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or operational manufacturing claims.

## 1. Structural Non-Uniqueness in Single-Point Bioprocess Fits

A recurring analytical pitfall in bioprocess modeling is mistaking a single-point match for parameter identifiability:
1. **Steady-state oxygen balance ($k_La$ vs. $q_{O_2}$):** Measuring $C_L$ at a single steady cell density $X_v$ fixes only the ratio $q_{O_2}/k_La = (C^* - C_L)/X_v$. Both doubling $k_La$ and doubling $q_{O_2}$ predict the exact same dissolved oxygen level.
2. **Low-concentration Langmuir binding ($q_{\max}$ vs. $K_L$):** When $K_L C \ll 1$, the Langmuir curve collapses to $q \approx (q_{\max} K_L) C$. Different $(q_{\max}, K_L)$ pairs sharing the same Henry slope $q_{\max} K_L$ (or passing through one intermediate concentration point) diverge sharply once feed load approaches saturation.
3. **Single-concentration TFF flux ($k_m$ vs. $C_w$):** A single polarized flux reading $J = k_m \ln(C_w / C_b)$ leaves $(k_m, C_w)$ completely non-unique along a one-dimensional curve.
4. **Single-velocity Van Deemter ($A, B, C$):** Measuring $H$ at one linear velocity $u$ yields one scalar against three unknown dispersion coefficients.

## 2. Orthogonal Perturbations That Break Degeneracies

Breaking each degeneracy requires changing an independent experimental axis:
- **Dynamic gassing-out / power step:** Perturbing gas flow or impeller speed independently measures $k_La$ from transient $dC_L/dt$ before solving for $q_{O_2}$.
- **Multi-concentration Langmuir isotherm:** Measuring $q$ at both low $C$ and high saturating $C$ separates $K_L$ from $q_{\max}$.
- **Multi-$C_b$ TFF flux sweep:** Plotting $J$ against $\ln(C_b)$ yields linear slope $-k_m$ and $x$-intercept $\ln(C_w)$.
- **Multi-velocity Van Deemter sweep:** Fitting $H(u)$ across low, optimal, and high $u$ isolates $B$, $A$, and $C$.

## 3. Worked Example: Synthetic Langmuir and TFF Degeneracy Resolution

Consider two Langmuir candidates that match identically at $C_{\text{low}} = 1.00\text{ g/L}$: Model 1 ($q_{\max} = 75.0\text{ g/L}$, $K_L = 0.500\text{ L/g}$) and Model 2 ($q_{\max} = 125.0\text{ g/L}$, $K_L = 0.250\text{ L/g}$). Both give $q(1.00) = 25.00\text{ g/L}$. Raising feed concentration to $C_{\text{high}} = 8.00\text{ g/L}$ separates them cleanly: Model 1 reaches $q_1(8.00) = 60.00\text{ g/L}$, while Model 2 reaches $q_2(8.00) = 83.33\text{ g/L}$ ($23.33\text{ g/L}$ separation). Separately, observing TFF flux $J_1 = 28.0\text{ L}/(\text{m}^2\cdot\text{h})$ at $C_{b,1} = 50\text{ g/L}$ and $J_2 = 14.0\text{ L}/(\text{m}^2\cdot\text{h})$ at $C_{b,2} = 100\text{ g/L}$ uniquely resolves $k_m = \frac{28.0 - 14.0}{\ln(100/50)} = 20.20\text{ L}/(\text{m}^2\cdot\text{h})$ and $C_w = 50\,e^{28.0/20.20} = 200.0\text{ g/L}$.

## 4. Model Assumptions and Scope Boundaries

Separating mathematical parameter identifiability from biological validity is essential: identifiable parameters in a lumped model still omit conformational fouling, multi-site adsorption, and shear degradation. Nothing in this analysis authorizes clinical translation, regulatory BLA/CMC filings, commercial lot release, or human dosing.
