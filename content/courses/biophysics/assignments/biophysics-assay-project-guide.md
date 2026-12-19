# Integrative Biophysical Assay Design & Multi-Scale Model Reconciliation Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Biophysics 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`biophysics:project-m1-thermodynamics` through `biophysics:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [biophysics-assay-rehearsal.csv](/api/v1/courses/biophysics/resources/assignments/biophysics-assay-rehearsal.csv) (`R_ALPHA`, `R_BETA`)
- Project candidate table: [biophysics-assay-candidates.csv](/api/v1/courses/biophysics/resources/assessment-specs/biophysics-assay-candidates.csv) (`P_A`, `P_B`, `P_C`, `P_D`)

## 1. Purpose and Model Equations

Designing a quantitative biophysical single-molecule assay requires satisfying coupled constraints across electrostatics, polymer mechanics, force-dependent bond kinetics, optical FRET sensitivity, and reaction–diffusion transport. All constructs (`R_ALPHA`, `R_BETA`, `P_A..P_D`) are strictly fictional mathematical models evaluated at $T = 298.0\text{ K}$ ($k_B T = 4.114\text{ pN}\cdot\text{nm}$):

1. **Debye electrostatic screening length (1:1 aqueous electrolyte at $298\text{ K}$):**
   $$\lambda_D = \frac{0.304}{\sqrt{I}} \quad [\text{nm}], \qquad I \text{ in mol/L}.$$
2. **Marko–Siggia WLC entropic restoring force:**
   $$F_{\text{WLC}}(x) = \frac{k_B T}{L_p}\left[\frac{1}{4(1 - x/L)^2} - \frac{1}{4} + \frac{x}{L}\right] \quad [\text{pN}].$$
3. **Bell slip-bond dissociation rate and mean lifetime under applied force $F$:**
   $$k_{\text{off}}(F) = k_0 \exp\!\left(\frac{F x^\ddagger}{k_B T}\right) \quad [\text{s}^{-1}], \qquad \tau_{\text{bond}}(F) = \frac{1}{k_{\text{off}}(F)} \quad [\text{s}].$$
4. **Idealized FRET efficiency ($\gamma_{\text{FRET}} = 1$, $\kappa^2 = 2/3$):**
   $$E = \frac{1}{1 + (r_{\text{dye}} / R_0)^6}.$$
5. **1D reaction–diffusion decay length:**
   $$\lambda_{\text{RD}} = \sqrt{\frac{D}{k_{\text{decay}}}} \quad [\mu\text{m}].$$

## 2. Project Screening Thresholds and Tasks (`P_A..P_D`)

For the four fictional project candidates `P_A`, `P_B`, `P_C`, and `P_D` in `biophysics-assay-candidates.csv`, evaluate whether each construct satisfies all five synthetic screening thresholds:
- Electrostatic screening: $\lambda_D \le 1.00\text{ nm}$
- Entropic tether tension: $F_{\text{WLC}} \le 2.00\text{ pN}$
- Kinetic bond stability: $\tau_{\text{bond}} \ge 2.00\text{ s}$
- Optical FRET contrast: $E \ge 0.45$
- Signaling decay range: $\lambda_{\text{RD}} \ge 10.0\ \mu\text{m}$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $\lambda_D$ for each candidate and compare against molecular length scales ($L_p$, $r_{\text{dye}}$).
2. Compute fractional extension $x/L$ and $F_{\text{WLC}}$ for each candidate; explain why $P_C$ stiffens sharply as $x/L \to 0.94$.
3. Compute $k_{\text{off}}(F)$ and $\tau_{\text{bond}}$ for each candidate under its supplied pulling force.
4. Compute FRET efficiency $E$ and reaction–diffusion decay length $\lambda_{\text{RD}}$ for each candidate.
5. Apply all five screening thresholds separately to `P_A..P_D`, identify every passing candidate (`P_A` and `P_D`), and report the binding rejection criterion for `P_B` (fails only $\lambda_D = 1.360\text{ nm} > 1.00\text{ nm}$) and all failing channels for `P_C`.
6. Identify at least two simplifying model assumptions (e.g., Debye–Hückel linearization, constant $\kappa^2 = 2/3$, inextensible WLC, single-barrier Bell law) and name an orthogonal check that could test each without writing a wet-lab protocol.
7. Separate mathematical model selection from experimental, biological, or clinical validation.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Compute all 5 metrics on `R_ALPHA` and `R_BETA` | **Practice gradebook**: Integrative assay project rehearsal |
| M1 | 13 | Screening length & electrostatic assumptions (Task 1) | Case studio: `biophysics:project-m1-thermodynamics` |
| M2 | 13 | WLC force–extension & nonlinear stiffening (Task 2) | Case studio: `biophysics:project-m2-mechanics` |
| M3 | 13 | Bell unbinding kinetics & lifetime margins (Task 3) | Case studio: `biophysics:project-m3-kinetics` |
| M4 | 14 | FRET efficiency, $\lambda_{\text{RD}}$, and threshold decision (Tasks 4–5) | Case studio: `biophysics:project-m4-spectroscopy` |
| M5 | 14 | Model assumptions, identifiability & scope limits (Tasks 6–7) | Case studio: `biophysics:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_ALPHA` and `R_BETA`)

Before analyzing `P_A..P_D`, test your spreadsheet or hand calculations on the separate rehearsal table [biophysics-assay-rehearsal.csv](/api/v1/courses/biophysics/resources/assignments/biophysics-assay-rehearsal.csv) using stricter rehearsal thresholds: $\lambda_D \le 1.00\text{ nm}$, $F_{\text{WLC}} \le 1.50\text{ pN}$, $\tau_{\text{bond}} \ge 2.00\text{ s}$, $E \ge 0.50$, and $\lambda_{\text{RD}} \ge 10.0\ \mu\text{m}$. In this rehearsal pair, `R_ALPHA` passes all five criteria ($\lambda_D = 0.760\text{ nm}$, $F_{\text{WLC}} = 0.370\text{ pN}$, $\tau_{\text{bond}} = 4.652\text{ s}$, $E = 0.639$, $\lambda_{\text{RD}} = 11.18\ \mu\text{m}$), whereas `R_BETA` fails every threshold. Check your exact rehearsal values using the scheduled **Integrative biophysical assay project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X`

Consider a distinct fictional candidate `X` with $I = 0.120\text{ M}$, $L = 200.0\text{ nm}$, $L_p = 45.0\text{ nm}$, $x = 160.0\text{ nm}$ ($x/L = 0.80$), $k_0 = 0.060\text{ s}^{-1}$, $x^\ddagger = 0.50\text{ nm}$, $F = 10.0\text{ pN}$, $R_0 = 5.40\text{ nm}$, $r_{\text{dye}} = 5.40\text{ nm}$, $D = 24.0\ \mu\text{m}^2/\text{s}$, and $k_{\text{decay}} = 0.240\text{ s}^{-1}$ at $k_B T = 4.114\text{ pN}\cdot\text{nm}$:

1. **Debye length:** $\lambda_D = 0.304 / \sqrt{0.120} = 0.8776\text{ nm}$.
2. **WLC force:** $F_{\text{WLC}} = \frac{4.114}{45.0}\left[\frac{1}{4(0.20)^2} - 0.25 + 0.80\right] = 0.09142 \times 6.80 = 0.6217\text{ pN}$.
3. **Bell lifetime:** $k_{\text{off}} = 0.060 \exp(10.0 \times 0.50 / 4.114) = 0.2023\text{ s}^{-1} \implies \tau_{\text{bond}} = 4.943\text{ s}$.
4. **FRET and decay length:** $E = \frac{1}{1 + (5.40/5.40)^6} = 0.5000$, and $\lambda_{\text{RD}} = \sqrt{24.0 / 0.240} = 10.00\ \mu\text{m}$.

## 6. Limitations and Provenance

All candidates, thresholds, and parameters are synthetic teaching models. Passing five simplified algebraic inequalities does not validate a physical construct, assay reagent, or biological hypothesis, and this guide supplies no experimental protocol, instrumentation setting, or clinical guidance. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
