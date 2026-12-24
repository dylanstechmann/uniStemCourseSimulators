# Single-Cell Count Matrices: PCA, Clustering & Batch-Effect Confounding

## Learning aims

Single-cell RNA sequencing (scRNA-seq) profiles gene expression across thousands to millions of individual cells, yielding a sparse $N \times G$ Unique Molecular Identifier (UMI) count matrix $X$. Unlike bulk RNA-seq, single-cell matrices are dominated by zeros (often $85\%$–$95\%$ zero entries due to low mRNA capture efficiency and low sequencing depth per cell), exhibit pronounced cell-to-cell library-size variation, and are acutely vulnerable to technical batch confounding. In this module we derive log-library-size normalization, Principal Component Analysis (PCA) via covariance eigendecomposition and Singular Value Decomposition (SVD), distance-metric geometry in clustering, and quantitative diagnostics for confounded experimental designs.

## Sparse count-matrix preprocessing and variance stabilization

For cell $i \in \{1, \dots, N\}$ and gene $g \in \{1, \dots, G\}$, let $U_{ig}$ be the observed UMI count and $L_i = \sum_{g=1}^{G} U_{ig}$ be the total UMI count in cell $i$. Standard preprocessing transforms raw counts into variance-stabilized log-normalized values:

$$Z_{ig} = \ln\!\left(1 + s \, \frac{U_{ig}}{L_i}\right),$$

where $s$ is a fixed scale factor (commonly $s = 10^{4}$, yielding counts per $10{,}000$ UMIs). Adding $1$ before taking the natural logarithm maps $U_{ig} = 0$ cleanly to $Z_{ig} = 0$ (preserving sparse matrix storage) while compressing extreme high-count variance so a handful of ribosomal or mitochondrial genes do not hijack Euclidean distances. After selecting Highly Variable Genes (HVGs)—genes whose dispersion significantly exceeds the mean-variance trend—each selected gene column is centered to zero mean ($\tilde{Z}_{ig} = Z_{ig} - \bar{Z}_g$) and optionally standardized to unit variance.

Quality-control (QC) filtering precedes dimensionality reduction: cells with anomalously low total UMIs or few detected genes often represent empty droplets, cells with abnormally high mitochondrial read fraction ($>10\%$–$20\%$, tissue-dependent) often indicate cytoplasmic mRNA leakage from ruptured membranes, and cells with extreme double-normal UMI counts may be multiplet droplets capturing two cells together.

## Derivation: PCA via SVD, variance explained, and confounding geometry

Let $\tilde{Z} \in \mathbb{R}^{N \times P}$ be the column-centered matrix of $N$ cells by $P$ highly variable genes. The sample gene-gene covariance matrix is

$$C = \frac{1}{N - 1} \tilde{Z}^\top \tilde{Z} \in \mathbb{R}^{P \times P}.$$

Principal Component Analysis seeks mutually orthogonal unit loading vectors $w_1, w_2, \dots, w_k \in \mathbb{R}^P$ sequentially maximizing the projected variance of cell scores $t_j = \tilde{Z} w_j$. Applying a Lagrange multiplier $\lambda_1$ to enforce $w_1^\top w_1 = 1$:

$$\begin{aligned}
\mathcal{L}(w_1, \lambda_1) &= w_1^\top C w_1 - \lambda_1 (w_1^\top w_1 - 1), \\
\nabla_{w_1} \mathcal{L} &= 2 C w_1 - 2 \lambda_1 w_1 = 0 \implies C w_1 = \lambda_1 w_1.
\end{aligned}$$

Thus the principal axes are the eigenvectors of $C$ ordered by decreasing eigenvalues $\lambda_1 \ge \lambda_2 \ge \cdots \ge \lambda_r \ge 0$, where $r = \mathrm{rank}(\tilde{Z}) \le \min(N - 1, P)$. Equivalently, taking the thin Singular Value Decomposition $\tilde{Z} = U \Sigma V^\top$ with singular values $\sigma_1 \ge \sigma_2 \ge \cdots \ge \sigma_r > 0$ avoids forming the huge $P \times P$ matrix $C$ directly:

$$\begin{aligned}
C &= \frac{1}{N - 1} V \Sigma^2 V^\top \implies \lambda_j = \frac{\sigma_j^2}{N - 1}, \\
\text{PC scores:}\quad T &= \tilde{Z} V = U \Sigma, \\
\text{Proportion of variance explained by PC } j:\quad \mathrm{PVE}_j &= \frac{\lambda_j}{\sum_{m=1}^{r} \lambda_m} = \frac{\sigma_j^2}{\sum_{m=1}^{r} \sigma_m^2}.
\end{aligned}$$

Once the top $d$ principal components (typically $d = 15$–$50$) compress noise while preserving major cell-state manifolds, graph-based clustering (Louvain or Leiden community detection on a $k$-nearest-neighbor graph in PC space) partitions cells into clusters by optimizing modularity $Q$:

$$Q = \frac{1}{2M} \sum_{i, j} \left(A_{ij} - \gamma \frac{k_i k_j}{2M}\right) \delta(c_i, c_j),$$

where $A_{ij}$ is the kNN edge weight, $k_i$ is node degree, $M$ is total graph weight, $\gamma$ is the resolution parameter, and $\delta(c_i, c_j) = 1$ iff cells $i$ and $j$ belong to the same cluster. Crucially, two-dimensional embeddings such as UMAP or t-SNE are **nonlinear neighborhood visualizations**: local neighborhoods are preserved approximately, whereas global distances between distant clusters and cluster visual areas are distorted and must not be used for quantitative distance inference.

### Linear confounding and rank deficiency

Suppose a single-cell experiment profiles two biological conditions (Condition A and Condition B) across two sequencing batches (Batch 1 and Batch 2). Consider the linear model for a gene's expression:

$$y_i = \beta_0 + \beta_{\mathrm{cond}} x_{i,\mathrm{cond}} + \beta_{\mathrm{batch}} x_{i,\mathrm{batch}} + \varepsilon_i.$$

If **every** Condition A cell is processed in Batch 1 ($x_{i,\mathrm{batch}} = 0$) and **every** Condition B cell is processed in Batch 2 ($x_{i,\mathrm{batch}} = 1$), then $x_{\mathrm{cond}} = x_{\mathrm{batch}}$ identically across all cells! The design matrix columns are perfectly collinear ($\mathrm{rank} = 2 < 3$), so only the sum $\beta_{\mathrm{cond}} + \beta_{\mathrm{batch}}$ is estimable. No computational batch-correction algorithm (Harmony, MNN, ComBat, or scVI) can recover $\beta_{\mathrm{cond}}$ uniquely from a completely confounded design: forcing batch alignment simply erases the biological condition difference alongside the batch shift!

## Fully worked example

Consider a synthetic single-cell experiment with $N = 101$ cells analyzed over a centered $P$-gene expression matrix whose first five singular values are $\sigma = [40,\; 20,\; 10,\; 10,\; 0]$ (all remaining singular values zero, total rank $4$).

1. **Eigenvalues of the sample covariance matrix ($N - 1 = 100$):**

$$\begin{aligned}
\lambda_1 &= \frac{40^2}{100} = 16.0, & \lambda_2 &= \frac{20^2}{100} = 4.0, \\
\lambda_3 &= \frac{10^2}{100} = 1.0, & \lambda_4 &= \frac{10^2}{100} = 1.0.
\end{aligned}$$

Total variance is $\sum \lambda_j = 16 + 4 + 1 + 1 = 22.0$.

2. **Variance explained by PC1 and cumulative variance of PC1 + PC2:**

$$\begin{aligned}
\mathrm{PVE}_1 &= \frac{16.0}{22.0} = 0.7273 \quad (72.73\%), \\
\mathrm{PVE}_{1+2} &= \frac{16.0 + 4.0}{22.0} = \frac{20.0}{22.0} = 0.9091 \quad (90.91\%).
\end{aligned}$$

3. **Single-cell log-normalization check:**
   A synthetic cell has total library size $L_i = 5{,}000$ UMIs and observed count $U_{ig} = 15$ UMIs for marker gene $g$. Using scale factor $s = 10{,}000$:

$$\begin{aligned}
\text{Normalized CP10K} &= 10{,}000 \times \frac{15}{5{,}000} = 30.0, \\
Z_{ig} &= \ln(1 + 30.0) = \ln(31.0) = 3.4340.
\end{aligned}$$

4. **Batch confounding diagnosis:**
   If PC1 ($72.7\%$ of total variance) separates Batch 1 (containing $100\%$ of treated cells) from Batch 2 (containing $100\%$ of control cells), the experiment is **structurally confounded**. Even though differential testing between the two clusters yields tiny $p$-values, neither biological effect nor technical shift is identifiable without replicated batches containing *both* conditions (balanced block design or biological/technical anchor samples shared across batches).

## Regimes, model breakdown and non-clinical scope

PCA + kNN graph clustering works reliably when cell types form distinct transcriptional states, batch factors are balanced across biological conditions, and downstream differential expression between conditions aggregates counts at the **biological-sample (pseudobulk)** level rather than treating thousands of correlated cells from one donor as independent replicates (which causes catastrophic pseudoreplication and false-positive $p$-values!). The workflow breaks down when:
- **Over-integration** merges genuinely distinct rare cell states across batches because shared anchors were misaligned.
- **Double-dipping** clusters cells on gene expression and then runs standard differential expression tests on the *same* genes between those data-derived clusters—yielding artificially small $p$-values even under pure noise because clustering itself maximized separation.
- **Continuous differentiation trajectories** are forcibly discretized into arbitrary clusters controlled by the Leiden resolution parameter $\gamma$.

All single-cell counts, singular values, and batch designs in this module are synthetic-original teaching constructs. They are strictly formative and non-clinical and must not be used for clinical cellular pathology classification, hematologic diagnostic immunophenotyping, or patient stratification.
