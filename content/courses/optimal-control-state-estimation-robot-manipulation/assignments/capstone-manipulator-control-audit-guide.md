# Capstone Project Guide: Synthetic Optimal-Control, Estimation, MPC & Compliant Manipulator Integration Audit

## Project purpose, context, and non-operational scope

Real robotic manipulation stacks almost never fail because a single textbook formula had a sign error. They fail at the **system interfaces** connecting real-time MPC compute latency, Kalman estimation noise, operational-space impedance stiffness, friction-cone grasp mechanics, actuator torque ceilings, and mechanical mass/BOM budgets. Lengthening an MPC prediction horizon $N$ strengthens constraint foresight yet lengthens QP solve latency $\tau_{\mathrm{comp}}$, eroding closed-loop phase margin $\mathrm{PM}_{\mathrm{eff}}$ straight past $40^\circ$. Turning up virtual impedance stiffness $K_v$ tightens free-space tracking yet multiplies steady contact force $F_{\mathrm{ss}}$, slashing damping ratio $\zeta_{\mathrm{imp}}$ while feeding extra lever torque $L_{\mathrm{arm}} F_{\mathrm{ss}}$ into the shoulder actuator until torque utilization $u_\tau$ breaches continuous QDD limits. Squeezing BOM cost by using heavier low-cost structural links clears the `CU` ceiling while failing torque-to-mass density $\rho_\tau$.

This optional, ungraded capstone project integrates all fourteen weeks of our curriculum into one **five-link systems integration audit** of synthetic **open-hardware quasi-direct-drive (QDD) desktop compliant manipulator candidates** performing a standardized planar/Cartesian compliant contact and grasping task. Every candidate parameter, noise PSD, contact stiffness, and `CU` BOM figure is strictly `synthetic-original` and belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is unreviewed, formative-only, and strictly non-operational. Passing all five algebraic screens confers **NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification**, **NO functional-safety STO/SLS/SSM sign-off**, **NO physical robot actuation authorization**, zero academic credit, and zero HR credentialing. Your deliverable is a reproducible five-link screening spreadsheet or Python script paired with a concise engineering memo saved privately in Case Studio milestones M1 through M5.

## Dataset map and synthetic provenance

Two `synthetic-original` LF-only CSV tables in `assignments/` drive the capstone workflow:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal manipulators (`R_MAN_1` and `R_MAN_2`) whose complete arithmetic is laid out step by step in the separate worked reference `assignments/capstone-worked-example.md`. Verify your pipeline against both rehearsal candidates first so every unit conversion (`ms` to `s`, `rad` to degrees, `mm` to `m`, and `mm^2/s` CARE units) is confirmed before screening evaluation rows.
- `assignments/capstone-candidates.csv` supplies four evaluation manipulators (`P_MAN_1` through `P_MAN_4`) constructed to exercise distinct single-link, multi-link, and dual-sided sub-condition bottlenecks across all five subsystems.

Both CSV files share twenty-seven columns: `candidate_id`, `data_status`, `omega_c_rad_s`, `PM0_deg`, `Ts_ms`, `tau_comp_ms`, `t_qp_ms`, `a_e_s_inv`, `q_w_mm2_s`, `r_v_mm2_s`, `M_x_kg`, `K_v_N_m`, `B_v_Ns_m`, `K_e_N_m`, `x_d_mm`, `F_n_N`, `F_t_N`, `mu_s`, `L_arm_m`, `tau_ext_Nm`, `tau_max_Nm`, `C_qdd_act_CU`, `C_sensors_CU`, `C_compute_CU`, `C_struct_CU`, `m_arm_kg`, and `notes`. Every row is explicitly tagged `data_status = synthetic-original`.

## Derivation: the five coupled manipulator screening equations

Evaluate all five links independently from raw CSV columns and report five separate boolean pass/fail flags. Never collapse distinct physical bottlenecks into a single weighted average score: an arm boasting $54^\circ$ phase margin and low BOM cost that drops its grasped payload (`SF_slip = 1.10`) or saturates its shoulder (`u_tau = 88.0%`) still fails as an integrated system!

### Link 1: Sampled-data control phase margin and MPC QP real-time budget (`control_margins`)

Accounting for zero-order-hold half-sample delay $T_s / 2$ plus compute/communication latency $\tau_{\mathrm{comp}}$, effective loop delay $\tau_{\mathrm{eff}}$ erodes nominal continuous-time phase margin $\mathrm{PM}_0$ at crossover $\omega_c$, while MPC QP solve time $t_{\mathrm{qp}}$ consumes a fraction $u_{\mathrm{QP}}$ of sampling period $T_s$:

$$
\tau_{\mathrm{eff}} = \frac{T_s}{2} + \tau_{\mathrm{comp}}, \qquad \Delta\phi_{\mathrm{delay}} = \omega_c\,\tau_{\mathrm{eff}}\,\frac{180}{\pi}, \qquad \mathrm{PM}_{\mathrm{eff}} = \mathrm{PM}_0 - \Delta\phi_{\mathrm{delay}}, \qquad u_{\mathrm{QP}} = 100\,\frac{t_{\mathrm{qp}}}{T_s}.
$$

*Dual-sided synthetic screen 1 (`control_margins`):* $\mathrm{PM}_{\mathrm{eff}} \ge 40.0^\circ$ **and** $u_{\mathrm{QP}} \le 70.0\%$.

### Link 2: Steady-state Kalman estimation RMSE and observer bandwidth (`estimation`)

Solving the continuous-time scalar estimator CARE $-2 a_e P_\infty + q_w - P_\infty^2 / r_v = 0$ (with $q_w$ in $\mathrm{mm^2/s}$ and $r_v$ in $\mathrm{mm^2\cdot s}$) yields steady-state Kalman gain bandwidth $L_\infty$, error variance $P_\infty$, and position estimation RMSE $\sigma_x$:

$$
L_\infty = -a_e + \sqrt{a_e^2 + \frac{q_w}{r_v}}, \qquad P_\infty = r_v\,L_\infty, \qquad \sigma_x = \sqrt{P_\infty}.
$$

*Dual-sided synthetic screen 2 (`estimation`):* $\sigma_x \le 1.50\ \mathrm{mm}$ **and** $L_\infty \ge 10.0\ \mathrm{s^{-1}}$. Capping $\sigma_x$ ensures sub-$1.5\ \mathrm{mm}$ position accuracy, while flooring $L_\infty$ prevents sluggish observer lag from eroding LQG loop margins!

### Link 3: Compliant series contact force and free-space impedance damping (`compliance`)

With virtual stiffness $K_v$, environment stiffness $K_e$, virtual penetration $x_d$ (converted from $\mathrm{mm}$ to $\mathrm{m}$), operational inertia $M_x$, and virtual damping $B_v$:

$$
K_{\mathrm{eq}} = \frac{K_v\,K_e}{K_v + K_e}, \qquad F_{\mathrm{ss}} = K_{\mathrm{eq}}\,x_d, \qquad \zeta_{\mathrm{imp}} = \frac{B_v}{2\sqrt{M_x\,K_v}}.
$$

*Dual-sided synthetic screen 3 (`compliance`):* $F_{\mathrm{ss}} \le 25.0\ \mathrm{N}$ (synthetic teaching contact ceiling—explicitly NOT an ISO/TS 15066 cobot injury threshold!) **and** $\zeta_{\mathrm{imp}} \ge 0.700$.

### Link 4: Coulomb friction-cone grasp margin and coupled joint torque headroom (`grasp_actuation`)

Verify fingertip anti-slip safety factor $\mathrm{SF}_{\mathrm{slip}}$ inside the Coulomb cone, then couple Link 3's steady contact force $F_{\mathrm{ss}}$ through lever arm $L_{\mathrm{arm}}$ onto external gravity torque $\tau_{\mathrm{ext}}$ to evaluate continuous QDD torque utilization $u_\tau$:

$$
\mathrm{SF}_{\mathrm{slip}} = \frac{\mu_s\,F_n}{F_t}, \qquad \tau_{\mathrm{req}} = \tau_{\mathrm{ext}} + L_{\mathrm{arm}}\,F_{\mathrm{ss}}, \qquad u_\tau = 100\,\frac{\tau_{\mathrm{req}}}{\tau_{\max}}.
$$

*Dual-sided synthetic screen 4 (`grasp_actuation`):* $\mathrm{SF}_{\mathrm{slip}} \ge 1.50$ **and** $u_\tau \le 80.0\%$.

### Link 5: Synthetic open-hardware QDD BOM cost and torque-to-mass density (`economics`)

Sum all four synthetic BOM cost buckets into $C_{\mathrm{BOM}}$ (`CU`) and divide continuous torque rating $\tau_{\max}$ by moving arm mass $m_{\mathrm{arm}}$:

$$
C_{\mathrm{BOM}} = C_{\mathrm{qdd\_act}} + C_{\mathrm{sensors}} + C_{\mathrm{compute}} + C_{\mathrm{struct}}, \qquad \rho_\tau = \frac{\tau_{\max}}{m_{\mathrm{arm}}}.
$$

*Dual-sided synthetic screen 5 (`economics`):* $C_{\mathrm{BOM}} \le 950.0\ \mathrm{CU}$ **and** $\rho_\tau \ge 4.00\ \mathrm{N\cdot m/kg}$.

## Fully worked example

Verify every equation and unit conversion end to end on rehearsal manipulator `R_MAN_1` from `assignments/capstone-rehearsal.csv` before auditing `P_MAN_1`–`P_MAN_4`:

1. **Link 1 (`control_margins`):** $\tau_{\mathrm{eff}} = 4.00 / 2 + 3.00 = 5.00\ \mathrm{ms} = 0.00500\ \mathrm{s}$, giving delay phase lag $\Delta\phi = 25.0(0.00500)(180 / \pi) = 7.16^\circ$ and $\mathrm{PM}_{\mathrm{eff}} = 60.0 - 7.16 = 52.84^\circ$ ($\ge 40.0^\circ$). QP utilization is $u_{\mathrm{QP}} = 100(2.00 / 4.00) = 50.0\%$ ($\le 70.0\%$) (**pass**).
2. **Link 2 (`estimation`):** $a_e^2 + q_w / r_v = 25.0 + 30.0 / 0.0500 = 625.0 \implies L_\infty = -5.00 + 25.0 = 20.00\ \mathrm{s^{-1}}$ ($\ge 10.0\ \mathrm{s^{-1}}$), $P_\infty = (0.0500)(20.00) = 1.000\ \mathrm{mm^2}$, and $\sigma_x = 1.000\ \mathrm{mm}$ ($\le 1.50\ \mathrm{mm}$) (**pass**).
3. **Link 3 (`compliance`):** $K_{\mathrm{eq}} = (800 \times 2400) / 3200 = 600.0\ \mathrm{N/m}$, $F_{\mathrm{ss}} = 600.0(0.0250) = 15.00\ \mathrm{N}$ ($\le 25.0\ \mathrm{N}$), and $\zeta_{\mathrm{imp}} = 64.0 / (2\sqrt{1600}) = 0.800$ ($\ge 0.700$) (**pass**).
4. **Link 4 (`grasp_actuation`):** $\mathrm{SF}_{\mathrm{slip}} = (0.600)(20.0) / 6.00 = 2.00$ ($\ge 1.50$); coupled joint torque is $\tau_{\mathrm{req}} = 2.50 + 0.300(15.00) = 7.00\ \mathrm{N\cdot m}$, giving $u_\tau = 70.00\%$ ($\le 80.0\%$) (**pass**).
5. **Link 5 (`economics`):** $C_{\mathrm{BOM}} = 360 + 210 + 140 + 110 = 820.0\ \mathrm{CU}$ ($\le 950.0$) and $\rho_\tau = 10.0 / 2.00 = 5.00\ \mathrm{N\cdot m/kg}$ ($\ge 4.00$) (**pass**).

Contrast `R_MAN_1` against rehearsal manipulator `R_MAN_2`: it clears Link 4 (`SF_slip = 2.40`, `u_tau = 67.86%`), yet fails Link 1 (`PM_eff = 34.08°`, `u_QP = 78.0%`), Link 2 (`L_inf = 6.18 s^-1 < 10.0`), Link 3 (`F_ss = 30.00 N`, `zeta_imp = 0.500`), and Link 5 (`C_BOM = 1020.0 CU`).

## Self-assessment milestones (Case Studio M1–M5) and common pitfalls

Complete the five private self-assessment milestones in `rubrics/case-studio.json`:
- **Milestone M1 (Pipeline implementation):** Code all five coupled links with verified unit conversions and `synthetic-original` provenance tags.
- **Milestone M2 (Rehearsal reconciliation):** Reproduce `R_MAN_1` and `R_MAN_2` against `assignments/capstone-worked-example.md` with five independent pass/fail flags.
- **Milestone M3 (Candidate audit & uncertainty):** Screen `P_MAN_1` through `P_MAN_4`, verify `P_MAN_2` as the unique all-pass candidate, diagnose `P_MAN_1`, `P_MAN_3`, and `P_MAN_4`, and propagate quadrature sensitivity on $\tau_{\mathrm{comp}}$, $r_v$, $K_e$, and $\mu_s$.
- **Milestone M4 (Coupled sensitivity & identifiability):** Perturb compute latency ($3.0 \to 13.0\ \mathrm{ms}$ and $7.0\ \mathrm{ms}$), sensor noise ($4\times$ $r_v$), and workpiece stiffness ($5\times$ $K_e$) on `R_MAN_1` (Lesson 16), and explain why a single steady push reading cannot separate $K_{\mathrm{eq}}$ from $F_c$ (Lesson 17).
- **Milestone M5 (Scope & non-operational limitations memo):** Document at least two modeling idealizations (e.g., static contact omitting rigid impact impulses, rigid links omitting backlash, scalar CARE omitting cross-axis coupling, or synthetic `CU` BOM omitting certification NRE), propose an analytical bounding check for each, and explicitly disclaim ISO 10218 / ISO/TS 15066 cobot safety certification, STO/SLS functional-safety sign-off, physical robot actuation authorization, academic credit, and HR credentialing.

Watch out for four common calculation traps: (1) omitting the ZOH half-sample delay $T_s / 2$ inside Link 1's $\tau_{\mathrm{eff}}$; (2) forgetting to convert $\omega_c \tau_{\mathrm{eff}}$ from radians into degrees before subtracting from $\mathrm{PM}_0$; (3) forgetting to couple Link 3's computed $F_{\mathrm{ss}}$ into Link 4's $\tau_{\mathrm{req}} = \tau_{\mathrm{ext}} + L_{\mathrm{arm}} F_{\mathrm{ss}}$; and (4) checking only BOM cost in Link 5, which misses `P_MAN_3` failing torque density ($\rho_\tau = 3.20 < 4.00\ \mathrm{N\cdot m/kg}$)!

## Out of scope

Never present any passing synthetic capstone manipulator as qualified for physical robot actuation, ISO 10218 / ISO/TS 15066 collaborative-robot deployment, or functional-safety approval. This capstone exists exclusively for multi-subsystem optimal-control modeling, unit hygiene, coupled sensitivity auditing, and disciplined epistemic scope management.
