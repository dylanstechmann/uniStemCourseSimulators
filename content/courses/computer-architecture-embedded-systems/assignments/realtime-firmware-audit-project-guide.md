# Real-Time Firmware Timing, Memory & Power Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`computer-architecture-embedded-systems:project-m1-architecture-timing` through `computer-architecture-embedded-systems:project-m5-fault-bounds-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [realtime-firmware-audit-rehearsal.csv](/api/v1/courses/computer-architecture-embedded-systems/resources/assignments/realtime-firmware-audit-rehearsal.csv) (`REV_ALPHA`, `REV_BETA`)
- Project candidate table: [realtime-firmware-audit-candidates.csv](/api/v1/courses/computer-architecture-embedded-systems/resources/assessment-specs/realtime-firmware-audit-candidates.csv) (`FW_A`, `FW_B`, `FW_C`, `FW_D`)

## 1. Purpose and Model Equations

Designing a deterministic embedded controller requires reconciling five coupled hardware-software constraints simultaneously: pipeline branch/CPI efficiency, two-level cache AMAT, framed peripheral bus utilization, exact Rate Monotonic response time under Priority Ceiling locking, and duty-cycled average power. All candidates (`REV_ALPHA`, `REV_BETA`, `FW_A..FW_D`) are strictly synthetic mathematical models governed by these five equations:

1. **Effective pipeline CPI (ideal scalar core + branch misprediction stalls):**
   $$\text{CPI}_{\text{eff}} = \text{CPI}_{\text{base}} + f_{\text{branch}} \cdot (1 - p_{\text{hit}}) \cdot p_{\text{penalty}} = \text{CPI}_{\text{base}} + f_{\text{branch}} \cdot r_{\text{mispred}} \cdot C_{\text{pen}}.$$
2. **Two-level cache AMAT ($\text{ns}$):**
   $$\text{AMAT} = t_{\text{L1}} + \text{MR}_{\text{L1}} \left(t_{\text{L2}} + \text{MR}_{\text{L2,local}} \cdot t_{\text{mem}}\right).$$
3. **Framed peripheral bus utilization ($\%$):**
   $$U_{\text{bus}} = 100 \cdot \frac{f_{\text{sample}} \cdot b_{\text{wire}}}{1000 \cdot R_{\text{bus,kbps}}}.$$
4. **Exact Rate Monotonic Response-Time Analysis (3 tasks, $T_1 = 5.0\text{ ms}$, $T_2 = 10.0\text{ ms}$, $T_3 = 20.0\text{ ms}$, PCP blocking $B_3$):**
   $$R_3^{(0)} = C_3 + B_3, \qquad R_3^{(k+1)} = C_3 + B_3 + \left\lceil \frac{R_3^{(k)}}{T_1} \right\rceil C_1 + \left\lceil \frac{R_3^{(k)}}{T_2} \right\rceil C_2,$$
   converging to $R_3$ (schedulable iff $R_3 \le T_3 = 20.0\text{ ms}$).
5. **Duty-cycled average power ($\text{mW}$):**
   $$P_{\text{avg}} = V_{DD} \left[d_{\text{act}} I_{\text{act}} + (1 - d_{\text{act}}) I_{\text{sleep}}\right].$$

## 2. Project Screening Thresholds and Tasks (`FW_A..FW_D`)

For the four fictional firmware/architecture candidates `FW_A`, `FW_B`, `FW_C`, and `FW_D` in `realtime-firmware-audit-candidates.csv`, evaluate whether each candidate satisfies all five synthetic feasibility thresholds:
- Effective pipeline CPI: $\text{CPI}_{\text{eff}} \le 1.35$
- Memory access latency: $\text{AMAT} \le 5.50\text{ ns}$
- Peripheral bus utilization: $U_{\text{bus}} \le 65.0\%$
- Real-time schedulability: $R_3 \le 20.0\text{ ms}$
- Average power budget: $P_{\text{avg}} \le 50.0\text{ mW}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $\text{CPI}_{\text{eff}}$ for each candidate and verify the branch-stall margin below `1.35`.
2. Compute two-level $\text{AMAT}$ for each candidate; explain why `FW_B` violates the `5.50 ns` memory ceiling (`AMAT = 6.000 ns`) even with an identical pipeline front end to `FW_A`.
3. Compute framed bus utilization $U_{\text{bus}}$ and exact fixed-point RTA response time $R_3$ (including PCP blocking $B_3$) for each candidate; trace why `FW_C` jumps to $R_3 = 23.50\text{ ms} > 20.0\text{ ms}$ when blocking pushes it past the $20\text{ ms}$ preemption boundary.
4. Compute average power $P_{\text{avg}}$ for all four candidates, apply all five thresholds jointly, identify every passing candidate (`FW_A` and `FW_D`), and report the binding failure reason(s) for `FW_B` and `FW_C`.
5. Identify at least two simplifying model assumptions (e.g., constant cache miss rates, independent WCET vs. bus contention, zero RTOS context-switch overhead, constant battery voltage) and name an analytical check for each without writing vendor SDK or PCB instructions.
6. Separate algebraic feasibility screening from physical hardware signoff and functional-safety certification.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Compute all 5 metrics on `REV_ALPHA` and `REV_BETA` | **Practice gradebook**: Real-time firmware audit project rehearsal |
| M1 | 13 | Pipeline CPI & branch-penalty budget (Task 1) | Case studio: `computer-architecture-embedded-systems:project-m1-architecture-timing` |
| M2 | 13 | Two-level cache AMAT & memory ceiling (Task 2) | Case studio: `computer-architecture-embedded-systems:project-m2-memory-hierarchy` |
| M3 | 13 | Framed bus utilization & exact RM+PCP RTA (Task 3) | Case studio: `computer-architecture-embedded-systems:project-m3-bus-dma-wcet` |
| M4 | 14 | Duty-cycled power & joint 5-metric decision (Task 4) | Case studio: `computer-architecture-embedded-systems:project-m4-schedulability-power` |
| M5 | 14 | Model assumptions, coupled limits & non-certification scope (Tasks 5–6) | Case studio: `computer-architecture-embedded-systems:project-m5-fault-bounds-scope` |

## 4. Rehearsal Candidates (`REV_ALPHA` and `REV_BETA`)

Before analyzing `FW_A..FW_D`, verify your calculations on the separate rehearsal table [realtime-firmware-audit-rehearsal.csv](/api/v1/courses/computer-architecture-embedded-systems/resources/assignments/realtime-firmware-audit-rehearsal.csv) using stricter rehearsal thresholds: $\text{CPI}_{\text{eff}} \le 1.30$, $\text{AMAT} \le 5.00\text{ ns}$, $U_{\text{bus}} \le 60.0\%$, $R_3 \le 20.0\text{ ms}$, and $P_{\text{avg}} \le 45.0\text{ mW}$. In this rehearsal pair, `REV_ALPHA` passes all five criteria ($\text{CPI}_{\text{eff}} = 1.160$, $\text{AMAT} = 2.040\text{ ns}$, $U_{\text{bus}} = 48.0\%$, $R_3 = 10.00\text{ ms}$, $P_{\text{avg}} = 40.10\text{ mW}$), whereas `REV_BETA` fails all five ($\text{CPI}_{\text{eff}} = 1.400$, $\text{AMAT} = 6.300\text{ ns}$, $U_{\text{bus}} = 72.0\%$, $R_3 = 23.50\text{ ms}$, $P_{\text{avg}} = 59.80\text{ mW}$). Check your exact rehearsal values using the scheduled **Real-time firmware audit project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `FW_REF`

Consider a distinct fictional candidate `FW_REF` with $\text{CPI}_{\text{base}} = 1.12$, $f_{\text{branch}} = 0.20$, $r_{\text{mispred}} = 0.15$, $C_{\text{pen}} = 3$, $t_{\text{L1}} = 1.0\text{ ns}$, $\text{MR}_{\text{L1}} = 0.050$, $t_{\text{L2}} = 8.0\text{ ns}$, $\text{MR}_{\text{L2,local}} = 0.200$, $t_{\text{mem}} = 100.0\text{ ns}$, $R_{\text{bus}} = 1000\text{ kbit/s}$, $f_{\text{sample}} = 4000\text{ Hz}$, $b_{\text{wire}} = 125\text{ bits}$, $(C_1, T_1) = (1.0, 5.0)\text{ ms}$, $(C_2, T_2) = (2.0, 10.0)\text{ ms}$, $(C_3, T_3, B_3) = (6.0, 20.0, 1.5)\text{ ms}$, $d_{\text{act}} = 0.30$, $I_{\text{act}} = 44.0\text{ mA}$, $I_{\text{sleep}} = 0.20\text{ mA}$, and $V_{DD} = 3.30\text{ V}$:

1. **Effective CPI:** $\text{CPI}_{\text{eff}} = 1.12 + 0.20(0.15)(3) = 1.210$.
2. **Two-level AMAT:** $\text{AMAT} = 1.0 + 0.050(8.0 + 0.200 \times 100.0) = 1.0 + 1.40 = 2.400\text{ ns}$.
3. **Bus utilization:** $U_{\text{bus}} = 100 \times (4000 \times 125) / (1000 \times 1000) = 50.0\%$.
4. **Exact RTA:** $R_3^{(0)} = 6.0 + 1.5 = 7.50 \implies 7.50 + 2(1.0) + 1(2.0) = 11.50 \implies 7.50 + 3(1.0) + 2(2.0) = 14.50 \implies 7.50 + 3(1.0) + 2(2.0) = 14.50\text{ ms}$.
5. **Average power:** $P_{\text{avg}} = 3.30 \times (0.30 \times 44.0 + 0.70 \times 0.20) = 3.30 \times 13.34 = 44.02\text{ mW}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic analytical models. Satisfying five algebraic inequalities does not certify real-time silicon timing, satisfy functional-safety standards (ISO 26262, DO-178C, IEC 61508), or replace physical hardware-in-the-loop verification. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
