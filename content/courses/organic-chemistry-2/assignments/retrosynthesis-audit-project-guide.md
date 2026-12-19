# Integrative Retrosynthetic Route & Mass-Efficiency Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Organic Chemistry II 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`organic-chemistry-2:project-m1-disconnection` through `organic-chemistry-2:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [retrosynthesis-audit-rehearsal.csv](/api/v1/courses/organic-chemistry-2/resources/assignments/retrosynthesis-audit-rehearsal.csv) (`R_ALPHA`, `R_BETA`)
- Project candidate table: [retrosynthesis-audit-candidates.csv](/api/v1/courses/organic-chemistry-2/resources/assessment-specs/retrosynthesis-audit-candidates.csv) (`P_A`, `P_B`, `P_C`, `P_D`)

## 1. Purpose and Governing Equations

Evaluating a synthetic organic route requires reconciling multistep yield compounding, stoichiometric atom economy, overall process mass intensity, transition-metal catalyst turnover, and kinetic stereoselectivity or regioselectivity simultaneously. All candidates (`R_ALPHA`, `R_BETA`, `P_A..P_D`) are strictly fictional synthetic route models evaluated at $T = 298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$):

1. **Longest Linear Sequence Overall Yield ($Y_{\text{LLS}}$):**
   $$Y_{\text{LLS}} = y_{\text{step}}^{L},$$
   where $y_{\text{step}}$ is the uniform fractional step yield (`step_yield_frac`) and $L$ is the longest linear sequence step count (`lls_steps`).
2. **Route Atom Economy ($\text{AE}$):**
   $$\text{AE} = \frac{MW_{\text{target}}}{MW_{\text{total\_reactants}}} \times 100\ [\%].$$
3. **Process Mass Intensity ($\text{PMI}$):**
   $$\text{PMI} = \frac{m_{\text{total\_inputs}}}{m_{\text{target}}}.$$
4. **Catalytic Turnover Number ($\text{TON}$):**
   $$\text{TON} = \frac{Y_{\text{cat\_step}}}{x_{\text{cat}}},$$
   where $Y_{\text{cat\_step}}$ is `cat_step_yield` and $x_{\text{cat}}$ is `cat_mol_frac`.
5. **Kinetic FMO / Transition-State Selectivity Ratio ($S$):**
   $$S = \exp\!\left(\frac{\Delta\Delta G^\ddagger}{R T}\right), \qquad RT = 8.31446 \times 10^{-3} \times 298.15 = 2.47896\text{ kJ/mol}.$$

## 2. Project Screening Thresholds and Tasks (`P_A..P_D`)

For the four fictional route candidates `P_A`, `P_B`, `P_C`, and `P_D` in `retrosynthesis-audit-candidates.csv`, test whether each synthetic route satisfies all five project screening thresholds:
- Longest linear sequence yield: $Y_{\text{LLS}} \ge 0.35$
- Atom economy: $\text{AE} \ge 55.0\%$
- Process mass intensity: $\text{PMI} \le 18.0$
- Catalytic turnover number: $\text{TON} \ge 150$
- Kinetic selectivity ratio: $S \ge 25.0$

Complete the seven project tasks across Milestones M1–M5:
1. Compute $Y_{\text{LLS}}$ and starting-material amplification factor ($1 / Y_{\text{LLS}}$) for `P_A..P_D`.
2. Compute $\text{AE}$ and $\text{PMI}$ for all four candidates; identify why `P_B` fails solely on $\text{PMI} = 21.5 > 18.0$ despite identical $Y_{\text{LLS}}$, $\text{AE}$, $\text{TON}$, and $S$ to `P_A`.
3. Compute $\text{TON}$ for the cross-coupling step across `P_A..P_D` and verify why `P_C` falls below $\text{TON} \ge 150$.
4. Compute kinetic selectivity $S$ at $298.15\text{ K}$ for all four candidates.
5. Apply all five thresholds jointly to `P_A..P_D`, identify every passing candidate (`P_A` and `P_D`), and list the exact binding rejection reason(s) for `P_B` ($\text{PMI} = 21.5 > 18.0$) and `P_C` (fails all five channels).
6. State at least two idealizing assumptions across the five equations (e.g., uniform step yield, idealized stoichiometric $\text{AE}$ vs. solvent-dominated $\text{PMI}$, zero catalyst deactivation, single-barrier Eyring $\Delta\Delta G^\ddagger$) and propose non-operational theoretical sensitivity checks.
7. Separate algebraic route screening from wet-lab procedures, solvent safety recipes, regulatory pathways, or clinical/commercial claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Compute all 5 metrics on `R_ALPHA` and `R_BETA` | **Practice gradebook**: Integrative retrosynthetic audit rehearsal |
| M1 | 13 | Longest linear sequence yield & step-compounding (Task 1) | Case studio: `organic-chemistry-2:project-m1-disconnection` |
| M2 | 13 | Atom economy & PMI solvent-load audit (Task 2) | Case studio: `organic-chemistry-2:project-m2-atom-economy` |
| M3 | 13 | Catalytic cross-coupling TON evaluation (Task 3) | Case studio: `organic-chemistry-2:project-m3-catalysis` |
| M4 | 14 | Selectivity ratio $S$ & five-gate decision (Tasks 4–5) | Case studio: `organic-chemistry-2:project-m4-selectivity` |
| M5 | 14 | Model idealizations & non-operational boundaries (Tasks 6–7) | Case studio: `organic-chemistry-2:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_ALPHA` and `R_BETA`)

Before evaluating `P_A..P_D`, verify your calculations on the separate rehearsal table [retrosynthesis-audit-rehearsal.csv](/api/v1/courses/organic-chemistry-2/resources/assignments/retrosynthesis-audit-rehearsal.csv) using stricter rehearsal thresholds: $Y_{\text{LLS}} \ge 0.40$, $\text{AE} \ge 60.0\%$, $\text{PMI} \le 15.0$, $\text{TON} \ge 150$, and $S \ge 30.0$. In this rehearsal pair, `R_ALPHA` passes all five criteria ($Y_{\text{LLS}} = 0.4521$, $\text{AE} = 66.67\%$, $\text{PMI} = 12.0$, $\text{TON} = 180$, $S = 40.91$), whereas `R_BETA` fails every threshold. Check your exact rehearsal values using the scheduled **Integrative retrosynthetic audit rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Route `X`

Consider a distinct fictional route `X` with $L = 4$ steps at $y_{\text{step}} = 0.85$, $MW_{\text{target}} = 240.0\text{ g/mol}$, $MW_{\text{total\_reactants}} = 384.0\text{ g/mol}$, $m_{\text{total\_inputs}} = 14.0\text{ kg}$ for $1.00\text{ kg}$ target, $Y_{\text{cat\_step}} = 0.84$, $x_{\text{cat}} = 0.004$, and $\Delta\Delta G^\ddagger = 9.00\text{ kJ/mol}$ at $298.15\text{ K}$:

1. **LLS yield:** $Y_{\text{LLS}} = 0.85^4 = 0.5220$.
2. **Atom economy & PMI:** $\text{AE} = (240.0 / 384.0) \times 100\% = 62.50\%$, and $\text{PMI} = 14.0 / 1.00 = 14.0$.
3. **Catalytic TON:** $\text{TON} = 0.84 / 0.004 = 210$.
4. **Selectivity ratio:** $S = \exp(9.00 / 2.47896) = 37.73$.

## 6. Limitations and Provenance

All routes, yields, masses, and energetics are synthetic teaching models. Passing five algebraic inequalities does not validate experimental feasibility, synthetic scalability, purification performance, or safety, and this guide supplies no wet-lab procedures, regulatory guidance, or clinical claims. Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/calendar/) and [MIT OCW 5.43](https://ocw.mit.edu/courses/5-43-advanced-organic-chemistry-spring-2007/pages/syllabus/). Original guide and CSVs: CC BY 4.0, AI-assisted authoring.
