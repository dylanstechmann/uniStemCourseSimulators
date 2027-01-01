# Trajectory Inference, Pseudotime & Spliced/Unspliced RNA Velocity Limitations

## Learning aims

Snapshot single-cell RNA sequencing destroys every cell at the moment of lysis, freezing dynamic developmental differentiation, immune activation, and tissue repair into an unordered cloud of static gene-expression vectors. **Trajectory inference (pseudotime)** attempts to reconstruct continuous cellular progression by fitting principal curves, diffusion maps, or minimum spanning trees across dense transitional states, while **RNA velocity** goes one step further—exploiting the biochemical time lag between newly transcribed intronic **unspliced pre-mRNA ($u$)** and mature exonic **spliced mRNA ($s$)** to infer the instantaneous time derivative $ds/dt$ and directional arrows directly from a single snapshot!

Yet few single-cell tools are more frequently over-interpreted than colorful UMAP velocity streamlines! Without an explicit biological root or longitudinal time-series anchor, pseudotime is strictly **directionally unidentifiable** (reversible forward or backward), and RNA velocity routinely points **backward** whenever genes violate constant transcription/splicing/degradation rate assumptions (multi-rate kinetics, MURK) or when high-dimensional velocity vectors are projected onto distorted 2D UMAP neighborhoods! This module derives coupled splicing ODEs, phase-portrait steady-state slopes, mRNA half-lives, induction transients, cosine velocity projection probabilities, and exact MURK velocity-reversal failure modes.

Every rate constant, phase-portrait trajectory, half-life, and velocity calculation in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical developmental-pathology or lineage-reprogramming therapy claims, and zero FDA, IRB, or academic credentialing claims.

## Pseudotime ordering vs. mechanistic splicing kinetics

**Pseudotime** assigns each cell $i$ a one-dimensional scalar coordinate $\tau_i \in [0, 1]$ measuring arc length or random-walk diffusion distance along a low-dimensional manifold (such as a Diffusion Map eigenvector or Slingshot principal curve built on a cluster Minimum Spanning Tree). Two fundamental caveats govern every pseudotime curve:
1. **No intrinsic physical clock:** Uniform increments $\Delta \tau = 0.1$ do **not** correspond to equal hours of real biological time; fast transcriptional transitions traverse large gene-expression distances rapidly (high $d\tau/dt$), whereas slow metastable bottlenecks accumulate huge cell densities over small $\Delta \tau$.
2. **Directional symmetry without prior anchors:** Any undirected graph or principal curve looks mathematically identical whether traversed from A $\to$ B or B $\to$ A; the user must supply a validated root state (e.g., known stem-cell markers, metabolic pulse-chase labeling, or real longitudinal sampling timepoints) to orient pseudotime!

**RNA velocity** (La Manno et al., 2018; Bergen et al., 2020) breaks this static symmetry whenever $3'$-end or full-length scRNA-seq libraries capture both exonic reads (mature spliced mRNA $s$) and internal poly(A)-primed intronic reads (nascent unspliced pre-mRNA $u$). Because transcription produces $u$ *before* spliceosomes convert $u \to s$, an actively **inducing** gene shows an excess of unspliced pre-mRNA relative to its steady-state balance ($u > (\gamma/\beta) s$), whereas an actively **repressing** gene drops $u$ rapidly while lingering mature $s$ decays more slowly ($u < (\gamma/\beta) s$)!

## Derivation: Coupled splicing ODEs, phase portraits, induction kinetics & velocity projection

### 1. Coupled two-state splicing ODEs and steady-state phase portrait

For each gene $g$, model transcription at rate $\alpha(t)$, first-order splicing $u \to s$ at rate constant $\beta$, and mature mRNA degradation at rate constant $\gamma$:

$$
\frac{du}{dt} = \alpha(t) - \beta\,u, \qquad \frac{ds}{dt} = \beta\,u - \gamma\,s.
$$

At transcriptional steady state ($\dot{u} = \dot{s} = 0$), both abundances sit along a straight **steady-state diagonal** in the $(s, u)$ phase plane whose slope equals the dimensionless degradation-to-splicing ratio:

$$
u_{\mathrm{ss}} = \frac{\alpha}{\beta}, \qquad s_{\mathrm{ss}} = \frac{\alpha}{\gamma} \implies \frac{u_{\mathrm{ss}}}{s_{\mathrm{ss}}} = \frac{\gamma}{\beta} \equiv \gamma_{\mathrm{rel}}.
$$

The instantaneous **RNA velocity** of mature spliced transcript $s$ is directly proportional to vertical residual displacement from that steady-state line:

$$
v = \frac{ds}{dt} = \beta\,u - \gamma\,s = \beta\left(u - \gamma_{\mathrm{rel}}\,s\right).
$$

Cells located **above** the steady-state diagonal ($u > \gamma_{\mathrm{rel}} s$) carry positive velocity ($v > 0$, transcriptional **induction**); cells located **below** the diagonal ($u < \gamma_{\mathrm{rel}} s$) carry negative velocity ($v < 0$, transcriptional **repression**). Notice the characteristic **almond-shaped clockwise phase loop** traced in the $(s, u)$ plane as a gene switches ON ($\alpha: 0 \to \alpha_1$, upper arc) and later switches OFF ($\alpha: \alpha_1 \to 0$, lower arc)!

### 2. Induction transient and mature mRNA half-life

When a silent gene ($u(0) = 0$) undergoes an abrupt step activation to constant transcription rate $\alpha > 0$, integrating $\dot{u} = \alpha - \beta u$ yields exponential approach toward $u_\infty = \alpha / \beta$:

$$
u(t) = \frac{\alpha}{\beta}\left(1 - e^{-\beta t}\right).
$$

Conversely, when transcription shuts off ($\alpha = 0$) after $u$ clears rapidly ($\beta \gg \gamma$), mature mRNA decays exponentially as $s(t) = s_0 e^{-\gamma t}$, giving the **mature mRNA half-life**:

$$
t_{1/2} = \frac{\ln 2}{\gamma}.
$$

Because RNA velocity probes changes over the timescale of splicing and degradation ($t_{1/2} \approx 0.5\text{–}6\ \mathrm{h}$), it cannot resolve ultra-fast signaling events ($< 5\ \mathrm{min}$) or ultra-slow epigenetic drift spanning weeks unless intermediate states remain continuously populated!

### 3. Cosine transition similarity and 2D projection bias

Given a cell's high-dimensional velocity vector $\mathbf{v}_i$ and normalized displacement $\Delta \mathbf{x}_{ij} = \mathbf{x}_j - \mathbf{x}_i$ to a k-NN graph neighbor $j$, velocity-graph pipelines compute pairwise **cosine similarity**:

$$
\cos\theta_{ij} = \frac{\mathbf{v}_i \cdot \Delta\mathbf{x}_{ij}}{\|\mathbf{v}_i\|_2\,\|\Delta\mathbf{x}_{ij}\|_2},
$$

and convert $\cos\theta_{ij}$ via a temperature-scaled softmax kernel into neighbor transition probabilities $P_{ij} \propto \exp(\cos\theta_{ij} / \sigma_v)$ used to draw 2D arrows on UMAP/t-SNE embeddings. Because $P_{ij}$ is normalized strictly over *existing* $k$-NN neighbors in the static graph, **arrows can only point toward neighbors already present in the embedding**—visually smoothing noisy or zero velocity vectors into persuasive-looking coherent flows!

## Fully worked example

Evaluate five coupled synthetic RNA-velocity and phase-portrait benchmarks (using normalized splicing scale $\beta = 1.00\ \mathrm{h^{-1}}$ and degradation rate $\gamma = 0.250\ \mathrm{h^{-1}}$, steady-state slope $\gamma_{\mathrm{rel}} = 0.250$):

1. **Instantaneous RNA velocity ($v = \beta u - \gamma s$) during induction vs. repression:**
   For an inducing cell observed at $u = 12.0$ and $s = 28.0$:
   $$
   v = (1.00)(12.0) - (0.250)(28.0) = 12.0 - 7.00 = +5.00\ \mathrm{h^{-1}}
   $$
   (positive spliced accumulation, above the steady-state line $u_{\mathrm{ss}} = 7.00$). For a repressing cell at $u = 4.00$ and $s = 40.0$:
   $$
   v = (1.00)(4.00) - (0.250)(40.0) = 4.00 - 10.00 = -6.00\ \mathrm{h^{-1}}
   $$
   (net mRNA decay, below the steady-state line $u_{\mathrm{ss}} = 10.0$).

2. **Mature mRNA degradation half-life ($t_{1/2}$) at $\gamma = 0.350\ \mathrm{h^{-1}}$:**
   $$
   t_{1/2} = \frac{\ln 2}{0.350\ \mathrm{h^{-1}}} = \frac{0.693147}{0.350} = 1.9804\ \mathrm{h}.
   $$

3. **Unspliced pre-mRNA induction transient ($u(t)$):**
   Starting from $u(0) = 0$ after step activation $\alpha = 20.0\ \mathrm{h^{-1}}$ with $\beta = 2.00\ \mathrm{h^{-1}}$ ($u_\infty = \alpha/\beta = 10.0$), at $t = 0.500\ \mathrm{h}$ ($\beta t = 1.00$):
   $$
   u(0.500) = 10.0\left(1 - e^{-1.00}\right) = 10.0(1 - 0.367879) = 6.3212.
   $$

4. **Cosine velocity alignment ($\cos\theta$) with a $k$-NN neighbor displacement:**
   For velocity vector $\mathbf{v} = (3.0,\ 4.0)$ ($\|\mathbf{v}\|_2 = 5.0$) and neighbor shift $\Delta\mathbf{x} = (4.0,\ 3.0)$ ($\|\Delta\mathbf{x}\|_2 = 5.0$):
   $$
   \cos\theta = \frac{(3.0)(4.0) + (4.0)(3.0)}{(5.0)(5.0)} = \frac{12.0 + 12.0}{25.0} = \frac{24.0}{25.0} = 0.9600.
   $$

5. **Multi-rate kinetics (MURK) velocity-reversal artifact:**
   During erythroid or terminal differentiation bursts, a gene whose true steady-state ratio is $\gamma_{\mathrm{true}} = 0.150\ \mathrm{h^{-1}}$ undergoes a sharp transcription boost, producing an inducing cell at $u = 15.0, s = 80.0$ (true velocity $v_{\mathrm{true}} = 15.0 - 0.150(80.0) = +3.00\ \mathrm{h^{-1}}$). When a naive single-rate steady-state fit overestimates the slope through upper-quantile burst cells as $\gamma_{\mathrm{fit}} = 0.250\ \mathrm{h^{-1}}$, it computes:
   $$
   v_{\mathrm{fit}} = (1.00)(15.0) - (0.250)(80.0) = 15.0 - 20.0 = -5.00\ \mathrm{h^{-1}},
   $$
   flipping the predicted differentiation arrow **completely backward** from $+3.00$ to $-5.00\ \mathrm{h^{-1}}$!

## Regimes and model breakdown

Trajectory inference and RNA velocity demand extreme skepticism across four documented failure modes:

- **Multi-rate kinetics (MURK) and regulated splicing/degradation:** Classic velocity assumes constant $\beta$ and $\gamma$ and a single step-function $\alpha \in \{0, \alpha_{\max}\}$. Whenever transcription accelerates in a second late-stage boost (e.g., hemoglobin genes during erythropoiesis) or microRNAs / RNA-binding proteins alter $\gamma(t)$ dynamically, the naive steady-state regression slope becomes badly biased and reverses velocity arrows!
- **Intron-poor genes and $3'$-capture priming bias:** Standard $3'$ droplet scRNA-seq captures unspliced pre-mRNA only accidentally via internal poly(A)-rich stretches inside introns. Intronless genes (many histones) and short genes lacking internal A-tracts yield near-zero $u$ counts and drop out of velocity estimation completely, leaving a tiny biased subset of long intron-rich genes steering the global arrow field!
- **2D UMAP streamline hallucination:** Projecting $2{,}000$-dimensional velocity vectors through cosine-weighted $k$-NN kernels onto a 2D UMAP plot can generate sleek, consistent streamlines even when high-dimensional single-gene phase portraits show pure noise or poor fit likelihoods! Always inspect raw $(s, u)$ phase-portrait scatter plots of the top velocity-driving genes individually!
- **True causal time validation requires experimental clocks:** Metabolic RNA labeling (4sU pulse-chase sequencing such as scNT-seq / Dynamo), genetic lineage barcoding (CRISPR scars / mitochondrial somatic variants), or real longitudinal timepoints remain indispensable to validate inferred trajectory directions rigorously.

All splicing rate constants, phase-portrait coordinates, half-lives, and velocity vectors in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical diagnostic or regenerative-therapy claims.
