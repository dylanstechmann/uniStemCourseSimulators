# High-Dimensional Flow Cytometry, Fluorescence Spectral Unmixing & Spillover Compensation Matrices

## Learning aims

Alongside mass spectrometry, high-dimensional single-cell fluorescence flow cytometry—and its modern extension, full-spectrum cytometry—forms the second core pillar of quantitative bioanalytical instrumentation, profiling $10000$ to $50000$ single particles or cells per second across $10$ to $64$ optical detection channels. Because organic fluorophores and polymer dyes emit broad, asymmetric fluorescence spectra spanning $50$–$150\ \mathrm{nm}$ with long red-shifted Stokes tails, emission from one fluorophore inevitably spills into adjacent bandpass detectors designed for longer-wavelength dyes. Resolving true single-cell fluorophore abundances from raw mixed photon readouts is a classic linear inverse problem governed by spillover matrix conditioning, ordinary least squares (OLS) spectral unmixing, and Poisson photon-counting variance propagation. In this module we derive exact $2 \times 2$ compensation inversion and overdetermined OLS spectral unmixing on the synthetic optical cytometer `SynCyto-11`, quantify collinearity Variance Inflation Factors ($\mathrm{VIF}$), prove mathematically why **Spillover Spreading Error (SSE)** persists after exact compensation, audit unmixing residuals to expose unmodeled cellular autofluorescence, and explain biexponential axis scaling and tandem-dye stability controls.

## Conventional polychromatic compensation vs. full-spectrum cytometry

In **conventional polychromatic flow cytometry**, an optical bench assigns exactly one bandpass filter and photomultiplier tube (PMT) or avalanche photodiode (APD) detector to each fluorophore ($k = p$, forming a square $p \times p$ mixing matrix $M$). Single-stained calibration beads or control cells measure the fraction $s_{ij}$ of fluorophore $j$'s signal spilling into detector $i$ relative to its primary detector $j$ ($s_{jj} = 1$). Multiplying the raw detector vector $\mathbf{y}$ by $M^{-1}$ recovers compensated abundances $\mathbf{a} = M^{-1}\mathbf{y}$ exactly—**provided** no unmodeled fluorescent species (such as broad cellular autofluorescence) is present!

In **full-spectrum flow cytometry**, arrays of $k = 32$ to $64$ tightly spaced narrow-band detectors across multiple excitation lasers (UV, violet, blue, yellow-green, red) sample the continuous emission fingerprint of each fluorophore ($k \gg p$, forming a tall $k \times p$ spectral reference matrix $S$). This overdetermination unlocks two game-changing advantages:
1. Fluorophores with nearly identical emission maxima (such as FITC and Alexa Fluor 488, or PE and similar yellow-green dyes) can be resolved simultaneously whenever their off-peak spectral shapes or cross-laser excitation profiles differ!
2. Cellular **autofluorescence** (originating from flavins, $\mathrm{NAD(P)H}$, and porphyrins) can be measured directly on unstained cells and included as an explicit $(p + 1)$-th spectral column in $S$—or diagnosed immediately when an unexpected jump in the residual norm $\|\mathbf{y} - S\hat{\mathbf{a}}\|_2$ alerts the analyst that an unmodeled emitter is contaminating the panel (the exact diagnostic audited on `CYT_07` in the Module 13 virtual lab!).

## Derivation: $2 \times 2$ spillover inversion, OLS spectral unmixing, VIF collinearity, and photon-counting SSE

### 1. Linear mixing and exact $2 \times 2$ spillover compensation inversion

For two fluorophores of true abundances $(a_1, a_2)$ observed across two primary bandpass channels $(y_1, y_2)$ with normalized spillover matrix $M$:

$$
\begin{aligned}
\begin{pmatrix} y_1 \\ y_2 \end{pmatrix} &= \begin{pmatrix} 1 & s_{12} \\ s_{21} & 1 \end{pmatrix} \begin{pmatrix} a_1 \\ a_2 \end{pmatrix}, \qquad \det(M) = 1 - s_{12}\,s_{21}.
\end{aligned}
$$

Provided $\det(M) = 1 - s_{12} s_{21} > 0$, inverting $M$ directly yields the exact compensated fluorophore abundances:

$$
\begin{aligned}
a_1 &= \frac{y_1 - s_{12}\,y_2}{1 - s_{12}\,s_{21}}, \qquad a_2 = \frac{y_2 - s_{21}\,y_1}{1 - s_{12}\,s_{21}}.
\end{aligned}
$$

Notice that when raw detector noise fluctuates slightly below zero on dim/negative populations after subtracting $s_{12} y_2$, compensated abundances legitimately take small negative values—explaining why cytometrists plot compensated data on **biexponential (Logicle / arcsinh)** scales that display negative, zero, and dim populations linearly near zero while compressing bright signals logarithmically!

### 2. Overdetermined OLS spectral unmixing and residual auditing

With $k > p$ spectral detectors, the linear measurement model $\mathbf{y} = S \mathbf{a} + \boldsymbol{\varepsilon}$ is solved by Ordinary Least Squares (OLS), projecting the observed detector vector onto the column space of reference matrix $S$:

$$
\begin{aligned}
\hat{\mathbf{a}} &= (S^{T} S)^{-1} S^{T} \mathbf{y}, \\
\mathbf{r} &= \mathbf{y} - S\hat{\mathbf{a}}, \qquad \|\mathbf{r}\|_2 = \sqrt{\sum_{i=1}^{k} r_i^{2}}.
\end{aligned}
$$

For a single unit-normalized reference signature $\mathbf{s}$ ($\mathbf{s}^T \mathbf{s} = 1$), $\hat{a} = \mathbf{s}^T \mathbf{y}$, and the orthogonal residual norm $\|\mathbf{r}\|_2$ vanishes (up to photon shot noise) if and only if $\mathbf{y}$ truly originates from $\mathbf{s}$ alone; an elevated residual $\|\mathbf{r}\|_2$ diagnoses unmodeled autofluorescence or tandem-dye degradation immediately!

### 3. Spectral collinearity and Variance Inflation Factor (VIF)

How severely does spectral overlap between two unit-normalized fluorophore signatures $\mathbf{s}_1$ and $\mathbf{s}_2$ (cosine similarity $\cos\theta = \mathbf{s}_1^T \mathbf{s}_2$) inflate unmixing noise variance? Inverting the $2 \times 2$ Gram matrix $S^T S = \begin{pmatrix} 1 & \cos\theta \\ \cos\theta & 1 \end{pmatrix}$ yields diagonal variance entries equal to the **Variance Inflation Factor ($\mathrm{VIF}$)**:

$$
\begin{aligned}
\mathrm{VIF} &= \frac{1}{1 - \cos^{2}\theta}.
\end{aligned}
$$

When $\cos\theta = 0$ (orthogonal spectra), $\mathrm{VIF} = 1.00$; at $\cos\theta = 0.80$, $\mathrm{VIF} = 2.78$; and as $\cos\theta \to 0.98$, $\mathrm{VIF}$ explodes above $25$-fold, destroying dim-population resolution in panel design!

### 4. Poisson photon-counting Spillover Spreading Error (SSE)

Even when the spillover matrix $M$ is calibrated to infinite precision, compensating a bright fluorophore $a_2$ spilling into detector $1$ inevitably **broadens the statistical distribution of compensated $a_1$ around zero**! Why? Because photon detection obeys Poisson shot-noise statistics ($\sigma_{y_i}^2 \propto y_i$), and propagating independent detector variances $(\sigma_{y_1}^2,\ \sigma_{y_2}^2)$ linearly through row $1$ of $M^{-1}$ adds their variances **in quadrature**:

$$
\begin{aligned}
\mathrm{Var}(\hat{a}_1) &= \left(M^{-1}_{11}\right)^{2}\sigma_{y_1}^{2} + \left(M^{-1}_{12}\right)^{2}\sigma_{y_2}^{2}, \\
\sigma(\hat{a}_1) &= \sqrt{\left(M^{-1}_{11}\,\sigma_{y_1}\right)^{2} + \left(M^{-1}_{12}\,\sigma_{y_2}\right)^{2}}.
\end{aligned}
$$

Compensation removes the **mean** spillover bias completely ($E[\hat{a}_1] = a_1$), yet **cannot cancel stochastic photon-counting variance**—in fact, subtracting $s_{12} y_2$ *adds* $(M^{-1}_{12})^2 \sigma_{y_2}^2$ variance onto $\hat{a}_1$! That unavoidable broadening ("trumpet-shaped" spread on log plots) is **Spillover Spreading Error (SSE)**, dictating the fundamental rule of panel design: assign dim markers exclusively to channels receiving minimal spillover from highly expressed markers!

## Fully worked example

Reconcile all five fluorescence unmixing and noise-propagation calculations on the synthetic optical cytometer `SynCyto-11`:

1. **Exact $2 \times 2$ compensation inversion (`CYT_04` and `CYT_03` coordinates):**
   Given spillover matrix $M = \begin{pmatrix} 1.00 & 0.20 \\ 0.30 & 1.00 \end{pmatrix}$ ($\det(M) = 1 - 0.06 = 0.94$) and raw detector intensities $y_1 = 1040.0$, $y_2 = 1440.0$:

$$
\begin{aligned}
a_1 &= \frac{1040.0 - 0.20(1440.0)}{0.94} = \frac{1040.0 - 288.0}{0.94} = \frac{752.0}{0.94} = 800.0, \\
a_2 &= \frac{1440.0 - 0.30(1040.0)}{0.94} = \frac{1440.0 - 312.0}{0.94} = \frac{1128.0}{0.94} = 1200.0.
\end{aligned}
$$

   For a second cell reading $y_1 = 800.0$, $y_2 = 1180.0$, compensated $a_1 = (800.0 - 0.20 \times 1180.0) / 0.94 = 564.0 / 0.94 = 600.0$.

2. **Spectral collinearity Variance Inflation Factor ($\cos\theta = 0.800$):**

$$
\begin{aligned}
\mathrm{VIF} &= \frac{1}{1 - (0.800)^{2}} = \frac{1}{1 - 0.640} = \frac{1}{0.360} = 2.778\ \text{fold}.
\end{aligned}
$$

3. **Overdetermined 3-detector OLS unmixing and autofluorescence residual audit:**
   A unit-normalized fluorophore signature $\mathbf{s} = (0.80, 0.60, 0.00)^T$ ($\mathbf{s}^T\mathbf{s} = 0.64 + 0.36 = 1.00$) is measured on a 3-channel detector array as $\mathbf{y} = (420.0, 290.0, 50.0)^T$:

$$
\begin{aligned}
\hat{a} &= \mathbf{s}^{T}\mathbf{y} = 0.80(420.0) + 0.60(290.0) + 0.00(50.0) = 336.0 + 174.0 = 510.0, \\
\hat{\mathbf{y}} &= 510.0\,(0.80,\ 0.60,\ 0.00)^{T} = (408.0,\ 306.0,\ 0.0)^{T}, \\
\mathbf{r} &= \mathbf{y} - \hat{\mathbf{y}} = (+12.0,\ -16.0,\ +50.0)^{T}, \\
\|\mathbf{r}\|_2 &= \sqrt{12.0^{2} + (-16.0)^{2} + 50.0^{2}} = \sqrt{144 + 256 + 2500} = \sqrt{2900} = 53.85.
\end{aligned}
$$

   The $+50.0$ intensity sitting inside orthogonal detector $3$ (where fluorophore $\mathbf{s}$ emits zero photons!) drives the residual norm to $53.85$, immediately exposing an unmodeled autofluorescence component that a 2-channel system would have completely missed.

4. **Spillover Spreading Error ($\sigma(\hat{a}_1)$) propagation:**
   With $M^{-1}_{11} = 1.00$, $M^{-1}_{12} = -0.25$, detector 1 noise $\sigma_{y_1} = 15.0$, and bright spillover detector 2 shot noise $\sigma_{y_2} = 80.0$:

$$
\begin{aligned}
\sigma(\hat{a}_1) &= \sqrt{(1.00 \times 15.0)^{2} + (-0.25 \times 80.0)^{2}} = \sqrt{225.0 + 400.0} = \sqrt{625.0} = 25.0.
\end{aligned}
$$

   Photon noise from the bright spillover fluorophore raises detector 1's spread from $15.0$ to $25.0$ ($+67\%$ broadening) despite mathematically exact mean compensation!

## Regimes, model breakdown and non-clinical scope

Linear compensation and OLS spectral unmixing break down cleanly in four practical cytometry regimes:
- **Tandem-dye FRET decoupling and lot-to-lot drift:** Tandem conjugates (such as PE-Cy7 or APC-Cy7) rely on Förster resonance energy transfer (FRET) from donor to acceptor; light exposure, aldehyde fixation, or storage degrades the acceptor dye, creating free donor emission that alters the true spillover matrix $M$ away from mismatched bead controls—requiring exact lot-matched single-stained controls!
- **PMT/APD detector saturation and ADC clipping:** Once bright signals hit the electronic ADC ceiling (as on `CYT_08` in Module 13), $\mathbf{y} = M\mathbf{a}$ becomes nonlinearly clipped, injecting gross errors into every compensated channel simultaneously.
- **Weighted Least Squares (WLS) vs. OLS heteroscedasticity:** Because bright channels carry much higher Poisson photon variance than dim channels, unweighted OLS is slightly suboptimal compared with Poisson-weighted WLS unmixing on high-dynamic-range panels.
- **Doublet coincidence artifacts:** Two cells traversing the laser interrogation volume simultaneously sum their signals linearly, generating spurious "double-positive" events unless forward/side-scatter pulse-area versus pulse-height (`FSC-A` vs. `FSC-H`) gating removes coincidences first.

All spillover matrices, spectral vectors, and noise figures in `SynCyto-11` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no academic credit, contains zero clinical immunophenotyping, hematopathology, or wet-lab cell-staining SOPs, and makes strictly zero clinical, diagnostic, forensic, or regulated bioanalytical claims.
