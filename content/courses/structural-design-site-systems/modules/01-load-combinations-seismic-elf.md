# Structural Load Paths, ASD/LRFD Load Combinations, and Equivalent Lateral Force

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no Professional Engineer (PE) stamping, municipal building-permit, or operational design authority.

## 1. Gravity Tributary Paths and Live-Load Reduction

Structural load tracing maps floor and roof surface pressures sequentially from slabs or decking into secondary joists, primary girders, columns, and foundations. Each horizontal member collects load across an effective tributary width and tributary area $A_T$, whereas its structural influence area $A_I = K_{LL} A_T$ measures the total floor zone over which a load change induces non-negligible stress in that member. Typical idealized live-load element factors are $K_{LL} = 4$ for interior columns, $K_{LL} = 2$ for interior beams, and $K_{LL} = 1$ for one-way slabs. Because peak occupancy live loads rarely act simultaneously at full nominal intensity across large floor expanses, design frameworks permit reducing nominal floor live load $L_0$ when $K_{LL} A_T$ is large:

$$L = L_0\left(0.25 + \frac{4.57}{\sqrt{K_{LL} A_T}}\right), \qquad A_T\text{ in m}^2,$$

bounded below by $0.50 L_0$ for members supporting a single floor and $0.40 L_0$ for members supporting two or more floors, and never exceeding $L_0$.

## 2. LRFD vs. ASD Load Combinations and Companion Action

Load and Resistance Factor Design (LRFD) separates load uncertainty from material resistance uncertainty. Every limit state checks whether factored demand $R_u$ stays at or below factored capacity $\phi R_n$, where $\phi \le 1.0$ reflects failure ductility. Following the companion-action principle, only one transient environmental or occupancy load takes its full peak factor in any combination while simultaneous transient loads appear at reduced companion factors:

$$U_1 = 1.4 D, \qquad U_2 = 1.2 D + 1.6 L + 0.5 L_r, \qquad U_3 = 1.2 D + 1.0 W + 0.5 L + 0.5 L_r,$$
$$U_4 = 1.2 D + 1.0 E + 0.5 L, \qquad U_{\text{uplift,LRFD}} = 0.9 D - 1.0 W.$$

Allowable Stress Design (ASD) instead checks unfactored service combinations against allowable capacity $R_n / \Omega$:

$$S_1 = D + L, \qquad S_2 = D + 0.75 L + 0.75 L_r, \qquad S_{\text{uplift,ASD}} = 0.6 D - 0.6 W.$$

Notice the reduced dead-load factors ($0.9 D$ in LRFD, $0.6 D$ in ASD) whenever gravity weight counteracts wind uplift or overturning: over-crediting uncertain dead weight would unconservatively mask net tension or uplift instability.

## 3. Seismic Equivalent Lateral Force (ELF) Distribution

For regular low- to mid-rise structures idealized as single-mode horizontal oscillators, the Equivalent Lateral Force (ELF) procedure estimates total seismic base shear $V = C_s W$ from effective seismic weight $W = \sum w_i$ and seismic response coefficient $C_s$. Story lateral forces $F_x$ distribute $V$ vertically in proportion to story weight $w_x$ and elevation $h_x$ above the base:

$$F_x = C_{vx}\,V = \frac{w_x h_x^k}{\sum_{i=1}^{N} w_i h_i^k}\,V, \qquad M_{OT} = \sum_{x=1}^{N} F_x\,h_x.$$

Exponent $k = 1.0$ represents a linear fundamental mode shape, whereas $k > 1.0$ accounts for higher-mode whipping that concentrates a larger fraction of $V$ near the roof and amplifies base overturning moment $M_{OT}$ for the same total base shear.

## 4. Worked Example: Roof-Transfer Girder and 3-Story ELF Frame

Consider a synthetic girder with unfactored moments $M_D = 120.0\text{ kN}\cdot\text{m}$, $M_L = 165.0\text{ kN}\cdot\text{m}$, $M_{Lr} = 40.0\text{ kN}\cdot\text{m}$, and $M_W = 95.0\text{ kN}\cdot\text{m}$ (same bending sign):
1. **LRFD combinations:** $U_1 = 1.4(120) = 168.0\text{ kN}\cdot\text{m}$; $U_2 = 1.2(120) + 1.6(165) + 0.5(40) = 428.0\text{ kN}\cdot\text{m}$; $U_3 = 1.2(120) + 1.0(95) + 0.5(165) = 321.5\text{ kN}\cdot\text{m}$. Combination $U_2$ governs at $428.0\text{ kN}\cdot\text{m}$.
2. **ELF distribution:** A 3-story synthetic frame with $w_1 = 3000\text{ kN}$ ($h_1 = 4.0\text{ m}$), $w_2 = 3000\text{ kN}$ ($h_2 = 8.0\text{ m}$), and $w_3 = 2400\text{ kN}$ ($h_3 = 12.0\text{ m}$) has $W = 8400\text{ kN}$. With $C_s = 0.085$ and $k = 1.0$, $V = 714.0\text{ kN}$, $\sum w_i h_i = 64{,}800\text{ kN}\cdot\text{m}$, top force $F_3 = 714.0(28{,}800 / 64{,}800) = 317.33\text{ kN}$, and overturning moment $M_{OT} = 6452.4\text{ kN}\cdot\text{m}$.

## 5. Model Assumptions and Scope Boundaries

ELF assumes rigid or semi-rigid diaphragms, no severe vertical or torsional irregularities, and elastic response scaling via $C_s$. Live-load reduction is restricted to non-assembly occupancy floors without concentrated heavy storage. All load values above are synthetic instructional models; PE structural stamping, municipal building permits, and jurisdiction-specific hazard mapping are excluded.
