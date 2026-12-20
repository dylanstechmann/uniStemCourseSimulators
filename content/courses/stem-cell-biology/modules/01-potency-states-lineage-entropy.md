# Potency States, Shannon Lineage Entropy, and Functional Potency Criteria

**Course:** Stem Cell Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Operational Definitions of Stem-Cell Identity and Potency

A stem cell is defined functionally rather than by a static morphology or single surface epitope. Two properties must hold across serial divisions: **self-renewal** (generating at least one daughter with equivalent potency) and **differentiation potency** (the breadth of lineage-restricted fates accessible to clonal progeny). Potency forms a strict hierarchy:

- **Totipotency:** Single-cell capacity (zygote and early pre-compaction blastomeres) to generate both **embryonic** (epiblast) and **extraembryonic** (trophectoderm, primitive endoderm) lineages.
- **Pluripotency:** Capacity to differentiate into all three embryonic germ layers—**ectoderm**, **mesoderm**, and **endoderm** (plus germline in naive states)—without autonomous extraembryonic trophectoderm reconstitution.
- **Multipotency:** Restriction to distinct cell types within one tissue family (e.g., hematopoietic stem cells generating myeloid and lymphoid lineages; neural stem cells generating neurons, astrocytes, and oligodendrocytes).
- **Oligopotency and Unipotency:** Restriction to a small fate subset (bipotent megakaryocyte–erythroid progenitors) or a single differentiated cell type with sustained self-renewal (spermatogonial or basal epithelial stem cells).

Conflating **marker expression** with **functional potency** is a classic error. Factors such as OCT4 (*POU5F1*), SOX2, and NANOG correlate with potency in specific contexts, yet promoter leakiness, stress transcription, pseudogene transcripts, or slow protein decay yield marker-positive cells lacking functional competence, whereas quiescent adult stem cells downregulate cycling markers while retaining full multipotency. Potency is therefore framed as a **clonal transition distribution** over terminal fates.

## 2. Information-Theoretic Quantification: Shannon Lineage Entropy

Let a single founder cell generate clonal progeny fractions $\mathbf{p} = (p_1, \dots, p_K)$ across $K$ mutually exclusive fates ($\sum_{i=1}^K p_i = 1$, $p_i \ge 0$). The **Shannon lineage-state entropy** in bits (with $0\log_2 0 \equiv 0$) is:

$$H(\mathbf{p}) = -\sum_{i=1}^{K} p_i \log_2(p_i).$$

Two derived metrics sharpen biological interpretation:
1. **Effective Lineage Dimensionality ($K_{\text{eff}}$):** $K_{\text{eff}} = 2^{H(\mathbf{p})} \in [1, K]$ gives the equivalent count of equiprobable fates. Uniform $K = 4$ potency gives $H = 2.00\text{ bits}$ ($K_{\text{eff}} = 4.00$), whereas biased $\mathbf{p} = (0.85, 0.05, 0.05, 0.05)$ drops to $H = 0.869\text{ bits}$ ($K_{\text{eff}} = 1.83$), flagging lineage priming even though all four fates appear at low frequency.
2. **Normalized Potency Index ($J$):** Pielou's evenness $J = H / \log_2(K) \in [0, 1]$ measures sampling balance independent of category count $K \ge 2$.

## 3. First-Principles Derivation: Shannon/von Neumann Entropy, KL Commitment Divergence, and Mixture Concavity

To establish rigorous bounds on lineage restriction, state correlation, and bulk-mixture bias, we derive four foundational identities from elementary convexity.

### 3.1 Gibbs' Inequality and Kullback–Leibler Commitment Divergence

For every $x > 0$, strict concavity of the natural logarithm implies $\ln x \le x - 1$, with equality if and only if $x = 1$. Consider two clonal fate distributions $\mathbf{p}$ and $\mathbf{q}$ supported over the same $K$ lineages (with $q_i > 0$ whenever $p_i > 0$). Defining the **Kullback–Leibler (KL) commitment divergence** in bits,

$$D_{\text{KL}}(\mathbf{p} \| \mathbf{q}) = \sum_{i=1}^{K} p_i \log_2\!\left(\frac{p_i}{q_i}\right),$$

we bound $-D_{\text{KL}}(\mathbf{p} \| \mathbf{q})$ using $\log_2(x) = \ln(x)/\ln 2$ and $\ln(q_i / p_i) \le q_i / p_i - 1$:

$$-D_{\text{KL}}(\mathbf{p} \| \mathbf{q}) = \frac{1}{\ln 2}\sum_{i:\,p_i>0} p_i \ln\!\left(\frac{q_i}{p_i}\right) \le \frac{1}{\ln 2}\sum_{i:\,p_i>0} p_i\left(\frac{q_i}{p_i} - 1\right) = \frac{1}{\ln 2}\left(\sum_{i:\,p_i>0} q_i - 1\right) \le 0.$$

Therefore $D_{\text{KL}}(\mathbf{p} \| \mathbf{q}) \ge 0$, with equality if and only if $\mathbf{p} = \mathbf{q}$. Setting $\mathbf{q}$ equal to the maximally plastic uniform distribution $\mathbf{u} = (1/K, \dots, 1/K)$ yields an exact **potency–commitment conservation law**:

$$D_{\text{KL}}(\mathbf{p} \| \mathbf{u}) = \sum_{i=1}^{K} p_i \log_2(K p_i) = \log_2(K) - H(\mathbf{p}) \implies H(\mathbf{p}) = \log_2(K) - D_{\text{KL}}(\mathbf{p} \| \mathbf{u}) \le \log_2(K).$$

Every bit lost from maximal lineage entropy $H_{\max} = \log_2(K)$ equals exactly one bit of KL commitment divergence gained relative to equipotent plasticity. More generally, when a stem cell transitions from an ancestral potency reference $\mathbf{q}$ (such as a balanced three-germ-layer pluripotent reference) to a lineage-biased progenitor distribution $\mathbf{p}$, $D_{\text{KL}}(\mathbf{p} \| \mathbf{q})$ quantifies the directed informational distance of commitment.

### 3.2 Von Neumann Lineage-State Entropy and Cross-Lineage Coherence

In single-cell multi-omic models, a stem cell's fate repertoire can be represented by a symmetric positive-semidefinite **fate-state density operator** $\rho \in \mathbb{R}^{K \times K}$ ($\rho = \rho^\top \succeq 0$, $\operatorname{Tr}(\rho) = 1$), with diagonal entries $\rho_{ii} = p_i$ (marginal fate occupancies) and off-diagonal entries $\rho_{ij}$ ($i \ne j$, cross-lineage co-expression). Diagonalizing $\rho = \mathbf{V}\boldsymbol{\Lambda}\mathbf{V}^\top$ with eigenvalues $\{\lambda_i\}_{i=1}^K$ ($\lambda_i \ge 0$, $\sum_i \lambda_i = 1$) defines the **von Neumann lineage entropy**:

$$S_{\text{vN}}(\rho) = -\operatorname{Tr}(\rho \log_2 \rho) = -\sum_{i=1}^{K} \lambda_i \log_2(\lambda_i).$$

For orthogonal lineages ($\rho$ diagonal), $\lambda_i = p_i$ and $S_{\text{vN}}(\rho) = H(\mathbf{p})$. For nonzero off-diagonal coupling, the **Schur–Horn theorem** gives $p_i = \sum_k V_{ik}^2 \lambda_k$ (a doubly stochastic average), so strict concavity of $-x\log_2 x$ implies:

$$S_{\text{vN}}(\rho) = \sum_{i=1}^{K} \sum_{k=1}^{K} V_{ik}^2 \left(-\lambda_k \log_2 \lambda_k\right) \le \sum_{i=1}^{K} \left(-p_i \log_2 p_i\right) = H(\mathbf{p}).$$

Coherent cross-lineage overlap therefore lowers true independent dimensionality below marginal entropy $H(\mathbf{p})$.

### 3.3 Exact Mixture Concavity and Finite-Clone Miller–Madow Bias

Pooling $M$ subclones with weights $w_m$ ($\sum_m w_m = 1$) and distributions $\mathbf{p}_m$ yields bulk distribution $\bar{\mathbf{p}} = \sum_m w_m \mathbf{p}_m$. Expanding the **Jensen–Shannon excess** $\Delta H_{\text{mix}} = H(\bar{\mathbf{p}}) - \sum_m w_m H(\mathbf{p}_m)$ gives:

$$\Delta H_{\text{mix}} = \sum_{m=1}^{M} w_m \sum_{i=1}^{K} p_{m,i}\log_2\!\left(\frac{p_{m,i}}{\bar{p}_i}\right) = \sum_{m=1}^{M} w_m D_{\text{KL}}(\mathbf{p}_m \| \bar{\mathbf{p}}) \ge 0,$$

with equality iff $\mathbf{p}_m = \bar{\mathbf{p}}$ for every active clone. Thus bulk entropy strictly overestimates clonal potency whenever restricted subclones coexist.

For a finite clone of $N_c$ sampled cells with multinomial frequencies $\hat{p}_i = n_i/N_c$, expanding $g(\hat{p}_i) = -\hat{p}_i \ln \hat{p}_i$ to second order around $p_i > 0$ using $g''(p_i) = -1/p_i$ and $\mathbb{E}[(\hat{p}_i - p_i)^2] = p_i(1 - p_i)/N_c$ yields the **Miller–Madow negative bias**:

$$\mathbb{E}[\hat{H}] \approx H(\mathbf{p}) - \frac{1}{2\ln 2}\sum_{i=1}^{K_+} \frac{1 - p_i}{N_c} = H(\mathbf{p}) - \frac{K_+ - 1}{2 N_c \ln 2},$$

where $K_+$ is the populated bin count, reflecting rare-fate dropout when $p_i \ll 1/N_c$.

## 4. Quantitative Scaling & Regime Comparison Table

The table below compares canonical potency tiers and bulk-mixture artifacts scored across a fixed $K = 4$ canonical fate taxonomy (ectoderm, mesoderm, endoderm, trophectoderm) against the uniform four-state reference $\mathbf{u}_4 = (0.25, 0.25, 0.25, 0.25)$.

| Biological / Model Regime | Accessible Bins $K_+$ | Typical $H(\mathbf{p})$ (bits) | Effective Fates $K_{\text{eff}} = 2^H$ | Commitment $D_{\text{KL}}(\mathbf{p}\|\mathbf{u}_4)$ (bits) | Mixture Excess $\Delta H_{\text{mix}}$ | Self-Renewal Requirement |
| --- | :---: | :---: | :---: | :---: | :---: | --- |
| Totipotent blastomere (uniform $K=4$) | 4 | $2.000$ | $4.00$ | $0.000$ | $0.000$ (clonal) | Transient in vivo; lineage-full |
| Balanced naive pluripotent clone | 3 | $1.585$ | $3.00$ | $0.415$ | $0.000$ (clonal) | Sustained serial self-renewal |
| Lineage-primed pluripotent clone | 3–4 (skewed) | $0.80\text{–}1.35$ | $1.74\text{–}2.55$ | $0.65\text{–}1.20$ | $0.000$ (clonal) | Sustained, elevated exit risk |
| Multipotent tissue stem cell (e.g., 2–3 sub-fates) | 2–3 (within 1 layer) | $1.00\text{–}1.58$ (sub-taxonomy) | $2.00\text{–}3.00$ | $\ge 0.415$ (in $K=4$) | $0.000$ (clonal) | Lifelong niche-coupled self-renewal |
| Unipotent stem cell (e.g., spermatogonial) | 1 | $0.000$ | $1.00$ | $2.000$ | $0.000$ (clonal) | Sustained single-fate renewal |
| 50:50 bulk pool of two unipotent clones | 2 (bulk only) | $1.000$ (bulk), $0.000$ (clonal) | $2.00$ (bulk), $1.00$ (clonal) | $1.000$ (bulk) | $+1.000\text{ bits}$ | Artifact: zero clonal multipotency |

## 5. Worked Example: Synthetic Clone Potency, KL Commitment, and Mixture Deconvolution

Consider two synthetic stem-cell models scored over $K = 4$ canonical fate bins (ectoderm, mesoderm, endoderm, trophectoderm):

1. **Balanced pluripotent-like synthetic clone `SynthClone-1A`:** Progeny fractions are $\mathbf{p} = (0.32, 0.34, 0.34, 0.00)$ (zero trophectoderm contribution). Evaluating Shannon entropy:
   $$H = -\left[0.32\log_2(0.32) + 2(0.34)\log_2(0.34)\right] = -\left[0.32(-1.6439) + 0.68(-1.5564)\right] = 1.5844\text{ bits}.$$
   The effective lineage dimensionality is $K_{\text{eff}} = 2^{1.5844} = 2.999 \approx 3.00$ accessible lineages, normalized evenness across $K=4$ bins is $J = 1.5844 / 2.00 = 0.7922$, and commitment divergence relative to the uniform four-state reference $\mathbf{u}_4$ is $D_{\text{KL}}(\mathbf{p} \| \mathbf{u}_4) = 2.0000 - 1.5844 = 0.4156\text{ bits}$.
2. **Mixture artifact check (`SynthMix-1B`):** Suppose a culture consists of $60\%$ lineage-restricted ectoderm clones $\mathbf{p}_1 = (1, 0, 0, 0)$ and $40\%$ mesoderm clones $\mathbf{p}_2 = (0, 1, 0, 0)$. The mean single-clone entropy is $0.60(0) + 0.40(0) = 0.00\text{ bits}$, whereas bulk pooling produces $\bar{\mathbf{p}} = (0.60, 0.40, 0, 0)$ with bulk entropy:
   $$H(\bar{\mathbf{p}}) = -\left[0.60\log_2(0.60) + 0.40\log_2(0.40)\right] = 0.9710\text{ bits}.$$
   The excess $\Delta H_{\text{mix}} = 0.9710\text{ bits}$ arises entirely from **inter-clonal mixing** ($0.60 D_{\text{KL}}(\mathbf{p}_1\|\bar{\mathbf{p}}) + 0.40 D_{\text{KL}}(\mathbf{p}_2\|\bar{\mathbf{p}}) = 0.60\log_2(1/0.60) + 0.40\log_2(1/0.40) = 0.9710\text{ bits}$), proving that bulk multi-lineage readout cannot substitute for clonal tracking.

## 6. Model Breakdown & Experimental Confounders

1. **Differential post-commitment proliferation and apoptosis:** Terminal clone fractions $p_i$ confound initial fate-commitment probability with subsequent lineage-specific cell-cycle speeds and death rates; a fast-dividing mesodermal lineage can dominate a clone even when initial commitment probabilities were balanced.
2. **Finite clone-size dropout and censoring:** At small clone sizes ($N_c \le 20$), the Miller–Madow bias $-\frac{K_+ - 1}{2 N_c \ln 2}$ and stochastic extinction of rare branches systematically underreport true potency breadth unless replicate clones are pooled *after* verifying clonal homogeneity.
3. **Taxonomy granularity inflation:** Subdividing one germ layer into $m$ transcriptional subclusters adds up to $\log_2(m)$ bits to $H(\mathbf{p})$ without expanding biological potency; cross-study comparisons require fixed, functionally validated fate ontologies.
4. **Transient marker persistence vs. functional competence:** Slow mRNA/protein decay, leaky reporters, or pseudogene transcripts (*POU5F1P* paralogs) can sustain apparent marker co-expression long after functional self-renewal ($p_{\text{self-renewal}} \to 0$) has been lost.
5. **Non-clinical and non-operational boundary:** All clones, probabilities, density matrices, and thresholds in this reading are original synthetic mathematical teaching models; no wet-lab culture recipe, clinical cell-therapy protocol, human dosing, or FDA/EMA regulatory qualification claim is made.
