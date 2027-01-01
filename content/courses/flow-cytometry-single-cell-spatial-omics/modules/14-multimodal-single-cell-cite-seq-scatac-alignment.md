# Multimodal Single-Cell Assays (CITE-seq, scATAC-seq) & Cross-Modality Alignment

## Learning aims

Measuring cytoplasmic mRNA alone leaves critical dimensions of cellular identity blind: surface protein abundance correlates only weakly ($r \approx 0.3\text{–}0.6$) with transcript copy number because of translational delay, protein half-life, and receptor recycling (for example, canonical immune subsets like $\mathrm{CD4}^+$ vs. $\mathrm{CD8}^+$ T cells or CD45RA/CD45RO memory isoforms are razor-sharp at the protein level yet drop out heavily in sparse scRNA-seq), while epigenetic transcriptional potential resides in **chromatin accessibility** rather than steady-state mRNA! **Multimodal single-cell technologies** bridge these layers directly inside the same single cell: **CITE-seq** pairs scRNA-seq with oligonucleotide-barcoded antibodies (**Antibody-Derived Tags, ADTs**) to quantify $50\text{–}300$ surface proteins simultaneously, while **scATAC-seq** (and 10x Multiome joint RNA+ATAC) uses hyperactive **Tn5 transposase** to tagment and sequence open nucleosome-free chromatin regions genome-wide.

Because ADTs, mRNA UMIs, and chromatin fragments exhibit radically different statistical structures—ADTs are dense, compositional, and plagued by ambient free-antibody background, whereas scATAC-seq is ultra-sparse ($>97\%$ zeros, near-binary $0/1/2$ diploid copy ceiling per locus)—each modality demands tailored normalization and QC before integration! This module develops **Centered Log-Ratio (CLR)** ADT normalization, **DSB** empty-droplet background denoising, scATAC-seq **TF-IDF** weighting, **FRiP** and **TSS enrichment** QC metrics, **Weighted Nearest Neighbor (WNN)** per-cell adaptive softmax modality weights, and cross-modality integration pitfalls.

Every ADT count, TF-IDF score, FRiP/TSS metric, and WNN weight in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical immunophenotyping or epigenomic diagnostic claims, and zero CLIA, CAP, FDA, IRB, or academic credentialing claims.

## Contrasting statistical regimes: dense compositional ADTs vs. sparse near-binary chromatin

Comparing the three molecular layers side-by-side clarifies why a single normalization formula cannot serve all modalities:

| Modality | Feature space | Sparsity | Dominant technical artifact | Standard normalization |
|---|---|---|---|---|
| scRNA-seq (mRNA) | $\sim 20{,}000$ genes | $85\text{–}95\%$ zero | Capture depth $L_i$ & NB dispersion | NB Pearson residuals / $\ln(1 + s X/L)$ |
| CITE-seq (ADT) | $50\text{–}300$ surface proteins | Low ($5\text{–}30\%$ zero) | Ambient free antibody + IgG isotype sticking | Centered Log-Ratio (CLR) + empty-droplet DSB |
| scATAC-seq | $100{,}000\text{–}300{,}000$ peaks | Extreme ($97\text{–}99.5\%$ zero) | Diploid $2$-copy cap, TSS lysis, mtDNA | TF-IDF + Latent Semantic Indexing (LSI) |

Crucially, in **CITE-seq**, even cells that completely lack a surface receptor (say, a B cell stained with anti-CD3 ADT) still capture $5\text{–}40$ ambient unbound antibody oligos floating in the staining buffer! Without empty-droplet background subtraction, raw ADT counts make every cell appear weakly positive for every antibody. Meanwhile, in **scATAC-seq**, each diploid cell possesses only **two physical chromosome copies** of any regulatory enhancer; consequently, fragment counts per peak rarely exceed $0, 1,$ or $2$, making standard variance-stabilizing NB gene models ineffective and requiring text-mining **TF-IDF** weighting instead!

## Derivation: CLR, DSB denoising, scATAC TF-IDF/FRiP/TSS & WNN softmax weighting

### 1. Centered Log-Ratio (CLR) and DSB empty-droplet denoising for CITE-seq ADTs

Because an antibody panel of $P$ markers forms a closed compositional vector where total ADT counts vary sharply with cell size and target abundance, **Centered Log-Ratio (CLR)** divides each pseudocount-shifted protein count $(x_p + 1)$ by the cell's geometric mean across all $P$ antibodies:

$$
g_i = \left(\prod_{p=1}^{P}(x_{ip} + 1)\right)^{1/P}, \qquad \mathrm{CLR}_{ip} = \ln\!\left(\frac{x_{ip} + 1}{g_i}\right).
$$

Because $\sum_{p=1}^P \mathrm{CLR}_{ip} = 0$, CLR centers each cell's log-protein profile cleanly, though extreme spikes in a few markers can still pull $g_i$ upward. **Denoised and Scaled by Background (DSB)** explicitly measures each antibody $p$'s ambient log-distribution $(\mu_{p,\mathrm{empty}}, \sigma_{p,\mathrm{empty}})$ across tens of thousands of **empty droplets** from the exact same lane and expresses cell signal as a background-referenced $z$-score:

$$
z_{ip,\mathrm{DSB}} = \frac{\ln(x_{ip} + c) - \mu_{p,\mathrm{empty}}}{\sigma_{p,\mathrm{empty}}},
$$

directly reporting how many standard deviations above ambient antibody noise each protein signal stands!

### 2. scATAC-seq QC metrics (FRiP, TSS enrichment) and TF-IDF weighting

Before clustering scATAC-seq nuclei, two orthogonal QC metrics verify clean Tn5 tagmentation of intact chromatin rather than degraded genomic DNA:
- **Fraction of Reads in Peaks ($\mathrm{FRiP}$):** The percentage of nuclear fragments overlapping called accessible chromatin peaks ($N_{\mathrm{peak}} / N_{\mathrm{nuc}}$); intact nuclei typically achieve $\mathrm{FRiP} > 40\text{–}55\%$, whereas lysed/degraded nuclei show uniform random genomic cutting ($\mathrm{FRiP} < 15\%$).
- **Transcription Start Site (TSS) enrichment score:** Ratio of mean Tn5 insertion density centered tightly around annotated gene TSSs relative to flanking background $\pm 2\ \mathrm{kb}$ upstream/downstream (healthy libraries typically achieve $\ge 6\text{–}10\ \mathrm{fold}$ enrichment alongside a clear $\sim 147\text{–}200\ \mathrm{bp}$ nucleosomal periodicity ladder in fragment lengths).

To down-weight ubiquitous housekeeping promoters accessible in all cells and emphasize cell-type-specific distal enhancers, scATAC-seq applies **Term Frequency–Inverse Document Frequency (TF-IDF)** (followed by truncated SVD, i.e., **Latent Semantic Indexing, LSI**):

$$
\mathrm{TF}_{ij} = \frac{c_{ij}}{L_i}, \qquad \mathrm{IDF}_j = \ln\!\left(1 + \frac{N}{n_j}\right), \qquad \mathrm{TF\text{-}IDF}_{ij} = s \cdot \mathrm{TF}_{ij} \cdot \mathrm{IDF}_j,
$$

where $c_{ij}$ is fragment count of peak $j$ in cell $i$, $L_i$ is total fragments in cell $i$, $N$ is total cells, $n_j$ is cells with peak $j$ accessible, and $s = 10^4$ is a scaling constant. (Note that LSI Component 1 almost always correlates strongly with sequencing depth $L_i$ and is routinely excluded from neighbor-graph construction!)

### 3. Weighted Nearest Neighbor (WNN) per-cell adaptive modality weights

In a joint multimodal assay (e.g., CITE-seq RNA + ADT), RNA may distinguish proliferating vs. stressed states best while ADT distinguishes $\mathrm{CD4}^+/\mathrm{CD8}^+$ naive/memory subsets best—meaning the optimal modality balance varies **from cell to cell**! **Weighted Nearest Neighbor (WNN)** (Hao et al., 2021) computes cross-modality neighborhood prediction affinities $a_{i,\mathrm{RNA}}$ and $a_{i,\mathrm{ADT}}$ for each cell $i$ and converts them into normalized per-cell modality weights via the **softmax function**:

$$
w_{i,\mathrm{ADT}} = \frac{\exp(a_{i,\mathrm{ADT}})}{\exp(a_{i,\mathrm{RNA}}) + \exp(a_{i,\mathrm{ADT}})} = \frac{1}{1 + \exp\!\left(a_{i,\mathrm{RNA}} - a_{i,\mathrm{ADT}}\right)}, \qquad w_{i,\mathrm{RNA}} = 1 - w_{i,\mathrm{ADT}}.
$$

When surface markers carry crisp local discriminability ($a_{i,\mathrm{ADT}} > a_{i,\mathrm{RNA}}$), WNN automatically leans on ADT neighborhoods without discarding transcriptome-defined states in cells lacking panel antibodies!

## Fully worked example

Evaluate five coupled synthetic CITE-seq, scATAC-seq, and WNN multimodal benchmarks:

1. **Centered Log-Ratio ($\mathrm{CLR}_1$) for a 4-protein synthetic ADT panel:**
   For raw counts $(99, 9, 9, 0)$, adding pseudocount $+1$ gives $(100, 10, 10, 1)$ with geometric mean:
   $$
   g = \left(100 \times 10 \times 10 \times 1\right)^{1/4} = \left(10{,}000\right)^{1/4} = 10.00,
   $$
   yielding:
   $$
   \mathrm{CLR}_1 = \ln\!\left(\frac{100}{10.00}\right) = \ln(10.0) = 2.3026.
   $$
   When marker 1 jumps tenfold to $999$ while others remain $(9, 9, 0)$ (shifted $(1000, 10, 10, 1)$), the geometric mean shifts upward to $g = (100{,}000)^{1/4} = 17.7828$, giving:
   $$
   \mathrm{CLR}_1 = \ln\!\left(\frac{1{,}000}{17.7828}\right) = 4.0295.
   $$

2. **scATAC-seq TF-IDF weight ($s = 10{,}000$):**
   A distal enhancer peak records $c_{ij} = 2$ fragments inside a nucleus with $L_i = 5{,}000$ total fragments ($\mathrm{TF} = 2 / 5{,}000 = 0.000400$) and is accessible in $n_j = 250$ out of $N = 10{,}000$ nuclei ($\mathrm{IDF} = \ln(1 + 10{,}000/250) = \ln(41.0) = 3.71357$):
   $$
   \mathrm{TF\text{-}IDF} = (10{,}000)(0.000400)(3.71357) = (4.00)(3.71357) = 14.854.
   $$

3. **scATAC-seq Fraction of Reads in Peaks ($\mathrm{FRiP}$) and TSS enrichment:**
   A nucleus with $7{,}920$ fragments inside consensus peaks out of $14{,}400$ nuclear fragments achieves:
   $$
   \mathrm{FRiP} = 100 \times \frac{7{,}920}{14{,}400} = 55.00\%,
   $$
   while TSS center coverage $36.0$ vs. flanking $\pm 2\ \mathrm{kb}$ background $4.50$ gives $\mathrm{TSS\ enrichment} = 36.0 / 4.50 = 8.00\ \mathrm{fold}$.

4. **WNN per-cell softmax ADT modality weight ($w_{\mathrm{ADT}}$):**
   For a memory T cell with $a_{\mathrm{RNA}} = 1.60$ and $a_{\mathrm{ADT}} = 2.80$ ($\Delta a = -1.20$):
   $$
   w_{\mathrm{ADT}} = \frac{100}{1 + e^{1.60 - 2.80}} = \frac{100}{1 + e^{-1.20}} = \frac{100}{1 + 0.301194} = 76.852\%.
   $$

5. **DSB empty-droplet background $z$-score:**
   An antibody tag measuring $\ln(x + c) = 3.80$ against empty-droplet mean $\mu_{\mathrm{empty}} = 2.20$ and $\sigma_{\mathrm{empty}} = 0.400$ yields:
   $$
   z_{\mathrm{DSB}} = \frac{3.80 - 2.20}{0.400} = \frac{1.60}{0.400} = 4.000,
   $$
   confirming genuine surface expression well above ambient unbound antibody soup.

## Regimes and model breakdown

Multimodal integration breaks down across four distinct biological and algorithmic pitfalls:

- **Chromatin priming lag (asynchronous accessibility vs. transcription):** During differentiation, pioneer transcription factors open distal enhancers *hours to days before* target gene mRNA rises! Naively correlating peak accessibility with simultaneous mRNA abundance inside the same snapshot misses primed regulatory elements unless gene-activity windows or trajectory-lagged models are applied.
- **Unpaired diagonal integration over-alignment:** When RNA and ATAC are measured in *separate* cells (unpaired assays rather than joint Multiome) and aligned computationally via gene-activity score proxies (CCA / Mutual Nearest Neighbors), rare cell types present in only one modality can be forcibly "hallucinated" onto the wrong neighbor cluster! Always verify unpaired label-transfer confidence scores and check whether unmatched populations exist.
- **ADT titration and antibody steric hindrance:** Just like fluorescence flow cytometry (Module 3), saturating a CITE-seq panel with untitrated antibodies floods sequencing lanes with ambient unbound oligos (consuming $50\text{–}80\%$ of sequencing reads on a handful of abundant markers like CD45 or $\beta_2$-microglobulin) and causes steric competition between closely spaced epitopes.
- **LSI Component 1 depth confounding:** Failing to drop or regress out LSI Component 1 in scATAC-seq clusters cells purely by nuclear fragment count $L_i$ rather than chromatin regulatory identity.

All ADT counts, TF-IDF scores, FRiP ratios, WNN weights, and DSB $z$-scores in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical diagnostic or laboratory SOP claims.
