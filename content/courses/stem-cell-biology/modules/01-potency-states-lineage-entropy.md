# Potency States, Shannon Lineage Entropy, and Functional Potency Criteria

**Course:** Stem Cell Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Operational Definitions of Stem-Cell Identity and Potency

A stem cell is defined functionally rather than by a static morphological snapshot or a single surface epitope. Two operational properties must hold simultaneously across serial divisions: **self-renewal** (the capacity to generate at least one daughter cell with an equivalent developmental potency state) and **differentiation potency** (the breadth of mature, lineage-restricted cell fates accessible to its clonal progeny). Because cell-fate commitment can be modeled probabilistically across clonal populations, developmental potency forms a strict hierarchy rather than a binary switch:

- **Totipotency:** The capacity of a single cell (such as the zygote and early blastomeres prior to compaction in placental mammals) to generate an entire fertile organism, encompassing both **embryonic** lineages (epiblast derivatives) and **extraembryonic** lineages (trophectoderm and primitive endoderm).
- **Pluripotency:** The capacity to differentiate into derivatives of all three embryonic germ layers—**ectoderm**, **mesoderm**, and **endoderm** (plus the germline in naive states)—while lacking autonomous capacity to reconstitute complete extraembryonic trophectoderm structures under standard developmental conditions.
- **Multipotency:** Restriction to multiple distinct cell types within a single tissue or germ-layer lineage family (for example, long-term hematopoietic stem cells generating myeloid and lymphoid blood lineages, or neural stem cells generating neurons, astrocytes, and oligodendrocytes).
- **Oligopotency and Unipotency:** Capacity restricted to a small set of closely related fates (such as bipotent megakaryocyte–erythroid progenitors) or a single differentiated cell type while retaining long-term self-renewal (such as spermatogonial stem cells or certain basal epithelial stem cells).

A foundational mistake in stem-cell analysis is conflating **marker expression** with **functional potency**. Transcription factors such as OCT4 (*POU5F1*), SOX2, and NANOG, or surface glycans/antigens, are necessary state correlates in specific contexts, yet promoter leakiness, stress-induced transcription, pseudogene transcripts, or heterogeneous protein half-lives can produce marker-positive cells that fail functional lineage tests. Conversely, transiently quiescent adult stem cells may downregulate proliferation-associated markers while retaining full multipotency. Consequently, potency is properly framed as a **clonal transition distribution** over accessible terminal states rather than a scalar fluorescence intensity.

## 2. Information-Theoretic Quantification: Shannon Lineage Entropy

To compare potency quantitatively across single-cell clones or synthetic developmental trajectories, let a single founder cell produce a clonal progeny distribution $\mathbf{p} = (p_1, p_2, \dots, p_K)$ across $K$ mutually exclusive, functional lineage outcomes (with $\sum_{i=1}^K p_i = 1$ and $p_i \ge 0$). The **Shannon lineage-state entropy** in bits is:

$$H(\mathbf{p}) = -\sum_{i=1}^{K} p_i \log_2(p_i),$$

using the standard continuity convention $0 \log_2(0) \equiv 0$. Two derived quantities sharpen biological interpretation:

1. **Effective Lineage Dimensionality ($K_{\text{eff}}$):** Exponentiating entropy yields the equivalent number of equiprobable fates:
   $$K_{\text{eff}} = 2^{H(\mathbf{p})}, \qquad 1 \le K_{\text{eff}} \le K.$$
   If a clone distributes progeny equally across $K = 4$ lineages ($\mathbf{p} = (0.25, 0.25, 0.25, 0.25)$), then $H = \log_2(4) = 2.00\text{ bits}$ and $K_{\text{eff}} = 4.00$. If the clone becomes heavily biased ($\mathbf{p} = (0.85, 0.05, 0.05, 0.05)$), entropy drops to $H = 0.869\text{ bits}$ and $K_{\text{eff}} = 1.83$, signaling lineage priming or partial commitment even though all four markers remain detectable at low frequency.
2. **Normalized Potency Index ($J$):** Dividing by the maximum possible entropy $\log_2(K)$ gives Pielou's evenness $J = H / \log_2(K) \in [0, 1]$, which measures how evenly a clone samples its accessible lineage repertoire independent of the total category count $K$ (for $K \ge 2$).

Information-theoretic metrics also expose **bulk-averaging artifacts**. Suppose an unfractionated culture contains a $50{:}50$ mixture of two strictly unipotent clones—clone A producing only lineage 1 ($\mathbf{p}_A = (1, 0)$) and clone B producing only lineage 2 ($\mathbf{p}_B = (0, 1)$). Each clone individually has $H(\mathbf{p}_A) = H(\mathbf{p}_B) = 0\text{ bits}$ (unipotent, $K_{\text{eff}} = 1$). Yet pooling both clones in bulk yields an ensemble distribution $\bar{\mathbf{p}} = (0.5, 0.5)$ with apparent bulk entropy $H(\bar{\mathbf{p}}) = 1.00\text{ bit}$. By **concavity of Shannon entropy**, the entropy of a population mixture always equals or exceeds the average single-clone entropy:

$$H\!\left(\sum_m w_m \mathbf{p}_m\right) \ge \sum_m w_m H(\mathbf{p}_m),$$

with equality only when every subclone shares the same fate distribution. The difference $\Delta H_{\text{mix}} = H(\bar{\mathbf{p}}) - \sum_m w_m H(\mathbf{p}_m)$ is the **Jensen–Shannon divergence** across subclones, quantifying clonal heterogeneity rather than single-cell multipotency.

## 3. Potency Hierarchy and Functional Discriminators

Because lineage entropy depends on the choice of $K$ terminal categories and sampling depth, rigorous potency classification pairs quantitative fate distributions with **hierarchical functional criteria**:

- **Differentiation breadth vs. persistence:** A transient progenitor may display broad short-term entropy ($H > 1\text{ bit}$) across one burst of divisions while losing stemness ($p_{\text{self-renewal}} = 0$). True stem-cell potency therefore couples nonzero lineage entropy with sustained self-renewal over multiple serial transfers or clonal generations.
- **Lineage-resolution sensitivity:** Partitioning a single lineage into $m$ sub-states artificially inflates $H$ by up to $\log_2(m)$ bits without adding germ-layer breadth. Quantitative comparisons require fixing a consistent fate taxonomy $\mathcal{F} = \{1, \dots, K\}$ across all compared clones.
- **Sampling bias at finite clone size $N_c$:** When a clone produces only $N_c$ sampled cells, the plug-in entropy estimator $\hat{H}$ exhibits a negative downward bias of approximately $\frac{K_+ - 1}{2 N_c \ln 2}$ bits (where $K_+$ is the number of populated states), because rare fates with $p_i \ll 1/N_c$ are frequently missed.

## 4. Worked Example: Synthetic Clone Potency and Mixture Deconvolution

Consider two synthetic stem-cell models scored over $K = 4$ canonical fate bins (ectoderm, mesoderm, endoderm, trophectoderm):

1. **Balanced pluripotent-like synthetic clone `SynthClone-1A`:** Progeny fractions are $\mathbf{p} = (0.32, 0.34, 0.34, 0.00)$ (zero trophectoderm contribution). Evaluating Shannon entropy:
   $$H = -\left[0.32\log_2(0.32) + 2(0.34)\log_2(0.34)\right] = -\left[0.32(-1.6439) + 0.68(-1.5564)\right] = 1.5844\text{ bits}.$$
   The effective lineage dimensionality is $K_{\text{eff}} = 2^{1.5844} = 2.999 \approx 3.00$ accessible lineages, while normalized evenness across all $K=4$ bins is $J = 1.5844 / 2.00 = 0.7922$.
2. **Mixture artifact check (`SynthMix-1B`):** Suppose a culture consists of $60\%$ lineage-restricted ectoderm clones $\mathbf{p}_1 = (1, 0, 0, 0)$ and $40\%$ mesoderm clones $\mathbf{p}_2 = (0, 1, 0, 0)$. The mean single-clone entropy is $0.60(0) + 0.40(0) = 0.00\text{ bits}$, whereas bulk pooling produces $\bar{\mathbf{p}} = (0.60, 0.40, 0, 0)$ with bulk entropy:
   $$H(\bar{\mathbf{p}}) = -\left[0.60\log_2(0.60) + 0.40\log_2(0.40)\right] = 0.9710\text{ bits}.$$
   The excess $\Delta H_{\text{mix}} = 0.9710\text{ bits}$ arises entirely from **inter-clonal mixing**, proving that bulk multi-lineage readout cannot substitute for clonal tracking.

## 5. Model Assumptions and Non-Operational Boundaries

Shannon lineage entropy treats terminal fate bins as discrete, mutually exclusive, and accurately assigned, and neglects differential proliferation or apoptosis rates between daughter lineages (which distort terminal clone proportions relative to initial commitment probabilities). All clones, parameters, and thresholds in this module are synthetic mathematical models; this reading provides no wet-lab culture protocol, clinical cell-therapy guidance, human dosing, or regulatory qualification criteria.
