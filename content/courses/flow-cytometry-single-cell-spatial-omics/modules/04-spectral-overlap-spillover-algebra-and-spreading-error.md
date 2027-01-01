# Spectral Overlap, Spillover Matrix Algebra & Compensation Spreading Error

## Learning aims

Organic fluorophores, tandem polymer dyes, and phycobiliproteins do not emit monochromatic spectral lines; their broad asymmetric emission tails span $100\text{–}200\ \mathrm{nm}$, inevitably leaking photons into neighboring bandpass filter channels. In a conventional $K$-color polychromatic panel employing $K$ dedicated detectors, raw fluorescence measurements mix every fluorophore's primary emission with cross-channel spillover from other dyes on the same cell. **Fluorescence compensation** unscrambles those mean optical mixtures through exact $K \times K$ linear matrix inversion—yet it hides a subtle, unavoidable statistical trap: subtracting the *mean* spillover removes bias, but subtracting noisy photon measurements *adds* their variances, creating **compensation spreading error** that limits biological resolution even when compensation is mathematically exact!

This module develops fluorescence compensation and error propagation rigorously from linear algebra and Poisson statistics: constructing the column-normalized spillover matrix $\mathbf{S}$ from matched single-stained controls, solving the $2 \times 2$ and general $K \times K$ inverse system $\mathbf{x} = \mathbf{S}^{-1}\mathbf{y}$, propagating diagonal shot-noise covariance through $\mathbf{S}^{-1}$ to quantify post-compensation spreading variance, computing the Roederer **Spillover Spreading Matrix (SSM)**, and diagnosing over-/under-compensation artifacts versus true physical spreading.

Every fluorescence intensity, spillover coefficient, and spreading benchmark in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical leukemia/lymphoma immunophenotyping or MRD diagnostic panels, zero patient sample guidance, and zero CLIA, CAP, FDA, IRB, or academic credentialing claims.

## Linear mixing, single-stain calibration, and the difference between mean bias and variance

For an individual cell carrying true fluorophore abundance vector $\mathbf{x} = (x_1, \dots, x_K)^T$ (expressed in each dye's primary detector scale), the expected fluorescence intensity vector $\boldsymbol{\mu}_y$ recorded across the $K$ bandpass detectors satisfies the linear mixing equation:

$$
\mathbf{y} = \mathbf{S}\,\mathbf{x} + \boldsymbol{\varepsilon},
$$

where $\mathbf{S} \in \mathbb{R}^{K \times K}$ is the **spillover matrix** and $\boldsymbol{\varepsilon}$ represents zero-mean photon shot noise plus electronic noise. Column $j$ of $\mathbf{S}$ records the relative emission profile of fluorophore $j$ across all $K$ detectors, normalized so its primary-detector diagonal entry equals unity ($S_{jj} = 1$). Off-diagonal element $S_{ij}$ ($i \neq j$) is the fractional spillover of fluorophore $j$ into secondary detector $i$, measured experimentally from a **single-stained control** carrying exclusively fluorophore $j$:

$$
S_{ij} = \frac{\mathrm{MFI}_{i,\mathrm{pos}}^{(j)} - \mathrm{MFI}_{i,\mathrm{neg}}^{(j)}}{\mathrm{MFI}_{j,\mathrm{pos}}^{(j)} - \mathrm{MFI}_{j,\mathrm{neg}}^{(j)}} = \frac{\Delta \mathrm{MFI}_i^{(j)}}{\Delta \mathrm{MFI}_j^{(j)}}.
$$

Subtracting a matched unstained negative control (carrying identical autofluorescence background) ensures that $S_{ij}$ reflects pure fluorophore spectroscopy rather than baseline offsets. Crucially, the single-stain control must be **at least as bright** as experimental sample events and carry the **exact same fluorophore molecule** (especially for tandem dyes like PE-Cy7 or APC-Cy7, whose tandem coupling efficiency varies across antibody lots and degrades under fixation or light exposure!).

## Derivation: Exact matrix inversion, 2-channel formula, variance propagation & SSM

### 1. Exact compensation via $\mathbf{S}^{-1}$ and the 2-channel closed form

When $\mathbf{S}$ is nonsingular ($\det\mathbf{S} \neq 0$), applying the **compensation matrix** $\mathbf{C} = \mathbf{S}^{-1}$ recovers an unbiased linear estimator $\hat{\mathbf{x}}$ of true fluorophore abundances:

$$
\hat{\mathbf{x}} = \mathbf{S}^{-1}\mathbf{y} = \mathbf{x} + \mathbf{S}^{-1}\boldsymbol{\varepsilon}, \qquad \mathbb{E}[\hat{\mathbf{x}}] = \mathbf{x}.
$$

For a two-fluorophore system with observed intensities $(Y_1, Y_2)$ and reciprocal spillover fractions $s_{12}$ (fluorophore 1 spilling into channel 2, i.e., $S_{21} = s_{12}$) and $s_{21}$ (fluorophore 2 spilling into channel 1, i.e., $S_{12} = s_{21}$), the forward model reads:

$$
Y_1 = X_1 + s_{21} X_2, \qquad Y_2 = s_{12} X_1 + X_2.
$$

Inverting the $2 \times 2$ matrix with determinant $\det\mathbf{S} = 1 - s_{12} s_{21}$ gives the exact compensated intensities:

$$
X_1 = \frac{Y_1 - s_{21} Y_2}{1 - s_{12} s_{21}}, \qquad X_2 = \frac{Y_2 - s_{12} Y_1}{1 - s_{12} s_{21}}.
$$

Notice that simply subtracting $s_{21} Y_2$ from $Y_1$ without dividing by $(1 - s_{12} s_{21})$ underestimates $X_1$ whenever reciprocal spillover ($s_{12} > 0$ and $s_{21} > 0$) exists!

### 2. Why compensation creates spreading error and negative values

Assuming independent detector noise covariance $\mathbf{\Sigma}_y = \operatorname{diag}(\sigma_{y,1}^2, \dots, \sigma_{y,K}^2)$—where bright dye $k$ carries Poisson photon variance $\sigma_{y,k}^2 \propto y_k$—linear covariance propagation yields the post-compensation covariance matrix:

$$
\mathbf{\Sigma}_{\hat{x}} = \mathbf{S}^{-1}\mathbf{\Sigma}_y (\mathbf{S}^{-1})^T.
$$

The diagonal variance of compensated channel $j$ therefore sums squared inverse-matrix weights times every detector's raw variance:

$$
\sigma_{\hat{x},j}^2 = \sum_{k=1}^{K} \left(C_{jk}\right)^2 \sigma_{y,k}^2, \qquad \mathbf{C} = \mathbf{S}^{-1}.
$$

Consider a cell that is **strictly negative** for dye 2 ($X_2 = 0$) yet brightly stained with dye 1 ($X_1 \gg 0$), with one-way spillover $s_{21} > 0$ ($S_{21} = s_{21}$, $S_{12} = 0$, so $C_{21} = -s_{21}$ and $C_{22} = 1$). Its compensated channel-2 estimate $\hat{X}_2 = Y_2 - s_{21} Y_1$ has exact mean $\mathbb{E}[\hat{X}_2] = 0$, yet its variance inflates to:

$$
\sigma_{\hat{x},2} = \sqrt{\sigma_{y,2}^2 + s_{21}^2\,\sigma_{y,1}^2}.
$$

Two crucial consequences follow immediately:
1. **Symmetric negative events are normal and mathematically required:** Half of truly negative cells ($X_2 = 0$) produce $\hat{X}_2 < 0$ purely from Poisson noise fluctuations. Artificially truncating negative values to zero biases population medians upward!
2. **Spreading error scales with $\sqrt{X_1}$, not with compensation error:** Even with a *perfect* spillover matrix, bright expression of dye 1 fans the dye-2 negative population outward into a characteristic "trumpet" or "umbrella" on biexponential plots. Attempting to "fix" trumpet spreading by manually tweaking compensation values only introduces gross mean bias!

### 3. Quantifying instrument panel impact via the Spillover Spreading Matrix (SSM)

Because raw spreading SD increases with the square root of primary fluorescence intensity ($\sqrt{\Delta\mathrm{MFI}_1}$), dividing excess spreading SD by $\sqrt{\Delta\mathrm{MFI}_1}$ yields the gain-invariant **Spillover Spreading Matrix** element quantifying spreading from fluorophore $1$ into detector $2$:

$$
\mathrm{SSM}_{1 \to 2} = \frac{\sqrt{\sigma_{\mathrm{pos},2}^2 - \sigma_{\mathrm{neg},2}^2}}{\sqrt{\Delta\mathrm{MFI}_1}}.
$$

Low $\mathrm{SSM}$ values (typically $< 2$) indicate minimal resolution loss, whereas high $\mathrm{SSM}$ values ($> 5$) warn panel designers never to co-express a high-density marker on dye 1 alongside a dim low-density antigen on detector 2!

## Fully worked example

Evaluate five coupled synthetic compensation and spreading benchmarks:

1. **Single-stain spillover percentage ($s_{21}$, FITC into PE channel):**
   A single-stained FITC control exhibits $\Delta\mathrm{MFI}_{\mathrm{FITC}} = 40{,}000$ and $\Delta\mathrm{MFI}_{\mathrm{PE}} = 8{,}800$:
   $$
   s_{21} = 100 \times \frac{8{,}800}{40{,}000} = 22.00\%.
   $$
   Under a wider red-shifted PE bandpass filter admitting $\Delta\mathrm{MFI}_{\mathrm{PE}} = 14{,}000$, spillover rises to:
   $$
   s_{21} = 100 \times \frac{14{,}000}{40{,}000} = 35.00\%.
   $$

2. **Exact $2 \times 2$ compensation inversion ($\det\mathbf{S} = 1 - (0.10)(0.25) = 0.975$):**
   With $s_{12} = 0.25$ (dye 1 into channel 2) and $s_{21} = 0.10$ (dye 2 into channel 1), an observed event $\mathbf{y} = (20{,}000,\ 9{,}000)^T$ unmixes to:
   $$
   X_1 = \frac{20{,}000 - (0.10)(9{,}000)}{0.975} = \frac{19{,}100}{0.975} = 19{,}589.7,
   $$
   $$
   X_2 = \frac{9{,}000 - (0.25)(20{,}000)}{0.975} = \frac{4{,}000}{0.975} = 4{,}102.6.
   $$
   If a dimmer dye-2 cell produces $\mathbf{y} = (20{,}000,\ 6{,}950)^T$, compensated dye 2 drops cleanly to:
   $$
   X_2 = \frac{6{,}950 - (0.25)(20{,}000)}{0.975} = \frac{1{,}950}{0.975} = 2{,}000.0.
   $$

3. **Post-compensation spillover spreading SD ($\sigma_{\hat{x},2}$):**
   For a dye-2-negative cell brightly positive for dye 1 ($\sigma_{y,2} = 180.0$, $\sigma_{y,1} = 900.0$, one-way spillover $s_{21} = 0.25$):
   $$
   \sigma_{\hat{x},2} = \sqrt{(180.0)^2 + (0.25 \times 900.0)^2} = \sqrt{32{,}400 + 50{,}625} = \sqrt{83{,}025} = 288.14,
   $$
   broadening the negative spread by $60.1\%$ purely from photon-counting noise!

4. **Spillover Spreading Matrix element ($\mathrm{SSM}_{1\to 2}$):**
   Given single-stained positive secondary SD $\sigma_{\mathrm{pos},2} = 260.0$, negative baseline SD $\sigma_{\mathrm{neg},2} = 100.0$, and primary intensity shift $\Delta\mathrm{MFI}_1 = 16{,}000$:
   $$
   \mathrm{SSM}_{1 \to 2} = \frac{\sqrt{(260.0)^2 - (100.0)^2}}{\sqrt{16{,}000}} = \frac{\sqrt{57{,}600}}{126.491} = \frac{240.0}{126.491} = 1.8974.
   $$

## Regimes and model breakdown

Conventional $K \times K$ spillover inversion breaks down whenever physical assumptions behind linearity or matched control spectra fail:

- **Tandem-dye lot mismatch and fixation degradation:** Using a stock PE-Cy7 antibody from lot A on compensation beads to compensate a cell panel stained with PE-Cy7 lot B (or after harsh methanol/paraformaldehyde fixation that decouples Cy7 acceptor fluorophores from the PE donor) creates mismatched $S_{ij}$ entries, leaving tilted "banana" or over-compensated negative populations.
- **Bead vs. cell spectral shifts and autofluorescence mismatch:** Antibody-capture polystyrene beads bind dye molecules in a microenvironment that can subtly shift emission maxima by $2\text{–}5\ \mathrm{nm}$ relative to lipid cell membranes (notably for polymer Brilliant Violet/Ultraviolet dyes), and beads lack the heterogeneous autofluorescence of primary tissue cells. Whenever single-stain cells are available and bright enough, verify bead-derived spillover against cellular controls!
- **Near-singular panels ($\det\mathbf{S} \to 0$):** Pairing two dyes with heavy mutual overlap (such as FITC and GFP, or APC and Alexa Fluor 647) forces inverse elements $(\mathbf{S}^{-1})_{jk}$ to blow up, amplifying photon noise catastrophically—a mathematical conditioning bottleneck solved partially by full-spectrum unmixing (Module 7) or panel redesign.
- **Manual "eyeball" compensation:** Twisting spillover knobs until a biexponential scatter plot looks symmetric by eye ignores Poisson spreading geometry and introduces systematic bias that invalidates downstream MFI comparisons and FMO gate boundaries.

All fluorescence intensities, spillover matrices, and spreading metrics in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical diagnostic or laboratory SOP claims.
