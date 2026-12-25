# Photodiodes, Quantum Efficiency, Dark Current & CMOS Imaging SNR for Lab Microscopy

## Learning aims

When an engineer operates a silicon PN or PIN junction in **reverse bias** (or zero-bias photovoltaic transimpedance mode) rather than in the forward solar power quadrant, the device transforms into a linear, fast optical-to-electrical transducer powering fluorescence microscopes, microplate readers, laser power monitors, and fiber-optic receivers. In scientific laboratory microscopy—such as imaging single GFP-labeled cells emitting only tens to thousands of photons per pixel per frame—detection performance depends less on raw peak power and everything on **external quantum efficiency (EQE)**, **thermally generated dark current**, **junction capacitance bandwidth**, and **CMOS active-pixel signal-to-noise ratio (SNR)**. This module links photon absorption and silicon's $1.12\ \mathrm{eV}$ bandgap cutoff to spectral responsivity $\mathcal{R}(\lambda)$, quantifies PIN depletion design trade-offs and dark-current temperature scaling, derives the complete shot-plus-dark-plus-readout CMOS SNR equation, and diagnoses the transition from read-noise-limited to shot-noise-limited microscopy.

## Optical absorption, bandgap cutoff, and PIN photodiode architecture

An incident photon of wavelength $\lambda$ carries energy $E_{\mathrm{ph}} = h c / \lambda$. Expressing energy in electron-volts and wavelength in nanometers gives the essential optoelectronics conversion constant $h c / q = 1239.842\ \mathrm{eV\cdot nm}$:

$$
E_{\mathrm{ph}}\ (\mathrm{eV}) = \frac{1239.842}{\lambda_{\mathrm{nm}}}, \qquad \lambda_g = \frac{1239.842}{E_g}.
$$

For crystalline silicon ($E_g = 1.12\ \mathrm{eV}$ at $300\ \mathrm{K}$), the fundamental absorption cutoff sits at $\lambda_g \approx 1107\ \mathrm{nm}$. Photons with $\lambda > 1107\ \mathrm{nm}$ carry insufficient energy to lift an electron across silicon's indirect bandgap, so silicon turns nearly transparent in the short-wave infrared (SWIR, where telecommunications receivers switch to narrower-bandgap $\mathrm{InGaAs}$ with $E_g \approx 0.75\ \mathrm{eV}$). Conversely, deep-blue and near-UV photons ($350\text{–}450\ \mathrm{nm}$) absorb within the first $0.1\text{–}0.4\ \mu\mathrm{m}$ of silicon, where high front-surface recombination and front-side CMOS metal interconnect shadowing severely erode collection unless the wafer is thinned and **back-illuminated (BSI)** with a quarter-wave antireflection (AR) coating.

To capture red and near-infrared photons ($650\text{–}950\ \mathrm{nm}$, where silicon's absorption length grows from $3\ \mu\mathrm{m}$ to over $50\ \mu\mathrm{m}$) without sacrificing response speed, practical silicon photodiodes sandwich a thick, lightly doped **intrinsic (i) layer** of width $W_i$ between heavily doped $p^+$ and $n^+$ contacts—the **PIN photodiode**. Under modest reverse bias, the electric field sweeps across the entire intrinsic layer $W_i$, accomplishing two goals at once: (1) photogenerated electron-hole pairs drift rapidly across $W_i$ rather than diffusing slowly from field-free bulk silicon, and (2) widening the depletion gap $W_i$ reduces junction capacitance $C_j = A \varepsilon_s / W_i$, lifting the $RC$ electrical bandwidth $f_{RC} = 1 / (2\pi R_L C_j)$ until carrier transit time across $W_i$ becomes the competing speed limit.

## Derivation: external quantum efficiency, responsivity, dark current, and CMOS pixel SNR

Let an optical beam of monochromatic power $P_{\mathrm{opt}}$ (in $\mathrm{W}$) and wavelength $\lambda$ strike a photodiode. The incident photon arrival rate is $\Phi_{\mathrm{ph}} = P_{\mathrm{opt}} / (h c / \lambda)$. Define **external quantum efficiency** ($\mathrm{EQE}$, dimensionless fraction $0 \le \mathrm{EQE} \le 1$, or percentage $0\text{–}100\%$) as the ratio of collected external electrons per second to incident photons per second:

$$
\mathrm{EQE} = \frac{I_{\mathrm{ph}} / q}{P_{\mathrm{opt}} / (h c / \lambda)} = (1 - R_{\mathrm{opt}})\,\mathrm{IQE},
$$

where $R_{\mathrm{opt}}$ is front-surface Fresnel optical reflectance (reduced from $\sim 35\%$ on bare silicon to $< 2\%$ with tuned $\mathrm{Si_3N_4}$/$\mathrm{SiO_2}$ AR stacks) and $\mathrm{IQE}$ is internal quantum efficiency (the probability that an absorbed photon creates a carrier pair collected before recombining). Solving for **spectral responsivity** $\mathcal{R}(\lambda) = I_{\mathrm{ph}} / P_{\mathrm{opt}}$ (in $\mathrm{A/W}$) yields:

$$
\mathcal{R}(\lambda) = \mathrm{EQE}\,\frac{q \lambda}{h c} = \mathrm{EQE}\,\frac{\lambda_{\mathrm{nm}}}{1239.842}\ \mathrm{A/W}.
$$

Examine this linear wavelength scaling carefully! Even at a constant $\mathrm{EQE} = 80\%$, one watt of $850\ \mathrm{nm}$ near-infrared light contains nearly twice as many photons per second as one watt of $450\ \mathrm{nm}$ blue light, so ideal constant-EQE responsivity ramps smoothly upward with $\lambda$ until dropping precipitously at silicon's $1107\ \mathrm{nm}$ bandgap edge. In any unity-gain PN or PIN photodiode (without internal avalanche impact multiplication), conservation of energy and single-photon excitation cap $\mathrm{EQE} \le 100\%$ strictly.

Even in complete darkness, reverse-biased photodiodes leak a temperature-sensitive **dark current** $I_{\mathrm{dark}}$. In silicon at room temperature, dark current is typically dominated by Shockley-Read-Hall thermal generation via midgap defect traps inside the depleted volume ($I_{\mathrm{gen}} \propto q A W_i n_i / \tau_g$), scaling with $n_i \propto \exp(-E_g / (2 k_B T))$ rather than $n_i^2$. Near $300\ \mathrm{K}$, this activation energy ($\approx 0.56\text{–}0.60\ \mathrm{eV}$) causes silicon dark current to approximately **double every $8\text{–}10\ \mathrm{K}$**, captured in our synthetic teaching model by:

$$
I_{\mathrm{dark}}(T) = I_{\mathrm{dark}}(T_0)\,2^{(T - T_0)/\Delta T_2}, \qquad \Delta T_2 = 10.0\ \mathrm{K}.
$$

Consequently, thermoelectric Peltier cooling of a scientific microscopy camera head by $20\text{–}30\ \mathrm{K}$ cuts dark current four- to eight-fold—whereas allowing uncooled readout electronics to heat a bare sensor by $+20\ \mathrm{K}$ quadruples dark current!

Now integrate photocurrent and dark current over exposure duration $t_{\mathrm{int}}$ onto the sense capacitance of a **CMOS active-pixel sensor (APS)**. The expected number of collected signal photoelectrons $N_s$ and thermally generated dark electrons $N_d$ are:

$$
N_s = \frac{I_{\mathrm{ph}}\,t_{\mathrm{int}}}{q} = \frac{\mathcal{R}(\lambda)\,P_{\mathrm{opt}}\,t_{\mathrm{int}}}{q}, \qquad N_d = \frac{I_{\mathrm{dark}}\,t_{\mathrm{int}}}{q}.
$$

Both photon arrival and dark thermal emission are independent Poisson counting processes whose variances equal their means ($\sigma_{\mathrm{shot}}^2 = N_s$ and $\sigma_{\mathrm{dark}}^2 = N_d$). Adding the independent zero-mean Gaussian electronic readout noise variance $\sigma_{\mathrm{read}}^2$ (from source-follower $1/f$ noise, thermal noise, and ADC quantization, after correlated double sampling cancels reset $kTC$ noise) yields total electron noise standard deviation $\sigma_{\mathrm{tot}}$ and pixel **signal-to-noise ratio (SNR)**:

$$
\sigma_{\mathrm{tot}} = \sqrt{N_s + N_d + \sigma_{\mathrm{read}}^2}, \qquad \mathrm{SNR} = \frac{N_s}{\sqrt{N_s + N_d + \sigma_{\mathrm{read}}^2}}.
$$

Two asymptotic regimes immediately reveal microscopy optimization strategy:
1. **Read-noise-limited regime ($N_s \ll \sigma_{\mathrm{read}}^2 + N_d$):** $\mathrm{SNR} \approx N_s / \sqrt{N_d + \sigma_{\mathrm{read}}^2}$, scaling **linearly** with signal $N_s$. Cutting readout noise from $12\ e^-$ to $2\ e^-$ or cooling dark current delivers dramatic SNR gains in dim live-cell fluorescence.
2. **Photon-shot-noise-limited regime ($N_s \gg N_d + \sigma_{\mathrm{read}}^2$):** $\mathrm{SNR} \approx \sqrt{N_s}$, scaling as the **square root** of collected photoelectrons. Here only higher EQE, higher objective numerical aperture, or longer integration time (up to pixel **full-well capacity** $N_{\mathrm{FW}}$) improves SNR.

## Fully worked example

Analyze four optical-detection metrics on a synthetic laboratory fluorescence-microscopy silicon CMOS camera head operating at $\lambda = 532\ \mathrm{nm}$ and $550\ \mathrm{nm}$ ($hc / q = 1239.842\ \mathrm{eV\cdot nm}$):

1. **Green-band responsivity:** A front-illuminated synthetic silicon photodiode with $\mathrm{EQE} = 0.780$ at $\lambda = 532\ \mathrm{nm}$ exhibits responsivity:
   $$
   \mathcal{R}(532\ \mathrm{nm}) = 0.780 \times \frac{532}{1239.842} = 0.3347\ \mathrm{A/W}.
   $$
   At $\lambda = 650\ \mathrm{nm}$ with $\mathrm{EQE} = 0.650$, longer wavelength compensates lower quantum efficiency to yield nearly the same responsivity: $\mathcal{R}(650\ \mathrm{nm}) = 0.650 \times 650 / 1239.842 = 0.3408\ \mathrm{A/W}$.

2. **Back-illuminated AR-coated near-unity EQE:** A synthetic back-illuminated scientific photodiode measures $\mathcal{R} = 0.420\ \mathrm{A/W}$ at $\lambda = 550\ \mathrm{nm}$. Inverting the responsivity relation gives:
   $$
   \mathrm{EQE} = 100 \times \frac{\mathcal{R} \times 1239.842}{\lambda_{\mathrm{nm}}} = 100 \times \frac{0.420 \times 1239.842}{550} = 94.68\%,
   $$
   leaving only $5.32\%$ combined optical reflection and surface recombination loss.

3. **Thermoelectric cooling of dark current:** A room-temperature pixel has $I_{\mathrm{dark}}(300\ \mathrm{K}) = 4.00\ \mathrm{pA}$ with a $10.0\ \mathrm{K}$ doubling interval. Cooling the head by $20.0\ \mathrm{K}$ to $280\ \mathrm{K}$ cuts dark current four-fold:
   $$
   I_{\mathrm{dark}}(280\ \mathrm{K}) = 4.00 \times 2^{(280 - 300)/10} = 4.00 \times 2^{-2} = 1.00\ \mathrm{pA}.
   $$

4. **Bright versus dim microscopy SNR regimes:** For a bright fluorescent spot delivering $N_s = 1600\ e^-$ with $N_d = 100\ e^-$ and $\sigma_{\mathrm{read}} = 10.0\ e^-$ ($\sigma_{\mathrm{read}}^2 = 100$):
   $$
   \mathrm{SNR}_{\mathrm{bright}} = \frac{1600}{\sqrt{1600 + 100 + 100}} = \frac{1600}{\sqrt{1800}} = \frac{1600}{42.43} = 37.71,
   $$
   firmly shot-noise-limited ($N_s$ contributes $88.9\%$ of total variance). In contrast, for a dim fluorophore delivering $N_s = 25\ e^-$ with $N_d = 10\ e^-$ and $\sigma_{\mathrm{read}} = 12.0\ e^-$ ($\sigma_{\mathrm{read}}^2 = 144$):
   $$
   \mathrm{SNR}_{\mathrm{dim}} = \frac{25}{\sqrt{25 + 10 + 144}} = \frac{25}{\sqrt{179}} = \frac{25}{13.38} = 1.869,
   $$
   where readout variance accounts for $80.4\%$ of total noise so doubling signal to $50\ e^-$ nearly doubles SNR to $3.50$ ($1.87\times$).

## Regimes and model breakdown

Four practical boundaries limit the idealized photodiode and single-pixel SNR model:

- **Full-well saturation and blooming:** A finite pixel capacitance stores at most $N_{\mathrm{FW}}$ electrons (typically $10^4\text{–}10^5\ e^-$); bright over-exposure clips signal linearly and can spill charge into neighboring pixels unless anti-blooming drains are engineered.
- **Fixed-pattern noise (PRNU & DSNU):** Pixel-to-pixel variations in gain (photo-response non-uniformity) and dark-current "hot pixels" caused by localized silicon crystal defects add spatial variance proportional to $N_s^2$ that does not average out across frames without flat-field and dark-frame calibration.
- **Optical crosstalk and diffraction:** Long-wavelength NIR photons penetrate deeply into silicon and diffuse laterally into adjacent small pixels ($< 3\ \mu\mathrm{m}$ pitch) unless deep trench isolation (DTI) separates photodiodes.
- **Avalanche and SPAD operation:** Operating near or above reverse breakdown introduces internal avalanche multiplication gain $M$ (with excess noise factor $F(M)$) or Geiger-mode single-photon avalanche counting (SPAD) with dead time and afterpulsing—entirely outside unity-gain linear PIN modeling.

All detector parameters, dark-current scaling laws, and microscopy noise calculations in this course are `synthetic-original` teaching constructions from an AI-assisted personal hobby and learning project; they are unreviewed, formative-only, and strictly non-operational, offering zero Class 3B/4 laser safety authorization, medical diagnostic qualification, cleanroom fabrication sign-off, or academic credit.
