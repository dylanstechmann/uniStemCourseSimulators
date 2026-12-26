# Bulk Tissue Cell-Type Composition Deconvolution (NNLS/Constrained Regression) & Simpson's-Paradox Clock Confounding

## Learning aims

Most large-scale epigenetic aging datasets—including whole blood, buccal swabs, and bulk organ biopsies—measure the pooled DNA methylation of millions of heterogeneous cells belonging to distinct lineages. Because cell-type-defining regulatory enhancers differ in methylation by $50$ to $85$ percentage points across lineages (for example, myeloid neutrophils versus lymphoid T and B cells), whereas intrinsic intracellular aging shifts at individual CpGs are often only $2$ to $10$ percentage points over decades, **changes in tissue cell-type proportions routinely dominate bulk methylation signals**. Worse, age-associated immunosenescence (myeloid skewing and naive T-cell depletion) or acute inflammatory stress can manufacture dramatic apparent epigenetic age acceleration even when cell-intrinsic methylation inside every single cell type has not changed at all—a classic biological **Simpson's paradox**. In this module we derive linear mixing models for bulk methylation, solve exact two- and three-cell-type constrained deconvolution systems, formulate Houseman-style non-negative least squares (NNLS) regression with residual audits, compute collinearity noise amplification, and quantify how unadjusted composition shifts confound linear epigenetic clocks.

## Linear mixing physics of bulk tissue DNA methylation

Because every diploid somatic cell contributes exactly two chromosomal copies of each autosomal CpG locus regardless of transcriptional activity (unlike bulk RNA-seq, where active secretory cells contribute far more mRNA per cell than quiescent lymphocytes!), bulk DNA methylation $\beta_{\mathrm{bulk},i}$ at autosomal CpG site $i$ obeys an exact linear convex combination of the cell-type-specific methylation profiles $B_{ik}$ weighted by cellular abundance fractions $w_k$:

$$\begin{aligned}
\beta_{\mathrm{bulk},i} &= \sum_{k=1}^{K} B_{ik}\,w_k + \varepsilon_i, \qquad w_k \ge 0, \qquad \sum_{k=1}^{K} w_k = 1.
\end{aligned}$$

In matrix notation across $M \ge K$ informative cell-type-specific differentially methylated loci (DMLs), $\mathbf{y} = B\mathbf{w} + \boldsymbol{\varepsilon}$. Solving for the unknown cellular proportions $\hat{\mathbf{w}}$ from observed bulk methylation $\mathbf{y}$ and a purified reference atlas $B$ is the **reference-based constrained deconvolution problem** pioneered by Houseman and colleagues:

$$\begin{aligned}
\hat{\mathbf{w}} &= \arg\min_{\mathbf{w} \ge \mathbf{0},\;\mathbf{1}^\top \mathbf{w} = 1} \left\| \mathbf{y} - B\mathbf{w} \right\|_2^2.
\end{aligned}$$

## Derivation: Two-type exact inversion, Simpson's-paradox confounding, orthogonal 3-type simplex, and collinearity SE

### 1. Exact two-cell-type mixing and algebraic inversion

Consider a tissue composed of two major compartments—for example, immune cells at fraction $f_1 \in [0, 1]$ with reference methylation $b_1$ and parenchymal epithelial cells at complementary fraction $1 - f_1$ with reference methylation $b_2$ ($b_1 \neq b_2$). Bulk methylation is the exact linear interpolation:

$$\begin{aligned}
\beta_{\mathrm{bulk}} &= f_1\,b_1 + (1 - f_1)\,b_2 = b_2 + f_1\,(b_1 - b_2).
\end{aligned}$$

Inverting this identity recovers cell-type-1 proportion directly from the bulk measurement:

$$\begin{aligned}
f_1 &= \frac{\beta_{\mathrm{bulk}} - b_2}{b_1 - b_2}.
\end{aligned}$$

### 2. Simpson's-paradox shift in bulk methylation and spurious epigenetic clock drift

Suppose **neither** cell type experiences any cell-intrinsic epigenetic change over time ($\Delta b_1 = \Delta b_2 = 0$), yet physiological aging or transient inflammation shifts immune fraction by $\Delta f_1 = f_{1,\mathrm{old}} - f_{1,\mathrm{young}}$. Bulk methylation immediately shifts by:

$$\begin{aligned}
\Delta\beta_{\mathrm{bulk}} &= \Delta f_1\,(b_1 - b_2).
\end{aligned}$$

If a linear epigenetic clock assigns regression weight $c_i$ (years per unit $\beta$) to this marker CpG without conditioning on cell composition, the purely extrinsic composition shift produces a **spurious predicted epigenetic age jump**:

$$\begin{aligned}
\Delta E_{\mathrm{spurious}} &= c_i\,\Delta\beta_{\mathrm{bulk}} = c_i\,\Delta f_1\,(b_1 - b_2).
\end{aligned}$$

In real cohorts, Simpson's paradox can even reverse sign: an intervention that reduces intrinsic cellular methylation drift inside both neutrophils and lymphocytes while modestly elevating neutrophil proportion can appear to *accelerate* an unadjusted bulk clock, or vice versa!

### 3. Exact three-cell-type orthogonal marker deconvolution

When a tissue contains three populations $(w_A, w_B, w_C)$ obeying $w_A + w_B + w_C = 1$, two mutually orthogonal lineage-specific CpG markers suffice for exact closed-form inversion. Suppose Marker 1 is uniquely hypermethylated in Lineage A with profile $(b_{\mathrm{hi}}, b_{\mathrm{lo}}, b_{\mathrm{lo}})$ and Marker 2 is uniquely hypermethylated in Lineage B with profile $(b_{\mathrm{lo}}, b_{\mathrm{hi}}, b_{\mathrm{lo}})$:

$$\begin{aligned}
\beta_{m1} &= b_{\mathrm{lo}} + (b_{\mathrm{hi}} - b_{\mathrm{lo}})\,w_A \implies w_A = \frac{\beta_{m1} - b_{\mathrm{lo}}}{b_{\mathrm{hi}} - b_{\mathrm{lo}}}, \\
\beta_{m2} &= b_{\mathrm{lo}} + (b_{\mathrm{hi}} - b_{\mathrm{lo}})\,w_B \implies w_B = \frac{\beta_{m2} - b_{\mathrm{lo}}}{b_{\mathrm{hi}} - b_{\mathrm{lo}}}, \\
w_C &= 1 - w_A - w_B.
\end{aligned}$$

### 4. Collinearity noise amplification and reference-matrix conditioning

Propagating assay measurement noise $\sigma_\beta$ through the two-type inversion $f_1 = (\beta_{\mathrm{bulk}} - b_2) / (b_1 - b_2)$ reveals why selecting maximally contrasting reference markers is essential:

$$\begin{aligned}
\sigma_{f_1} &= \frac{\sigma_\beta}{|b_1 - b_2|}.
\end{aligned}$$

More generally, in multi-lineage NNLS regression $\hat{\mathbf{w}} = (B^\top B)^{-1} B^\top \mathbf{y}$ (interior solution), estimation variance scales with the squared condition number $\kappa_2(B)^2 = (\sigma_{\max}(B)/\sigma_{\min}(B))^2$. Attempting to separate closely related sister subtypes (such as naive versus central-memory CD4+ T cells whose marker difference $|b_1 - b_2|$ is only $0.10$) amplifies even modest $0.015$ array noise $10$-fold into a $\pm 15\%$ composition standard error!

## Fully worked example

Consider the synthetic bulk deconvolution benchmark `SynDeconv-8`:

1. **Two-cell-type mixing and inversion (`beta_imm = 0.800`, `beta_epi = 0.200`):**
   - At immune fractions $f_{\mathrm{imm}} = 0.20, 0.50, 0.80$, bulk methylation follows $\beta_{\mathrm{bulk}} = 0.200 + 0.600\,f_{\mathrm{imm}}$, giving exact linear checkpoints $0.320, 0.500,$ and $0.680$.
   - Observing $\beta_{\mathrm{bulk}} = 0.560$ inverts cleanly to:

$$\begin{aligned}
f_1 &= \frac{0.560 - 0.200}{0.800 - 0.200} = \frac{0.360}{0.600} = 0.600 \quad (60.0\%).
\end{aligned}$$

   - Observing $\beta_{\mathrm{bulk}} = 0.410$ inverts to $f_1 = (0.410 - 0.200) / 0.600 = 0.350$ ($35.0\%$).

2. **Simpson's-paradox bulk shift with zero cell-intrinsic methylation change:**
   Suppose neutrophils maintain constant $\beta_{\mathrm{imm}} = 0.850$ and lymphocytes maintain constant $\beta_{\mathrm{lym}} = 0.150$ across age, while myeloid skewing raises neutrophil fraction from $0.45$ to $0.70$ ($\Delta f_{\mathrm{imm}} = +0.25$):

$$\begin{aligned}
\Delta\beta_{\mathrm{bulk}} &= (0.70 - 0.45)(0.850 - 0.150) = 0.25 \times 0.700 = +0.175\ \text{(fraction, or } +17.5\ \text{percentage points)}.
\end{aligned}$$

   Now suppose a linear epigenetic clock places weight $c_i = +40.0\ \text{years per unit }\beta$ on a neutrophil marker with $b_1 - b_2 = 0.60$, and an acute infection shifts neutrophil fraction by $+0.15$ ($\Delta\beta = 0.15 \times 0.60 = 0.090$):

$$\begin{aligned}
\Delta E_{\mathrm{spurious}} &= 40.0 \times 0.090 = +3.60\ \text{years of purely compositional clock acceleration}.
\end{aligned}$$

3. **Three-cell-type orthogonal simplex deconvolution:**
   With Marker 1 profile $(0.90, 0.10, 0.10)$ and Marker 2 profile $(0.10, 0.90, 0.10)$ ($b_{\mathrm{hi}} - b_{\mathrm{lo}} = 0.80$), observing $\beta_{m1} = 0.420$ and $\beta_{m2} = 0.340$ yields:

$$\begin{aligned}
w_A &= \frac{0.420 - 0.100}{0.800} = 0.400 \quad (40.0\%), \\
w_B &= \frac{0.340 - 0.100}{0.800} = 0.300 \quad (30.0\%), \\
w_C &= 1 - 0.400 - 0.300 = 0.300 \quad (30.0\%).
\end{aligned}$$

4. **Collinearity error amplification:**
   Distinguishing two closely related immune subtypes separated by only $|b_1 - b_2| = 0.10$ under measurement noise $\sigma_\beta = 0.015$ yields composition uncertainty:

$$\begin{aligned}
\sigma_f &= \frac{0.015}{0.10} = 0.150 \quad (15.0\ \text{percentage points}).
\end{aligned}$$

## Regimes, model breakdown and non-clinical scope

Constrained NNLS DNA methylation deconvolution provides the gold-standard first-order correction for bulk tissue confounding, yet breaks down in four critical scenarios:
- **Unmodeled infiltrating cell populations:** If a sample contains a significant unrepresented population (such as fibrotic myofibroblasts, infiltrating macrophages, or neoplastic cells absent from reference atlas $B$), the sum-to-one constraint $\sum_k w_k = 1$ forces the unmodeled signal to spill across modeled lineages, inflating the Euclidean reconstruction residual $\|\mathbf{y} - B\hat{\mathbf{w}}\|_2$—which therefore serves as a mandatory diagnostic alarm!
- **Age-dependent drift inside reference markers:** If CpGs chosen for reference matrix $B$ themselves drift intrinsically with age, reference-based deconvolution absorbs real intrinsic aging into phantom composition changes ("over-adjustment"); reference markers must be screened for age-invariance inside sorted pure cell types.
- **Polyploidy and copy-number variation:** Hepatocytes (often $4n$ or $8n$ tetraploid/octaploid) and aneuploid lesions contribute unequal DNA copy counts per cell, making methylation deconvolution report *nuclear genome fraction* rather than strict *cell count fraction*.
- **Reference-free latent confounding:** When purified reference atlases do not exist for a tissue, reference-free methods (such as RefFreeEWAS or Surrogate Variable Analysis) cannot uniquely separate biological factors from composition unless anchored by partial orthogonal markers or single-cell multi-omics priors.

All reference profiles, mixing fractions, and clock shifts for `SynDeconv-8` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no university credit, includes zero actionable wet-lab cell-sorting or flow-cytometry protocols, and makes strictly zero clinical, diagnostic, or medical claims.
