# Heat Exchangers: Overall Coefficient, LMTD, and Effectiveness–NTU Analysis

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no ASME boiler/pressure-vessel code compliance or process-plant commissioning claims.

## 1. Overall Conductance, Fouling, and Exchanger Topologies

Heat exchangers transfer thermal power $q$ between a hot stream ($C_h = \dot{m}_h c_{p,h}$) and a cold stream ($C_c = \dot{m}_c c_{p,c}$) across an impermeable separating wall. Combining inner convection, inner fouling deposit resistance $R''_{f,i}$, cylindrical or planar wall conduction $R_{\text{wall}}$, outer fouling $R''_{f,o}$, and outer convection (including overall fin-array efficiencies $\eta_{o,i}, \eta_{o,o}$) defines the total **overall heat transfer conductance $UA$** ($\text{W/K}$):

$$\frac{1}{UA} = \frac{1}{U_i A_i} = \frac{1}{U_o A_o} = \frac{1}{(\eta_o h A)_i} + \frac{R''_{f,i}}{(\eta_o A)_i} + R_{\text{wall}} + \frac{R''_{f,o}}{(\eta_o A)_o} + \frac{1}{(\eta_o h A)_o}.$$

Over service time, mineral scale, particulate silt, corrosion products, or biological films accumulate as fouling resistance $R''_f$ ($\text{m}^2\cdot\text{K/W}$). For a thin wall with $A_i \approx A_o = A$, dirty overall coefficient $U_f$ degrades from clean $U_c$ via $1/U_f = 1/U_c + R''_{f,\text{tot}}$, requiring excess area $A_f / A_c = 1 + U_c R''_{f,\text{tot}}$ to preserve rated duty.

## 2. First-Principles Derivation

### 2.1 Differential Energy Balance and Exact LMTD Proof

Consider a steady, adiabatic concentric-tube exchanger with constant overall $U$ and constant stream heat capacity rates $C_h$ and $C_c$. Across a differential area slice $dA$ moving from end 1 ($A = 0$) toward end 2 ($A = A_{\text{tot}}$), local heat transfer from hot to cold fluid is $dq = U\,(T_h - T_c)\,dA = U\,\Delta T\,dA$.

Energy balances on the two streams differ critically by flow orientation:
- **Parallel flow** (both streams flow in $+x$): hot fluid cools ($dq = -C_h dT_h$) while cold fluid warms ($dq = +C_c dT_c$), giving $d(\Delta T) = dT_h - dT_c = -dq\left(\frac{1}{C_h} + \frac{1}{C_c}\right)$.
- **Counterflow** (hot flows in $+x$, cold flows in $-x$): moving along $+x$, hot cools ($dq = -C_h dT_h$) and cold cools in the $+x$ direction ($dq = -C_c dT_c$), giving $d(\Delta T) = dT_h - dT_c = -dq\left(\frac{1}{C_h} - \frac{1}{C_c}\right)$.

Unifying both cases with $\sigma = +1$ (parallel) and $\sigma = -1$ (counterflow), substituting $dq = U\Delta T\,dA$, and integrating across the entire exchanger surface yields:

$$\int_{\Delta T_1}^{\Delta T_2} \frac{d(\Delta T)}{\Delta T} = -U\left(\frac{1}{C_h} + \sigma\frac{1}{C_c}\right)\int_0^A dA \implies \ln\left(\frac{\Delta T_2}{\Delta T_1}\right) = -UA\left(\frac{1}{C_h} + \sigma\frac{1}{C_c}\right).$$

Integrating the global energy balance over the full unit directly gives $\Delta T_1 - \Delta T_2 = q\left(\frac{1}{C_h} + \sigma\frac{1}{C_c}\right)$. Eliminating the capacity-rate factor $\left(\frac{1}{C_h} + \sigma\frac{1}{C_c}\right)$ between these two exact equations proves the **Log-Mean Temperature Difference (LMTD) law**:

$$q = UA\,\Delta T_{\text{lm}}, \qquad \Delta T_{\text{lm}} = \frac{\Delta T_1 - \Delta T_2}{\ln(\Delta T_1 / \Delta T_2)},$$

where terminal gaps are $(\Delta T_1, \Delta T_2) = (T_{h,i} - T_{c,i},\, T_{h,o} - T_{c,o})$ in parallel flow and $(T_{h,i} - T_{c,o},\, T_{h,o} - T_{c,i})$ in counterflow. In balanced counterflow ($C_h = C_c$), $\Delta T_1 = \Delta T_2 = \Delta T$; applying L'Hôpital's rule to $\frac{x - 1}{\ln x}$ as $x = \Delta T_1/\Delta T_2 \to 1$ proves $\Delta T_{\text{lm}} \to \Delta T$ smoothly without singularity. For multi-pass shell-and-tube or cross-flow geometries, partial co-current passes reduce driving potential, modeled by a geometric correction factor $F \le 1$ in $q = U A F \Delta T_{\text{lm,cf}}$.

### 2.2 Closed-Form $\varepsilon$–NTU Derivation and Counterflow Asymptotic Superiority

When only inlet temperatures $(T_{h,i}, T_{c,i})$ and $UA$ are known (rating problems), LMTD requires nonlinear iteration because both outlets are unknown. Define $C_{\min} = \min(C_h, C_c)$, $C_{\max} = \max(C_h, C_c)$, capacity-rate ratio $C_r = C_{\min}/C_{\max} \in [0, 1]$, and **Number of Transfer Units** $\text{NTU} = UA / C_{\min}$. Thermodynamic Second-Law limits cap total heat transfer at $q_{\max} = C_{\min}(T_{h,i} - T_{c,i})$ (the stream with smaller capacity rate undergoes the full inlet temperature span). Defining **effectiveness** $\varepsilon = q / q_{\max} \in [0, 1]$, assume without loss of generality $C_h = C_{\min}$ and $C_c = C_{\max}$ (identical equations emerge if $C_c = C_{\min}$):

$$T_{h,i} - T_{h,o} = \varepsilon(T_{h,i} - T_{c,i}), \qquad T_{c,o} - T_{c,i} = C_r\varepsilon(T_{h,i} - T_{c,i}).$$

1. **Counterflow ($\sigma = -1$):** Terminal temperature differences are $\Delta T_1 = T_{h,i} - T_{c,o} = (1 - \varepsilon C_r)(T_{h,i} - T_{c,i})$ and $\Delta T_2 = T_{h,o} - T_{c,i} = (1 - \varepsilon)(T_{h,i} - T_{c,i})$. Substituting into the exact exponential integral $\Delta T_2 / \Delta T_1 = \exp\left[-\text{NTU}(1 - C_r)\right]$ and solving linearly for $\varepsilon$ yields:
   $$\frac{1 - \varepsilon}{1 - \varepsilon C_r} = \exp\left[-\text{NTU}(1 - C_r)\right] \implies \varepsilon_{\text{cf}} = \frac{1 - \exp\left[-\text{NTU}(1 - C_r)\right]}{1 - C_r \exp\left[-\text{NTU}(1 - C_r)\right]}.$$
   For balanced counterflow ($C_r \to 1$), expanding $\exp\left[-\text{NTU}(1 - C_r)\right] = 1 - \text{NTU}(1 - C_r) + \mathcal{O}\left((1 - C_r)^2\right)$ or applying L'Hôpital's rule proves:
   $$\varepsilon_{\text{cf}}(C_r = 1) = \frac{\text{NTU}}{1 + \text{NTU}} \iff \text{NTU} = \frac{\varepsilon}{1 - \varepsilon}.$$
2. **Parallel flow ($\sigma = +1$):** Terminal differences are $\Delta T_1 = T_{h,i} - T_{c,i}$ and $\Delta T_2 = T_{h,o} - T_{c,o} = \left[1 - \varepsilon(1 + C_r)\right]\,(T_{h,i} - T_{c,i})$. Substituting into $\Delta T_2 / \Delta T_1 = \exp\left[-\text{NTU}(1 + C_r)\right]$ directly gives:
   $$\varepsilon_{\text{pf}} = \frac{1 - \exp\left[-\text{NTU}(1 + C_r)\right]}{1 + C_r}.$$
3. **Condenser / evaporator ($C_r = 0$):** When one stream undergoes isothermal phase change ($C_{\max} \to \infty$), every flow geometry collapses to $\varepsilon = 1 - \exp(-\text{NTU})$.

Comparing asymptotic behavior as $\text{NTU} \to \infty$ proves **counterflow's thermodynamic superiority**: $\varepsilon_{\text{cf}} \to 1$ for every $C_r \in [0, 1]$ (enabling a **temperature cross** $T_{c,o} > T_{h,o}$ and arbitrarily low irreversibility), whereas parallel flow saturates strictly at $\varepsilon_{\text{pf}} \to \frac{1}{1 + C_r}$ (at most $0.500$ when $C_r = 1$) because both outlets pinch toward a common mixed temperature.

## 3. Quantitative Scaling and Regime Comparison

| Exchanger Topology / Limit | Closed-Form $\varepsilon(\text{NTU}, C_r)$ | Limit as $\text{NTU} \to \infty$ | Temperature Cross ($T_{c,o} > T_{h,o}$)? | Thermodynamic / Sizing Trade-Off |
| --- | --- | --- | --- | --- |
| Counterflow ($C_r < 1$) | $\frac{1 - \exp[-\text{NTU}(1 - C_r)]}{1 - C_r \exp[-\text{NTU}(1 - C_r)]}$ | $\varepsilon \to 1$ | Yes | Minimum required $UA$ and lowest entropy generation |
| Balanced counterflow ($C_r = 1$) | $\frac{\text{NTU}}{1 + \text{NTU}}$ | $\varepsilon \to 1$ (algebraically) | Yes | Constant $\Delta T(x)$; area diverges as $(1 - \varepsilon)^{-1}$ |
| Parallel flow (all $C_r$) | $\frac{1 - \exp[-\text{NTU}(1 + C_r)]}{1 + C_r}$ | $\varepsilon \to \frac{1}{1 + C_r}$ ($\le 0.5$ at $C_r=1$) | Never ($T_{c,o} < T_{h,o}$) | Uniform wall temperature; poor thermal recovery |
| Isothermal phase change ($C_r = 0$) | $1 - \exp(-\text{NTU})$ | $\varepsilon \to 1$ (exponentially) | Not applicable | Flow direction irrelevant ($F = 1$ always) |
| Small-NTU limit ($\text{NTU} \ll 1$) | $\varepsilon \approx \text{NTU} + \mathcal{O}(\text{NTU}^2)$ | Geometry-independent | Negligible | Conductance-limited ($q \approx UA(T_{h,i} - T_{c,i})$) |
| Shell-and-tube (1 shell, $2n$ tube) | $2\left\{1 + C_r + \sqrt{1+C_r^2}\coth(\cdots)\right\}^{-1}$ | $\varepsilon_{\max} < 1$ for $C_r > 0$ | Limited ($F$ drops steeply) | Avoid $F < 0.75$ by adding shell passes in series |

## 4. Worked Example: Counterflow vs. Parallel-Flow Exchanger

Consider a synthetic counterflow heat exchanger with $C_h = 3000\text{ W/K}$ ($T_{h,i} = 450.0\text{ K}$), $C_c = 4500\text{ W/K}$ ($T_{c,i} = 300.0\text{ K}$), and $UA = 4500\text{ W/K}$:
1. Capacity rates: $C_{\min} = 3000\text{ W/K}$, $C_{\max} = 4500\text{ W/K}$, $C_r = 0.6667$, and $\text{NTU} = 4500/3000 = 1.500$.
2. Maximum heat rate: $q_{\max} = 3000(450.0 - 300.0) = 450.0\text{ kW}$.
3. Counterflow effectiveness: $\varepsilon_{\text{cf}} = \frac{1 - \exp[-1.500(1/3)]}{1 - (2/3)\exp[-1.500(1/3)]} = \frac{1 - 0.60653}{1 - 0.40435} = 0.6606$, yielding $q = 297.27\text{ kW}$, $T_{h,o} = 450.0 - 297.27/3.000 = 350.91\text{ K}$, and $T_{c,o} = 300.0 + 297.27/4.500 = 366.06\text{ K}$—a $15.15\text{ K}$ temperature cross ($T_{c,o} > T_{h,o}$). Cross-checking via LMTD: $\Delta T_1 = 450.0 - 366.06 = 83.94\text{ K}$, $\Delta T_2 = 350.91 - 300.0 = 50.91\text{ K}$, $\Delta T_{\text{lm}} = 66.06\text{ K}$, and $q = 4500(66.06) = 297.27\text{ kW}$ identically.
4. By contrast, a parallel-flow unit of identical $UA$ achieves only $\varepsilon_{\text{pf}} = \frac{1 - \exp(-2.500)}{1.6667} = 0.5507$ ($q = 247.84\text{ kW}$), forfeiting $49.4\text{ kW}$ ($16.6\%$ less duty).

## 5. Model Breakdown and Experimental Confounders

- **Axial wall conduction in high-NTU compact exchangers:** At high $\text{NTU} \gtrsim 5$ in short metallic micro-exchangers, longitudinal conduction along the separating wall smears the axial temperature gradient, degrading $\varepsilon_{\text{cf}}$ sharply once the axial conduction parameter $\lambda = k_w A_{c,w} / (L C_{\min})$ exceeds $0.01$.
- **Flow maldistribution across parallel channels:** Uneven header manifolds starve some tubes while flooding others; because $\varepsilon(\text{NTU})$ is strictly concave, averaging over non-uniform channel velocities always lowers total exchanger effectiveness below the uniform-flow prediction.
- **Variable $U(x)$ and temperature-dependent $c_p(T)$:** Phase transition (subcooling + boiling + superheating zones) or steep viscosity changes make $U(x)$ and $C_r(x)$ vary by factors of $2\text{–}10$ along the unit, invalidating single-zone LMTD and requiring segmented piecewise integration.
- **Heat leaks to ambient and fouling-vs.-$U$ non-identifiability:** In laboratory tests, shell heat loss breaks the ideal balance $C_h(T_{h,i} - T_{h,o}) = C_c(T_{c,o} - T_{c,i})$; moreover, a single measurement of degraded $UA$ cannot separate inner fouling $R''_{f,i}$ from flow-side $h$ degradation without varying stream velocity via a Wilson plot ($1/U$ vs. $u^{-0.8}$).
- **Shell-side bypass and baffle leakage streams:** In real baffled shell-and-tube units, fluid leaks around tube-baffle clearances and shell walls rather than crossing tubes orthogonally, depressing true shell-side $h_o$ below ideal cross-flow bank correlations.

All heat capacity rates, conductances, and fouling resistances above are synthetic instructional models without ASME boiler/pressure-vessel code compliance or process-plant commissioning claims.
