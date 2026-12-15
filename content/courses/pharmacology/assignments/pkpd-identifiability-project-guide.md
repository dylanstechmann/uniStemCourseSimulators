# Coupled Synthetic PK/PD Screening & Identifiability Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Pharmacology 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`pharmacology:project-m1-occupancy` through `pharmacology:project-m5-identifiability`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [pkpd-rehearsal.csv](/api/v1/courses/pharmacology/resources/assignments/pkpd-rehearsal.csv) (`R_PH1`, `R_PH2`)
- Project candidate table: [pkpd-candidates.csv](/api/v1/courses/pharmacology/resources/assessment-specs/pkpd-candidates.csv) (`P_PH1`, `P_PH2`, `P_PH3`, `P_PH4`)

## 1. Purpose and Model Equations

Preliminary synthetic PK/PD screening requires satisfying coupled algebraic constraints across compartmental unbound exposure, target receptor occupancy, off-target occupancy selectivity, reversible enzyme-inhibition DDI vulnerability, and residence half-life. All configurations (`R_PH1`, `R_PH2`, `P_PH1..P_PH4`) are strictly abstract synthetic mathematical models evaluated using the following five equations ($R_0$ in $\text{nmol/h}$, $CL$ in $\text{L/h}$ so $R_0/CL$ has units $\text{nmol/L} = \text{nM}$):

1. **Unbound steady-state chamber concentration:**
   $$C_{u,\text{ss}} = \frac{f_u\,R_0}{CL} \quad [\text{nM}].$$
2. **Target receptor fractional occupancy:**
   $$\theta_{\text{target}} = \frac{C_{u,\text{ss}}}{K_{d,\text{target}} + C_{u,\text{ss}}}.$$
3. **Off-target receptor fractional occupancy:**
   $$\theta_{\text{off}} = \frac{C_{u,\text{ss}}}{K_{d,\text{off}} + C_{u,\text{ss}}}.$$
4. **Static reversible enzyme-inhibition exposure ratio:**
   $$\text{AUCR} = \frac{1}{\frac{f_m}{1 + [I]_u / K_i} + (1 - f_m)}.$$
5. **Linear chamber elimination half-life:**
   $$t_{1/2} = \frac{\ln(2)\,V_d}{CL} \quad [\text{h}].$$

## 2. Project Screening Thresholds and Tasks (`P_PH1..P_PH4`)

For the four fictional synthetic candidates `P_PH1`, `P_PH2`, `P_PH3`, and `P_PH4` in `pkpd-candidates.csv`, test whether each candidate satisfies all five abstract screening thresholds:
- Target occupancy sufficiency: $\theta_{\text{target}} \ge 0.750$
- Off-target occupancy ceiling: $\theta_{\text{off}} \le 0.100$
- Reversible DDI exposure bound: $\text{AUCR} \le 2.00$
- Half-life window: $4.00\text{ h} \le t_{1/2} \le 24.0\text{ h}$
- Unbound exposure cap: $C_{u,\text{ss}} \le 20.0\text{ nM}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $C_{u,\text{ss}}$, $\theta_{\text{target}}$, and $\theta_{\text{off}}$ for every candidate (`P_PH1..P_PH4`).
2. Compute $t_{1/2} = \ln(2) V_d / CL$ and verify the $4.00\text{–}24.0\text{ h}$ compartmental residence window.
3. Compute static reversible $\text{AUCR}$ for every candidate and compare against the parallel-pathway ceiling $1/(1 - f_m)$.
4. Apply all five thresholds jointly to `P_PH1..P_PH4`, identify every passing candidate (`P_PH1` and `P_PH4`), and document the single-channel DDI failure of `P_PH2` ($\text{AUCR} = 2.500 > 2.00$) and multi-channel failure of `P_PH3`.
5. Quantify how shifting $f_m$ or $K_{d,\text{off}}/K_{d,\text{target}}$ alters coupled margins without violating unbound exposure bounds.
6. Identify at least two simplifying model idealizations (e.g., rapid central mixing, constant $f_u$, static $[I]_u$, zero receptor reserve $\tau \to 0$, or zero non-specific binding) and propose an orthogonal analytical check for each.
7. Separate mathematical threshold screening from any therapeutic, clinical, or regulatory approval claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_PH1` and `R_PH2` | **Practice gradebook**: Coupled synthetic PK/PD project rehearsal |
| M1 | 13 | Target & off-target occupancy margins (Task 1) | Case studio: `pharmacology:project-m1-occupancy` |
| M2 | 13 | Unbound exposure & compartmental half-life (Task 2) | Case studio: `pharmacology:project-m2-compartment` |
| M3 | 13 | Reversible DDI ratios & $f_m$ ceilings (Task 3) | Case studio: `pharmacology:project-m3-ddi` |
| M4 | 14 | Joint 5-channel screening & candidate selection (Task 4) | Case studio: `pharmacology:project-m4-screening` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 5–7) | Case studio: `pharmacology:project-m5-identifiability` |

## 4. Rehearsal Candidates (`R_PH1` and `R_PH2`)

Before analyzing `P_PH1..P_PH4`, verify your calculation pipeline on [pkpd-rehearsal.csv](/api/v1/courses/pharmacology/resources/assignments/pkpd-rehearsal.csv) using the exact same five thresholds ($\theta_{\text{target}} \ge 0.750$, $\theta_{\text{off}} \le 0.100$, $\text{AUCR} \le 2.00$, $4.00\text{ h} \le t_{1/2} \le 24.0\text{ h}$, $C_{u,\text{ss}} \le 20.0\text{ nM}$). In this rehearsal pair, `R_PH1` passes every check ($C_{u,\text{ss}} = 10.00\text{ nM}$, $\theta_{\text{target}} = 0.800$, $\theta_{\text{off}} = 0.080$, $\text{AUCR} = 1.667$, $t_{1/2} = 5.545\text{ h}$), whereas `R_PH2` fails all five criteria. Confirm your numbers in the scheduled **Coupled synthetic PK/PD project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_PH`

Consider a distinct fictional candidate `X_PH` with $R_0 = 240.0\text{ nmol/h}$, $CL = 4.0\text{ L/h}$, $V_d = 40.0\text{ L}$, $f_u = 0.20$, $K_{d,\text{target}} = 3.00\text{ nM}$, $K_{d,\text{off}} = 138.0\text{ nM}$, $[I]_u = 3.0\text{ }\mu\text{M}$, $K_i = 1.0\text{ }\mu\text{M}$, and $f_m = 0.50$:

1. **Unbound exposure:** $C_{u,\text{ss}} = 0.20 \times (240.0 / 4.0) = 12.00\text{ nM} \le 20.0\text{ nM}$.
2. **Target & off-target occupancy:** $\theta_{\text{target}} = 12.00 / (3.00 + 12.00) = 0.800 \ge 0.750$, and $\theta_{\text{off}} = 12.00 / (138.0 + 12.00) = 0.080 \le 0.100$.
3. **DDI exposure ratio:** $\text{AUCR} = 1 / (0.50/(1 + 3.0) + 0.50) = 1 / 0.625 = 1.600 \le 2.00$.
4. **Chamber half-life:** $t_{1/2} = \ln(2) \times 40.0 / 4.0 = 6.931\text{ h} \in [4.00, 24.0]\text{ h}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are abstract synthetic mathematical models. Passing five algebraic inequalities does not establish biological efficacy, safety, therapeutic efficacy, clinical readiness, or regulatory approval. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
