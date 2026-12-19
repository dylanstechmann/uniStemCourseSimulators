# Vapor Power Cycles: Ideal and Actual Rankine, Superheat, Reheat, and Regeneration

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no boiler firing, turbine startup, or commercial power-plant operating claims.

## 1. Why Vapor Cycles Replace the Carnot Vapor Cycle

A wet-dome Carnot cycle achieves $\eta_{\text{th,rev}} = 1 - T_L/T_H$ yet fails mechanically: compressing a two-phase mixture causes pump cavitation, and isothermal heat addition cannot exceed $T_c$. The **ideal Rankine cycle** replaces Carnot with four internally reversible steady-flow processes:
- **1 → 2 (Isentropic pump):** Compresses saturated liquid from condenser $P_1$ to boiler $P_2$; tiny liquid $v_1 = v_f(P_1)$ keeps **back-work ratio** $\text{BWR} = w_p / w_t \approx 1\text{–}3\%$.
- **2 → 3 (Isobaric boiler/superheater):** Heats, boils, and superheats fluid at $P_2$ ($q_{\text{in}} = h_3 - h_2$).
- **3 → 4 (Isentropic turbine):** Expands vapor to $P_4 = P_1$, producing $w_t = h_3 - h_4$.
- **4 → 1 (Isobaric condenser):** Condenses completely to saturated liquid at $P_1$ ($q_{\text{out}} = h_4 - h_1$).

$$w_{\text{net}} = w_t - w_p = q_{\text{in}} - q_{\text{out}}, \qquad \eta_{\text{th}} = \frac{w_{\text{net}}}{q_{\text{in}}} = 1 - \frac{h_4 - h_1}{h_3 - h_2}.$$

## 2. Actual Rankine Irreversibilities, Superheating, and Reheat

In **actual vapor cycles**, $\eta_T = (h_3 - h_{4a})/(h_3 - h_{4s}) < 1$ and $\eta_P = (h_{2s} - h_1)/(h_{2a} - h_1) < 1$ degrade net work, while finite-$\Delta T$ boiler heat transfer dominates cycle exergy destruction. Key levers adjust efficiency and turbine moisture margins (synthetic bound $x_{\text{exit}} \ge 0.88\text{–}0.90$):
- **Lowering $P_{\text{cond}}$:** lowers $T_{\text{cond}}$ and raises $\eta_{\text{th}}$, but lowers exit quality $x_4$.
- **Superheating ($T_3 > T_{\text{sat}}(P_2)$):** raises both mean heat-addition temperature and $x_4$, capped by metallurgical limits $T_{\max}$.
- **Raising $P_{\text{boiler}}$ at fixed $T_3$:** raises boiling $T_{\text{sat}}$ yet shifts expansion leftward toward wetter exhaust.
- **Reheat:** partially expands steam to $P_{\text{int}}$ (state $4$), reheats isobarically to $T_5$ ($q_{\text{in}} = (h_3 - h_2) + (h_5 - h_4)$), and completes expansion to $P_{\text{cond}}$ (state $6$), restoring dry exhaust quality $x_6$.

## 3. First-Principles Derivation

### A. Rankine $T\text{-}s$ Enthalpy Balance and Mean Temperature of Heat Addition ($\bar{T}_H$)

Along any internally reversible isobar ($\text{d}P = 0$), Gibbs' identity $T\,\text{d}s = \text{d}h - v\,\text{d}P$ gives $\text{d}h = T\,\text{d}s$. Integrating across boiler ($2 \to 3$) and isothermal condenser ($4 \to 1$) expresses heat transfers directly via areas on $T\text{-}s$:

$$q_{\text{in}} = h_3 - h_2 = \int_{s_2}^{s_3} T\,\text{d}s \equiv \bar{T}_H\,(s_3 - s_2), \qquad q_{\text{out}} = h_4 - h_1 = T_{\text{cond}}\,(s_4 - s_1),$$

defining the **entropic mean temperature of heat addition** $\bar{T}_H \equiv \frac{h_3 - h_2}{s_3 - s_2}$. Because the ideal pump ($s_2 = s_1$) and turbine ($s_4 = s_3$) are isentropic, $s_4 - s_1 = s_3 - s_2$ cancels identically, proving the exact Carnot-form ideal Rankine efficiency:

$$\eta_{\text{Rankine,ideal}} = 1 - \frac{q_{\text{out}}}{q_{\text{in}}} = 1 - \frac{T_{\text{cond}}\,(s_4 - s_1)}{\bar{T}_H\,(s_3 - s_2)} = 1 - \frac{T_{\text{cond}}}{\bar{T}_H}.$$

Cold feedwater entering the boiler pulls $\bar{T}_H$ well below $T_3$; superheating, raising $P_{\text{boiler}}$, well-placed reheat, and feedwater regeneration increase $\eta_{\text{th}}$ precisely by lifting $\bar{T}_H$.

### B. Incompressible Pump Work Approximation and Back-Work Ratio Scaling

For an isentropic pump ($\text{d}s = 0$), $\text{d}h = v\,\text{d}P$. Because subcooled liquid satisfies $\kappa_T \Delta P \ll 1$, specific volume stays near $v_1 = v_f(P_1)$, integrating to:

$$w_{p,s} = h_{2s} - h_1 = \int_{P_1}^{P_2} v\,\text{d}P \approx v_f(P_1)\,(P_2 - P_1), \qquad w_{p,a} = \frac{w_{p,s}}{\eta_P}.$$

Comparing against turbine expansion work $w_{t,s} = -\int_{P_2}^{P_1} v_{\text{vapor}}\,\text{d}P$ explains the order-of-magnitude back-work advantage of vapor cycles:

$$\text{BWR}_{\text{Rankine}} = \frac{w_p}{w_t} \sim \frac{v_f(P_1)}{\bar{v}_{\text{vapor}}} \sim 10^{-3}\text{–}10^{-2}.$$

### C. Reheat Moisture Relief and Open Feedwater Heater (OFWH) Extraction Fraction $y$

In a single-reheat cycle, interrupting expansion at intermediate pressure $P_{\text{int}}$ and reheating isobarically back to $T_5 \approx T_3$ increases low-pressure turbine inlet entropy by $\Delta s_{\text{reheat}} = s_5 - s_4 > 0$. Because low-pressure exhaust quality follows the lever rule $x_6 = \{s_6 - s_f(P_1)\}/s_{fg}(P_1)$ with $s_6 \ge s_5$, reheat directly raises exhaust quality by $\Delta x \approx \Delta s_{\text{reheat}} / s_{fg}(P_1)$ without exceeding metallurgical temperature ceiling $T_{\max}$. From the mean-temperature theorem $\eta = 1 - T_{\text{cond}}/\bar{T}_H$, reheat increases thermal efficiency if and only if the mean temperature during reheat $\bar{T}_{\text{reheat}} = (h_5 - h_4)/(s_5 - s_4)$ exceeds the non-reheat cycle's $\bar{T}_H$—which typically holds when $P_{\text{int}} \approx 0.20\text{–}0.30\,P_{\text{boiler}}$ (choosing $P_{\text{int}}$ too low reheats near $T_{\text{cond}}$ and actually *reduces* $\eta_{\text{th}}$!).

To cut cold-feedwater sensible heating irreversibility in the boiler, **regeneration** bleeds mass fraction $y \equiv \dot{m}_{\text{extract}} / \dot{m}_{\text{boiler}}$ at intermediate pressure $P_6$ into an **open feedwater heater (OFWH)** mixing chamber. Per $1\text{ kg}$ of boiler steam leaving the OFWH as saturated liquid at state $3$ ($h_3 = h_f(P_6)$), steady mass conservation requires $(1 - y)\text{ kg}$ of subcooled condensate from Pump 1 ($h_2$) to mix with $y\text{ kg}$ of extracted vapor ($h_6$). Adiabatic zero-work SFEE closure solves directly for $y$:

$$y\,h_6 + (1 - y)\,h_2 = 1 \cdot h_3 \implies y\,(h_6 - h_2) = h_3 - h_2 \implies y = \frac{h_3 - h_2}{h_6 - h_2}.$$

Because direct-contact mixing occurs at uniform pressure $P_6$, Pump 2 must lift the full boiler flow ($1\text{ kg/kg}$) from $P_6$ to $P_{\text{boiler}}$, while low-pressure turbine stages and Pump 1 handle only $(1 - y)\text{ kg/kg}$:

$$w_t = (h_5 - h_6) + (1 - y)\,(h_6 - h_7), \qquad w_{p,\text{total}} = (1 - y)\,w_{p1} + w_{p2}, \qquad q_{\text{in}} = h_5 - h_4.$$

By eliminating heat addition across the coldest liquid interval $[T_2, T_3]$, regeneration raises $\bar{T}_H$ strictly while trading a modest reduction in net work *per kilogram of boiler steam* for higher $\eta_{\text{th}}$. In a **closed feedwater heater (CFWH)**, feedwater remains at boiler pressure inside tubes while shell-side vapor condenses and either drains backward through an isenthalpic trap or is pumped forward. Maximizing $\bar{T}_H$ with $N$ heaters partitions the saturation rise equally: for $N = 1$, $T_{\text{extract}} \approx \frac{1}{2}\{T_{\text{sat}}(P_{\text{boiler}}) + T_{\text{cond}}\}$.

## Quantitative Scaling & Regime Comparison

| Rankine Architecture | Effect on $\bar{T}_H$ | Effect on $x_{\text{exit}}$ | Effect on $w_{\text{net}}$ (per kg boiler) | Primary Exergy Shift |
| --- | --- | --- | --- | --- |
| Simple saturated Rankine | Low (cold feedwater) | Lowest ($< 0.85$) | Baseline | Large boiler finite-$\Delta T$ loss |
| Superheated Rankine | Increases | Increases strongly | Increases | Reduces boiler $\Delta T$ mismatch |
| Higher $P_{\text{boiler}}$ (fixed $T_3$) | Increases | Decreases (wetter) | Peaks then levels | Needs reheat for moisture margin |
| Reheat Rankine | Increases if $P_{\text{int}} \approx 0.25\,P_{\text{boiler}}$ | Increases sharply ($> 0.90$) | Increases | Cuts LP droplet drag losses |
| Regenerative (OFWH/CFWH) | Increases strongly | Unchanged | Decreases slightly (bleed $y$) | Cuts cold-feedwater boiler $\dot{X}_{\text{dest}}$ |

## 4. Worked Example: Synthetic Ideal Regenerative Rankine Cycle (`SynthRankine-8`)

Consider an ideal single-OFWH cycle on synthetic vapor properties:
- Boiler $P_4 = 8.00\text{ MPa}$, $h_5 = 3400.0\text{ kJ/kg}$.
- Extraction $P_6 = 0.800\text{ MPa}$: $h_6 = 2850.0\text{ kJ/kg}$; saturated liquid $h_3 = 720.0\text{ kJ/kg}$, $v_3 = 0.00112\text{ m}^3/\text{kg}$.
- Condenser $P_1 = 10.0\text{ kPa}$: $h_1 = 192.0\text{ kJ/kg}$, $v_1 = 0.00101\text{ m}^3/\text{kg}$, exhaust $h_7 = 2160.0\text{ kJ/kg}$.

1. **Pump 1 ($1 \to 2$, carrying $1 - y$) and OFWH extraction fraction $y$:**
   $$w_{p1,\text{spec}} = 0.00101(800.0 - 10.0) = 0.798\text{ kJ/kg} \implies h_2 = 192.80\text{ kJ/kg},$$
   $$y = \frac{720.0 - 192.80}{2850.0 - 192.80} = \frac{527.20}{2657.20} = 0.19840.$$
2. **Pump 2 ($3 \to 4$, full flow $1$):**
   $$w_{p2,\text{spec}} = 0.00112(8000.0 - 800.0) = 8.064\text{ kJ/kg} \implies h_4 = 728.06\text{ kJ/kg}.$$
3. **Work, boiler heat, and thermal efficiency (per kg boiler steam):**
   $$w_t = (3400.0 - 2850.0) + (1 - 0.19840)(2850.0 - 2160.0) = 1103.10\text{ kJ/kg},$$
   $$w_{p,\text{total}} = (1 - 0.19840)(0.798) + 8.064 = 8.704\text{ kJ/kg}, \qquad w_{\text{net}} = 1094.40\text{ kJ/kg},$$
   $$q_{\text{in}} = 3400.0 - 728.06 = 2671.94\text{ kJ/kg}, \qquad \eta_{\text{th}} = \frac{1094.40}{2671.94} = 0.4096 \text{ (40.96\%)}.$$
   Without regeneration, $q_{\text{in}} = 3199.9\text{ kJ/kg}$ and $w_{\text{net}} = 1231.9\text{ kJ/kg}$ give $\eta_{\text{th}} = 38.50\%$—confirming a $+2.46$ percentage-point regeneration gain alongside $11.2\%$ lower specific work per kg boiler steam.

## 5. Model Breakdown & Engineering Confounders

Idealized Rankine models diverge from real steam loops under four confounders:
1. **Combustion-to-steam exergy gap:** Even at $\eta_{\text{th}} \approx 42\%$, the largest global exergy destruction occurs across the $\sim 1000\text{ K}$ furnace-to-boiler temperature jump.
2. **Condenser vacuum ceiling:** $P_{\text{cond}}$ is bounded below by $P_{\text{sat}}(T_{\text{coolant}} + \Delta T_{\text{pinch}})$, and sub-atmospheric vacuum invites air in-leakage that degrades condensation heat transfer.
3. **Moisture drag (Baumann loss):** Slower liquid droplets impact rotor blades, cutting actual LP stage $\eta_T$ roughly $1\%$ per $1\%$ average moisture beyond erosion limits.
4. **CFWH terminal temperature difference (TTD) and line drops:** Nonzero heater pinch ($T_{\text{feed,out}} < T_{\text{sat}}(P_{\text{extract}})$) and steam-line pressure drops reduce turbine inlet and extraction availability.

All fluid properties above are synthetic teaching inputs; this lesson provides no boiler operation, turbine overspeed protection, ASME pressure-vessel design, or water-chemistry treatment procedures.
