# Lineage & Potency Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Stem Cell Biology 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`stem-cell-biology:project-m1-entropy` through `stem-cell-biology:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [lineage-potency-rehearsal.csv](/api/v1/courses/stem-cell-biology/resources/assignments/lineage-potency-rehearsal.csv) (`R_NAIVE`, `R_DRIFT`)
- Project candidate table: [lineage-potency-candidates.csv](/api/v1/courses/stem-cell-biology/resources/assessment-specs/lineage-potency-candidates.csv) (`P_A`, `P_B`, `P_C`, `P_D`)

## 1. Purpose and Governing Equations

Evaluating a synthetic stem-cell line's quantitative potency, self-renewal stability, epigenetic retention, niche drift timescale, and genomic integrity requires integrating five coupled models across Modules 1–13. All candidates (`R_NAIVE`, `R_DRIFT`, `P_A..P_D`) are strictly fictional mathematical models evaluated under five algebraic laws:

1. **Shannon lineage-state entropy across $K = 4$ canonical fate bins:**
   $$H = -\sum_{i=1}^{4} p_i \log_2(p_i) \quad [\text{bits}].$$
2. **Markov branching single-founder extinction probability ($p_{\text{self}} > 0$):**
   $$P_{\text{ext}} = \min\!\left(1, \frac{q_{\text{diff}}}{p_{\text{self}}}\right).$$
3. **Passive CpG maintenance methylation retention after $n$ divisions:**
   $$M_{\text{ret}} = f_m^{n}.$$
4. **1D neutral-drift conditional mean fixation time in an equipotent niche of size $N_{\text{eff}}$:**
   $$\tau_{\text{fix}} = \frac{N_{\text{eff}}^2 - 1}{6\,\lambda_{\text{rep}}} \quad [\text{d}].$$
5. **Logistic selective-sweep aneuploid fraction at evaluation day $t = T_{\text{eval}}$:**
   $$f(t) = \frac{1}{1 + \left(\frac{1 - f_0}{f_0}\right) e^{-\Delta r \, t}}.$$

## 2. Project Screening Thresholds and Tasks (`P_A..P_D`)

For the four fictional project candidates `P_A`, `P_B`, `P_C`, and `P_D` in `lineage-potency-candidates.csv`, evaluate whether each candidate satisfies all five synthetic screening thresholds:
- Lineage potency breadth: $H \ge 1.75\text{ bits}$
- Supercritical self-renewal margin: $P_{\text{ext}} \le 0.70$
- Epigenetic methylation retention: $M_{\text{ret}} \ge 0.65$
- Slow neutral-drift timescale: $\tau_{\text{fix}} \ge 60.0\text{ d}$
- Genomic sweep containment: $f(t) \le 0.10$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $H$ and effective dimensionality $K_{\text{eff}} = 2^H$ for each candidate `P_A..P_D`, and explain why $H$ alone cannot separate a multipotent/pluripotent clone from a heterogeneous mixture without clonal resolution.
2. Compute $P_{\text{ext}} = \min(1, q_{\text{diff}} / p_{\text{self}})$ for each candidate; explain why `P_C` ($p_{\text{self}} < q_{\text{diff}}$) faces certain single-founder extinction ($P_{\text{ext}} = 1.00$).
3. Compute passive CpG retention $M_{\text{ret}} = f_m^n$ and neutral-drift conditional fixation time $\tau_{\text{fix}}$ for `P_A..P_D`.
4. Compute aneuploid sweep fraction $f(t)$ at $t = 30.0\text{ d}$ for `P_A..P_D`.
5. Apply all five screening thresholds jointly to `P_A..P_D`, identify every passing candidate (`P_A` and `P_D`), report the single binding rejection reason for `P_B` (fails only $f(30.0\text{ d}) = 0.2342 > 0.10$), and list all failing channels for `P_C`.
6. Identify at least two simplifying model assumptions across the five equations (for example, zero *de novo* methylation $f_d = 0$, density-independent $\Delta r$, uniform neutral fitness in the 1D niche ring, or discrete $K = 4$ fate bins) and propose an orthogonal non-operational check for each.
7. Separate mathematical model screening from wet-lab culture validation, functional chimerism/teratoma assays, or clinical/regulatory claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Compute all 5 metrics on `R_NAIVE` and `R_DRIFT` | **Practice gradebook**: Lineage and potency audit project rehearsal |
| M1 | 13 | Shannon lineage entropy & mixture limits (Task 1) | Case studio: `stem-cell-biology:project-m1-entropy` |
| M2 | 13 | Markov branching extinction probability (Task 2) | Case studio: `stem-cell-biology:project-m2-branching` |
| M3 | 13 | Epigenetic retention & neutral-drift scaling (Task 3) | Case studio: `stem-cell-biology:project-m3-epigenetics-drift` |
| M4 | 14 | Selective sweep takeover & joint screening decision (Tasks 4–5) | Case studio: `stem-cell-biology:project-m4-sweep-screening` |
| M5 | 14 | Model assumptions, identifiability & R4 scope limits (Tasks 6–7) | Case studio: `stem-cell-biology:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_NAIVE` and `R_DRIFT`)

Before analyzing `P_A..P_D`, verify your calculations on the separate rehearsal table [lineage-potency-rehearsal.csv](/api/v1/courses/stem-cell-biology/resources/assignments/lineage-potency-rehearsal.csv) using stricter rehearsal thresholds: $H \ge 1.80\text{ bits}$, $P_{\text{ext}} \le 0.65$, $M_{\text{ret}} \ge 0.70$, $\tau_{\text{fix}} \ge 80.0\text{ d}$, and $f(t) \le 0.08$. In this rehearsal pair, `R_NAIVE` passes all five criteria ($H = 2.000\text{ bits}$, $P_{\text{ext}} = 0.5714$, $M_{\text{ret}} = 0.7859$, $\tau_{\text{fix}} = 170.0\text{ d}$, $f(30\text{ d}) = 0.0433$), whereas `R_DRIFT` fails every threshold ($H = 1.319\text{ bits}$, $P_{\text{ext}} = 1.000$, $M_{\text{ret}} = 0.4420$, $\tau_{\text{fix}} = 35.0\text{ d}$, $f(30\text{ d}) = 0.3827$). Check your exact rehearsal values using the scheduled **Lineage and potency audit project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X`

Consider a distinct fictional candidate `X` with fate distribution $\mathbf{p} = (0.40, 0.25, 0.20, 0.15)$, $p_{\text{self}} = 0.38$, $q_{\text{diff}} = 0.19$, $f_m = 0.990$, $n = 20$ divisions, $N_{\text{eff}} = 12$ niche cells, $\lambda_{\text{rep}} = 0.25\text{ d}^{-1}$, $f_0 = 0.010$, $\Delta r = 0.050\text{ d}^{-1}$, and $t = 20.0\text{ d}$:

1. **Shannon entropy:** $H = -\left[0.40\log_2(0.40) + 0.25\log_2(0.25) + 0.20\log_2(0.20) + 0.15\log_2(0.15)\right] = 1.904\text{ bits}$.
2. **Branching extinction:** $P_{\text{ext}} = 0.19 / 0.38 = 0.5000$.
3. **Methylation retention:** $M_{\text{ret}} = 0.990^{20} = 0.8179$.
4. **Neutral-drift fixation time:** $\tau_{\text{fix}} = (12^2 - 1) / (6 \times 0.25) = 143 / 1.50 = 95.33\text{ d}$.
5. **Aneuploid sweep fraction:** $f(20.0) = \frac{1}{1 + 99\,e^{-0.050 \times 20.0}} = \frac{1}{1 + 99(0.36788)} = 0.02672$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Satisfying five algebraic inequalities does not validate a physical stem-cell line, culture recipe, or therapeutic potential, and this guide excludes human dosing, clinical trials, regulatory approval, and laboratory protocols. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
