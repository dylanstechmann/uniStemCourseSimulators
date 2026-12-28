# Capstone Project Guide: Five-Link Synthetic Mass Spectrometry & Bioanalytical Assay Audit

## Project purpose

This optional, ungraded self-assessment capstone asks learners to integrate five coupled quantitative pillars of modern bioanalytical mass spectrometry—mass-axis accuracy and Orbitrap-scaled resolving power ($|\Delta m_{\mathrm{ppm}}|$ and $R(\mathrm{eval\_mz})$), chromatographic gradient peak capacity and scan duty cycle ($n_c$ and $N_{\mathrm{pts}}$), proteomics target-decoy PSM and protein-level FDR control ($\mathrm{FDR}_{\mathrm{PSM}}$ and `protein_fdr_pct`), targeted isotope-dilution sensitivity ($\mathrm{LOD}$ and $\mathrm{LOQ}$), and qualifier-to-quantifier transition-ratio specificity ($\delta_{\mathrm{ratio}}$ separating severe co-eluting isobaric interference from moderate drift)—into one deterministic, reproducible audit memo. Every candidate record represents a strictly benign, abstract synthetic assay evaluated exclusively against authored pedagogical screening inequalities. No real patient sample, clinical diagnostic test, CLIA/CAP/IVD assay qualification, forensic toxicology chain-of-custody report, FDA/EMA/ICH M10 bioanalytical submission, or actionable wet-lab or high-voltage hardware procedure is designed, validated, or qualified.

## Data provenance and file layout

Two `synthetic-original` CSV tables in `assignments/` drive this capstone, paired with a separate step-by-step verification memo:
1. `assignments/capstone-rehearsal.csv` contains two rehearsal assay candidates (`R_MS_1` and `R_MS_2`) whose exact intermediate metrics and per-link pass/fail flags are verified line by line in `assignments/capstone-worked-example.md`, enabling learners to unit-test their audit script before evaluating the candidate table.
2. `assignments/capstone-candidates.csv` contains four evaluation assay candidates (`P_MS_1`, `P_MS_2`, `P_MS_3`, and `P_MS_4`) engineered specifically to isolate distinct multi-link bioanalytical failure modes: one robust all-pass reference assay (`P_MS_1`), one undersampled and protein-FDR-inflated assay hiding behind strong mass accuracy, high peak capacity, and compliant $0.88\%$ PSM FDR (`P_MS_2`), one low-resolution and weak-LOQ assay passing FDR and duty-cycle screens (`P_MS_3`), and one compressed fast-gradient assay masking low peak capacity, severe $+45.00\%$ isobaric transition interference, and blank FDR and blank-noise columns (`P_MS_4`).

Both CSV tables share identical columns: `candidate_id`, `data_status`, `obs_mz`, `theo_mz`, `res_200`, `eval_mz`, `gradient_min`, `peak_width_s`, `cycle_time_s`, `n_target_psm`, `n_decoy_psm`, `protein_fdr_pct`, `cal_slope_per_nm`, `sigma_blank`, `qual_ratio_obs`, `qual_ratio_ref`, and `notes`. Every row carries `data_status = synthetic-original`.

## Derivation: The five coupled synthetic mass spectrometry audit links

For every candidate row, evaluate all five links independently using the exact equations derived in Modules 1, 5, 6, 8, and 9, and report an explicit per-link set of failure flags rather than collapsing heterogeneous physical, chromatographic, and statistical failures into a single weighted composite score:

### Link 1 — Mass accuracy & Orbitrap resolving-power QC (Modules 1 & 5)

From observed centroid `obs_mz`, theoretical ion mass `theo_mz`, Orbitrap reference resolving power at $m/z = 200$ (`res_200`), and evaluation mass `eval_mz`, compute absolute relative mass error in $\mathrm{ppm}$ and Orbitrap-scaled resolving power $R(\mathrm{eval\_mz}) \propto (m/z)^{-1/2}$:

$$
\begin{aligned}
|\Delta m_{\mathrm{ppm}}| &= 10^{6} \times \frac{|\mathrm{obs\_mz} - \mathrm{theo\_mz}|}{\mathrm{theo\_mz}}, \\
R(\mathrm{eval\_mz}) &= \mathrm{res\_200} \times \sqrt{\frac{200.0}{\mathrm{eval\_mz}}}.
\end{aligned}
$$

*Synthetic teaching screen:* if either `obs_mz` or `res_200` is blank, preserve the blank explicitly and flag `missing-mass-qc`. Otherwise require $|\Delta m_{\mathrm{ppm}}| \le 5.0\ \mathrm{ppm}$ (else flag `mass-accuracy-drift`) AND $R(\mathrm{eval\_mz}) \ge 30000$ (else flag `insufficient-resolving-power`).

### Link 2 — Chromatographic gradient peak capacity & scan duty cycle (Module 6)

From gradient length `gradient_min` ($t_G = 60 \cdot \mathrm{gradient\_min}$ in seconds), average $4\sigma$ base elution peak width `peak_width_s` ($w_b$), and total scan cycle duration `cycle_time_s` ($t_{\mathrm{cycle}}$), compute peak capacity $n_c$ and points across the elution peak $N_{\mathrm{pts}}$:

$$
\begin{aligned}
n_c &= 1 + \frac{60 \cdot \mathrm{gradient\_min}}{\mathrm{peak\_width\_s}}, \qquad N_{\mathrm{pts}} = \frac{\mathrm{peak\_width\_s}}{\mathrm{cycle\_time\_s}}.
\end{aligned}
$$

*Synthetic teaching screen:* require $n_c \ge 150.0$ (else flag `low-peak-capacity`, warning of heavy co-elution overlap!) AND $N_{\mathrm{pts}} \ge 10.0$ points/peak (else flag `undersampled-peak`, diagnosing severe apex aliasing!).

### Link 3 — Proteomics target-decoy PSM & protein-level FDR audit (Module 8)

From passing target PSM count `n_target_psm`, decoy PSM count `n_decoy_psm`, and independently controlled `protein_fdr_pct`, compute concatenated target-decoy PSM FDR:

$$
\begin{aligned}
\mathrm{FDR}_{\mathrm{PSM}}\ (\%) &= 100 \times \frac{\mathrm{n\_decoy\_psm}}{\mathrm{n\_target\_psm}}.
\end{aligned}
$$

*Synthetic teaching screen:* if either `n_decoy_psm` or `protein_fdr_pct` is blank, preserve both blanks explicitly and flag `missing-fdr-audit` without zero-filling! Otherwise require BOTH $\mathrm{FDR}_{\mathrm{PSM}} \le 1.00\%$ AND `protein_fdr_pct <= 1.00` (else flag `excessive-fdr`). Auditing both levels prevents single-hit decoy scatter from sneaking a $2.80\%$ protein FDR past a clean $0.88\%$ PSM screen!

### Link 4 — Targeted isotope-dilution LOD & LOQ sensitivity audit (Module 9)

From calibration response-ratio slope `cal_slope_per_nm` ($S$, in $\mathrm{nM}^{-1}$) and blank response-ratio standard deviation `sigma_blank`, compute $\mathrm{LOD}$ and $\mathrm{LOQ}$ in $\mathrm{nM}$:

$$
\begin{aligned}
\mathrm{LOD} &= \frac{3.3\,\sigma_{\mathrm{blank}}}{S}, \qquad \mathrm{LOQ} = \frac{10.0\,\sigma_{\mathrm{blank}}}{S}.
\end{aligned}
$$

*Synthetic teaching screen:* if `sigma_blank` is blank, preserve the blank explicitly and flag `missing-loq-audit` without imputing zero! Otherwise require $\mathrm{LOQ} \le 2.00\ \mathrm{nM}$ (else flag `weak-loq-sensitivity`).

### Link 5 — Qualifier-to-quantifier transition-ratio specificity screen (Module 9)

From observed qualifier-to-quantifier area ratio `qual_ratio_obs` and neat standard reference `qual_ratio_ref`, compute percentage relative deviation $\delta_{\mathrm{ratio}}$:

$$
\begin{aligned}
\delta_{\mathrm{ratio}}\ (\%) &= 100 \times \frac{|\mathrm{qual\_ratio\_obs} - \mathrm{qual\_ratio\_ref}|}{\mathrm{qual\_ratio\_ref}}.
\end{aligned}
$$

*Synthetic teaching screen:* separate severe co-eluting isobaric interference cleanly from moderate ratio drift—whenever $\delta_{\mathrm{ratio}} > 30.0\%$, flag `severe-isobaric-interference`; whenever $15.0\% < \delta_{\mathrm{ratio}} \le 30.0\%$, flag `moderate-ratio-drift`; and only $\delta_{\mathrm{ratio}} \le 15.0\%$ passes Link 5 cleanly.

## Fully worked example summary and milestones (M1–M5)

As verified step by step in `assignments/capstone-worked-example.md`:
- Rehearsal candidate **`R_MS_1`** achieves $|\Delta m_{\mathrm{ppm}}| = 1.9990\ \mathrm{ppm}$ and $R(800) = 60000$, $n_c = 201.0$ with $N_{\mathrm{pts}} = 15.00$, $\mathrm{FDR}_{\mathrm{PSM}} = 0.80\%$ with protein FDR $0.85\%$, $\mathrm{LOD} = 0.396\ \mathrm{nM}$ and $\mathrm{LOQ} = 1.200\ \mathrm{nM}$, and $\delta_{\mathrm{ratio}} = 5.00\%$—passing all five synthetic screens (`0` failed links).
- Rehearsal candidate **`R_MS_2`** passes isotope-dilution LOQ ($1.400\ \mathrm{nM}$) and transition specificity ($4.00\%$), yet fails Link 1 (`mass-accuracy-drift` at $8.9955\ \mathrm{ppm} > 5.0\ \mathrm{ppm}$), fails Link 2 (`undersampled-peak` at $N_{\mathrm{pts}} = 15.0 / 2.50 = 6.00 < 10.0$), and fails Link 3 (`excessive-fdr` at $2.00\%$ PSM / $3.20\%$ protein).

Learners self-assess their capstone across five ungraded milestones in Case Studio (`rubrics/case-studio.json`):
- **M1 (`project-m1-pipeline`):** Build the deterministic five-link audit script reading `assignments/capstone-rehearsal.csv` and `assignments/capstone-candidates.csv` with exact formulas, severe-vs-moderate interference separation, and strict blank-cell preservation.
- **M2 (`project-m2-rehearsal`):** Reconcile `R_MS_1` and `R_MS_2` against all five screens and verify exact agreement with `assignments/capstone-worked-example.md`.
- **M3 (`project-m3-candidates`):** Complete the five-link audit table for `P_MS_1` through `P_MS_4`, confirming that `P_MS_1` is the sole all-pass evaluation candidate (`1.4993 ppm`, `R(800) = 60000`, `n_c = 226.0`, `16.00 pts/peak`, `0.70% / 0.78%` FDR, `LOQ = 0.900 nM`, `3.00%` shift), while diagnosing `P_MS_2` (`undersampled-peak`, `excessive-fdr`), `P_MS_3` (`insufficient-resolving-power` at `R(800) = 22500`, `weak-loq-sensitivity` at `3.500 nM`), and `P_MS_4` (`low-peak-capacity`, `missing-fdr-audit`, `missing-loq-audit`, `severe-isobaric-interference`).
- **M4 (`project-m4-sensitivity`):** Perturb `res_200`, `peak_width_s`, `cycle_time_s`, `protein_fdr_pct`, `sigma_blank`, and `qual_ratio_obs` across threshold boundaries and evaluate coupled sensitivity–resolution–speed–specificity trade-offs (connecting directly to Module 16).
- **M5 (`project-m5-scope`):** Document at least two physical or statistical idealizations per link, propose computational verification checks (lock-mass drift charts, apex-sampling residual tests, entrapment decoy calibration, $1/x^2$ weighted residual audits, full-MS2 PRM cosine checks), and write an explicit non-clinical, non-diagnostic, non-forensic, non-regulated scope boundary statement.

## Self-check audit checklist

Before finalizing your self-assessment memo, verify every numerical checkpoint independently:
1. Verify `P_MS_1` passes all five links (`1.4993 ppm`, `R(800) = 60000`, `n_c = 226.0`, `N_pts = 16.00`, `0.70%` PSM / `0.78%` protein FDR, `LOQ = 0.900 nM`, `delta_ratio = 3.00%`).
2. Verify `P_MS_2` fails exactly `{undersampled-peak, excessive-fdr}` ($N_{\mathrm{pts}} = 12.0 / 2.00 = 6.00 < 10.0$; protein FDR $2.80\% > 1.00\%$ despite $0.88\%$ PSM FDR).
3. Verify `P_MS_3` fails exactly `{insufficient-resolving-power, weak-loq-sensitivity}` ($R(800) = 45000\sqrt{200/800} = 22500 < 30000$; $\mathrm{LOQ} = 10.0 \times 0.0140 / 0.0400 = 3.500\ \mathrm{nM} > 2.00\ \mathrm{nM}$).
4. Verify `P_MS_4` triggers `{low-peak-capacity, missing-fdr-audit, missing-loq-audit, severe-isobaric-interference}` ($n_c = 1 + 1500/15.0 = 101.0 < 150.0$; blank decoy/protein FDR and blank `sigma_blank` preserved without zero-filling; $\delta_{\mathrm{ratio}} = 100 \times |0.580 - 0.400| / 0.400 = 45.00\% > 30.0\%$).

## Regimes, model breakdown and non-clinical scope

The five algebraic screening inequalities (`|delta_m_ppm| <= 5.0` and `R(eval_mz) >= 30000`; `n_c >= 150.0` and `N_pts >= 10.0`; `FDR_PSM <= 1.00%` and `protein_fdr_pct <= 1.00%`; `LOQ <= 2.00 nM`; `delta_ratio <= 15.0%` with severe interference `> 30.0%`) are strictly authored pedagogical thresholds built to train constraint-first analytical auditing and failure-mode isolation. Passing all five synthetic screens does **not** establish clinical diagnostic validity, CLIA/CAP/IVD laboratory qualification, forensic evidentiary admissibility, or FDA/EMA/ICH M10 bioanalytical method validation. This capstone is ungraded, unreviewed, formative-only, personal open-source educational content developed with substantial AI assistance; it confers no university credit and includes zero actionable wet-lab or high-voltage hardware assembly procedures.
