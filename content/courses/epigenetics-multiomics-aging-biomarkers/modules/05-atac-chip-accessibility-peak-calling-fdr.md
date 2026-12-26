# ATAC-Seq & ChIP-Seq Chromatin Accessibility Modeling, Fragment-Length Periodicity, Peak-Calling & FDR Control

## Learning aims

Mapping open cis-regulatory DNA and histone modifications genome-wide requires turning short sequencing alignments from ATAC-seq (Assay for Transposase-Accessible Chromatin) and ChIP-seq (Chromatin Immunoprecipitation sequencing) into statistically calibrated peak calls while rejecting pervasive technical artifacts. Unlike bulk mRNA expression counts, chromatin profiling embeds direct structural signatures of nucleosome wrapping inside the paired-end fragment-length distribution itself, and its local background read density varies wildly across GC content, copy-number variation, open-chromatin bias, and collapsed genomic repeats. In this module we formalize Tn5 dimeric insertion geometry and nucleosomal fragment-length periodicity, compute library quality-control metrics (TSS enrichment score, FRiP, and NFR-to-mononucleosome ratio), derive local Poisson peak-calling $z$-scores against spatially adaptive background rates, and implement Benjamini–Hochberg false discovery rate (FDR) $q$-value control across tens of thousands of candidate regulatory peaks.

## Tn5 transposase geometry, fragment-length periodicity, and essential QC filters

In ATAC-seq, a hyperactive dimeric Tn5 transposase loaded with sequencing adapters simultaneously cleaves accessible DNA and ligates adapters ("tagmentation"). Because the two catalytic monomers within a Tn5 dimer cleave opposing DNA strands separated by $9\ \mathrm{bp}$, downstream bioinformatics pipelines adjust aligned read $5'$ cut sites by **$+4\ \mathrm{bp}$ on the forward (`+`) strand and $-5\ \mathrm{bp}$ on the reverse (`-`) strand** to center the true transposition midpoint prior to high-resolution transcription-factor footprinting.

Steric hindrance from the $147\ \mathrm{bp}$ histone octamer restricts Tn5 insertions to open nucleosome-depleted regions (NDRs) and internucleosomal linkers. Consequently, high-quality paired-end ATAC-seq libraries exhibit a diagnostic periodic **fragment-length histogram**:
1. **Nucleosome-free region (NFR) fragments ($< 100\ \mathrm{bp}$):** arise from pairs of Tn5 insertions inside open promoters and enhancers, peaking typically near $50$–$70\ \mathrm{bp}$ with fine $10.4\ \mathrm{bp}$ helical-pitch ripples.
2. **Mononucleosomal fragments ($180$–$247\ \mathrm{bp}$):** span exactly one protected nucleosome core plus flanking linker cuts.
3. **Dinucleosomal ($315$–$473\ \mathrm{bp}$) and trinucleosomal peaks:** decay geometrically at spacing equal to the nucleosome repeat length ($\mathrm{NRL} \approx 190\ \mathrm{bp}$).

Two pre-peak-calling filters are non-negotiable before computing any enrichment metric:
- **Mitochondrial DNA (`chrM`) removal:** Circular mitochondrial genomes lack nucleosomes completely and can absorb $20\%$ to $70\%$ of raw ATAC-seq reads in unoptimized nuclei preparations; retaining `chrM` inflates library size denominators and distorts normalization.
- **ENCODE blacklist & PCR duplicate filtering:** Collapsed pericentromeric satellite repeats attract artificially high multi-mapping coverage that mimics ultra-significant peaks even in naked genomic DNA controls, while PCR duplicates violate independent Poisson count statistics.

## Derivation: Library QC ratios, local Poisson peak-calling $z$-scores, and Benjamini–Hochberg FDR $q$-values

### 1. TSS enrichment score, FRiP, and NFR-to-mononucleosome ratio

Three complementary quantitative metrics audit chromatin library signal-to-noise prior to comparative analysis:
- **Transcription Start Site (TSS) enrichment score:** aggregates insertion density across all annotated TSS windows ($\pm 2{,}000\ \mathrm{bp}$), normalizing the peak summit density near the TSS center against the mean flanking background density at the outer edges ($\pm 1{,}900$ to $\pm 2{,}000\ \mathrm{bp}$):

$$\begin{aligned}
\mathrm{TSS}_{\mathrm{enrich}} &= \frac{\bar{d}_{\mathrm{TSS\ summit}}}{\bar{d}_{\mathrm{flank\ bg}}}.
\end{aligned}$$

- **Fraction of Reads in Peaks ($\mathrm{FRiP}$):** measures the percentage of filtered, deduplicated, non-mitochondrial mapped reads ($N_{\mathrm{filt}}$) overlapping consensus called peaks ($N_{\mathrm{peak}}$):

$$\begin{aligned}
\mathrm{FRiP} &= 100\% \times \frac{N_{\mathrm{peak}}}{N_{\mathrm{filt}}}.
\end{aligned}$$

- **NFR-to-mononucleosome ratio ($R_{\mathrm{NFR/mono}}$):** compares open-chromatin fragment count $N_{\mathrm{NFR}}$ ($< 100\ \mathrm{bp}$) against mononucleosomal count $N_{\mathrm{mono}}$ ($180$–$247\ \mathrm{bp}$):

$$\begin{aligned}
R_{\mathrm{NFR/mono}} &= \frac{N_{\mathrm{NFR}}}{N_{\mathrm{mono}}}.
\end{aligned}$$

An overly low $R_{\mathrm{NFR/mono}}$ flags under-tagmentation or degraded chromatin, whereas complete absence of the mononucleosomal shoulder signals over-tagmentation or naked-DNA contamination.

### 2. Local dynamic Poisson peak-calling model (MACS framework)

Because genomic background tag density fluctuates across local chromatin copy number and mappability, MACS-style peak callers replace a single global genome-wide Poisson mean $\lambda_{\mathrm{genome}}$ with a conservative **local dynamic background** $\lambda_{\mathrm{bg}}$ taking the maximum expected count across local control windows (for example, $1\ \mathrm{kb}$, $5\ \mathrm{kb}$, and $10\ \mathrm{kb}$ neighborhoods alongside global background):

$$\begin{aligned}
\lambda_{\mathrm{bg}} &= \max\!\big(\lambda_{\mathrm{genome}},\,\lambda_{1\mathrm{kb}},\,\lambda_{5\mathrm{kb}},\,\lambda_{10\mathrm{kb}}\big).
\end{aligned}$$

Under the null hypothesis $K \sim \mathrm{Poisson}(\lambda_{\mathrm{bg}})$ (mean $\lambda_{\mathrm{bg}}$, variance $\lambda_{\mathrm{bg}}$), observing $k$ tags inside a candidate peak window gives exact fold enrichment $\mathrm{FE}$, Poisson upper-tail $p$-value, and standardized Poisson $z$-score:

$$\begin{aligned}
\mathrm{FE} &= \frac{k}{\lambda_{\mathrm{bg}}}, \qquad P(K \ge k \mid \lambda_{\mathrm{bg}}) = \sum_{j=k}^{\infty} \frac{\lambda_{\mathrm{bg}}^j\,e^{-\lambda_{\mathrm{bg}}}}{j!}, \\
z_{\mathrm{Pois}} &= \frac{k - \lambda_{\mathrm{bg}}}{\sqrt{\lambda_{\mathrm{bg}}}}.
\end{aligned}$$

Using the conservative maximum across spatial scales prevents broad copy-number amplifications or open euchromatic domains from triggering hundreds of spurious false-positive narrow peaks.

### 3. Benjamini–Hochberg FDR $q$-value adjustment across genome-wide peaks

Testing $m$ candidate genomic windows simultaneously ($m \sim 10^4$ to $10^5$) guarantees thousands of false positives at an uncorrected $p < 0.05$ cutoff. Ordering all candidate $p$-values from smallest to largest as $p_{(1)} \le p_{(2)} \le \dots \le p_{(m)}$, the Benjamini–Hochberg (BH) step-up procedure controls the expected False Discovery Rate ($\mathrm{FDR} = E[V / \max(R, 1)]$) by defining the raw ratio at rank $k$ and enforcing right-to-left monotonicity to yield the adjusted $q$-value:

$$\begin{aligned}
q_{(k)}^{\mathrm{raw}} &= \frac{m}{k}\,p_{(k)}, \\
q_{(k)} &= \min\!\left(1,\;\min_{j \ge k}\left[\frac{m}{j}\,p_{(j)}\right]\right).
\end{aligned}$$

Thresholding peaks at $q_{(k)} \le 0.05$ keeps the expected fraction of false-positive peak calls among declared regulatory elements at or below $5\%$ without suffering the excessive power loss of Bonferroni family-wise error control ($p \le 0.05 / m$).

## Fully worked example

Consider the synthetic chromatin accessibility profiling library `SynATAC-5`:

1. **TSS enrichment score audit:**
   A filtered library measures mean peak summit signal $\bar{d}_{\mathrm{TSS}} = 16.8$ normalized insertions/bp over outer flank background $\bar{d}_{\mathrm{flank}} = 2.1$ insertions/bp:

$$\begin{aligned}
\mathrm{TSS}_{\mathrm{enrich}} &= \frac{16.8}{2.1} = 8.00\ \text{fold}.
\end{aligned}$$

   A higher-signal replicate achieving summit density $25.2$ over flank background $2.8$ delivers $\mathrm{TSS}_{\mathrm{enrich}} = 25.2 / 2.8 = 9.00\ \text{fold}$, comfortably clearing typical high-quality ATAC-seq benchmarks.

2. **Local Poisson peak-calling $z$-score:**
   At a candidate distal enhancer window, observed filtered tag count is $k = 45$ reads while the local conservative dynamic control yields $\lambda_{\mathrm{bg}} = 9.0$ expected reads ($\mathrm{FE} = 45 / 9.0 = 5.0\ \text{fold}$):

$$\begin{aligned}
z_{\mathrm{Pois}} &= \frac{45 - 9.0}{\sqrt{9.0}} = \frac{36.0}{3.0} = 12.00.
\end{aligned}$$

3. **Fraction of Reads in Peaks ($\mathrm{FRiP}$) and NFR-to-mononucleosome ratio:**
   After removing `chrM`, duplicates, and blacklist overlaps, $N_{\mathrm{filt}} = 15{,}000{,}000$ reads remain, of which $N_{\mathrm{peak}} = 3{,}600{,}000$ overlap consensus peaks:

$$\begin{aligned}
\mathrm{FRiP} &= 100\% \times \frac{3{,}600{,}000}{15{,}000{,}000} = 24.00\%.
\end{aligned}$$

   Separately, fragment-size tallying records $N_{\mathrm{NFR}} = 420{,}000$ nucleosome-free fragments ($< 100\ \mathrm{bp}$) and $N_{\mathrm{mono}} = 280{,}000$ mononucleosomal fragments ($180$–$247\ \mathrm{bp}$):

$$\begin{aligned}
R_{\mathrm{NFR/mono}} &= \frac{420{,}000}{280{,}000} = 1.50.
\end{aligned}$$

4. **Benjamini–Hochberg FDR $q$-value at rank $k = 200$:**
   Across $m = 50{,}000$ tested candidate ATAC windows, the peak at rank $k = 200$ yields raw $p_{(200)} = 0.00012$, and all lower-significance ranks ($j > 200$) satisfy $(m/j)p_{(j)} \ge 0.0300$:

$$\begin{aligned}
q_{(200)} &= \frac{50{,}000}{200} \times 0.00012 = 250 \times 0.00012 = 0.0300.
\end{aligned}$$

   Because $q_{(200)} = 0.0300 \le 0.05$, this enhancer passes the $5\%$ FDR threshold cleanly (whereas a strict Bonferroni cutoff would demand $p \le 0.05 / 50{,}000 = 0.000001$, rejecting it despite strong signal!).

## Regimes, model breakdown and non-clinical scope

Local Poisson peak calling and BH FDR adjustments provide a rigorous baseline for narrow accessible enhancers and point-source transcription-factor ChIP-seq peaks, yet break down in four common epigenomic regimes:
- **Broad histone domains (H3K27me3, H3K9me3, H3K36me3):** Repressive heterochromatin and transcribed gene-body marks span tens to hundreds of kilobases with flat, low-amplitude plateaus rather than sharp summits; narrow-peak local Poisson callers shatter broad domains into fragmented artifacts, requiring hidden Markov models or broad-domain gap-linking algorithms.
- **Tn5 intrinsic sequence cleavage bias:** Hyperactive Tn5 exhibits a reproducible $19\ \mathrm{bp}$ sequence-preference motif around insertion sites; high-resolution transcription-factor footprinting must normalize observed cut profiles against naked-DNA Tn5 bias models to avoid calling enzyme sequence preference as protein binding.
- **Cross-sample differential accessibility confounding by FRiP:** Comparing raw read counts inside consensus peaks between two libraries with different FRiP ($30\%$ versus $10\%$) creates massive spurious global log-fold shifts under total-library-size normalization unless normalized explicitly on background-free consensus peak counts (TMM/DESeq2 size factors) or spike-in chromatin.
- **Spatial correlation and non-independence across adjacent windows:** Standard BH guarantees exact FDR control under independence or positive regression dependence (PRDS); tiled overlapping bins violate independence and require merging non-overlapping consensus peaks or applying Irreproducible Discovery Rate (IDR) replicate concordance audits.

All library read counts, TSS profiles, and peak statistics for `SynATAC-5` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it grants no university credit, contains zero actionable wet-lab nuclei isolation, tagmentation, or immunoprecipitation protocols, and makes strictly zero clinical, diagnostic, or therapeutic claims.
