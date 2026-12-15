# Closed-System First Law, Moving-Boundary Work, Polytropic Processes, and Internal Energy

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no engine calibration, cylinder-head design, or physical testing claims.

## 1. Energy Conservation for a Closed System

The **First Law of Thermodynamics** asserts that total energy $E$ is conserved across any process. For a closed system undergoing a change between equilibrium states $1$ and $2$:

$$\Delta E = \Delta U + \Delta KE + \Delta PE = Q_{12} - W_{12},$$

where $Q_{12}$ is net heat **transferred into** the system ($>0$ into system) and $W_{12}$ is net work **performed by** the system ($>0$ out of system). Stationary systems with negligible bulk velocity and elevation change satisfy $\Delta KE = \Delta PE = 0$, reducing the closed-system energy balance to:

$$\Delta U = m(u_2 - u_1) = Q - W, \qquad \text{or in rate form:} \quad \frac{\text{d}U}{\text{d}t} = \dot{Q} - \dot{W}.$$

Crucially, $U$ is a **state property** (exact differential $\text{d}U$), so $\Delta U$ depends only on endpoints $1$ and $2$, whereas $Q$ and $W$ are **path functions** (inexact differentials $\delta Q, \delta W$) whose integrals depend on the trajectory on a $P\text{-}V$ diagram. For any closed thermodynamic cycle returning to state $1$, $\oint \text{d}U = 0$, implying $Q_{\text{net}} = W_{\text{net}}$.

## 2. Quasi-Equilibrium Moving-Boundary Work and Polytropic Paths

When a boundary expands or compresses slowly enough that pressure $P$ remains spatially uniform throughout the system (**quasi-equilibrium process**), the differential moving-boundary work performed by the system is $\delta W_b = P\,\text{d}V$, so:

$$W_b = \int_{V_1}^{V_2} P\,\text{d}V = m \int_{v_1}^{v_2} P\,\text{d}v.$$

Geometrically, $W_b$ equals the signed area beneath the process curve on a $P\text{-}V$ diagram ($W_b > 0$ for expansion, $W_b < 0$ for compression). Rapid non-quasi-equilibrium expansion against a vacuum (free expansion) yields $W_b = 0$ even though $V_2 > V_1$, because no resisting pressure acts at the moving boundary; $\int P_{\text{system}}\,\text{d}V$ applies strictly to reversible, quasi-equilibrium boundaries.

Many synthetic gas compression and expansion paths follow a **polytropic process** defined by $P V^n = C$ (constant $n \in \mathbb{R}$):
- **Isobaric ($n = 0$):** $P = \text{const}$, $W_b = P(V_2 - V_1)$.
- **Isochoric ($n \to \pm\infty$):** $V = \text{const}$, $W_b = 0$.
- **Isothermal ideal gas ($n = 1$):** $P V = m R T = \text{const}$, giving
  $$W_b = P_1 V_1 \ln\!\left(\frac{V_2}{V_1}\right) = m R T \ln\!\left(\frac{V_2}{V_1}\right) = m R T \ln\!\left(\frac{P_1}{P_2}\right).$$
- **General polytropic ($n \neq 1$):**
  $$W_b = \frac{P_2 V_2 - P_1 V_1}{1 - n} = \frac{m R (T_2 - T_1)}{1 - n} \quad \text{(ideal gas)}.$$
- **Reversible adiabatic ideal gas with constant specific heats ($n = k = c_p/c_v$):** $Q = 0$, so $W_b = -\Delta U = m c_v (T_1 - T_2) = \frac{P_1 V_1 - P_2 V_2}{k - 1}$.

## 3. Internal Energy, Enthalpy, and Constant vs. Variable Specific Heats

Specific heats at constant volume and constant pressure are defined universally as thermodynamic state derivatives:

$$c_v \equiv \left(\frac{\partial u}{\partial T}\right)_v, \qquad c_p \equiv \left(\frac{\partial h}{\partial T}\right)_P, \qquad h \equiv u + P v.$$

For an ideal gas, $u$ and $h$ depend solely on $T$, so partial derivatives become ordinary derivatives: $\text{d}u = c_v(T)\,\text{d}T$ and $\text{d}h = c_p(T)\,\text{d}T$. Under the **cold-air-standard (constant-specific-heat) assumption**, $\Delta u = c_v (T_2 - T_1)$ and $\Delta h = c_p (T_2 - T_1)$, with $k = c_p / c_v$ and $c_p - c_v = R_{\text{spec}}$. When temperature swings exceed several hundred kelvin, vibrational modes activate and $c_v(T), c_p(T)$ vary noticeably; exact ideal-gas evaluation then integrates polynomial $c_p(T)$ or uses tabulated ideal-gas $u(T), h(T)$ evaluated at the midpoint or endpoints.

In systems combining moving boundaries with rigid-shaft electrical or paddle-wheel inputs ($W_{\text{shaft}}$ or $W_{\text{elec}}$), total work is $W = W_b + W_{\text{other}}$. Note that paddle-wheel stirring always transfers work **into** the system ($W_{\text{shaft}} < 0$), increasing $U$ even in an adiabatic rigid vessel ($W_b = 0, Q = 0 \implies \Delta U = -W_{\text{shaft}} > 0$).

## 4. Worked Example: Polytropic Compression of Synthetic Ideal Gas `SynthGas-3`

A closed piston–cylinder encloses $m = 0.800\text{ kg}$ of synthetic ideal gas `SynthGas-3` ($R_{\text{spec}} = 0.287\text{ kJ/(kg}\cdot\text{K)}$, constant $c_v = 0.718\text{ kJ/(kg}\cdot\text{K)}$, $c_p = 1.005\text{ kJ/(kg}\cdot\text{K)}$) initially at $P_1 = 120.0\text{ kPa}$ and $T_1 = 300.0\text{ K}$. The gas is compressed quasi-equilibrially along a polytropic path $P V^{1.30} = C$ to $P_2 = 600.0\text{ kPa}$.

1. **Final temperature:** Using $T_2 / T_1 = (P_2 / P_1)^{(n-1)/n}$:
   $$T_2 = 300.0 \left(\frac{600.0}{120.0}\right)^{(1.30 - 1)/1.30} = 300.0 (5.00)^{0.23077} = 434.8\text{ K}.$$
2. **Moving-boundary work:**
   $$W_b = \frac{m R_{\text{spec}} (T_2 - T_1)}{1 - n} = \frac{0.800 (0.287)(434.8 - 300.0)}{1 - 1.30} = \frac{30.950}{-0.30} = -103.17\text{ kJ}.$$
   The negative sign confirms that $103.17\text{ kJ}$ of work is supplied **to** the gas during compression.
3. **Internal energy change:**
   $$\Delta U = m c_v (T_2 - T_1) = 0.800 (0.718)(434.8 - 300.0) = +77.43\text{ kJ}.$$
4. **Heat transfer:** From $Q = \Delta U + W_b$:
   $$Q = 77.43 + (-103.17) = -25.74\text{ kJ}.$$
   Because $n = 1.30 < k = 1.40$, $25.74\text{ kJ}$ of heat must be rejected from the cylinder during compression to keep the temperature rise below that of an adiabatic ($n = 1.40$) compression.

## 5. Model Boundaries and Non-Operational Scope

Closed-system polytropic formulas assume uniform internal pressure and temperature throughout the gas volume (valid when piston speed is far below acoustic speed), zero piston-ring blow-by leakage, and constant specific heats across the temperature window. Real-gas effects at high pressures invalidates $u = u(T)$. All parameters are synthetic teaching numbers; no reciprocating engine tuning, cylinder design, or physical compression-testing procedure is provided.
