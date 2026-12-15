# Quantitative Molecular Assays: qPCR Efficiency Bounds, RNA-seq Normalization, and ChIP-seq Enrichment

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Quantitative PCR (qPCR) Amplification Efficiency and Pfaffl Reconciliation

During exponential PCR amplification, double-stranded DNA target copy number $N(c)$ after $c$ cycles grows from initial template $N_0$ according to amplification efficiency $E \in [0, 1]$:

$$N(c) = N_0 (1 + E)^c.$$

At a fixed fluorescence threshold $N_{\text{thresh}}$, the quantification cycle $C_q$ satisfies $N_{\text{thresh}} = N_0 (1 + E)^{C_q}$, which linearizes across a serial dilution of template concentration $D$ (for example, $10$-fold dilutions):

$$C_q = -\frac{1}{\log_{10}(1 + E)} \log_{10}(D) + \text{const} \implies E = 10^{-1 / \text{slope}} - 1.$$

An ideal doubling reaction ($E = 1.00$, amplification factor $2.00$) yields $\text{slope} = -1 / \log_{10}(2) = -3.3219$ cycles per decade. A steeper negative slope (e.g., $-4.43$) indicates reduced efficiency ($E < 1$), which breaks the naive **$2^{-\Delta\Delta C_q}$ (Livak)** assumption.

To compute relative expression fold-change between a perturbed condition and control without assuming $E = 1.00$, use the **efficiency-corrected Pfaffl equation** with $\Delta C_q = C_{q,\text{pert}} - C_{q,\text{ctrl}}$:

$$\text{FC}_{\text{Pfaffl}} = \frac{(1 + E_{\text{target}})^{-\Delta C_{q,\text{target}}}}{(1 + E_{\text{ref}})^{-\Delta C_{q,\text{ref}}}}.$$

Note the sign convention: if perturbation *represses* a target, $C_{q,\text{pert}} > C_{q,\text{ctrl}}$, so $\Delta C_{q,\text{target}} > 0$ and $(1 + E_{\text{target}})^{-\Delta C_{q,\text{target}}} < 1$. Crucially, qPCR relies on an internal reference gene assumed invariant across perturbation ($\Delta C_{q,\text{ref}} \approx 0$). If the perturbation alters global transcription or reference-gene stability, $\text{FC}_{\text{Pfaffl}}$ is biased!

## 2. RNA-seq Normalization: TPM Compositionality vs. DESeq2 Median-of-Ratios

Short-read RNA-seq counts fragments $k_{g,s}$ mapped to gene $g$ of effective length $L_g$ (in kilobases) in sample $s$. **Transcripts Per Million (TPM)** normalizes first for gene length (reads per kilobase, $\text{RPK}_{g,s} = k_{g,s} / L_g$) and then scales each sample so all genes sum to $10^6$:

$$\text{TPM}_{g,s} = 10^6 \cdot \frac{k_{g,s} / L_g}{\sum_{j} (k_{j,s} / L_j)}.$$

While TPM enables within-sample comparison of molar transcript proportions across genes of different lengths, **TPM is strictly compositional** ($\sum_g \text{TPM}_{g,s} = 10^6$)! If one highly expressed transcript surges massively upon perturbation (or if total mRNA per cell drops globally), unchanged housekeeping transcripts drop in TPM without any change in absolute molecule count.

To compare absolute-like expression across samples without compositional bias (assuming most genes are not differentially expressed), **DESeq2 median-of-ratios size-factor normalization** computes for each gene $g$ its geometric mean count across samples $G_g = \left(\prod_{s=1}^{M} k_{g,s}\right)^{1/M}$ (for genes with $G_g > 0$) and defines sample $s$'s size factor as:

$$s_s = \text{median}_{g:\, G_g > 0}\!\left(\frac{k_{g,s}}{G_g}\right), \qquad \tilde{k}_{g,s} = \frac{k_{g,s}}{s_s}.$$

Because the median resists outlier spikes in a minority of highly regulated genes, size-factor normalization avoids the compositional artifact of TPM/CPM when a few transcripts dominate library depth.

## 3. ChIP-seq IP/Input Enrichment Ratios and Background Bias

Chromatin immunoprecipitation sequencing (ChIP-seq) estimates protein–DNA occupancy at genomic window $w$ by comparing immunoprecipitated counts ($k_{\text{IP},w}$, library total $N_{\text{IP}}$) against sheared chromatin input control ($k_{\text{in},w}$, library total $N_{\text{in}}$):

$$E_w = \frac{k_{\text{IP},w} / N_{\text{IP}}}{k_{\text{in},w} / N_{\text{in}}}.$$

Comparing IP against matched input is mandatory because open chromatin, GC bias, and copy-number amplifications elevate $k_{\text{in},w}$ independently of protein binding! Even with input normalization, ChIP enrichment measures *relative* cross-linking signal across loci rather than absolute fractional occupancy ($0$ to $1$) without spike-in calibration.

## 4. Worked Example: Pfaffl vs. Naive qPCR, TPM Compositionality, and DESeq2 Size Factors

Consider a synthetic assay reconciliation dataset `SynthAssay-13A`.

1. **qPCR efficiency error:** A target amplicon exhibits standard-curve slope $-4.435$, giving efficiency $E_{\text{target}} = 10^{1/4.435} - 1 = 0.680$ ($1 + E_{\text{target}} = 1.680$). A perturbation yields $\Delta C_{q,\text{target}} = +7.00$ while an ideal reference gene ($E_{\text{ref}} = 1.00$) has $\Delta C_{q,\text{ref}} = 0.00$.
   - Efficiency-corrected Pfaffl fold-change: $(1.680)^{-7.00} = 0.02652$ ($37.7\times$ repression).
   - Naive $2^{-\Delta\Delta C_q}$ ($E=1$ assumed): $2^{-7.00} = 0.007813$ ($128\times$ repression)—a $3.39\times$ systematic distortion!
2. **TPM vs. DESeq2 size factor:** Suppose two samples $S_1, S_2$ have raw counts across three genes `(A, B, C)` of `(100, 200, 100)` in $S_1$ and `(100, 200, 1700)` in $S_2$ (all equal length $L = 1\text{ kb}$).
   - In TPM, gene A drops from $100 / 400 \times 10^6 = 250000\text{ TPM}$ in $S_1$ to $100 / 2000 \times 10^6 = 50000\text{ TPM}$ in $S_2$ (an apparent $5$-fold downregulation!).
   - In DESeq2 median-of-ratios, geometric means are $G_A = 100$, $G_B = 200$, $G_C = \sqrt{170000} = 412.31$. Ratios for $S_1$ are $(1.00, 1.00, 0.2425) \implies s_1 = 1.00$; ratios for $S_2$ are $(1.00, 1.00, 4.123) \implies s_2 = 1.00$. Normalized counts for genes A and B stay exactly $(100, 200)$ in both samples!
3. **ChIP-seq enrichment:** At locus $w$, $k_{\text{IP},w} = 180$ out of $N_{\text{IP}} = 1.50 \times 10^7$ reads, and $k_{\text{in},w} = 60$ out of $N_{\text{in}} = 2.00 \times 10^7$ reads. Normalized fractions are $12.0 \times 10^{-6}$ vs. $3.0 \times 10^{-6}$, giving $E_w = 4.00$-fold enrichment.

## 5. Model Assumptions and Non-Operational Boundaries

Pfaffl calculations assume constant amplification efficiency across both control and perturbed cycle ranges, DESeq2 size factors break down when $> 50\%$ of genes shift unidirectionally (requiring exogenous spike-in controls), and ChIP enrichment ignores epitope masking or formaldehyde cross-linking bias. All read counts and cycle numbers are synthetic mathematical examples; no clinical diagnostic PCR cutoffs, sequencing library protocols, or reagent recipes are provided.
