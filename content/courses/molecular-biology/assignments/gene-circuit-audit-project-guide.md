# Integrative Gene-Circuit & Perturbation Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Molecular Biology 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`molecular-biology:project-m1-hybridization` through `molecular-biology:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [gene-circuit-rehearsal.csv](/api/v1/courses/molecular-biology/resources/assignments/gene-circuit-rehearsal.csv) (`R_ALPHA`, `R_BETA`)
- Project candidate table: [gene-circuit-candidates.csv](/api/v1/courses/molecular-biology/resources/assessment-specs/gene-circuit-candidates.csv) (`G_A`, `G_B`, `G_C`, `G_D`)

## 1. Purpose and Governing Equations

Auditing a synthetic regulatory gene-circuit construct requires reconciling coupled quantitative criteria across probe hybridization thermodynamics, Boltzmann transcriptional repression, mRNA turnover kinetics, stochastic telegraph expression noise, and CRISPRi mismatch specificity. All constructs (`R_ALPHA`, `R_BETA`, `G_A`–`G_D`) are strictly fictional mathematical models evaluated using $R = 1.987 \times 10^{-3}\text{ kcal/(mol}\cdot\text{K)}$ and $RT = 0.616\text{ kcal/mol}$ (at $310\text{ K}$):

1. **Non-self-complementary duplex melting temperature (with $C_T$ converted from $\mu\text{M}$ to $\text{M}$ via $C_T = c_{\mu\text{M}} \times 10^{-6}$):**
   $$T_m = \frac{\Delta H^\circ}{\Delta S^\circ + R \ln(C_T / 4)} \quad [\text{K}].$$
2. **Boltzmann simple-repression fold-change (weak-promoter limit):**
   $$\text{FC}_{\text{rep}} = \frac{1}{1 + \frac{R_{\text{tf}}}{N_{\text{NS}}} \exp(\Delta\varepsilon_{\text{rd}} / k_B T)},$$
   where `binding_energy_kbt` gives $|\Delta\varepsilon_{\text{rd}}| / (k_B T) > 0$.
3. **First-order mRNA half-life:**
   $$t_{1/2} = \frac{\ln 2}{\gamma_m} \quad [\text{min}].$$
4. **Exact two-state telegraph Fano factor:**
   $$F_m = 1 + \frac{k_{\text{off}} \, k_{\text{tx}}}{(k_{\text{on}} + k_{\text{off}})(k_{\text{on}} + k_{\text{off}} + \gamma_m)}.$$
5. **CRISPRi off-target thermodynamic discrimination ratio:**
   $$S_{\text{off}} = \exp\!\left(\frac{\Delta\Delta G_{\text{mm}}}{RT}\right).$$

## 2. Project Screening Thresholds and Tasks (`G_A..G_D`)

For the four fictional circuit candidates `G_A`, `G_B`, `G_C`, and `G_D` in `gene-circuit-candidates.csv`, evaluate whether each construct satisfies all five synthetic quantitative thresholds:
- Probe duplex thermal stability: $T_m \ge 330.0\text{ K}$
- Boltzmann transcriptional repression: $\text{FC}_{\text{rep}} \le 0.050$ (at least $20\times$ repression)
- Responsive mRNA turnover: $t_{1/2} \le 10.0\text{ min}$
- Stochastic expression noise ceiling: $F_m \le 6.00$
- CRISPRi off-target specificity ratio: $S_{\text{off}} \ge 50.0$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $T_m$ (converting `ct_um` to molarity) for every candidate and compare against the $330.0\text{ K}$ stability floor.
2. Compute $\text{FC}_{\text{rep}}$ for every candidate against the $\le 0.050$ threshold and verify weak-promoter assumptions.
3. Compute mRNA half-life $t_{1/2}$ and exact telegraph Fano factor $F_m$ for every candidate, comparing exact $F_m$ against the $1 + k_{\text{tx}}/k_{\text{off}}$ bursting approximation.
4. Compute CRISPRi discrimination ratio $S_{\text{off}}$, apply all five screening thresholds jointly to `G_A..G_D`, identify every passing candidate (`G_A` and `G_D`), and report the exact binding failure criterion for `G_B` (fails only duplex stability $T_m = 319.95\text{ K} < 330.0\text{ K}$) and all failing channels for `G_C`.
5. State at least two simplifying idealizations across the five coupled equations (for example, two-state melting $\Delta C_p = 0$, weak-promoter limit, Markovian promoter dwell times, equilibrium $K_d$ CRISPRi specificity) and propose orthogonal non-operational checks for each.
6. Separate algebraic model screening from experimental validation, wet-lab cloning/transfection, or clinical claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Compute all 5 metrics on `R_ALPHA` and `R_BETA` | **Practice gradebook**: Integrative gene-circuit project rehearsal |
| M1 | 13 | Duplex melting $T_m$ & NN assumptions (Task 1) | Case studio: `molecular-biology:project-m1-hybridization` |
| M2 | 13 | Boltzmann repression $\text{FC}_{\text{rep}}$ (Task 2) | Case studio: `molecular-biology:project-m2-transcription` |
| M3 | 13 | mRNA half-life $t_{1/2}$ & telegraph Fano factor $F_m$ (Task 3) | Case studio: `molecular-biology:project-m3-stochastic` |
| M4 | 14 | CRISPRi $S_{\text{off}}$ & joint screening decision (Task 4) | Case studio: `molecular-biology:project-m4-specificity` |
| M5 | 14 | Idealizations, identifiability & scope limits (Tasks 5–6) | Case studio: `molecular-biology:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_ALPHA` and `R_BETA`)

Before analyzing `G_A..G_D`, verify your hand calculations on the separate rehearsal table [gene-circuit-rehearsal.csv](/api/v1/courses/molecular-biology/resources/assignments/gene-circuit-rehearsal.csv) using stricter rehearsal thresholds: $T_m \ge 330.0\text{ K}$, $\text{FC}_{\text{rep}} \le 0.050$, $t_{1/2} \le 10.0\text{ min}$, $F_m \le 5.00$, and $S_{\text{off}} \ge 60.0$. In this rehearsal pair, `R_ALPHA` passes all five criteria ($T_m = 343.68\text{ K}$, $\text{FC}_{\text{rep}} = 0.0155$, $t_{1/2} = 6.93\text{ min}$, $F_m = 4.655$, $S_{\text{off}} = 130.34$), whereas `R_BETA` fails every threshold. Check your exact rehearsal values using the scheduled **Integrative gene-circuit project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X`

Consider a distinct fictional candidate `X` with $\Delta H^\circ = -162.0\text{ kcal/mol}$, $\Delta S^\circ = -0.450\text{ kcal/(mol}\cdot\text{K)}$, $C_T = 2.0\ \mu\text{M}$, $R_{\text{tf}} = 460$, $N_{\text{NS}} = 4.6 \times 10^6$, $|\Delta\varepsilon_{\text{rd}}| / (k_B T) = 13.0$, $\gamma_m = 0.110\text{ min}^{-1}$, $k_{\text{on}} = 0.025\text{ min}^{-1}$, $k_{\text{off}} = 1.00\text{ min}^{-1}$, $k_{\text{tx}} = 4.00\text{ min}^{-1}$, and $\Delta\Delta G_{\text{mm}} = 2.60\text{ kcal/mol}$ ($RT = 0.616\text{ kcal/mol}$):

1. **Melting temperature:** $R \ln(5.0 \times 10^{-7}) = -0.02883$, so $T_m = -162.0 / (-0.47883) = 338.32\text{ K}$.
2. **Repression fold-change:** $(460 / 4.6 \times 10^6) e^{13.0} = 10^{-4} \times 442413 = 44.24$, so $\text{FC}_{\text{rep}} = 1 / 45.24 = 0.02210$.
3. **Half-life and Fano factor:** $t_{1/2} = \ln 2 / 0.110 = 6.301\text{ min}$, and $F_m = 1 + \frac{1.00 \times 4.00}{(1.025)(1.135)} = 1 + 3.4383 = 4.438$.
4. **Specificity ratio:** $S_{\text{off}} = \exp(2.60 / 0.616) = 68.09$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Satisfying five simplified inequalities does not validate a genetic circuit, oligonucleotide reagent, or biological hypothesis, and this guide supplies no laboratory protocol, plasmid map, or clinical/translational guidance. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
