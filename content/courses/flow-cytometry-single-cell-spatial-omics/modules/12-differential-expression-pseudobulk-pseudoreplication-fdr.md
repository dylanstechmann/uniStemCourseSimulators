# Differential Expression in Single-Cell Experiments: Pseudobulk vs Cell-Level Pseudoreplication & FDR

## Learning aims

Arguably the single most widespread statistical error in published single-cell literature is **cell-level pseudoreplication**: comparing $2{,}000$ cells pooled from $4$ treated donors against $2{,}000$ cells pooled from $4$ vehicle donors using a cell-level Wilcoxon rank-sum test or cell-level hurdle model that treats all $4{,}000$ cells as statistically independent observations! Because cells extracted from the same biological donor share identical genetics, tissue microenvironment, dissociation timing, and library-preparation batch, their expression values exhibit positive **intraclass correlation ($\rho > 0$)**. Ignoring donor clustering inflates test statistics drastically and routinely generates **thousands of false-positive "differentially expressed genes" at nominal $p < 10^{-20}$ even under complete null permutations**!

This module derives multi-donor single-cell differential expression (DE) rigorously from hierarchical mixed-model statistics: Kish's **design effect (variance inflation factor)** $\mathrm{DEFF} = 1 + (m - 1)\rho$, effective independent sample size $n_{\mathrm{eff}} = n m / \mathrm{DEFF}$ and test-statistic inflation $\sqrt{\mathrm{DEFF}}$, **pseudobulk count aggregation** (summing raw UMIs per cell type per biological replicate before Negative Binomial GLM testing via edgeR/DESeq2-style frameworks), $\log_2$ fold changes, **Benjamini–Hochberg (BH) False Discovery Rate (FDR)** $q$-value adjustment across $G$ genes, and why adding biological donors beats deeply sequencing extra cells from the same few donors.

Every donor count, intraclass correlation, fold change, and FDR $q$-value in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical trial biostatistics, zero patient-biomarker validation, and zero FDA, IRB, or academic credentialing claims.

## Why cells from the same donor are NOT independent biological replicates

Consider a perturbation study profiling $n$ biological replicates (donors or independent animals/organoid batches) per condition, capturing $m$ cells of a target cell type (say, tissue-resident macrophages) from each donor. Express cell $j$'s normalized expression of gene $g$ inside donor $i$ through a random-intercept hierarchical model:

$$
Y_{ij} = \mu_g + u_i + \epsilon_{ij}, \qquad u_i \sim \mathcal{N}(0, \sigma_b^2), \qquad \epsilon_{ij} \sim \mathcal{N}(0, \sigma_w^2),
$$

where $\sigma_b^2$ is **between-donor biological + sample-prep variance** and $\sigma_w^2$ is **within-donor cell-to-cell + technical capture variance**. The **intraclass correlation coefficient (ICC)** $\rho \in [0, 1]$ measures the fraction of total variance shared among cells from the same donor:

$$
\rho = \frac{\sigma_b^2}{\sigma_b^2 + \sigma_w^2}.
$$

Even when donor-to-donor variability seems tiny—say $\rho = 0.05$ ($95\%$ of variance is within-donor cell noise and only $5\%$ is between donors)—pooling $m = 500$ cells per donor causes the donor-level error $u_i$ to add **coherently** across all $500$ cells rather than averaging out!

## Derivation: Design effect $\mathrm{DEFF}$, effective sample size, pseudobulk aggregation & BH-FDR

### 1. Exact variance of the pooled group mean and pseudoreplication inflation

For $n$ independent donors each contributing $m$ cells ($N = n m$ total cells per condition), the sample mean across all $N$ cells equals $\bar{Y} = \frac{1}{n}\sum_{i=1}^n \left(\mu_g + u_i + \bar{\epsilon}_i\right)$. Because donors are independent while cells within donor $i$ share $u_i$, the **true variance** of $\bar{Y}$ is:

$$
\mathrm{Var}_{\mathrm{true}}(\bar{Y}) = \frac{\sigma_b^2}{n} + \frac{\sigma_w^2}{n m} = \frac{\sigma_b^2 + \sigma_w^2}{n m}\left[1 + (m - 1)\rho\right].
$$

By contrast, a naive cell-level test pretending all $N = n m$ cells are independent assumes variance $\mathrm{Var}_{\mathrm{naive}}(\bar{Y}) = (\sigma_b^2 + \sigma_w^2) / (n m)$. The ratio of true variance to naive variance is Kish's **design effect ($\mathrm{DEFF}$)**:

$$
\mathrm{DEFF} = \frac{\mathrm{Var}_{\mathrm{true}}(\bar{Y})}{\mathrm{Var}_{\mathrm{naive}}(\bar{Y})} = 1 + (m - 1)\rho.
$$

Consequently, the **effective number of independent observations** is reduced to $n_{\mathrm{eff}} = (n m) / \mathrm{DEFF}$, and the naive cell-level $z$-statistic (or Wald ratio) is spuriously inflated by $\sqrt{\mathrm{DEFF}}$:

$$
n_{\mathrm{eff}} = \frac{n m}{1 + (m - 1)\rho}, \qquad \frac{|z_{\mathrm{naive}}|}{|z_{\mathrm{true}}|} = \sqrt{\mathrm{DEFF}} = \sqrt{1 + (m - 1)\rho}.
$$

Notice the asymptotic ceiling as $m \to \infty$ at fixed donor count $n$:

$$
\lim_{m \to \infty} n_{\mathrm{eff}} = \frac{n}{\rho}.
$$

Sequencing $10{,}000$ cells instead of $500$ cells from the *same* $n = 4$ donors cannot push true variance below $\sigma_b^2 / 4$; only recruiting **more independent biological donors $n$** increases statistical power for population-level perturbation inference!

### 2. Pseudobulk aggregation and $\log_2$ fold change

How do modern single-cell pipelines achieve well-calibrated type-I error? **Pseudobulk aggregation** sums the **raw integer UMI counts** of all cells belonging to cell type $c$ inside each independent biological replicate $i$:

$$
S_{g,i}^{(c)} = \sum_{j \in \mathcal{C}_{i,c}} X_{g,j}.
$$

Summing raw counts (rather than averaging log-normalized values!) preserves exact Negative Binomial count structure, naturally weights library depth, and reduces the dataset to one honest count vector per independent donor ($n$ replicates per arm). Standard bulk Negative Binomial GLM engines (DESeq2/edgeR/limma-voom) then estimate donor-level dispersion, adjust for donor covariates (`~ condition + sex + batch`), and compute effect sizes as **$\log_2$ fold change**:

$$
\log_2 \mathrm{FC}_g = \log_2\!\left(\frac{\bar{\mu}_{g,\mathrm{treat}}}{\bar{\mu}_{g,\mathrm{ctrl}}}\right).
$$

Squair et al. (2021) demonstrated systematically across multi-donor benchmark atlases that pseudobulk methods (and donor-level mixed-effects models) control empirical false discovery rates cleanly, whereas cell-level Wilcoxon, MAST, and NB tests without donor random effects produce massive false-discovery inflation heavily biased toward highly expressed genes!

### 3. Multiple-testing control via Benjamini–Hochberg (BH) FDR

Testing $G = 10{,}000\text{–}20{,}000$ genes simultaneously guarantees $500\text{–}1{,}000$ false positives at raw $p < 0.05$ under the global null. Rather than the overly conservative Bonferroni family-wise error rate ($\alpha / G$), transcriptomics controls the **False Discovery Rate (FDR)**—the expected fraction of rejected discoveries that are false nulls—via the **Benjamini–Hochberg (BH) procedure**. Sorting raw $p$-values ascending ($p_{(1)} \le p_{(2)} \le \dots \le p_{(G)}$), the BH-adjusted **$q$-value** at rank $k$ is:

$$
q_{(k)} = \min_{j \ge k}\!\left(\min\!\left(1,\ \frac{G}{j}\,p_{(j)}\right)\right).
$$

For an isolated rank-$k$ gene whose subsequent ratios $p_{(j)}G/j$ are all larger, this simplifies directly to $q_{(k)} = p_{(k)} G / k$. Crucially, a $q$-value threshold of $0.05$ means up to $5\%$ of the declared gene list are expected to be false discoveries—not that any individual gene has a $5\%$ chance of being false!

## Fully worked example

Evaluate five coupled synthetic pseudoreplication, pseudobulk, FDR, and experimental-design benchmarks:

1. **Design effect ($\mathrm{DEFF}$) and naive $z$-score inflation ($n = 4$ donors/group, $\rho = 0.050$):**
   With $m = 500$ cells per donor:
   $$
   \mathrm{DEFF} = 1 + (500 - 1)(0.050) = 1 + 24.95 = 25.950,
   $$
   inflating naive cell-level $z$-statistics by:
   $$
   \sqrt{\mathrm{DEFF}} = \sqrt{25.950} = 5.0941\ \mathrm{fold}.
   $$
   A purely null gene with true $|z_{\mathrm{true}}| = 1.0$ ($p = 0.32$, completely non-significant!) explodes to naive $|z_{\mathrm{naive}}| = 5.09$ ($p = 3.5 \times 10^{-7}$)! Doubling sequencing to $m = 1{,}000$ cells per donor at the same $\rho = 0.050$ nearly doubles the design effect:
   $$
   \mathrm{DEFF} = 1 + (1{,}000 - 1)(0.050) = 1 + 49.95 = 50.950.
   $$

2. **Pseudobulk $\log_2$ fold change:**
   Comparing mean pseudobulk normalized abundance $\bar{\mu}_{\mathrm{treat}} = 240.0\ \mathrm{CPM}$ against vehicle $\bar{\mu}_{\mathrm{ctrl}} = 60.0\ \mathrm{CPM}$:
   $$
   \log_2 \mathrm{FC} = \log_2\!\left(\frac{240.0}{60.0}\right) = \log_2(4.00) = 2.000.
   $$

3. **Benjamini–Hochberg FDR $q$-value:**
   Across $G = 12{,}000$ tested genes, rank-$15$ gene shows raw $p_{(15)} = 0.000250$ (with all higher ranks yielding larger adjusted values):
   $$
   q_{(15)} = \frac{(0.000250)(12{,}000)}{15} = \frac{3.00}{15} = 0.2000,
   $$
   failing an $\mathrm{FDR} < 0.05$ cutoff despite a superficially impressive raw $p = 0.00025$!

4. **Study design trade-off at fixed total budget ($6{,}000$ cells/arm, $\rho = 0.10$):**
   Design A profiles $3$ donors $\times 2{,}000$ cells/donor ($\mathrm{DEFF}_A = 1 + 1{,}999(0.10) = 200.9$, $n_{\mathrm{eff},A} = 6{,}000 / 200.9 = 29.866$). Design B profiles $12$ donors $\times 500$ cells/donor ($\mathrm{DEFF}_B = 1 + 499(0.10) = 50.9$, $n_{\mathrm{eff},B} = 6{,}000 / 50.9 = 117.88$). The ratio of effective sample sizes is:
   $$
   \frac{n_{\mathrm{eff},B}}{n_{\mathrm{eff},A}} = \frac{200.9}{50.9} = 3.9470\ \mathrm{fold},
   $$
   nearly quadrupling statistical efficiency at the exact same sequencing budget!

## Regimes and model breakdown

Pseudobulk differential expression protects against pseudoreplication yet still breaks down under four common experimental pathologies:

- **Complete batch–condition confounding (rank-deficient design matrix):** If all 4 aged donors were dissociated and sequenced on Monday (Batch 1) while all 4 young donors were processed on Friday (Batch 2), the indicator column for `condition` is linearly identical to `batch`. No GLM, Combat adjustment, or deep-learning integration can mathematically disentangle biology from batch! Always interleave conditions across processing days and multiplex donors within single droplet lanes (cell hashing / genetic demultiplexing).
- **Zero-power trap with $n = 1$ or $n = 2$ donors:** Pseudobulk accurately reflects the lack of biological degrees of freedom when $n \le 2$ per arm—returning zero significant hits rather than fabricating $p < 10^{-20}$ illusions. Exploratory single-donor atlases must be labeled strictly hypothesis-generating!
- **Within-cell-type subpopulation shifts vs. cell-intrinsic expression changes:** Summing across a broad cluster (e.g. all T cells) mixes genuine per-cell transcriptional regulation with compositional shifts in CD4/CD8 or naive/memory ratios inside that cluster. Sub-stratifying by validated cell states and inspecting cell-type abundance separately (e.g. Milo/propeller composition tests) resolves the ambiguity.
- **Very rare populations ($< 20$ cells per donor):** When a rare stem-cell niche yields only 5 cells per donor, pseudobulk sums remain extremely sparse and low-power; explicit donor-level generalized linear mixed models (GLMMs) or empirical Bayes shrinkage across matched donors can recover modest power while still respecting donor correlation structure.

All donor counts, ICC design effects, pseudobulk CPMs, and BH $q$-values in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical trial or diagnostic biomarker claims.
