# Virtual Lab: Synthetic Transcriptional / CRISPRi Perturbation and qPCR / RNA-seq Reconciliation

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every locus, mismatch energy, $C_q$ shift, qPCR efficiency, and TPM value in [transcription-perturbation-traces.csv](/api/v1/courses/molecular-biology/resources/labs/transcription-perturbation-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here is an experimental measurement, wet-lab assay protocol, or clinical claim.

## 1. Experimental Question and Learning Objectives

Quantitative molecular perturbation studies routinely combine mechanistic thermodynamic predictions (CRISPRi dCas9 R-loop occupancy under guide mismatches) with downstream transcriptional readouts (efficiency-corrected qPCR and RNA-seq TPM ratios). When synthetic records `MB01` through `MB06` exhibit discordant fold-changes, missing sequencing channels, or shared perturbation batches, how do we reconcile the measurements without fabricating data or overclaiming statistical independence?

By completing this virtual lab, you will:
1. Compute mismatch-penalized dCas9 dissociation constants $K_d(m)$ and predicted fractional transcriptional output $f_{\text{tx}}$ across synthetic CRISPRi perturbation records.
2. Recompute efficiency-corrected Pfaffl qPCR fold-changes and contrast them against naive $2^{-\Delta\Delta C_q}$ estimates to diagnose low-efficiency amplicon artifacts.
3. Reconcile RNA-seq TPM ratios while preserving unrecorded blanks (`MB05`) and flagging correlated batch rows (`MB01`, `MB02`) that do not represent independent biological replicates.

## 2. Dataset and Data Dictionary

Download [transcription-perturbation-traces.csv](/api/v1/courses/molecular-biology/resources/labs/transcription-perturbation-traces.csv) and work on a preserved copy. Confirm there are **6** unique rows (`MB01` through `MB06`) and **16** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_locus` | string | Synthetic record and locus identifiers (`Fictional-Locus-A1..F6`) |
| `data_status` | string | Must remain `synthetic-original` |
| `replicate_group` | string | Perturbation batch tag (`G1-batch-A` shared by `MB01` and `MB02`) |
| `crispri_mismatch_count`, `ddg_mismatch_kcal_mol` | integer, $\text{kcal/mol}$ | Number of guide–DNA mismatches $m$ and cumulative R-loop penalty $\Delta\Delta G_{\text{mm}}$ |
| `rt_kcal_mol` | $\text{kcal/mol}$ | Stipulated thermal energy ($0.616\text{ kcal/mol}$ at $310\text{ K}$) |
| `kd0_nm`, `dcas9_conc_nm` | $\text{nM}$, $\text{nM}$ | On-target dCas9 dissociation constant $K_{d,0}$ and effective nuclear concentration $C$ |
| `qpcr_eff_target`, `dcq_target` | fraction, cycles | Target amplicon PCR efficiency $E_{\text{target}}$ and $\Delta C_{q,\text{target}} = C_{q,\text{pert}} - C_{q,\text{ctrl}}$ |
| `qpcr_eff_ref`, `dcq_ref` | fraction, cycles | Reference amplicon PCR efficiency $E_{\text{ref}}$ and $\Delta C_{q,\text{ref}}$ |
| `rnaseq_tpm_ctrl`, `rnaseq_tpm_pert` | $\text{TPM}$ | Control and perturbed RNA-seq TPM (blank in `MB05` means unrecorded) |
| `evidence_status` | string | `complete`, `correlated-batch-pair`, `qpcr-low-efficiency-mismatch`, or `rnaseq-channel-unrecorded` |

## 3. Governing Equations

1. **CRISPRi mismatch dissociation and predicted residual transcription:**
   $$K_d(m) = K_{d,0} \exp\!\left(\frac{\Delta\Delta G_{\text{mm}}}{RT}\right) \quad [\text{nM}], \qquad f_{\text{tx}} = \frac{1}{1 + C / K_d(m)}.$$
2. **Efficiency-corrected Pfaffl qPCR fold-change vs. naive Livak estimate:**
   $$\text{FC}_{\text{Pfaffl}} = \frac{(1 + E_{\text{target}})^{-\Delta C_{q,\text{target}}}}{(1 + E_{\text{ref}})^{-\Delta C_{q,\text{ref}}}}, \qquad \text{FC}_{\text{naive}} = 2^{-(\Delta C_{q,\text{target}} - \Delta C_{q,\text{ref}})}.$$
3. **RNA-seq TPM ratio (only when `rnaseq_tpm_pert` is recorded):**
   $$\text{FC}_{\text{RNAseq}} = \frac{\text{TPM}_{\text{pert}}}{\text{TPM}_{\text{ctrl}}}.$$

## 4. Worked Reconciliation of Record `MB01`

For `MB01` (`Fictional-Locus-A1`, zero mismatches, $\Delta\Delta G_{\text{mm}} = 0.00\text{ kcal/mol}$):
- **CRISPRi prediction:** $K_d(0) = 0.500\text{ nM}$, so $f_{\text{tx}} = \frac{1}{1 + 20.0 / 0.500} = \frac{1}{41} = 0.02439$ ($2.44\%$ residual expression).
- **Pfaffl qPCR fold-change:** With $E_{\text{target}} = 0.98$, $\Delta C_{q,\text{target}} = 5.32$, and $\Delta C_{q,\text{ref}} = 0.00$, $\text{FC}_{\text{Pfaffl}} = (1.98)^{-5.32} / 1 = 0.02639$.
- **RNA-seq TPM ratio:** $\text{FC}_{\text{RNAseq}} = 10.0 / 400.0 = 0.02500$. All three channels agree within $\sim 8\%$.

## 5. Analysis Sequence and Self-Check

1. Recompute $K_d(m)$ and $f_{\text{tx}}$ for all six rows (`MB01`–`MB06`).
2. Recompute both $\text{FC}_{\text{Pfaffl}}$ and $\text{FC}_{\text{naive}}$ across all rows. Diagnose `MB04`: because $E_{\text{target}} = 0.68$ rather than $1.00$, naive $2^{-7.00} = 0.00781$ underestimates residual expression by $3.39\times$, whereas $\text{FC}_{\text{Pfaffl}} = 1.68^{-7.00} = 0.02652$ reconciles cleanly with RNA-seq ($13.0 / 500.0 = 0.0260$) and CRISPRi prediction ($0.02439$).
3. Recompute $\text{FC}_{\text{RNAseq}}$ for `MB01`–`MB04` and `MB06`, leaving `MB05` explicitly unrecorded (`rnaseq-channel-unrecorded`) rather than substituting zero.
4. Note why `MB01` and `MB02` (`replicate_group = G1-batch-A`) are **correlated batch rows**, yielding at most $5$ distinct batch groups across the $6$ table rows rather than $6$ independent replicates.
5. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic transcriptional and CRISPRi perturbation reconciliation`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs ignoring RNA-seq TPM compositionality shifts, variable reference-gene expression, and chromatin state heterogeneity. This lab supplies no wet-lab CRISPR transfection recipe, primer-design software instructions, or clinical interpretation. Original text and dataset: CC BY 4.0, AI-assisted synthetic authoring.
