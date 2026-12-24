# Fluorescence Physics, Stokes Shift, Dichroic Filter Cubes & Bleed-Through

## Learning aims

Fluorescence microscopy achieves extraordinary molecular specificity because excitation light and emitted fluorescence differ in wavelength, letting dichroic filter cubes reject excitation photons by six or more orders of magnitude while transmitting faint molecular emission. Yet quantitative fluorescence microscopy is notoriously vulnerable to spectral bleed-through, autofluorescence, optical-density leakage, and photobleaching. This lesson derives Stokes-shift energetics, quantum yield and molecular brightness, filter-cube optical-density (OD) blocking budgets, and two-channel linear spectral unmixing.

## Jablonski photophysics, Stokes shift, quantum yield, and brightness

When a fluorophore absorbs an excitation photon of wavelength $\lambda_{\mathrm{ex}}$ (energy $E_{\mathrm{ex}} = hc/\lambda_{\mathrm{ex}}$), it jumps from the ground singlet state $S_0$ to an excited vibrational sublevel of $S_1$. Within picoseconds ($10^{-12}\text{ s}$), non-radiative vibrational relaxation drops the molecule to the lowest vibrational level of $S_1$, dissipating excess energy as heat to the solvent. From that relaxed state, the molecule returns to $S_0$ over a nanosecond fluorescence lifetime $\tau$ by emitting a lower-energy photon of longer wavelength $\lambda_{\mathrm{em}} > \lambda_{\mathrm{ex}}$ (radiative rate $k_r$) or via competing non-radiative decay/quenching pathways (rate $k_{nr}$).

The wavelength red-shift $\Delta\lambda_S = \lambda_{\mathrm{em}} - \lambda_{\mathrm{ex}}$ (or energy shift $\Delta E_S = hc/\lambda_{\mathrm{ex}} - hc/\lambda_{\mathrm{em}}$, equivalently wavenumber shift $\Delta\tilde{\nu} = \lambda_{\mathrm{ex}}^{-1} - \lambda_{\mathrm{em}}^{-1}$) is the **Stokes shift**. Because vibrational relaxation precedes emission, the emission spectrum is approximately a mirror image of the $S_0 \to S_1$ absorption band shifted to longer wavelengths.

The competing decay rates define the **fluorescence lifetime** $\tau$ and **fluorescence quantum yield** $\Phi_F$:

$$\tau = \frac{1}{k_r + k_{nr}}, \qquad \Phi_F = \frac{k_r}{k_r + k_{nr}} = k_r\,\tau.$$

An ideal fluorophore has $\Phi_F \to 1$, whereas quenching pathways increase $k_{nr}$, simultaneously lowering both $\Phi_F$ and $\tau$. Under weak, unsaturated excitation, the photon emission rate per molecule scales with the product of its molar extinction coefficient $\varepsilon$ (or absorption cross section $\sigma = 3.824\times 10^{-21}\,\varepsilon\text{ cm}^2$ for $\varepsilon$ in $\text{M}^{-1}\text{cm}^{-1}$) and its quantum yield $\Phi_F$, defining **molecular brightness**:

$$B_{\mathrm{mol}} = \varepsilon\,\Phi_F.$$

Comparing two fluorophores purely by quantum yield $\Phi_F$ is a classic mistake: a dye with $\Phi_F = 0.90$ and weak absorption $\varepsilon = 20000\text{ M}^{-1}\text{cm}^{-1}$ ($B_{\mathrm{mol}} = 18000$) is dimmer per molecule than one with $\Phi_F = 0.65$ and $\varepsilon = 80000\text{ M}^{-1}\text{cm}^{-1}$ ($B_{\mathrm{mol}} = 52000$).

## Epifluorescence filter cubes and optical-density (OD) blocking

In an epifluorescence microscope, excitation light passes through an **excitation filter** (selecting the excitation band), reflects at $45^\circ$ off a **dichroic beamsplitter** (high reflectance at $\lambda_{\mathrm{ex}}$, high transmittance at $\lambda_{\mathrm{em}}$) into the objective, excites the specimen, and the Stokes-shifted fluorescence returns through the same objective, transmits through the dichroic mirror, and passes through an **emission (barrier) filter** to the detector.

Filter attenuation is quantified by **optical density (OD)**:

$$\mathrm{OD}(\lambda) = -\log_{10} T(\lambda) \iff T(\lambda) = 10^{-\mathrm{OD}(\lambda)}.$$

Because cascaded filters in series multiply their transmittances ($T_{\mathrm{tot}} = T_1 T_2 \cdots$), their optical densities **add**:

$$\mathrm{OD}_{\mathrm{tot}}(\lambda) = \mathrm{OD}_{\mathrm{dichroic}}(\lambda) + \mathrm{OD}_{\mathrm{em}}(\lambda)$$

for stray excitation light reflected off the coverslip toward the camera. Even if a specimen reflects $1\%$ of excitation light back into the objective while fluorescence efficiency is only $10^{-5}$ of incident flux, achieving a $100:1$ fluorescence-to-excitation-leakage ratio requires at least $10^{-5}$ excitation suppression in the emission path—which is why real fluorescence filter sets specify $\mathrm{OD} \ge 6$ ($T \le 10^{-6}$) across the excitation band while preserving $T \ge 0.85$–$0.95$ across the emission passband.

## Derivation: Two-channel linear spectral bleed-through unmixing

Real fluorophores have broad, asymmetric emission tails extending $80$–$150\text{ nm}$ toward longer wavelengths. In dual-color imaging (say, synthetic green Fluor 1 and orange Fluor 2), the long-wavelength tail of Fluor 1 leaks into Channel 2 with crosstalk fraction $\beta_{12}$, while a smaller fraction $\beta_{21}$ of Fluor 2 may leak into Channel 1 (or via cross-excitation). Denoting the true unmixed signals of the two dyes in their native channels as $x_1, x_2$ and the observed background-subtracted signals in Channels 1 and 2 as $y_1, y_2$, the linear forward mixing model is

$$\begin{pmatrix} y_1 \\ y_2 \end{pmatrix} = \begin{pmatrix} 1 & \beta_{21} \\ \beta_{12} & 1 \end{pmatrix} \begin{pmatrix} x_1 \\ x_2 \end{pmatrix}.$$

Inverting the $2\times 2$ mixing matrix (valid whenever $\Delta = 1 - \beta_{12}\beta_{21} > 0$, always satisfied for physical filter sets where $\beta_{12}, \beta_{21} < 1$) yields the exact **linear spectral unmixing equations**:

$$x_1 = \frac{y_1 - \beta_{21} y_2}{1 - \beta_{12}\beta_{21}}, \qquad x_2 = \frac{y_2 - \beta_{12} y_1}{1 - \beta_{12}\beta_{21}}.$$

How do you obtain $\beta_{12}$ and $\beta_{21}$? Never guess them from datasheet plots alone: measure single-stained control samples (Fluor 1 alone gives $\beta_{12} = y_2 / y_1$; Fluor 2 alone gives $\beta_{21} = y_1 / y_2$) using the exact same filter cube, light source, and camera gain. Crucially, notice what linear unmixing does to **noise variance**: assuming independent channel variances $\sigma_1^2$ and $\sigma_2^2$,

$$\mathrm{Var}(x_2) = \frac{\sigma_2^2 + \beta_{12}^2 \sigma_1^2}{(1 - \beta_{12}\beta_{21})^2}.$$

Even after algebraic subtraction removes the mean bleed-through bias, the shot noise of the bright donor channel ($\beta_{12}^2 \sigma_1^2$) permanently inflates the variance of the dim acceptor channel! When $\beta_{12} y_1 \approx y_2$, unmixing correctly reveals $x_2 \approx 0$—catching a false co-localization artifact where bleed-through masqueraded as a second fluorophore.

## Fully worked example

1. **Stokes shift and photon energy loss:** A synthetic fluorophore absorbs maximally at $\lambda_{\mathrm{ex}} = 488.0\text{ nm}$ and emits maximally at $\lambda_{\mathrm{em}} = 520.0\text{ nm}$. Using $hc = 1239.84\text{ eV}\cdot\text{nm}$:
   $$E_{\mathrm{ex}} = \frac{1239.84}{488.0} = 2.5407\text{ eV}, \qquad E_{\mathrm{em}} = \frac{1239.84}{520.0} = 2.3843\text{ eV},$$
   $$\Delta E_S = E_{\mathrm{ex}} - E_{\mathrm{em}} = 0.1564\text{ eV}, \qquad \Delta\lambda_S = 520.0 - 488.0 = 32.0\text{ nm}.$$
2. **Filter-cube OD budget:** Suppose excitation back-reflection entering the detection path carries $1.0\times 10^{8}$ photons per pixel, while true fluorescence emission carries $2.0\times 10^{3}$ photons per pixel. If the dichroic mirror provides $\mathrm{OD}_{\mathrm{dic}} = 2.0$ ($T = 10^{-2}$) at $\lambda_{\mathrm{ex}}$ and the emission barrier filter provides $\mathrm{OD}_{\mathrm{em}} = 5.0$ ($T = 10^{-5}$) at $\lambda_{\mathrm{ex}}$, total excitation blocking is $\mathrm{OD}_{\mathrm{tot}} = 2.0 + 5.0 = 7.0$ ($T_{\mathrm{ex}} = 10^{-7}$). Leaked excitation reaching the camera is $1.0\times 10^{8} \times 10^{-7} = 10.0$ photons per pixel. If emission transmittance is $T_{\mathrm{em}} = 0.85$, transmitted fluorescence is $1700$ photons per pixel, yielding a clean signal-to-leakage ratio of $1700 / 10.0 = 170$. Dropping the barrier filter to $\mathrm{OD} = 3.0$ would raise leakage to $1000$ photons per pixel, swamping faint dim structures.
3. **Two-channel unmixing:** A dual-channel synthetic measurement records $y_1 = 1200\text{ e}^-$ in Channel 1 and $y_2 = 520\text{ e}^-$ in Channel 2, with control-calibrated crosstalk $\beta_{12} = 0.12$ and $\beta_{21} = 0.04$. Then $\Delta = 1 - (0.12)(0.04) = 0.9952$, giving
   $$x_1 = \frac{1200 - 0.04(520)}{0.9952} = \frac{1179.2}{0.9952} = 1184.89\text{ e}^-,$$
   $$x_2 = \frac{520 - 0.12(1200)}{0.9952} = \frac{376.0}{0.9952} = 377.81\text{ e}^-.$$
   Raw Channel 2 overestimated Fluor 2 by $(520 - 377.81)/377.81 = 37.6\%$ purely due to Channel 1 bleed-through!

## Regimes and model breakdown

Linear spectral unmixing and constant molecular brightness assume (a) unsaturated excitation well below stimulated-emission/triplet shelving ($I \ll I_{\mathrm{sat}}$), (b) negligible photobleaching during the frame acquisition, (c) spatially uniform illumination and constant solvent pH/environment (since pH shifts can alter emission spectra and therefore $\beta_{12}$), and (d) zero detector saturation clipping (clipped pixels break linearity completely). Furthermore, single-channel raw intensities cannot distinguish bleed-through from true co-localized dye without single-fluorophore control spectra. All fluorophore parameters and filter cubes here are synthetic teaching models and do not constitute clinical diagnostic assays or biosafety protocols.
