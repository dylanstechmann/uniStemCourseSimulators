# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only synthetic data from `assignments/capstone-rehearsal.csv` and summarizes expected screening outputs for `assignments/capstone-candidates.csv`. It demonstrates every arithmetic link so learners can audit their own scripts or spreadsheets. All records are `synthetic-original` and formative only; they do not establish physical robot ISO-10218 safety certification, live actuator authorization, clinical lab automation approval, or academic credit.

## Screening thresholds summary

The five synthetic teaching screens are:
1. Combined quadrature 3D grasp positioning error budget $\varepsilon_{\mathrm{grasp}} = \sqrt{\varepsilon_{\mathrm{lat}}^2 + \delta z^2 + \varepsilon_{\mathrm{reg}}^2 + \varepsilon_{\mathrm{arm}}^2} \le 2.50\ \mathrm{mm}$;
2. Continuous 99% P4P RANSAC ($s = 4$) pose-estimation compute latency $t_{\mathrm{RANSAC}} = N_{\mathrm{req}} \tau_{\mathrm{iter}} \le 20.0\ \mathrm{ms}$, where $N_{\mathrm{req}} = \ln(0.01) / \ln(1 - w^4)$;
3. Effective discrete IBVS closed-loop step under depth-estimate mismatch $\eta_{\mathrm{IBVS}} = \lambda \rho_Z T_s \le 1.00$ (monotonic non-oscillatory region below the $2.00$ instability cliff);
4. C-space corridor clearance margin $c_{\mathrm{margin}} = W_{\mathrm{gap}}/2 - r_{\mathrm{rob}} \ge 10.0\ \mathrm{mm}$ AND trapezoidal pick-and-place motion time $T_{\mathrm{move}} = \Delta s / v_{\max} + v_{\max} / a_{\max} \le 2.20\ \mathrm{s}$;
5. Open-hardware yield-adjusted unit cost-reduction factor $F_{\mathrm{cost}} = P_{\mathrm{buy}} / c_{\mathrm{unit}} \ge 3.00\ \text{fold}$, where $c_{\mathrm{unit}} = C_{\mathrm{fix}} / N_{\mathrm{batch}} + c_{\mathrm{var}} / Y$.

## Rehearsal candidate R_CELL_1

Inputs: $f = 1200.0\ \mathrm{px}$, $B = 0.120\ \mathrm{m}$, $Z = 0.80\ \mathrm{m}$, $e_{\mathrm{rms}} = 0.30\ \mathrm{px}$, $\delta d = 0.20\ \mathrm{px}$, $\sigma_\psi = 1.50\ \mathrm{mrad}$, $L_{\mathrm{ext}} = 200.0\ \mathrm{mm}$, $\varepsilon_{\mathrm{arm}} = 0.25\ \mathrm{mm}$, $w = 0.50$, $\tau_{\mathrm{iter}} = 0.12\ \mathrm{ms}$, $\lambda = 8.0\ \mathrm{s}^{-1}$, $\rho_Z = 1.25$, $T_s = 0.040\ \mathrm{s}$, $W_{\mathrm{gap}} = 130.0\ \mathrm{mm}$, $r_{\mathrm{rob}} = 45.0\ \mathrm{mm}$, $\Delta s = 0.48\ \mathrm{m}$, $v_{\max} = 0.40\ \mathrm{m/s}$, $a_{\max} = 0.80\ \mathrm{m/s^2}$, $N_{\mathrm{batch}} = 10$, $C_{\mathrm{fix}} = 1500.0\ \mathrm{CU}$, $c_{\mathrm{var}} = 450.0\ \mathrm{CU}$, $Y = 0.90$, $P_{\mathrm{buy}} = 2600.0\ \mathrm{CU}$.

- **Link 1 — 3D perception-to-grasp error budget:** Lateral pixel uncertainty $\varepsilon_{\mathrm{lat}} = 1000(0.80)(0.30)/1200.0 = 0.200\ \mathrm{mm}$, stereo depth uncertainty $\delta z = 1000(0.80^2)(0.20)/(1200.0 \times 0.120) = 0.889\ \mathrm{mm}$, fiducial lever-arm error $\varepsilon_{\mathrm{reg}} = 200.0(1.50) \times 10^{-3} = 0.300\ \mathrm{mm}$, and arm repeatability $\varepsilon_{\mathrm{arm}} = 0.250\ \mathrm{mm}$ combine in quadrature to
  $$
  \varepsilon_{\mathrm{grasp}} = \sqrt{0.200^2 + 0.889^2 + 0.300^2 + 0.250^2} = 0.991\ \mathrm{mm} \quad (\text{pass}, \le 2.50\ \mathrm{mm}).
  $$
- **Link 2 — RANSAC pose-estimation compute latency:** With $w^4 = 0.50^4 = 0.0625$, required 99% trials are $N_{\mathrm{req}} = \ln(0.01)/\ln(1 - 0.0625) = 71.36$, yielding
  $$
  t_{\mathrm{RANSAC}} = 71.36 \times 0.12 = 8.56\ \mathrm{ms} \quad (\text{pass}, \le 20.0\ \mathrm{ms}).
  $$
- **Link 3 — Discrete IBVS closed-loop stability margin:**
  $$
  \eta_{\mathrm{IBVS}} = 8.0 \times 1.25 \times 0.040 = 0.400 \quad (\text{pass}, \le 1.00).
  $$
- **Link 4 — C-space clearance and trapezoidal motion time:** Check cruise condition $\Delta s = 0.48\ \mathrm{m} \ge v_{\max}^2/a_{\max} = 0.20\ \mathrm{m}$. Clearance margin and motion time are
  $$
  c_{\mathrm{margin}} = \frac{130.0}{2} - 45.0 = 20.0\ \mathrm{mm} \quad (\text{pass}, \ge 10.0\ \mathrm{mm}), \qquad T_{\mathrm{move}} = \frac{0.48}{0.40} + \frac{0.40}{0.80} = 1.70\ \mathrm{s} \quad (\text{pass}, \le 2.20\ \mathrm{s}).
  $$
- **Link 5 — Open-hardware BOM cost reduction:** Amortized unit cost is $c_{\mathrm{unit}} = 1500.0/10 + 450.0/0.90 = 150.0 + 500.0 = 650.00\ \mathrm{CU}$, giving
  $$
  F_{\mathrm{cost}} = \frac{2600.0}{650.00} = 4.00\ \text{fold} \quad (\text{pass}, \ge 3.00\ \text{fold}).
  $$

`R_CELL_1` satisfies all five synthetic screens cleanly with balanced perception, compute, control, clearance, and economic margins.

## Rehearsal candidate R_CELL_2

`R_CELL_2` keeps identical motion geometry ($c_{\mathrm{margin}} = 20.0\ \mathrm{mm}$, $T_{\mathrm{move}} = 1.70\ \mathrm{s}$) and batch economics ($c_{\mathrm{unit}} = 650.00\ \mathrm{CU}$, $F_{\mathrm{cost}} = 4.00\ \text{fold}$), so Links 4 and 5 pass. However, narrowing baseline to $0.080\ \mathrm{m}$ while raising standoff to $1.30\ \mathrm{m}$ inflates $\delta z = 4.401\ \mathrm{mm}$, alongside $\varepsilon_{\mathrm{lat}} = 0.650\ \mathrm{mm}$ and $\varepsilon_{\mathrm{reg}} = 1.050\ \mathrm{mm}$, pushing $\varepsilon_{\mathrm{grasp}} = 4.581\ \mathrm{mm}$ (fails Link 1, $> 2.50\ \mathrm{mm}$). Dropping inlier ratio to $w = 0.35$ pushes $N_{\mathrm{req}} = 304.58$ and $t_{\mathrm{RANSAC}} = 36.55\ \mathrm{ms}$ (fails Link 2, $> 20.0\ \mathrm{ms}$), while aggressive servo gain $\lambda = 22.0\ \mathrm{s}^{-1}$ combined with $\rho_Z = 1.50$ depth bias drives $\eta_{\mathrm{IBVS}} = 1.320$ (fails Link 3, $> 1.00$, causing damped oscillatory overshoot).

## Candidate dataset summary

| Candidate | $\varepsilon_{\mathrm{grasp}}$ (mm) | $t_{\mathrm{RANSAC}}$ (ms) | $\eta_{\mathrm{IBVS}}$ | $c_{\mathrm{margin}}$ (mm) | $T_{\mathrm{move}}$ (s) | $F_{\mathrm{cost}}$ (fold) | Screens failed |
|---|---:|---:|---:|---:|---:|---:|---|
| P_CELL_1 | 3.599 | 5.76 | 0.384 | 22.5 | 1.70 | 4.43 | grasp_error |
| P_CELL_2 | 0.664 | 3.98 | 0.460 | 25.0 | 1.60 | 4.31 | none |
| P_CELL_3 | 0.738 | 67.95 | 1.152 | 20.0 | 1.70 | 2.22 | ransac_budget, ibvs_stability, cost |
| P_CELL_4 | 1.059 | 8.56 | 0.432 | 7.0 | 2.30 | 2.48 | motion_clearance, cost |

## Uncertainty and scope reminder

Standoff height ($Z^2$), feature inlier ratio ($w^{-4}$), depth-bias gain inflation ($\rho_Z$), corridor gap width, and manufacturing yield govern pass/fail flips across the five links. Both `R_CELL_1` and `P_CELL_2` pass all five synthetic screens, yet passing algebraic teaching checks never constitutes physical robot ISO-10218 safety certification, live actuator authorization, clinical lab automation validation, or academic credit.
