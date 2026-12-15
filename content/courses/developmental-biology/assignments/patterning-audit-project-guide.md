# Coupled Embryonic Patterning & Lineage Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Developmental Biology 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`developmental-biology:project-m1-morphogen` through `developmental-biology:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [patterning-audit-rehearsal.csv](/api/v1/courses/developmental-biology/resources/assignments/patterning-audit-rehearsal.csv) (`R_DEV_1`, `R_DEV_2`)
- Project candidate table: [patterning-audit-candidates.csv](/api/v1/courses/developmental-biology/resources/assessment-specs/patterning-audit-candidates.csv) (`P_D1`, `P_D2`, `P_D3`, `P_D4`)

## 1. Purpose and Model Equations

Integrated embryonic patterning requires simultaneously achieving sufficient morphogen signaling reach, tight French-flag boundary precision, bounded somite segment size, supercritical Turing diffusivity separation, and low clonal-barcode homoplasy. All configurations (`R_DEV_1`, `R_DEV_2`, `P_D1..P_D4`) are strictly synthetic mathematical models evaluated using the following five governing equations:

1. **Morphogen decay length and French-flag boundary depth:**
   $$\lambda = \sqrt{\frac{D}{k}} \quad [\mu\text{m}], \qquad x_\theta = \lambda\,\ln\!\left(\frac{C_0}{\theta}\right) \quad [\mu\text{m}].$$
2. **French-flag positional boundary error:**
   $$\sigma_x = \lambda\,\text{CV}_C \quad [\mu\text{m}].$$
3. **Clock-and-wavefront somite length:**
   $$S = v_{\text{wf}}\,T_{\text{clk}} \quad [\mu\text{m}].$$
4. **Turing inhibitor-to-activator diffusivity ratio:**
   $$R_D = \frac{D_v}{D_u}.$$
5. **Clonal barcode collision probability:**
   $$P_{\text{coll}} = 1 - \exp\!\left(-\frac{k_c(k_c - 1)}{2 M}\right).$$

## 2. Project Screening Thresholds and Tasks (`P_D1..P_D4`)

For the four fictional project candidates `P_D1`, `P_D2`, `P_D3`, and `P_D4` in `patterning-audit-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Morphogen reach floor: $x_\theta \ge 120.0\ \mu\text{m}$
- Positional boundary precision bound: $\sigma_x \le 8.00\ \mu\text{m}$
- Somite length bound: $S \le 240.0\ \mu\text{m}$
- Turing diffusivity separation floor: $R_D = D_v / D_u \ge 12.0$
- Barcode collision ceiling: $P_{\text{coll}} \le 0.025$ ($2.50\%$)

Complete the seven project tasks across Milestones M1–M5:
1. Compute $\lambda$ and $x_\theta$ for every candidate (`P_D1..P_D4`) and check $x_\theta \ge 120.0\ \mu\text{m}$.
2. Compute French-flag boundary precision $\sigma_x = \lambda\,\text{CV}_C$ and compare against $\sigma_x \le 8.00\ \mu\text{m}$, noting the antagonistic coupling through $\lambda$.
3. Compute somite length $S = v_{\text{wf}} T_{\text{clk}}$ and diffusivity ratio $R_D = D_v / D_u$ for all four candidates.
4. Compute clonal barcode collision probability $P_{\text{coll}}$ for `P_D1..P_D4` and test against $P_{\text{coll}} \le 0.025$.
5. Apply all five criteria jointly to `P_D1..P_D4`, identify every passing candidate (`P_D1` and `P_D4`), and document the single-channel lineage-collision failure of `P_D2` ($P_{\text{coll}} = 0.04883 > 0.025$) and the five-channel failure of `P_D3`.
6. State at least two simplifying model idealizations (e.g., 1D steady-state SDD without tissue advection, uniform $\text{CV}_C$, constant $v_{\text{wf}}$ and $T_{\text{clk}}$, diffusivity ratio alone without kinetic Jacobian check, or uniform barcode probability) and propose an orthogonal analytical check for each.
7. Separate synthetic algebraic constraint screening from clinical reproductive medicine, human embryo experimentation, therapeutic dosing, or regulatory safety claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_DEV_1` and `R_DEV_2` | **Practice gradebook**: Coupled embryonic patterning project rehearsal |
| M1 | 13 | Morphogen decay length & threshold depth (Task 1) | Case studio: `developmental-biology:project-m1-morphogen` |
| M2 | 13 | French-flag boundary precision error (Task 2) | Case studio: `developmental-biology:project-m2-precision` |
| M3 | 13 | Somite segmentation & Turing ratio $R_D$ (Task 3) | Case studio: `developmental-biology:project-m3-somite-turing` |
| M4 | 14 | Barcode collision risk & candidate selection (Tasks 4–5) | Case studio: `developmental-biology:project-m4-lineage-screening` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `developmental-biology:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_DEV_1` and `R_DEV_2`)

Before analyzing `P_D1..P_D4`, verify your calculation workflow on [patterning-audit-rehearsal.csv](/api/v1/courses/developmental-biology/resources/assignments/patterning-audit-rehearsal.csv) using the same five thresholds ($x_\theta \ge 120.0\ \mu\text{m}$, $\sigma_x \le 8.00\ \mu\text{m}$, $S \le 240.0\ \mu\text{m}$, $R_D \ge 12.0$, $P_{\text{coll}} \le 0.025$). In this rehearsal pair, `R_DEV_1` passes every check ($x_\theta = 131.52\ \mu\text{m}$, $\sigma_x = 6.325\ \mu\text{m}$, $S = 198.0\ \mu\text{m}$, $R_D = 16.0$, $P_{\text{coll}} = 0.012175$), whereas `R_DEV_2` fails all five criteria ($x_\theta = 109.86\ \mu\text{m}$, $\sigma_x = 12.00\ \mu\text{m}$, $S = 280.0\ \mu\text{m}$, $R_D = 8.0$, $P_{\text{coll}} = 0.06890$). Confirm your numbers in the scheduled **Coupled embryonic patterning project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_DEV`

Consider a distinct fictional candidate `X_DEV` with $D = 14.4\ \mu\text{m}^2/\text{s}$, $k = 0.0040\text{ s}^{-1}$, $C_0 = 96.0\text{ nM}$, $\theta = 12.0\text{ nM}$, $\text{CV}_C = 0.075$, $v_{\text{wf}} = 2.10\ \mu\text{m/min}$, $T_{\text{clk}} = 90.0\text{ min}$, $D_u = 3.00\ \mu\text{m}^2/\text{s}$, $D_v = 45.0\ \mu\text{m}^2/\text{s}$, $k_c = 55$ clones, and $M = 100{,}000$ barcodes:

1. **Morphogen reach:** $\lambda = \sqrt{14.4/0.0040} = 60.0\ \mu\text{m}$, so $x_\theta = 60.0\,\ln(96.0/12.0) = 60.0\,\ln(8) = 124.77\ \mu\text{m} \ge 120.0\ \mu\text{m}$.
2. **Positional boundary precision:** $\sigma_x = 60.0 \times 0.075 = 4.50\ \mu\text{m} \le 8.00\ \mu\text{m}$.
3. **Somite length and Turing ratio:** $S = 2.10 \times 90.0 = 189.0\ \mu\text{m} \le 240.0\ \mu\text{m}$, and $R_D = 45.0 / 3.00 = 15.0 \ge 12.0$.
4. **Barcode collision risk:** $P_{\text{coll}} = 1 - \exp(-55 \times 54 / 200{,}000) = 1 - e^{-0.01485} = 0.01474 \le 0.025$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Satisfying five algebraic inequalities does not represent embryonic viability, clinical developmental outcomes, human therapeutic dosing, or regulatory safety approval. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
