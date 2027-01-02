# Spectral Flow Cytometry & Weighted Least-Squares Unmixing Conditioning

## Learning aims

Conventional polychromatic flow cytometry assigns one fluorophore per bandpass detector, forcing a $K \times K$ square inversion that collapses whenever two dyes share similar peak wavelengths (such as FITC and Alexa Fluor 488, or APC and Alexa Fluor 647) or when heterogeneous tissue cells exhibit strong intrinsic autofluorescence. **Full-spectrum flow cytometry** abandons the one-dye-per-detector constraint: every excitation laser illuminates an array of $D \gg K$ narrow spectral detectors (typically $D = 40\text{–}64$ APDs or PMTs spanning $360\text{–}850\ \mathrm{nm}$ across $3\text{–}5$ lasers), capturing each fluorophore's entire multi-laser emission fingerprint simultaneously!

Because $D > K$, spectral unmixing solves an **overdetermined linear inverse problem** via Ordinary Least Squares (OLS) or Poisson **Weighted Least Squares (WLS)**—allowing fluorophores with identical primary emission peaks to be resolved if their secondary-laser cross-excitation or spectral shoulders differ, AND allowing autofluorescence itself to be extracted as an explicit basis vector! Yet spectral unmixing is no free lunch: high collinearity between spectral signatures drives up the **Variance Inflation Factor (VIF)** and **matrix condition number $\kappa_2(\mathbf{M})$**, amplifying photon shot noise dramatically.

This module derives full-spectrum unmixing from numerical linear algebra: overdetermined mixing $\mathbf{y} = \mathbf{M}\mathbf{a} + \boldsymbol{\varepsilon}$, OLS and heteroscedastic WLS estimators, cosine Similarity Index $\mathrm{SI}_{ij}$, exact two-endmember $\mathrm{VIF} = 1 / (1 - c^2)$ and condition number $\kappa_2(\mathbf{M}) = \sqrt{(1+c)/(1-c)}$, explicit autofluorescence unmixing, and residual-norm diagnostics for unmodeled fluorescent species.

Every spectral signature vector, Gram matrix, WLS weight, and autofluorescence residual in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical diagnostic immunophenotyping workflows, zero clinical high-parameter panel validation SOPs, and zero CLIA, CAP, FDA, IRB, or academic credentialing claims.

## Overdetermined spectral fingerprints vs. conventional square spillover

In full-spectrum cytometry, every single-stained reference control produces a $D$-dimensional normalized reference spectrum $\mathbf{m}_k \in \mathbb{R}^D$ (normalized to unit Euclidean norm $\|\mathbf{m}_k\|_2 = 1$ or unit maximum). Stacking $K$ fluorophores—plus $A$ distinct cellular autofluorescence signatures when present—forms the $D \times (K + A)$ **spectral reference matrix** $\mathbf{M} = [\mathbf{m}_1, \dots, \mathbf{m}_{K+A}]$. For any single cell carrying unknown abundance vector $\mathbf{a}$, the measured $D$-channel spectrum is:

$$
\mathbf{y} = \mathbf{M}\,\mathbf{a} + \boldsymbol{\varepsilon}, \qquad \mathrm{Cov}(\boldsymbol{\varepsilon}) = \mathbf{\Sigma}_y = \operatorname{diag}(\sigma_1^2, \dots, \sigma_D^2).
$$

Two decisive advantages emerge immediately compared with square $K \times K$ compensation:
1. **Resolving peak-overlapping dyes via full-spectrum signatures:** Two dyes peaking near $520\ \mathrm{nm}$ under $488\ \mathrm{nm}$ excitation remain linearly independent if one is additionally excited by the $405\ \mathrm{nm}$ violet laser or carries a wider red shoulder beyond $580\ \mathrm{nm}$, so $\mathbf{M}$ retains full column rank!
2. **Explicit autofluorescence extraction and residual diagnostics:** Adding unstained tissue autofluorescence signature(s) $\mathbf{m}_{\mathrm{AF}}$ as extra columns of $\mathbf{M}$ removes autofluorescence event-by-event, while the orthogonal projection residual $\mathbf{r} = \mathbf{y} - \mathbf{M}\hat{\mathbf{a}}$ immediately exposes unmodeled spectral contaminants (such as unexpected lipofuscin peaks in aged brain or liver tissue).

## Derivation: OLS/WLS estimators, cosine similarity, exact VIF & spectral condition number

### 1. Ordinary Least Squares (OLS) and Poisson Weighted Least Squares (WLS)

Minimizing unweighted squared error $\|\mathbf{y} - \mathbf{M}\mathbf{a}\|_2^2$ yields the **OLS unmixing estimator** and its covariance matrix:

$$
\hat{\mathbf{a}}_{\mathrm{OLS}} = (\mathbf{M}^T \mathbf{M})^{-1}\mathbf{M}^T \mathbf{y}, \qquad \mathrm{Cov}(\hat{\mathbf{a}}_{\mathrm{OLS}}) = (\mathbf{M}^T \mathbf{M})^{-1}\mathbf{M}^T \mathbf{\Sigma}_y \mathbf{M} (\mathbf{M}^T \mathbf{M})^{-1}.
$$

However, flow-cytometry detector noise is strongly **heteroscedastic**: a bright channel containing $10{,}000$ photoelectrons carries $100\times$ larger Poisson variance than a dim channel containing $100$ photoelectrons ($\sigma_d^2 = \sigma_{0,d}^2 + g_d \mu_d$). Under heteroscedastic uncorrelated noise, the Gauss–Markov best linear unbiased estimator (BLUE) weights each detector by inverse variance $\mathbf{W} = \mathbf{\Sigma}_y^{-1} = \operatorname{diag}(1/\sigma_1^2, \dots, 1/\sigma_D^2)$, minimizing $(\mathbf{y} - \mathbf{M}\mathbf{a})^T \mathbf{W}(\mathbf{y} - \mathbf{M}\mathbf{a})$:

$$
\hat{\mathbf{a}}_{\mathrm{WLS}} = (\mathbf{M}^T \mathbf{W} \mathbf{M})^{-1}\mathbf{M}^T \mathbf{W}\mathbf{y}, \qquad \mathrm{Cov}(\hat{\mathbf{a}}_{\mathrm{WLS}}) = (\mathbf{M}^T \mathbf{W} \mathbf{M})^{-1}.
$$

By down-weighting noisy high-intensity channels where a bright interfering dye spills heavily and emphasizing cleaner secondary-laser channels, WLS reduces post-unmixing spreading variance strictly below OLS!

### 2. Cosine Similarity Index, exact 2-dye VIF, and condition number $\kappa_2(\mathbf{M})$

For unit-normalized spectral signatures ($\|\mathbf{m}_i\|_2 = \|\mathbf{m}_j\|_2 = 1$), pairwise spectral overlap is quantified by the **cosine Similarity Index**:

$$
c_{ij} = \mathrm{SI}_{ij} = \frac{\mathbf{m}_i^T \mathbf{m}_j}{\|\mathbf{m}_i\|_2\,\|\mathbf{m}_j\|_2} \in [0, 1].
$$

Consider two unit-norm fluorophores with cosine similarity $c = \mathbf{m}_1^T \mathbf{m}_2$. Their $2 \times 2$ Gram matrix $\mathbf{G} = \mathbf{M}^T \mathbf{M}$ is:

$$
\mathbf{G} = \begin{pmatrix} 1 & c \\ c & 1 \end{pmatrix}, \qquad \det\mathbf{G} = 1 - c^2, \qquad \mathbf{G}^{-1} = \frac{1}{1 - c^2}\begin{pmatrix} 1 & -c \\ -c & 1 \end{pmatrix}.
$$

Under isotropic detector noise $\sigma^2 \mathbf{I}$, the diagonal entry of $\mathbf{G}^{-1}$ defines the **Variance Inflation Factor ($\mathrm{VIF}$)**—the exact factor by which spectral overlap multiplies unmixed variance relative to an orthogonal fluorophore:

$$
\mathrm{VIF} = \left[(\mathbf{M}^T \mathbf{M})^{-1}\right]_{11} = \frac{1}{1 - c^2}, \qquad \frac{\sigma_{\hat{a}}}{\sigma} = \sqrt{\mathrm{VIF}} = \frac{1}{\sqrt{1 - c^2}}.
$$

Furthermore, the eigenvalues of $\mathbf{G} = \mathbf{M}^T\mathbf{M}$ are $\lambda_{\max} = 1 + c$ and $\lambda_{\min} = 1 - c$, so the singular values of $\mathbf{M}$ are $\sigma_{\max} = \sqrt{1 + c}$ and $\sigma_{\min} = \sqrt{1 - c}$, yielding the exact Euclidean **condition number**:

$$
\kappa_2(\mathbf{M}) = \frac{\sigma_{\max}}{\sigma_{\min}} = \sqrt{\frac{1 + c}{1 - c}}.
$$

Look closely at the cliff near $c \to 1$: moving cosine similarity from $0.60$ to $0.96$ appears modestly closer on a $0\text{–}1$ scale, yet it explodes $\mathrm{VIF}$ more than **eightfold** (from $1.56$ to $12.76$) and inflates $\kappa_2(\mathbf{M})$ from $2.00$ to $7.00$—explaining why spectral panel designers enforce strict similarity cutoffs (commonly $c < 0.90\text{–}0.95$ for co-expressed markers)!

### 3. Orthogonal residual check for unmodeled autofluorescence

Because $D > K$, projecting an observed event onto the column space of $\mathbf{M}$ leaves a $(D - K)$-dimensional **residual vector** $\mathbf{r} = \mathbf{y} - \mathbf{M}\hat{\mathbf{a}}$. If all fluorophores and autofluorescence components present in the cell are accurately modeled in $\mathbf{M}$, $\|\mathbf{r}\|_2$ stays near the photon-noise floor; a large systematic residual norm $\|\mathbf{r}\|_2 = \sqrt{\sum_d r_d^2}$ alerts the analyst to an unmodeled autofluorescent cell type (such as lipofuscin-loaded aged microglia or eosinophils) or degraded tandem reference control!

## Fully worked example

Evaluate five synthetic spectral-unmixing linear algebra benchmarks:

1. **Cosine Similarity Index ($c$) between two normalized 3-band signatures:**
   For unit vectors $\mathbf{m}_1 = (0.80,\ 0.60,\ 0.00)^T$ and $\mathbf{m}_2 = (0.60,\ 0.80,\ 0.00)^T$ ($\|\mathbf{m}_1\|_2 = \|\mathbf{m}_2\|_2 = 1$):
   $$
   c = (0.80)(0.60) + (0.60)(0.80) + (0.00)(0.00) = 0.480 + 0.480 = 0.9600.
   $$

2. **Variance Inflation Factor ($\mathrm{VIF}$) and spectral condition number ($\kappa_2$) at $c = 0.960$ vs. redesigned panel $c = 0.600$:**
   At $c = 0.960$:
   $$
   \mathrm{VIF} = \frac{1}{1 - (0.960)^2} = \frac{1}{1 - 0.9216} = \frac{1}{0.0784} = 12.755,
   $$
   $$
   \kappa_2(\mathbf{M}) = \sqrt{\frac{1 + 0.960}{1 - 0.960}} = \sqrt{\frac{1.960}{0.040}} = \sqrt{49.0} = 7.000.
   $$
   Swapping one fluorophore to lower cosine similarity to $c = 0.600$ collapses both noise-amplification metrics sharply:
   $$
   \mathrm{VIF} = \frac{1}{1 - (0.600)^2} = \frac{1}{0.640} = 1.5625, \qquad \kappa_2(\mathbf{M}) = \sqrt{\frac{1.600}{0.400}} = \sqrt{4.00} = 2.000.
   $$

3. **Exact 3-detector, 2-dye OLS unmixing solution:**
   Let $\mathbf{m}_1 = (0.80,\ 0.60,\ 0.00)^T$ and $\mathbf{m}_2 = (0.00,\ 0.60,\ 0.80)^T$ ($c = 0.360$, $\mathbf{G} = \begin{pmatrix} 1 & 0.36 \\ 0.36 & 1 \end{pmatrix}$). For observed 3-detector spectrum $\mathbf{y} = (8{,}000,\ 12{,}000,\ 8{,}000)^T$:
   $$
   \mathbf{M}^T \mathbf{y} = \begin{pmatrix} (0.80)(8{,}000) + (0.60)(12{,}000) \\ (0.60)(12{,}000) + (0.80)(8{,}000) \end{pmatrix} = \begin{pmatrix} 13{,}600 \\ 13{,}600 \end{pmatrix}.
   $$
   By symmetry ($1.36\,\hat{a}_1 = 13{,}600$), solving $(\mathbf{M}^T \mathbf{M})\hat{\mathbf{a}} = \mathbf{M}^T\mathbf{y}$ yields exact abundances:
   $$
   \hat{a}_1 = \hat{a}_2 = \frac{13{,}600}{1.36} = 10{,}000.0.
   $$

4. **WLS inverse-variance weighting ratio:**
   Comparing a clean secondary detector ($\sigma_1^2 = 100.0$) against a bright spillover-contaminated detector ($\sigma_2^2 = 2{,}500.0$), WLS assigns inverse-variance weight ratio:
   $$
   \frac{w_1}{w_2} = \frac{1 / 100.0}{1 / 2{,}500.0} = \frac{2{,}500.0}{100.0} = 25.00\ \mathrm{fold}.
   $$

5. **Residual norm audit for unmodeled autofluorescence:**
   When an aged tissue cell leaves orthogonal spectral residual components $\mathbf{r} = (300.0,\ 400.0,\ 0.0)^T$, its Euclidean residual norm equals:
   $$
   \|\mathbf{r}\|_2 = \sqrt{(300.0)^2 + (400.0)^2} = \sqrt{90{,}000 + 160{,}000} = 500.0,
   $$
   flagging an unmodeled autofluorescent subpopulation requiring multi-signature autofluorescence extraction.

## Regimes and model breakdown

Spectral unmixing solves major bottlenecks of conventional compensation yet introduces four distinct failure modes:

- **Single-stain control mismatch (beads vs. primary cells):** Spectral unmixing uses the *entire* $40\text{–}64$-channel fingerprint; even a tiny $3\ \mathrm{nm}$ emission shift between antibody-capture polystyrene beads and stained cell membranes generates systematic unmixing residuals across dozens of channels, producing skewed negative clouds ("unmixing smile/frown" artifacts).
- **Over-extracting collinear autofluorescence endmembers:** Blindly adding 10 tissue autofluorescence clusters into $\mathbf{M}$ when one of those signatures strongly resembles a real blue/violet fluorophore ($c > 0.95$) drives $\mathrm{VIF}$ sky-high and destroys sensitivity for that marker across the entire panel!
- **Complexity Index explosion in $30\text{–}50$-color panels:** Pairwise similarity $c_{ij}$ alone misses *multi-way* collinearity where fluorophore $k$ sits nearly inside the linear span of three other dyes combined ($\|\mathbf{m}_k - \mathbf{M}_{-k}\mathbf{b}\|_2 \ll 1$). Evaluating the full-panel condition number $\kappa_2(\mathbf{M})$ and per-dye $\mathrm{VIF}_k$ catches multi-dye collinearity that pairwise tables miss.
- **Unmodeled detector saturation:** Just as in square compensation, any clipped detector bin violates linearity $\mathbf{y} = \mathbf{M}\mathbf{a}$ and corrupts all unmixed channels sharing weight with that saturated bin unless clipped channels are dynamically masked out of $\mathbf{W}$.

All spectral signatures, Gram matrices, VIF values, and residual norms in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical diagnostic or laboratory SOP claims.
