# Coupled Vector-QC & Synthetic Cassette Screening Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Gene Therapy 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`gene-therapy:project-m1-packaging` through `gene-therapy:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [vector-qc-rehearsal.csv](/api/v1/courses/gene-therapy/resources/assignments/vector-qc-rehearsal.csv) (`R_VEC_1`, `R_VEC_2`)
- Project candidate table: [vector-qc-candidates.csv](/api/v1/courses/gene-therapy/resources/assessment-specs/vector-qc-candidates.csv) (`P_G1`, `P_G2`, `P_G3`, `P_G4`)

## 1. Purpose and Model Equations

Preliminary gene-delivery platform scoping requires verifying coupled algebraic constraints across cassette packaging capacity, Poisson transduction coverage, conditional copy-number burden, UV empty/full capsid purity, and off-target sequencing detection power. All configurations (`R_VEC_1`, `R_VEC_2`, `P_G1..P_G4`) are strictly synthetic mathematical models evaluated using the following five equations and shared constants ($L_{\max} = 4700\text{ bp}$, $R_E = 0.600$, $R_F = 1.350$, $\alpha = 1.250$, and target VAF sensitivity floor $p_{\text{spec}} = 0.001$):

1. **Packaging fill ratio:**
   $$f_{\text{pack}} = \frac{L_{\text{cassette}}}{4700}.$$
2. **Transduced cell fraction** (with $\lambda_{\text{eff}} = \text{MOI} \cdot \eta_{\text{trans}}$):
   $$F_{\text{trans}} = 1 - e^{-\lambda_{\text{eff}}}.$$
3. **Conditional mean VCN among transduced cells:**
   $$\text{VCN}_{\text{pos}} = \frac{\lambda_{\text{eff}}}{1 - e^{-\lambda_{\text{eff}}}}.$$
4. **Full-capsid purity fraction from UV $A_{260}/A_{280}$ ratio $R_{\text{obs}}$:**
   $$f_{\text{full}} = \frac{R_{\text{obs}} - 0.600}{(R_{\text{obs}} - 0.600) + 1.250\,(1.350 - R_{\text{obs}})}.$$
5. **Off-target $0.1\%$ detection power and observed variant allele fraction:**
   $$P_{\text{det},0.1\%} = 1 - (1 - 0.001)^{N_{\text{reads}}}, \qquad \hat{p}_{\text{OT}} = \frac{n_{\text{alt}}}{N_{\text{reads}}}.$$

## 2. Project Screening Thresholds and Tasks (`P_G1..P_G4`)

For the four fictional project candidates `P_G1`, `P_G2`, `P_G3`, and `P_G4` in `vector-qc-candidates.csv`, test whether each candidate satisfies all synthetic screening thresholds:
- Packaging integrity bound: $f_{\text{pack}} \le 1.000$
- Transduction coverage bound: $F_{\text{trans}} \ge 0.600$
- Conditional copy-number bound: $\text{VCN}_{\text{pos}} \le 2.00$
- Full-capsid purity bound: $f_{\text{full}} \ge 0.700$
- Off-target NGS sensitivity & rate bounds: $P_{\text{det},0.1\%} \ge 0.950$ and $\hat{p}_{\text{OT}} \le 0.0020$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $f_{\text{pack}}$ and intact headroom ($4700 - L_{\text{cassette}}$) for every candidate (`P_G1..P_G4`).
2. Compute $\lambda_{\text{eff}}$, $F_{\text{trans}}$, and $\text{VCN}_{\text{pos}}$ for each candidate and verify whether $\lambda_{\text{eff}}$ sits inside the two-sided feasibility window $[0.9163, 1.5936]$.
3. Compute UV-deconvolved full-capsid fraction $f_{\text{full}}$ for each candidate and compare against naive linear interpolation.
4. Compute $P_{\text{det},0.1\%}$ and $\hat{p}_{\text{OT}}$ for each candidate.
5. Apply all thresholds jointly to `P_G1..P_G4`, identify every passing candidate (`P_G1` and `P_G4`), and document the single-channel capsid-purity failure of `P_G2` ($f_{\text{full}} = 0.5455 < 0.700$) and the multi-channel failure of `P_G3` ($f_{\text{pack}} = 1.080$, $\text{VCN}_{\text{pos}} = 2.589$, $f_{\text{full}} = 0.4510$, $P_{\text{det},0.1\%} = 0.8348$, $\hat{p}_{\text{OT}} = 4.444 \times 10^{-3}$).
6. Identify at least two simplifying model idealizations (e.g., homogeneous Poisson susceptibility, interference-free UV $A_{260}/A_{280}$, zero NGS background error, or linear length capacity) and propose a non-operational analytical check for each.
7. Separate mathematical threshold screening from clinical translation, human vector dosing, FDA/EMA regulatory approval, GMP lot release, or wet-lab viral packaging recipes.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all metrics on `R_VEC_1` and `R_VEC_2` | **Practice gradebook**: Coupled vector-QC project rehearsal |
| M1 | 13 | Packaging fill ratio & headroom (Task 1) | Case studio: `gene-therapy:project-m1-packaging` |
| M2 | 13 | Poisson $\lambda_{\text{eff}}$, $F_{\text{trans}}$, and $\text{VCN}_{\text{pos}}$ window (Task 2) | Case studio: `gene-therapy:project-m2-transduction-vcn` |
| M3 | 13 | UV $A_{260}/A_{280}$ full-capsid deconvolution (Task 3) | Case studio: `gene-therapy:project-m3-capsid-purity` |
| M4 | 14 | Off-target NGS power, VAF & candidate selection (Tasks 4–5) | Case studio: `gene-therapy:project-m4-ngs-selection` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `gene-therapy:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_VEC_1` and `R_VEC_2`)

Before analyzing `P_G1..P_G4`, verify your calculation workflow on [vector-qc-rehearsal.csv](/api/v1/courses/gene-therapy/resources/assignments/vector-qc-rehearsal.csv) using the same screening thresholds. In this rehearsal pair, `R_VEC_1` passes every check ($f_{\text{pack}} = 0.9000$, $F_{\text{trans}} = 0.6988$, $\text{VCN}_{\text{pos}} = 1.7172$, $f_{\text{full}} = 0.7923$, $P_{\text{det},0.1\%} = 0.9817$, $\hat{p}_{\text{OT}} = 7.50 \times 10^{-4}$), whereas `R_VEC_2` fails packaging, copy-number ceiling, capsid purity, sequencing power, and off-target VAF ($f_{\text{pack}} = 1.1000$, $\text{VCN}_{\text{pos}} = 2.6394$, $f_{\text{full}} = 0.4248$, $P_{\text{det},0.1\%} = 0.7770$, $\hat{p}_{\text{OT}} = 6.00 \times 10^{-3}$). Confirm your numbers in the scheduled **Coupled vector-QC project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_VEC`

Consider a distinct fictional candidate `X_VEC` with $L_{\text{cassette}} = 4277\text{ bp}$, $\text{MOI} = 135$, $\eta_{\text{trans}} = 0.010$, $R_{\text{obs}} = 1.200$, $N_{\text{reads}} = 4200$, and $n_{\text{alt}} = 3$:

1. **Packaging:** $f_{\text{pack}} = 4277 / 4700 = 0.9100 \le 1.000$.
2. **Transduction and VCN:** $\lambda_{\text{eff}} = 135 \times 0.010 = 1.350$, $F_{\text{trans}} = 1 - e^{-1.350} = 0.7408 \ge 0.600$, and $\text{VCN}_{\text{pos}} = 1.350 / 0.7408 = 1.8225 \le 2.00$.
3. **Full-capsid purity:** $f_{\text{full}} = (1.200 - 0.600)/(0.600 + 1.250 \times 0.150) = 0.600 / 0.7875 = 0.7619 \ge 0.700$.
4. **Off-target NGS:** $P_{\text{det},0.1\%} = 1 - 0.999^{4200} = 0.9850 \ge 0.950$ and $\hat{p}_{\text{OT}} = 3 / 4200 = 7.143 \times 10^{-4} \le 0.0020$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing simplified algebraic inequalities does not establish clinical efficacy, patient safety, FDA/EMA IND/BLA regulatory readiness, GMP product quality, or wet-lab packaging viability, and human vector dosing is strictly excluded. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
