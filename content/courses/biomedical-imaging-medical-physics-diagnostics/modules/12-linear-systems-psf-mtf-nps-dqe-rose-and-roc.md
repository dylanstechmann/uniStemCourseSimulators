# Linear-Systems Image Quality: PSF, MTF, Noise Power Spectrum (NPS), DQE, Rose Criterion & ROC Detectability

## Learning aims

Up through Module 11 we derived modality-specific formulas for CT attenuation, MRI k-space, ultrasound acoustics, PET coincidences, and OCT interferometry. How do medical physicists compare spatial resolution, noise texture, photon efficiency, and lesion detectability objectively **across** completely different imaging systems on one unified mathematical footing? The answer is **linear-systems image-quality theory** paired with statistical decision theory! Every shift-invariant linear imaging stage maps point objects through its **point-spread function (PSF)** and attenuates spatial contrast through its **modulation transfer function (MTF)**, shapes random fluctuation texture through its **noise power spectrum (NPS)**, transfers incident quantum information with **detective quantum efficiency (DQE)**, and ultimately determines whether an ideal or human observer can detect a low-contrast phantom insert under the **Rose criterion** and **Receiver Operating Characteristic (ROC)** area under the curve ($\mathrm{AUC}$). This lesson builds that complete mathematical chain from PSF/LSF convolution and Gaussian $\mathrm{MTF}_{50}$ cutoffs through cascaded MTF multiplication, Parseval's NPS variance theorem, $\mathrm{DQE}(f) \le 100\%$, contrast-to-noise ratio ($\mathrm{CNR}$) versus background $\mathrm{SNR}$, Rose detectability $\mathrm{SNR}_{\mathrm{Rose}} = C\sqrt{\Phi A}$, and binormal ROC $\mathrm{AUC} = \Phi(d' / \sqrt{2})$.

All phantom inserts, fluence budgets, and ROC detectability indices evaluated in this lesson are strictly `synthetic-original` teaching models from an AI-assisted personal hobby and learning STEM project. The content is unreviewed, formative-only, strictly non-clinical, and strictly non-diagnostic, carrying zero clinical observer-study validation, zero human imaging guidance, and zero FDA 510(k) regulatory claims.

## Spatial blur, PSF/LSF, and cascaded Modulation Transfer Function (MTF)

Treat a noise-free imaging phantom bench (within a small isoplanatic region where blur is spatially uniform) as a **linear shift-invariant (LSI)** operator mapping true object profile $f(x, y)$ to blurred mean image $g(x, y)$ via 2D spatial convolution with the **Point-Spread Function** $\mathrm{PSF}(x, y)$:

$$
g(x, y) = \bigl(f * * \mathrm{PSF}\bigr)(x, y).
$$

Because measuring an infinitesimal 2D pinhole is photon-starved, phantom QA benches routinely image a thin tungsten calibration wire or slanted high-contrast acrylic edge to extract the 1D **Line-Spread Function** $\mathrm{LSF}(x) = \int \mathrm{PSF}(x, y)\,dy$ (or differentiate the edge-spread function $\mathrm{LSF}(x) = d(\mathrm{ESF})/dx$). Taking the normalized magnitude of the 1D Fourier transform defines the **Modulation Transfer Function**:

$$
\mathrm{MTF}(f) = \frac{\left|\mathcal{F}\{\mathrm{LSF}(x)\}(f)\right|}{\left|\mathcal{F}\{\mathrm{LSF}(x)\}(0)\right|}, \qquad 0 \le \mathrm{MTF}(f) \le 1.
$$

Physically, $\mathrm{MTF}(f)$ tells you the exact fraction of sinusoidal contrast modulation at spatial frequency $f$ (in cycles/mm or $\mathrm{mm}^{-1}$) that survives passage through the imaging bench! By the Fourier convolution theorem, whenever a phantom scanner cascades $K$ independent blur stages—such as finite X-ray focal spot, scintillator light spreading, and rectangular detector pixel aperture—their spatial PSFs convolve while their frequency-domain MTFs simply **multiply pointwise**:

$$
\mathrm{MTF}_{\mathrm{sys}}(f) = \prod_{k=1}^{K} \mathrm{MTF}_k(f).
$$

For a normalized 1D Gaussian line-spread function of spatial standard deviation $\sigma_x$ (with $\mathrm{FWHM} = 2\sqrt{2\ln 2}\,\sigma_x \approx 2.355\,\sigma_x$), its Fourier transform is also Gaussian:

$$
\mathrm{LSF}(x) = \frac{1}{\sqrt{2\pi}\,\sigma_x}\exp\!\left(-\frac{x^2}{2\sigma_x^2}\right) \implies \mathrm{MTF}(f) = \exp\!\left(-2\pi^2\sigma_x^2 f^2\right).
$$

Setting $\mathrm{MTF}(f_{50}) = 0.50$ solves immediately for the benchmark **$50\%$ modulation spatial frequency $f_{50}$**:

$$
2\pi^2\sigma_x^2 f_{50}^2 = \ln 2 \implies f_{50} = \frac{\sqrt{\ln 2}}{\sqrt{2}\,\pi\,\sigma_x} \approx \frac{0.18739}{\sigma_x}.
$$

## Derivation: NPS, DQE, CNR vs. SNR, Rose criterion & binormal ROC AUC

Spatial resolution tells only half the story: an unapodized Ram-Lak CT kernel preserves high MTF at the price of soaring high-frequency noise! To quantify noise **texture** (correlation across neighboring pixels), compute the ensemble-averaged squared Fourier modulus of zero-mean noise fluctuations $\Delta I(x, y) = I(x, y) - \bar{I}$ over uniform phantom area $A_{\mathrm{ROI}}$—defining the 2D **Noise Power Spectrum (NPS)** (Wiener spectrum):

$$
\mathrm{NPS}(f_x, f_y) = \lim_{A_{\mathrm{ROI}} \to \infty} \frac{1}{A_{\mathrm{ROI}}}\,\mathbb{E}\!\left[\left|\iint_{A_{\mathrm{ROI}}} \Delta I(x, y)\,e^{-i 2\pi(f_x x + f_y y)}\,dx\,dy\right|^2\right].
$$

By Parseval's theorem, integrating the 2D NPS over all spatial frequencies recovers exact single-pixel noise variance $\sigma^2$ (NOT mean signal intensity!):

$$
\sigma^2 = \iint_{\mathbb{R}^2} \mathrm{NPS}(f_x, f_y)\,df_x\,df_y.
$$

Two imaging benches can display identical pixel variance $\sigma^2$ yet completely different NPS shapes: white uncorrelated noise distributes flat power across all $f$, whereas ramp-filtered FBP CT noise peaks strongly at mid-to-high spatial frequencies (producing finer-grained noise easier to average over large lesions than clumpy low-frequency noise!).

Combining signal transfer ($\mathrm{MTF}^2$) and output noise ($\mathrm{NPS}$) against an ideal Poisson photon stream of incident fluence $\Phi$ (for which $\mathrm{SNR}_{\mathrm{in}}^2(f) = \Phi$ at every frequency) defines the gold-standard **Detective Quantum Efficiency ($\mathrm{DQE}$)**:

$$
\mathrm{DQE}(f) = \frac{\mathrm{SNR}_{\mathrm{out}}^2(f)}{\mathrm{SNR}_{\mathrm{in}}^2(f)} = \frac{\bar{S}^2\,\mathrm{MTF}^2(f)}{\Phi\,\mathrm{NPS}(f)}, \qquad 0 \le \mathrm{DQE}(f) \le 100\%.
$$

Because no physical detector can manufacture statistical information beyond the incident Poisson photon stream (data-processing inequality), $\mathrm{DQE}(f)$ can never exceed $100\%$; real detectors fall below $100\%$ due to finite quantum absorption efficiency, Swank scintillation gain variance, and electronic readout noise.

Now connect pixel statistics directly to **target detectability**. First distinguish uniform-background **SNR** from **Contrast-to-Noise Ratio (CNR)**:

$$
\mathrm{SNR}_{\mathrm{bg}} = \frac{\bar{S}_{\mathrm{bg}}}{\sigma_{\mathrm{bg}}}, \qquad \mathrm{CNR} = \frac{|\bar{S}_{\mathrm{target}} - \bar{S}_{\mathrm{bg}}|}{\sigma_{\mathrm{bg}}}.
$$

A uniform water phantom can boast $\mathrm{SNR}_{\mathrm{bg}} = 50$, yet an embedded insert with near-zero contrast ($|\bar{S}_{\mathrm{target}} - \bar{S}_{\mathrm{bg}}| \approx 0$) yields $\mathrm{CNR} \approx 0$ and remains totally invisible! For a uniform low-contrast circular insert of area $A = \pi d^2 / 4$ and Weber contrast $C = |\bar{I}_t - \bar{I}_b| / \bar{I}_b \ll 1$ embedded in a Poisson background of detected photon fluence $\Phi$ (mean background counts over area $A$ equal $\bar{N}_b = \Phi A$, Poisson standard deviation $\sqrt{\Phi A}$), the integrated signal difference equals $C\,\Phi A$, yielding the celebrated **Rose-criterion object SNR**:

$$
\mathrm{SNR}_{\mathrm{Rose}} = \frac{C\,\Phi\,A}{\sqrt{\Phi\,A}} = C\,\sqrt{\Phi\,A} = \frac{C\,d\,\sqrt{\pi\,\Phi}}{2}.
$$

Look closely at the two scaling laws packed inside $\mathrm{SNR}_{\mathrm{Rose}}$:
- At fixed fluence and contrast, Rose SNR grows **linearly with insert diameter $d$** ($\propto \sqrt{A} \propto d$).
- To detect a target reliably across a large image containing hundreds of independent background locations without mistaking random Gaussian tail excursions for false targets, Albert Rose showed empirically that an observer typically requires **$\mathrm{SNR}_{\mathrm{Rose}} \gtrsim 5$**—not $1$!

Finally, formalize binary target-present ($H_1$) versus target-absent ($H_0$) detection on synthetic phantom test sets using **Receiver Operating Characteristic (ROC)** analysis. Suppose an observer's scalar decision variable $t$ follows unit-variance Gaussian distributions $\mathcal{N}(0, 1)$ under $H_0$ and $\mathcal{N}(d', 1)$ under $H_1$, separated by **detectability index $d'$** (which equals $\mathrm{SNR}_{\mathrm{Rose}}$ for a known-location ideal matched filter in white noise). Sweeping decision threshold $\tau$ traces true-positive fraction (**sensitivity**, $\mathrm{TPF}$) against false-positive fraction ($1 - \text{specificity}$, $\mathrm{FPF}$):

$$
\mathrm{FPF}(\tau) = 1 - \Phi(\tau), \qquad \mathrm{TPF}(\tau) = 1 - \Phi(\tau - d'),
$$

where $\Phi(\cdot)$ is the standard normal cumulative distribution function. Integrating $\mathrm{TPF}$ against $\mathrm{FPF}$ from $0$ to $1$ yields the probability that a random target-present phantom scores higher than a random target-absent phantom—the exact **binormal ROC Area Under the Curve ($\mathrm{AUC}$)**:

$$
\mathrm{AUC} = \Phi\!\left(\frac{d'}{\sqrt{2}}\right) = \frac{1}{2}\left[1 + \mathrm{erf}\!\left(\frac{d'}{2}\right)\right].
$$

At $d' = 0$ (zero separation), $\mathrm{AUC} = 50\%$ (the $45^\circ$ random-guessing chance diagonal); as $d'$ climbs to $2.0$ and $3.0$, $\mathrm{AUC}$ approaches $92.14\%$ and $98.31\%$ cleanly.

## Fully worked example

Evaluate five synthetic linear-systems and statistical detectability phantom benchmarks:

1. **Gaussian $\mathrm{MTF}_{50}$ cutoff ($\sigma_x = 0.250\ \mathrm{mm}$ vs. $0.400\ \mathrm{mm}$):**
   $$
   f_{50}(0.250\ \mathrm{mm}) = \frac{\sqrt{\ln 2 / 2}}{\pi(0.250\ \mathrm{mm})} = \frac{0.588705}{0.785398} = 0.7496\ \mathrm{mm}^{-1}.
   $$
   Blurring the PSF to $\sigma_x = 0.400\ \mathrm{mm}$ drops $f_{50}$ inversely to $0.4685\ \mathrm{mm}^{-1}$.

2. **Cascaded system MTF at $f_0 = 2.0\ \mathrm{mm}^{-1}$ ($\mathrm{MTF}_{\mathrm{focal}} = 0.80$, $\mathrm{MTF}_{\mathrm{scint}} = 0.70$, $\mathrm{MTF}_{\mathrm{px}} = 0.90$):**
   $$
   100\,\mathrm{MTF}_{\mathrm{sys}}(f_0) = 100(0.80)(0.70)(0.90) = 50.40\%.
   $$

3. **Zero-frequency Detective Quantum Efficiency ($\mathrm{SNR}_{\mathrm{in}}^2(0) = 4000$, $\mathrm{SNR}_{\mathrm{out}}^2(0) = 2600$):**
   $$
   \mathrm{DQE}(0) = 100\,\frac{2600}{4000} = 65.0\%.
   $$

4. **Rose-criterion SNR ($C = 0.050$, $A = 4.00\ \mathrm{mm}^2$, $\Phi = 10{,}000\ \mathrm{mm}^{-2}$) & diameter sweep:**
   $$
   \mathrm{SNR}_{\mathrm{Rose}} = 0.050\sqrt{(10{,}000)(4.00)} = 0.050(200.0) = 10.00 \quad (\gg 5).
   $$
   Similarly, for circular inserts at $C = 0.040$, $\Phi = 2500\ \mathrm{mm}^{-2}$, $\mathrm{SNR}_{\mathrm{Rose}}(d) = 0.040\,d\sqrt{2500\pi}/2 = 1.7725\,d$, tracing exact linear means $3.54$, $7.09$, and $10.63$ across $d = 2.0$, $4.0$, and $6.0\ \mathrm{mm}$!

5. **Binormal ROC AUC from $d' = 2.00$:**
   With $\mathrm{erf}(2.00 / 2) = \mathrm{erf}(1.00) = 0.842701$:
   $$
   \mathrm{AUC} = 50\bigl(1 + 0.842701\bigr) = 92.14\%.
   $$

## Regimes and model breakdown

Three important limits define where simple linear-systems MTF/DQE and Rose equations break down:

- **Shift-variant blur and nonlinear iterative reconstruction:** Cone-beam micro-CT, DOI-affected PET, and total-variation MBIR violate shift invariance and linearity—so MTF becomes contrast- and noise-dependent, requiring task-based phantom detectability tests rather than bare wire-LSF measurements.
- **Correlated noise beyond the white-noise Rose formula:** Rose's $C\sqrt{\Phi A}$ assumes spatially white Poisson noise and sharp edges; in colored-noise CT or ultrasound speckle, true ideal-observer detectability integrates $\mathrm{MTF}^2(f) |W_{\mathrm{task}}(f)|^2 / \mathrm{NPS}(f)$ across frequency!
- **Anatomical/structured background clutter:** In heterogeneous multi-compartment phantoms, deterministic background structure often limits detection more strongly than random quantum noise.

All linear-systems image-quality and ROC calculations in this lesson are `synthetic-original` phantom models from an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, carrying zero clinical observer-validation or FDA 510(k) device claims.
