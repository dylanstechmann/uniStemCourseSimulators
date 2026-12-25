# Single-Cell Multi-Omics (RNA + ATAC) Joint Latent Factorization, Sparsity Dropout & Modality-Alignment Pitfalls

## Learning aims

Measuring mRNA expression (scRNA-seq) and chromatin accessibility (scATAC-seq) simultaneously within the same single nucleus bridges cis-regulatory enhancer opening directly to downstream transcriptional output—revealing lineage priming, cell-type-specific aging drift, and regulatory rewiring invisible to bulk tissue assays. Yet joint single-cell multi-omics faces extreme mathematical challenges that standard bulk PCA or scRNA pipelines fail to address: because each diploid nucleus possesses only two physical copies of every genomic DNA locus, scATAC peak matrices are $95\%$ to $99\%$ zeros, creating severe Poisson sampling dropout and nearly binary counts alongside dense, overdispersed RNA UMI counts. In this module we derive Poisson dropout probabilities and matrix sparsity scaling, formulate Term Frequency–Inverse Document Frequency (TF-IDF) normalization for sparse peak matrices, compute Weighted Nearest Neighbor (WNN) cell-specific modality weights and joint non-negative matrix factorization (NMF) reconstruction variance explained, and diagnose two fundamental integration pitfalls: asynchronous chromatin-priming lag and over-aggressive cross-modality alignment.

## Asymmetric statistical structure of paired scRNA-seq and scATAC-seq matrices

Consider $N_{\mathrm{cells}}$ nuclei profiled simultaneously across $G$ genes ($X_{\mathrm{RNA}} \in \mathbb{R}_{\ge 0}^{G \times N_{\mathrm{cells}}}$) and $P$ accessible chromatin peaks ($X_{\mathrm{ATAC}} \in \mathbb{R}_{\ge 0}^{P \times N_{\mathrm{cells}}}$). The two data modalities obey markedly different physical ceilings:
- **scRNA-seq counts:** An actively transcribed gene can generate dozens to thousands of cytoplasmic or nuclear mRNA molecules per cell, providing continuous dynamic range over three to four orders of magnitude after UMI deduplication and variance-stabilizing normalization.
- **scATAC-seq peak counts:** Regardless of how open an enhancer is, a diploid nucleus contains at most $2$ homologous chromosomes ($2$ accessible alleles, or $4$ in G2/M phase). Most accessible loci produce $0$, $1$, or $2$ captured fragments per cell, resulting in extreme matrix sparsity ($\ge 95\%$ zeros) where the absence of a read at an enhancer in a single cell reflects random capture failure ("technical dropout") far more often than genuine heterochromatin closure.

Because $P$ (often $50{,}000$–$200{,}000$ peaks) dwarfs $G$ (typically $2{,}000$–$5{,}000$ highly variable genes) while carrying far lower counts per feature, naive concatenation $[X_{\mathrm{RNA}};\,X_{\mathrm{ATAC}}]$ allows one modality's noise variance to overwhelm the other unless each layer is properly rescaled and fused through modality-aware latent factorization or graph weighting.

## Derivation: Poisson dropout, TF-IDF weighting, WNN modality fusion, and joint NMF reconstruction

### 1. Matrix sparsity and Poisson single-cell dropout probability

For a sparse peak-by-cell count matrix containing $N_{\mathrm{nz}}$ nonzero entries across $N_{\mathrm{cells}}$ cells and $P$ peaks, global matrix sparsity is:

$$\begin{aligned}
S_{\mathrm{mat}} &= 1 - \frac{N_{\mathrm{nz}}}{N_{\mathrm{cells}}\,P}.
\end{aligned}$$

At the level of an individual open regulatory peak whose expected captured fragment count in a cell of a given lineage is $\mu > 0$, modeling random Tn5 fragmentation and library recovery as a Poisson process $K \sim \mathrm{Poisson}(\mu)$ yields the exact technical zero-count (dropout) probability:

$$\begin{aligned}
P_{\mathrm{dropout}}(\mu) &= P(K = 0 \mid \mu) = \exp(-\mu).
\end{aligned}$$

Even when an enhancer is genuinely $100\%$ open in every cell of a lineage, a typical single-cell mean capture rate of $\mu = 0.25$ fragments per cell leaves $\exp(-0.25) = 77.88\%$ of cells with an apparent count of zero! Consequently, single-cell ATAC correlation analysis must pool over metacells, latent SVD/LSI components, or chromVAR motif aggregates rather than correlating raw binary single-cell vectors directly.

### 2. TF-IDF transformation and Latent Semantic Indexing (LSI) for scATAC-seq

To up-weight rare cell-type-specific enhancers while down-weighting constitutively open housekeeping promoters (which appear accessible in nearly every nucleus), scATAC pipelines adapt Term Frequency–Inverse Document Frequency (TF-IDF) scaling from information retrieval prior to truncated Singular Value Decomposition (termed Latent Semantic Indexing, LSI). For peak $i$ in cell $j$ with raw count $c_{ij}$ and total accessibility $C_j = \sum_{i'=1}^{P} c_{i'j}$:

$$\begin{aligned}
\mathrm{TF}_{ij} &= \frac{c_{ij}}{C_j}, \qquad \mathrm{IDF}_i = \ln\!\left(1 + \frac{N_{\mathrm{cells}}}{n_i}\right), \\
\mathrm{TF\text{-}IDF}_{ij} &= \mathrm{TF}_{ij} \cdot \mathrm{IDF}_i,
\end{aligned}$$

where $n_i$ is the number of cells in which peak $i$ is detected ($c_{ij} > 0$). A constitutive promoter open in $n_i = 9{,}000$ of $10{,}000$ cells receives $\mathrm{IDF} = \ln(2.11) = 0.747$, whereas a lineage-defining distal enhancer open in just $n_i = 200$ cells receives $\mathrm{IDF} = \ln(51) = 3.932$—more than $5$-fold stronger relative weight in the latent subspace! Crucially, because the first LSI component ($\mathrm{LSI}_1$) correlates almost perfectly with per-cell sequencing depth $C_j$, standard scATAC workflows discard $\mathrm{LSI}_1$ before clustering or UMAP projection.

### 3. Weighted Nearest Neighbor (WNN) per-cell modality weighting

Different cell states draw unequal discriminative information from RNA versus ATAC: for instance, closely related T-cell effector subsets may differ crisply in chromatin accessibility even when quiescent mRNA levels are noisy, whereas actively cycling progenitors separate sharply by transcriptional programs. Hao and colleagues formalized Weighted Nearest Neighbor (WNN) integration by scoring each cell $j$'s within-modality versus cross-modality nearest-neighbor prediction affinity $s_{\mathrm{RNA},j}$ and $s_{\mathrm{ATAC},j}$ and converting them via a softmax normalization into cell-specific modality weights summing to $1$:

$$\begin{aligned}
w_{\mathrm{RNA},j} &= \frac{\exp(s_{\mathrm{RNA},j})}{\exp(s_{\mathrm{RNA},j}) + \exp(s_{\mathrm{ATAC},j})} = \frac{1}{1 + \exp\!\big(-(s_{\mathrm{RNA},j} - s_{\mathrm{ATAC},j})\big)}, \\
w_{\mathrm{ATAC},j} &= 1 - w_{\mathrm{RNA},j}.
\end{aligned}$$

Notice that $w_{\mathrm{RNA},j}$ depends strictly on the affinity difference $s_{\mathrm{RNA},j} - s_{\mathrm{ATAC},j}$, allowing every single nucleus to trust whichever assay provides tighter local neighborhood predictability.

### 4. Shared latent matrix factorization (Joint NMF) and variance explained

Alternatively, coupled non-negative matrix factorization (Joint NMF, such as LIGER or MultiVI) decomposes normalized RNA and ATAC matrices using a **shared cell-factor loading matrix** $H \in \mathbb{R}_{\ge 0}^{K \times N_{\mathrm{cells}}}$ paired with modality-specific feature dictionaries $W_{\mathrm{RNA}}$ and $W_{\mathrm{ATAC}}$:

$$\begin{aligned}
\min_{W_{\mathrm{RNA}},\,W_{\mathrm{ATAC}},\,H \ge 0} &\; \left\| X_{\mathrm{RNA}} - W_{\mathrm{RNA}} H \right\|_F^2 + \gamma_{\mathrm{mod}}\left\| X_{\mathrm{ATAC}} - W_{\mathrm{ATAC}} H \right\|_F^2.
\end{aligned}$$

For any centered normalized target matrix $X$ with total Frobenius squared norm $\|X\|_F^2$ and low-rank reconstruction residual $\|E\|_F^2 = \|X - WH\|_F^2$, the fraction of variance captured by the $K$-dimensional latent regulatory program is:

$$\begin{aligned}
R_{\mathrm{var}}^2 &= 1 - \frac{\|X - W H\|_F^2}{\|X\|_F^2}.
\end{aligned}$$

## Fully worked example

Consider the synthetic paired multi-omics nucleus dataset `SynMO-6` ($N_{\mathrm{cells}} = 5{,}000$ cells for the sparsity audit and $10{,}000$ cells in the reference TF-IDF atlas):

1. **Poisson scATAC single-cell dropout probability:**
   - For a lineage-specific distal enhancer with expected capture rate $\mu = 0.25$ fragments per cell:

$$\begin{aligned}
P_{\mathrm{dropout}}(0.25) &= \exp(-0.25) = 0.778801 \quad (77.88\%\ \text{zero-count cells}).
\end{aligned}$$

   - Deepening sequencing to lift expected capture rate to $\mu = 0.60$ fragments per cell lowers technical dropout to $\exp(-0.60) = 0.548812$ ($54.88\%$), still leaving over half of genuinely accessible nuclei with zero counts!

2. **Matrix sparsity of a $5{,}000 \times 40{,}000$ scATAC peak matrix:**
   With $N_{\mathrm{cells}} \times P = 5{,}000 \times 40{,}000 = 200{,}000{,}000$ total entries and $N_{\mathrm{nz}} = 6{,}000{,}000$ nonzero peak counts:

$$\begin{aligned}
S_{\mathrm{mat}} &= 100\% \times \left(1 - \frac{6{,}000{,}000}{200{,}000{,}000}\right) = 100\% \times (1 - 0.0300) = 97.00\%.
\end{aligned}$$

3. **Inverse Document Frequency ($\mathrm{IDF}$) weight for a cell-type-specific enhancer:**
   In an atlas of $N_{\mathrm{cells}} = 10{,}000$ nuclei where a specific enhancer peak is accessible in $n_i = 200$ nuclei:

$$\begin{aligned}
\mathrm{IDF}_i &= \ln\!\left(1 + \frac{10{,}000}{200}\right) = \ln(1 + 50) = \ln(51) = 3.9318.
\end{aligned}$$

4. **WNN softmax modality weight for RNA versus ATAC:**
   For a cycling progenitor nucleus reporting prediction affinities $s_{\mathrm{RNA}} = 2.40$ and $s_{\mathrm{ATAC}} = 1.20$ ($\Delta s = 1.20$):

$$\begin{aligned}
w_{\mathrm{RNA}} &= \frac{1}{1 + \exp(-1.20)} = \frac{1}{1 + 0.301194} = 0.768525 \quad (76.85\%), \\
w_{\mathrm{ATAC}} &= 100\% - 76.85\% = 23.15\%.
\end{aligned}$$

5. **Joint NMF variance explained:**
   When a rank-$K$ joint factorization reduces total squared Frobenius norm $\|X\|_F^2 = 500.0$ to residual norm $\|X - WH\|_F^2 = 110.0$:

$$\begin{aligned}
R_{\mathrm{var}}^2 &= 100\% \times \left(1 - \frac{110.0}{500.0}\right) = 100\% \times (1 - 0.220) = 78.00\%.
\end{aligned}$$

## Regimes, model breakdown and non-clinical scope

TF-IDF, WNN, and joint NMF resolve paired multi-omics cleanly on well-matched tissues, yet fail sharply in three real biological and analytical regimes:
- **Asynchronous chromatin priming lag:** During differentiation or stress adaptation, pioneer transcription factors open distal enhancers **hours to days before** RNA polymerase II initiates transcription at the linked target promoter. Naive simultaneous peak-to-gene correlation or over-constrained alignment treats this true biological phase lag as noise, erasing regulatory causality unless modeled explicitly with pseudotime lags or chromatin-velocity frameworks.
- **Unpaired CCA / Harmony over-correction and compositional distortion:** When scRNA and scATAC are generated on separate (unpaired) aliquots whose cell-type proportions differ—for instance, an aged tissue enriched for infiltrating immune cells present in RNA but depleted during harsh nuclear isolation for ATAC—forcing complete distributional alignment via canonical correlation analysis (CCA) or aggressive batch integration maps absent cell states onto unrelated lineages, creating hallucinated cis-regulatory links!
- **Ambient RNA / nuclear barcode doublets and gene-activity proxy distortion:** Constructing "gene activity scores" by summing ATAC reads over promoters and gene bodies ignores long-range distal enhancers looping across $50$–$500\ \mathrm{kb}$, while ambient nuclear soup and heterotypic doublets generate spurious hybrid RNA+ATAC states unless removed with dedicated doublet callers.

All matrices, affinities, and count statistics for `SynMO-6` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no university credit, contains zero actionable wet-lab nuclei-isolation or microfluidic barcoding protocols, and makes strictly zero clinical, diagnostic, or therapeutic claims.
