# Coupled hPSC Lab-QC Multi-Constraint Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Cell-Culture and Stem-Cell Laboratory Concepts 0.2.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`cell-culture-stem-cell-lab:project-m1-growth-buffering` through `cell-culture-stem-cell-lab:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [hpsc-qc-rehearsal.csv](/api/v1/courses/cell-culture-stem-cell-lab/resources/assignments/hpsc-qc-rehearsal.csv) (`R_QC_1`, `R_QC_2`)
- Project candidate table: [hpsc-qc-candidates.csv](/api/v1/courses/cell-culture-stem-cell-lab/resources/assessment-specs/hpsc-qc-candidates.csv) (`P_C1`, `P_C2`, `P_C3`, `P_C4`)

## 1. Purpose and Model Equations

Preliminary stem-cell laboratory QC planning requires satisfying coupled algebraic constraints across proliferation rate, $\text{CO}_2$–bicarbonate buffering, spherical aggregate oxygen transport, mycoplasma/STR confidence, and cryopreservation recovery. All configurations (`R_QC_1`, `R_QC_2`, `P_C1..P_C4`) are strictly synthetic mathematical models evaluated using the shared constants $\text{p}K_a' = 6.10$, $K_H = 30.0\text{ mM/atm}$, $D_{O_2} = 2.00 \times 10^{-5}\text{ cm}^2/\text{s}$, $\text{Se} = 0.960$, and $\text{Sp} = 0.990$:

1. **Exponential doubling time ($t_{\text{lag}} = 0$):**
   $$t_d = \frac{t_{\text{elapsed}}}{\log_2(N_f / N_0)} \quad [\text{h}].$$
2. **Henderson–Hasselbalch $\text{pH}$:**
   $$\text{pH} = 6.10 + \log_{10}\!\left(\frac{[\text{HCO}_3^-]}{30.0\,p_{\text{CO}_2}}\right).$$
3. **Spherical aggregate normoxic radius ratio ($C_{\text{crit}} = 0$):**
   $$R_{\max} = 10^4\sqrt{\frac{6\,D_{O_2}\,C_0}{q_{O_2}}} \quad [\mu\text{m}], \qquad \rho_{O_2} = \frac{R_{\text{agg}}}{R_{\max}}.$$
4. **Negative-PCR residual mycoplasma risk and Tanabe STR score:**
   $$P_{\text{res}} = 1 - \text{NPV} = \frac{(1 - \text{Se})\pi}{(1 - \text{Se})\pi + \text{Sp}(1 - \pi)}, \qquad S_{\text{Tanabe}} = \frac{2\,N_{\text{shared}}}{N_{\text{query}} + N_{\text{ref}}}.$$
5. **Two-factor cryopreservation recovery:**
   $$R_{\text{thaw}} = \exp\!\left(-\frac{\alpha}{B} - \beta\,B\right).$$

## 2. Project Screening Thresholds and Tasks (`P_C1..P_C4`)

For the four fictional project candidates `P_C1`, `P_C2`, `P_C3`, and `P_C4` in `hpsc-qc-candidates.csv`, test whether each satisfies all five synthetic screening thresholds:
- Doubling time window: $16.0\text{ h} \le t_d \le 28.0\text{ h}$
- Medium buffer window: $7.20 \le \text{pH} \le 7.45$
- Normoxic aggregate bound: $\rho_{O_2} \le 1.00$
- Post-negative-PCR residual mycoplasma bound: $P_{\text{res}} \le 5.00 \times 10^{-3}$ ($0.50\%$)
- Post-thaw viable recovery bound: $R_{\text{thaw}} \ge 0.70$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $t_d$ and $\text{pH}$ for every candidate (`P_C1..P_C4`).
2. Compute $R_{\max}$ and $\rho_{O_2}$ for every candidate (`P_C1..P_C4`).
3. Compute $P_{\text{res}}$ and $S_{\text{Tanabe}}$ (verifying $S_{\text{Tanabe}} \ge 0.85$ as an identity check) for each candidate.
4. Compute $R_{\text{thaw}}$ and optimal rate $B^* = \sqrt{\alpha/\beta}$ for each candidate.
5. Apply all five screening thresholds jointly to `P_C1..P_C4`, identify every passing candidate (`P_C1` and `P_C4`), and document the single-channel hypoxic failure of `P_C2` ($\rho_{O_2} = 1.338 > 1.00$) and multi-channel failure of `P_C3`.
6. State at least two idealizing model assumptions (e.g., zero lag time $t_{\text{lag}} = 0$, zero-order $q_{O_2}$, constant $K_H$, independent assay controls, or empirical cryo envelope) and propose an orthogonal analytical check for each.
7. Separate mathematical threshold screening from wet-lab reagent recipes, clinical translation protocols, regulatory CBER/biologics licensing, biologics manufacturing release, or therapeutic dosing claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all metrics on `R_QC_1` and `R_QC_2` | **Practice gradebook**: Coupled hPSC lab-QC project rehearsal |
| M1 | 13 | Doubling time & Henderson–Hasselbalch pH (Task 1) | Case studio: `cell-culture-stem-cell-lab:project-m1-growth-buffering` |
| M2 | 13 | Aggregate $O_2$ reaction–diffusion margins (Task 2) | Case studio: `cell-culture-stem-cell-lab:project-m2-oxygen-diffusion` |
| M3 | 13 | Bayesian mycoplasma risk & Tanabe STR check (Task 3) | Case studio: `cell-culture-stem-cell-lab:project-m3-identity-mycoplasma` |
| M4 | 14 | Cryo recovery & joint candidate screening (Tasks 4–5) | Case studio: `cell-culture-stem-cell-lab:project-m4-cryo-selection` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 6–7) | Case studio: `cell-culture-stem-cell-lab:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_QC_1` and `R_QC_2`)

Before analyzing `P_C1..P_C4`, verify your calculation pipeline on [hpsc-qc-rehearsal.csv](/api/v1/courses/cell-culture-stem-cell-lab/resources/assignments/hpsc-qc-rehearsal.csv) using the same five thresholds. In this rehearsal pair, `R_QC_1` passes every check ($t_d = 22.00\text{ h}$, $\text{pH} = 7.367$, $\rho_{O_2} = 0.800$, $P_{\text{res}} = 1.681 \times 10^{-3}$, $R_{\text{thaw}} = 0.8281$), whereas `R_QC_2` fails all five criteria (and scores $S_{\text{Tanabe}} = 0.6923 < 0.85$). Confirm your numbers in **Coupled hPSC lab-QC project rehearsal**.

## 5. Worked Example: Separate Synthetic Candidate `X_QC`

Consider a distinct fictional candidate `X_QC` with $N_0 = 22{,}000$, $N_f = 176{,}000$ over $64.5\text{ h}$, $[\text{HCO}_3^-] = 25.5\text{ mM}$, $p_{\text{CO}_2} = 0.0469\text{ atm}$, $C_0 = 0.205\text{ mM}$, $q_{O_2} = 6.00 \times 10^{-2}\text{ mM/s}$, $R_{\text{agg}} = 162.0\text{ }\mu\text{m}$, $\pi = 0.035$, $\alpha = 0.13$, $\beta = 0.055$, $B = 1.15\text{ }^\circ\text{C/min}$, and $25/26$ shared STR alleles:
1. **Doubling time:** $t_d = 64.5 / \log_2(8) = 21.50\text{ h} \in [16.0, 28.0]$.
2. **Buffer pH:** $\text{pH} = 6.10 + \log_{10}(25.5 / (30.0 \times 0.0469)) = 7.358 \in [7.20, 7.45]$.
3. **Oxygen diffusion:** $R_{\max} = 202.5\text{ }\mu\text{m}$, so $\rho_{O_2} = 162.0 / 202.5 = 0.800 \le 1.00$.
4. **Mycoplasma & STR:** $P_{\text{res}} = 1.463 \times 10^{-3} \le 5.00 \times 10^{-3}$ and $S_{\text{Tanabe}} = 50/52 = 0.9615$.
5. **Cryo recovery:** $R_{\text{thaw}} = \exp(-0.13/1.15 - 0.055 \times 1.15) = 0.8384 \ge 0.70$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing simplified algebraic inequalities does not authorize wet-lab hPSC work, establish biosafety approval, or qualify clinical manufacturing, therapeutic translation, or therapeutic dosing. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
