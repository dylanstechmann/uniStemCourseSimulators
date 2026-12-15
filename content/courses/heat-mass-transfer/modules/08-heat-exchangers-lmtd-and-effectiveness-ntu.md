# Heat Exchangers: Overall Coefficient, LMTD, and Effectiveness–NTU Analysis

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no ASME boiler/pressure-vessel code compliance or process-plant commissioning claims.

## 1. Overall Heat Transfer Coefficient and Fouling

Heat exchangers transfer thermal energy between two streams separated by a solid wall without mixing. Summing inner convection, inner fouling $R''_{f,i}$, cylindrical wall conduction, outer fouling $R''_{f,o}$, and outer convection defines the overall heat transfer conductance $UA$:

$$\frac{1}{UA} = \frac{1}{(\eta_o h A)_i} + \frac{R''_{f,i}}{(\eta_o A)_i} + R_{\text{wall}} + \frac{R''_{f,o}}{(\eta_o A)_o} + \frac{1}{(\eta_o h A)_o}.$$

Over service life, particulate, scaling, or biological deposits add thermal resistance $R''_f$ ($\text{m}^2\cdot\text{K/W}$), lowering $UA$ and forcing larger heat-transfer area to maintain duty.

## 2. Log-Mean Temperature Difference (LMTD) Method

Integrating local energy balances $dq = U\,dA\,(T_h - T_c)$ along a concentric-tube exchanger yields:

$$q = U A\,F\,\Delta T_{\text{lm}}, \qquad \Delta T_{\text{lm}} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)},$$

where $\Delta T_1$ and $\Delta T_2$ are terminal fluid temperature differences at the two ends of the unit. In **parallel flow**, both streams enter at the same end ($\Delta T_1 = T_{h,i} - T_{c,i}$, $\Delta T_2 = T_{h,o} - T_{c,o}$), so $T_{c,o}$ can never exceed $T_{h,o}$. In **counterflow**, streams enter at opposite ends ($\Delta T_1 = T_{h,i} - T_{c,o}$, $\Delta T_2 = T_{h,o} - T_{c,i}$), achieving smaller temperature-pinch irreversibility and allowing $T_{c,o} > T_{h,o}$. For shell-and-tube or cross-flow units, a geometric correction factor $F \le 1$ accounts for deviations from pure counterflow ($F = 1$ for pure counterflow, parallel flow, or isothermal phase change).

## 3. Effectiveness–NTU ($\varepsilon$–NTU) Method

When outlet temperatures $T_{h,o}$ and $T_{c,o}$ are unknown, LMTD requires iteration, whereas the $\varepsilon$–NTU method solves rating problems directly. Defining stream heat capacity rates $C_h = \dot{m}_h c_{p,h}$ and $C_c = \dot{m}_c c_{p,c}$, let $C_{\min} = \min(C_h, C_c)$, $C_{\max} = \max(C_h, C_c)$, and $C_r = C_{\min}/C_{\max} \in [0, 1]$. Maximum thermodynamically possible heat transfer is $q_{\max} = C_{\min}(T_{h,i} - T_{c,i})$, and effectiveness $\varepsilon = q / q_{\max}$ depends solely on $\text{NTU} = UA / C_{\min}$, $C_r$, and flow geometry:
- **Counterflow ($C_r < 1$):** $\varepsilon = \frac{1 - \exp[-\text{NTU}(1 - C_r)]}{1 - C_r\exp[-\text{NTU}(1 - C_r)]}$; at balanced capacity ($C_r = 1$), $\varepsilon = \frac{\text{NTU}}{1 + \text{NTU}}$.
- **Parallel flow:** $\varepsilon = \frac{1 - \exp[-\text{NTU}(1 + C_r)]}{1 + C_r}$ (bounded by $1/(1 + C_r)$ as $\text{NTU} \to \infty$).
- **Condenser / evaporator ($C_r = 0$, any flow arrangement):** $\varepsilon = 1 - \exp(-\text{NTU})$.

## 4. Worked Example: Counterflow vs. Parallel-Flow Exchanger

Consider a synthetic counterflow heat exchanger with $C_h = 3000\text{ W/K}$ ($T_{h,i} = 450.0\text{ K}$), $C_c = 4500\text{ W/K}$ ($T_{c,i} = 300.0\text{ K}$), and $UA = 4500\text{ W/K}$:
1. Capacity rates: $C_{\min} = 3000\text{ W/K}$, $C_{\max} = 4500\text{ W/K}$, $C_r = 0.6667$, $\text{NTU} = 4500/3000 = 1.500$.
2. Maximum heat rate: $q_{\max} = 3000(450.0 - 300.0) = 450.0\text{ kW}$.
3. Counterflow effectiveness: $\varepsilon_{\text{cf}} = \frac{1 - \exp[-1.500(1/3)]}{1 - (2/3)\exp[-1.500(1/3)]} = \frac{1 - 0.60653}{1 - 0.40435} = 0.6606$, yielding $q = 297.27\text{ kW}$, $T_{h,o} = 350.91\text{ K}$, and $T_{c,o} = 366.06\text{ K}$ (note $T_{c,o} > T_{h,o}$!).
4. By contrast, a parallel-flow unit of identical $UA$ reaches only $\varepsilon_{\text{pf}} = \frac{1 - \exp(-2.500)}{1.6667} = 0.5507$ ($q = 247.84\text{ kW}$).

## 5. Model Assumptions and Scope Boundaries

Both LMTD and $\varepsilon$–NTU derivations assume steady adiabatic shells, constant stream specific heats $c_p$, uniform overall $U$, and negligible axial conduction in fluid and wall. Synthetic pedagogical models only.
