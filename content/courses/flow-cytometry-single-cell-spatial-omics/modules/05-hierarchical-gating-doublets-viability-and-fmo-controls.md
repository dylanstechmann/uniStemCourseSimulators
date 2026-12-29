# Hierarchical Gating, Doublet Discrimination (FSC-A/FSC-H), Viability & FMO Controls

## Learning aims

Even when fluidics are strictly laminar, optical filters are well matched, and spillover matrices are mathematically exact, flow-cytometry biology collapses if analysts fail to remove acquisition artifacts before quantifying marker frequencies. Four technical contaminants routinely masquerade as rare biological subsets: fluidic pressure glitches during sample run-in, cell–cell physical doublets mimicking "double-positive" hybrid cells (for instance, a T cell adhered to a B cell appearing $\mathrm{CD3}^+\mathrm{CD19}^+$), dead or apoptotic cells binding antibodies nonspecifically through compromised membranes while emitting strong autofluorescence, and misplaced positivity boundaries drawn from unstained tubes that ignore multicolor compensation spreading error.

This module formalizes disciplined sequential gating and control statistics: hierarchical product-rule population yields, pulse-geometry physics (Pulse Area, Height, and Width) explaining FSC-A vs. FSC-H singlet discrimination, membrane-impermeant viability dyes (DNA intercalators vs. fixable amine-reactive dyes), **Fluorescence-Minus-One (FMO)** quantile gate shifts under spreading error, Poisson counting variance for rare-event detection, and reproducible CSV summary reconciliation using the synthetic QC dataset `data/facs-gating-qc-synthetic.csv`.

Every gating cascade, pulse geometry, FMO threshold, and CSV replicate table in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical diagnostic hematology or flow-cytometry reporting protocols, zero patient sample processing guidance, and zero CLIA, CAP, FDA, IRB, or academic credentialing claims.

## The mandatory pre-analysis QC gating sequence

A reproducible cytometry gating hierarchy always executes four technical cleanup gates **before** inspecting biological lineage markers:

1. **Time gate (Time vs. Fluorescence/SSC):** Identifies fluidic clogs, air microbubbles, sample exhaustion, or pressure surges where median fluorescence or event rate shifts abruptly. Only stable steady-state time segments enter downstream analysis.
2. **Scatter debris gate (FSC-A vs. SSC-A):** Excludes sub-cellular fragments, red-blood-cell ghosts, and optical trigger noise clustered near the origin while keeping all intact target leukocytes (or dissociated parenchymal cells) generously inside the polygon.
3. **Singlet discrimination gate (FSC-A vs. FSC-H, optionally reinforced by SSC-W vs. SSC-H):** Rejects two or more cells passing sequentially or slightly offset through the laser waist as a single digital trigger pulse.
4. **Live/Dead viability gate:** Uses a membrane-impermeant dye—either an unfixed nucleic-acid intercalator (PI, 7-AAD, DAPI) or a fixable amine-reactive NHS-ester dye that binds sparse surface amines on live cells but floods abundant cytoplasmic proteins inside permeabilized dead cells—to discard dead events prior to lineage gating.

Skipping the viability or singlet gate does not merely add random noise; it generates **systematic biological false positives**, because dead cells trap tandem dyes nonspecifically and adhered heterotypic doublets create illusory co-expression phenotypes!

## Derivation: Hierarchical yields, pulse Area/Height doublet geometry, FMO thresholds & rare-event CV

### 1. Hierarchical conditional gating yield

In a sequential gating tree $G_1 \supset G_2 \supset \dots \supset G_m$ applied to $N_0$ total recorded events, each gate $k$ retains a conditional fraction $p_k = P(G_k \mid G_{k-1})$ of its immediate parent population. By the chain rule of conditional probability, the overall root fraction $P_{\mathrm{root}}$ and final recovered count $N_{\mathrm{final}}$ equal:

$$
P_{\mathrm{root}} = \prod_{k=1}^{m} p_k, \qquad N_{\mathrm{final}} = N_0 \prod_{k=1}^{m} p_k.
$$

Reporting a population strictly as "percent of parent" versus "percent of live singlets" versus "percent of total events" changes denominators dramatically whenever upstream viability or debris fractions vary between young and aged tissue preparations!

### 2. Pulse geometry: why doublets deviate off the FSC-A / FSC-H diagonal

As a cell traverses the focused laser waist of vertical height $w_b$ at velocity $v$, the detector outputs an analog voltage pulse $V(t)$ summarized digitally by three distinct waveform integrals:
- **Pulse Height ($H$):** Peak maximum voltage $\max_t V(t)$, determined mainly by the widest cross-sectional intensity encountered by a single cell centered in the beam.
- **Pulse Width ($W$):** Transit duration $\Delta t = (w_b + L_{\mathrm{axial}})/v$ spent above threshold, scaling with axial particle length $L_{\mathrm{axial}}$.
- **Pulse Area ($A$):** Total integrated signal $A = \int V(t)\,dt = c_p\,H\,W$, where dimensionless pulse-shape factor $c_p$ depends on the beam/cell convolution profile (for instance, $c_p = 1/2$ for a triangular pulse or $\sqrt{\pi}/2$ for a Gaussian pulse).

For single roughly spherical cells of similar hydrodynamic profile, pulse width $W$ remains tightly bounded, so $A / H = c_p W$ stays nearly constant and singlets fall tightly along a narrow diagonal line on an FSC-A vs. FSC-H plot. When two cells stick end-to-end along the streamline, maximum cross-sectional height $H$ remains nearly unchanged (only one cell sits at the beam center at any instant), whereas axial length and transit duration $W$ nearly double! Thus the doublet's Area-to-Height ratio shifts sharply upward:

$$
\frac{(A/H)_{\mathrm{doublet}}}{(A/H)_{\mathrm{singlet}}} = \frac{W_{\mathrm{doublet}}}{W_{\mathrm{singlet}}}.
$$

Drawing a tight diagonal singlet gate eliminates end-to-end doublets cleanly. (Side-by-side doublets passing perpendicular to the flow axis can occasionally raise $H$ and $A$ proportionally; pairing FSC-A/FSC-H with an orthogonal SSC-W vs. SSC-H check catches additional asymmetric aggregates.)

### 3. Fluorescence-Minus-One (FMO) quantile boundaries vs. unstained controls

Because multicolor compensation introduces spreading variance $\sigma_{\mathrm{FMO}} = \sqrt{\sigma_{\mathrm{neg}}^2 + \sigma_{\mathrm{spread}}^2} \gg \sigma_{\mathrm{unstained}}$ into detector channel $j$ whenever bright co-expressed markers spill into $j$ (Module 4), setting a positivity gate on an **unstained control** ignores spreading completely and slices straight through the upper tail of truly negative cells!

An **FMO control** tube contains **every fluorophore in the full panel except channel $j$**—reproducing the exact biological autofluorescence and exact multicolor spillover spreading entering channel $j$ while guaranteeing zero specific staining in $j$. Approximating the compensated FMO negative distribution around mean $\mu_{\mathrm{FMO}}$ with spreading standard deviation $\sigma_{\mathrm{FMO}}$, the one-sided $99\text{th}$-percentile gate threshold ($z_{0.99} = 2.32635$, limiting false-positive spillover leaks to $1\%$) lies at:

$$
T_{99} = \mu_{\mathrm{FMO}} + z_{0.99}\,\sigma_{\mathrm{FMO}}.
$$

Isotype controls (irrelevant antibodies matched for immunoglobulin subclass) rarely fix this problem—and frequently worsen it—because commercial isotype antibodies differ in fluorophore-to-protein ($F/P$) ratio, aggregation state, and Fc-receptor affinity from the test antibody, whereas an FMO control isolates true optical background rigorously.

### 4. Poisson rare-event counting precision

When quantifying a rare biological subset (such as hematopoietic stem cells or antigen-specific T cells at frequency $f = 0.05\%$), the observed count $N_{\mathrm{pos}}$ across $N_{\mathrm{live}}$ live singlets follows a binomial distribution well approximated by $\mathrm{Poisson}(\lambda = f N_{\mathrm{live}})$ with standard deviation $\sqrt{N_{\mathrm{pos}}}$. The relative counting precision (Poisson CV) depends strictly on the **absolute number of target positive events collected**, not on total events alone:

$$
\mathrm{CV}_{\mathrm{count}} = \frac{\sqrt{N_{\mathrm{pos}}}}{N_{\mathrm{pos}}} = \frac{1}{\sqrt{N_{\mathrm{pos}}}}, \qquad N_{\mathrm{live,req}} = \frac{1}{f\,\mathrm{CV}_{\mathrm{target}}^2}.
$$

Achieving $5\%$ counting precision requires collecting at least $N_{\mathrm{pos}} = 400$ target events (meaning $800{,}000$ live singlets at $f = 0.05\%$); achieving $1\%$ precision demands $10{,}000$ target events ($20{,}000{,}000$ live singlets)!

## Fully worked example

Evaluate five synthetic gating, pulse-geometry, FMO, and rare-event QC benchmarks alongside the synthetic dataset `data/facs-gating-qc-synthetic.csv`:

1. **Sequential hierarchical gating yield ($P_{\mathrm{root}}$):**
   Starting from $N_0 = 200{,}000$ recorded events passing Time ($95.0\%$), Leukocyte scatter ($72.0\%$), Singlet FSC-A/H ($92.0\%$), Live viability ($88.0\%$), and $\mathrm{CD3}^+$ lineage ($45.0\%$) gates:
   $$
   P_{\mathrm{root}} = 100 \times (0.95)(0.72)(0.92)(0.88)(0.45) = 24.919\%\ (49{,}839\ \mathrm{events}).
   $$
   If harsh enzymatic tissue dissociation drops sample viability from $88.0\%$ to $60.0\%$ with all other conditional percentages unchanged, total root recovery plunges to:
   $$
   P_{\mathrm{root}} = 100 \times (0.95)(0.72)(0.92)(0.60)(0.45) = 16.991\%.
   $$

2. **Doublet Area-to-Height shift:**
   A spherical singlet has pulse width $W_{\mathrm{singlet}} = 2.50\ \mu\mathrm{s}$, whereas an end-to-end doublet with identical peak height $H$ stretches transit duration to $W_{\mathrm{doublet}} = 4.50\ \mu\mathrm{s}$. Its Area-to-Height ratio increases by:
   $$
   \frac{(A/H)_{\mathrm{doublet}}}{(A/H)_{\mathrm{singlet}}} = \frac{4.50}{2.50} = 1.800\ (+80.0\%\ \mathrm{above\ the\ singlet\ diagonal}).
   $$

3. **FMO $99\text{th}$-percentile boundary vs. mis-set unstained gate:**
   With FMO baseline mean $\mu_{\mathrm{FMO}} = 20.0$ and spreading SD $\sigma_{\mathrm{FMO}} = 280.0$:
   $$
   T_{99,\mathrm{FMO}} = 20.0 + (2.32635)(280.0) = 20.0 + 651.378 = 671.38.
   $$
   Had an analyst mistakenly drawn the $99\text{th}$-percentile boundary using an unstained control ($\sigma_{\mathrm{unstained}} = 80.0$), the threshold would sit at $20.0 + (2.32635)(80.0) = 206.11$—only $0.665\,\sigma_{\mathrm{FMO}}$ above the FMO mean, falsely classifying roughly $25\%$ of truly negative cells as marker-positive!

4. **Rare-event Poisson counting CV:**
   Collecting $N_{\mathrm{pos}} = 250$ target events out of $500{,}000$ live singlets ($0.0500\%$ frequency) gives counting precision:
   $$
   \mathrm{CV}_{\mathrm{count}} = \frac{100}{\sqrt{250}} = \frac{100}{15.8114} = 6.3246\%.
   $$

5. **Reconciling `data/facs-gating-qc-synthetic.csv`:**
   Across $4$ synthetic replicate runs per group (each `synthetic-original`, $100{,}000$ total events), the arithmetic group means of viable singlet percentages equal $88.50\%$ for `young_ctrl` (`88.4, 89.2, 87.8, 88.6`), $74.40\%$ for `aged_ctrl` (`74.0, 75.2, 73.6, 74.8`), and $82.00\%$ for `aged_treat` (`81.6, 82.4, 81.2, 82.8`). Reporting these descriptive summary means flags the viability gap before any downstream MFI comparison, without asserting causal proof from four technical replicates alone.

## Regimes and model breakdown

Standard manual gating and FMO rules encounter four well-known breakdown modes:

- **FMO blind spots for nonspecific antibody binding:** Because an FMO control omits the antibody of interest, it accurately quantifies optical autofluorescence and spillover spreading—yet it does **not** detect nonspecific sticky binding of the omitted antibody itself (for example, Fc$\gamma$R binding on myeloid macrophages when Fc-block is skipped, or polymer-dye aggregation). Pairing Fc-receptor blocking with antibody titration (Module 3) complements FMO gating.
- **Large nonspherical or multinucleated cells clipped by tight singlet gates:** Osteoclasts, megakaryocytes, cardiomyocytes, and mitotic telophase cells naturally exhibit elevated width-to-height ratios; blindly copying a lymphocyte diagonal FSC-A/H gate onto parenchymal tissue digests discards genuine biology.
- **Delayed apoptosis and fixable-dye staining kinetics:** Early apoptotic cells with intact plasma membranes exclude PI/7-AAD yet display phosphatidylserine (Annexin V$^+$) and altered transcriptomes; conversely, leaving live cells unwashed in fixable amine dye too long can elevate background staining.
- **Subjective manual polygon drift across batches:** Hand-drawn 2D gates introduce inter-analyst variability across high-dimensional panels ($>15$ markers), motivating reproducible algorithmic QC (FlowAI/PeacoQC time cleanup) and unsupervised clustering cross-checks (Module 11).

All gating yields, FMO thresholds, rare-event counts, and CSV replicate records in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical diagnostic or laboratory SOP claims.
