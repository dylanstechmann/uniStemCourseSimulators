# Second Law, Kelvin-Planck and Clausius Statements, Carnot Cycle, and Clausius Inequality

**Course:** Engineering Thermodynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no power-plant, refrigerator, or commercial heat-pump engineering claims.

## 1. Directional Asymmetry and the Two Classical Statements

Countless processes conserve energy under the First Law yet never occur spontaneously: a hot metal block cools toward room temperature without spontaneously reheating from ambient air, and shaft work dissipates completely into internal energy via friction without reversing to lift the shaft weight back up. The **Second Law of Thermodynamics** codifies this directional asymmetry through two logically equivalent postulates:
- **Kelvin–Planck statement:** It is impossible for any device operating on a cycle to receive heat from a single thermal reservoir and produce a net amount of work ($W_{\text{net}} = Q_H$ with $Q_L = 0$ is impossible). A cyclic heat engine must reject nonzero heat $Q_L > 0$ to a lower-temperature sink.
- **Clausius statement:** It is impossible to construct a cyclic device whose sole effect is to transfer heat from a lower-temperature body to a higher-temperature body. Moving heat uphill in temperature requires external work (or equivalent high-grade thermal input).

Violation of either statement implies violation of the other: coupling a hypothetical Kelvin–Planck violator ($W = Q_H$) to an ordinary refrigerator would pump heat from $T_L$ to $T_H$ with zero net external work, violating Clausius.

## 2. Heat Engines, Refrigerators, Heat Pumps, and Reversible Limits

Any cyclic **heat engine** operating between a high-temperature source ($T_H$) and low-temperature sink ($T_L$) converts a fraction of heat input $Q_H$ into net work $W_{\text{net}} = Q_H - Q_L$, characterized by **thermal efficiency**:

$$\eta_{\text{th}} = \frac{W_{\text{net}}}{Q_H} = 1 - \frac{Q_L}{Q_H} < 1.$$

Reversed cycles move heat $Q_L$ from the cold space ($T_L$) to the warm space ($T_H$) using net work input $W_{\text{net,in}} = Q_H - Q_L$. Performance is measured by the **coefficient of performance (COP)**, which regularly exceeds $1$:

$$\text{COP}_R = \frac{Q_L}{W_{\text{net,in}}} = \frac{Q_L}{Q_H - Q_L}, \qquad \text{COP}_{HP} = \frac{Q_H}{W_{\text{net,in}}} = \frac{Q_H}{Q_H - Q_L} = \text{COP}_R + 1.$$

A process is **internally reversible** if no irreversibilities occur inside system boundaries (no friction, unrestrained expansion, mixing of dissimilar streams, or finite-$\Delta T$ internal heat conduction), and **totally reversible** if surroundings also experience zero irreversibilities. **Carnot's two corollaries** prove that:
1. No cyclic heat engine operating between fixed reservoirs $T_H$ and $T_L$ can exceed the thermal efficiency of a reversible engine operating between the same two reservoirs.
2. All totally reversible engines operating between the same $T_H$ and $T_L$ have the exact same efficiency, independent of working fluid.

Defining the Kelvin thermodynamic temperature scale such that $(Q_H / Q_L)_{\text{rev}} = T_H / T_L$ (with $T$ strictly in kelvin!) yields the **Carnot bounds**:

$$\eta_{\text{th,rev}} = 1 - \frac{T_L}{T_H}, \qquad \text{COP}_{R,\text{rev}} = \frac{T_L}{T_H - T_L}, \qquad \text{COP}_{HP,\text{rev}} = \frac{T_H}{T_H - T_L}.$$

Any real cycle between $T_H$ and $T_L$ satisfies $\eta_{\text{th}} < \eta_{\text{th,rev}}$ (irreversible) or $\eta_{\text{th}} = \eta_{\text{th,rev}}$ (totally reversible); any claim with $\eta_{\text{th}} > \eta_{\text{th,rev}}$ is physically impossible.

## 3. The Clausius Inequality and Origin of Entropy

Applying Carnot's theorem across an arbitrary cycle exchanging differential heat $\delta Q$ across boundaries at local boundary temperature $T_b$ produces the **Clausius inequality**:

$$\oint \frac{\delta Q}{T_b} \le 0,$$

where equality holds if and only if the cycle is **internally reversible**, and strict inequality ($< 0$) indicates internal irreversibilities. Because $\oint (\delta Q / T)_{\text{int,rev}} = 0$ around every closed loop, the integrand $(\delta Q / T)_{\text{int,rev}}$ is an exact differential of a new thermodynamic state property, **entropy** $S$:

$$\text{d}S \equiv \left(\frac{\delta Q}{T}\right)_{\text{int,rev}} \quad [\text{kJ/K}].$$

Thus, the Clausius inequality directly anchors entropy as a state function and distinguishes reversible heat transfer from irreversible entropy generation.

## 4. Worked Example: Carnot Engine Driving a Synthetic Heat Pump

A synthetic reversible Carnot heat engine operates between a source at $T_H = 900.0\text{ K}$ and ambient sink $T_0 = 300.0\text{ K}$, receiving $\dot{Q}_H = 180.0\text{ kW}$. All shaft power produced by this engine drives a reversible Carnot heat pump maintaining a synthetic chamber at $T_{\text{warm}} = 320.0\text{ K}$ by extracting heat from ambient $T_0 = 300.0\text{ K}$.

1. **Carnot engine efficiency and power output:**
   $$\eta_{\text{th,rev}} = 1 - \frac{300.0}{900.0} = \frac{2}{3} = 0.6667, \qquad \dot{W}_{\text{net}} = \eta_{\text{th,rev}} \dot{Q}_H = 0.6667 \times 180.0 = 120.0\text{ kW}.$$
   Heat rejected by the engine to $300.0\text{ K}$ is $\dot{Q}_{0,\text{eng}} = 180.0 - 120.0 = 60.0\text{ kW}$.
2. **Carnot heat pump COP and heating delivery:**
   $$\text{COP}_{HP,\text{rev}} = \frac{320.0}{320.0 - 300.0} = \frac{320.0}{20.0} = 16.00.$$
   With $\dot{W}_{\text{in}} = 120.0\text{ kW}$:
   $$\dot{Q}_{\text{warm}} = \text{COP}_{HP,\text{rev}} \dot{W}_{\text{in}} = 16.00 \times 120.0 = 1920.0\text{ kW},$$
   extracting $\dot{Q}_{0,\text{HP}} = 1920.0 - 120.0 = 1800.0\text{ kW}$ from ambient.
3. **Overall Clausius check:** For the combined reversible system, net entropy change of all three reservoirs is $-\frac{180.0}{900.0} + \frac{1920.0}{320.0} + \frac{60.0 - 1800.0}{300.0} = -0.200 + 6.000 - 5.800 = 0.000\text{ kW/K}$, confirming reversibility. If an actual engine claimed $\dot{W}_{\text{net}} = 130.0\text{ kW}$ from the same $900.0\text{ K} / 300.0\text{ K}$ reservoirs, $\eta_{\text{th}} = 0.7222 > 0.6667$ would violate the Second Law.

## 5. Model Boundaries and Non-Operational Scope

Carnot limits assume isothermal reservoir heat transfer across infinitesimal temperature differences ($\Delta T \to 0$) and zero cycle time or zero irreversibility—conditions producing zero finite power in endoreversible finite-time heat transfer. Remember always to insert absolute kelvin temperatures ($T\text{ [K]}$) in Carnot ratios; substituting Celsius yields fatal errors. All reservoir parameters above are synthetic teaching inputs; no commercial plant, heat-pump installation, or equipment specification is supplied.
