# Capstone Project Guide: Synthetic Power-Stage, Magnetics, Control & Motor-Drive Integration Audit

## Project purpose, context, and non-operational scope

Real power-electronic converters and robotic motor drives almost never fail because an isolated textbook formula was evaluated incorrectly. They fail at the physical interfaces connecting magnetics, semiconductors, thermal stacks, feedback loops, and BOM economics. Cutting inductor turns $N$ trims copper DC resistance yet pushes peak core flux density $B_{\mathrm{pk}}$ straight into hot ferrite saturation. Pushing switching frequency $f_{\mathrm{sw}}$ upward shrinks inductor ripple and unlocks wider control bandwidth yet multiplies hard-switched overlap and gate-charge losses inside the MOSFET die. Squeezing mechanical BOM cost by picking a smaller heatsink pushes steady-state junction temperature $T_J$ past thermal derating ceilings, while oversizing an enclosure to keep things cool violates volumetric power-density requirements inside a compact robotic joint.

This optional, ungraded capstone project integrates the entire fourteen-week curriculum—buck volt-second ripple, Faraday core flux saturation, MOSFET conduction/switching/gate losses, steady-state $R_{\theta JC}/R_{\theta CS}/R_{\theta SA}$ thermal stacks, PWM control crossover and phase-margin budgets, PMSM $q$-axis FOC electromagnetic torque, and open-hardware BOM/power-density economics—into one five-link systems integration audit. You will screen synthetic **48.0 V open-hardware robotic BLDC/PMSM actuator power-stage candidates** operating at a standardized nominal $24.0\ \mathrm{V}$, $10.0\ \mathrm{A}$ ($P_{\mathrm{out}} = 240.0\ \mathrm{W}$, $D = 0.500$) power stage inside a $T_{\mathrm{amb}} = 313.15\ \mathrm{K}$ ($40.0\ ^\circ\mathrm{C}$) actuator housing.

Every candidate drive, magnetic core parameter, semiconductor loss figure, and `CU` BOM cost in this capstone is strictly `synthetic-original` and belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is unreviewed, formative-only, and strictly non-operational. Passing all five algebraic screens confers **NO UL/IEC safety certification**, **NO grid-tie or utility interconnection sign-off**, **NO high-voltage bench authorization**, zero EMC/CISPR compliance approval, zero academic credit, and zero HR credentialing. Your deliverable is a reproducible five-link screening spreadsheet or Python script paired with a concise engineering memo saved privately in Case Studio milestones M1 through M5.

## Dataset map and synthetic provenance

Two `synthetic-original` LF-only CSV tables in `assignments/` drive the capstone workflow:

- `assignments/capstone-rehearsal.csv` supplies two rehearsal drives (`R_DRV_1` and `R_DRV_2`) whose complete arithmetic appears step by step in the separate worked reference `assignments/capstone-worked-example.md`. Reconcile your script against both rehearsal drives first so unit conversions ($\mu\mathrm{H}$, $\mathrm{mm}^2$, $\mathrm{ns}$, $\mathrm{nC}$, $\mathrm{kHz}$, $\mathrm{K}$) are verified before inspecting evaluation rows.
- `assignments/capstone-candidates.csv` supplies four evaluation drives (`P_DRV_1` through `P_DRV_4`) constructed to exercise distinct single-link, multi-link, and dual-sided sub-condition bottlenecks across all five subsystems.

Both CSV tables share twenty-nine columns: `candidate_id`, `data_status`, `V_in_V`, `V_out_V`, `I_out_A`, `f_sw_kHz`, `L_uH`, `N_turns`, `A_e_mm2`, `R_ds_on_Ohm`, `t_sw_ns`, `Q_g_nC`, `V_drv_V`, `P_core_W`, `T_amb_K`, `R_th_JC_K_W`, `R_th_CS_K_W`, `R_th_SA_K_W`, `f_c_kHz`, `PM_deg`, `pole_pairs`, `psi_f_Wb`, `I_q_A`, `C_semi_CU`, `C_mag_CU`, `C_ctrl_pcb_CU`, `C_mech_th_CU`, `V_pcb_cm3`, and `notes`. Every row is explicitly tagged `data_status = synthetic-original`.

## Derivation: the five coupled power-drive screening equations

Evaluate all five links independently from raw CSV columns and report separate boolean pass/fail flags per link. Never collapse distinct physical ceilings into a single weighted composite score: an actuator drive boasting $98\%$ efficiency that saturates its inductor core or oscillates with $34^\circ$ phase margin still fails as an integrated system!

### Link 1: Converter magnetics ripple ratio and peak core flux density (`magnetics`)

For a CCM buck-equivalent phase stage with input bus $V_{\mathrm{in}}$, output voltage $V_{\mathrm{out}}$, load current $I_{\mathrm{out}}$, switching frequency $f_{\mathrm{sw}}$, inductance $L$, turns $N$, and effective core area $A_e$, volt-second balance sets duty ratio $D = V_{\mathrm{out}} / V_{\mathrm{in}}$, peak-to-peak inductor ripple $\Delta I_L$, fractional ripple percentage $r_I$, peak current $I_{\mathrm{pk}}$, and Faraday peak core flux density $B_{\mathrm{pk}}$:

$$
D = \frac{V_{\mathrm{out}}}{V_{\mathrm{in}}}, \qquad \Delta I_L = \frac{V_{\mathrm{out}}(1 - D)}{L f_{\mathrm{sw}}}, \qquad r_I = 100\,\frac{\Delta I_L}{I_{\mathrm{out}}},
$$

$$
I_{\mathrm{pk}} = I_{\mathrm{out}} + \frac{\Delta I_L}{2}, \qquad B_{\mathrm{pk}} = \frac{L\,I_{\mathrm{pk}}}{N\,A_e}.
$$

*Dual-sided synthetic screen 1 (`magnetics`):* $r_I \le 35.0\%$ **and** $B_{\mathrm{pk}} \le 300.0\ \mathrm{mT}$. Keeping $r_I \le 35\%$ bounds RMS ripple heating and capacitor stress, while capping $B_{\mathrm{pk}} \le 300\ \mathrm{mT}$ preserves safe saturation headroom below hot MnZn ferrite $B_{\mathrm{sat}} \approx 380\ \mathrm{mT}$.

### Link 2: Power-stage losses and overall conversion efficiency (`efficiency`)

In a synchronous half-bridge power stage whose high-side and low-side MOSFETs share effective hot on-resistance $R_{DS(\text{on})}$, total squared RMS current across the conducting pair equals $I_{\mathrm{rms}}^2 = I_{\mathrm{out}}^2 + \Delta I_L^2 / 12$. Summing ohmic conduction loss $P_{\mathrm{cond}}$, triangular hard-switched overlap loss $P_{\mathrm{sw}}$, dual-FET gate-drive charge power $P_{\mathrm{gate}}$ (factor of $2$ for the complementary pair!), and ferrite core loss $P_{\mathrm{core}}$ gives total semiconductor loss $P_{\mathrm{semi}}$, total stage loss $P_{\mathrm{loss}}$, and stage efficiency $\eta$:

$$
P_{\mathrm{cond}} = \left(I_{\mathrm{out}}^2 + \frac{\Delta I_L^2}{12}\right) R_{DS(\text{on})}, \qquad P_{\mathrm{sw}} = \frac{1}{2}\,V_{\mathrm{in}}\,I_{\mathrm{out}}\,t_{\mathrm{sw}}\,f_{\mathrm{sw}}, \qquad P_{\mathrm{gate}} = 2\,Q_g\,V_{\mathrm{drv}}\,f_{\mathrm{sw}},
$$

$$
P_{\mathrm{semi}} = P_{\mathrm{cond}} + P_{\mathrm{sw}} + P_{\mathrm{gate}}, \qquad P_{\mathrm{loss}} = P_{\mathrm{semi}} + P_{\mathrm{core}}, \qquad \eta = 100\,\frac{P_{\mathrm{out}}}{P_{\mathrm{out}} + P_{\mathrm{loss}}},
$$

where $P_{\mathrm{out}} = V_{\mathrm{out}} I_{\mathrm{out}} = 240.0\ \mathrm{W}$.

*Synthetic screen 2 (`efficiency`):* $\eta \ge 96.0\%$.

### Link 3: Steady-state MOSFET thermal junction stack (`thermal`)

Only the semiconductor dissipation $P_{\mathrm{semi}} = P_{\mathrm{cond}} + P_{\mathrm{sw}} + P_{\mathrm{gate}}$ (NOT the physically separate ferrite inductor core loss $P_{\mathrm{core}}$!) flows through the MOSFET thermal stack $R_{\theta JA} = R_{\theta JC} + R_{\theta CS} + R_{\theta SA}$ into ambient housing temperature $T_{\mathrm{amb}}$:

$$
T_J = T_{\mathrm{amb}} + P_{\mathrm{semi}}\,(R_{\theta JC} + R_{\theta CS} + R_{\theta SA}).
$$

*Synthetic screen 3 (`thermal`):* $T_J \le 383.15\ \mathrm{K}$ ($110.0\ ^\circ\mathrm{C}$), maintaining $40\ \mathrm{K}$ derating below $423.15\ \mathrm{K}$ ($150\ ^\circ\mathrm{C}$) silicon maximum.

### Link 4: Control-loop stability margin and PMSM FOC torque headroom (`control_drive`)

To avoid discrete PWM Nyquist aliasing while maintaining crisp transient damping, closed-loop crossover frequency $f_c$ must stay bounded below $f_{\mathrm{sw}} / 8$ ($f_c / f_{\mathrm{sw}} \le 0.125$) with Bode phase margin $\mathrm{PM} \ge 45.0^\circ$. Simultaneously, the surface-mounted PMSM FOC inner loop ($i_d = 0$) must deliver rated actuator joint torque:

$$
\frac{f_c}{f_{\mathrm{sw}}} \le 0.125, \qquad \mathrm{PM} \ge 45.0^\circ, \qquad T_{\mathrm{em}} = \frac{3}{2}\,p\,\psi_f\,I_q \ge 2.40\ \mathrm{N\cdot m}.
$$

*Multi-condition synthetic screen 4 (`control_drive`):* ALL THREE conditions must pass simultaneously!

### Link 5: Open-hardware BOM cost and volumetric power density (`economics`)

Sum all four synthetic BOM cost buckets into $C_{\mathrm{BOM}}$ (unitless `CU`) and divide rated output power by total drive volume $V_{\mathrm{pcb}}$ ($\mathrm{cm}^3$) to compute volumetric power density $\rho_P$:

$$
C_{\mathrm{BOM}} = C_{\mathrm{semi}} + C_{\mathrm{mag}} + C_{\mathrm{ctrl\_pcb}} + C_{\mathrm{mech\_th}}, \qquad \rho_P = \frac{P_{\mathrm{out}}}{V_{\mathrm{pcb}}}.
$$

*Dual-sided synthetic screen 5 (`economics`):* $C_{\mathrm{BOM}} \le 65.0\ \mathrm{CU}$ **and** $\rho_P \ge 2.50\ \mathrm{W/cm^3}$.

## Fully worked example

Verify every equation and unit conversion end to end on rehearsal drive `R_DRV_1` from `assignments/capstone-rehearsal.csv` before auditing `P_DRV_1`–`P_DRV_4`:

1. **Link 1 (`magnetics`):** $D = 24.0 / 48.0 = 0.500$, $\Delta I_L = 24.0(0.500) / (48.0 \times 10^{-6} \times 10^5) = 2.500\ \mathrm{A}$ ($r_I = 25.00\% \le 35.0\%$). Peak current $I_{\mathrm{pk}} = 10.0 + 1.25 = 11.25\ \mathrm{A}$ gives $B_{\mathrm{pk}} = (48.0 \times 10^{-6})(11.25) / (16 \times 150.0 \times 10^{-6}) = 225.00\ \mathrm{mT}$ ($\le 300.0\ \mathrm{mT}$) (**pass**).
2. **Link 2 (`efficiency`):** $I_{\mathrm{rms}}^2 = 100 + 2.50^2 / 12 = 100.521\ \mathrm{A}^2 \implies P_{\mathrm{cond}} = 2.010\ \mathrm{W}$; $P_{\mathrm{sw}} = 0.5(48)(10)(60 \times 10^{-9})(10^5) = 1.440\ \mathrm{W}$; $P_{\mathrm{gate}} = 2(40 \times 10^{-9})(10)(10^5) = 0.080\ \mathrm{W}$. Thus $P_{\mathrm{semi}} = 3.530\ \mathrm{W}$, $P_{\mathrm{loss}} = 3.530 + 1.200 = 4.730\ \mathrm{W}$, and $\eta = 100 \times 240.0 / 244.730 = 98.07\%$ ($\ge 96.0\%$) (**pass**).
3. **Link 3 (`thermal`):** $R_{\theta JA} = 1.20 + 0.60 + 6.20 = 8.00\ \mathrm{K/W}$, giving $T_J = 313.15 + (3.5304)(8.00) = 341.39\ \mathrm{K}$ ($\le 383.15\ \mathrm{K}$) (**pass**).
4. **Link 4 (`control_drive`):** $f_c / f_{\mathrm{sw}} = 10.0 / 100.0 = 0.100$ ($\le 0.125$), $\mathrm{PM} = 56.0^\circ$ ($\ge 45.0^\circ$), and $T_{\mathrm{em}} = 1.5(7)(0.025)(12.0) = 3.150\ \mathrm{N\cdot m}$ ($\ge 2.40\ \mathrm{N\cdot m}$) (**pass**).
5. **Link 5 (`economics`):** $C_{\mathrm{BOM}} = 14.0 + 9.5 + 18.0 + 11.5 = 53.00\ \mathrm{CU}$ ($\le 65.0$) and $\rho_P = 240.0 / 75.0 = 3.20\ \mathrm{W/cm^3}$ ($\ge 2.50$) (**pass**).

Contrast `R_DRV_1` against rehearsal drive `R_DRV_2`: it passes `control_drive` ($0.100$, $52.0^\circ$, $2.888\ \mathrm{N\cdot m}$) and ripple ratio ($30.00\%$), yet fails `magnetics` ($B_{\mathrm{pk}} = 410.71\ \mathrm{mT} > 300\ \mathrm{mT}$ due to only $10$ turns), `efficiency` ($95.40\% < 96.0\%$), `thermal` ($T_J = 404.75\ \mathrm{K} > 383.15\ \mathrm{K}$), and `economics` ($C_{\mathrm{BOM}} = 69.50\ \mathrm{CU} > 65.0$).

## Self-assessment milestones (Case Studio M1–M5) and common pitfalls

Work through the five private self-assessment milestones in `rubrics/case-studio.json`:
- **Milestone M1 (Pipeline implementation):** Implement all five coupled screening equations with verified SI conversions and `synthetic-original` provenance tags.
- **Milestone M2 (Rehearsal reconciliation):** Reproduce `R_DRV_1` and `R_DRV_2` against `assignments/capstone-worked-example.md` with independent per-link pass/fail flags.
- **Milestone M3 (Candidate audit & uncertainty):** Screen `P_DRV_1` through `P_DRV_4`, verify `P_DRV_2` as the unique all-pass drive, diagnose `P_DRV_1`, `P_DRV_3`, and `P_DRV_4`, and propagate quadrature uncertainty on $L$, $R_{DS(\text{on})}$, and $R_{\theta SA}$.
- **Milestone M4 (Coupled sensitivity & identifiability):** Perturb switching frequency ($100 \to 200\ \mathrm{kHz}$ and $100 \to 50\ \mathrm{kHz}$) and hot ambient ($+25\ \mathrm{K}$ with $+20\%$ $R_{DS(\text{on})}$) on `R_DRV_1` (Lesson 16), and explain why one loss reading cannot separate $P_{\mathrm{sw}}$ from $P_{\mathrm{core}}$ (Lesson 17).
- **Milestone M5 (Scope & non-operational limitations memo):** Document at least two modeling idealizations (omitted stall transients, zero PCB $L_{\mathrm{loop}}$ overshoot, sinusoidal Steinmetz vs. iGSE, or omitted compliance NRE), propose an analytical bounding check for each, and explicitly disclaim UL/IEC safety certification, grid-tie/utility interconnection sign-off, high-voltage bench authorization, academic credit, and HR credentialing.

Watch out for four common calculation traps: (1) forgetting the factor of $2$ in $P_{\mathrm{gate}} = 2 Q_g V_{\mathrm{drv}} f_{\mathrm{sw}}$ for the complementary high-side/low-side pair; (2) mistakenly adding inductor core loss $P_{\mathrm{core}}$ into MOSFET junction temperature $T_J$ (Link 3 uses $P_{\mathrm{semi}}$ alone!); (3) converting $A_e$ from $\mathrm{mm}^2$ ($10^{-6}\ \mathrm{m}^2$) and $L$ from $\mu\mathrm{H}$ ($10^{-6}\ \mathrm{H}$) cleanly when computing $B_{\mathrm{pk}}$ in $\mathrm{mT}$; and (4) checking BOTH sub-conditions of Links 1, 4, and 5 so candidates like `P_DRV_3` (which passes $C_{\mathrm{BOM}} = 54.50\ \mathrm{CU}$ yet fails $\rho_P = 2.00\ \mathrm{W/cm^3}$) are never misclassified.

## Out of scope

Never present any passing synthetic capstone drive as ready for energized bench prototyping, UL/IEC product safety listing, utility grid-tie interconnection, or EMC compliance. This capstone's sole educational goal is disciplined multi-physics power-stage modeling, unit hygiene, sensitivity bookkeeping, and transparent scope auditing.
