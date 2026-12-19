# Virtual Lab: Synthetic Solver Convergence, Stiff Stability, and Conditioning Trace Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every step size, truncation error, condition number, CG contraction bound, and amplification factor in [solver-convergence-traces.csv](/api/v1/courses/numerical-methods/resources/labs/solver-convergence-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a production benchmark, certified numerical library, or safety-critical validation claim.

## 1. Investigation Question and Learning Objectives

Multi-channel solver verification combines grid-refinement convergence orders ($p_{\text{emp}}$), Krylov Conjugate Gradient energy-norm contraction bounds ($\rho_{\text{CG}}$), and stiff implicit amplification factors ($|R_{\text{BE}}|$). When synthetic traces `NM01` through `NM06` are recorded across two correlated parameter sweeps (`grid-sweep` and `stiff-sweep`), how do we reconcile theoretical bounds against logged channels while preserving unrecorded channels and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute empirical convergence orders $p_{\text{emp}} = \ln(e_h / e_{h/2}) / \ln 2$ across synthetic trace records `NM01`–`NM06` and flag order-degradation mismatches.
2. Verify Conjugate Gradient Chebyshev energy-norm contraction bounds $2\big((\sqrt{\kappa}-1)/(\sqrt{\kappa}+1)\big)^k$ across condition numbers $\kappa \in [25, 400]$.
3. Reconcile Backward Euler stiff amplification $|R_{\text{BE}}(z)| = 1 / (1 + |z|)$ while preserving blank unrecorded channels (`NM05`) and correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [solver-convergence-traces.csv](/api/v1/courses/numerical-methods/resources/labs/solver-convergence-traces.csv) and work on a preserved copy. Confirm **6** rows (`NM01` through `NM06`) and **15** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_solver` | string | Synthetic trace and solver identifiers (`Synthetic-Solver-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `grid-sweep` (`NM01..NM03`) and `stiff-sweep` (`NM04..NM06`) are correlated sweeps, not independent samples |
| `step_h`, `error_coarse`, `error_fine` | dimensionless | Coarse step $h$, error $e_h$, and halved-step error $e_{h/2}$ |
| `theoretical_order`, `measured_order` | dimensionless | Expected order $p_{\text{th}}$ and empirical order $p_{\text{meas}}$ |
| `cg_kappa`, `cg_iters`, `cg_bound_ratio` | dimensionless | SPD condition number $\kappa$, CG step $k$, and theoretical energy-norm bound ratio |
| `stiff_lambda_dt`, `measured_be_amp` | dimensionless | Stiffness parameter $|z| = -\lambda \Delta t$ and Backward Euler amplification factor; blank in `NM05` means unrecorded (never zero!) |
| `evidence_status` | string | `complete`, `order-degradation-mismatch`, or `stiff-channel-unrecorded` |

## 3. Governing Equations

1. **Empirical convergence order (halved step $h \to h/2$):**
   $$p_{\text{emp}} = \frac{\ln(e_h / e_{h/2})}{\ln 2}.$$
2. **Conjugate Gradient energy-norm contraction bound:**
   $$\rho_{\text{CG}} = 2 \left(\frac{\sqrt{\kappa} - 1}{\sqrt{\kappa} + 1}\right)^k.$$
3. **Backward Euler amplification factor ($z = -|z| < 0$):**
   $$|R_{\text{BE}}(-|z|)| = \frac{1}{1 + |z|}.$$

## 4. Worked Reconciliation of Record `NM01`

For `NM01` (`Synthetic-Solver-A1`, part of `grid-sweep`):
- **Convergence order:** $e_h = 4.00 \times 10^{-3}$, $e_{h/2} = 1.00 \times 10^{-3}$, so:
  $$p_{\text{emp}} = \frac{\ln(4.00 \times 10^{-3} / 1.00 \times 10^{-3})}{\ln 2} = \frac{\ln 4}{\ln 2} = 2.000,$$
  matching `theoretical_order = 2.0` and `measured_order = 2.000`.
- **CG bound:** With $\kappa = 25.0$ ($\sqrt{\kappa} = 5.0$) and $k = 10$:
  $$\rho_{\text{CG}} = 2 \left(\frac{5 - 1}{5 + 1}\right)^{10} = 2 \left(\frac{2}{3}\right)^{10} = 3.4683 \times 10^{-2}.$$
- **Stiff Backward Euler amplification:** With $|z| = 4.0$, $|R_{\text{BE}}| = \frac{1}{1 + 4.0} = 0.2000$, matching `measured_be_amp = 0.2000`.

## 5. Analysis Sequence and Self-Check

1. Recompute $p_{\text{emp}}$ and $\rho_{\text{CG}}$ for all six records (`NM01`–`NM06`). Explain why `NM04` fails order reconciliation: its theoretical order is $4.0$, yet $e_h / e_{h/2} = 1.60 \times 10^{-4} / 4.44 \times 10^{-5} = 3.6036$ gives $p_{\text{emp}} = 1.849$, indicating boundary-order reduction, non-smooth data, or an unconverged linear solve.
2. Recompute $|R_{\text{BE}}|$ where recorded (`NM01`–`NM04`, `NM06`), and leave `NM05` flagged as unrecorded rather than substituting zero (which would falsely imply infinite instantaneous damping $|z| \to \infty$).
3. Note that `NM01`–`NM03` (`grid-sweep`) represent nested grid/condition refinements of a single solver family and cannot be treated as independent statistical samples.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic solver convergence, stiff stability, and conditioning`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero wall-clock noise or hardware profiling dependencies. This lab provides no software certification, mission-critical verification, or operational safety claims. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
