# Structural Load Paths, Tributary Areas, and Demand–Capacity Combinations

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, building-code permit, or operational construction claims.

## 1. Gravity and Lateral Load Paths in Framed Facilities

Structural assemblies channel forces from roof and floor decks through secondary purlins or joists, primary girders, vertical columns, and lateral bracing down into footings and soil. Tracing a **load path** couples geometric pressure partitioning with static equilibrium ($\sum \mathbf{F} = \mathbf{0}$, $\sum \mathbf{M} = \mathbf{0}$) at every transfer joint.

For a rectangular framing bay of beam span $L$ and girder tributary spacing $s_{\text{trib}}$ carrying uniform surface pressure $q$ ($\text{kN/m}^2$), the tributary area and line load on one interior beam are:

$$A_{\text{trib}} = s_{\text{trib}} L, \qquad w = q \, s_{\text{trib}} \quad [\text{kN/m}],$$

producing simply supported end shear $V_{\max} = w L / 2$ and midspan bending moment $M_{\max} = w L^2 / 8$. Interior girders collect beam reactions into vertical columns, accumulating axial compression down each story. Tributary partitioning is a planar equilibrium idealization assuming uniform pressure, negligible two-way continuity across unequal spans, and pin-ended load transfer.

## 2. Unfactored Demands, Seismic Base Shear, and Factored Combinations

Synthetic structural screening separates service-level demands by physical origin and statistical scatter:
- **Dead load ($D$):** permanent self-weight of slabs, framing, roofing, and fixed equipment ($\gamma_c \approx 24.0\text{ kN/m}^3$ concrete; $\gamma_s \approx 77.0\text{ kN/m}^3$ steel).
- **Live load ($L$):** variable occupancy, movable equipment, and storage loads.
- **Wind load ($W$):** aerodynamic pressure $q_z = \frac{1}{2}\rho_{\text{air}} V_{\text{ref}}^2$ scaled by shape coefficients $C_p$.
- **Equivalent seismic base shear ($E$ or $V_b$):** first-order inertial lateral demand scaled by effective seismic weight $W_{\text{eff}}$ and dimensionless response coefficient $C_s$:

$$V_b = C_s W_{\text{eff}}.$$

Factored limit-state combinations apply distinct load multipliers $\gamma_i$ to test competing failure modes:

$$U_1 = 1.4\,D, \qquad U_2 = 1.2\,D + 1.6\,L, \qquad U_3 = 1.2\,D + 1.0\,W + 0.5\,L,$$
$$U_4 = 1.2\,D + 1.0\,E + 0.5\,L, \qquad U_5 = 0.9\,D + 1.0\,W \quad \text{(uplift/overturning check)}.$$

In downward combinations ($U_1, U_2$), dead load amplifies demand ($\gamma_D \ge 1.2$); in uplift/overturning ($U_5$), dead load supplies stabilizing ballast, so $0.9\,D$ guards against overestimating permanent mass. Comparing governing demand $R_u = \max_k U_k$ against factored capacity $\phi R_n$ ($\phi = 0.90$ ductile flexure, $0.75$ shear) defines the reciprocal screening metrics:

$$\text{CDR} = \frac{\phi R_n}{R_u} \ge 1.0, \qquad \text{DCR} = \frac{R_u}{\phi R_n} \le 1.0.$$

## 3. First-Principles Derivation: Influence Areas, Live-Load Reduction, LRFD Reliability, and Overturning Equilibrium

### 3.1 Tributary Area Versus Influence-Area Integration

By virtual work, a member's **influence area** $A_I$ is the full floor domain over which a unit point load creates nonzero member force, whereas its **tributary area** $A_T$ integrates the influence ordinate $\eta(x, y)$:

$$R = \iint_{A_I} q(x, y)\,\eta(x, y)\,dx\,dy = q A_T \quad (q = \text{const}).$$

For an interior beam between spacing $s_{\text{trib}}$, linear one-way deck ordinates ramp from $0$ at adjacent beams to $1$ at the target beam across total width $2 s_{\text{trib}}$, giving $A_I = 2 s_{\text{trib}} L = 2 A_T$ ($K_{LL} = 2$). For an interior column supporting four rectangular bays, bilinear ordinates $\eta(x, y) = (1 - |x|/L_x)(1 - |y|/L_y)$ span all four quadrants, integrating to $A_T = L_x L_y$ over influence domain $A_I = 4 L_x L_y = 4 A_T$ ($K_{LL} = 4$).

### 3.2 Spatial Averaging and Live-Load Reduction Scaling

Modeling occupancy across $N = A_I / A_0$ independent correlation cells (local mean $\mu_0$, variance $\sigma_0^2$) contracts the spatial average's standard deviation inversely with $\sqrt{A_I}$:

$$\text{Var}(\bar{q}_L) = \frac{\sigma_0^2 A_0}{A_I} \implies \sigma_{\bar{q}} = \sigma_0 \sqrt{\frac{A_0}{K_{LL} A_T}}.$$

Adding a uniform sustained baseline $c_0 L_0$ to a peak transient fluctuation proportional to $\sigma_{\bar{q}}$ motivates SI live-load reduction ($K_{LL} A_T \ge 37.16\text{ m}^2$):

$$L = L_0 \left(0.25 + \frac{4.57}{\sqrt{K_{LL} A_T}}\right) \ge L_{\min},$$

with floor $L_{\min} = 0.50 L_0$ (single-story members) or $0.40 L_0$ (multi-story columns), reflecting the vanishing probability of simultaneous extreme crowding across large influence areas.

### 3.3 FOSM Reliability Index $\beta$ and LRFD Partial Safety Factor Calibration

Let resistance $R \sim (\mu_R, \sigma_R)$ and demand $Q \sim (\mu_Q, \sigma_Q)$ be independent normal variables with coefficients of variation $V_R = \sigma_R / \mu_R$ and $V_Q = \sigma_Q / \mu_Q$. The safety margin $g = R - Q$ has mean $\mu_g = \mu_R - \mu_Q$ and standard deviation $\sigma_g = \sqrt{\sigma_R^2 + \sigma_Q^2}$. In standardized coordinates $(u_R, u_Q) = ((R - \mu_R)/\sigma_R, (Q - \mu_Q)/\sigma_Q)$, the **Hasofer–Lind / Cornell reliability index** $\beta$ is the shortest Euclidean distance from the origin to the failure line $g = 0$:

$$\beta = \frac{\mu_R - \mu_Q}{\sqrt{\sigma_R^2 + \sigma_Q^2}}, \qquad p_f = \Phi(-\beta).$$

Minimizing $u_R^2 + u_Q^2$ subject to $\sigma_R u_R - \sigma_Q u_Q + (\mu_R - \mu_Q) = 0$ via Lagrange multipliers identifies directional sensitivity cosines and the most probable failure point $(R^*, Q^*)$:

$$\alpha_R = \frac{\sigma_R}{\sqrt{\sigma_R^2 + \sigma_Q^2}}, \qquad \alpha_Q = \frac{\sigma_Q}{\sqrt{\sigma_R^2 + \sigma_Q^2}}, \qquad \alpha_R^2 + \alpha_Q^2 = 1,$$
$$R^* = \mu_R (1 - \alpha_R \beta V_R), \qquad Q^* = \mu_Q (1 + \alpha_Q \beta V_Q).$$

Writing $\mu_R = \lambda_R R_n$ and $\mu_Q = \lambda_Q Q_n$ through bias factors yields calibrated LRFD partial factors satisfying $\phi R_n \ge \sum \gamma_i Q_i$:

$$\phi = \lambda_R (1 - \alpha_R \beta V_R), \qquad \gamma_Q = \lambda_Q (1 + \alpha_Q \beta V_Q).$$

Because transient live loads have much larger scatter ($V_L \approx 0.25$) than permanent dead weight ($V_D \approx 0.10$), $\alpha_L V_L \gg \alpha_D V_D$, explaining directly why $\gamma_L = 1.6 > \gamma_D = 1.2$ while ductile flexure carries $\phi \approx 0.90$.

### 3.4 Lateral Overturning Equilibrium and Anchor Tie-Down Tension

For a braced frame of width $B$ with story lateral forces $F_i$ at elevations $h_i$ and dead weight $W_D$ centered at $B/2$ from the leeward pivot, moment balance about the leeward toe under $U_5$ gives:

$$M_{\text{OT}} = \sum_i F_i h_i, \qquad T_{u,\text{anc}} = \max\!\left(0,\;\frac{1.0\,M_{\text{OT}} - 0.9\,W_D (B/2)}{d_{\text{anc}}}\right),$$

where $d_{\text{anc}} \le B$ is the hold-down lever arm.

## 4. Worked Example: Interior Girder, Reliability Index, and Base Shear

Evaluate synthetic roof beam `SynthFrame-1` ($L = 8.00\text{ m}$, $s_{\text{trib}} = 3.00\text{ m}$, $q_D = 3.50\text{ kN/m}^2$, $q_L = 2.00\text{ kN/m}^2$, uplift $q_W = -2.40\text{ kN/m}^2$).

1. **Line loads and factored bending:** $w_D = 10.50\text{ kN/m}$, $w_L = 6.00\text{ kN/m}$, $w_W = -7.20\text{ kN/m}$. Downward gravity governs via $U_2 = 1.2(10.50) + 1.6(6.00) = 22.20\text{ kN/m}$ (versus $U_1 = 14.70\text{ kN/m}$), giving $M_u = 22.20(8.00^2)/8 = 177.6\text{ kN}\cdot\text{m}$.
2. **DCR and FOSM reliability cross-check:** With $M_n = 240.0\text{ kN}\cdot\text{m}$ and $\phi = 0.90$ ($\phi M_n = 216.0\text{ kN}\cdot\text{m}$), $\text{CDR} = 1.216$ and $\text{DCR} = 0.8222$. If resistance $\mu_R = 260.0\text{ kN}\cdot\text{m}$ ($V_R = 0.10 \implies \sigma_R = 26.0$) faces combined demand $\mu_Q = 150.0\text{ kN}\cdot\text{m}$ ($V_Q = 0.20 \implies \sigma_Q = 30.0$), then $\beta = (260 - 150)/\sqrt{26^2 + 30^2} = 110.0 / 39.70 = 2.771$ with $\alpha_Q = 0.756$.
3. **Uplift ($U_5$) and base shear:** $U_5 = 0.9(10.50) - 7.20 = +2.25\text{ kN/m}$ (net downward; a lighter $w_D = 6.00\text{ kN/m}$ roof reverses to $-1.80\text{ kN/m}$). For $W_{\text{eff}} = 1800\text{ kN}$ and $C_s = 0.140$, base shear is $V_b = 252.0\text{ kN}$ ($63.0\text{ kN}$ per frame across four symmetric braced bays).

## 5. Quantitative Scaling & Regime Comparison Table

| Load-Path / Reliability Regime | Governing Criterion | Scaling Law | Dominant Structural Consequence |
| --- | --- | --- | --- |
| Gravity live-governed beam | $L / D \ge 0.125$ | $U_2 = 1.2 D + 1.6 L$, $M_u \propto s_{\text{trib}} L^2$ | Span $L$ amplifies flexure quadratically; live scatter sets $\gamma_L = 1.6$ |
| Dead-dominated transfer girder | $L / D < 0.125$ | $U_1 = 1.4 D$ | Permanent self-weight governs before transient live load |
| Large-bay live reduction | $K_{LL} A_T \ge 37.2\text{ m}^2$ | $L/L_0 = 0.25 + 4.57/\sqrt{K_{LL} A_T}$ | Spatial averaging lowers design live pressure toward $0.40\text{–}0.50\,L_0$ |
| Uplift / overturning reversal | $1.0|W| > 0.9 D$ | $U_5 = 0.9 D + 1.0 W < 0$ | Net tension demands mechanical tie-downs and negative-moment steel |
| High-COV demand reliability | $V_Q \gg V_R$ | $\gamma_Q = \lambda_Q(1 + \alpha_Q \beta V_Q)$ | Demand variance controls $\beta$ and drives larger partial load factors |

## 6. Model Breakdown & Field Confounders

Planar tributary areas, static base shear, and Gaussian FOSM calibration break down under four field confounders:
1. **Diaphragm flexibility and plan torsion:** Flexible metal or wood roof decks distribute lateral shear by tributary area rather than frame stiffness, while eccentricity between center of mass and center of rigidity amplifies perimeter-frame demands via torsion.
2. **Continuous multi-span hogging and patterned loads:** Multi-span beam continuity raises interior reactions $10\%\text{–}25\%$ above simple-span tributary partitions and induces negative bending over supports under checkerboard live loading.
3. **Second-order $P$-$\Delta$ sway and non-Gaussian tails:** Story drift $\Delta$ under vertical load $P$ adds secondary overturning moment $P\Delta$, while extreme wind gusts and earthquakes follow skewed extreme-value distributions rather than normal laws.
4. **Non-licensing scope boundaries:** All load factors, seismic coefficients, and reliability parameters (`SynthFrame-1`) are synthetic educational models conferring no PE stamp, municipal building permit, or statutory code verification.
