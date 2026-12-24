# RNA-Seq Normalization (CPM/TPM) & Negative-Binomial Differential Expression

## Learning aims

Bulk RNA sequencing (RNA-seq) estimates transcript abundance by counting reads mapped to annotated genes or isoforms. However, raw read counts are confounded simultaneously by sequencing depth (library size), transcript length, RNA composition shifts, and overdispersed biological replicate variability. Treating raw counts as direct concentrations or applying Poisson tests across biological replicates produces severe false-positive rates. In this module we derive Counts Per Million (CPM), Reads Per Kilobase per Million (RPKM), and Transcripts Per Million (TPM), expose compositional library-size artifacts, and derive the negative-binomial (gamma-Poisson) count variance model used in modern differential expression (DE) pipelines such as DESeq2 and edgeR.

## Library-size and transcript-length normalization: CPM, RPKM, and TPM

Let $C_g$ denote the raw read count mapped to gene $g \in \{1, \dots, G\}$ of effective exonic length $\ell_g$ (in kilobases, kb), and let total mapped library size be $L = \sum_{j=1}^{G} C_j$.

1. **Counts Per Million (CPM)** removes sequencing depth only, appropriate when comparing the *same* gene across samples (where $\ell_g$ cancels in ratios):

$$\mathrm{CPM}_g = \frac{C_g}{L} \times 10^{6}.$$

2. **RPKM (or FPKM for paired-end fragments)** divides first by library size in millions and then by transcript length in kilobases:

$$\mathrm{RPKM}_g = \frac{C_g}{\ell_g \,(L / 10^{6})} = \frac{10^{6} \, C_g}{\ell_g L}.$$

3. **Transcripts Per Million (TPM)** reverses the order—first normalizing each gene for length via Reads Per Kilobase ($\mathrm{RPK}_g = C_g / \ell_g$), then scaling so the total across all genes sums to exactly $10^{6}$:

$$\begin{aligned}
\mathrm{RPK}_g &= \frac{C_g}{\ell_g}, \\
\mathrm{TPM}_g &= \frac{\mathrm{RPK}_g}{\sum_{j=1}^{G} \mathrm{RPK}_j} \times 10^{6}.
\end{aligned}$$

Why does TPM replace RPKM for cross-sample proportional comparisons? Because $\sum_{g} \mathrm{TPM}_g = 10^{6}$ is invariant across every sample, whereas $\sum_{g} \mathrm{RPKM}_g = 10^{6} (\sum_g C_g / \ell_g) / (\sum_g C_g)$ varies whenever average expressed transcript length shifts between tissues or conditions. Still, **neither CPM nor TPM eliminates compositional bias**: if a single hyper-abundant transcript explodes to consume $50\%$ of all reads in a treated sample, every unchanged gene's CPM and TPM automatically drops by $50\%$ ($\log_2\mathrm{FC} = -1$) unless a robust size factor (such as DESeq2 median-of-ratios or edgeR TMM) is estimated!

For differential expression between treatment ($T$) and control ($C$) conditions, the relative shift is reported on a symmetric base-2 logarithmic scale:

$$\log_2 \mathrm{FC}_g = \log_2 \!\left(\frac{\hat{\mu}_{g, T}}{\hat{\mu}_{g, C}}\right).$$

Doubling abundance gives $\log_2\mathrm{FC} = +1$, halving gives $-1$, and no change gives $0$.

## Derivation: Negative-binomial overdispersion via the gamma-Poisson mixture

Technical replicate sequencing of the *exact same* cDNA library obeys multinomial/Poisson sampling with variance equal to mean: $\mathrm{Var}(Y \mid \lambda) = \lambda$. Across **biological replicates** (distinct cultures, colonies, or organisms), however, the true underlying rate $\lambda$ itself fluctuates from sample to sample. Modeling this latent biological heterogeneity by a Gamma prior with mean $\mu$ and squared coefficient of variation (dispersion parameter) $\alpha > 0$ yields:

$$\begin{aligned}
\lambda &\sim \mathrm{Gamma}\!\left(\text{shape } r = \frac{1}{\alpha},\; \text{rate } \beta = \frac{1}{\alpha \mu}\right), \qquad \mathbb{E}[\lambda] = \mu,\quad \mathrm{Var}(\lambda) = \alpha \mu^2, \\
Y \mid \lambda &\sim \mathrm{Poisson}(\lambda).
\end{aligned}$$

Applying the **Law of Total Expectation** and **Law of Total Variance** derives the exact marginal mean and variance of the Negative Binomial count distribution without needing any ad hoc inflation factor:

$$\begin{aligned}
\mathbb{E}[Y] &= \mathbb{E}\big[\mathbb{E}[Y \mid \lambda]\big] = \mathbb{E}[\lambda] = \mu, \\
\mathrm{Var}(Y) &= \mathbb{E}\big[\mathrm{Var}(Y \mid \lambda)\big] + \mathrm{Var}\big(\mathbb{E}[Y \mid \lambda]\big) \\
                &= \mathbb{E}[\lambda] + \mathrm{Var}(\lambda) \\
                &= \mu + \alpha \mu^2.
\end{aligned}$$

This quadratic variance-mean law has two distinct regimes:
- **Low counts ($\alpha \mu \ll 1$):** Technical shot noise ($\mu$) dominates, so the count distribution behaves nearly like a Poisson distribution ($\mathrm{Var}(Y) \approx \mu$).
- **High counts ($\alpha \mu \gg 1$):** Biological overdispersion ($\alpha \mu^2$) dominates, and the coefficient of variation plateaus at the biological floor $\mathrm{BCV} = \sqrt{\alpha}$ regardless of how deeply you sequence! Thus sequencing a single pair of biological replicates ten times deeper reduces technical shot noise $\mu^{-1}$ but **cannot** shrink $\alpha$; only adding true biological replicates reduces the standard error of the group mean.

In DESeq2/edgeR generalized linear models (GLMs), raw counts $Y_{gi}$ are modeled directly (never pre-transformed to TPM) with a sample size factor $s_i$ entered as an offset:

$$\log \mu_{gi} = \log s_i + \beta_{g0} + \beta_{g1} x_i,$$

preserving the exact discrete count-variance relationship while shrinking noisy per-gene dispersion estimates $\hat{\alpha}_g$ toward a fitted mean-dispersion trend via empirical Bayes.

## Fully worked example

Consider a synthetic three-gene mini-transcriptome profiled in Control and Treatment conditions with gene lengths $\ell = [2.0, 1.0, 4.0]\ \mathrm{kb}$, raw control counts $C_{\mathrm{ctrl}} = [400, 100, 500]$ (total $L_{\mathrm{ctrl}} = 1{,}000$), and raw treatment counts $C_{\mathrm{trt}} = [1{,}600, 200, 200]$ (total $L_{\mathrm{trt}} = 2{,}000$).

1. **Compute RPK and TPM for Gene 1 in Control:**

$$\begin{aligned}
\mathrm{RPK}_{\mathrm{ctrl}} &= \left[\frac{400}{2.0},\; \frac{100}{1.0},\; \frac{500}{4.0}\right] = [200,\; 100,\; 125], \\
\sum \mathrm{RPK}_{\mathrm{ctrl}} &= 200 + 100 + 125 = 425, \\
\mathrm{TPM}_{1, \mathrm{ctrl}} &= \frac{200}{425} \times 10^{6} = 470{,}588.2.
\end{aligned}$$

2. **Compute CPM and $\log_2\mathrm{FC}$ for Gene 1 across conditions:**

$$\begin{aligned}
\mathrm{CPM}_{1, \mathrm{ctrl}} &= \frac{400}{1{,}000} \times 10^{6} = 400{,}000, \\
\mathrm{CPM}_{1, \mathrm{trt}} &= \frac{1{,}600}{2{,}000} \times 10^{6} = 800{,}000, \\
\log_2 \mathrm{FC}_1 &= \log_2\!\left(\frac{800{,}000}{400{,}000}\right) = \log_2(2.0) = +1.000.
\end{aligned}$$

Notice that Gene 2 doubled in raw counts ($100 \to 200$) while library size also doubled ($1{,}000 \to 2{,}000$), so its CPM stayed constant at $100{,}000$ ($\log_2\mathrm{FC} = 0.000$).

3. **Negative-binomial variance vs. Poisson variance:**
   For a synthetic gene with mean count $\mu = 500$ and biological dispersion $\alpha = 0.08$:

$$\begin{aligned}
\mathrm{Var}_{\mathrm{Poisson}}(Y) &= 500 \quad (\mathrm{SD} = 22.36), \\
\mathrm{Var}_{\mathrm{NB}}(Y) &= 500 + 0.08 \times 500^2 = 500 + 20{,}000 = 20{,}500 \quad (\mathrm{SD} = 143.18).
\end{aligned}$$

Biological overdispersion inflates the variance by a factor of $20{,}500 / 500 = 41$-fold (standard deviation $6.4$-fold larger than Poisson), illustrating why a Poisson Wald test dramatically overstates significance.

## Regimes, model breakdown and non-clinical scope

Negative-binomial GLM testing on raw counts with median-of-ratios or TMM size factors is well calibrated when most genes are *not* differentially expressed, replicates are independent biological units, and design factors (batch, lane, donor) are balanced across treatment groups. The framework breaks down when:
- **Global transcriptional amplification** occurs (e.g., c-Myc activation elevating total cellular mRNA per cell), violating the assumption that the median gene is invariant; only external spike-in controls normalized to cell count can resolve global shifts.
- **Alternative splicing** shifts isoform proportions without changing total gene counts, requiring transcript-level expectation-maximization (Kallisto/Salmon) or exon-junction modeling.
- **Zero-inflated or sparse single-cell UMI counts** violate bulk dispersion assumptions (covered in Module 8).

All expression counts, transcript lengths, and dispersion parameters in this module are synthetic-original instructional data. This module is strictly formative and non-clinical and does not constitute diagnostic transcriptome profiling, clinical biomarker validation, or therapeutic gene-signature qualification.
