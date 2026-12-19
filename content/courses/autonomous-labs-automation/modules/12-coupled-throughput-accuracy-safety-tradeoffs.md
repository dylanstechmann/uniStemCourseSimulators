# Coupled Throughput-Accuracy-Safety Multi-Objective Trade-Offs in Self-Driving Labs

**Course:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic engineering reading with no physical actuation, safety certification, clinical, or regulatory compliance claims.

Optimizing a single workcell metric in isolation invariably breaks another subsystem: cranking pipetting flow rate $Q$ reduces stage cycle time $t_{\text{pipette}}$ and boosts nominal throughput, yet simultaneously spikes Hagen-Poiseuille suction $\Delta P_{\text{HP}}$, drives cavitation or air-cushion lag $\tau_{\text{lag}}$, and degrades volumetric precision. Navigating these conflicts requires explicit **multi-objective Pareto trade-off analysis** across throughput, gravimetric accuracy, and fail-closed interlock verification overhead.

## 1. Coupled Physics of Flow Rate $Q$ and Tip Radius $r_{\text{tip}}$

Consider varying aspiration flow rate $Q$ and tip orifice radius $r_{\text{tip}}$ on a fixed viscous fluid ($\mu, L_{\text{tip}}, V_d$) dispensing volume $V_{\text{batch}}$ across $N_w$ wells per plate:
1. **Throughput sensitivity:** Active pipetting stroke duration scales inversely with flow rate, $t_{\text{fluid}}(Q) = V_{\text{batch}} / Q$, plus fixed gantry overhead $t_{\text{move}}$ and dwell stabilization wait $t_{\text{wait}} \ge 4\tau_{\text{lag}}$ per aspirate cycle. Because $\tau_{\text{lag}} = \frac{8 \mu L_{\text{tip}} V_d}{\pi P_0 r_{\text{tip}}^4}$ is independent of $Q$, raising $Q$ compresses active stroke time while leaving pneumatic settling time unchanged.
2. **Pressure-drop & cavitation ceiling:** $\Delta P_{\text{HP}} = R_{\text{hyd}} Q \propto Q / r_{\text{tip}}^4$. Exceeding safe suction limits induces dissolved-gas outgassing, cavitation bubbles, or aerosol shear.
3. **Geometric clearance vs. fluidic resistance:** Narrowing $r_{\text{tip}}$ increases radial well clearance $\Delta_{\text{margin}} = r_{\text{well}} - r_{\text{tip}} - 3\sigma_{xy}$ linearly, but raises fluidic resistance by $r_{\text{tip}}^{-4}$.

## 2. Parallelism vs. Watchdog Latency Coupling

Multi-channel (8-channel or 96-channel) pipetting heads multiply throughput without boosting per-tip flow rate $Q$, keeping $\Delta P_{\text{HP}}$ low. However, adding concurrent pressure sensors, barcode scanners, and thermal interlocks onto a single shared polling bus increases controller polling latency $t_{\text{poll}}$, shrinking the fail-closed watchdog latency margin $\Delta t_{\text{margin}} = T_{\text{wd}} - (t_{\text{poll}} + t_{\text{actuate}})$ unless polling rates scale or hardware watchdogs run locally per axis.

## First-Principles Derivation

### Coupled Throughput–CV–Verification Model and Pareto Frontier KKT Conditions

Formulate the coupled autonomous workcell operating point via three continuous/discrete control levers: aspiration flow rate $Q > 0$, inline gravimetric verification sampling fraction $f_{\text{grav}} \in [0, 1]$ (fraction of $N_w$ wells weighed at settling cost $t_{\text{grav}}$ per check), and fail-closed interlock verification handshakes $m_{\text{chk}}$ per plate (barcode cross-checks, enclosure lock reads, and pressure-manifold self-tests taking $\tau_{\text{chk}}$ each, plus bus polling load $m_{\text{chk}}\tau_{\text{bus}}$).

1. **Coupled station cycle time and bottleneck throughput:**
   $$t_{\text{pip}}(Q, f_{\text{grav}}, m_{\text{chk}}) = t_{\text{fixed}} + \frac{V_{\text{batch}}}{Q} + f_{\text{grav}} N_w t_{\text{grav}} + m_{\text{chk}}\tau_{\text{chk}}$$
   where $t_{\text{fixed}} = t_{\text{move}} + t_{\text{wait}}$ aggregates motion and pneumatic settling. Downstream stations (optical reader $t_{\text{reader}}$ and parallel incubator $t_{\text{inc}} / N_{\text{slots}}$) impose an effective downstream floor $T_{\text{down}} = \max(t_{\text{reader}},\, t_{\text{inc}} / N_{\text{slots}})$, fixing steady workcell throughput at:
   $$T_{\text{bn}} = \max\!\big(t_{\text{pip}}(Q, f_{\text{grav}}, m_{\text{chk}}),\ T_{\text{down}}\big), \qquad \text{TP} = \frac{3600}{T_{\text{bn}}} \quad [\text{plates/h}]$$

2. **Coupled gravimetric CV(%) scaling:** Combining mechanical baseline repeatability $\text{CV}_0$, pressure-driven hydrodynamic/outgassing dispersion scaling linearly with viscous suction $\Delta P_{\text{HP}} = R_{\text{hyd}} Q$, and uncalibrated drift variance suppressed by inline gravimetric feedback gain $\gamma_g f_{\text{grav}}$ in quadrature yields:
   $$\text{CV}_{\text{eff}}^2(Q, f_{\text{grav}}) = \text{CV}_0^2 + c_Q\, Q^2 + \frac{\text{CV}_{\text{drift}}^2}{1 + \gamma_g f_{\text{grav}}}, \qquad c_Q = \left(\frac{k_p R_{\text{hyd}}}{\Delta P_{\text{ref}}}\right)^2$$
   Notice the competing monotonicity: raising $Q$ lowers $t_{\text{pip}}$ monotonically ($\partial t_{\text{pip}} / \partial Q = -V_{\text{batch}} / Q^2 < 0$) while inflating $\text{CV}_{\text{eff}}^2$ monotonically ($\partial \text{CV}_{\text{eff}}^2 / \partial Q = 2 c_Q Q > 0$). Likewise, increasing $f_{\text{grav}}$ reduces drift variance while consuming cycle time $N_w t_{\text{grav}} \Delta f_{\text{grav}}$.

3. **Pareto dominance and exact bottleneck ceiling $Q_{\text{bn}}$:** Given minimized objective vector $\mathbf{J}(\mathbf{u}) = \big(T_{\text{bn}}(\mathbf{u}),\, \text{CV}_{\text{eff}}(\mathbf{u}),\, -\Delta t_{\text{margin}}(\mathbf{u})\big)$, design $\mathbf{u}_A$ **Pareto-dominates** $\mathbf{u}_B$ if $J_k(\mathbf{u}_A) \le J_k(\mathbf{u}_B)$ for all $k$ with strict inequality for at least one metric. Solving $t_{\text{pip}}(Q_{\text{bn}}, f_{\text{grav}}, m_{\text{chk}}) = T_{\text{down}}$ gives the exact **downstream bottleneck-matching flow ceiling**:
   $$Q_{\text{bn}} = \frac{V_{\text{batch}}}{T_{\text{down}} - \big(t_{\text{fixed}} + f_{\text{grav}} N_w t_{\text{grav}} + m_{\text{chk}}\tau_{\text{chk}}\big)} \qquad (\text{when denominator } > 0)$$
   For any $Q > Q_{\text{bn}}$, $t_{\text{pip}} < T_{\text{down}}$, so $\partial T_{\text{bn}} / \partial Q = 0$ (zero throughput gain) while $\text{CV}_{\text{eff}}$ and $\Delta P_{\text{HP}}$ keep rising strictly. Therefore **every operating point with $Q > Q_{\text{bn}}$ is strictly Pareto-dominated** by $Q = Q_{\text{bn}}$!

4. **Weighted-sum KKT Pareto frontier derivation:** Within the active pipetting-bottlenecked regime ($Q \le Q_{\text{bn}}$ and cavitation ceiling $Q \le Q_{\text{cav}} = \Delta P_{\max} / R_{\text{hyd}}$), trace the smooth Pareto frontier between cycle time $t_{\text{pip}}(Q)$ and squared error $\text{CV}_{\text{eff}}^2(Q)$ by minimizing the scalarized Lagrangian $\mathcal{L}(Q) = w_1\, t_{\text{pip}}(Q) + w_2\, \text{CV}_{\text{eff}}^2(Q)$ for positive preference weights $(w_1, w_2)$. Setting the first derivative to zero gives the exact stationarity condition:
   $$\frac{d\mathcal{L}}{dQ} = -\frac{w_1 V_{\text{batch}}}{Q^2} + 2 w_2 c_Q Q = 0 \implies Q^3 = \frac{w_1 V_{\text{batch}}}{2 w_2 c_Q}$$
   Confirming convexity via $\frac{d^2\mathcal{L}}{dQ^2} = \frac{2 w_1 V_{\text{batch}}}{Q^3} + 2 w_2 c_Q > 0$ proves that the unique interior Pareto-optimal flow rate scales as the **cube root** of batch volume and weight ratio:
   $$Q^* = \left(\frac{w_1 V_{\text{batch}}}{2 w_2 c_Q}\right)^{1/3}, \qquad Q_{\text{opt}} = \min\!\big(Q^*,\, Q_{\text{cav}},\, Q_{\text{bn}}\big)$$
   Because $c_Q \propto R_{\text{hyd}}^2 \propto r_{\text{tip}}^{-8}$, substituting back shows $Q^* \propto r_{\text{tip}}^{8/3}$—a sharper trade-off than linear radius scaling.

5. **Zero-throughput-penalty safety verification budget:** On the fail-closed interlock axis, polling $m_{\text{chk}}$ serial checks consumes watchdog margin $\Delta t_{\text{margin}}(m_{\text{chk}}) = T_{\text{wd}} - (t_{\text{poll},0} + m_{\text{chk}}\tau_{\text{bus}} + t_{\text{actuate}})$. Enforcing $\Delta t_{\text{margin}} \ge \Delta t_{\min}$ caps check count at:
   $$m_{\max,\text{wd}} = \left\lfloor \frac{T_{\text{wd}} - t_{\text{poll},0} - t_{\text{actuate}} - \Delta t_{\min}}{\tau_{\text{bus}}} \right\rfloor$$
   Whenever the pipette has idle slack relative to a slower reader or incubator ($T_{\text{down}} - t_{\text{pip},0} > 0$), inserting inline gravimetric checks or fail-closed interlock verifications up to that slack costs **strictly zero plates per hour** while improving both accuracy and safety simultaneously—moving an initially suboptimal design directly onto the Pareto frontier!

## Quantitative Scaling & Regime Comparison

| Workcell Operating Point | Throughput $\text{TP}$ ($\text{plates/h}$) | Viscous Suction $\Delta P_{\text{HP}}$ ($\text{Pa}$) | Effective $\text{CV}_{\text{eff}}$ | Watchdog Margin $\Delta t_{\text{margin}}$ ($\text{s}$) | Pareto Frontier Status |
| --- | ---: | ---: | ---: | ---: | --- |
| High-Throughput Frontier ($Q = Q_{\text{cav}}$, low $f_{\text{grav}}$) | $15.5\text{–}17.0$ | $5800$ (at ceiling) | $1.8\%$ | $0.26\text{ s}$ | Non-dominated (speed corner) |
| Balanced KKT Optimum ($Q = Q^*$, moderate $f_{\text{grav}}$) | $14.2$ | $4500$ | $0.9\%$ | $0.36\text{ s}$ | Non-dominated (knee of front) |
| High-Precision / Safety Frontier ($Q$ low, high $f_{\text{grav}}, m_{\text{chk}}$) | $11.0$ | $2200$ | $0.4\%$ | $0.45\text{ s}$ | Non-dominated (accuracy/safety corner) |
| Oversped Non-Bottleneck ($Q > Q_{\text{bn}}$) | $14.2$ (reader-bound) | $6900$ | $2.1\%$ | $0.36\text{ s}$ | **Strictly dominated** (zero TP gain) |
| Cavitation Violation ($Q > Q_{\text{cav}}$) | $16.4$ (nominal) | $7510 > 6000$ | $> 5\%$ (bubbles) | $0.28\text{ s}$ | **Infeasible** (constraint breach) |

## 3. Worked Numerical Example: Coupled Flow-Rate & Throughput Trade-Off

A synthetic pipette channel transfers $V_{\text{batch}} = 12000\ \mu\text{L}$ total per plate using $t_{\text{move}} = 90.0\text{ s}$ gantry travel and $t_{\text{wait}} = 30.0\text{ s}$ cumulative settle time. Remaining stages are reader $t_{\text{reader}} = 210.0\text{ s}$ and incubator $t_{\text{inc}} / N_{\text{slots}} = 1200.0 / 6 = 200.0\text{ s/plate}$. For the fluid ($\mu = 8.00\text{ mPa}\cdot\text{s}$, $L_{\text{tip}} = 12.0\text{ mm}$, $r_{\text{tip}} = 0.25\text{ mm}$), hydraulic resistance is $R_{\text{hyd}} = 6.258 \times 10^{10}\text{ Pa}\cdot\text{s/m}^3$. Compare two flow rates against a pressure ceiling $\Delta P_{\text{HP}} \le 6000\text{ Pa}$:

1. **Candidate Fast ($Q = 120\ \mu\text{L/s}$):**
   - Pipette cycle: $t_{\text{pipette}} = 90.0 + 30.0 + 12000 / 120 = 220.0\text{ s}$.
   - Bottleneck: $T_{\text{bn}} = \max(220.0, 210.0, 200.0) = 220.0\text{ s/plate} \implies \text{TP} = 16.36\text{ plates/h}$.
   - Pressure drop: $\Delta P_{\text{HP}} = (6.258 \times 10^{10})(1.20 \times 10^{-7}) = 7509.7\text{ Pa} > 6000\text{ Pa}$ (**infeasible**).
2. **Candidate Balanced ($Q = 90.0\ \mu\text{L/s}$):**
   - Pipette cycle: $t_{\text{pipette}} = 90.0 + 30.0 + 12000 / 90.0 = 253.33\text{ s}$.
   - Bottleneck: $T_{\text{bn}} = 253.33\text{ s/plate} \implies \text{TP} = 14.21\text{ plates/h}$.
   - Pressure drop: $\Delta P_{\text{HP}} = (6.258 \times 10^{10})(9.00 \times 10^{-8}) = 5632.3\text{ Pa} \le 6000\text{ Pa}$ (**feasible**).

Notice also that if `reader` took $260\text{ s}$ instead of $210\text{ s}$, the bottleneck-matched ceiling would sit at $Q_{\text{bn}} = 12000 / (260 - 120) = 85.7\ \mu\text{L/s}$; raising $Q$ from $90$ to $120\ \mu\text{L/s}$ would sacrifice pressure margin and CV% for **zero** system throughput gain because the reader binds at $260\text{ s}$.

## Model Breakdown & Hardware Confounders

Smooth continuous KKT Pareto frontiers simplify away four discrete and coupled hardware realities in self-driving labs:
- **Discrete architectural jumps (non-convexity):** Swapping from a 1-channel to an 8-channel head, or adding a second incubator hotel, shifts the entire Pareto curve discontinuously; weighted-sum scalarization can miss non-convex compromise architectures unless $\varepsilon$-constraint sweeps are used.
- **Consumable tip-rack cost coupling:** High-throughput designs that flush tips aggressively to keep CV% low can double per-plate tip consumption, shifting the true optimum when reagent and tip budgets enter alongside time.
- **Actuator waste heat coupling back into accuracy:** Running gantry steppers and plate-reader lamps continuously at peak utilization raises enclosure temperature by $3\text{–}6\text{ K}$, amplifying air-cushion thermal drift and open-well evaporation CV% beyond the static hydrodynamic model.
- **Stochastic bus jitter and retry bursts:** Linear $m_{\text{chk}}\tau_{\text{bus}}$ polling budgets underpredict tail latency whenever a USB barcode scanner times out and blocks the shared supervision bus, requiring decoupled hardware interlock relays.

All Pareto trade-off models and parameters above are original synthetic instructional formulations only; they establish no commercial equipment benchmark, vendor selection advice, or operational safety certification.
