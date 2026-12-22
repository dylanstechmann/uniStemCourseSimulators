**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Pinch analysis, HEN synthesis and utility shaft-work integration

## Learning objectives

- Derive shifted-temperature intervals and problem-table enthalpy cascades to compute thermodynamic minimum hot and cold utility targets ($Q_{H,\min}, Q_{C,\min}$) and pinch locations for any stated $\Delta T_{\min}$.
- Derive Second-Law Gouy–Stodola heat-exchanger exergy destruction ($\dot{E}_{x,\text{dest}}$) and backpressure Rankine cogeneration shaft power to place utilities, turbines and heat pumps rigorously relative to the pinch.
- Apply HEN stream-count/$CP$ feasibility and stream-splitting rules above and below the pinch while enforcing fail-closed **HOLD** gates for missing fouling, control-bypass or utility-reliability evidence.

## 1. Shifted temperatures and the problem-table cascade

In Module 1, heat recovery was screened through a First-Law scalar ceiling $\min(\dot{Q}_H, \dot{Q}_C)$ that deferred Second-Law temperature feasibility. **Pinch analysis** (Linnhoff methodology) establishes exact thermodynamic utility targets *before* any heat-exchanger network (HEN) topology is drawn. Given a declared minimum approach temperature $\Delta T_{\min} > 0$, define shifted (interval) temperatures $T^*$ by lowering every hot stream by $\Delta T_{\min}/2$ and raising every cold stream by $\Delta T_{\min}/2$:

$$T_H^* = T_H - \frac{\Delta T_{\min}}{2}, \qquad T_C^* = T_C + \frac{\Delta T_{\min}}{2}.$$

Whenever $T_H^* \ge T_C^*$ inside any interval $[T_{k+1}^*, T_k^*]$, actual temperatures automatically satisfy $T_H - T_C \ge \Delta T_{\min}$. Sorting all unique supply and target shifted temperatures from highest ($T_1^*$) to lowest ($T_{m+1}^*$) partitions the process into $m$ intervals. For interval $k$ spanning $\Delta T_k^* = T_k^* - T_{k+1}^*$, the net enthalpy residual is:

$$\Delta H_k = \left(\sum_{i \in \mathcal{H}_k} CP_{H,i} - \sum_{j \in \mathcal{C}_k} CP_{C,j}\right)\Delta T_k^*,$$

where $CP = \dot{m} c_p$ is the stream heat-capacity flow rate ($\text{kW/K}$). Cascading residuals downward from zero initial hot utility defines cumulative heat flows $R_0 = 0$, $R_k = R_{k-1} + \Delta H_k$. Because the Second Law prohibits heat from flowing uphill from colder intervals to hotter intervals, every corrected cascade value must remain non-negative, fixing the exact minimum hot utility, minimum cold utility and maximum process-to-process heat recovery:

$$Q_{H,\min} = \max\!\left(0,\,-\min_{1 \le k \le m} R_k\right), \qquad Q_{C,\min} = R_m + Q_{H,\min}, \qquad Q_{\text{rec},\max} = \sum \dot{Q}_H - Q_{C,\min} = \sum \dot{Q}_C - Q_{H,\min}.$$

Verify this on the synthetic baseline with $\Delta T_{\min} = 10\text{ K}$: hot stream `H1` cools from $440\text{ K}$ to $320\text{ K}$ at $CP_H = 4.0\text{ kW/K}$ ($\dot{Q}_H = 480\text{ kW}$), and cold stream `C1` heats from $330\text{ K}$ to $410\text{ K}$ at $CP_C = 5.5\text{ kW/K}$ ($\dot{Q}_C = 440\text{ kW}$). A naive First-Law balance ($480 > 440\text{ kW}$) would falsely predict zero hot utility! Shifting by $\Delta T_{\min}/2 = 5\text{ K}$ maps `H1` to $[435, 315]\text{ K}$ and `C1` to $[335, 415]\text{ K}$:

1. Interval 1 ($[435, 415]\text{ K}$, `H1` only): $\Delta H_1 = 4.0 \times 20 = +80\text{ kW}$; unadjusted $R_1 = +80\text{ kW}$.
2. Interval 2 ($[415, 335]\text{ K}$, `H1` and `C1`): $\Delta H_2 = (4.0 - 5.5) \times 80 = -120\text{ kW}$; unadjusted $R_2 = -40\text{ kW}$.
3. Interval 3 ($[335, 315]\text{ K}$, `H1` only): $\Delta H_3 = 4.0 \times 20 = +80\text{ kW}$; unadjusted $R_3 = +40\text{ kW}$.

Because $\min R_k = -40\text{ kW}$, we obtain $Q_{H,\min} = 40\text{ kW}$, shifted cascade $40 \to 120 \to 0 \to 80\text{ kW}$, pinch at $T^* = 335\text{ K}$ (actual $340\text{ K}$ hot / $330\text{ K}$ cold), $Q_{C,\min} = 80\text{ kW}$, and $Q_{\text{rec},\max} = 480 - 80 = 440 - 40 = 400\text{ kW}$. These targets are thermodynamic bounds only—never TEMA shell-and-tube area ratings or pressure-drop approvals.

## 2. Pinch decomposition, stream-splitting rules and $\Delta T_{\min}$ trade-off

The pinch splits the process into a net **heat sink above the pinch** (requiring only $Q_{H,\min}$) and a net **heat source below the pinch** (rejecting only $Q_{C,\min}$). Achieving minimum utility targets obeys three strict golden rules: (1) **no heat transfer across the pinch** (moving $Q_x$ across the pinch penalizes *both* $Q_{H,\min}$ and $Q_{C,\min}$ by $+Q_x$, doubling the utility penalty); (2) **no external cooling above the pinch**; and (3) **no external heating below the pinch**.

Synthesizing conceptual matches starting immediately at the pinch requires strict stream-count and $CP$ inequalities so local temperature approaches never shrink below $\Delta T_{\min}$ moving away from the pinch:

$$\text{Above the pinch:}\quad N_H \le N_C \quad \text{and} \quad CP_H \le CP_C \quad (\text{every pinch match}),$$

$$\text{Below the pinch:}\quad N_C \le N_H \quad \text{and} \quad CP_C \le CP_H \quad (\text{every pinch match}).$$

Whenever stream counts or $CP$ values violate these inequalities, stream splitting is mandatory before assigning matches. Moreover, selecting $\Delta T_{\min}$ governs the classic capital-energy trade-off: shrinking $\Delta T_{\min}$ reduces utility bills ($Q_{H,\min}, Q_{C,\min}$) but shrinks logarithmic mean temperature difference ($\Delta T_{\text{lm}}$), driving required exchanger area $A \approx Q / (U \Delta T_{\text{lm}})$ asymptotically upward toward infinity as $\Delta T_{\min} \to 0$.

## 3. Second-Law exergy destruction and utility shaft-work integration

### 3.1 Gouy–Stodola exergy destruction across finite temperature differences

Every finite temperature drop in a heat exchanger generates irreversible entropy and destroys mechanical work potential (exergy). Consider steady heat duty $\dot{Q}$ transferred from an isothermal hot stream at absolute temperature $T_H$ to an isothermal cold sink at $T_C < T_H$ in an environment with ambient dead-state temperature $T_0$. Writing the steady entropy balance across the exchanger control volume yields entropy generation rate $\dot{S}_{\text{gen}}$:

$$\dot{S}_{\text{gen}} = \frac{\dot{Q}}{T_C} - \frac{\dot{Q}}{T_H} = \dot{Q}\left(\frac{1}{T_C} - \frac{1}{T_H}\right) = \dot{Q}\,\frac{T_H - T_C}{T_H T_C} > 0.$$

By the **Gouy–Stodola theorem**, the rate of lost work (exergy destruction) equals $T_0 \dot{S}_{\text{gen}}$:

$$\dot{E}_{x,\text{dest}} = T_0\,\dot{S}_{\text{gen}} = T_0\,\dot{Q}\left(\frac{1}{T_C} - \frac{1}{T_H}\right) = \dot{Q}\,T_0\,\frac{T_H - T_C}{T_H T_C}.$$

Note the equivalent Carnot interpretation: transferring $\dot{Q}$ at $T_H$ carries thermal exergy $\dot{Q}(1 - T_0/T_H)$, while receiving it at $T_C$ preserves only $\dot{Q}(1 - T_0/T_C)$, destroying the difference $\dot{Q} T_0 (1/T_C - 1/T_H)$. For a synthetic condensing-to-boiling match transferring $\dot{Q} = 600\text{ kW}$ from $T_H = 500\text{ K}$ to $T_C = 400\text{ K}$ at $T_0 = 300\text{ K}$, $\dot{E}_{x,\text{dest}} = 300(600)(1/400 - 1/500) = 90.0\text{ kW}$ (not the simple Carnot work $600(1 - 400/500) = 120.0\text{ kW}$, which omits the $T_0/T_C$ ambient reference factor!). Large driving forces ($T_H \gg T_C$)—especially downgrading high-pressure utility steam to low-temperature heating below the pinch—destroy substantial shaft-work potential.

### 3.2 Rankine cogeneration turbines and heat-pump placement

Site-wide utility integration places backpressure steam turbines **above the pinch** so turbine exhaust latent heat satisfies process heat demand ($Q_{H,\min}$) rather than dumping to cooling water, converting fuel enthalpy into electricity at near-unity marginal thermal utilization. Conversely, exhausting turbine steam below the pinch simply adds cooling load. For generic steam flow $\dot{m}$ expanding from inlet enthalpy $h_{\text{in}}$ to actual exhaust enthalpy $h_{\text{out}} = h_{\text{in}} - \eta_{\text{is}}(h_{\text{in}} - h_{\text{out,is}})$ with mechanical-electrical efficiency $\eta_m$, delivered electrical shaft power is:

$$\dot{W}_{\text{el}} = \dot{m}\,(h_{\text{in}} - h_{\text{out}})\,\eta_m.$$

With $\dot{m} = 10.0\text{ kg/s}$, $h_{\text{in}} = 3200\text{ kJ/kg}$, actual $h_{\text{out}} = 2750\text{ kJ/kg}$ (versus isentropic limit $2600\text{ kJ/kg}$) and $\eta_m = 0.96$, $\dot{W}_{\text{el}} = 10.0(3200 - 2750)(0.96) = 4320\text{ kW}$; using the ideal isentropic drop would overstate shaft work by $33.3\%$. Similarly, industrial heat pumps and mechanical vapor recompression save primary energy **only** when lifting waste heat from below the pinch to above the pinch; lifting entirely within one side of the pinch merely converts high-grade shaft work into unnecessary heat or cooling load.

## 4. Quantitative comparison: pinch, exergy and utility placement trade-offs

| Integration Decision | Governing Thermodynamic Relation | Baseline Synthetic Output | Second-Law / Operability Consequence | Mandatory G1–G3 Evidence |
| --- | --- | --- | --- | --- |
| Problem-table targeting | $Q_{H,\min} = \max(0, -\min R_k)$ | $Q_{H,\min}=40, Q_{C,\min}=80, Q_{\text{rec}}=400\text{ kW}$ | Exposes pinch at $T^*=335\text{ K}$ missed by First-Law sum | Stream $CP(T)$ accuracy & phase-change plateaus |
| Crossing the pinch by $Q_x$ | $\Delta Q_H = +Q_x,\; \Delta Q_C = +Q_x$ | Doubles utility penalty ($2 Q_x$) | Destroys exergy and inflates both furnace and cooling tower loads | Audit match table against $T_{\text{pinch}}^*$ |
| Exchanger exergy loss | $\dot{E}_{x,\text{dest}} = T_0 \dot{Q}(1/T_C - 1/T_H)$ | $90.0\text{ kW}$ ($600\text{ kW}$, $500 \to 400\text{ K}$) | Quantifies lost shaft work across oversized $\Delta T$ | Balance $\dot{E}_{x,\text{dest}}$ against exchanger area cost |
| Backpressure turbine | $\dot{W}_{\text{el}} = \dot{m}(h_{\text{in}} - h_{\text{out}})\eta_m$ | $4320\text{ kW}$ (actual vs $5760\text{ kW}$ isentropic) | Appropriate only when exhaust condenses above the pinch | Actual turbine efficiency curve & backup header |
| Heat pump placement | Lift across pinch ($\text{COP} = \dot{Q}_H / \dot{W}$) | Saves $Q_H$ and $Q_C$ simultaneously | Useless or energy-negative if placed wholly above or below pinch | Compressor reliability, $\Delta T_{\text{lift}}$ & tariff check |

## 5. Operability, fouling failure modes and HOLD criteria

Maximum heat recovery creates tightly coupled feedback paths where a fouling layer or flow upset on one process stream propagates thermal disturbances across the entire plant. Four recurrent failure modes arise in HEN design: (1) computing global enthalpy deficits instead of shifted problem-table cascades; (2) crossing the pinch with process matches, distillation reboilers/condensers or steam exhausts; (3) violating pinch $CP$ feasibility rules without stream splitting; and (4) ignoring startup heaters, control bypasses, minimum turndown velocities, fouling margins and blocked-in thermal-expansion relief scenarios. Missing fouling resistance bounds, unverified bypass controllability or absent backup utility capacity keeps G1–G3 on **HOLD**.

## Scope and sources

Link-only references for this module are [U.S. Department of Energy — Process Heating Systems](https://www.energy.gov/eere/amo/process-heating) and [MIT OCW 10.490 Integrated Chemical Engineering I Projects](https://ocw.mit.edu/courses/10-490-integrated-chemical-engineering-i-fall-2006/pages/projects/). No third-party tool, proprietary pinch software, exchanger rating sheet or operating setpoint is imported. All streams, utilities and shaft-work numbers are synthetic teaching constructions; real HEN and utility integration requires qualified process, thermal-hydraulic, mechanical and safety reviewers against current authoritative standards.
