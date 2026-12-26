# Capstone Worked Example (Separate from Learner Guide)

This worked example uses exclusively `synthetic-original` data from `assignments/capstone-rehearsal.csv` and summarizes the verified per-link screening outcomes for `assignments/capstone-candidates.csv`. Learners can use these explicit intermediate calculations to verify their own five-link mass spectrometry and bioanalytical assay audit scripts step by step. All values represent strictly benign, abstract synthetic instrument runs and simulated analytical mixtures; this worked example is formative, unreviewed, strictly non-clinical, non-diagnostic, non-forensic, and carries zero CLIA/CAP/IVD or regulated bioanalytical validation claims.

## Five synthetic screening thresholds

1. **Mass accuracy & Orbitrap resolving-power QC (Link 1):** Both `obs_mz` and `res_200` non-blank (otherwise `missing-mass-qc`), relative mass error $|\Delta m_{\mathrm{ppm}}| = 10^6 \times |\mathrm{obs\_mz} - \mathrm{theo\_mz}| / \mathrm{theo\_mz} \le 5.0\ \mathrm{ppm}$ (otherwise `mass-accuracy-drift`), and Orbitrap-scaled resolving power $R(\mathrm{eval\_mz}) = \mathrm{res\_200} \times \sqrt{200.0 / \mathrm{eval\_mz}} \ge 30000$ (otherwise `insufficient-resolving-power`).
2. **Chromatographic peak capacity & scan duty cycle (Link 2):** Gradient peak capacity $n_c = 1 + (60 \cdot \mathrm{gradient\_min}) / \mathrm{peak\_width\_s} \ge 150.0$ (otherwise `low-peak-capacity`) AND peak sampling density $N_{\mathrm{pts}} = \mathrm{peak\_width\_s} / \mathrm{cycle\_time\_s} \ge 10.0$ points across the elution peak (otherwise `undersampled-peak`).
3. **Proteomics target-decoy PSM & protein FDR audit (Link 3):** Both `n_decoy_psm` and `protein_fdr_pct` non-blank (otherwise `missing-fdr-audit` without zero-filling), $\mathrm{FDR}_{\mathrm{PSM}} = 100 \times \mathrm{n\_decoy\_psm} / \mathrm{n\_target\_psm} \le 1.00\%$, AND `protein_fdr_pct <= 1.00` (otherwise `excessive-fdr`).
4. **Targeted isotope-dilution LOQ sensitivity audit (Link 4):** `sigma_blank` non-blank (otherwise `missing-loq-audit` without zero-filling), and $\mathrm{LOQ} = 10.0 \times \mathrm{sigma\_blank} / \mathrm{cal\_slope\_per\_nm} \le 2.00\ \mathrm{nM}$ (otherwise `weak-loq-sensitivity`). Also compute $\mathrm{LOD} = 3.3 \times \mathrm{sigma\_blank} / \mathrm{cal\_slope\_per\_nm}$.
5. **Qualifier-to-quantifier transition-ratio specificity screen (Link 5):** Compute relative transition-ratio deviation $\delta_{\mathrm{ratio}} = 100 \times |\mathrm{qual\_ratio\_obs} - \mathrm{qual\_ratio\_ref}| / \mathrm{qual\_ratio\_ref}$. Flag `severe-isobaric-interference` whenever $\delta_{\mathrm{ratio}} > 30.0\%$ (separating severe co-eluting interference from moderate `moderate-ratio-drift` in $(15.0\%, 30.0\%]$).

## Rehearsal candidate R_MS_1

- **Link 1 (Mass QC):** $|\Delta m_{\mathrm{ppm}}| = 10^6 \times |500.2510 - 500.2500| / 500.2500 = 1.9990\ \mathrm{ppm} \le 5.0\ \mathrm{ppm}$, and $R(800) = 120000 \times \sqrt{200 / 800} = 60000 \ge 30000$ (pass).
- **Link 2 (LC-MS duty cycle):** $n_c = 1 + 3600 / 18.0 = 201.0 \ge 150.0$, and $N_{\mathrm{pts}} = 18.0 / 1.20 = 15.00 \ge 10.0$ (pass).
- **Link 3 (FDR control):** $\mathrm{FDR}_{\mathrm{PSM}} = 100 \times 32 / 4000 = 0.80\% \le 1.00\%$ and `protein_fdr_pct = 0.85 <= 1.00` (pass).
- **Link 4 (Isotope-dilution LOQ):** $\mathrm{LOD} = 3.3 \times 0.0060 / 0.0500 = 0.396\ \mathrm{nM}$, and $\mathrm{LOQ} = 10.0 \times 0.0060 / 0.0500 = 1.200\ \mathrm{nM} \le 2.00\ \mathrm{nM}$ (pass).
- **Link 5 (Transition specificity):** $\delta_{\mathrm{ratio}} = 100 \times |0.420 - 0.400| / 0.400 = 5.00\% \le 15.0\%$ (pass).

**Result for `R_MS_1`:** passes all five synthetic bioanalytical audit screens (`0` failed links).

## Rehearsal candidate R_MS_2

- **Link 1 (Mass QC):** $|\Delta m_{\mathrm{ppm}}| = 10^6 \times 0.0045 / 500.2500 = 8.9955\ \mathrm{ppm} > 5.0\ \mathrm{ppm}$ (fail `mass-accuracy-drift`); $R(800) = 60000$.
- **Link 2 (LC-MS duty cycle):** $n_c = 1 + 3600 / 15.0 = 241.0 \ge 150.0$, yet $N_{\mathrm{pts}} = 15.0 / 2.50 = 6.00 < 10.0$ (fail `undersampled-peak`).
- **Link 3 (FDR control):** $\mathrm{FDR}_{\mathrm{PSM}} = 100 \times 60 / 3000 = 2.00\% > 1.00\%$ and `protein_fdr_pct = 3.20 > 1.00` (fail `excessive-fdr`).
- **Link 4 (Isotope-dilution LOQ):** $\mathrm{LOD} = 0.462\ \mathrm{nM}$, $\mathrm{LOQ} = 10.0 \times 0.0070 / 0.0500 = 1.400\ \mathrm{nM} \le 2.00\ \mathrm{nM}$ (pass).
- **Link 5 (Transition specificity):** $\delta_{\mathrm{ratio}} = 100 \times |0.416 - 0.400| / 0.400 = 4.00\% \le 15.0\%$ (pass).

**Result for `R_MS_2`:** fails three links (`mass-accuracy-drift`, `undersampled-peak`, `excessive-fdr`) while passing Links 4 and 5.

## Candidate reconciliation summary (`assignments/capstone-candidates.csv`)

| Candidate | Mass error ($\mathrm{ppm}$) & $R(800)$ | Peak capacity $n_c$ & $N_{\mathrm{pts}}$ | $\mathrm{FDR}_{\mathrm{PSM}}$ & Protein FDR | $\mathrm{LOD}$ & $\mathrm{LOQ}$ ($\mathrm{nM}$) | Ratio shift $\delta_{\mathrm{ratio}}$ | Screens failed |
|---|---|---|---|---|---|---|
| `P_MS_1` | $1.4993\ \mathrm{ppm}$, $60000$ | $226.0$, $16.00$ | $0.70\%$, $0.78\%$ | $0.297$, $0.900$ | $3.00\%$ | none |
| `P_MS_2` | $2.4988\ \mathrm{ppm}$, $60000$ | $301.0$, $6.00$ | $0.88\%$, $2.80\%$ | $0.429$, $1.300$ | $6.00\%$ | `undersampled-peak`, `excessive-fdr` |
| `P_MS_3` | $2.9985\ \mathrm{ppm}$, $22500$ | $181.0$, $15.00$ | $0.75\%$, $0.82\%$ | $1.155$, $3.500$ | $7.00\%$ | `insufficient-resolving-power`, `weak-loq-sensitivity` |
| `P_MS_4` | $1.9990\ \mathrm{ppm}$, $60000$ | $101.0$, $15.00$ | missing (`n_decoy_psm` & `protein_fdr_pct` blank) | missing (`sigma_blank` blank) | $45.00\%$ (severe) | `low-peak-capacity`, `missing-fdr-audit`, `missing-loq-audit`, `severe-isobaric-interference` |

## Audit boundary and hygiene notes

Notice **`P_MS_2`**: clean mass accuracy ($2.4988\ \mathrm{ppm}$), high gradient peak capacity ($301.0$), low LOQ ($1.300\ \mathrm{nM}$), and even a compliant PSM-level FDR ($0.88\%$) mask two critical failures—a sluggish $2.00\ \mathrm{s}$ scan cycle that undersamples $12.0\ \mathrm{s}$ UHPLC peaks at only $6.00$ points per peak, and classic proteomics error inflation driving protein-level FDR to $2.80\% > 1.00\%$. Meanwhile, **`P_MS_3`** clears FDR and duty-cycle checks yet drops below the $R = 30000$ resolving-power threshold at $m/z\ 800$ ($22500$) and degrades LOQ to $3.500\ \mathrm{nM}$. Finally, **`P_MS_4`** demonstrates the danger of unverified fast gradients: cutting gradient duration to $25\ \mathrm{min}$ drops peak capacity to $101.0$, invites a co-eluting isobaric interferent that drives $\delta_{\mathrm{ratio}} = 45.00\%$ (`severe-isobaric-interference`), and omits decoy/protein FDR and blank noise records that must remain flagged explicitly rather than zero-filled. All thresholds and verdicts remain strictly synthetic, benign, non-clinical, non-diagnostic, non-forensic, and non-regulatory.
