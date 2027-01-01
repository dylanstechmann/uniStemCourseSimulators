# Dimensionality Reduction (PCA, k-NN Graphs, Leiden/Louvain Clustering) & Over-Clustering Diagnostics

## Learning aims

Even after restricting a single-cell dataset to $p = 2{,}000$ Highly Variable Genes (HVGs), every cell lives as a noisy point in a $2{,}000$-dimensional Euclidean space where the **curse of dimensionality** causes pairwise distances between random cells to concentrate tightly around a single value. Modern single-cell clustering solves this geometric bottleneck through a three-stage pipeline: (1) linear **Principal Component Analysis (PCA)** compressing $2{,}000$ noisy gene axes onto $d \approx 15\text{–}50$ high-signal orthogonal axes; (2) building a sparse **$k$-Nearest Neighbor ($k$-NN) / Shared Nearest Neighbor (SNN)** cell graph in PC space; and (3) partitioning that graph into cell communities by optimizing **modularity** via the **Leiden** algorithm, followed by 2D **UMAP** or **t-SNE** strictly for qualitative visualization.

This module formalizes each stage mathematically and exposes its pervasive failure modes: exact PCA variance ratios and the **Marchenko–Pastur random-matrix noise ceiling** $\lambda_+ = \sigma^2(1 + \sqrt{p/n})^2$ separating signal PCs from pure noise, SNN **Jaccard edge weights**, the Reichardt–Bornholdt / Newman–Girvan **modularity objective** $Q$ and resolution scaling $\gamma$, why **Leiden** repairs Louvain's disconnected-community bug, **Silhouette** diagnostics for over-clustering, why UMAP distances cannot be read quantitatively, and the **double-dipping (post-clustering circular inference)** crisis.

Every eigenvalue, SNN Jaccard weight, modularity score, and silhouette value in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical pathology classification or diagnostic subtyping claims, and zero FDA, IRB, or academic credentialing claims.

## Linear signal compression vs. nonlinear 2D visualization

PCA projects the centered, standardized $n \times p$ HVG matrix $\mathbf{Z}$ ($n$ cells, $p$ HVGs) onto the top $d$ eigenvectors of the sample covariance matrix $\mathbf{C} = \frac{1}{n}\mathbf{Z}^T\mathbf{Z}$ (computed efficiently via truncated singular value decomposition $\mathbf{Z} = \mathbf{U}\mathbf{\Sigma}\mathbf{V}^T$). Because PCA is an exact orthogonal linear projection, Euclidean distances inside the retained $d$-dimensional PC subspace directly preserve global variance and allow principled separation of structured biology from isotropic measurement noise via random-matrix theory.

By contrast, **t-SNE** and **UMAP** construct nonlinear local neighborhood probability graphs and embed cells into 2D to minimize cross-entropy or KL divergence. While visually legible, both algorithms **heavily warp global geometry**: cluster diameters reflect local sample density rather than transcriptional heterogeneity, empty whitespace between distant clusters carries zero quantitative distance meaning, and random initialization seeds can flip relative cluster positions dramatically! Consequently, clustering, trajectory inference, and distance metrics must **always** run in PC/graph space—never on 2D UMAP coordinates!

## Derivation: Marchenko–Pastur noise edge, SNN Jaccard, modularity $Q$ & Silhouette score

### 1. Marchenko–Pastur upper eigenvalue bound for pure noise

Suppose an $n \times p$ standardized matrix $\mathbf{Z}$ ($p$ genes, $n$ cells, aspect ratio $\beta = p/n$) contains purely independent isotropic noise entries with mean $0$ and variance $\sigma^2$ (no biological clusters whatsoever!). Random-matrix theory (the **Marchenko–Pastur law**) proves that as $n, p \to \infty$ with fixed $\beta = p/n$, all eigenvalues of $\mathbf{C} = \frac{1}{n}\mathbf{Z}^T\mathbf{Z}$ remain strictly bounded above by the bulk edge:

$$
\lambda_+ = \sigma^2\left(1 + \sqrt{\frac{p}{n}}\right)^2 = \sigma^2\left(1 + \sqrt{\beta}\right)^2.
$$

Only principal components whose empirical eigenvalues cleanly exceed $\lambda_+$ carry statistically non-random correlated gene-module structure! Meanwhile, the fraction of total standardized variance ($\sum_{j=1}^p \lambda_j = p\sigma^2$) captured by the top $d$ PCs equals:

$$
f_{\mathrm{var}}(d) = \frac{\sum_{j=1}^{d}\lambda_j}{\sum_{j=1}^{p}\lambda_j}.
$$

### 2. Shared Nearest Neighbor (SNN) Jaccard edge weighting

In the retained $d$-dimensional PC space, each cell $i$ identifies its set $\mathcal{N}_k(i)$ of $k$ nearest neighbors (typically $k = 15\text{–}30$ under Euclidean or cosine distance). Because raw $k$-NN links can accidentally bridge across sparse density valleys, single-cell pipelines re-weight every candidate edge $(i, j)$ by the **Jaccard similarity** of their shared neighborhoods:

$$
J(i, j) = \frac{|\mathcal{N}_k(i) \cap \mathcal{N}_k(j)|}{|\mathcal{N}_k(i) \cup \mathcal{N}_k(j)|} = \frac{s_{ij}}{2k - s_{ij}},
$$

where $s_{ij} = |\mathcal{N}_k(i) \cap \mathcal{N}_k(j)|$ is the number of mutual shared neighbors. Edges with $J(i, j)$ below a prune cutoff (e.g. $1/15$) are dropped, sharpening cluster boundaries against stray hub cells.

### 3. Modularity optimization ($Q$) and why Leiden outperforms Louvain

Given an undirected graph with adjacency weights $A_{ij}$, node degrees $k_i = \sum_j A_{ij}$, and total edge weight sum $2m = \sum_{ij} A_{ij}$, **Louvain** and **Leiden** partition cells into communities $\{c_i\}$ to maximize the resolution-scaled **modularity objective**:

$$
Q(\gamma) = \frac{1}{2m}\sum_{i,j}\left(A_{ij} - \gamma\,\frac{k_i k_j}{2m}\right)\delta(c_i, c_j) = \sum_{C}\left[\frac{2 e_C}{2m} - \gamma\left(\frac{K_C}{2m}\right)^2\right],
$$

where $e_C$ is total internal edge weight inside community $C$, $K_C = \sum_{i \in C} k_i$ is the sum of degrees of nodes in $C$, and $\gamma > 0$ is the **resolution parameter**. Raising $\gamma$ penalizes large community degree sums more heavily, splitting broad cell types into progressively finer subclusters!

Crucially, Traag, Waltman, and van Eck proved that **Louvain** can leave **badly connected or even completely disconnected communities** when removing a central bridge node during greedy node moves splits a community into two islands. **Leiden** adds an explicit **refinement phase** before graph aggregation that guarantees every identified cluster forms a well-connected subnetwork and converges monotonically to tighter partitions.

### 4. Silhouette width and over-clustering diagnostics

For any cell $i$ assigned to cluster $C$, let $a_i$ be its mean PC distance to all other cells inside $C$, and let $b_i$ be its smallest mean PC distance to any *other* cluster $C' \neq C$. The **Silhouette coefficient** $s_i \in [-1, +1]$ equals:

$$
s_i = \frac{b_i - a_i}{\max(a_i, b_i)}.
$$

Well-separated compact clusters exhibit $s_i \to +1$; cells sitting along an arbitrary artificial split carved straight through a homogeneous cloud exhibit $a_i \approx b_i$, collapsing $s_i \to 0$! Checking mean Silhouette width and bootstrap cluster stability (Adjusted Rand Index across subsamples) across a sweep of $\gamma$ prevents cranking resolution blindly until noise fractures into meaningless "substates."

## Fully worked example

Evaluate five coupled synthetic PCA, SNN, Leiden modularity, and Silhouette benchmarks:

1. **Marchenko–Pastur pure-noise eigenvalue ceiling ($\lambda_+$) for $p = 2{,}000$ HVGs ($\sigma^2 = 1.00$):**
   In an $n = 8{,}000$-cell dataset ($\beta = 2{,}000 / 8{,}000 = 0.250$):
   $$
   \lambda_+ = (1.00)\left(1 + \sqrt{0.250}\right)^2 = (1.50)^2 = 2.250.
   $$
   In a smaller $n = 2{,}000$-cell subset ($\beta = 2{,}000 / 2{,}000 = 1.00$), finite-sample noise broadens the bulk edge sharply to:
   $$
   \lambda_+ = (1.00)\left(1 + \sqrt{1.00}\right)^2 = (2.00)^2 = 4.000,
   $$
   explaining why small datasets cannot reliably resolve weak PCs that stand out cleanly in large atlases!

2. **SNN Jaccard edge weight ($J$):**
   Two cells each have $k = 20$ nearest neighbors and share $s = 12$ neighbors in common ($|\mathcal{N}_1 \cup \mathcal{N}_2| = 20 + 20 - 12 = 28$):
   $$
   J = 100 \times \frac{12}{28} = 42.857\%.
   $$

3. **Community modularity contribution ($Q_C$) at $\gamma = 1.00$:**
   In an unweighted graph with $m = 500$ total edges ($2m = 1{,}000$), a community $C$ contains $e_C = 180$ internal edges ($2e_C = 360$) and total node degree sum $K_C = 400$:
   $$
   Q_C = \frac{360}{1{,}000} - (1.00)\left(\frac{400}{1{,}000}\right)^2 = 0.360 - 0.160 = 0.2000.
   $$

4. **Single-cell Silhouette width ($s_i$):**
   A T cell exhibits mean intra-cluster PC distance $a_i = 3.20$ and nearest neighboring B-cell cluster distance $b_i = 8.00$:
   $$
   s_i = \frac{8.00 - 3.20}{8.00} = \frac{4.80}{8.00} = 0.6000.
   $$

5. **Top-PC explained variance share ($f_{\mathrm{var}}$):**
   When the top $15$ PCs above $\lambda_+$ sum to $\sum_{j=1}^{15}\lambda_j = 630.0$ out of total standardized variance $2{,}000.0$ across $2{,}000$ HVGs:
   $$
   f_{\mathrm{var}}(15) = 100 \times \frac{630.0}{2{,}000.0} = 31.50\%,
   $$
   with the remaining $68.5\%$ distributed largely across Poisson/NB sampling noise in the trailing $1{,}985$ noise components!

## Regimes and model breakdown

Graph clustering and embedding pipelines harbor four major inferential traps:

- **Post-clustering circular inference ("double-dipping"):** If an analyst clusters a purely homogeneous null Gaussian cloud into two halves at high $\gamma$ and then runs a standard Wilcoxon or $t$-test comparing cluster 1 vs. cluster 2 on the *exact same expression matrix*, the test yields astronomically tiny false-positive $p$-values ($p < 10^{-50}$) simply because the clustering algorithm explicitly separated cells along maximal gene differences! Validating novel subclusters requires **independent held-out validation data**, **count-splitting**, or **selective-inference corrections**, never naive marker $p$-values on the clustering genes!
- **Modularity resolution limit:** Classical modularity ($\gamma = 1$) cannot resolve genuinely distinct rare cell types whose internal edge count falls below $\sqrt{m/2}$, merging rare $0.2\%$ progenitors into abundant neighbors unless $\gamma$ is raised locally or subclustering is performed within parent lineages.
- **Over-interpreting continuous gradients as discrete clusters:** Differentiating trajectories, metabolic gradients, and spatial zonation (such as periportal-to-pericentral liver hepatocytes) vary continuously along manifolds; forcing Leiden to chop a smooth continuum into 6 discrete clusters creates arbitrary boundary labels.
- **Batch-driven clustering:** When donor or library-prep batches differ strongly across the top PCs, SNN edges connect cells by processing date rather than biology unless batch integration (Harmony / reciprocal PCA / scVI) or donor-aware modeling is applied carefully without erasing genuine cohort differences!

All eigenvalues, Jaccard weights, modularity sums, and silhouette numbers in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical diagnostic or cell-classification claims.
