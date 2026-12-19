# Closed-Loop Liquid-Handling & Assay Workcell Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Autonomous Laboratories 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`autonomous-labs-automation:project-m1-kinematics-fluidics` through `autonomous-labs-automation:project-m5-provenance-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [autolab-workcell-rehearsal.csv](/api/v1/courses/autonomous-labs-automation/resources/assignments/autolab-workcell-rehearsal.csv) (`R_ALPHA`, `R_BETA`)
- Project candidate table: [autolab-workcell-candidates.csv](/api/v1/courses/autonomous-labs-automation/resources/assessment-specs/autolab-workcell-candidates.csv) (`C_A`, `C_B`, `C_C`, `C_D`)

## 1. Purpose and Model Equations

Designing a closed-loop automated assay workcell requires jointly satisfying kinematic tip-to-well alignment, air-displacement compressibility limits, viscous pressure-drop ceilings, Little's Law / bottleneck throughput targets, and fail-closed watchdog latency margins. All candidates (`R_ALPHA`, `R_BETA`, `C_A..C_D`) are strictly fictional synthetic engineering models evaluated at sea-level ambient pressure $P_0 = 101325\text{ Pa}$ and $g = 9.80665\text{ m/s}^2$:

1. **RSS tip-to-well positioning error:**
   $$\sigma_{xy} = \sqrt{\sigma_{\text{stage}}^2 + \sigma_{\text{fid}}^2 + (L_{\text{arm}}\, \sigma_\theta)^2} \quad [\text{mm}]$$
2. **Boyle air-cushion relative aspiration deficit:**
   $$\Delta P_h = \rho g h \quad [\text{Pa}], \qquad \delta_{\text{boyle}} = \frac{V_d}{V_t} \cdot \frac{\Delta P_h}{P_0 - \Delta P_h} \times 100\%$$
3. **Viscous Hagen-Poiseuille aspiration pressure drop:**
   $$\Delta P_{\text{HP}} = \frac{8 \mu L_{\text{tip}} Q}{\pi r_{\text{tip}}^4} \quad [\text{Pa}]$$
4. **Bottleneck steady-state throughput:**
   $$T_{\text{bn}} = \max\!\left(t_{\text{pipette}},\ t_{\text{reader}},\ \frac{t_{\text{inc}}}{N_{\text{slots}}}\right), \qquad \text{TP} = \frac{3600}{T_{\text{bn}}} \quad [\text{plates/h}]$$
5. **Fail-closed watchdog latency margin:**
   $$\Delta t_{\text{margin}} = T_{\text{wd}} - (t_{\text{poll}} + t_{\text{actuate}}) \quad [\text{s}]$$

## 2. Project Screening Thresholds and Tasks (`C_A..C_D`)

For the four fictional project candidates `C_A`, `C_B`, `C_C`, and `C_D` in `autolab-workcell-candidates.csv`, evaluate whether each configuration satisfies all five synthetic workcell thresholds:
- Tip-to-well RSS positioning error: $\sigma_{xy} \le 0.150\text{ mm}$
- Boyle dead-volume relative deficit: $\delta_{\text{boyle}} \le 2.50\%$
- Hagen-Poiseuille aspiration pressure drop: $\Delta P_{\text{HP}} \le 8000\text{ Pa}$
- Steady-state bottleneck throughput: $\text{TP} \ge 12.0\text{ plates/h}$
- Watchdog latency margin: $\Delta t_{\text{margin}} \ge 0.250\text{ s}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $\sigma_{xy}$ and $\delta_{\text{boyle}}$ for each candidate and verify which exceed $\sigma_{xy} \le 0.150\text{ mm}$ or $\delta_{\text{boyle}} \le 2.50\%$.
2. Compute $\Delta P_{\text{HP}}$ for each candidate and explain why narrowing $r_{\text{tip}}$ to $0.20\text{ mm}$ on viscous fluid drives `C_B` above $8000\text{ Pa}$ ($11029.4\text{ Pa}$).
3. Compute $T_{\text{bn}}$, $\text{TP}$, and $\Delta t_{\text{margin}}$ for every candidate, identifying the binding station bottleneck in each row.
4. Apply all five screening thresholds jointly to `C_A..C_D`, identify every passing candidate (`C_A` and `C_D`), and report the sole binding rejection criterion for `C_B` ($\Delta P_{\text{HP}} = 11029.4\text{ Pa} > 8000\text{ Pa}$) plus all five failing channels for `C_C`.
5. Formulate a short closed-loop Bayesian optimization stopping and missing-channel provenance policy for campaigns running on `C_A` or `C_D`.
6. Identify at least two simplifying model assumptions (e.g., Newtonian laminar cylindrical tip, constant $P_0$, zero common-cause watchdog coupling, deterministic stage times) and propose an orthogonal verification check for each without writing live hardware SOPs.
7. Separate algebraic workcell feasibility from physical robot safety certification, regulatory compliance (FDA/GLP/GMP/21 CFR Part 11), or commercial deployment.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Compute all 5 metrics on `R_ALPHA` and `R_BETA` | **Practice gradebook**: Closed-loop workcell project rehearsal |
| M1 | 13 | Kinematics RSS & Boyle compressibility (Task 1) | Case studio: `autonomous-labs-automation:project-m1-kinematics-fluidics` |
| M2 | 13 | Viscous $\Delta P_{\text{HP}}$ & tip-radius sensitivity (Task 2) | Case studio: `autonomous-labs-automation:project-m2-metrology-fsm` |
| M3 | 13 | Bottleneck throughput & watchdog margin (Tasks 3–4) | Case studio: `autonomous-labs-automation:project-m3-scheduling-bo` |
| M4 | 14 | Joint threshold reconciliation & BO safeguards (Tasks 4–5) | Case studio: `autonomous-labs-automation:project-m4-interlocks-reconciliation` |
| M5 | 14 | Model assumptions, provenance & safety boundaries (Tasks 6–7) | Case studio: `autonomous-labs-automation:project-m5-provenance-scope` |

## 4. Rehearsal Candidates (`R_ALPHA` and `R_BETA`)

Before analyzing `C_A..C_D`, test your calculations on the separate rehearsal table [autolab-workcell-rehearsal.csv](/api/v1/courses/autonomous-labs-automation/resources/assignments/autolab-workcell-rehearsal.csv) using stricter rehearsal thresholds: $\sigma_{xy} \le 0.120\text{ mm}$, $\delta_{\text{boyle}} \le 2.00\%$, $\Delta P_{\text{HP}} \le 6000\text{ Pa}$, $\text{TP} \ge 15.0\text{ plates/h}$, and $\Delta t_{\text{margin}} \ge 0.300\text{ s}$. In this rehearsal pair, `R_ALPHA` passes all five criteria ($\sigma_{xy} = 0.0844\text{ mm}$, $\delta_{\text{boyle}} = 0.787\%$, $\Delta P_{\text{HP}} = 203.6\text{ Pa}$, $\text{TP} = 20.00\text{ plates/h}$, $\Delta t_{\text{margin}} = 0.380\text{ s}$), whereas `R_BETA` fails every threshold. Verify your exact rehearsal numbers in the scheduled **Closed-loop workcell project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Workcell `X_BENCH`

Consider a distinct synthetic configuration `X_BENCH` with $\sigma_{\text{stage}} = 0.040\text{ mm}$, $\sigma_{\text{fid}} = 0.030\text{ mm}$, $L_{\text{arm}} = 200.0\text{ mm}$, $\sigma_\theta = 0.00020\text{ rad}$, $V_d = 150.0\ \mu\text{L}$, $V_t = 100.0\ \mu\text{L}$, $\rho = 1000\text{ kg/m}^3$, $h = 40.0\text{ mm}$, $\mu = 2.50\text{ mPa}\cdot\text{s}$, $L_{\text{tip}} = 12.0\text{ mm}$, $r_{\text{tip}} = 0.35\text{ mm}$, $Q = 50.0\ \mu\text{L/s}$, $t_{\text{pipette}} = 160.0\text{ s}$, $t_{\text{reader}} = 120.0\text{ s}$, $t_{\text{inc}} = 960.0\text{ s}$ ($N_{\text{slots}} = 6$), $T_{\text{wd}} = 0.600\text{ s}$, $t_{\text{poll}} = 0.100\text{ s}$, and $t_{\text{actuate}} = 0.120\text{ s}$:

1. **RSS positioning:** $\sigma_{xy} = \sqrt{0.040^2 + 0.030^2 + 0.040^2} = 0.06403\text{ mm}$.
2. **Boyle deficit:** $\Delta P_h = 392.27\text{ Pa}$, $\delta_{\text{boyle}} = 1.50 \times (392.27 / 100932.7) \times 100\% = 0.583\%$.
3. **Viscous $\Delta P_{\text{HP}}$:** $\Delta P_{\text{HP}} = \frac{8(0.0025)(0.0120)(5.00 \times 10^{-8})}{\pi(3.50 \times 10^{-4})^4} = 254.55\text{ Pa}$.
4. **Throughput & Watchdog:** $T_{\text{bn}} = \max(160, 120, 960/6) = 160.0\text{ s} \implies \text{TP} = 22.50\text{ plates/h}$, and $\Delta t_{\text{margin}} = 0.600 - (0.100 + 0.120) = 0.380\text{ s}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic engineering models. Satisfying five algebraic inequalities does not certify physical robot safety, GLP/GMP compliance, or experimental validity. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
