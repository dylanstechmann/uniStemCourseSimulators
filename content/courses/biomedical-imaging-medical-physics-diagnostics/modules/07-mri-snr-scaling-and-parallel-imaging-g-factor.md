# MRI Signal-to-Noise Ratio Scaling ($B_0$, Voxel Size, Bandwidth, Averages) & Parallel-Imaging g-Factor

## Learning aims

Because room-temperature proton Boltzmann polarization sits at mere parts per million, magnetic resonance imaging is fundamentally a **signal-to-noise-limited** modality. Every spatial-resolution upgrade, slice thinning, readout speedup, or low-field magnet simplification collides directly against random thermal Johnson–Nyquist noise originating inside either the copper RF receiver coil or the electrically conductive saline phantom itself. Understanding exact MRI voxel SNR scaling turns protocol tuning from blind trial and error into disciplined engineering: why halving cubic voxel edge isotropically inflicts a staggering $64\times$ scan-time recovery penalty, why low-field desktop Halbach magnets scale far more steeply with $B_0$ ($\mathrm{SNR} \propto B_0^{7/4}$) than high-field saline phantoms ($\mathrm{SNR} \propto B_0$), how narrowing receiver bandwidth trades SNR against chemical-shift distortion, and why multi-coil **parallel imaging** (SENSE/GRAPPA) cuts scan time by factor $R$ at an irreducible SNR cost of $1 / (g\sqrt{R})$ governed by coil geometry factor $g \ge 1$.

Every phantom noise budget, coil array factor, and scan-time calculation in this lesson represents strictly a `synthetic-original` water-and-saline phantom model developed for an AI-assisted personal hobby and learning STEM project. The treatment is unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero human imaging protocols, zero clinical SAR safety claims, and zero FDA 510(k) clearance.

## Signal induction versus coil- and sample-dominated thermal noise

By Faraday's law of electromagnetic induction, precessing transverse magnetization $M_\perp$ inside a voxel of volume $V_{\mathrm{vox}} = \Delta x\,\Delta y\,\Delta z$ induces an oscillating receiver-coil voltage proportional to the time derivative of magnetic flux—multiplying equilibrium magnetization $M_0 \propto B_0$ by Larmor angular frequency $\omega_0 = \gamma B_0$:

$$
V_{\mathrm{sig}} \propto \omega_0\,M_0\,V_{\mathrm{vox}}\,B_{1,\mathrm{rx}}^- \propto B_0^2\,(\Delta x\,\Delta y\,\Delta z).
$$

Meanwhile, random thermal electron agitation across total effective series resistance $R_{\mathrm{eff}} = R_{\mathrm{coil}} + R_{\mathrm{sample}}$ generates white thermal Johnson–Nyquist noise voltage with RMS amplitude across receiver bandwidth $\mathrm{BW}$:

$$
\sigma_V = \sqrt{4\,k_B\,T\,R_{\mathrm{eff}}\,\mathrm{BW}}.
$$

How does $R_{\mathrm{eff}}$ scale with operating Larmor frequency $\omega_0 = \gamma B_0$? Two cleanly distinct physical regimes emerge across the magnetic-field spectrum:

1. **Ultra-low-field coil-noise-dominated regime ($B_0 \lesssim 0.1\ \mathrm{T}$, e.g. desktop Halbach magnets):** At $1\text{–}5\ \mathrm{MHz}$, eddy-current losses inside a small saline phantom are tiny compared with copper skin-effect resistance of the solenoid RF coil itself. Because electromagnetic skin depth shrinks as $\delta_{\mathrm{skin}} \propto \omega_0^{-1/2}$, coil resistance grows as $R_{\mathrm{coil}} \propto \omega_0^{1/2}$, so RMS noise scales as $\sigma_V \propto \sqrt{R_{\mathrm{coil}}} \propto \omega_0^{1/4} \propto B_0^{1/4}$. Dividing signal ($\propto B_0^2$) by coil noise ($\propto B_0^{1/4}$) yields steep low-field scaling:
   $$
   \mathrm{SNR}_{\mathrm{coil\text{-}dom}} \propto \frac{B_0^2}{B_0^{1/4}} = B_0^{7/4} = B_0^{1.75}.
   $$
2. **High-field sample-noise-dominated regime ($B_0 \gtrsim 0.5\ \mathrm{T}$ in conductive saline phantoms):** Induced eddy currents in an electrically conductive salt-water phantom dissipate power proportional to $\omega_0^2$, so effective sample resistance climbs steeply as $R_{\mathrm{sample}} \propto \omega_0^2 \propto B_0^2$, making RMS noise $\sigma_V \propto \sqrt{R_{\mathrm{sample}}} \propto B_0$. Dividing signal ($\propto B_0^2$) by sample noise ($\propto B_0$) produces the classic linear high-field law:
   $$
   \mathrm{SNR}_{\mathrm{sample\text{-}dom}} \propto \frac{B_0^2}{B_0} = B_0.
   $$

This single crossover explains both why upgrading a Halbach bench from $50\ \mathrm{mT}$ to $100\ \mathrm{mT}$ yields a dramatic $3.36\times$ SNR boost AND why upgrading a high-field saline phantom magnet from $1.5\ \mathrm{T}$ to $3.0\ \mathrm{T}$ roughly doubles baseline SNR (before $T_1$ lengthening and $B_1^+$ effects).

## Derivation: 2D/3D Fourier averaging SNR scaling and SENSE parallel-imaging g-factor

Now trace how discrete 2D Cartesian k-space sampling ($N_x$ readout samples, $N_y$ phase-encode lines, $N_{\mathrm{avg}}$ repeated averages, total receiver bandwidth $\mathrm{BW}$) propagates thermal voltage noise into a single reconstructed image voxel.

Each complex k-space sample carries independent white noise variance $\sigma_k^2 \propto \mathrm{BW}$. In a 2D discrete inverse Fourier transform across $N_x N_y$ grid points, every image pixel coherently sums its signal across all $N_x N_y$ k-space samples (weighted by Fourier basis magnitude $1$), while uncorrelated noise variances add incoherently in quadrature—gaining a factor $\sqrt{N_x N_y}$ in signal-to-noise ratio (just like signal averaging!). Averaging $N_{\mathrm{avg}}$ full scans adds another factor $\sqrt{N_{\mathrm{avg}}}$. Combining voxel volume $V_{\mathrm{vox}} = \Delta x\,\Delta y\,\Delta z$ with total readout sampling time $T_{\mathrm{acq}} = N_x N_y N_{\mathrm{avg}} / \mathrm{BW}$ yields the universal **sample-noise-dominated 2D MRI SNR scaling law**:

$$
\mathrm{SNR} \propto B_0\,(\Delta x\,\Delta y\,\Delta z)\,\sqrt{\frac{N_x\,N_y\,N_{\mathrm{avg}}}{\mathrm{BW}}} = B_0\,(\Delta x\,\Delta y\,\Delta z)\,\sqrt{T_{\mathrm{acq,ro}}}.
$$

Notice a famous subtlety when interpreting $\mathrm{BW}$: if **total** receiver bandwidth $\mathrm{BW} = N_x\,\mathrm{BW}_{\mathrm{px}}$ stays fixed while matrix size $N_x$ increases at fixed $\mathrm{FOV}_x$ (shrinking $\Delta x = \mathrm{FOV}_x / N_x$), $N_x$ cancels partially inside $\Delta x\sqrt{N_x} \propto 1/\sqrt{N_x}$; whereas if **per-pixel** bandwidth $\mathrm{BW}_{\mathrm{px}} = 1 / T_{\mathrm{ro}}$ stays fixed (so readout time $T_{\mathrm{ro}}$ stays fixed while $\Delta x$ shrinks with $\mathrm{FOV}_x$), SNR scales strictly linearly with $\Delta x\,\Delta y\,\Delta z$! Always track which parameters are held fixed before plugging into ratios:

$$
\frac{\mathrm{SNR}_1}{\mathrm{SNR}_0} = \left(\frac{B_{0,1}}{B_{0,0}}\right)\left(\frac{\Delta x_1\,\Delta y_1\,\Delta z_1}{\Delta x_0\,\Delta y_0\,\Delta z_0}\right)\sqrt{\frac{N_{x,1}\,N_{y,1}\,N_{\mathrm{avg},1}\,\mathrm{BW}_0}{N_{x,0}\,N_{y,0}\,N_{\mathrm{avg},0}\,\mathrm{BW}_1}}.
$$

Examine the brutal **cubic isotropic resolution penalty**: holding matrix size, field, and bandwidth fixed while shrinking a cubic voxel from $2.0\ \mathrm{mm}$ down to $1.0\ \mathrm{mm}$ along all three axes reduces $V_{\mathrm{vox}}$ by $0.5^3 = 1/8$. Because averaging recovers SNR only as $\sqrt{N_{\mathrm{avg}}}$, restoring baseline SNR requires:

$$
\sqrt{N_{\mathrm{avg}}} = 8 \implies N_{\mathrm{avg}} = 64,
$$

multiplying scan time sixty-four-fold!

To accelerate lengthy 2D or 3D phase-encoded scans without shrinking FOV into irreversible single-coil wrap-around aliasing, modern phantom arrays deploy $N_c \ge R$ surface receiver coils with distinct spatial sensitivity maps $S_c(x, y)$ and skip phase-encoding lines uniformly by integer acceleration factor $R$ (so $\Delta k_y \to R\,\Delta k_y$, reducing scan time by factor $R$). At each pixel inside the reduced FOV, $R$ aliased spatial locations superpose inside every coil $c$, forming an overdetermined linear system $\mathbf{d} = \mathbf{S}\mathbf{m} + \boldsymbol{\eta}$ (where $\mathbf{S}$ is the $N_c \times R$ coil sensitivity matrix and $\boldsymbol{\eta}$ has coil noise covariance $\boldsymbol{\Psi}$). Solving for the unfolded voxel intensities $\hat{\mathbf{m}}$ via **Sensitivity Encoding (SENSE)** linear least squares gives noise variance $\bigl[(\mathbf{S}^H \boldsymbol{\Psi}^{-1} \mathbf{S})^{-1}\bigr]_{\rho,\rho}$ at unfolded pixel $\rho$. Comparing accelerated SNR against fully sampled ($R = 1$) multi-coil SNR yields the exact **SENSE parallel-imaging SNR penalty**:

$$
\mathrm{SNR}_R(\rho) = \frac{\mathrm{SNR}_1(\rho)}{g(\rho)\,\sqrt{R}}, \qquad g(\rho) = \sqrt{\bigl[(\mathbf{S}^H \boldsymbol{\Psi}^{-1}\mathbf{S})^{-1}\bigr]_{\rho,\rho}\,\bigl[\mathbf{S}^H \boldsymbol{\Psi}^{-1}\mathbf{S}\bigr]_{\rho,\rho}} \ge 1.
$$

Two independent penalties multiply in the denominator:
1. The **sampling-time penalty $\sqrt{R}$** is unavoidable even with perfectly orthogonal coils ($g = 1.00$), because acquiring $R$ times fewer k-space lines collects $R$ times less total readout signal energy.
2. The **coil geometry factor $g(\rho) \ge 1$** quantifies extra noise amplification caused by spatial overlap (non-orthogonality / ill-conditioning) between coil sensitivity profiles at the $R$ mutually aliased locations. Pushing $R$ near or above the number of independent coil elements along the phase-encoding axis causes $g(\rho)$ to spike steeply, creating noisy central bands across the phantom!

## Fully worked example

Work through five quantitative MRI SNR and parallel-imaging calculations across synthetic water-and-agar phantom protocols:

1. **Combined slice-thinning and bandwidth perturbation ($\mathrm{SNR}_0 = 60.0$):**
   Holding in-plane voxel size, matrix $(N_x, N_y)$, $N_{\mathrm{avg}}$, and $B_0$ fixed, halving slice thickness ($\Delta z: 4.00 \to 2.00\ \mathrm{mm}$) cuts voxel volume in half while simultaneously doubling receiver bandwidth ($\mathrm{BW} \to 2\,\mathrm{BW}_0$) raises RMS noise by $\sqrt{2}$:
   $$
   \mathrm{SNR}_1 = 60.0 \times \frac{0.50}{\sqrt{2}} = \frac{30.0}{1.41421} = 21.21.
   $$
   If instead bandwidth stays unchanged while signal averages rise from $1$ to $N_{\mathrm{avg}} = 4$, $\mathrm{SNR}_1 = 60.0(0.50)\sqrt{4} = 60.0$—recovering baseline SNR exactly at $4\times$ scan duration.

2. **Isotropic resolution recovery ($2.00\ \mathrm{mm} \to 1.00\ \mathrm{mm}$ cubic voxels):**
   Voxel volume scales by $(1.00 / 2.00)^3 = 1/8$. Holding SNR constant demands $\sqrt{N_{\mathrm{avg}}} = 8$, or $N_{\mathrm{avg}} = 64$ averages.

3. **SENSE parallel imaging ($R = 3.0$, $g = 1.25$, $\mathrm{SNR}_1 = 48.0$):**
   $$
   \mathrm{SNR}_R = \frac{48.0}{1.25\,\sqrt{3.0}} = \frac{48.0}{2.16506} = 22.17.
   $$

4. **Inferring local coil geometry factor $g$ ($R = 4.0$, $\mathrm{SNR}_1 = 80.0 \to \mathrm{SNR}_R = 25.0$):**
   Rearranging $\mathrm{SNR}_R = \mathrm{SNR}_1 / (g\sqrt{R})$ isolates $g$:
   $$
   g = \frac{\mathrm{SNR}_1}{\mathrm{SNR}_R\,\sqrt{R}} = \frac{80.0}{(25.0)(2.0)} = 1.600.
   $$
   Here coil non-orthogonality amplifies thermal noise an extra $60\%$ beyond the unavoidable $2\times$ ($\sqrt{4}$) undersampling penalty.

5. **Low-field Halbach coil-noise-limited field upgrade ($0.050\ \mathrm{T} \to 0.100\ \mathrm{T}$):**
   Under $\mathrm{SNR} \propto B_0^{7/4}$, doubling $B_0$ multiplies voxel SNR by:
   $$
   \frac{\mathrm{SNR}_2}{\mathrm{SNR}_1} = 2^{7/4} = 2^{1.75} = 3.364\text{-fold}.
   $$

## Regimes and model breakdown

Three practical caveats bound idealized MRI SNR and SENSE g-factor equations:

- **Rician magnitude-image noise bias at low SNR ($\mathrm{SNR} \lesssim 3$):** Taking the magnitude $\sqrt{I_{\mathrm{Re}}^2 + I_{\mathrm{Im}}^2}$ of complex Gaussian k-space noise produces a non-zero Rayleigh background floor ($\bar{M}_{\mathrm{bg}} = \sqrt{\pi / 2}\,\sigma \approx 1.253\,\sigma$ in single-coil magnitude images, or non-central chi in sum-of-squares multi-coil reconstructions), biasing low-signal ROIs upward unless corrected!
- **Field-dependent $T_1$ lengthening:** Raising $B_0$ lengthens water/agar $T_1$ slightly in some doped gels, partially offsetting the linear $B_0$ SNR gain in short-$\mathrm{TR}$ scans unless $\mathrm{TR}$ or flip angle is re-optimized.
- **Compressed sensing and regularization:** Nonlinear incoherent undersampling with wavelet or total-variation sparsity priors breaks the strict linear $1 / (g\sqrt{R})$ bound at the expense of contrast-dependent smoothing and loss of linear-systems shift invariance.

All MRI noise budgets and parallel-imaging models in this lesson are `synthetic-original` phantom exercises from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero human imaging or FDA 510(k) device claims.
