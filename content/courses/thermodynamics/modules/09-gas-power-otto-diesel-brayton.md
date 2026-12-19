# Gas Power Cycles: Otto, Diesel, and Brayton with Regeneration, Intercooling, and Reheat

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no engine calibration, combustor tuning, or gas-turbine operation claims.

## 1. Air-Standard Assumptions and Cycle Metrics

To analyze reciprocating engines and gas turbines analytically, **air-standard assumptions** replace open combustion with a closed internally reversible cycle of ideal air with external heat addition and rejection; **cold-air-standard assumptions** fix specific heats at $300\text{ K}$ ($c_p = 1.005$, $c_v = 0.718\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.400$). Alongside $\eta_{\text{th}}$, engineers track **mean effective pressure** $\text{MEP} = w_{\text{net}}/(v_{\max} - v_{\min})$ (reciprocating cycles) and **back-work ratio** $\text{BWR} = w_{\text{comp}}/w_{\text{turb}}$ (typically $40\text{–}60\%$ in gas turbines because gas compression requires large $\int v\,\text{d}P$ work).

## 2. Brayton Modifications: Regeneration, Intercooling, and Reheat

Three modifications shape gas-turbine performance:
- **Regeneration:** When $T_{4a} > T_{2a}$, a counterflow exchanger with effectiveness $\epsilon = \frac{T_5 - T_{2a}}{T_{4a} - T_{2a}}$ lowers $q_{\text{in}} = c_p(T_3 - T_5)$ without altering $w_{\text{net}}$ (ignoring pressure drops); if $T_{2a} > T_{4a}$ at high $r_p$, regeneration cools compressed air and reduces $\eta_{\text{th}}$.
- **Intercooling:** Splitting compression across $\sqrt{r_p}$ stages with cooling back to $T_1$ cuts compressor work (raising $w_{\text{net}}$) while lowering $T_2$—which lowers $\eta_{\text{th}}$ unless paired with regeneration.
- **Reheat:** Splitting turbine expansion with reheating back to $T_3$ boosts $w_t$ and exhaust $T_4$, likewise pairing synergistically with regeneration.

## 3. First-Principles Derivation

### A. Air-Standard Otto ($\eta = 1 - r^{1 - k}$) and Diesel Cutoff-Ratio Penalty

In the **ideal cold-air-standard Otto cycle**, $1\text{ kg}$ undergoes isentropic compression (1→2) across $r \equiv V_1/V_2$, isochoric heating (2→3, $q_{\text{in}} = c_v(T_3 - T_2)$), isentropic expansion (3→4) across $r$, and isochoric heat rejection (4→1, $q_{\text{out}} = c_v(T_4 - T_1)$). Isentropic relations give $T_2/T_1 = T_3/T_4 = r^{k - 1}$, so $T_4/T_1 = T_3/T_2$:

$$\eta_{\text{th,Otto}} = 1 - \frac{c_v\,(T_4 - T_1)}{c_v\,(T_3 - T_2)} = 1 - \frac{T_1\,(T_4/T_1 - 1)}{T_2\,(T_3/T_2 - 1)} = 1 - \frac{T_1}{T_2} = 1 - r^{1 - k}.$$

In the **ideal Diesel cycle**, constant-pressure heat addition (2→3, $q_{\text{in}} = c_p(T_3 - T_2)$) spans **cutoff ratio** $r_c \equiv V_3/V_2 = T_3/T_2 > 1$, leaving expansion ratio $V_4/V_3 = r / r_c$:

$$T_2 = T_1\,r^{k - 1}, \qquad T_3 = r_c\,r^{k - 1}\,T_1, \qquad T_4 = T_3 \left(\frac{r_c}{r}\right)^{k - 1} = r_c^k\,T_1.$$

Substituting $q_{\text{in}} = k c_v T_1 r^{k - 1}(r_c - 1)$ and $q_{\text{out}} = c_v T_1(r_c^k - 1)$ yields:

$$\eta_{\text{th,Diesel}} = 1 - \frac{r_c^k - 1}{k\,r^{k - 1}\,(r_c - 1)} = 1 - r^{1 - k}\left\{\frac{r_c^k - 1}{k\,(r_c - 1)}\right\}.$$

Strict convexity of $f(r_c) = r_c^k$ ($k > 1$) forces $\frac{r_c^k - 1}{r_c - 1} > f'(1) = k$ for every $r_c > 1$, proving $\eta_{\text{th,Diesel}} < \eta_{\text{th,Otto}}$ at equal $r$ (**cutoff-ratio penalty**), with $\lim_{r_c \to 1} \eta_{\text{th,Diesel}} = \eta_{\text{th,Otto}}$. Real compression-ignition engines still achieve higher efficiency because compressing air alone eliminates premixed knock, allowing $r \approx 14\text{–}22$ versus $8\text{–}11$.

### B. Brayton Cycle, Optimal Pressure Ratio $r_{p,\text{opt}}$, and Back-Work Ratio

For the **ideal cold-air-standard Brayton cycle** across $r_p \equiv P_2/P_1$ with $\gamma \equiv (k - 1)/k$, isentropic steps give $T_{2s} = T_1 r_p^\gamma$ and $T_{4s} = T_3 r_p^{-\gamma}$, yielding:

$$\eta_{\text{th,Brayton}} = 1 - \frac{T_{4s} - T_1}{T_3 - T_{2s}} = 1 - r_p^{-(k - 1)/k}.$$

Including actual efficiencies $\eta_C$ and $\eta_T$ gives $T_{2a} = T_1 + \frac{T_1}{\eta_C}(r_p^\gamma - 1)$ and $T_{4a} = T_3 - \eta_T T_3(1 - r_p^{-\gamma})$. Writing $x \equiv r_p^\gamma$, net specific work is:

$$w_{\text{net}}(x) = c_p \left\{\eta_T T_3\,(1 - x^{-1}) - \frac{T_1}{\eta_C}\,(x - 1)\right\}.$$

Setting $\text{d}w_{\text{net}}/\text{d}x = 0$ derives the **maximum-net-work pressure ratio**:

$$\frac{\eta_T T_3}{x^2} - \frac{T_1}{\eta_C} = 0 \implies x_{\text{opt}}^2 = \eta_C \eta_T \frac{T_3}{T_1} \implies r_{p,\text{opt}} = \left(\eta_C \eta_T \frac{T_3}{T_1}\right)^{k / \{2(k - 1)\}}.$$

For an ideal cycle ($\eta_C = \eta_T = 1$), $r_{p,\text{opt,ideal}} = (T_3/T_1)^{k/\{2(k-1)\}}$ where $T_{2s} = T_{4s} = \sqrt{T_1 T_3}$; $\text{d}^2 w_{\text{net}}/\text{d}x^2 = -2 c_p \eta_T T_3 / x^3 < 0$ verifies a global maximum. The **back-work ratio** simplifies cleanly to:

$$\text{BWR} = \frac{w_c}{w_t} = \frac{(T_1/\eta_C)(r_p^\gamma - 1)}{\eta_T T_3(1 - r_p^{-\gamma})} = \frac{r_p^\gamma}{\eta_C \eta_T\,(T_3/T_1)}.$$

Net work collapses to zero ($\text{BWR} = 1$) once $r_p^\gamma = \eta_C \eta_T (T_3/T_1)$, explaining extreme sensitivity of gas turbines to turbomachinery efficiency.

### C. Regeneration Condition ($T_{4a} > T_{2a}$) and Multi-Stage Synergy

A counterflow regenerator transfers heat from hot turbine exhaust into compressed air only when $T_{4a} > T_{2a}$, requiring:

$$T_3\,\{1 - \eta_T\,(1 - r_p^{-\gamma})\} > T_1\,\left\{1 + \frac{r_p^{\gamma} - 1}{\eta_C}\right\}.$$

For an ideal cycle ($\eta_C = \eta_T = 1$), $T_{4s} > T_{2s} \iff T_3 r_p^{-\gamma} > T_1 r_p^{\gamma} \iff r_p < (T_3/T_1)^{k/\{2(k-1)\}} = r_{p,\text{opt,ideal}}$: remarkably, the ideal regeneration cutoff coincides *exactly* with the maximum-work pressure ratio! With a perfect regenerator ($\epsilon = 1$, so $T_5 = T_{4s}$), combustor heat input falls to $q_{\text{in}} = c_p(T_3 - T_{4s}) = w_t$, giving:

$$\eta_{\text{th,Brayton,regen}} = \frac{w_t - w_c}{w_t} = 1 - \text{BWR}_{\text{ideal}} = 1 - \frac{T_1}{T_3}\,r_p^{(k - 1)/k}.$$

Notice the complete reversal of pressure-ratio scaling: while simple Brayton efficiency *rises* with $r_p$, ideal regenerative efficiency *falls* with $r_p$ and approaches the Carnot limit $1 - T_1/T_3$ as $r_p \to 1$ (where $w_{\text{net}} \to 0$). In real cycles ($\eta_C, \eta_T < 1$, $\epsilon < 1$), efficiency peaks at a modest optimum pressure ratio—well below the simple-Brayton optimum—where high turbine exhaust temperature $T_{4a}$ and low compressor discharge $T_{2a}$ maximize heat recovery.

This also proves why **intercooling** and **reheat** exhibit profound synergy with regeneration: by themselves, intercooling lowers $T_{2a}$ and reheat raises $T_{4a}$, both widening the external combustion-heat demand if no regenerator is installed; once a regenerator is present, however, a colder $T_{2a}$ and hotter $T_{4a}$ expand the regenerative temperature span $(T_{4a} - T_{2a})$, enabling simultaneous gains in both $w_{\text{net}}$ and $\eta_{\text{th}}$ while approaching the isothermal-compression / isothermal-expansion **Ericsson cycle** limit $\eta_{\text{Ericsson}} = 1 - T_1/T_3$ as stage count grows!

## Quantitative Scaling & Regime Comparison

| Gas Cycle | Parameters | Ideal Efficiency | Practical Ceiling | Primary Improvement Lever |
| --- | --- | --- | --- | --- |
| Ideal Otto | $r, k$ | $1 - r^{1 - k}$ | Autoignition knock ($r \approx 8\text{–}11$) | Higher $r$, lean high-$k$ charge |
| Ideal Diesel | $r, r_c, k$ | $1 - r^{1 - k}\frac{r_c^k - 1}{k(r_c - 1)}$ | Peak pressure; $r \approx 14\text{–}22$ | Shorter cutoff $r_c$ + high $r$ |
| Simple Brayton | $r_p, T_3/T_1, k$ | $1 - r_p^{-(k - 1)/k}$ | High BWR; $w_{\text{net}}$ peaks at $r_{p,\text{opt}}$ | Higher $T_3$, high $r_p$ |
| Regenerative Brayton | $r_p, T_3/T_1, \epsilon, \eta_C, \eta_T$ | $1 - (T_1/T_3)r_p^{(k-1)/k}$ ($\epsilon = 1$) | Requires $T_{4a} > T_{2a}$ (moderate $r_p$) | Intercooling + reheat widen $T_{4a} - T_{2a}$ |
| Combined Brayton–Rankine | $r_p, T_3$ + HRSG | $\eta_B + \eta_R - \eta_B \eta_R$ | High $T_{4a}$ drives Rankine superheat | Moderate $r_p$ maximizes combined $\eta$ |

## 4. Worked Example: Actual Regenerative Brayton Cycle (`SynthBrayton-9`)

A cold-air-standard gas turbine ($c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.400$) operates between $T_1 = 300.0\text{ K}$ ($P_1 = 100.0\text{ kPa}$) and $T_3 = 1350.0\text{ K}$ at $r_p = 8.00$, $\eta_C = 0.850$, $\eta_T = 0.880$, and $\epsilon = 0.780$.

1. **Optimal pressure ratio check:**
   $$r_{p,\text{opt}} = \left(0.850 \times 0.880 \times \frac{1350.0}{300.0}\right)^{1.75} = (3.366)^{1.75} = 8.362,$$
   placing $r_p = 8.00$ near peak specific work.
2. **Compressor and turbine exits:**
   $$T_{2s} = 300.0\,(8.00)^{0.28571} = 543.43\text{ K}, \qquad T_{2a} = 300.0 + \frac{543.43 - 300.0}{0.850} = 586.39\text{ K},$$
   $$T_{4s} = 1350.0\,(8.00)^{-0.28571} = 745.26\text{ K}, \qquad T_{4a} = 1350.0 - 0.880(1350.0 - 745.26) = 817.83\text{ K}.$$
   Since $T_{4a} = 817.83\text{ K} > 586.39\text{ K} = T_{2a}$, regeneration is valid.
3. **Regenerator exit, work, BWR, and efficiency:**
   $$T_5 = 586.39 + 0.780(817.83 - 586.39) = 766.91\text{ K}, \qquad w_c = 287.82\text{ kJ/kg}, \qquad w_t = 534.83\text{ kJ/kg},$$
   $$w_{\text{net}} = 247.01\text{ kJ/kg}, \qquad \text{BWR} = 0.5382\text{ (53.82\%)}, \qquad q_{\text{in}} = 586.01\text{ kJ/kg}, \qquad \eta_{\text{th}} = 0.4215\text{ (42.15\%)}.$$
   Without regeneration, $q_{\text{in}} = 767.43\text{ kJ/kg}$ and $\eta_{\text{th}} = 32.19\%$ ($+9.96$ percentage-point regeneration gain).

## 5. Model Breakdown & Engineering Confounders

Cold-air-standard cycles diverge from real hardware across four confounders:
1. **Variable $k(T)$ and exhaust composition:** Hot combustion gases drop from $k \approx 1.40$ to $\approx 1.30$, cutting cycle efficiencies by $4\text{–}8$ percentage points.
2. **Combustor/regenerator pressure drops:** A $4\text{–}6\%$ $\Delta P/P$ lowers turbine expansion ratio $r_{p,t} < r_{p,c}$, heavily penalizing $w_{\text{net}}$ at high BWR.
3. **Blade-cooling bleed:** High-$T_3$ turbines divert $10\text{–}20\%$ of compressor air for blade cooling, reducing combustor flow and adding mixing entropy.
4. **Finite-rate combustion and compressor maps:** Real engines follow Dual pressure-limited combustion, and turbomachinery $\eta_C, \eta_T$ degrade off-design near surge or choke boundaries.

All parameters above are synthetic teaching inputs; no engine timing, fuel injection, or turbomachinery operating procedure is provided.
