# Barcoding, UMI Collision Statistics & Library Saturation / Sequencing Depth Planning

## Learning aims

Capturing a single cell inside a picoliter droplet yields only $10^5\text{–}5 \times 10^5$ mRNA molecules, of which reverse transcription typically captures $5\text{–}20\%$ ($U_{\max} \approx 5{,}000\text{–}50{,}000$ unique cDNA molecules per cell). To generate enough DNA mass for high-throughput short-read sequencing, those minuscule cDNA templates must undergo $12\text{–}18$ cycles of polymerase chain reaction (PCR), amplifying molecules $10^4\text{–}10^5$-fold. Because PCR efficiency varies wildly with transcript length and GC content, raw read counts severely distort true transcript abundance! **Unique Molecular Identifiers (UMIs)**—random nucleotide tags ($L = 6\text{–}12\ \mathrm{bp}$) ligated onto each mRNA molecule *before* PCR—solve PCR amplification bias by collapsing all duplicate reads sharing the same (Cell Barcode, Gene, UMI) tuple back into a single original molecule.

Yet UMIs introduce two complementary combinatorial problems: **UMI collisions** (birthday-paradox undercounting when UMI length $L$ is too short for highly expressed genes) and **sequencing-error UMI inflation** (a single base-calling error creating a phantom new UMI unless corrected by Hamming-distance adjacency collapsing), alongside the **sequencing saturation curve** governing diminishing returns on sequencing budget. This module derives UMI occupancy collision compression, Lander–Waterman library saturation, marginal new-UMI return per additional read, total raw-read sequencing budgets, and 1-bp error phantom-UMI rates from first principles.

Every barcode length, UMI capacity, saturation ratio, and sequencing budget in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical genomics or diagnostic RNA-seq workflows, zero patient-data bioinformatics pipelines, and zero CLIA, CAP, FDA, IRB, or academic credentialing claims.

## Cell barcodes, Hamming error correction, and UMI deduplication

Every droplet-barcoded cDNA molecule carries two orthogonal DNA tags attached to the poly(dT) capture oligonucleotide:
1. **Cell Barcode (CB, typically $14\text{–}16\ \mathrm{bp}$):** Identical across all oligos on a given bead, drawn from a pre-designed **whitelist** of $10^5\text{–}10^6$ valid sequences separated by minimum **Hamming distance** $d_H \ge 2$ or $d_H \ge 3$. A code with minimum pairwise Hamming distance $d_H = 3$ guarantees unambiguous single-base error correction ($\lfloor(d_H - 1)/2\rfloor = 1$ substitution corrected per barcode), recovering $5\text{–}15\%$ of reads that would otherwise be discarded due to sequencing errors!
2. **Unique Molecular Identifier (UMI, typically $8\text{–}12\ \mathrm{bp}$):** Synthesized randomly (degenerate `NNNNNNNNNN`) on every individual oligo molecule, yielding a theoretical sequence pool of size $M = 4^L$ distinct tags ($4^6 = 4{,}096$; $4^8 = 65{,}536$; $4^{10} = 1{,}048{,}576$; $4^{12} = 16{,}777{,}216$).

After sequencing, mapping reads to the reference transcriptome and collapsing identical `(CB, Gene, UMI)` combinations converts PCR-distorted read counts back into integer **molecular UMI counts**—provided that $M$ is large enough to avoid tag collisions and sequencing errors in the UMI itself are collapsed!

## Derivation: UMI collision compression, Lander–Waterman saturation & error-induced phantom UMIs

### 1. Occupancy-problem UMI collision compression

Suppose $K$ distinct cDNA molecules of a single highly expressed gene (such as *ACTB*, *MALAT1*, or a mitochondrial respiratory subunit) inside one cell each draw a UMI uniformly at random with replacement from $M = 4^L$ equally likely tags. For any specific UMI tag $m \in \{1, \dots, M\}$, the probability that **none** of the $K$ molecules picked tag $m$ is $(1 - 1/M)^K$. By linearity of expectation over all $M$ tags, the expected number of **distinct observed UMIs** $E[U_{\mathrm{obs}}]$ is:

$$
E[U_{\mathrm{obs}}] = M\left[1 - \left(1 - \frac{1}{M}\right)^K\right] \approx M\left(1 - e^{-K/M}\right).
$$

When $K \ll M$, Taylor expansion yields $E[U_{\mathrm{obs}}] \approx K - \frac{K^2}{2M}$, proving that fractional collision loss scales directly with the ratio $K / (2M)$. Conversely, inverting $U_{\mathrm{obs}} \approx M(1 - e^{-K/M})$ yields the **collision-corrected molecular estimate**:

$$
\hat{K} = -M \ln\!\left(1 - \frac{U_{\mathrm{obs}}}{M}\right),
$$

which explodes in variance as $U_{\mathrm{obs}} \to M$ (complete tag saturation). Designing $L \ge 10\ \mathrm{bp}$ ($M > 10^6$) keeps collision compression below $0.1\%$ even at $K = 2{,}000$ molecules per gene per cell!

### 2. Lander–Waterman sequencing saturation and marginal discovery yield

Now suppose a single cell's cDNA library contains $U_{\max}$ total distinct captured transcript molecules (summed across all genes) and receives $R$ confidently mapped, valid-barcode exonic reads drawn uniformly (neglecting PCR skew for the baseline model). Each unique captured molecule has probability $(1 - 1/U_{\max})^R \approx e^{-R/U_{\max}}$ of escaping observation, so the expected number of unique UMIs discovered after $R$ reads follows the **Lander–Waterman saturation law**:

$$
U(R) = U_{\max}\!\left(1 - e^{-R / U_{\max}}\right).
$$

**Sequencing saturation** $S(R)$ is defined as the fraction of mapped reads that are PCR duplicates of already-observed UMIs:

$$
S(R) = 1 - \frac{U(R)}{R} = 1 - \frac{U_{\max}}{R}\!\left(1 - e^{-R / U_{\max}}\right).
$$

Differentiating $U(R)$ with respect to read depth $R$ reveals the **marginal yield of new unique transcripts per additional read**:

$$
\frac{dU}{dR} = e^{-R / U_{\max}}.
$$

At depth $R = U_{\max}$, saturation sits at $36.8\%$ and $36.8\%$ of extra reads still find novel UMIs; by $R = 3 U_{\max}$, $95.0\%$ of captured molecules are already discovered and marginal discovery drops below $5.0\%$—meaning doubling sequencing cost past $80\text{–}90\%$ saturation buys almost exclusively duplicate reads!

### 3. Sequencing run budget and 1-bp phantom UMI inflation

In practice, only fraction $\eta_{\mathrm{map}}$ ($55\text{–}75\%$) of raw sequencer reads pass adapter trimming, whitelist barcode matching, and confident exonic alignment. Delivering $R_{\mathrm{cell}}$ usable exonic reads per cell across $N_{\mathrm{cells}}$ captured cells therefore demands a total raw read budget:

$$
R_{\mathrm{raw,tot}} = \frac{N_{\mathrm{cells}}\,R_{\mathrm{cell}}}{\eta_{\mathrm{map}}}.
$$

Meanwhile, if a single true UMI of length $L$ is sequenced $K_{\mathrm{reads}}$ times at per-base substitution probability $p_e$, the probability that an individual read suffers at least one base-calling error inside its UMI is $1 - (1 - p_e)^L$. Without directional Hamming-distance-1 collapsing (merging rare 1-bp-mutant child UMIs into abundant parent UMIs whose count exceeds $2 N_{\mathrm{child}} - 1$), expected phantom mutant reads equal:

$$
E[N_{\mathrm{err}}] = K_{\mathrm{reads}}\!\left[1 - (1 - p_e)^L\right].
$$

## Fully worked example

Evaluate five coupled synthetic barcoding, UMI collision, saturation, and error-rate benchmarks:

1. **UMI collision compression for $K = 2{,}048$ molecules using a $6$-bp UMI ($M = 4^6 = 4{,}096$) vs. a $10$-bp UMI ($M = 4^{10} = 1{,}048{,}576$):**
   With a short $6$-bp UMI ($K/M = 0.500$):
   $$
   E[U_{\mathrm{obs}}] = 4{,}096\left[1 - \left(1 - \frac{1}{4{,}096}\right)^{2048}\right] = 4{,}096(0.393506) = 1{,}611.8\ \mathrm{UMIs},
   $$
   undercounting true expression by $436$ molecules ($21.3\%$) purely from tag collisions! Upgrading to a $10$-bp UMI ($M = 1{,}048{,}576$):
   $$
   E[U_{\mathrm{obs}}] = 1{,}048{,}576\left[1 - \left(1 - \frac{1}{1{,}048{,}576}\right)^{2048}\right] = 2{,}046.0\ \mathrm{UMIs},
   $$
   losing just $2.0$ molecules ($0.098\%$).

2. **Sequencing saturation at $R = 20{,}000$ mapped reads for $U_{\max} = 10{,}000$ captured molecules ($R / U_{\max} = 2.00$):**
   $$
   U(20{,}000) = 10{,}000\left(1 - e^{-2.00}\right) = 10{,}000(0.864665) = 8{,}646.65\ \mathrm{UMIs},
   $$
   $$
   S = 100 \times \left(1 - \frac{8{,}646.65}{20{,}000}\right) = 100(1 - 0.432332) = 56.767\%.
   $$

3. **Marginal new-UMI yield at deep sequencing ($R / U_{\max} = 3.00$):**
   $$
   \frac{dU}{dR} = 100\,e^{-3.00} = 4.9787\%\ \text{novel UMIs per new read (95.02\% duplicate rate)}.
   $$

4. **Total raw sequencing read budget ($R_{\mathrm{raw,tot}}$):**
   Profiling $N_{\mathrm{cells}} = 8{,}000$ cells at $R_{\mathrm{cell}} = 40{,}000$ usable mapped reads/cell with usable mapping yield $\eta_{\mathrm{map}} = 0.640$ requires:
   $$
   R_{\mathrm{raw,tot}} = \frac{(8{,}000)(40{,}000)}{0.640} = 500{,}000{,}000\ \mathrm{reads} = 500.0\ \mathrm{million\ raw\ reads}.
   $$

5. **1-bp sequencing error phantom reads ($K_{\mathrm{reads}} = 1{,}000$, $L = 10\ \mathrm{bp}$, $p_e = 0.0020$):**
   $$
   E[N_{\mathrm{err}}] = 1{,}000\left[1 - (1 - 0.0020)^{10}\right] = 1{,}000(1 - 0.980179) = 19.821\ \mathrm{mutated\ reads}.
   $$
   If left uncollapsed, each distinct mutated read masquerades as a brand-new UMI, artificially inflating expression counts of heavily amplified genes!

## Regimes and model breakdown

Idealized uniform-sampling UMI and saturation equations deviate from real sequencing libraries across four critical technical regimes:

- **Non-uniform PCR amplification (heavy-tailed duplicate distributions):** Real PCR amplification exhibits GC- and length-dependent efficiency skew so some cDNA molecules generate $50\times$ more copies than others. Consequently, empirical saturation curves rise faster initially yet take **more** total reads than the uniform Lander–Waterman curve to recover poorly amplified low-abundance transcription factors.
- **Non-uniform nucleotide synthesis bias in UMIs:** Phosphoramidite coupling biases during oligo synthesis (e.g. G-rich bias) shrink effective UMI entropy below $4^L$, increasing collision rates slightly above uniform occupancy predictions.
- **PCR chimeras (template switching / barcode hopping):** During pooled PCR amplification, incomplete extension products carrying one cell's barcode can anneal onto a homologous transcript from a second cell ("chimeric molecule"), swapping cell barcodes and leaking abundant markers across cells—mitigated by filtering low-read-count `(CB, Gene, UMI)` molecules observed on fewer reads than the dominant parent barcode sharing the exact `(Gene, UMI)` pair.
- **Index hopping on patterned flow cells:** Free unligated sequencing adapters remaining in multiplexed pools can prime library fragments during exclusion amplification, misassigning reads across pooled libraries unless unique dual indexing (UDI) is enforced on both P5 and P7 adapters.

All UMI capacities, saturation ratios, read budgets, and error counts in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical genomics or sequencing-facility SOP claims.
