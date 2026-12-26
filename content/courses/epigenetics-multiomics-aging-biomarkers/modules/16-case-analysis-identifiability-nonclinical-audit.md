# Case Analysis: Surrogate Clock Identifiability, Batch/Composition Confounding & Non-Clinical Scope Audit

## Learning aims

Quantitative models fail most dangerously not when arithmetic breaks, but when two incompatible biological explanations generate the **exact same observed data** (structural non-identifiability) or when observational correlation is mistaken for causal surrogate validity. Across epigenetics and aging-biomarker research, three recurring confounding pathologies repeatedly mislead uncritical analyses: (1) single-locus bulk methylation readouts cannot distinguish genuine cell-intrinsic epigenetic remodeling from pure immune-composition shifts; (2) unbalanced experimental plate assignments conflate technical batch offsets with biological age or treatment groups—a collinearity that post-hoc batch-correction algorithms such as ComBat cannot rescue; and (3) observational mortality correlation of an epigenetic clock fails to satisfy the **Prentice surrogate-endpoint criterion**, meaning an intervention can lower a clock score substantially while leaving true mortality hazard untouched. In this capstone case analysis we formalize Jacobian rank deficiency for confounded bulk readouts, compute orthogonal lineage-probe discrimination signal-to-noise ratios ($\mathrm{SNR}$), quantify plate-confounding inflation factors, compute misleading naive hazard ratios under surrogate breakdown, and enforce strict non-clinical, non-diagnostic governance boundaries.

## Three structural identifiability failures in quantitative epigenomics

### Pathology 1: Rank-1 Jacobian degeneracy between cell-intrinsic drift and composition shift

Recall from Module 8 that bulk methylation at a target clock CpG is $\beta_{\mathrm{bulk}} = f_{\mathrm{imm}}\,\beta_{\mathrm{imm}} + (1 - f_{\mathrm{imm}})\,\beta_{\mathrm{epi}}$. Differentiating with respect to a uniform intrinsic shift $\Delta\beta_{\mathrm{int}}$ and an immune fraction shift $\Delta f_{\mathrm{imm}}$ yields a $1 \times 2$ Jacobian row:

$$\begin{aligned}
\Delta\beta_{\mathrm{bulk}} &= \begin{pmatrix} 1 & \beta_{\mathrm{imm}} - \beta_{\mathrm{epi}} \end{pmatrix} \begin{pmatrix} \Delta\beta_{\mathrm{int}} \\ \Delta f_{\mathrm{imm}} \end{pmatrix}.
\end{aligned}$$

Because one scalar equation cannot uniquely determine two unknowns ($\mathrm{rank}(J) = 1 < 2$), the Jacobian carries a non-trivial **null space** spanned by $\big(-(\beta_{\mathrm{imm}} - \beta_{\mathrm{epi}}),\;1\big)^\top$: increasing immune fraction while lowering intrinsic methylation along this null direction produces **zero** net change in $\beta_{\mathrm{bulk}}$, and conversely pure intrinsic drift (Model M1) and pure composition shift (Model M2) generate the *exact same* observed bulk jump!

Adding more biological replicates of the *same* confounded CpG reduces sampling noise yet leaves $\mathrm{rank}(J) = 1$ permanently! Lifting rank to $2$ requires an **orthogonal lineage-specific probe**—a sorted-cell-validated marker CpG whose intrinsic methylation stays invariant ($\Delta\beta_{\mathrm{orth}} = 0$ under M1) while responding strongly to composition ($\Delta\beta_{\mathrm{orth}} = \Delta f_{\mathrm{imm}}\,\Delta_{\mathrm{marker}}$ under M2).

### Pathology 2: Unbalanced plate assignment and post-hoc batch-correction impossibility

Suppose a cohort compares aged versus young biospecimens across two array plates (Plate A reference offset $0$, Plate B additive technical bias $\delta_B$). Letting $p_{B,\mathrm{old}}$ and $p_{B,\mathrm{young}}$ denote the fractions of aged and young samples placed on Plate B and $\Delta p_B = p_{B,\mathrm{old}} - p_{B,\mathrm{young}}$ denote plate imbalance, the naive unadjusted mean difference between aged and young cohorts absorbs plate bias linearly:

$$\begin{aligned}
\Delta_{\mathrm{obs}} &= \Delta_{\mathrm{bio}} + \Delta p_B\,\delta_B, \qquad F_{\mathrm{inflate}} = \frac{\Delta_{\mathrm{obs}}}{\Delta_{\mathrm{bio}}}.
\end{aligned}$$

In the extreme limit of **complete confounding** ($p_{B,\mathrm{old}} = 1$, $p_{B,\mathrm{young}} = 0 \implies \Delta p_B = 1$), the plate indicator column and age-group indicator column are $100\%$ collinear! No post-hoc empirical-Bayes batch-correction tool (ComBat, limma `removeBatchEffect`, or Harmony) can mathematically separate $\Delta_{\mathrm{bio}}$ from $\delta_B$: subtracting plate means erases the entire biological signal along with the batch effect. Prevention requires **randomized, age- and condition-stratified plate layout** *before* assays are run, paired with shared cross-plate technical bridge replicates!

### Pathology 3: Surrogate-endpoint failure (Prentice criterion breakdown)

A biomarker $S$ qualifies as a valid causal surrogate endpoint for a hard demographic outcome $T$ (survival) only if it satisfies the **Prentice criterion**: the net effect of any perturbation on $T$ must be captured through its effect on $S$, and conversely shifts in $S$ must reliably predict shifts in $T$. Epigenetic clocks trained on observational cohorts routinely select CpGs correlated with chronic inflammation, smoking history, or immune-cell ratios alongside intrinsic aging. Consequently, an experimental perturbation that suppresses peripheral inflammation or shifts leukocyte composition can lower an unadjusted clock by $\Delta E < 0$ years—leading a naive Gompertz translation $\mathrm{HR}_{\mathrm{pred}} = \exp(\alpha\,\Delta E) < 1$ to forecast dramatic survival gains—even while true intrinsic mortality hazard remains completely unchanged ($\mathrm{HR}_{\mathrm{true}} = 1.00$)!

## Derivation: Orthogonal-probe SNR, batch inflation fold, and naive surrogate HR

### 1. Orthogonal lineage-marker model-discrimination $\mathrm{SNR}$

Given two models M1 (pure intrinsic shift, $\Delta\beta_{\mathrm{orth,M1}} = 0$) and M2 (pure composition shift, $\Delta\beta_{\mathrm{orth,M2}} = \Delta f_{\mathrm{imm}}\,\Delta_{\mathrm{marker}}$) that are indistinguishable on the target clock CpG ($\mathrm{SNR}_{\mathrm{target}} = 0$), measuring the orthogonal lineage marker with assay noise standard deviation $\sigma_{\mathrm{assay}}$ yields discrimination signal-to-noise ratio:

$$\begin{aligned}
\mathrm{SNR}_{\mathrm{orth}} &= \frac{\big|\Delta\beta_{\mathrm{orth,M2}} - \Delta\beta_{\mathrm{orth,M1}}\big|}{\sigma_{\mathrm{assay}}}.
\end{aligned}$$

Requiring $\mathrm{SNR}_{\mathrm{orth}} \ge 5.0$ guarantees decisive separation of competing mechanisms—while remembering that rejecting M2 relative to M1 still establishes *relative discrimination within the tested model class*, never literal proof that no third unmodeled confounder exists!

### 2. Plate-imbalance confounding inflation fold

From true biological shift $\Delta_{\mathrm{bio}} \neq 0$, plate offset $\delta_B$, and plate-B assignment imbalance $\Delta p_B = p_{B,\mathrm{old}} - p_{B,\mathrm{young}}$:

$$\begin{aligned}
\Delta_{\mathrm{obs}} &= \Delta_{\mathrm{bio}} + \Delta p_B\,\delta_B, \\
F_{\mathrm{inflate}} &= \frac{\Delta_{\mathrm{obs}}}{\Delta_{\mathrm{bio}}} = 1 + \frac{\Delta p_B\,\delta_B}{\Delta_{\mathrm{bio}}}.
\end{aligned}$$

### 3. Misleading naive surrogate hazard projection

Translating an unvalidated surrogate clock shift $\Delta E$ (years) through a cohort Gompertz exponential slope $\alpha$ ($\mathrm{yr}^{-1}$) produces the naive projected hazard ratio:

$$\begin{aligned}
\mathrm{HR}_{\mathrm{naive}} &= \exp(\alpha\,\Delta E).
\end{aligned}$$

Whenever $\Delta E$ arises from non-causal inflammatory or compositional pathways, $\mathrm{HR}_{\mathrm{naive}}$ represents an invalid extrapolation rather than demonstrated longevity benefit.

## Fully worked example

Audit the three confounded observations presented in the Case Studio prompt (`rubrics/case-studio.json`, `epigenetics-multiomics-aging-biomarkers:case`):

1. **Breaking cell-intrinsic (M1) versus composition-shift (M2) degeneracy:**
   On the target clock CpG ($\beta_{\mathrm{imm}} - \beta_{\mathrm{epi}} = 0.60$), Model M1 ($\Delta\beta_{\mathrm{int}} = +0.12$, $\Delta f_{\mathrm{imm}} = 0$) and Model M2 ($\Delta\beta_{\mathrm{int}} = 0$, $\Delta f_{\mathrm{imm}} = +0.20$) both predict identical $\Delta\beta_{\mathrm{bulk}} = +0.120$ (zero discrimination!). Adding an orthogonal lineage-specific marker with $\Delta_{\mathrm{marker}} = 0.80$ predicts $\Delta\beta_{\mathrm{orth,M1}} = 0.000$ versus $\Delta\beta_{\mathrm{orth,M2}} = 0.20 \times 0.80 = +0.160$.
   - At assay noise $\sigma_{\mathrm{assay}} = 0.020$ (`base`):

$$\begin{aligned}
\mathrm{SNR}_{\mathrm{orth}} &= \frac{0.160}{0.020} = 8.00.
\end{aligned}$$

   - Under noisier shallow-coverage assay precision $\sigma_{\mathrm{assay}} = 0.032$ (`q-02`), $\mathrm{SNR}_{\mathrm{orth}} = 0.160 / 0.032 = 5.00$, still clearing decisive model discrimination!

2. **Quantifying unbalanced plate-assignment confounding inflation:**
   Suppose $80\%$ of aged samples ($p_{B,\mathrm{old}} = 0.80$) and $20\%$ of young samples ($p_{B,\mathrm{young}} = 0.20$) are processed on Plate B ($\Delta p_B = 0.60$), which carries an additive batch offset $\delta_B = +0.060$, while the true biological difference is $\Delta_{\mathrm{bio}} = +0.024$:

$$\begin{aligned}
\Delta_{\mathrm{obs}} &= 0.024 + (0.80 - 0.20)(0.060) = 0.024 + 0.036 = 0.060, \\
F_{\mathrm{inflate}} &= \frac{0.060}{0.024} = 2.50\ \text{fold inflation}.
\end{aligned}$$

   Over $60\%$ of the apparent observed effect ($0.036 / 0.060$) is pure plate bias! Only balanced stratified randomization ($\Delta p_B = 0$) eliminates this bias cleanly at the source.

3. **Diagnosing Prentice surrogate-endpoint breakdown:**
   A synthetic perturbation shifts an unadjusted inflammatory epigenetic clock by $\Delta E = -4.0\ \text{years}$ under cohort Gompertz slope $\alpha = 0.080\ \mathrm{yr}^{-1}$. A naive analyst projecting survival hazard computes:

$$\begin{aligned}
\mathrm{HR}_{\mathrm{naive}} &= \exp\!\big(0.080 \times (-4.0)\big) = \exp(-0.320) = 0.7261\ \text{fold}\quad (\text{a phantom } 27.4\%\ \text{hazard drop!}).
\end{aligned}$$

   Because true mortality hazard remains $\mathrm{HR}_{\mathrm{true}} = 1.00$ when the perturbation alters only non-causal leukocyte proportions, claiming lifespan extension from $\Delta E = -4.0\ \text{yr}$ commits a classic surrogate-endpoint fallacy.

## Regimes, model breakdown and non-clinical scope governance

Even after lifting Jacobian rank with orthogonal lineage markers, balancing plates, and verifying high technical ICC, disciplined epigenomic auditing obeys three immutable epistemic and safety rules:
1. **Report model-consistent parameter envelopes, not false certainty:** Rejecting M2 in favor of M1 on an orthogonal lineage probe confirms that pure immune composition alone cannot explain the data; it does not prove an unmodeled third mechanism (such as stromal infiltration, copy-number shift, or batch drift) is absent.
2. **Require hard-outcome validation before surrogate claims:** No observational correlation between a methylation clock and demographic mortality authorizes declaring an unvalidated clock shift to be a causal longevity or anti-aging effect.
3. **Enforce strict non-clinical, non-diagnostic, and zero-wet-lab boundaries:** This entire course package (`epigenetics-multiomics-aging-biomarkers`, version 0.2.0) is an unreviewed, formative-only, personal hobby and learning open-source STEM project developed with substantial AI assistance. It confers no university credit or professional certification, provides strictly benign synthetic computational teaching abstractions rather than patient data, clinical diagnostics, human dosing guidance, or therapeutic longevity claims, and contains zero actionable wet-lab, chemical, or reprogramming protocols.
