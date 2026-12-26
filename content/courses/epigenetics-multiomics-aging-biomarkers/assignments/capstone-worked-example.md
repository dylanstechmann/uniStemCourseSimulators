# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` data from `assignments/capstone-rehearsal.csv` and summarizes the verified per-link screening outcomes for `assignments/capstone-candidates.csv`. Learners can use these explicit intermediate calculations to verify their own five-link epigenetic biomarker audit scripts step by step. All values represent strictly benign, abstract synthetic biomarker panels and simulated cohort metrics; this worked example is formative, unreviewed, strictly non-clinical, and non-diagnostic, with zero wet-lab, human dosing, therapeutic longevity, or regulatory claims.

## Five synthetic screening thresholds

1. **Bisulfite conversion & binomial read-depth QC (Link 1):** Both `conv_eff_pct` and `read_depth_n` non-blank (otherwise `missing-bisulfite-qc`), conversion efficiency `conv_eff_pct >= 98.5` (otherwise `low-conversion`), and read depth `read_depth_n >= 400` ($\mathrm{SE}_{\max} = 0.5 / \sqrt{N} \le 0.025$, otherwise `low-read-depth`). Also recompute conversion-corrected low-locus methylation $p_{\mathrm{corr}} = (\beta_{\mathrm{obs}} - \varepsilon_{\mathrm{nc}}) / (1 - \varepsilon_{\mathrm{nc}})$ where $\varepsilon_{\mathrm{nc}} = 1 - \text{conv\_eff\_pct}/100$.
2. **Bulk cell-type deconvolution & composition confounding audit (Link 2):** Constrained NNLS residual `nnls_residual <= 0.050` (otherwise `unmodeled-celltype-residual`) AND composition-induced bulk beta shift $\Delta\beta_{\mathrm{comp}} = |\Delta f_{\mathrm{imm}}| \cdot |\beta_{\mathrm{imm}} - \beta_{\mathrm{epi}}| \le 0.040$ (otherwise `composition-confounded`).
3. **Technical-noise ICC reliability & longitudinal slope noise (Link 3):** `sigma_tech_yr` non-blank (otherwise `missing-reliability-audit`), $\mathrm{ICC} = \sigma_{\mathrm{bio}}^2 / (\sigma_{\mathrm{bio}}^2 + \sigma_{\mathrm{tech}}^2) \ge 0.90$, and `sigma_tech_yr <= 0.80` years (otherwise `low-icc-noise`). Also compute 1-year two-point pace noise $\mathrm{SD}(\hat{p}_{1\mathrm{yr}}) = \sqrt{2}\,\sigma_{\mathrm{tech}}$.
4. **Longitudinal Cox & Gompertz survival calibration (Link 4):** `c_index` non-blank (otherwise `missing-survival-audit`), 1-SD Hazard Ratio $\mathrm{HR}_{1\mathrm{SD}} = \exp(\beta_{\mathrm{Cox}}) \ge 1.25$, and Harrell's concordance `c_index >= 0.70` (otherwise `weak-survival-calibration`). Also compute equivalent chronological-age hazard shift $\Delta t_{\mathrm{eq}} = \beta_{\mathrm{Cox}} / \alpha_{\mathrm{Gomp}}$.
5. **Somatic cell-identity attractor preservation bound (Link 5):** `identity_score >= 0.60` (if `< 0.60`, flag `identity-collapsed` explicitly to separate severe dedifferentiation from minor erosion), `identity_score >= 0.75` (otherwise `identity-erosion`), and `pulse_age_reset_pct >= 20.0` (otherwise `insufficient-reset`).

## Rehearsal panel R_BIO_1

- **Link 1 (Bisulfite QC):** `conv_eff_pct = 99.0` ($\varepsilon_{\mathrm{nc}} = 0.010$), $p_{\mathrm{corr}} = (0.1090 - 0.0100) / 0.9900 = 0.1000$, and `read_depth_n = 625 >= 400` ($\mathrm{SE}_{\max} = 0.5 / 25 = 0.0200 \le 0.025$) (pass).
- **Link 2 (Deconvolution audit):** `nnls_residual = 0.024 <= 0.050` and $\Delta\beta_{\mathrm{comp}} = 0.05 \times 0.60 = 0.030 \le 0.040$ (pass).
- **Link 3 (Reliability ICC):** $\sigma_{\mathrm{bio}} = 4.0$, $\sigma_{\mathrm{tech}} = 0.60 \implies \mathrm{ICC} = 16.0 / (16.0 + 0.36) = 0.97800$ ($97.80\% \ge 90\%$) and $\mathrm{SD}(\hat{p}_{1\mathrm{yr}}) = 0.8485$ (pass).
- **Link 4 (Survival calibration):** $\beta_{\mathrm{Cox}} = 0.32 \implies \mathrm{HR}_{1\mathrm{SD}} = \exp(0.32) = 1.3771 \ge 1.25$, $\Delta t_{\mathrm{eq}} = 0.32 / 0.080 = 4.00\ \text{yr}$, `c_index = 0.76 >= 0.70` (pass).
- **Link 5 (Identity preservation):** `identity_score = 0.84 >= 0.75` and `pulse_age_reset_pct = 32.0 >= 20.0` (pass).

**Result for `R_BIO_1`:** passes all five synthetic biomarker audit screens (`0` failed links).

## Rehearsal panel R_BIO_2

- **Link 1 (Bisulfite QC):** `conv_eff_pct = 96.0 < 98.5` ($\varepsilon_{\mathrm{nc}} = 0.040$, $p_{\mathrm{corr}} = (0.1360 - 0.0400)/0.9600 = 0.1000$), `read_depth_n = 500` ($\mathrm{SE}_{\max} = 0.0224$) (fail `low-conversion`).
- **Link 2 (Deconvolution audit):** `nnls_residual = 0.030 <= 0.050`, yet $\Delta\beta_{\mathrm{comp}} = 0.15 \times 0.60 = 0.090 > 0.040$ (fail `composition-confounded`).
- **Link 3 (Reliability ICC):** $\sigma_{\mathrm{bio}} = 4.0$, $\sigma_{\mathrm{tech}} = 1.60 > 0.80 \implies \mathrm{ICC} = 16.0 / (16.0 + 2.56) = 0.86207$ ($86.21\% < 90\%$), $\mathrm{SD}(\hat{p}_{1\mathrm{yr}}) = 2.2627$ (fail `low-icc-noise`).
- **Link 4 (Survival calibration):** $\mathrm{HR}_{1\mathrm{SD}} = \exp(0.30) = 1.3499 \ge 1.25$, $\Delta t_{\mathrm{eq}} = 3.75\ \text{yr}$, `c_index = 0.74 >= 0.70` (pass).
- **Link 5 (Identity preservation):** `identity_score = 0.82 >= 0.75` and `pulse_age_reset_pct = 28.0 >= 20.0` (pass).

**Result for `R_BIO_2`:** fails three links (`low-conversion`, `composition-confounded`, `low-icc-noise`) while passing Links 4 and 5.

## Candidate reconciliation summary (`assignments/capstone-candidates.csv`)

| Candidate | Conv (%) & Depth ($N$, $\mathrm{SE}_{\max}$) | NNLS resid & $\Delta\beta_{\mathrm{comp}}$ | $\mathrm{ICC}$ (%) & $\sigma_{\mathrm{tech}}$ ($\text{yr}$) | $\mathrm{HR}_{1\mathrm{SD}}$, $\Delta t_{\mathrm{eq}}$ & $C$ | Identity & Reset (%) | Screens failed |
|---|---|---|---|---|---|---|
| `P_BIO_1` | $99.5\%$, $900$ ($0.0167$) | $0.018$, $0.022$ | $98.78\%$, $0.50$ | $1.4333$, $4.50\ \text{yr}$, $0.79$ | $0.86$, $36.0\%$ | none |
| `P_BIO_2` | $99.0\%$, $625$ ($0.0200$) | $0.028$, $0.130$ | $80.00\%$, $1.80$ | $1.3231$, $3.50\ \text{yr}$, $0.75$ | $0.81$, $26.0\%$ | `composition-confounded`, `low-icc-noise` |
| `P_BIO_3` | $99.0\%$, $100$ ($0.0500$) | $0.022$, $0.025$ | $97.80\%$, $0.60$ | $1.1735$, $2.00\ \text{yr}$, $0.63$ | $0.85$, $30.0\%$ | `low-read-depth`, `weak-survival-calibration` |
| `P_BIO_4` | $99.0\%$, $625$ ($0.0200$) | $0.095$, $0.020$ | missing (`sigma_tech_yr` blank) | $1.3499$, $3.75\ \text{yr}$, missing | $0.48$ (collapsed), $68.0\%$ | `unmodeled-celltype-residual`, `missing-reliability-audit`, `missing-survival-audit`, `identity-collapsed` |

## Audit boundary and hygiene notes

Notice `P_BIO_2`: clean bisulfite QC ($99.0\%$, $N = 625$) and an attractive nominal concordance ($C = 0.75$, $\mathrm{HR} = 1.3231$) conceal severe immune-composition confounding ($\Delta\beta_{\mathrm{comp}} = 0.130 > 0.040$) and unacceptable technical replicate variance ($\sigma_{\mathrm{tech}} = 1.80\ \text{yr}$, $\mathrm{ICC} = 80.00\%$, $\mathrm{SD}(\hat{p}_{1\mathrm{yr}}) = 2.5456$). Meanwhile, `P_BIO_3` combines strong ICC ($97.80\%$) with shallow read depth ($N = 100$, $\mathrm{SE}_{\max} = 0.0500$) and weak mortality calibration ($\mathrm{HR} = 1.1735 < 1.25$, $C = 0.63$). Finally, `P_BIO_4` illustrates the partial-reprogramming illusion: its headline $68.0\%$ age reset coincides with severe somatic identity collapse (`identity_score = 0.48 < 0.60` $\implies$ `identity-collapsed`), an unmodeled cell-type NNLS residual (`0.095 > 0.050`), and blank `sigma_tech_yr` and `c_index` fields that must remain explicitly flagged rather than zero-filled. All findings remain strictly synthetic, benign, non-clinical, and non-diagnostic.
