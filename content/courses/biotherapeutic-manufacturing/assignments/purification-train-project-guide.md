# Conceptual Bioprocess Purification-Train Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Biotherapeutic Manufacturing 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`biotherapeutic-manufacturing:project-m1-harvest` through `biotherapeutic-manufacturing:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [purification-train-rehearsal.csv](/api/v1/courses/biotherapeutic-manufacturing/resources/assignments/purification-train-rehearsal.csv) (`R_TRAIN_1`, `R_TRAIN_2`)
- Project candidate table: [purification-train-candidates.csv](/api/v1/courses/biotherapeutic-manufacturing/resources/assessment-specs/purification-train-candidates.csv) (`P_B1`, `P_B2`, `P_B3`, `P_B4`)

## 1. Purpose and Model Equations

Preliminary bioprocess train scoping requires satisfying coupled algebraic constraints across primary centrifugation clarification, affinity capture cycle loading, TFF diafiltration solute washout, cumulative host-cell-protein (HCP) clearance, and multivariate process capability. All configurations (`R_TRAIN_1`, `R_TRAIN_2`, `P_B1..P_B4`) are strictly synthetic mathematical models evaluated using the following five equations:

1. **Centrifuge clarification load ratio:**
   $$\frac{Q}{\Sigma} = \frac{q_{\text{harv}}}{\sigma_{\text{area}}} \quad [\text{L}/(\text{m}^2\cdot\text{h})].$$
2. **Capture resin cycle load:**
   $$N_{\text{cyc}} = \frac{V_{\text{br}}\,C_{\text{titer}}\,Y_{\text{harv}}}{\text{DBC}_{10\%}\,V_{\text{col}}}.$$
3. **TFF diafiltration residual salt concentration:**
   $$C_{\text{salt,res}} = C_{\text{salt},0}\,\exp\!\left(-N_D\,(1 - \sigma_s)\right) \quad [\text{mM}].$$
4. **Final cumulative HCP impurity ratio:**
   $$\text{HCP}_{\text{final}} = \frac{\text{HCP}_{\text{load}}}{CF_{\text{cap}} \cdot CF_{\text{pol}}} \quad [\text{ppm}].$$
5. **Process capability index ($C_{pk}$):**
   $$C_{pk} = \min\left(\frac{\text{USL} - \mu_{\text{CQA}}}{3\,\sigma_{\text{CQA}}}, \; \frac{\mu_{\text{CQA}} - \text{LSL}}{3\,\sigma_{\text{CQA}}}\right).$$

## 2. Project Screening Thresholds and Tasks (`P_B1..P_B4`)

For the four fictional project candidates `P_B1`, `P_B2`, `P_B3`, and `P_B4` in `purification-train-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Centrifuge clarification load bound: $Q/\Sigma \le 3.00\text{ L}/(\text{m}^2\cdot\text{h})$
- Capture cycle count bound: $N_{\text{cyc}} \le 6.00$
- TFF residual salt bound: $C_{\text{salt,res}} \le 0.50\text{ mM}$
- Final residual HCP bound: $\text{HCP}_{\text{final}} \le 10.0\text{ ppm}$
- Process capability floor: $C_{pk} \ge 1.33$

Complete the seven project tasks across Milestones M1–M5:
1. Compute centrifuge load ratio $Q/\Sigma$ and capture cycle count $N_{\text{cyc}}$ for every candidate (`P_B1..P_B4`).
2. Compute TFF residual salt $C_{\text{salt,res}}$ in $\text{mM}$ for every candidate and verify washout below $0.50\text{ mM}$.
3. Compute cumulative final HCP in $\text{ppm}$ across capture and polishing clearance factors.
4. Compute process capability $C_{pk}$ and evaluate margin above $1.33$.
5. Apply all five thresholds jointly to `P_B1..P_B4`, identify every passing candidate (`P_B1` and `P_B4`), and document the single-channel HCP failure of `P_B2` ($15.0\text{ ppm} > 10.0\text{ ppm}$) and multi-channel failure of `P_B3`.
6. Identify at least two simplifying model idealizations (e.g., constant $Q/\Sigma$ without shear lysis, fixed $\text{DBC}_{10\%}$ across flow rates, constant TFF sieving $\sigma_s$, multiplicative $CF$ without resin saturation, or normal stationary $C_{pk}$) and propose an orthogonal analytical check for each.
7. Separate mathematical constraint satisfaction from clinical trial eligibility, FDA/EMA regulatory approval, commercial lot release, and human dosing claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_TRAIN_1` and `R_TRAIN_2` | **Practice gradebook**: Conceptual purification-train project rehearsal |
| M1 | 13 | Harvest $Q/\Sigma$ & capture cycles $N_{\text{cyc}}$ (Task 1) | Case studio: `biotherapeutic-manufacturing:project-m1-harvest` |
| M2 | 13 | TFF diafiltration residual salt washout (Task 2) | Case studio: `biotherapeutic-manufacturing:project-m2-tff` |
| M3 | 13 | Cumulative HCP clearance balance (Task 3) | Case studio: `biotherapeutic-manufacturing:project-m3-hcp` |
| M4 | 14 | Process capability $C_{pk}$ & candidate selection (Tasks 4–5) | Case studio: `biotherapeutic-manufacturing:project-m4-capability` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `biotherapeutic-manufacturing:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_TRAIN_1` and `R_TRAIN_2`)

Before analyzing `P_B1..P_B4`, verify your calculation pipeline on [purification-train-rehearsal.csv](/api/v1/courses/biotherapeutic-manufacturing/resources/assignments/purification-train-rehearsal.csv) using the same five thresholds ($Q/\Sigma \le 3.00\text{ L}/(\text{m}^2\cdot\text{h})$, $N_{\text{cyc}} \le 6.00$, $C_{\text{salt,res}} \le 0.50\text{ mM}$, $\text{HCP}_{\text{final}} \le 10.0\text{ ppm}$, $C_{pk} \ge 1.33$). In this rehearsal pair, `R_TRAIN_1` passes every check ($Q/\Sigma = 2.200\text{ L}/(\text{m}^2\cdot\text{h})$, $N_{\text{cyc}} = 5.013$, $C_{\text{salt,res}} = 0.1941\text{ mM}$, $\text{HCP}_{\text{final}} = 7.50\text{ ppm}$, $C_{pk} = 1.508$), whereas `R_TRAIN_2` fails all five criteria. Confirm your numbers in the scheduled **Conceptual purification-train project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_TRAIN`

Consider a distinct fictional candidate `X_TRAIN` with $Q = 2100\text{ L/h}$, $\Sigma = 950\text{ m}^2$, $V_{\text{br}} = 1800\text{ L}$, $C_{\text{titer}} = 4.60\text{ g/L}$, $Y_{\text{harv}} = 0.94$, $\text{DBC} = 44.0\text{ g/L}$, $V_{\text{col}} = 36.0\text{ L}$, $C_{\text{salt},0} = 140\text{ mM}$, $N_D = 7.0$, $\sigma_s = 0.04$, $\text{HCP}_{\text{load}} = 15{,}000\text{ ppm}$, $CF_{\text{cap}} = 50.0$, $CF_{\text{pol}} = 40.0$, $\text{LSL} = 95.0$, $\text{USL} = 100.0$, $\mu = 98.1$, and $\sigma = 0.44$:

1. **Harvest and capture:** $Q/\Sigma = 2100/950 = 2.211\text{ L}/(\text{m}^2\cdot\text{h}) \le 3.00$, and $N_{\text{cyc}} = \frac{1800 \times 4.60 \times 0.94}{44.0 \times 36.0} = 4.914 \le 6.00$.
2. **TFF washout:** $C_{\text{salt,res}} = 140\,e^{-7.0(0.96)} = 0.1689\text{ mM} \le 0.50\text{ mM}$.
3. **HCP clearance and capability:** $\text{HCP}_{\text{final}} = \frac{15{,}000}{50.0 \times 40.0} = 7.50\text{ ppm} \le 10.0\text{ ppm}$, and $C_{pk} = \min\left(\frac{1.9}{1.32}, \frac{3.1}{1.32}\right) = 1.439 \ge 1.33$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing five simplified algebraic inequalities does not establish GMP process validation, regulatory BLA/CMC authorization, clinical safety, commercial lot release, or human dosing readiness. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
