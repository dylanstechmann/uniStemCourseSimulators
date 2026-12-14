# Quantitative Immunometrics: ELISA 4-PL Standard Curves, Flow Compensation, and Detection Bounds

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Four-Parameter Logistic (4-PL) ELISA Calibration and Inversion

Enzyme-linked immunosorbent assays (ELISAs) quantify soluble analytes across sigmoidal binding curves spanning several orders of magnitude in concentration $x$. Over the dynamic range, optical absorbance or fluorescence $y(x)$ is modeled by the symmetric **four-parameter logistic (4-PL)** equation:

$$y(x) = D + \frac{A - D}{1 + (x / C)^B},$$

where $A$ is the asymptotic response as $x \to 0$ (lower background asymptote in direct/sandwich assays when $A < D$), $D$ is the upper saturation asymptote as $x \to \infty$, $C$ is the midpoint concentration ($\text{EC}_{50}$), and $B$ is the Hill slope parameter ($B > 0$ when $A < D$). Solving algebraically for unknown concentration $x$ from a measured signal $y$ inside the open interval $(A, D)$ gives:

$$x = C \left(\frac{A - D}{y - D} - 1\right)^{1/B} = C \left(\frac{y - A}{D - y}\right)^{1/B}.$$

Notice the strict inversion domain: if $y \le A$ or $y \ge D$, the argument becomes zero or negative and real inversion fails! Furthermore, near either asymptote ($y \to A$ or $y \to D$), the slope $dy/dx$ approaches zero, inflating relative concentration error $\Delta x / x$ dramatically for a fixed photometric noise $\Delta y$.

## 2. Limit of Blank (LOB), Limit of Detection (LOD), and Precision

Analytical sensitivity in synthetic assay calibration is separated from baseline noise using replicate blank measurements (mean $\mu_{\text{blank}}$, standard deviation $\sigma_{\text{blank}}$):
- **Limit of Blank (LOB):** $\text{LOB} = \mu_{\text{blank}} + 1.645\,\sigma_{\text{blank}}$ (one-sided 95% normal quantile of blank signals).
- **Signal Limit of Detection ($\text{LOD}_{\text{signal}}$):** Commonly benchmarked at $\mu_{\text{blank}} + 3.0\,\sigma_{\text{blank}}$ (or $\text{LOB} + 1.645\,\sigma_{\text{low}}$ when low-concentration variance $\sigma_{\text{low}}$ is known), which must then be inverted through the 4-PL curve to obtain concentration-space $\text{LOD}_x$.
- **Coefficient of variation (CV%):** $\text{CV}\% = 100 \times (\sigma / \mu)$, tracking relative precision across replicates.

## 3. Flow-Cytometry Fluorescence Spillover Matrix and Compensation

In multicolor flow cytometry, emission spectra of fluorophores overlap across optical bandpass filters. If true fluorophore signal vector $\mathbf{x} = (x_1, x_2)^T$ emits into detectors 1 and 2 with spillover fractions $s_{12}$ (fraction of fluorophore 1 detected in channel 2) and $s_{21}$ (fraction of fluorophore 2 detected in channel 1), the raw observed detector vector $\mathbf{y} = (y_1, y_2)^T$ obeys the linear mixing model:

$$\mathbf{y} = \mathbf{M} \mathbf{x}, \qquad \mathbf{M} = \begin{pmatrix} 1 & s_{21} \\ s_{12} & 1 \end{pmatrix}.$$

Recovering true fluorophore abundances requires multiplying $\mathbf{y}$ by the inverse **compensation matrix** $\mathbf{M}^{-1}$:

$$\mathbf{x}_{\text{comp}} = \mathbf{M}^{-1} \mathbf{y} = \frac{1}{1 - s_{12} s_{21}} \begin{pmatrix} 1 & -s_{21} \\ -s_{12} & 1 \end{pmatrix} \begin{pmatrix} y_1 \\ y_2 \end{pmatrix},$$

so that $x_1 = (y_1 - s_{21} y_2) / \Delta$ and $x_2 = (y_2 - s_{12} y_1) / \Delta$ where $\Delta = 1 - s_{12} s_{21} \ne 0$. Critically, although compensation removes the *mean* spillover bias, subtracting $-s_{21} y_2$ and dividing by $\Delta < 1$ **amplifies photon shot-noise variance** (**spillover spreading error**): if channel 2 carries bright photon variance $\sigma_2^2$, compensated channel 1 inherits variance $(\sigma_1^2 + s_{21}^2 \sigma_2^2) / \Delta^2$, causing negative-population spread along the compensated axis without shifting its median!

## 4. Worked Example: Synthetic Immunometric Calibration `SynthMetric-13`

Evaluate a synthetic 4-PL ELISA curve `SynthMetric-13` with $A = 0.10$, $D = 2.50$, $C = 12.0\text{ nM}$, $B = 1.25$, blank mean $\mu_{\text{blank}} = 0.11$, and $\sigma_{\text{blank}} = 0.020$. Separately, compensate a flow event with raw signals $y_1 = 1000.0\text{ AU}$, $y_2 = 450.0\text{ AU}$, and spillovers $s_{12} = 0.25$, $s_{21} = 0.10$.

1. **4-PL inversion at $y = 1.30$:**
   $$x = 12.0 \left(\frac{1.30 - 0.10}{2.50 - 1.30}\right)^{1/1.25} = 12.0 \left(\frac{1.20}{1.20}\right)^{0.80} = 12.00\text{ nM}.$$
2. **LOB and signal LOD:**
   $$\text{LOB} = 0.11 + 1.645(0.020) = 0.1429\text{ AU}, \qquad \text{LOD}_{\text{signal}} = 0.11 + 3.0(0.020) = 0.1700\text{ AU}.$$
   Inverting $\text{LOD}_{\text{signal}} = 0.1700$ gives $\text{LOD}_x = 12.0 (0.070 / 2.330)^{0.80} = 12.0 (0.03004)^{0.80} = 0.727\text{ nM}$.
3. **2x2 flow-cytometry compensation:** Determinant $\Delta = 1 - (0.25)(0.10) = 0.975$.
   $$x_1 = \frac{1000.0 - 0.10(450.0)}{0.975} = \frac{955.0}{0.975} = 979.49\text{ AU}, \qquad x_2 = \frac{450.0 - 0.25(1000.0)}{0.975} = \frac{200.0}{0.975} = 205.13\text{ AU}.$$

## 5. Model Assumptions and Non-Operational Boundaries

4-PL calibration assumes monotonic binding equilibrium without high-dose "hook" prozone artifacts; linear compensation assumes unsaturated PMT/APD detectors and fixed filter spillover fractions across voltage settings. All parameters (`SynthMetric-13`) are synthetic teaching models; no clinical diagnostic cutoffs, assay validation filings, or wet-lab instrument protocols are provided.
