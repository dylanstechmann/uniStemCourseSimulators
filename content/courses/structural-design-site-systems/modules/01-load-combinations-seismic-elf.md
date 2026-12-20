# Structural Load Paths, ASD/LRFD Load Combinations, and Equivalent Lateral Force

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no Professional Engineer (PE) stamping, municipal building-permit, or operational design authority.

## 1. Gravity Tributary Paths and Live-Load Reduction

Structural load tracing maps floor and roof surface pressures sequentially from slabs or decking into secondary joists, primary girders, columns, and foundations. Each horizontal member collects load across an effective tributary width and tributary area $A_T$, whereas its structural influence area $A_I = K_{LL} A_T$ measures the total floor zone over which a point-load perturbation induces non-negligible stress in that member. Typical idealized live-load element factors are $K_{LL} = 4$ for interior columns, $K_{LL} = 2$ for interior beams, and $K_{LL} = 1$ for one-way slabs. Because peak occupancy live loads rarely act simultaneously at full nominal intensity across large floor expanses, design frameworks permit reducing nominal floor live load $L_0$ as influence area grows:

$$L = L_0\left(0.25 + \frac{4.57}{\sqrt{K_{LL} A_T}}\right), \qquad A_T\text{ in m}^2,$$

bounded below by $0.50 L_0$ for members supporting a single floor and $0.40 L_0$ for members supporting two or more floors, and never exceeding $L_0$. The inverse-square-root decay $A_I^{-1/2}$ mirrors the central-limit reduction in spatial variance when averaging weakly correlated occupancy cells across larger floor zones.

## 2. LRFD vs. ASD Load Combinations and Companion Action

Load and Resistance Factor Design (LRFD) separates load uncertainty from material resistance uncertainty. Every limit state checks whether factored demand $R_u$ stays at or below factored capacity $\phi R_n$, where resistance factor $\phi \le 1.0$ reflects both material dispersion and failure ductility (higher $\phi$ for ductile tension yielding than for brittle shear or bearing). Following Turkstra's companion-action principle, only one transient environmental or occupancy load assumes its extreme lifetime peak factor in any given combination while simultaneous transient loads appear at arbitrary-point-in-time companion factors:

$$U_1 = 1.4 D, \qquad U_2 = 1.2 D + 1.6 L + 0.5 L_r, \qquad U_3 = 1.2 D + 1.0 W + 0.5 L + 0.5 L_r,$$
$$U_4 = 1.2 D + 1.0 E + 0.5 L, \qquad U_{\text{uplift,LRFD}} = 0.9 D - 1.0 W.$$

Allowable Stress Design (ASD) instead combines unfactored nominal service loads against an allowable capacity $R_n / \Omega$:

$$S_1 = D + L, \qquad S_2 = D + 0.75 L + 0.75 L_r, \qquad S_{\text{uplift,ASD}} = 0.6 D - 0.6 W.$$

Notice the reduced dead-load factors ($0.9 D$ in LRFD, $0.6 D$ in ASD) whenever gravity weight counteracts wind uplift or overturning: dead weight acts as stabilizing ballast in uplift limit states, so applying $1.2 D$ or $1.0 D$ would unconservatively over-credit permanent gravity resistance.

## 3. Seismic Equivalent Lateral Force (ELF) Distribution

For regular low- to mid-rise structures idealized as single-mode horizontal oscillators, the Equivalent Lateral Force (ELF) procedure estimates total seismic base shear $V = C_s W$ from effective seismic weight $W = \sum w_i$ and seismic response coefficient $C_s$. Story lateral forces $F_x$ distribute $V$ vertically in proportion to story weight $w_x$ and elevation $h_x$ above the base:

$$F_x = C_{vx}\,V = \frac{w_x h_x^k}{\sum_{i=1}^{N} w_i h_i^k}\,V, \qquad M_{OT} = \sum_{x=1}^{N} F_x\,h_x.$$

Exponent $k = 1.0$ corresponds to a triangular fundamental mode shape in short-period frames ($T \le 0.5\text{ s}$), whereas $k > 1.0$ (increasing linearly toward $k = 2.0$ at $T \ge 2.5\text{ s}$) captures higher-mode whipping that concentrates a larger fraction of $V$ near upper stories and amplifies base overturning moment $M_{OT}$ for the same base shear.

## 4. First-Principles Derivation: Structural Reliability Index, ELF Base Shear, and Vertical Force Scaling

### 4.1 First-Order Second-Moment (FOSM) Reliability Index and LRFD Calibration

Consider a structural limit-state function $g(R, Q) = R - Q$, where $R$ denotes random member resistance (mean $\mu_R$, standard deviation $\sigma_R$, coefficient of variation $V_R = \sigma_R/\mu_R$) and $Q$ denotes total random load effect (mean $\mu_Q$, standard deviation $\sigma_Q$, $V_Q = \sigma_Q/\mu_Q$). Failure corresponds to the domain $g < 0$. Assuming statistically independent normal variables $R$ and $Q$, the safety margin $g$ is also normal with mean $\mu_g = \mu_R - \mu_Q$ and variance $\sigma_g^2 = \sigma_R^2 + \sigma_Q^2$. Standardizing $g = 0$ defines the Hasofer–Lind / Cornell reliability index $\beta$:

$$\beta = \frac{\mu_R - \mu_Q}{\sqrt{\sigma_R^2 + \sigma_Q^2}}, \qquad P_f = \Pr(g < 0) = \Phi(-\beta),$$

where $\Phi(\cdot)$ is the standard normal cumulative distribution function. Geometrically, in reduced standard-normal coordinates $z_R = (R - \mu_R)/\sigma_R$ and $z_Q = (Q - \mu_Q)/\sigma_Q$, the limit-state boundary is the straight line $\sigma_R z_R - \sigma_Q z_Q + (\mu_R - \mu_Q) = 0$. Minimizing Euclidean distance $\sqrt{z_R^2 + z_Q^2}$ from the origin to this hyperplane yields the minimum distance $\beta$ and the Most Probable Failure Point (MPFP) $(z_R^*, z_Q^*) = (-\alpha_R \beta,\, +\alpha_Q \beta)$, where the directional sensitivity cosines satisfy:

$$\alpha_R = \frac{\sigma_R}{\sqrt{\sigma_R^2 + \sigma_Q^2}}, \qquad \alpha_Q = \frac{\sigma_Q}{\sqrt{\sigma_R^2 + \sigma_Q^2}}, \qquad \alpha_R^2 + \alpha_Q^2 = 1.$$

Evaluating $R^* = \mu_R - \alpha_R \beta \sigma_R$ and $Q^* = \mu_Q + \alpha_Q \beta \sigma_Q$ at the design point $R^* = Q^*$ decouples the reliability target $\beta$ into separate resistance and load factors relative to nominal values $R_n$ and $Q_n$:

$$\phi = \frac{\mu_R}{R_n}\left(1 - \alpha_R \beta V_R\right), \qquad \gamma_Q = \frac{\mu_Q}{Q_n}\left(1 + \alpha_Q \beta V_Q\right).$$

When load $Q = D + L$ decomposes into permanent dead load (small dispersion, $V_D \approx 0.10$) and transient live load (large dispersion, $V_L \approx 0.25$), the partial sensitivity cosine $\alpha_i = \sigma_i / \sqrt{\sigma_R^2 + \sigma_D^2 + \sigma_L^2}$ automatically assigns a much larger partial factor to live load ($\gamma_L \approx 1.6$) than to dead load ($\gamma_D \approx 1.2$), explaining why LRFD achieves far more uniform reliability across varying $L/D$ ratios than a single ASD safety factor $\Omega$.

### 4.2 SDOF Spectral Mechanics and ELF Seismic Base Shear

For a multi-degree-of-freedom (MDOF) building frame with story masses $m_i = w_i/g$, mass matrix $\mathbf{M}$, stiffness matrix $\mathbf{K}$, and horizontal ground acceleration $\ddot{u}_g(t)$, modal decomposition $\mathbf{u}(t) = \sum_n \boldsymbol{\phi}_n q_n(t)$ decouples the equation of motion for the $n$-th mode into an equivalent SDOF oscillator:

$$\ddot{q}_n + 2\zeta_n \omega_n \dot{q}_n + \omega_n^2 q_n = -\Gamma_n \ddot{u}_g(t), \qquad \Gamma_n = \frac{\boldsymbol{\phi}_n^T \mathbf{M} \mathbf{1}}{\boldsymbol{\phi}_n^T \mathbf{M} \boldsymbol{\phi}_n}.$$

The peak elastic spectral pseudo-acceleration $S_a(T_n)$ produces peak modal displacement $q_{n,\max} = \Gamma_n S_a(T_n)/\omega_n^2$ and peak equivalent static story force vector $\mathbf{f}_n = \mathbf{K}\boldsymbol{\phi}_n q_{n,\max} = \Gamma_n S_a(T_n) \mathbf{M}\boldsymbol{\phi}_n$. Summing story forces yields the elastic modal base shear $V_{e,n} = \mathbf{1}^T \mathbf{f}_n = M_n^* S_a(T_n)$, where the effective modal mass is:

$$M_n^* = \frac{\left(\boldsymbol{\phi}_n^T \mathbf{M} \mathbf{1}\right)^2}{\boldsymbol{\phi}_n^T \mathbf{M} \boldsymbol{\phi}_n} = \frac{\left(\sum_{i=1}^{N} m_i \phi_{in}\right)^2}{\sum_{i=1}^{N} m_i \phi_{in}^2}.$$

In ELF design for regular structures where the first mode captures $75\%$–$90\%$ of total mass, $M_1^*$ is conservatively replaced by total mass $W/g$ and elastic spectral acceleration $S_a(T_1)/g$ is divided by response modification factor $R$ (capturing ductile energy dissipation and structural overstrength) and scaled by importance factor $I_e$:

$$V = \left(\frac{S_a(T_1)/g}{R / I_e}\right) W = C_s W.$$

### 4.3 Vertical Height-Exponent Story Force Distribution and Overturning Moment

Substituting the generalized first-mode shape $\phi_{x1} = (h_x / H)^k$ into the modal story force expression $f_{x1} = \Gamma_1 S_a(T_1) m_x \phi_{x1}$ cancels all story-independent prefactors when normalized by total base shear $V = \sum_{i=1}^{N} f_{i1}$:

$$C_{vx} = \frac{f_{x1}}{\sum_{i=1}^{N} f_{i1}} = \frac{m_x (h_x/H)^k}{\sum_{i=1}^{N} m_i (h_i/H)^k} = \frac{w_x h_x^k}{\sum_{i=1}^{N} w_i h_i^k}.$$

For a uniform building with continuous weight density $w_0$ per unit height over $0 \le z \le H$, the distributed lateral load intensity is $p(z) = V \frac{k+1}{H^{k+1}} z^k$, and integrating $M_{OT} = \int_0^H z\,p(z)\,dz$ gives the effective resultant centroid height:

$$\bar{h}_{\text{eff}} = \frac{M_{OT}}{V} = \frac{k + 1}{k + 2}\,H.$$

Thus increasing $k$ from $0$ (uniform rigid block, $\bar{h}_{\text{eff}} = 0.50 H$) to $k = 1$ (linear first mode, $\bar{h}_{\text{eff}} = \frac{2}{3} H$) to $k = 2$ (parabolic flexible whipping mode, $\bar{h}_{\text{eff}} = \frac{3}{4} H$) monotonically raises the overturning lever arm by $50\%$ without changing total base shear $V$.

## 5. Worked Example: Roof-Transfer Girder, FOSM Reliability, and 3-Story ELF Frame

Consider a synthetic roof-transfer girder with unfactored moments $M_D = 120.0\text{ kN}\cdot\text{m}$, $M_L = 165.0\text{ kN}\cdot\text{m}$, $M_{Lr} = 40.0\text{ kN}\cdot\text{m}$, and $M_W = 95.0\text{ kN}\cdot\text{m}$ (same bending sign):
1. **LRFD combinations:** $U_1 = 1.4(120) = 168.0\text{ kN}\cdot\text{m}$; $U_2 = 1.2(120) + 1.6(165) + 0.5(40) = 428.0\text{ kN}\cdot\text{m}$; $U_3 = 1.2(120) + 1.0(95) + 0.5(165) = 321.5\text{ kN}\cdot\text{m}$. Combination $U_2$ governs at $428.0\text{ kN}\cdot\text{m}$.
2. **FOSM reliability check:** Suppose the chosen girder provides random flexural resistance $\mu_R = 540.0\text{ kN}\cdot\text{m}$ ($\sigma_R = 52.0\text{ kN}\cdot\text{m}$) against combined random load demand $\mu_Q = 315.0\text{ kN}\cdot\text{m}$ ($\sigma_Q = 41.0\text{ kN}\cdot\text{m}$). Then $\sigma_g = \sqrt{52.0^2 + 41.0^2} = 66.22\text{ kN}\cdot\text{m}$, $\beta = (540.0 - 315.0)/66.22 = 3.398$, and direction cosines $\alpha_R = 0.785$ and $\alpha_Q = 0.619$.
3. **ELF distribution:** A 3-story synthetic frame with $w_1 = 3000\text{ kN}$ ($h_1 = 4.0\text{ m}$), $w_2 = 3000\text{ kN}$ ($h_2 = 8.0\text{ m}$), and $w_3 = 2400\text{ kN}$ ($h_3 = 12.0\text{ m}$) has $W = 8400\text{ kN}$. With $C_s = 0.085$ and $k = 1.0$, $V = 714.0\text{ kN}$, $\sum w_i h_i = 64{,}800\text{ kN}\cdot\text{m}$, top force $F_3 = 714.0(28{,}800 / 64{,}800) = 317.33\text{ kN}$, and overturning moment $M_{OT} = 6452.4\text{ kN}\cdot\text{m}$ ($\bar{h}_{\text{eff}}/H = 0.753$).

## 6. Quantitative Scaling & Regime Comparison Table

| Load / Response Regime | Governing Criterion | Scaling Law | Structural Design Implication |
| --- | --- | --- | --- |
| Gravity dead-dominated ($L/D \ll 0.5$) | $U_1 = 1.4 D$ governs over $U_2$ | $\gamma_D = 1.4$, small $V_D \approx 0.10$ | Lower overall load factor suffices because self-weight scatter is narrow |
| Gravity live-dominated ($L/D > 0.5$) | $U_2 = 1.2 D + 1.6 L + 0.5 L_r$ | $L/L_0 = 0.25 + 4.57/\sqrt{K_{LL} A_T}$ | Influence-area averaging reduces live load while $\gamma_L = 1.6$ covers occupancy extremes |
| Uplift / overturning ($W$ or $E$ reversing $D$) | $0.9 D - 1.0 W$ (LRFD), $0.6 D - 0.6 W$ (ASD) | Stabilizing ballast scaled down | Prevents unconservative over-crediting of permanent weight against net tension |
| Short-period regular ELF ($T_1 \le 0.5\text{ s}$) | $k = 1.0$, linear mode $\phi_x \propto h_x$ | $\bar{h}_{\text{eff}} = \frac{2}{3} H$ (uniform) | First mode dominates; overturning lever arm sits at two-thirds roof elevation |
| Long-period flexible ELF ($T_1 \ge 2.5\text{ s}$) | $k = 2.0$, parabolic whipping mode | $\bar{h}_{\text{eff}} = \frac{3}{4} H$ (uniform) | Higher-mode upper-story forces amplify roof accelerations and base overturning |
| FOSM reliability target | $\beta = (\mu_R - \mu_Q)/\sqrt{\sigma_R^2 + \sigma_Q^2}$ | $P_f = \Phi(-\beta)$ | Raising $\beta$ from $2.5$ to $3.5$ reduces notional failure probability by $\sim 27\times$ |

## 7. Model Breakdown & Field Confounders

Idealized tributary load tracing, Gaussian FOSM reliability, and single-mode ELF break down under four field confounders:
1. **Non-Gaussian heavy-tailed environmental loads:** Extreme wind gusts, snow drifts, and earthquake ground motions follow Gumbel, Weibull, or lognormal extreme-value tails rather than symmetric normal distributions; accurate reliability calibration therefore requires Rackwitz–Fiessler equivalent-normal transformation rather than raw second-moment formulas.
2. **Higher-mode coupling, torsion, and vertical irregularities:** Setbacks, soft first stories, re-entrant corners, or asymmetric shear-wall eccentricities violate the single-mode ELF assumptions, causing torsional amplification and concentration of inelastic drift that require 3D modal response-spectrum or nonlinear time-history analysis.
3. **Pattern loading and non-reducible assembly occupancies:** Heavy storage racks, library stacks, and crowded assembly halls correlate occupancy across entire bays simultaneously, invalidating the $A_I^{-1/2}$ live-load reduction law and requiring checkerboard pattern loading on continuous spans.
4. **Non-operational scope boundaries:** All girder moments, story weights, and reliability statistics above are synthetic textbook teaching models; Professional Engineer (PE) structural stamping, municipal building permits, OSHA site compliance, and jurisdiction-specific hazard maps are strictly excluded.
