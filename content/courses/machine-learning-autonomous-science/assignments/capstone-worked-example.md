# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only synthetic-original records from `assignments/capstone-rehearsal.csv` and summarizes expected screening patterns for `assessment-specs/dbtl-audit-candidates.csv`. It verifies every arithmetic link so learners can audit their own implementation. It does not authorize autonomous physical-actuator control, wet-lab synthesis execution, regulatory validation, or clinical decision support.

## Screening definitions

The five synthetic screens are:
1. Grouped validation $\mathrm{RMSE}_{\mathrm{val}} = \sqrt{\mathrm{val\_mse}} \le 1.25$ units.
2. Positive-definiteness guard $\sigma_*^2 = k_{**} - q_* > 0$, followed by $\alpha_{\mathrm{UCB}} = \mu + \kappa \sigma_* \ge 12.0$ units.
3. Expected Improvement $\mathrm{EI} = (\mu - y^+)\Phi(z) + \sigma_* \phi(z)$ with $z = (\mu - y^+)/\sigma_*$, and stopping ratio $\mathrm{BCR}_{\mathrm{stop}} = V_0\,\mathrm{EI}/c_{\mathrm{assay}} \ge 1.00$ (with arbitrary synthetic utility scale $V_0$).
4. Weighted reliability calibration $\mathrm{ECE} = (\sum_{b=1}^3 n_b g_b)/(\sum_{b=1}^3 n_b) \le 0.050$.
5. Distribution-shift robustness $\Delta F_1 = F_{1,\mathrm{ID}} - F_{1,\mathrm{OOD}} \le 0.100$.

## Rehearsal candidate `R_ML_1`

- Validation RMSE: $\mathrm{RMSE}_{\mathrm{val}} = \sqrt{1.21} = 1.1000$ units (pass, $\le 1.25$).
- Posterior variance and UCB: $\sigma_*^2 = 4.00 - 2.56 = 1.4400 > 0 \implies \sigma_* = 1.2000$ units; $\alpha_{\mathrm{UCB}} = 10.60 + 2.0(1.2000) = 13.0000$ units (pass, $\ge 12.0$).
- Standardized improvement, EI, and stopping BCR: $z = (10.60 - 10.20)/1.2000 = +0.33333$; $\Phi(z) = 0.63056$, $\phi(z) = 0.37738$; $\mathrm{EI} = 0.40(0.63056) + 1.20(0.37738) = 0.70508$ units; $\mathrm{BCR}_{\mathrm{stop}} = 6.0(0.70508)/4.0 = 1.05763$ (pass, $\ge 1.00$).
- Calibration ECE: $(200\times 0.02 + 150\times 0.04 + 150\times 0.05)/500 = (4.0 + 6.0 + 7.5)/500 = 0.0350$ (pass, $\le 0.050$).
- Shift drop: $\Delta F_1 = 0.84 - 0.78 = 0.0600$ (pass, $\le 0.100$).

`R_ML_1` passes all five synthetic algebraic screens, though its $\mathrm{BCR}_{\mathrm{stop}}$ margin above $1.00$ is only $5.76\%$.

## Rehearsal candidate `R_ML_2`

- Validation RMSE: $\mathrm{RMSE}_{\mathrm{val}} = \sqrt{1.00} = 1.0000$ units (pass, $\le 1.25$).
- Posterior variance and UCB: $\sigma_*^2 = 4.00 - 3.36 = 0.6400 > 0 \implies \sigma_* = 0.8000$ units; $\alpha_{\mathrm{UCB}} = 11.00 + 2.0(0.8000) = 12.6000$ units (pass, $\ge 12.0$).
- Standardized improvement, EI, and stopping BCR: $z = (11.00 - 12.20)/0.8000 = -1.5000$; $\Phi(-1.50) = 0.06681$, $\phi(-1.50) = 0.12952$; $\mathrm{EI} = (-1.20)(0.06681) + 0.80(0.12952) = 0.02345$ units; $\mathrm{BCR}_{\mathrm{stop}} = 6.0(0.02345)/4.0 = 0.03517$ (fails, $< 1.00$).
- Calibration ECE: $(200\times 0.08 + 150\times 0.09 + 150\times 0.07)/500 = (16.0 + 13.5 + 10.5)/500 = 0.0800$ (fails, $> 0.050$).
- Shift drop: $\Delta F_1 = 0.86 - 0.71 = 0.1500$ (fails, $> 0.100$).

`R_ML_2` passes RMSE and UCB while failing BCR, ECE, and OOD shift simultaneously—demonstrating why high UCB alone never justifies running another assay round when the incumbent already exceeds the mean and the surrogate is miscalibrated under plate shift.

## Candidate dataset summary (`assessment-specs/dbtl-audit-candidates.csv`)

| Candidate | RMSE (units) | $\sigma_*$ (units) | UCB (units) | EI (units) | $\mathrm{BCR}_{\mathrm{stop}}$ | ECE | $\Delta F_1$ | Screens failed |
|---|---|---|---|---|---|---|---|---|
| `P_ML_1` | 1.2000 | 1.2000 | 13.0000 | 0.70508 | 1.0576 | 0.0690 | 0.1500 | ece, shift |
| `P_ML_2` | 0.9000 | 1.3000 | 13.4000 | 0.68237 | 1.0236 | 0.0290 | 0.0600 | none |
| `P_ML_3` | 1.5000 | 0.9000 | 11.9000 | 0.02990 | 0.0359 | 0.0790 | 0.0600 | rmse, ucb, bcr, ece |
| `P_ML_4` | 1.0000 | invalid ($\sigma_*^2 = -0.20$) | n/a | n/a | n/a | 0.0330 | 0.0600 | invalid-posterior-variance |

## Sensitivity and identifiability notes

Notice the fragile margin of `P_ML_2`: it passes every screen, yet its $\mathrm{BCR}_{\mathrm{stop}} = 1.0236$ falls below $1.00$ if the assumed utility scale $V_0$ drops by more than $2.3\%$ (below $5.862$) or if $\sigma_*$ is overestimated by $0.03$ units due to kernel lengthscale misspecification. For `P_ML_4`, the negative posterior variance $\sigma_*^2 = 4.00 - 4.20 = -0.20$ indicates a broken Cholesky solve or non-positive-definite covariance kernel; UCB, EI, and BCR must be reported as invalid (`n/a`) rather than silently zero-clamped. All figures are synthetic-original and formative only, providing no physical-actuator authorization or clinical decision support.
