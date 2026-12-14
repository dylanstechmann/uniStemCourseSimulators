# Vibrational (FTIR/Raman) and Quantitative NMR Spectroscopy: Resolution, ATR Penetration, and Relaxation Budgets

**Course:** Analytical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Michelson Interferometry and FTIR Spectral Resolution

Fourier-transform infrared (FTIR) spectroscopy encodes all mid-infrared frequencies simultaneously into an interferogram $I(\delta)$ as a function of optical path difference (retardation) $\delta = 2 \Delta x$ between moving and fixed interferometer mirrors. For a monochromatic source of wavenumber $\tilde{\nu} = 1/\lambda$ ($\text{cm}^{-1}$), constructive and destructive interference oscillates as $\cos(2\pi \tilde{\nu} \delta)$, and Fourier transformation recovers the spectrum $B(\tilde{\nu})$.

Because a physical mirror scan stops at maximum retardation $\delta_{\max}$, the interferogram is multiplied by a boxcar truncation window of width $[-\delta_{\max}, \delta_{\max}]$, convolving every sharp spectral line with a $\text{sinc}$ instrument line shape (or wider triangular/Happ-Genzel apodized peak). Consequently, nominal FTIR spectral resolution $\Delta \tilde{\nu}$ is governed inversely by maximum optical retardation:

$$\Delta \tilde{\nu} \approx \frac{1}{\delta_{\max}} \quad [\text{cm}^{-1}].$$

To resolve two vibrational bands separated by $2.0\text{ cm}^{-1}$, $\delta_{\max}$ must reach at least $0.50\text{ cm}$. Increasing resolution by a factor of $k$ requires $k$-times longer scan retardation, which decreases signal-to-noise ratio (SNR) unless scan count $N_{\text{scans}}$ increases ($N_{\text{scans}} \propto k^2$ at fixed detector noise because $\text{SNR} \propto \sqrt{N_{\text{scans}}}$). Unlike dispersive grating spectrometers, FTIR gains the **Fellgett (multiplex) advantage** when detector-noise limited and the **Jacquinot (throughput) advantage** from circular apertures rather than narrow slits.

## 2. Attenuated Total Reflectance (ATR) Penetration Depth and Raman Scattering

In **attenuated total reflectance (ATR)** FTIR, infrared radiation propagates inside an internal reflection element (high refractive index $n_1$, e.g., diamond $n_1 \approx 2.40$ or ZnSe) at incidence angle $\theta > \theta_c = \arcsin(n_2 / n_1)$ against a lower-index sample ($n_2 < n_1$). Total internal reflection generates an evanescent wave decaying exponentially into the sample with **penetration depth** $d_p$:

$$d_p(\lambda) = \frac{\lambda}{2\pi n_1 \sqrt{\sin^2\theta - (n_2 / n_1)^2}} = \frac{1}{2\pi \tilde{\nu}\, n_1 \sqrt{\sin^2\theta - (n_2 / n_1)^2}}.$$

Crucially, $d_p$ scales linearly with wavelength $\lambda$ ($1/\tilde{\nu}$): bands at $1000\text{ cm}^{-1}$ probe three times deeper into a sample than bands at $3000\text{ cm}^{-1}$, distorting relative band intensities compared with transmission Beer-Lambert spectra unless an ATR wavelength correction is applied.

**Raman spectroscopy** probes vibrational modes via inelastic scattering rather than direct dipole absorption. While IR absorption requires a change in permanent dipole moment ($\partial \mu / \partial Q \neq 0$), Raman activity requires a change in molecular polarizability ($\partial \alpha / \partial Q \neq 0$). In centrosymmetric molecules, the **rule of mutual exclusion** dictates that vibrations cannot be both IR-active and Raman-active. Because non-resonant spontaneous Raman cross sections are weak ($\sim 10^{-30}\text{ cm}^2/\text{sr}$), Raman intensity scales with excitation frequency as $\nu_0^4$ (until competing fluorescence background overwhelms shorter-wavelength excitation).

## 3. Quantitative NMR (qNMR) and Spin-Lattice Relaxation ($T_1$) Delay Budgets

Nuclear magnetic resonance (NMR) spectroscopy is uniquely suited to **primary ratio quantification** because, under full relaxation and uniform excitation, the integrated area $A_i$ of a $^{1}\text{H}$ multiplet depends strictly on the number of equivalent nuclei $N_i$ and molar concentration $C_i$, independent of chemical structure or molar absorptivity:

$$\frac{C_{\text{analyte}}}{C_{\text{IS}}} = \left(\frac{A_{\text{analyte}}}{A_{\text{IS}}}\right)\left(\frac{N_{\text{IS}}}{N_{\text{analyte}}}\right).$$

However, quantitative accuracy fails catastrophically if the pulse repetition time $T_R = t_{\text{acq}} + d_1$ (acquisition time plus relaxation delay) is too short compared with the **spin-lattice relaxation time** $T_1$ of the slowest-relaxing quantified resonance! Following a $90^\circ$ ($\pi/2$) excitation pulse, longitudinal magnetization recovers exponentially as $M_z(t) = M_0(1 - e^{-t/T_1})$. Across repeated steady-state $90^\circ$ scans separated by $T_R$, fractional magnetization saturation follows:

$$f_{\text{rec}} = 1 - \exp\!\left(-\frac{T_R}{T_1}\right).$$

- If $T_R = 1\,T_1$, recovery is only $63.2\%$; if an internal standard has shorter $T_1$ ($95\%$ recovered) while the analyte has long $T_1$ ($63.2\%$ recovered), the peak-area ratio underestimates analyte concentration by $(1 - 0.632/0.950) \approx 33.5\%$!
- Setting $T_R \ge 5\,T_{1,\max}$ achieves $1 - e^{-5} = 99.33\%$ recovery ($< 0.7\%$ saturation error), while $T_R \ge 7\,T_{1,\max}$ reaches $99.91\%$ recovery ($< 0.1\%$ error). Using a smaller flip angle $\theta < 90^\circ$ (Ernst-angle excitation) allows shorter $T_R$ via $M_{\text{ss}}(\theta) \propto \frac{(1 - E_1)\sin\theta}{1 - E_1 \cos\theta}$ ($E_1 = e^{-T_R / T_1}$), though $90^\circ$ pulses with $T_R \ge 5\,T_{1,\max}$ remain the gold standard for bias-free qNMR integration.

## 4. Worked Example: ATR Penetration Depth and qNMR Relaxation Bias

1. **ATR penetration depth:** Consider an internal reflection crystal with $n_1 = 2.40$ against an aqueous/organic sample of $n_2 = 1.40$ at $\theta = 45.0^\circ$ ($\sin\theta = 0.70711$, $\sin^2\theta = 0.5000$) and wavenumber $\tilde{\nu} = 1600\text{ cm}^{-1}$ ($\lambda = 6.25\ \mu\text{m}$). First compute $(n_2/n_1)^2 = (1.40/2.40)^2 = 0.34028$, so $\sqrt{0.5000 - 0.34028} = 0.39965$. Then:
   $$d_p = \frac{6.25\ \mu\text{m}}{2\pi(2.40)(0.39965)} = 1.037\ \mu\text{m}.$$
   At $3200\text{ cm}^{-1}$ ($\lambda = 3.125\ \mu\text{m}$), $d_p$ halves to $0.519\ \mu\text{m}$.
2. **qNMR $T_1$ saturation bias and molar purity:** Synthetic analyte `SynthAnal-6` ($N_A = 2$ protons, $T_{1,A} = 4.00\text{ s}$) is mixed with internal standard `IS-6` ($C_{\text{IS}} = 10.0\text{ mM}$, $N_{\text{IS}} = 3$ protons, $T_{1,\text{IS}} = 1.00\text{ s}$). With an inadequate repetition time $T_R = 5.00\text{ s}$, `IS-6` recovers $1 - e^{-5.00} = 0.9933$ whereas `SynthAnal-6` recovers only $1 - e^{-5.00/4.00} = 0.7135$. If the true concentration is $C_A = 15.0\text{ mM}$ (ideal area ratio $A_A/A_{\text{IS}} = \frac{15.0 \times 2}{10.0 \times 3} = 1.000$), the observed saturated ratio drops to $1.000 \times (0.7135 / 0.9933) = 0.7183$, giving an apparent biased concentration of $10.77\text{ mM}$ ($-28.2\%$ bias). Extending $T_R$ to $5 \times 4.00 = 20.0\text{ s}$ raises $f_{\text{rec},A}$ to $0.9933$, eliminating differential saturation bias.

## 5. Model Boundaries and Non-Operational Scope

Real ATR contact depends on pressure and wavelength-dependent refractive index dispersion ($n_2(\lambda)$ near strong bands), and qNMR integration assumes uniform RF excitation bandwidth, negligible $^{13}\text{C}$ satellite overlap, and clean baseline phasing. No spectrometer operating instructions or clinical metabolite thresholds are included.
