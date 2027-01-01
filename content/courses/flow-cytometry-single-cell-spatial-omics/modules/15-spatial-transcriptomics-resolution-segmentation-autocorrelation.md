# Spatial Transcriptomics: Capture Spot Resolution, Cell Segmentation Bleed-Through & Tissue Autocorrelation

## Learning aims

Dissociating a solid tissue into single-cell suspension for flow cytometry or droplet scRNA-seq inevitably destroys **spatial architecture**—erasing which immune cells infiltrate an aging fibrotic niche, which glial cells contact stressed neurons, and which morphogen gradients polarize epithelial crypts! **Spatial transcriptomics** preserves two-dimensional $(x, y)$ coordinates directly across histological tissue sections via two major technological families: (1) **array-based spatial barcoding** (capturing polyadenylated mRNA released from permeabilized tissue onto spatially barcoded capture spots of diameter $d_s = 2\text{–}55\ \mu\mathrm{m}$), and (2) **imaging-based in situ hybridization / sequencing** (MERFISH, seqFISH, Xenium-style cyclic fluorescence decoding of hundreds to thousands of individual RNA molecules at sub-micron optical resolution).

Each family carries distinct physical resolution limits and quantitative artifacts: multi-cell capture spots blend $3\text{–}15$ neighboring cells into one composite mixture and suffer **lateral mRNA diffusion blur** during permeabilization, whereas subcellular imaging platforms suffer **cell-segmentation boundary bleed-through** (misassigning boundary transcripts from a touching neighbor into the wrong cell, creating fake hybrid phenotypes) and **2D optical sectioning truncation**! This module derives capture-array areal fill fraction and spot cell occupancy, 2D Einstein lateral diffusion blur $r_{\mathrm{rms}} = \sqrt{4 D t}$, linear spot cell-type deconvolution, segmentation bleed-through contamination, and exact **Moran's $I$** spatial autocorrelation statistics.

Every array pitch, diffusivity, deconvolution mixture, and Moran's $I$ lattice in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical histopathology, digital pathology biopsy interpretation, or cancer-margin diagnostic claims, and zero CLIA, CAP, FDA, IRB, or academic credentialing claims.

## Spatial barcoding arrays vs. subcellular imaging: physical resolution trade-offs

Understanding any spatial transcriptomics map starts with geometry and mass transport:
1. **Capture-array resolution and dead space:** In a hexagonal capture array with circular barcoded spots of diameter $d_s$ ($r_s = d_s / 2$) arranged on center-to-center pitch $p > d_s$, each spot captures transcripts across area $A_s = \pi r_s^2$, while the hexagonal Voronoi tile per spot covers area $A_{\mathrm{hex}} = \frac{\sqrt{3}}{2} p^2$. The captured **areal fill fraction** $f_{\mathrm{fill}} = A_s / A_{\mathrm{hex}}$ leaves $(1 - f_{\mathrm{fill}})$ as blind inter-spot dead space! At $d_s = 55\ \mu\mathrm{m}$ and $p = 100\ \mu\mathrm{m}$, over $72\%$ of tissue area sits between spots, and every spot averages $\sim 5\text{–}10$ cells together. Sub-10 $\mu\mathrm{m}$ bead arrays (Slide-seq / Stereo-seq / HD-binning) shrink spot area toward subcellular dimensions ($< 1$ cell/spot) at the price of much lower UMI capture sensitivity per bin!
2. **Imaging-based subcellular decoding:** Cyclic fluorescence encoding resolves individual transcripts to $\sim 200\text{–}300\ \mathrm{nm}$ laterally with high sensitivity for a curated panel ($300\text{–}5{,}000$ genes), yet must still draw polygon cell masks around stained nuclei/membranes—where even a $1\text{–}2\ \mu\mathrm{m}$ segmentation error across tightly packed epithelia or lymphoid follicles leaks neighbor transcripts straight across cell boundaries!

## Derivation: Spot occupancy, lateral permeabilization diffusion, bleed-through & Moran's $I$

### 1. Hexagonal fill fraction and expected cells per capture spot

For circular capture spots of radius $r_s = d_s / 2$ on a hexagonal lattice of pitch $p$ overlying a tissue slice of areal cell density $\rho_{\mathrm{cell}}$ ($\mathrm{cells/\mu m^2}$):

$$
A_s = \pi r_s^2, \qquad A_{\mathrm{hex}} = \frac{\sqrt{3}}{2} p^2, \qquad f_{\mathrm{fill}} = \frac{A_s}{A_{\mathrm{hex}}}, \qquad E[N_{\mathrm{cell/spot}}] = A_s\,\rho_{\mathrm{cell}}.
$$

### 2. Lateral mRNA diffusion during tissue permeabilization

During array-based capture, enzymatic or detergent permeabilization releases cellular mRNA to diffuse vertically across tissue thickness $h \approx 10\ \mu\mathrm{m}$ down onto the glass capture oligos—yet Brownian diffusion acts isotropically in all directions! Over permeabilization time $t_{\mathrm{perm}}$ at effective lateral cytosolic/matrix diffusivity $D$, the 2D **root-mean-square lateral diffusion blur radius** obeys Einstein's diffusion law:

$$
r_{\mathrm{rms}} = \sqrt{4\,D\,t_{\mathrm{perm}}}.
$$

Over-permeabilizing a fragile or aged tissue section lets transcripts wander tens of micrometers laterally across histological boundaries, smearing sharp epithelial–stromal interfaces before hybridization!

### 3. Linear spot deconvolution and segmentation bleed-through

In a multi-cell spot containing cell types with fractions $\mathbf{p}_s = (p_{s,1}, \dots, p_{s,K})^T$ ($\sum_k p_{s,k} = 1$) and reference single-cell expression signature matrix $\mathbf{W}$, expected spot expression satisfies the convex linear mixture model:

$$
\mathbf{y}_s = \mathbf{W}\,\mathbf{p}_s + \boldsymbol{\varepsilon}_s.
$$

For a two-cell-type mixture ($p_A + p_B = 1$) on a marker gene with pure-reference levels $w_A$ and $w_B$, observed spot expression $y = w_A p_A + w_B(1 - p_A)$ inverts linearly:

$$
p_A = \frac{y - w_B}{w_A - w_B}.
$$

In imaging-based spatial assays, if cell $A$ has zero intrinsic expression of neighbor $B$'s abundant marker ($E_A = 0$, $E_B > 0$) and an overly dilated segmentation polygon misassigns fraction $\phi$ of neighbor $B$'s transcript pool into $A$, the **spurious bleed-through count** entering $A$ equals:

$$
E_{A,\mathrm{bleed}} = \phi\,E_B.
$$

Because $E_B$ can exceed $100$ copies in secretory or epithelial cells, even $\phi = 15\%$ boundary overlap injects $15+$ transcripts into an adjacent macrophage or T cell, fabricating illusory "epithelial-expressing immune cells"!

### 4. Global Moran's $I$ spatial autocorrelation

To test quantitatively whether a gene's expression $\{x_1, \dots, x_N\}$ (centered as $z_i = x_i - \bar{x}$) clusters spatially across $N$ spots/cells linked by symmetric spatial weight matrix $W = [w_{ij}]$ (with $w_{ii} = 0$ and total weight sum $S_0 = \sum_{i=1}^N \sum_{j=1}^N w_{ij}$), spatial statistics evaluates **Moran's $I$**:

$$
I = \frac{N}{S_0}\,\frac{\sum_{i=1}^{N}\sum_{j=1}^{N} w_{ij}\,z_i\,z_j}{\sum_{i=1}^{N} z_i^2}.
$$

Under random spatial permutation (zero spatial pattern), $\mathbb{E}[I] = -1 / (N - 1) \approx 0$. Values approaching $+1$ signify strong positive **spatial clustering** (smooth anatomical domains or niches); values approaching $-1$ signify checkerboard negative autocorrelation (alternating repulsion).

## Fully worked example

Evaluate five coupled synthetic spatial-transcriptomics resolution, diffusion, bleed-through, deconvolution, and autocorrelation benchmarks:

1. **Hexagonal fill fraction ($f_{\mathrm{fill}}$) and expected cells per spot ($E[N_{\mathrm{cell/spot}}]$):**
   For $d_s = 55.0\ \mu\mathrm{m}$ ($r_s = 27.5\ \mu\mathrm{m}$) spots on $p = 100.0\ \mu\mathrm{m}$ hexagonal pitch:
   $$
   A_s = \pi (27.5)^2 = 2{,}375.83\ \mu\mathrm{m^2}, \qquad A_{\mathrm{hex}} = \frac{\sqrt{3}}{2}(100.0)^2 = 8{,}660.25\ \mu\mathrm{m^2},
   $$
   $$
   f_{\mathrm{fill}} = 100 \times \frac{2{,}375.83}{8{,}660.25} = 27.434\%.
   $$
   At tissue cell density $\rho_{\mathrm{cell}} = 0.00250\ \mathrm{cells/\mu m^2}$ ($2{,}500\ \mathrm{cells/mm^2}$), expected occupancy per $55\ \mu\mathrm{m}$ spot is:
   $$
   E[N_{\mathrm{cell/spot}}] = (2{,}375.83)(0.00250) = 5.9396\ \mathrm{cells/spot}.
   $$
   Shrinking capture diameter to $d_s = 10.0\ \mu\mathrm{m}$ ($r_s = 5.00\ \mu\mathrm{m}$, $A_s = 78.5398\ \mu\mathrm{m^2}$) reduces expected occupancy into the subcellular regime:
   $$
   E[N_{\mathrm{cell/spot}}] = (78.5398)(0.00250) = 0.19635\ \mathrm{cells/spot}.
   $$

2. **Lateral permeabilization diffusion radius ($r_{\mathrm{rms}}$):**
   With effective lateral diffusivity $D = 2.50\ \mu\mathrm{m^2/s}$ over excessive permeabilization time $t_{\mathrm{perm}} = 900.0\ \mathrm{s}$ ($15.0\ \mathrm{min}$):
   $$
   r_{\mathrm{rms}} = \sqrt{4(2.50)(900.0)} = \sqrt{9{,}000} = 94.868\ \mu\mathrm{m},
   $$
   nearly an entire spot pitch of blurring!

3. **Cell-segmentation bleed-through contamination:**
   An epithelial cell carrying $E_B = 120.0$ marker transcripts touches a macrophage ($E_A = 0.0$) with $\phi = 15.0\%$ boundary misassignment, injecting:
   $$
   E_{A,\mathrm{bleed}} = (0.150)(120.0) = 18.00\ \mathrm{spurious\ transcripts}.
   $$

4. **Exact Moran's $I$ on a 6-spot linear tissue transect:**
   Six contiguous spots ($N = 6$) linked to immediate left/right neighbors ($5$ undirected edges, symmetric binary $S_0 = 10$) display a sharp niche boundary with centered expression $\mathbf{z} = (+2, +2, +2, -2, -2, -2)$:
   $$
   \sum_{i=1}^{6} z_i^2 = 6(4) = 24,
   $$
   $$
   \sum_{i,j} w_{ij} z_i z_j = 2\left[(2)(2) + (2)(2) + (2)(-2) + (-2)(-2) + (-2)(-2)\right] = 2(4 + 4 - 4 + 4 + 4) = 24,
   $$
   $$
   I = \frac{6}{10}\cdot\frac{24}{24} = 0.6000,
   $$
   confirming strong positive spatial segregation across the boundary!

5. **Two-cell-type spot deconvolution ($p_A$):**
   On a marker with pure reference abundance $w_A = 100.0$ in cell type A and $w_B = 20.0$ in cell type B, an observed composite spot value $y = 76.0$ implies:
   $$
   p_A = 100 \times \frac{76.0 - 20.0}{100.0 - 20.0} = 100 \times \frac{56.0}{80.0} = 70.00\%.
   $$

## Regimes and model breakdown

Spatial transcriptomics analyses routinely misinterpret four physical and statistical artifacts:

- **Cell-type composition masquerading as "spatially variable gene regulation":** A huge Moran's $I$ ($+0.60$) on a spot-level map does **not** prove that individual cells upregulate that gene in response to a spatial niche! Often, the gene is constitutively constant inside epithelial cells, and Moran's $I$ simply rediscovers that epithelial cells occupy the left half of the section while stroma occupies the right! Testing true cell-intrinsic spatial regulation requires conditioning on deconvolved cell-type proportions (or testing within single cell types after segmentation bleed-through filtering!).
- **2D histological sectioning truncation ($z$-axis partial volume):** A $5\text{–}10\ \mu\mathrm{m}$ tissue cryosection slices straight through $12\text{–}20\ \mu\mathrm{m}$ mammalian cells, capturing cytoplasmic caps without nuclei for some cells and partial nuclei without polarized apical/basal cytoplasm for others—distorting apparent cell-type abundance and total transcript counts per cell.
- **Nuclear-expansion segmentation vs. membrane-stain segmentation:** Expanding DAPI nuclear masks uniformly by a fixed $5\ \mu\mathrm{m}$ radius fails severely for elongated fibroblasts, branching astrocytes/microglia, and tightly packed lymphocytes; membrane stains (E-cadherin, $\mathrm{Na}^+/\mathrm{K}^+$-ATPase) plus transcript-aware probabilistic segmentation (Baysor-style models) sharply curtail bleed-through.
- **Spot-level ligand–receptor co-expression false positives:** Detecting ligand $L$ and receptor $R$ inside the same $55\ \mu\mathrm{m}$ spot proves neither direct physical cell–cell contact nor active downstream signaling—the two genes may reside on non-contacting cells separated by $40\ \mu\mathrm{m}$ inside the same capture circle!

All array pitches, diffusivities, deconvolution numbers, and Moran's $I$ calculations in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical histopathology or biopsy-diagnostic claims.
