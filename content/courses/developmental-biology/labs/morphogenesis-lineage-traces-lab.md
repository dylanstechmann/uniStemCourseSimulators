# Virtual Lab: Synthetic Morphogen Gradients, Clock-and-Wavefront Somite Traces, and Clonal Barcodes

**Activity type:** synthetic-data quantitative reconciliation with public, ungraded formative checks.
**Course package:** Developmental Biology (partial version 0.1.0; unreviewed and formative-only).
**Data status:** every embryo identifier, morphogen gradient parameter, somite clock/wavefront trace, and clonal barcode count in [morphogenesis-lineage-traces.csv](/api/v1/courses/developmental-biology/resources/labs/morphogenesis-lineage-traces.csv) is original synthetic teaching data (`data_status = synthetic-original`). Nothing here represents a real experimental measurement, clinical diagnostic assay, or wet-lab embryo-manipulation protocol.

## 1. Investigation Question and Learning Objectives

Quantitative developmental assays frequently combine spatial morphogen threshold measurements ($x_\theta$), somite segmentation lengths ($S$), and retrospective clonal barcode statistics ($P_{\text{coll}}$). When synthetic traces `DB01` through `DB06` are logged across two correlated parameter sweeps (`morphogen-sweep` and `somite-sweep`), how do we reconcile predicted mechanistic equations against recorded traces while preserving missing measurements and avoiding false statistical independence?

By completing this virtual lab, you will:
1. Recompute SDD morphogen decay length $\lambda = \sqrt{D/k}$ and French-flag boundary coordinates $x_{\theta,\text{pred}} = \lambda \ln(C_0/\theta)$ across synthetic trace records `DB01`–`DB06`.
2. Verify clock-and-wavefront consistency $S_{\text{pred}} = v_{\text{wf}} T_{\text{clk}}$ against recorded somite lengths, flagging `DB04` (`wavefront-somite-mismatch`).
3. Compute founder barcode collision risk $P_{\text{coll}} = 1 - \exp(-k_c(k_c-1)/(2M))$ while preserving the blank unrecorded `DB05` boundary channel and correlated sweep provenance.

## 2. Dataset and Data Dictionary

Download [morphogenesis-lineage-traces.csv](/api/v1/courses/developmental-biology/resources/labs/morphogenesis-lineage-traces.csv) and work on a preserved copy. Confirm **6** rows (`DB01` through `DB06`) and **15** columns:

| Column | Units / Format | Meaning and Bounded Use |
| --- | --- | --- |
| `record_id`, `fictional_embryo` | string | Synthetic trace and embryo identifiers (`SynthEmbryo-A1..B3`) |
| `data_status`, `run_family` | string | `synthetic-original`; `morphogen-sweep` (`DB01..DB03`) and `somite-sweep` (`DB04..DB06`) are correlated sweeps, not independent replicates |
| `diffusivity_um2_s`, `decay_rate_per_s` | $\mu\text{m}^2/\text{s}$, $\text{s}^{-1}$ | Effective morphogen diffusivity $D$ and clearance rate $k$ |
| `source_conc_nm`, `threshold_conc_nm` | $\text{nM}$, $\text{nM}$ | Source amplitude $C_0$ and French-flag fate threshold $\theta$ |
| `measured_boundary_um` | $\mu\text{m}$ | Recorded boundary $x_\theta$; blank in `DB05` means unrecorded (never zero!) |
| `wavefront_speed_um_min`, `clock_period_min` | $\mu\text{m}/\text{min}$, $\text{min}$ | Determination-front velocity $v_{\text{wf}}$ and segmentation clock period $T_{\text{clk}}$ |
| `measured_somite_um` | $\mu\text{m}$ | Recorded somite AP length $S_{\text{meas}}$ |
| `clones_k`, `barcode_diversity_m` | count, count | Labeled founder clone count $k_c$ and library barcode diversity $M$ |
| `evidence_status` | string | `complete`, `wavefront-somite-mismatch`, or `threshold-channel-unrecorded` |

## 3. Governing Equations

1. **SDD morphogen decay length and French-flag boundary:**
   $$\lambda = \sqrt{\frac{D}{k}} \quad [\mu\text{m}], \qquad x_{\theta,\text{pred}} = \lambda\,\ln\!\left(\frac{C_0}{\theta}\right) \quad [\mu\text{m}].$$
2. **Clock-and-wavefront somite length:**
   $$S_{\text{pred}} = v_{\text{wf}}\,T_{\text{clk}} \quad [\mu\text{m}].$$
3. **Birthday-paradox clonal barcode collision probability:**
   $$P_{\text{coll}} = 1 - \exp\!\left(-\frac{k_c(k_c - 1)}{2 M}\right).$$

## 4. Worked Reconciliation of Record `DB01`

For `DB01` (`SynthEmbryo-A1`, part of `morphogen-sweep`):
- **Morphogen gradient:** $\lambda = \sqrt{\frac{16.0}{0.0040}} = \sqrt{4000} = 63.2456\ \mu\text{m}$, and:
  $$x_{\theta,\text{pred}} = 63.2456\,\ln\!\left(\frac{80.0}{10.0}\right) = 63.2456\,\ln(8) = 131.515\ \mu\text{m},$$
  matching the recorded `measured_boundary_um` ($131.515\ \mu\text{m}$).
- **Somite segmentation:** $S_{\text{pred}} = 2.40 \times 90.0 = 216.0\ \mu\text{m}$, matching `measured_somite_um` ($216.0\ \mu\text{m}$).
- **Barcode collision risk:** With $k_c = 40$ clones and $M = 100{,}000$ barcodes:
  $$P_{\text{coll}} = 1 - \exp\!\left(-\frac{40 \times 39}{200{,}000}\right) = 1 - e^{-0.00780} = 0.007770 \quad (0.777\%).$$

## 5. Analysis Sequence and Self-Check

1. Recompute $\lambda$, $x_{\theta,\text{pred}}$, $S_{\text{pred}}$, and $P_{\text{coll}}$ across all six rows (`DB01`–`DB06`). Explain why `DB04` is flagged `wavefront-somite-mismatch`: $S_{\text{pred}} = 2.50 \times 80.0 = 200.0\ \mu\text{m}$, whereas `measured_somite_um` is $275.0\ \mu\text{m}$ ($+75.0\ \mu\text{m}$ larger, reflecting an unmodeled cell-cycle elongation or anterior-tailbud wavefront acceleration).
2. Recompute $x_{\theta,\text{pred}} = 113.321\ \mu\text{m}$ for `DB05`, yet leave `measured_boundary_um` explicitly flagged as **unrecorded** rather than imputing zero (which would falsely place the boundary at the morphogen source!).
3. Note that `DB01`–`DB03` share identical somite and clonal parameters while `DB04`–`DB06` share identical morphogen parameters; neither sweep can be pooled as six independent embryo replicates.
4. Complete the public formative checks in **Practice gradebook** (`Virtual lab: synthetic morphogen gradients, somite traces, and clonal barcodes`).

## 6. Limits and Provenance

All traces are synthetic mathematical outputs with zero imaging noise, embryo-to-embryo shape variability, or clinical applicability. This lab provides no microscopy protocol, embryo-culture recipe, or diagnostic cutoff. Original text and CSV: CC BY 4.0, AI-assisted synthetic authoring.
