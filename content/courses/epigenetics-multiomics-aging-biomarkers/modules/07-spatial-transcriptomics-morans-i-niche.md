# Spatial Transcriptomics & Tissue-Niche Autocorrelation: Moran's I, Ligand–Receptor Proximity & Resolution Limits

## Learning aims

Dissociating a solid organ into single-cell suspensions destroys the physical tissue architecture that actually dictates cellular aging: whether a senescent fibroblast sits isolated inside healthy parenchyma or forms an inflammatory SASP cluster right next to stem-cell niches fundamentally alters downstream pathology. Spatial transcriptomics and spatial epigenomics preserve $(x, y)$ coordinates alongside molecular profiles, yet rigorous spatial inference requires more than visually inspecting colored tissue maps. Spot-based capture arrays average multiple neighboring cells into each barcoded spot, optical Nyquist sampling limits cap the finest resolvable niche wavelength, paracrine cytokines decay sharply over tens of micrometers via reaction–diffusion physics, and imperfect cell segmentation bleeds transcripts across adjacent membranes. In this module we derive global Moran's $I$ spatial autocorrelation and its exact negative null expectation, derive the reaction–diffusion paracrine decay length $\lambda_s$ and distance-weighted ligand–receptor proximity score, compute multicellular spot-mixing counts and spatial Nyquist bounds, and audit segmentation spillover artifacts.

## Physical modalities and resolution trade-offs in spatial omics

Spatial profiling platforms span two complementary technical classes:
1. **Spot-barcoded spatial capture arrays (e.g., Visium-style grids):** Deposit spatially barcoded oligo-dT capture spots of diameter $d_{\mathrm{spot}}$ (typically $55\ \mu\mathrm{m}$ on legacy grids, shrinking toward $2$–$10\ \mu\mathrm{m}$ on high-density bead/nanoball arrays) arranged at center-to-center pitch $p_{\mathrm{spot}}$ (commonly $100\ \mu\mathrm{m}$ on hexagonal grids). Unbiased whole-transcriptome capture is paired with multicellular averaging inside each spot and blind gaps between spots.
2. **Imaging-based in situ hybridization and sequencing (MERFISH, seqFISH, Xenium-style panels):** Achieve subcellular optical localization ($< 0.5\ \mu\mathrm{m}$) across curated panels of hundreds to thousands of genes, yet require algorithmic **cell segmentation** (expanding nuclear DAPI boundaries outward or tracing membrane stains) to assign transcripts to individual cells—introducing membrane spillover error whenever tightly packed cells interdigitate.

Across both modalities, verifying whether a putative senescence, fibrotic, or immune-infiltration gene program forms genuine spatially coherent niches rather than random spatial scatter demands formal spatial statistics and biophysical transport bounds.

## Derivation: Moran's $I$, paracrine decay length, ligand–receptor scoring, and sampling resolution

### 1. Global Moran's $I$ spatial autocorrelation and exact null expectation

Consider $N$ spatial capture spots (or segmented cells) carrying normalized expression values $x_1, \dots, x_N$ with sample mean $\bar{x} = \frac{1}{N}\sum_{i=1}^{N} x_i$, connected by a non-negative spatial adjacency weight matrix $w_{ij}$ (with $w_{ii} = 0$ and total weight sum $W = \sum_{i=1}^{N}\sum_{j=1}^{N} w_{ij}$). Global **Moran's $I$** measures the weighted spatial cross-covariance normalized by sample variance:

$$\begin{aligned}
I &= \frac{N}{W}\,\frac{\sum_{i=1}^{N}\sum_{j=1}^{N} w_{ij}\,(x_i - \bar{x})(x_j - \bar{x})}{\sum_{i=1}^{N}(x_i - \bar{x})^2}.
\end{aligned}$$

Positive values ($I > E[I_0]$) indicate **spatial clustering** (high-expression spots sit adjacent to high-expression spots, as in localized SASP or fibrotic foci); negative values ($I < E[I_0]$) indicate **spatial dispersion or checkerboard alternation** (such as Delta–Notch lateral inhibition). Crucially, under the null hypothesis of complete spatial randomness (random permutation of values across spots), because the centered deviations sum identically to zero ($\sum_{i} (x_i - \bar{x}) = 0$), any pair $(x_i - \bar{x})$ and $(x_j - \bar{x})$ with $i \neq j$ is slightly negatively correlated, yielding the exact finite-sample null expectation:

$$\begin{aligned}
E[I_0] &= -\frac{1}{N - 1}.
\end{aligned}$$

On small niche patches ($N = 4$ to $20$), mistaking $E[I_0]$ for $0$ systematically biases autocorrelation tests; as $N \to \infty$, $E[I_0] \to 0^-$.

### 2. Reaction–diffusion paracrine decay length and ligand–receptor proximity score

A secreted paracrine cytokine or SASP factor (such as IL-6 or TGF-$\beta$) diffusing through extracellular matrix with effective diffusivity $D_{\mathrm{eff}}$ ($\mu\mathrm{m}^2/\mathrm{s}$) while being consumed by receptor-mediated cellular uptake and matrix clearance at first-order rate $k_{\mathrm{up}}$ ($\mathrm{s}^{-1}$) obeys the steady-state screened Helmholtz reaction–diffusion equation $D_{\mathrm{eff}} \nabla^2 c - k_{\mathrm{up}} c = 0$. Balancing diffusion against uptake defines the characteristic **paracrine signaling decay length** $\lambda_s$:

$$\begin{aligned}
\lambda_s &= \sqrt{\frac{D_{\mathrm{eff}}}{k_{\mathrm{up}}}}, \qquad c(r) \propto \exp\!\left(-\frac{r}{\lambda_s}\right).
\end{aligned}$$

Typical inflammatory cytokines in dense mammalian tissue exhibit $\lambda_s \approx 50$ to $150\ \mu\mathrm{m}$ (roughly $3$ to $10$ cell diameters). Accordingly, evaluating paracrine communication between a sender spot $i$ expressing normalized ligand $L_i$ and a receiver spot $j$ expressing cognate receptor $R_j$ separated by Euclidean distance $r_{ij}$ requires weighting the product $L_i R_j$ by the biophysical spatial decay kernel:

$$\begin{aligned}
S_{ij} &= L_i\,R_j\,\exp\!\left(-\frac{r_{ij}}{\lambda_s}\right).
\end{aligned}$$

Ignoring spatial distance—as dissociated scRNA-seq ligand–receptor tools must do—assigns high interaction scores even when sender and receiver populations occupy anatomically isolated tissue compartments separated by millimeters!

### 3. Multicellular spot mixing and spatial Nyquist sampling limit

On a circular capture spot of diameter $d_{\mathrm{spot}}$ covering monolayer tissue cells of average footprint area $A_{\mathrm{cell}}$, the expected number of cells mixed into each spot's RNA pool is simply the geometric area ratio:

$$\begin{aligned}
N_{\mathrm{cells/spot}} &= \frac{\pi (d_{\mathrm{spot}}/2)^2}{A_{\mathrm{cell}}}.
\end{aligned}$$

Meanwhile, by the Shannon–Nyquist spatial sampling theorem, a periodic array of capture spots spaced at center-to-center pitch $p_{\mathrm{spot}}$ cannot resolve periodic micro-niches or alternating cell layers with spatial wavelength shorter than twice the sampling pitch:

$$\begin{aligned}
\Lambda_{\min} &= 2\,p_{\mathrm{spot}}.
\end{aligned}$$

Any micro-anatomical structure finer than $\Lambda_{\min}$ aliases into lower spatial frequencies or disappears into intra-spot compositional averaging, requiring spatial deconvolution (Module 8) or subcellular imaging validation.

## Fully worked example

Consider the synthetic tissue-niche spatial benchmark `SynSpat-7`:

1. **Exact Global Moran's $I$ on a 4-spot linear niche transect:**
   Arrange $N = 4$ spots along a 1D tissue transect (`1 — 2 — 3 — 4`) with symmetric nearest-neighbor binary weights ($w_{12} = w_{21} = w_{23} = w_{32} = w_{34} = w_{43} = 1$, all other $w_{ij} = 0$, total weight sum $W = 6$).
   - **Gradient transect (`base`):** centered expression vector $\mathbf{z} = x - \bar{x} = (+3, +1, -1, -3)$:

$$\begin{aligned}
\sum_{i=1}^{4} z_i^2 &= 3^2 + 1^2 + (-1)^2 + (-3)^2 = 20, \\
\sum_{i,j} w_{ij} z_i z_j &= 2\big[(3)(1) + (1)(-1) + (-1)(-3)\big] = 2(3 - 1 + 3) = 10, \\
I &= \frac{4}{6} \times \frac{10}{20} = \frac{1}{3} = 0.3333.
\end{aligned}$$

     Compare against exact random null expectation $E[I_0] = -1 / (4 - 1) = -0.3333$: the spatial gradient sits $+0.6667$ units above the null mean!
   - **Steeper polarized domain (`q-02`):** centered expression $\mathbf{z} = (+4, +2, -2, -4)$ gives $\sum z_i^2 = 16 + 4 + 4 + 16 = 40$ and $\sum w_{ij} z_i z_j = 2[(4)(2) + (2)(-2) + (-2)(-4)] = 2(8 - 4 + 8) = 24$, yielding $I = (4 / 6) \times (24 / 40) = 0.4000$.

2. **Paracrine cytokine decay length $\lambda_s$ and distance-weighted ligand–receptor score:**
   For effective diffusivity $D_{\mathrm{eff}} = 36.0\ \mu\mathrm{m}^2/\mathrm{s}$ and tissue uptake/clearance rate $k_{\mathrm{up}} = 0.0025\ \mathrm{s}^{-1}$:

$$\begin{aligned}
\lambda_s &= \sqrt{\frac{36.0}{0.0025}} = \sqrt{14{,}400} = 120.0\ \mu\mathrm{m}.
\end{aligned}$$

   Evaluating a sender–receiver pair separated by $r_{ij} = 60.0\ \mu\mathrm{m}$ ($r_{ij}/\lambda_s = 0.50$) with normalized ligand $L_i = 0.80$ and receptor $R_j = 0.75$:

$$\begin{aligned}
S_{ij} &= (0.80)(0.75)\exp\!\left(-\frac{60.0}{120.0}\right) = 0.60 \times 0.606531 = 0.3639.
\end{aligned}$$

3. **Multicellular spot-capture averaging and spatial Nyquist resolution limit:**
   For a $d_{\mathrm{spot}} = 55.0\ \mu\mathrm{m}$ capture spot (radius $27.5\ \mu\mathrm{m}$, capture area $\pi (27.5)^2 = 2{,}375.83\ \mu\mathrm{m}^2$) placed over cells of mean area $A_{\mathrm{cell}} = 220.0\ \mu\mathrm{m}^2$:

$$\begin{aligned}
N_{\mathrm{cells/spot}} &= \frac{2{,}375.83}{220.0} = 10.80\ \text{cells per spot}.
\end{aligned}$$

   With center-to-center grid pitch $p_{\mathrm{spot}} = 100.0\ \mu\mathrm{m}$, the spatial Nyquist limit is $\Lambda_{\min} = 2 \times 100.0 = 200.0\ \mu\mathrm{m}$: fine cellular layers thinner than $200\ \mu\mathrm{m}$ cannot be cleanly resolved without aliasing.

## Regimes, model breakdown and non-clinical scope

Moran's $I$, steady-state reaction–diffusion kernels, and 2D area-ratio estimates frame spatial niche biology rigorously, yet encounter four structural failure modes in real tissue sections:
- **Cell-segmentation transcript spillover:** On high-resolution imaging platforms, expanding nuclear polygons into dense tissue assigns transcripts belonging to an adjacent immune or stromal neighbor into the wrong cell—manufacturing fake autocrine ligand–receptor co-expression inside single segmented profiles!
- **Tissue-edge truncation and anisotropic extracellular barriers:** Fibrotic collagen scars, basement membranes, and blood-vessel lumens create zero-flux reflective boundaries and directional fluid advection rather than isotropic unbounded diffusion, distorting true signaling ranges away from simple radial $\exp(-r/\lambda_s)$ curves.
- **2D histological slice bias of 3D niches:** A $5$–$10\ \mu\mathrm{m}$ tissue cryosection slices obliquely through 3D spherical niches; a sender cell located $15\ \mu\mathrm{m}$ above or below the imaging plane signals into the slice invisibly, producing apparent "orphan" receptor activation with no in-plane ligand source.
- **Scale dependence of Moran's $I$:** A global scalar Moran's $I$ averages over the entire tissue section and can miss small focal SASP micro-clusters occupying $< 2\%$ of the slide; local indicators of spatial association (Local Moran's $I_i$ / Getis–Ord $G_i^*$) and multi-scale Gaussian process models are needed for focal anomaly detection.

All spatial grids, transport parameters, and expression scores for `SynSpat-7` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no university credit, includes zero actionable wet-lab histology, probe-hybridization, or tissue-sectioning protocols, and makes strictly zero clinical, diagnostic, or pathology claims.
