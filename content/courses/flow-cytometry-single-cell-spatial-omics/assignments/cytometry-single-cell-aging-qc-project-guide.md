# Integrative Single-Cell & Cytometry QC Audit (Synthetic Aging Tissue Perturbation Dataset)

## Learning aims

Real aging-biology and immunology experiments rarely rely on one isolated assay: investigators enzymatically dissociate young and aged tissues, enrich viable immune or progenitor subsets via FACS (Modules 1–7), encapsulate recovered singlets into barcoded microfluidic droplets (Modules 8–9), normalize and cluster transcriptomes (Modules 10–11), test perturbation responses via donor-level pseudobulk DE (Module 12), and cross-check spatial localization (Module 15). Across this coupled multi-stage pipeline, **technical quality-control (QC) defects propagate and compound multiplicatively**: harsher enzymatic dissociation of fibrotic aged extracellular matrix ruptures fragile cells, releasing cytoplasmic mRNA into **ambient RNA soup**, elevating **mitochondrial read fractions** in stressed survivors, lowering **FACS singlet viability**, and creating **batch-confounded apparent "aging inflammation" signatures** that disappear once technical confounders are properly audited!

This capstone module synthesizes the entire course into one quantitative end-to-end QC audit centered on the synthetic multi-cohort dataset `labs/aging-tissue-scrna-qc-synthetic.csv` (12 synthetic donor profiles across `young_cohort`, `aged_vehicle`, and `aged_perturbed`, every row tagged `synthetic-original`): modeling ambient RNA soup contamination counts, multiplicative sequential QC retention and end-to-end cell-yield budgeting from FACS input to final post-QC singlets, mitochondrial percentage-point excess diagnostics, cohort summary CSV reconciliation, and strict enforcement of non-clinical computational scope boundaries.

Every donor QC table, mitochondrial percentage, ambient soup rate, and retention budget in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical geriatric or pathology diagnostics, zero therapeutic longevity or anti-aging intervention claims, zero human clinical trial protocols, and zero CLIA, CAP, FDA, IRB, or academic credentialing claims.

## How dissociation stress, ambient RNA soup, and survivor bias corrupt aging-tissue atlases

Solid aged organs (fibrotic liver, skeletal muscle, lung, brain, or bone marrow stroma) contain dense crosslinked collagen that resists gentle enzymatic digestion. When an experimental protocol digests aged tissue longer or warmer than young control tissue to harvest enough cells, three tightly coupled technical artifacts enter simultaneously:

1. **Cytoplasmic leakage and mitochondrial RNA enrichment:** When a plasma membrane ruptures partially during dissociation or high-pressure FACS sorting, small cytoplasmic mRNAs diffuse out into the suspension buffer while membrane-enclosed **mitochondria** remain trapped inside the porous cell ghost! Consequently, the ratio of mitochondrial-encoded reads (`MT-*` / `mt-*`) to total UMIs (`mito_pct`) shoots upward while total UMI complexity (`median_umi`) drops sharply!
2. **Ambient RNA "soup" contamination of every healthy droplet:** All those leaked cytoplasmic transcripts—dominated by abundant cell-type markers, hemoglobin, immunoglobulins, and dissociation-induced stress cytokines—dissolve into the aqueous cell suspension and get passively co-encapsulated inside **every single droplet**, including both empty droplets and healthy intact cells!
3. **Differential survivor bias:** Fragile cell lineages (such as aged adipocytes, hepatocytes, neurons, or activated neutrophils) lyse disproportionately during dissociation and sorting, shifting observed cell-type proportions dramatically relative to intact tissue (detectable only when cross-checked against single-nucleus snRNA-seq or spatial transcriptomics from Module 15!).

## Derivation: Ambient soup count bias, sequential QC retention & end-to-end pipeline yield

### 1. Ambient RNA soup contamination counts inside intact droplets

Suppose empty droplets (droplets with $k = 0$ cells) reveal that abundant leaked marker gene $G$ represents fraction $c_{\mathrm{amb}}$ of all ambient free-floating RNA molecules in the suspension buffer. If an intact cell of a completely *different* lineage (true endogenous expression of $G$ equal to $0$) captures $L_{\mathrm{tot}}$ total UMIs inside its droplet, of which contamination fraction $\rho_{\mathrm{amb}}$ derives from co-encapsulated ambient soup, the expected **spurious ambient UMI count** of gene $G$ falsely assigned to that cell is:

$$
E[X_{G,\mathrm{amb}}] = L_{\mathrm{tot}}\,\rho_{\mathrm{amb}}\,c_{\mathrm{amb}}.
$$

Crucially, if aged tissue undergoes harsher dissociation that doubles $\rho_{\mathrm{amb}}$ from $12\%$ to $25\%$ while $L_{\mathrm{tot}}$ and $c_{\mathrm{amb}}$ stay similar, **every single intact cell type in the aged sample appears to "upregulate" leaked cytokine or macrophage transcripts twofold**—purely from ambient soup unless explicit soup-decontamination estimators (SoupX / CellBender / DecontX calibrated directly against empty-droplet background profiles) subtract ambient contributions prior to pseudobulk differential expression!

### 2. Sequential post-sequencing QC retention and coupled end-to-end workflow yield

After demultiplexing $N_{\mathrm{raw}}$ cell-called barcodes, sequential QC filters remove fraction $f_{\mathrm{mito}}$ exceeding the mitochondrial-fraction threshold and fraction $f_{\mathrm{dbl}}$ of the remaining barcodes flagged as computational doublets. Under conditional sequential filtering, overall post-QC cell retention fraction equals:

$$
R_{\mathrm{QC}} = \left(1 - f_{\mathrm{mito}}\right)\left(1 - f_{\mathrm{dbl}}\right).
$$

Stepping back across the full physical-to-computational chain—from $N_{\mathrm{in}}$ viable target cells entering FACS at purity-mode yield $Y_{\mathrm{FACS}}$ (Module 6), through post-sort centrifugation pelleting recovery $\eta_{\mathrm{spin}}$, microfluidic droplet singlet encapsulation $\eta_{\mathrm{drop}}$ (Module 8), and post-sequencing QC retention $R_{\mathrm{QC}}$—multiplicative **end-to-end analytical recovery** obeys:

$$
\eta_{\mathrm{e2e}} = Y_{\mathrm{FACS}}\,\eta_{\mathrm{spin}}\,\eta_{\mathrm{drop}}\,R_{\mathrm{QC}}, \qquad N_{\mathrm{final}} = N_{\mathrm{in}}\,\eta_{\mathrm{e2e}}.
$$

Because four reasonable-looking $50\text{–}80\%$ individual stage efficiencies compound multiplicatively down below $20\%$, working backward from desired final cells per donor ($m_{\mathrm{target}}$ from Module 12 power planning) is mandatory before starting any sorted single-cell experiment!

### 3. Percentage-point QC shift and donor-cohort reconciliation

When comparing mitochondrial fractions across cohorts—for instance, `young_cohort` mean $\bar{m}_{\mathrm{young}}$ versus `aged_vehicle` mean $\bar{m}_{\mathrm{aged}}$—express the absolute difference clearly in **percentage points ($\mathrm{pp}$)** rather than ambiguous relative percent:

$$
\Delta m_{\mathrm{pp}} = \bar{m}_{\mathrm{aged}} - \bar{m}_{\mathrm{young}}.
$$

Always verify whether processing batch, digestion duration, or sort pressure co-varied with cohort identity before interpreting any transcriptomic difference as intrinsic aging biology!

## Fully worked example

Audit the coupled synthetic aging-tissue perturbation pipeline and reconcile all $12$ synthetic donor rows in `labs/aging-tissue-scrna-qc-synthetic.csv`:

1. **Ambient RNA soup false counts ($E[X_{G,\mathrm{amb}}]$) under moderate vs. harsh dissociation:**
   For an intact stromal cell capturing $L_{\mathrm{tot}} = 4{,}000$ total UMIs with ambient cytokine marker concentration $c_{\mathrm{amb}} = 0.0250$ ($2.50\%$ of ambient soup reads) and moderate contamination $\rho_{\mathrm{amb}} = 0.120$ ($12.0\%$):
   $$
   E[X_{G,\mathrm{amb}}] = (4{,}000)(0.120)(0.0250) = 12.00\ \mathrm{spurious\ UMIs}.
   $$
   When harsher aged-tissue digestion elevates ambient soup fraction to $\rho_{\mathrm{amb}} = 0.250$ ($25.0\%$), spurious counts jump to:
   $$
   E[X_{G,\mathrm{amb}}] = (4{,}000)(0.250)(0.0250) = 25.00\ \mathrm{spurious\ UMIs},
   $$
   fabricating a $>2\times$ apparent cytokine induction in a cell that transcribed zero molecules of gene $G$!

2. **Post-sequencing sequential QC retention ($R_{\mathrm{QC}}$):**
   Dropping $f_{\mathrm{mito}} = 18.0\%$ high-mitochondrial stressed droplets and $f_{\mathrm{dbl}} = 7.0\%$ of the surviving droplets as computational doublets retains:
   $$
   R_{\mathrm{QC}} = 100 \times (1 - 0.180)(1 - 0.070) = 100 \times (0.820)(0.930) = 76.26\%.
   $$

3. **Coupled end-to-end cell recovery ($\eta_{\mathrm{e2e}}$) from FACS to post-QC singlets:**
   Starting with $N_{\mathrm{in}} = 100{,}000$ gated target cells at $Y_{\mathrm{FACS}} = 0.800$, pelleting recovery $\eta_{\mathrm{spin}} = 0.600$, microfluidic singlet capture $\eta_{\mathrm{drop}} = 0.500$, and post-sequencing QC retention $R_{\mathrm{QC}} = 0.750$:
   $$
   \eta_{\mathrm{e2e}} = 100 \times (0.800)(0.600)(0.500)(0.750) = 18.00\%,
   $$
   yielding only $18{,}000$ final analytical singlets out of $100{,}000$ initial target cells!

4. **Reconciling `labs/aging-tissue-scrna-qc-synthetic.csv` across all three cohorts ($4$ synthetic donors per cohort):**
   - `young_cohort` (`D01`–`D04`): `mito_pct = [4.2, 4.6, 4.4, 4.8]` $\to$ mean $= 4.50\%$; `median_umi = [5200, 5400, 5100, 5500]` $\to$ mean $= 5{,}300.0$.
   - `aged_vehicle` (`D05`–`D08`): `mito_pct = [11.2, 12.0, 11.6, 12.4]` $\to$ mean $= 11.80\%$; `median_umi = [3400, 3600, 3300, 3700]` $\to$ mean $= 3{,}500.0$.
   - `aged_perturbed` (`D09`–`D12`): `mito_pct = [6.8, 7.2, 7.0, 7.4]` $\to$ mean $= 7.10\%$; `median_umi = [4600, 4800, 4500, 4900]` $\to$ mean $= 4{,}700.0$.

5. **Mitochondrial percentage-point excess audit ($\Delta m_{\mathrm{pp}}$):**
   Comparing `aged_vehicle` against `young_cohort` reveals a massive mitochondrial jump:
   $$
   \Delta m_{\mathrm{pp}} = 11.80 - 4.50 = 7.30\ \mathrm{pp},
   $$
   accompanied by a $1{,}800$-UMI complexity drop and $>4\times$ ambient soup surge (`12.4–13.5%` vs. `3.1–3.5%`). Notice the critical experimental-design alarm: if `aged_perturbed` used a gentler cold-protease dissociation protocol while `aged_vehicle` endured warm enzymatic digestion, then **improved QC metrics (`7.10%` mito, `4700` UMI) reflect protocol/dissociation confounding rather than proven biological rejuvenation** until both arms are processed under strictly matched, randomized, blinded digestion conditions!

## Regimes and model breakdown

Integrative multi-omic QC audits must avoid four rigid-threshold traps:

- **One-size-fits-all mitochondrial cutoffs:** Blindly enforcing `mito_pct < 5%` across every tissue discards healthy, high-energy cardiomyocytes, renal proximal tubule cells, and brown adipocytes whose intact physiological mitochondrial transcript fraction naturally sits at $15\text{–}35\%$! Always set tissue- and cell-type-aware adaptive median-absolute-deviation (MAD) QC gates while checking `median_umi` and total genes simultaneously.
- **Assuming batch integration fixes experimental confounding:** Post-hoc batch correction algorithms (Harmony, CCA, scVI) align distributions geometrically—they **cannot** separate a biological perturbation from a processing protocol when every `aged_vehicle` donor used Protocol A and every `aged_perturbed` donor used Protocol B!
- **Over-correcting ambient soup onto real lineage markers:** Aggressive ambient subtraction parameters can zero out genuinely lowly expressed genes shared with the dominant tissue lineage; verify ambient profiles directly against empty-droplet marker distributions and inspect residuals before and after correction.
- **Strict non-clinical and non-therapeutic boundaries:** Synthetic QC tables, cohort contrasts, and computational perturbation audits teach statistical metrology and experimental-design hygiene only; they never validate human clinical biomarkers, diagnostic thresholds, or anti-aging interventions!

All donor QC metrics, ambient soup calculations, retention budgets, and cohort summaries in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical diagnostic, therapeutic, or regulatory claims.
