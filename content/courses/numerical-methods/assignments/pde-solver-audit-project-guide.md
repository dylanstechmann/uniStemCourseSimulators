# Coupled PDE & Iterative Solver Multi-Constraint Audit Project Guide (Optional, Ungraded)

**Status:** open, optional, and ungraded (partial Numerical Methods 0.1.0; unreviewed and formative-only). Five milestone self-checks in **Case studio** (`numerical-methods:project-m1-peclet-cfl` through `numerical-methods:project-m5-limits-scope`) save private responses locally; nothing is submitted, collected, or graded.
**Data resources:**
- Rehearsal table: [pde-solver-rehearsal.csv](/api/v1/courses/numerical-methods/resources/assignments/pde-solver-rehearsal.csv) (`R_SOLVER_1`, `R_SOLVER_2`)
- Project candidate table: [pde-solver-candidates.csv](/api/v1/courses/numerical-methods/resources/assessment-specs/pde-solver-candidates.csv) (`P_NM1`, `P_NM2`, `P_NM3`, `P_NM4`)

## 1. Purpose and Model Equations

Scientific PDE solver configuration requires satisfying coupled algebraic constraints across spatial oscillation stability (cell Peclet number), explicit parabolic time-step stability (Fourier number), Krylov linear-solver contraction, discretization truncation accuracy, and total computational FLOP budget. All configurations (`R_SOLVER_1`, `R_SOLVER_2`, `P_NM1..P_NM4`) are strictly synthetic mathematical models evaluated using the following five equations with uniform spacing $\Delta x = L / N$:

1. **Advection–diffusion cell Peclet number:**
   $$Pe_h = \frac{u\,\Delta x}{\alpha}.$$
2. **Explicit FTCS parabolic Fourier number:**
   $$Fo = \frac{\alpha\,\Delta t}{\Delta x^2}.$$
3. **Conjugate Gradient energy-norm contraction bound:**
   $$\rho_{\text{CG}} = 2\left(\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}\right)^{k_{\text{CG}}}.$$
4. **Second-order spatial discretization error proxy:**
   $$E_{\text{disc}} = C_{\text{err}}\,\Delta x^2.$$
5. **Total simulation computational work (FLOPs):**
   $$W_{\text{tot}} = N_t \cdot W_{\text{step}}.$$

## 2. Project Screening Thresholds and Tasks (`P_NM1..P_NM4`)

For the four fictional solver configurations `P_NM1`, `P_NM2`, `P_NM3`, and `P_NM4` in `pde-solver-candidates.csv`, test whether each candidate satisfies all five synthetic screening thresholds:
- Central-difference oscillation bound: $Pe_h \le 2.00$
- Explicit parabolic stability bound: $Fo \le 0.500$
- Krylov CG contraction bound: $\rho_{\text{CG}} \le 1.00 \times 10^{-4}$
- Spatial discretization error bound: $E_{\text{disc}} \le 2.50 \times 10^{-3}$
- Computational budget bound: $W_{\text{tot}} \le 5.00 \times 10^{9}$ FLOPs

Complete the seven project tasks across Milestones M1–M5:
1. Compute $\Delta x = L/N$, cell Peclet number $Pe_h$, and Fourier number $Fo$ for every candidate (`P_NM1..P_NM4`), checking $Pe_h \le 2.00$ and $Fo \le 0.500$.
2. Compute CG contraction bound $\rho_{\text{CG}}$ for every candidate and check $\rho_{\text{CG}} \le 1.00 \times 10^{-4}$.
3. Compute spatial error proxy $E_{\text{disc}}$ and total computational work $W_{\text{tot}}$ for every candidate and check margins below $2.50 \times 10^{-3}$ and $5.00 \times 10^9$ FLOPs.
4. Apply all five thresholds jointly to `P_NM1..P_NM4`, identify every passing candidate (`P_NM1` and `P_NM4`), and document the single-channel FTCS stability failure of `P_NM2` ($Fo = 0.640 > 0.500$) and multi-channel failure of `P_NM3`.
5. Quantify how halving $\Delta x$ impacts $Pe_h$, $Fo$ (scaling as $\Delta x^{-2}$), $E_{\text{disc}}$ (scaling as $\Delta x^2$), and CG conditioning $\kappa \propto \Delta x^{-2}$.
6. Identify at least two simplifying model idealizations (e.g., scalar constant diffusivity $\alpha$, decoupled time/space error proxy $C_{\text{err}}\Delta x^2$, worst-case Chebyshev CG bound without spectral clustering, or zero roundoff floor) and propose an orthogonal verification probe (such as MMS refinement or residual tightness checks) for each.
7. Separate algebraic configuration screening from certified software verification, safety-critical control qualification, or regulatory compliance claims.

## 3. Milestones

| Milestone | Suggested week | Task focus | Where to check yourself |
| --- | ---: | --- | --- |
| Rehearsal | 13 | Evaluate all 5 metrics on `R_SOLVER_1` and `R_SOLVER_2` | **Practice gradebook**: Coupled PDE solver project rehearsal |
| M1 | 13 | Grid spacing, cell Peclet & FTCS Fourier stability (Task 1) | Case studio: `numerical-methods:project-m1-peclet-cfl` |
| M2 | 13 | Krylov CG contraction bound & conditioning scaling (Task 2) | Case studio: `numerical-methods:project-m2-cg-bound` |
| M3 | 13 | Spatial discretization error & FLOP budget (Task 3) | Case studio: `numerical-methods:project-m3-error-flops` |
| M4 | 14 | Joint 5-threshold screening & candidate selection (Tasks 4–5) | Case studio: `numerical-methods:project-m4-joint-screen` |
| M5 | 14 | Model idealizations, MMS checks & scope boundaries (Tasks 6–7) | Case studio: `numerical-methods:project-m5-limits-scope` |

## 4. Rehearsal Candidates (`R_SOLVER_1` and `R_SOLVER_2`)

Before analyzing `P_NM1..P_NM4`, verify your calculation pipeline on [pde-solver-rehearsal.csv](/api/v1/courses/numerical-methods/resources/assignments/pde-solver-rehearsal.csv) using the same five thresholds ($Pe_h \le 2.00$, $Fo \le 0.500$, $\rho_{\text{CG}} \le 1.00 \times 10^{-4}$, $E_{\text{disc}} \le 2.50 \times 10^{-3}$, $W_{\text{tot}} \le 5.00 \times 10^9$). In this rehearsal pair, `R_SOLVER_1` passes every check ($Pe_h = 1.600$, $Fo = 0.375$, $\rho_{\text{CG}} = 3.219 \times 10^{-5}$, $E_{\text{disc}} = 1.600 \times 10^{-3}$, $W_{\text{tot}} = 2.000 \times 10^9$), whereas `R_SOLVER_2` fails all five criteria ($Pe_h = 3.200$, $Fo = 0.625$, $\rho_{\text{CG}} = 3.651 \times 10^{-2}$, $E_{\text{disc}} = 4.000 \times 10^{-3}$, $W_{\text{tot}} = 6.000 \times 10^9$). Confirm your numbers in the scheduled **Coupled PDE solver project rehearsal** practice set.

## 5. Worked Example: Separate Synthetic Candidate `X_SOLVER`

Consider a distinct fictional candidate `X_SOLVER` with $L = 1.5\text{ m}$, $N = 75$ ($\Delta x = 0.020\text{ m}$), $u = 0.030\text{ m/s}$, $\alpha = 5.0 \times 10^{-4}\text{ m}^2/\text{s}$, $\Delta t = 0.24\text{ s}$, $\kappa = 81.0$, $k_{\text{CG}} = 50$, $C_{\text{err}} = 4.0$, $W_{\text{step}} = 1.5 \times 10^5$, and $N_t = 10{,}000$:

1. **Cell Peclet:** $Pe_h = \frac{0.030 \times 0.020}{5.0 \times 10^{-4}} = 1.200 \le 2.00$.
2. **Fourier number:** $Fo = \frac{5.0 \times 10^{-4} \times 0.24}{(0.020)^2} = \frac{1.2 \times 10^{-4}}{4.0 \times 10^{-4}} = 0.300 \le 0.500$.
3. **CG bound:** $\frac{\sqrt{81}-1}{\sqrt{81}+1} = 0.80$, so $\rho_{\text{CG}} = 2(0.80)^{50} = 2.854 \times 10^{-5} \le 1.00 \times 10^{-4}$.
4. **Error proxy & FLOPs:** $E_{\text{disc}} = 4.0(0.020)^2 = 1.600 \times 10^{-3} \le 2.50 \times 10^{-3}$, and $W_{\text{tot}} = 10{,}000 \times 1.5 \times 10^5 = 1.500 \times 10^9 \le 5.00 \times 10^9$.

## 6. Limitations and Provenance

All configurations, thresholds, and parameters are synthetic teaching models. Passing five simplified algebraic inequalities does not establish certified numerical software quality, aerospace/robotics safety qualification, clinical modeling validity, or regulatory compliance. Original guide and synthetic datasets: CC BY 4.0, AI-assisted authoring.
