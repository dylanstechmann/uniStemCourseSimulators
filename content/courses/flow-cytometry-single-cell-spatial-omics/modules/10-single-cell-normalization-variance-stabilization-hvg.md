# Single-Cell Count Normalization, Variance Stabilization & Highly Variable Gene Selection

## Learning aims

Once raw reads are demultiplexed and collapsed into a sparse integer gene-by-cell UMI count matrix $\mathbf{X} \in \mathbb{Z}_{\ge 0}^{G \times N}$ ($80\text{–}95\%$ zeros), two fundamental statistical traps confront downstream analysis. First, total UMIs per cell ($L_i = \sum_g X_{gi}$) vary by $5\text{–}20\times$ across cells simply because reverse-transcription capture efficiency fluctuates from droplet to droplet—meaning raw counts cannot be compared directly across cells! Second, UMI counts exhibit strong **heteroscedasticity** (mean–variance coupling): highly expressed housekeeping genes have variances thousands of times larger than low-abundance transcription factors, so running Principal Component Analysis (PCA) on raw or poorly stabilized counts merely rediscovers sequencing depth and abundant ribosomal genes!

This module develops count normalization, overdispersed noise modeling, and feature selection from statistical first principles: library-size log-normalization ($\ln(1 + s\,X_{gi}/L_i)$), **compositional size-factor distortion** when a single lineage marker dominates cellular RNA mass, the **Negative Binomial (Gamma–Poisson)** mean–variance relationship $\mathrm{Var}(Y) = \mu + \alpha\mu^2$ and exact zero-count probability $P(Y=0) = (1 + \alpha\mu)^{-1/\alpha}$ (debunking the myth that UMI sparsity requires separate biological zero-inflation), variance-stabilizing **Pearson residuals**, and standardized dispersion ranking for **Highly Variable Gene (HVG)** selection.

Every count matrix example, overdispersion parameter, Pearson residual, and normalization comparison in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical transcriptomic diagnostics or biomarker claims, and zero FDA, IRB, or academic credentialing claims.

## Why single-cell UMI counts follow a Negative Binomial (Gamma–Poisson) law

In droplet scRNA-seq, a cell's observed UMI count $Y_{gi}$ for gene $g$ reflects two nested sources of randomness:
1. **Biological/transcriptional heterogeneity across cells:** Even within a nominally homogeneous cell type, transcriptional bursting and cell-size variation cause the true pre-capture transcript expectation $\Lambda_{gi}$ to fluctuate across cells, modeled flexibly by a Gamma distribution with mean $\mu_{gi}$ and shape parameter $\theta_g = 1/\alpha_g$ (variance $\alpha_g \mu_{gi}^2$).
2. **Technical Poisson capture sampling:** Conditional on $\Lambda_{gi}$, droplet lysis and reverse transcription sample molecules independently as $Y_{gi} \mid \Lambda_{gi} \sim \mathrm{Poisson}(\Lambda_{gi})$.

Marginalizing out the Gamma latent rate $\Lambda_{gi}$ yields the **Negative Binomial (NB)** distribution, whose mean and variance obey the quadratic mean–variance law:

$$
\mathbb{E}[Y_{gi}] = \mu_{gi}, \qquad \mathrm{Var}(Y_{gi}) = \mu_{gi} + \alpha_g\,\mu_{gi}^2 = \mu_{gi} + \frac{\mu_{gi}^2}{\theta_g}.
$$

Notice the two physical terms inside $\mathrm{Var}(Y_{gi})$: at low counts ($\mu \ll 1/\alpha$), linear **Poisson technical shot noise** ($\mu$) dominates; at high counts ($\mu \gg 1/\alpha$), quadratic **biological overdispersion** ($\alpha \mu^2$) dominates, stabilizing the coefficient of variation toward $\sqrt{\alpha}$. Evaluating the NB probability mass function at $Y = 0$ immediately gives the exact zero fraction without invoking any extra "zero-inflation" hurdle parameter:

$$
P(Y = 0) = \left(1 + \alpha\,\mu\right)^{-1/\alpha}.
$$

Empirical spike-in and negative-control droplet benchmarks confirm that modern UMI datasets are thoroughly explained by Negative Binomial sampling; apparent "excess zeros" in earlier full-length Smart-seq2 read-count datasets were predominantly PCR amplification artifacts rather than UMI capture dropout!

## Derivation: Library-size log-normalization, compositional bias, Pearson residuals & HVGs

### 1. Library-size scaling and shifted-logarithm transform

The classic single-cell normalization rescales each cell's counts to a common target library size $s$ (commonly $s = 10{,}000$, i.e., counts per ten thousand, CP10K) and applies a shifted natural logarithm to compress high-abundance genes:

$$
\tilde{x}_{gi} = \ln\!\left(1 + s\,\frac{X_{gi}}{L_i}\right), \qquad L_i = \sum_{g=1}^{G} X_{gi}.
$$

Why does $\ln(1 + s X_{gi}/L_i)$ fail to stabilize variance completely? Apply the delta method to $f(Y) = \ln(1 + c Y)$ around $\mu$:

$$
\mathrm{Var}\!\left[\ln(1 + c Y)\right] \approx \left(\frac{c}{1 + c\mu}\right)^2 (\mu + \alpha\mu^2).
$$

For large $c\mu \gg 1$, this collapses cleanly to $\alpha$ (constant variance). However, for low-expression genes ($c\mu \sim 0.1\text{–}1$), the term $c^2 \mu / (1 + c\mu)^2$ varies steeply with both scale factor $s$ and cell library size $L_i$—leaving residual correlation between total UMI count $L_i$ and the first principal component of log-normalized data!

### 2. Compositional size-factor distortion

Library-size scaling implicitly assumes that total captured RNA mass $L_i$ reflects pure technical capture efficiency while the majority of genes maintain constant total abundance across cells. When one biological state massively upregulates a specialized transcriptional program—for example, a differentiated plasma B cell dedicating $50\%$ of its entire transcriptome to immunoglobulin heavy/light-chain transcripts—total library size $L_i$ doubles even at constant capture efficiency! Dividing an unchanged housekeeping gene $H$ by $2 L_i$ shrinks its normalized value to **half** ($-50\%$), fabricating widespread spurious "downregulation" across every other gene in the cell. Pooling-and-deconvolution size factors (scran-style) mitigate compositional distortion by estimating median ratios across non-extreme genes inside cell pools.

### 3. Regularized Negative Binomial Pearson residuals

To remove sequencing-depth confounding and stabilize variance cleanly across all expression magnitudes simultaneously, regularized NB regression (sctransform / analytic Pearson residual methods) models expected count $\hat{\mu}_{gi} = \exp(\hat{\beta}_{0g} + \hat{\beta}_{1g}\ln L_i)$ (or proportional $\hat{\mu}_{gi} = p_g L_i$) with gene-level regularized dispersion $\hat{\alpha}_g$ shared across genes of similar mean, and computes the **standardized Pearson residual**:

$$
z_{gi} = \frac{X_{gi} - \hat{\mu}_{gi}}{\sqrt{\hat{\mu}_{gi} + \hat{\alpha}_g\,\hat{\mu}_{gi}^2}}.
$$

By construction, every gene whose variability matches the baseline technical + global biological NB noise model carries mean $0$ and unit variance ($\mathrm{Var}(z_{gi}) \approx 1$), regardless of whether its mean expression is $0.05$ or $500$ UMIs per cell! To prevent a single extreme outlier cell from dominating downstream PCA, residuals are typically clipped symmetrically at $\pm \sqrt{N}$ (or $\pm 10$).

### 4. Highly Variable Gene (HVG) selection

Most of the $20{,}000$ genes measured in a tissue atlas are either unexpressed or vary solely according to technical Poisson/NB sampling noise. Selecting the top $2{,}000\text{–}3{,}000$ **Highly Variable Genes (HVGs)**—ranked by **variance of standardized Pearson residuals** $\mathrm{Var}_i(z_{gi})$ or LOESS mean-variance standardized dispersion—retains genuine cell-type and cell-state markers while discarding $\sim 18{,}000$ pure-noise dimensions prior to PCA and neighborhood graph construction (Module 11).

## Fully worked example

Evaluate five coupled synthetic normalization, Negative Binomial, and residual benchmarks:

1. **Library-size log-normalization ($\tilde{x}_{gi}$) at deep vs. shallow library size ($X_{gi} = 18$, $s = 10{,}000$):**
   In a well-captured cell with $L_i = 6{,}000$ UMIs, scaled count equals $10{,}000 \times (18 / 6{,}000) = 30.00$, giving:
   $$
   \tilde{x}_{gi} = \ln(1 + 30.00) = \ln(31.00) = 3.4340.
   $$
   In a shallowly captured cell with $L_i = 2{,}000$ UMIs, the identical integer count $X_{gi} = 18$ rescales to $90.00$:
   $$
   \tilde{x}_{gi} = \ln(1 + 90.00) = \ln(91.00) = 4.5109.
   $$

2. **Negative Binomial variance and Fano factor ($\mu = 20.0$, $\alpha = 0.150$):**
   $$
   \mathrm{Var}(Y) = 20.0 + (0.150)(20.0)^2 = 20.0 + 60.0 = 80.00,
   $$
   yielding Fano factor $\mathrm{Var}(Y)/\mu = 1 + \alpha\mu = 4.000$ (fourfold overdispersed above pure Poisson!).

3. **Exact Negative Binomial zero-count probability ($P(Y = 0)$) without zero-inflation ($\mu = 1.00$, $\alpha = 0.500$):**
   $$
   P(Y = 0) = 100 \times \left(1 + (0.500)(1.00)\right)^{-1/0.500} = 100 \times (1.50)^{-2} = \frac{100}{2.25} = 44.444\%.
   $$
   Nearly half of all cells register exact zero UMIs for an actively expressed gene at mean $1.0$ simply through Gamma–Poisson sampling!

4. **Standardized NB Pearson residual ($z_{gi}$):**
   For observed count $X_{gi} = 14.0$, predicted mean $\hat{\mu}_{gi} = 4.00$, and regularized dispersion $\hat{\alpha}_g = 0.250$:
   $$
   \mathrm{Var}_{\mathrm{exp}} = 4.00 + (0.250)(4.00)^2 = 4.00 + 4.00 = 8.00, \qquad \mathrm{SD}_{\mathrm{exp}} = \sqrt{8.00} = 2.8284,
   $$
   $$
   z_{gi} = \frac{14.0 - 4.00}{2.8284} = 3.5355.
   $$

5. **Compositional distortion in an immunoglobulin-dominated plasma cell:**
   When immunoglobulin transcripts double total library size from $L_1 = 10{,}000$ to $L_2 = 20{,}000$ while an unchanged housekeeping gene holds steady at $X_H = 40$ UMIs, naive CP10K shifts apparent expression from $40.0$ down to $20.0$—a spurious $-50.00\%$ apparent drop!

## Regimes and model breakdown

Every single-cell normalization method carries strict assumptions that break in identifiable regimes:

- **Pseudo-count scale dependence ($s$ in $\ln(1 + s X/L)$):** Changing $s$ from $10^4$ to $10^6$ (CPM) shifts the linear-to-log crossover by two orders of magnitude, altering gene variance rankings and exaggerating zero-vs-one jumps in sparse cells!
- **Over-regularizing dispersion $\hat{\alpha}_g$ for bimodal markers:** If an overly rigid dispersion curve forces a single high global $\hat{\alpha}_g$ across all genes, genuine bimodal lineage markers can be compressed; conversely, unregularized gene-wise maximum likelihood $\hat{\alpha}_g$ overfits rare genes expressed in only 5 cells.
- **Residual clipping masking ultra-rare cell states:** Clipping Pearson residuals tightly (e.g. $|z| \le 5$) prevents outlier cells from skewing PCA yet can blunt detection of a rare $0.1\%$ subpopulation expressing an exclusive marker at $z = 30$.
- **Confounding cell-size biology with technical capture:** When a dataset mixes tiny quiescent naive T cells ($L_i \approx 1{,}500$ UMIs, genuinely small RNA content) with large activated macrophages or proliferating stem cells ($L_i \approx 25{,}000$ UMIs), forcing every cell to identical normalized total mass erases true global transcriptional amplification (such as *MYC*-driven global RNA synthesis)!

All count values, Negative Binomial dispersions, Pearson residuals, and compositional shifts in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical diagnostic or biomarker claims.
