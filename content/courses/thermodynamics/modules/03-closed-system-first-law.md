# Closed-System First Law, Moving-Boundary Work, Polytropic Processes, and Internal Energy

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no engine calibration, cylinder-head design, or physical testing claims.

## 1. Energy Conservation for a Closed System

The **First Law of Thermodynamics** states that total energy $E$ is conserved across any process. For a closed system moving between equilibrium states $1$ and $2$:

$$\Delta E = \Delta U + \Delta KE + \Delta PE = Q_{12} - W_{12},$$

where $Q_{12}$ is net heat **into** the system ($> 0$ in) and $W_{12}$ is net work **by** the system ($> 0$ out). For stationary systems ($\Delta KE = \Delta PE = 0$):

$$\Delta U = m\,(u_2 - u_1) = Q - W, \qquad \frac{\text{d}U}{\text{d}t} = \dot{Q} - \dot{W}.$$

Internal energy $U$ is a **state function** (exact differential $\text{d}U$), whereas $Q$ and $W$ are **path functions** (inexact differentials $\delta Q, \delta W$). Around any closed cycle, $\oint \text{d}U = 0 \implies Q_{\text{net}} = W_{\text{net}}$. Total work sums moving-boundary work and shaft/electrical work ($W = W_b + W_{\text{other}}$); paddle-wheel stirring supplies work into the system ($W_{\text{shaft}} < 0$), raising $U$ even in a rigid adiabatic tank ($W_b = 0, Q = 0 \implies \Delta U = -W_{\text{shaft}} > 0$).

## 2. Internal Energy, Enthalpy, and Specific Heats

Specific heats are universal state derivatives:

$$c_v \equiv \left(\frac{\partial u}{\partial T}\right)_v, \qquad c_p \equiv \left(\frac{\partial h}{\partial T}\right)_P, \qquad h \equiv u + P v.$$

For an ideal gas, $u = u(T)$ and $h(T) = u(T) + R_{\text{spec}} T$ depend solely on temperature, so $\text{d}u = c_v(T)\,\text{d}T$ and $\text{d}h = c_p(T)\,\text{d}T$. Under **cold-air-standard (constant-$c_v, c_p$)** assumptions, $\Delta u = c_v(T_2 - T_1)$ and $\Delta h = c_p(T_2 - T_1)$ with $k = c_p / c_v$; across wide temperature swings, vibrational excitation requires integrating polynomial $c_p(T)$ or interpolating ideal-gas $u(T), h(T)$ tables.

## 3. First-Principles Derivation

### A. Quasi-Equilibrium Moving-Boundary Work and Polytropic Integration

Consider a gas behind a frictionless piston of area $A$. If the piston moves slowly enough that internal pressure $P$ remains spatially uniform (**quasi-equilibrium**), force $F = P A$ across displacement $\text{d}x$ performs differential work:

$$\delta W_b = F\,\text{d}x = (P A)\,\text{d}x = P\,\text{d}V \implies W_b = \int_{V_1}^{V_2} P\,\text{d}V = m \int_{v_1}^{v_2} P\,\text{d}v.$$

Geometrically, $W_b$ is the signed area under $P(V)$ ($W_b > 0$ for expansion, $W_b < 0$ for compression). Non-quasi-equilibrium paths break this integral: sudden free expansion into a vacuum meets zero boundary resistance ($W_b = 0$), and sudden expansion against fixed external pressure $P_{\text{ext}}$ gives $W_b = P_{\text{ext}}(V_2 - V_1)$.

Along a quasi-equilibrium **polytropic path** $P V^n = C = P_1 V_1^n = P_2 V_2^n$, substituting $P(V) = C V^{-n}$ integrates for every $n \neq 1$ to:

$$W_b = C \int_{V_1}^{V_2} V^{-n}\,\text{d}V = C \left[\frac{V^{1 - n}}{1 - n}\right]_{V_1}^{V_2} = \frac{P_2 V_2 - P_1 V_1}{1 - n}.$$

For an ideal gas ($P V = m R_{\text{spec}} T$), $W_b = \frac{m R_{\text{spec}}(T_2 - T_1)}{1 - n}$ with $T_2 / T_1 = (V_1 / V_2)^{n - 1} = (P_2 / P_1)^{(n - 1)/n}$.

### B. Singular Isothermal Limit ($n \to 1$) and Polytropic Specific Heat

At $n = 1$, $\frac{P_2 V_2 - P_1 V_1}{1 - n}$ becomes indeterminate ($0/0$). Factoring $P_1 V_1$ and substituting $P_2 V_2 / (P_1 V_1) = (V_2 / V_1)^{1 - n}$ evaluates the exact L'Hôpital limit as $n \to 1$:

$$W_b = P_1 V_1 \lim_{n \to 1} \frac{(V_2 / V_1)^{1 - n} - 1}{1 - n} = P_1 V_1 \lim_{n \to 1} \frac{-(V_2 / V_1)^{1 - n}\ln(V_2 / V_1)}{-1} = P_1 V_1 \ln\!\left(\frac{V_2}{V_1}\right),$$

recovering the isothermal ideal-gas law $W_b = m R_{\text{spec}} T \ln(V_2 / V_1) = m R_{\text{spec}} T \ln(P_1 / P_2)$.

Substituting $\Delta U = m c_v(T_2 - T_1)$, $W_b = \frac{m R_{\text{spec}}(T_2 - T_1)}{1 - n}$, and Mayer's identity $R_{\text{spec}} = c_v(k - 1)$ into $Q = \Delta U + W_b$ defines the **polytropic specific heat** $c_n$:

$$Q = m c_v \left(1 - \frac{k - 1}{n - 1}\right)\,(T_2 - T_1) = m\,c_v \left(\frac{n - k}{n - 1}\right)\,(T_2 - T_1) \equiv m c_n \Delta T.$$

This compact formula classifies every polytropic exponent: $n = 0$ gives $c_n = k c_v = c_p$ (isobaric); $n = k$ gives $c_n = 0$ (adiabatic); and $1 < n < k$ gives $c_n < 0$, meaning heat and temperature change have opposite signs (e.g., cooled compression rejects $Q < 0$ while $\Delta T > 0$).

### C. Mayer's Relation and Exact vs. Path-Dependent Differentials

Differentiating ideal-gas enthalpy $h(T) = u(T) + R_{\text{spec}} T$ with respect to $T$ proves **Mayer's relation**:

$$c_p(T) = \frac{\text{d}h}{\text{d}T} = \frac{\text{d}u}{\text{d}T} + R_{\text{spec}} \implies c_p(T) - c_v(T) = R_{\text{spec}}.$$

For general real fluids, $u = u(T, v)$ generalizes this identity to $c_p - c_v = \frac{T v \beta^2}{\kappa_T} \ge 0$, collapsing to $R_{\text{spec}}$ when $\beta = 1/T$ and $\kappa_T = 1/P$.

By Euler's reciprocity criterion, $M(T, V)\,\text{d}T + N(T, V)\,\text{d}V$ is exact if and only if $(\partial M/\partial V)_T = (\partial N/\partial T)_V$. For boundary work $\delta W_b = 0\,\text{d}T + P(T, V)\,\text{d}V$:

$$\left(\frac{\partial M}{\partial V}\right)_T = 0 \neq \left(\frac{\partial P}{\partial T}\right)_V = \frac{m R_{\text{spec}}}{V} \quad \text{(ideal gas)},$$

proving $\delta W_b$ is path-dependent ($\oint \delta W_b \neq 0$ around a closed loop, enabling cyclic work!). Likewise $\delta Q_{\text{rev}} = m c_v\,\text{d}T + P\,\text{d}V$ fails reciprocity until multiplied by the integrating factor $1/T$: $\frac{\delta Q_{\text{rev}}}{T} = \frac{m c_v}{T}\,\text{d}T + \frac{m R_{\text{spec}}}{V}\,\text{d}V$ satisfies $0 = 0$, proving $\text{d}S = \delta Q_{\text{rev}}/T$ is an exact state differential.

## Quantitative Scaling & Regime Comparison

| Process Type | Exponent $n$ | Boundary Work $W_b$ (Ideal Gas) | Polytropic $c_n$ | First-Law Partition ($Q = \Delta U + W_b$) |
| --- | --- | --- | --- | --- |
| Isobaric | $n = 0$ | $P(V_2 - V_1) = m R \Delta T$ | $c_p = k c_v$ | $Q = \Delta H = m c_p \Delta T$ |
| Isothermal | $n = 1$ | $m R T \ln(V_2/V_1) = m R T \ln(P_1/P_2)$ | $\pm\infty$ ($\Delta T = 0$) | $\Delta U = 0 \implies Q = W_b$ |
| Cooled comp. / heated exp. | $1 < n < k$ | $m R (T_2 - T_1)/(1 - n)$ | $c_v(n - k)/(n - 1) < 0$ | $Q$ and $\Delta T$ carry opposite signs |
| Reversible adiabatic | $n = k$ | $m R (T_1 - T_2)/(k - 1)$ | $0$ | $Q = 0 \implies W_b = -\Delta U$ |
| Isochoric (rigid tank) | $n \to \pm\infty$ | $0$ | $c_v$ | $W_b = 0 \implies Q = \Delta U$ |
| Free expansion (vacuum) | Non-polytropic | $0$ (non-quasi-equilibrium) | N/A | $Q = W = 0 \implies \Delta U = 0$ |

## 4. Worked Example: Polytropic Compression of Synthetic Ideal Gas `SynthGas-3`

A closed piston–cylinder encloses $m = 0.800\text{ kg}$ of `SynthGas-3` ($R_{\text{spec}} = 0.287$, $c_v = 0.718$, $c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$, $k = 1.400$) initially at $P_1 = 120.0\text{ kPa}$, $T_1 = 300.0\text{ K}$, compressed quasi-equilibrially along $P V^{1.30} = C$ to $P_2 = 600.0\text{ kPa}$.

1. **Final temperature:**
   $$T_2 = 300.0 \left(\frac{600.0}{120.0}\right)^{(1.30 - 1)/1.30} = 300.0\,(5.00)^{0.23077} = 434.8\text{ K}.$$
2. **Moving-boundary work:**
   $$W_b = \frac{m R_{\text{spec}} (T_2 - T_1)}{1 - n} = \frac{0.800 (0.287)(434.8 - 300.0)}{1 - 1.30} = -103.17\text{ kJ}.$$
3. **Internal energy change and heat transfer:**
   $$\Delta U = 0.800 (0.718)(434.8 - 300.0) = +77.43\text{ kJ}, \qquad Q = \Delta U + W_b = 77.43 - 103.17 = -25.74\text{ kJ}.$$
   Cross-checking with $c_n = 0.718\frac{1.30 - 1.400}{0.30} = -0.2393\text{ kJ/(kg}\cdot\text{K)}$ confirms negative heat transfer ($Q < 0$ rejected during compression since $1 < n < k$).

## 5. Model Breakdown & Engineering Confounders

Polytropic closed-system formulas break down under four physical confounders:
1. **Finite piston speed:** Rapid strokes approaching acoustic speed $c = \sqrt{k R_{\text{spec}} T}$ create pressure waves so $P_{\text{piston}} \neq P_{\text{bulk}}$.
2. **Ring friction and blow-by:** Piston-ring friction dissipates shaft work directly into wall heat outside $\int P_{\text{gas}}\,\text{d}V$, while leakage breaks fixed mass ($\text{d}m \neq 0$).
3. **Variable $c_v(T)$:** High-temperature vibrational excitation lowers $k(T)$, curving $\ln P$ vs. $\ln V$ away from a single exponent $n$.
4. **Real-gas volume dependence:** At high density ($Z \neq 1$), $(\partial u/\partial v)_T = T(\partial P/\partial T)_v - P \neq 0$, invalidating $\Delta u = c_v \Delta T$.

All parameters are synthetic teaching numbers; no reciprocating engine tuning, cylinder design, or physical compression-testing procedure is provided.
