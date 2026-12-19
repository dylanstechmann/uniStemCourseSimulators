# Second Law, Kelvin-Planck and Clausius Statements, Carnot Cycle, and Clausius Inequality

**Course:** Engineering Thermodynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no power-plant, refrigerator, or commercial heat-pump engineering claims.

## 1. Directional Asymmetry and the Two Classical Statements

Processes can conserve energy under the First Law yet remain physically impossible: heat never flows spontaneously from cold to hot, and friction never reverses to lift a shaft weight. The **Second Law of Thermodynamics** codifies directional asymmetry through two equivalent postulates:
- **Kelvin–Planck statement:** No cyclic device can receive heat from a single thermal reservoir and convert all of it into net work ($W_{\text{net}} = Q_H$ with $Q_L = 0$ is impossible).
- **Clausius statement:** No cyclic device can have as its sole effect the transfer of heat from a cooler body to a hotter body without work or higher-grade thermal input.

## 2. Heat Engines, Refrigerators, Heat Pumps, and Reversible Limits

A cyclic **heat engine** between source $T_H$ and sink $T_L$ delivers net work $W_{\text{net}} = Q_H - Q_L$ with **thermal efficiency**:

$$\eta_{\text{th}} = \frac{W_{\text{net}}}{Q_H} = 1 - \frac{Q_L}{Q_H} < 1.$$

Reversed cycles move $Q_L$ from $T_L$ to $T_H$ using net work input $W_{\text{net,in}} = Q_H - Q_L$, rated by **coefficient of performance (COP)**:

$$\text{COP}_R = \frac{Q_L}{W_{\text{net,in}}} = \frac{Q_L}{Q_H - Q_L}, \qquad \text{COP}_{HP} = \frac{Q_H}{W_{\text{net,in}}} = \frac{Q_H}{Q_H - Q_L} = \text{COP}_R + 1.$$

A process is **internally reversible** if no internal friction, unrestrained expansion, mixing, or finite-$\Delta T$ conduction occurs, and **totally reversible** if surroundings also suffer zero irreversibility. **Carnot's corollaries** show that no engine between fixed $(T_H, T_L)$ exceeds a reversible engine's efficiency, and all totally reversible engines between $(T_H, T_L)$ share the exact same efficiency regardless of working fluid. Defining the Kelvin temperature scale via $(Q_H / Q_L)_{\text{rev}} = T_H / T_L$ sets universal performance ceilings.

## 3. First-Principles Derivation

### A. Equivalence Proof of Kelvin–Planck and Clausius Statements

Prove $\text{KP} \iff \text{Clausius}$ via both contrapositives:
1. **$\neg\text{KP} \implies \neg\text{Clausius}$:** Suppose a cyclic KP-violator $E^*$ draws $Q_H > 0$ solely from $T_H$ and outputs $W = Q_H$ ($Q_L = 0$). Supply $W$ to an ordinary refrigerator $R$ pulling $Q_L > 0$ from $T_L$ and rejecting $Q_L + Q_H$ to $T_H$. The composite cycle $E^* + R$ requires zero net external work ($W_{\text{net}} = 0$) yet transfers net heat $Q_L$ uphill from $T_L$ to $T_H$—violating Clausius!
2. **$\neg\text{Clausius} \implies \neg\text{KP}$:** Suppose a cyclic Clausius-violator $C^*$ transfers $Q_L > 0$ spontaneously from $T_L$ to $T_H$ with $W = 0$. Pair $C^*$ with an ordinary engine $E$ absorbing $Q_H > Q_L$ from $T_H$, rejecting $Q_L$ to $T_L$, and producing $W_{\text{net}} = Q_H - Q_L > 0$. Reservoir $T_L$ sees zero net transfer ($Q_L - Q_L = 0$) and cancels out, leaving a cyclic composite $C^* + E$ converting net heat $(Q_H - Q_L)$ from the *single* reservoir $T_H$ completely into work—violating Kelvin–Planck!

### B. Carnot Cycle Efficiency from Two Isotherms and Two Adiabats

Consider a closed ideal-gas **Carnot cycle** executing four reversible steps between $T_H$ and $T_L$:
- **1 → 2 (Isothermal expansion at $T_H$, $\Delta U_{12} = 0$):** $Q_H = W_{12} = m R_{\text{spec}} T_H \ln(V_2 / V_1) > 0$.
- **2 → 3 (Reversible adiabatic expansion $T_H \to T_L$):** $T_H / T_L = (V_3 / V_2)^{k - 1}$.
- **3 → 4 (Isothermal compression at $T_L$, $\Delta U_{34} = 0$):** $Q_L = -W_{34} = m R_{\text{spec}} T_L \ln(V_3 / V_4) > 0$.
- **4 → 1 (Reversible adiabatic compression $T_L \to T_H$):** $T_H / T_L = (V_4 / V_1)^{k - 1}$.

Equating the two adiabatic ratios proves $V_3 / V_2 = V_4 / V_1$, which rearranges to:

$$\frac{V_2}{V_1} = \frac{V_3}{V_4} \implies \ln\!\left(\frac{V_2}{V_1}\right) = \ln\!\left(\frac{V_3}{V_4}\right).$$

Dividing $Q_L$ by $Q_H$ cancels $m$, $R_{\text{spec}}$, and the volume logarithm identically, proving the **Carnot efficiency** and net work per cycle:

$$\frac{Q_L}{Q_H} = \frac{T_L}{T_H}, \qquad \eta_{\text{th,rev}} = 1 - \frac{T_L}{T_H}, \qquad W_{\text{net}} = m R_{\text{spec}}\,(T_H - T_L)\,\ln\!\left(\frac{V_2}{V_1}\right).$$

By Carnot's second corollary, every totally reversible engine shares $Q_L/Q_H = T_L/T_H$ regardless of fluid. Reversing the cycle substitutes $(Q_H/Q_L)_{\text{rev}} = T_H/T_L$ directly into the COP definitions:

$$\text{COP}_{R,\text{rev}} = \frac{T_L}{T_H - T_L}, \qquad \text{COP}_{HP,\text{rev}} = \frac{T_H}{T_H - T_L} = \text{COP}_{R,\text{rev}} + 1.$$

### C. Derivation of the Clausius Inequality and Origin of Entropy

Let an arbitrary closed cyclic system $C$ receive differential heat $\delta Q$ across boundary segments at local absolute temperature $T_b$ (which may vary smoothly around the cycle). Supply each element $\delta Q$ from a single external reference reservoir held at constant temperature $T_R$ via an auxiliary reversible Carnot engine $R_{\text{aux}}$ operating between $T_R$ and $T_b$. By the Kelvin thermodynamic temperature definition, $R_{\text{aux}}$ draws $\delta Q_R = \frac{T_R}{T_b}\,\delta Q$ from reservoir $T_R$ and delivers differential work $\delta W_{\text{aux}} = \delta Q_R - \delta Q$.

Now consider the combined cyclic system comprising $C$ and all auxiliary reversible engines. After one complete cycle of $C$ and integral cycles of every auxiliary engine, both internal energies return to their initial states ($\Delta E_{\text{combined}} = 0$). Applying the First Law to the combined boundary—which exchanges heat exclusively with the *single* reservoir $T_R$—shows that total net work output equals total heat drawn from $T_R$:

$$W_{\text{combined}} = W_C + \oint \delta W_{\text{aux}} = \oint \delta Q_R = T_R \oint \frac{\delta Q}{T_b}.$$

The Kelvin–Planck statement forbids any cyclic device interacting with a single reservoir from delivering strictly positive net work, forcing $W_{\text{combined}} \le 0$. Because absolute temperature is strictly positive ($T_R > 0$), dividing both sides by $T_R$ proves the **Clausius inequality**:

$$\oint \frac{\delta Q}{T_b} \le 0.$$

Now suppose cycle $C$ is **internally reversible**. Every step can be run backward with identical magnitude and reversed sign ($\delta Q_{\text{rev,back}} = -\delta Q_{\text{rev}}$), requiring simultaneously $\oint (\delta Q/T) \le 0$ and $-\oint (\delta Q/T) \le 0$. These two inequalities hold together if and only if exact equality holds:

$$\oint \left(\frac{\delta Q}{T}\right)_{\text{int,rev}} = 0.$$

By vector calculus, a differential whose closed-loop integral vanishes around every reversible loop between states $1$ and $2$ must be independent of path—establishing the existence of a new thermodynamic state property, **entropy** $S$:

$$\text{d}S \equiv \left(\frac{\delta Q}{T}\right)_{\text{int,rev}} \quad [\text{kJ/K}], \qquad S_2 - S_1 = \int_1^2 \left(\frac{\delta Q}{T}\right)_{\text{int,rev}}.$$

Any real cycle with internal irreversibilities yields $\oint \delta Q / T_b < 0$, and the deficit $-\oint \delta Q / T_b > 0$ equals total cyclic entropy generation $S_{\text{gen,cycle}}$; any claimed cycle with $\oint \delta Q / T_b > 0$ is physically impossible.

## Quantitative Scaling & Regime Comparison

| Cycle Class / Regime | Efficiency / COP Bound | Scaling with $(T_H, T_L)$ | $\oint \delta Q / T_b$ | Admissibility |
| --- | --- | --- | --- | --- |
| Reversible Carnot engine | $\eta = 1 - T_L/T_H$ | $\to 1$ only as $T_L/T_H \to 0$ | $= 0$ | Upper theoretical limit |
| Irreversible heat engine | $0 \le \eta < 1 - T_L/T_H$ | Degraded by internal $\dot{S}_{\text{gen}}$ & $\Delta T$ | $< 0$ | All real engines |
| Reversible refrigerator | $\text{COP}_R = T_L / (T_H - T_L)$ | Diverges as $T_H - T_L \to 0$ | $= 0$ | Upper cooling limit |
| Reversible heat pump | $\text{COP}_{HP} = T_H / (T_H - T_L)$ | Strictly $\ge 1$; $\text{COP}_R + 1$ | $= 0$ | Upper heating limit |
| Over-Carnot claim | $\eta > \eta_{\text{rev}}$ or $\text{COP} > \text{COP}_{\text{rev}}$ | Violates KP and Clausius | $> 0$ | Physically impossible |

## 4. Worked Example: Carnot Engine Driving a Synthetic Heat Pump

A reversible Carnot engine between $T_H = 900.0\text{ K}$ and $T_0 = 300.0\text{ K}$ receives $\dot{Q}_H = 180.0\text{ kW}$. All shaft power drives a reversible Carnot heat pump maintaining a synthetic chamber at $T_{\text{warm}} = 320.0\text{ K}$ from ambient $T_0 = 300.0\text{ K}$.

1. **Carnot engine efficiency and power:**
   $$\eta_{\text{th,rev}} = 1 - \frac{300.0}{900.0} = 0.6667, \qquad \dot{W}_{\text{net}} = 0.6667 \times 180.0 = 120.0\text{ kW}, \qquad \dot{Q}_{0,\text{eng}} = 60.0\text{ kW}.$$
2. **Carnot heat pump COP and heat delivery:**
   $$\text{COP}_{HP,\text{rev}} = \frac{320.0}{320.0 - 300.0} = 16.00, \qquad \dot{Q}_{\text{warm}} = 16.00 \times 120.0 = 1920.0\text{ kW},$$
   extracting $\dot{Q}_{0,\text{HP}} = 1800.0\text{ kW}$ from ambient.
3. **Clausius check:** Net reservoir entropy change is $-\frac{180.0}{900.0} + \frac{1920.0}{320.0} + \frac{60.0 - 1800.0}{300.0} = -0.200 + 6.000 - 5.800 = 0.000\text{ kW/K}$. Any claimed engine delivering $130.0\text{ kW}$ ($\eta_{\text{th}} = 0.7222 > 0.6667$) violates the Second Law.

## 5. Model Breakdown & Engineering Confounders

Carnot bounds and the Clausius inequality are often misapplied under four confounders:
1. **Zero-power paradox:** Reversible heat transfer requires $\Delta T \to 0$, giving zero finite power across finite conductance $U A$; an endoreversible maximum-power Curzon–Ahlborn engine achieves $\eta_{\text{CA}} = 1 - \sqrt{T_L/T_H} < 1 - T_L/T_H$.
2. **Variable-temperature sensible reservoirs:** Combustion gases cool as heat leaves; using peak $T_{\max}$ in $1 - T_L/T_{\max}$ overstates the true reversible limit set by entropic mean temperature.
3. **Celsius/Fahrenheit scale error:** Inserting non-absolute temperatures into Carnot ratios yields invalid efficiencies.
4. **Boundary placement:** Moving the control boundary inside versus outside a finite-$\Delta T$ wall shifts heat-transfer irreversibility between internal and external accounting.

All reservoir parameters above are synthetic teaching inputs; no commercial plant, heat-pump installation, or equipment specification is supplied.
