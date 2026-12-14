# Coupled Throughput-Accuracy-Safety Multi-Objective Trade-Offs in Self-Driving Labs

Optimizing a single workcell metric in isolation invariably breaks another subsystem: cranking pipetting flow rate $Q$ reduces stage cycle time $t_{\text{pipette}}$ and boosts nominal throughput, yet simultaneously spikes Hagen-Poiseuille suction $\Delta P_{\text{HP}}$, drives cavitation or air-cushion lag $\tau_{\text{lag}}$, and degrades volumetric precision. Navigating these conflicts requires explicit **multi-objective Pareto trade-off analysis** across throughput, accuracy, and model-level safety margin.

## 1. Coupled Physics of Flow Rate $Q$ and Tip Radius $r_{\text{tip}}$

Consider varying aspiration flow rate $Q$ and tip orifice radius $r_{\text{tip}}$ on a fixed viscous fluid ($\mu, L_{\text{tip}}, V_d$) dispensing volume $V_{\text{batch}}$ across $N_{\text{transfers}}$ wells per plate:
1. **Throughput sensitivity:** Total pipetting transfer time scales inversely with flow rate, $t_{\text{fluid}}(Q) = V_{\text{batch}} / Q$, plus fixed gantry overhead $t_{\text{move}}$ and dwell stabilization wait $t_{\text{wait}} \ge 4\tau_{\text{lag}}$. Because $\tau_{\text{lag}} = \frac{8 \mu L_{\text{tip}} V_d}{\pi P_0 r_{\text{tip}}^4}$ is independent of $Q$, raising $Q$ compresses active stroke time while leaving pneumatic settling time unchanged!
2. **Pressure-drop & cavitation ceiling:** $\Delta P_{\text{HP}} \propto Q / r_{\text{tip}}^4$. Exceeding safe suction limits induces dissolved-gas outgassing or aerosol shear.
3. **Geometric clearance vs. fluidic resistance:** Narrowing $r_{\text{tip}}$ increases radial well clearance $\Delta_{\text{margin}} = r_{\text{well}} - r_{\text{tip}} - 3\sigma_{xy}$ linearly, but raises fluidic resistance by $r_{\text{tip}}^{-4}$.

## 2. Parallelism vs. Watchdog Latency Coupling

Multi-channel (8-channel or 96-channel) pipetting heads multiply throughput without boosting per-tip flow rate $Q$, keeping $\Delta P_{\text{HP}}$ low. However, adding concurrent pressure sensors, barcode scanners, and thermal zones onto a single shared polling bus increases controller polling latency $t_{\text{poll}}$, shrinking the fail-closed watchdog latency margin $\Delta t_{\text{margin}} = T_{\text{wd}} - (t_{\text{poll}} + t_{\text{actuate}})$ unless polling rates scale or hardware watchdogs run locally per axis.

## 3. Pareto Dominance & Scalarized Regret

Given a multi-objective vector $\mathbf{J}(\mathbf{u}) = (J_{\text{cycle}}(\mathbf{u}),\ J_{\text{err}}(\mathbf{u}),\ J_{\text{risk}}(\mathbf{u}))$ where all three objectives are minimized, design $\mathbf{u}_A$ **Pareto-dominates** $\mathbf{u}_B$ if $J_k(\mathbf{u}_A) \le J_k(\mathbf{u}_B)$ for every $k$ and strictly less for at least one objective. Designs on the **Pareto frontier** are non-dominated: improving one metric requires sacrificing another or relaxing an architectural constraint (such as adding parallel incubator slots).

When selecting an operating point along the frontier, constrained scalarization minimizes normalized throughput penalty subject to hard physical ceilings:

$$\min_{\mathbf{u}} T_{\text{bn}}(\mathbf{u}) \quad \text{subject to} \quad \delta_{\text{boyle}}(\mathbf{u}) \le \delta_{\max}, \quad \Delta P_{\text{HP}}(\mathbf{u}) \le \Delta P_{\max}, \quad \Delta t_{\text{margin}}(\mathbf{u}) \ge \Delta t_{\min}$$

## 4. Worked Numerical Example: Coupled Flow-Rate & Throughput Trade-Off

A synthetic pipette channel transfers $V_{\text{batch}} = 12000\ \mu\text{L}$ total per plate using $t_{\text{move}} = 90.0\text{ s}$ gantry travel and $t_{\text{wait}} = 30.0\text{ s}$ cumulative settle time. Remaining stages are reader $t_{\text{reader}} = 210.0\text{ s}$ and incubator $t_{\text{inc}} / N_{\text{slots}} = 1200.0 / 6 = 200.0\text{ s/plate}$. For the fluid ($\mu = 8.00\text{ mPa}\cdot\text{s}$, $L_{\text{tip}} = 12.0\text{ mm}$, $r_{\text{tip}} = 0.25\text{ mm}$), hydraulic resistance is $R_{\text{hyd}} = 6.258 \times 10^{10}\text{ Pa}\cdot\text{s/m}^3$. Compare two flow rates against a pressure ceiling $\Delta P_{\text{HP}} \le 6000\text{ Pa}$:

1. **Candidate Fast ($Q = 120\ \mu\text{L/s}$):**
   - Pipette cycle: $t_{\text{pipette}} = 90.0 + 30.0 + 12000 / 120 = 220.0\text{ s}$.
   - Bottleneck: $T_{\text{bn}} = \max(220.0, 210.0, 200.0) = 220.0\text{ s/plate} \implies \text{TP} = 16.36\text{ plates/h}$.
   - Pressure drop: $\Delta P_{\text{HP}} = (6.258 \times 10^{10})(1.20 \times 10^{-7}) = 7509.7\text{ Pa} > 6000\text{ Pa}$ (**infeasible**).
2. **Candidate Balanced ($Q = 90.0\ \mu\text{L/s}$):**
   - Pipette cycle: $t_{\text{pipette}} = 90.0 + 30.0 + 12000 / 90.0 = 253.33\text{ s}$.
   - Bottleneck: $T_{\text{bn}} = 253.33\text{ s/plate} \implies \text{TP} = 14.21\text{ plates/h}$.
   - Pressure drop: $\Delta P_{\text{HP}} = (6.258 \times 10^{10})(9.00 \times 10^{-8}) = 5632.3\text{ Pa} \le 6000\text{ Pa}$ (**feasible**).

Notice also that if `reader` took $260\text{ s}$ instead of $210\text{ s}$, raising $Q$ from $90$ to $120\ \mu\text{L/s}$ would sacrifice pressure margin for **zero** system throughput gain because the reader would bind at $260\text{ s}$!

## 5. Model Boundaries

This algebraic Pareto model neglects tip-consumption cost curves and non-Newtonian shear thinning; it guides synthetic architecture exploration rather than commercial equipment selection.
