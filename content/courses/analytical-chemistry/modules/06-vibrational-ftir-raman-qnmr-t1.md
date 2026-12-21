# Vibrational (FTIR/Raman) and Quantitative NMR Spectroscopy: Resolution, ATR Penetration, and Relaxation Budgets

**Course:** Analytical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory validation, or laboratory operating claims.

## 1. Michelson Interferometry, FTIR Spectral Resolution, and ATR-FTIR / Raman Contrasts

Fourier-transform infrared (FTIR) spectroscopy encodes all mid-infrared frequencies simultaneously into an interferogram $I(\delta)$ as a function of optical path difference (retardation) $\delta = 2\Delta x$ between moving and fixed interferometer mirrors. For a monochromatic source of wavenumber $\tilde{\nu} = 1/\lambda$ ($\text{cm}^{-1}$), constructive and destructive interference oscillates as $\cos(2\pi \tilde{\nu} \delta)$, and Fourier transformation recovers the spectrum $B(\tilde{\nu})$. Truncating the mirror travel at maximum retardation $\delta_{\max}$ limits nominal spectral resolution inversely:

$$\Delta \tilde{\nu} \approx \frac{1}{\delta_{\max}} \quad [\text{cm}^{-1}].$$

Unlike dispersive grating spectrometers, FTIR gains the **Fellgett (multiplex) advantage** when detector-noise limited (all resolution elements observed simultaneously) and the **Jacquinot (throughput) advantage** from circular apertures rather than narrow slits.

In **attenuated total reflectance (ATR)** FTIR, infrared radiation propagates inside an internal reflection element (high refractive index $n_1$, e.g., diamond $n_1 \approx 2.40$ or $\text{ZnSe}$) at incidence angle $\theta > \theta_c = \arcsin(n_2/n_1)$ against a lower-index sample ($n_2 < n_1$), creating an exponentially decaying evanescent wave with **penetration depth** $d_p$:

$$d_p(\lambda) = \frac{\lambda}{2\pi n_1 \sqrt{\sin^2\theta - (n_2 / n_1)^2}} = \frac{1}{2\pi \tilde{\nu}\, n_1 \sqrt{\sin^2\theta - (n_2 / n_1)^2}}.$$

Because $d_p \propto \lambda = 1/\tilde{\nu}$, bands at $1000\text{ cm}^{-1}$ probe three times deeper than bands at $3000\text{ cm}^{-1}$, distorting relative band intensities compared with transmission Beer–Lambert spectra unless an ATR wavelength correction is applied.

**Raman spectroscopy** probes vibrational modes via inelastic light scattering rather than direct dipole absorption. While IR absorption requires a change in permanent dipole moment ($\partial\mu/\partial Q \neq 0$), Raman activity requires a change in molecular polarizability ($\partial\alpha/\partial Q \neq 0$). In centrosymmetric molecules, the **rule of mutual exclusion** dictates that vibrations cannot be both IR-active and Raman-active. Non-resonant spontaneous Raman scattering cross sections are intrinsically weak ($\sim 10^{-30}\text{ cm}^2/\text{sr}$), and scattered intensity scales steeply with excitation frequency as $\nu_0^4$ (until competing electronic fluorescence swamps shorter-wavelength lasers).

## 2. Quantitative NMR (qNMR) and Spin-Lattice Relaxation ($T_1$) Budgets

Nuclear magnetic resonance (NMR) spectroscopy provides **primary molar-ratio quantification** because, under full longitudinal relaxation and uniform RF excitation, the integrated area $A_i$ of a $^{1}\text{H}$ multiplet depends strictly on the number of chemically equivalent nuclei $N_i$ and molar concentration $C_i$, completely independent of molecular structure or molar absorptivity:

$$\frac{C_{\text{analyte}}}{C_{\text{IS}}} = \left(\frac{A_{\text{analyte}}}{A_{\text{IS}}}\right)\left(\frac{N_{\text{IS}}}{N_{\text{analyte}}}\right).$$

Quantitative accuracy fails severely, however, if the pulse repetition time $T_R = t_{\text{acq}} + d_1$ (acquisition time plus relaxation delay) is too short compared with the **spin-lattice relaxation time** $T_1$ of the slowest-relaxing quantified resonance! Following repeated $90^\circ$ ($\pi/2$) pulses separated by $T_R$, fractional steady-state recovery follows $f_{\text{rec}} = 1 - \exp(-T_R / T_1)$, making $T_R \ge 5\,T_{1,\max}$ ($99.33\%$ recovery) or $T_R \ge 7\,T_{1,\max}$ ($99.91\%$ recovery) the standard bias-control rule for $90^\circ$ qNMR.

## 3. First-Principles Derivation: Interferogram Truncation, Evanescent Decay Depth, and Bloch Steady-State / Ernst-Angle qNMR

### 3.1 Fourier Transform of a Boxcar-Truncated Interferogram and Resolution–Time Trade-Off

Consider a monochromatic source at wavenumber $\tilde{\nu}_0$ whose ideal infinite interferogram (minus its DC baseline) is $I_{\text{AC}}(\delta) = I_0 \cos(2\pi \tilde{\nu}_0 \delta)$. Because a physical mirror moves only over $[-\delta_{\max}, +\delta_{\max}]$, the measured interferogram is multiplied by a boxcar window $\Pi(\delta / (2\delta_{\max}))$. Taking the cosine Fourier transform gives the **instrument line shape (ILS)**:

$$B(\tilde{\nu}) = \int_{-\delta_{\max}}^{+\delta_{\max}} I_0 \cos(2\pi \tilde{\nu}_0 \delta)\cos(2\pi \tilde{\nu}\delta)\,d\delta = \frac{I_0}{2}\int_{-\delta_{\max}}^{+\delta_{\max}} \left[\cos\!\left(2\pi(\tilde{\nu} - \tilde{\nu}_0)\delta\right) + \cos\!\left(2\pi(\tilde{\nu} + \tilde{\nu}_0)\delta\right)\right]d\delta.$$

Retaining the positive-frequency peak near $\tilde{\nu} \approx \tilde{\nu}_0$ evaluates cleanly to a $\text{sinc}$ function:

$$B(\tilde{\nu}) \approx I_0\,\delta_{\max}\,\frac{\sin\!\left(2\pi(\tilde{\nu} - \tilde{\nu}_0)\delta_{\max}\right)}{2\pi(\tilde{\nu} - \tilde{\nu}_0)\delta_{\max}} = I_0\,\delta_{\max}\,\text{sinc}\!\left(2\pi(\tilde{\nu} - \tilde{\nu}_0)\delta_{\max}\right).$$

The first zero crossing occurs at $|\tilde{\nu} - \tilde{\nu}_0| = \frac{1}{2\delta_{\max}}$ (FWHM $\approx 0.603/\delta_{\max}$), and boxcar truncation produces deep negative side lobes ($-21.7\%$ of peak height) that distort adjacent weak bands. Multiplying the interferogram by a smooth **apodization function** (such as triangular or Happ–Genzel weighting) suppresses side lobes below $2\%$ at the cost of widening the effective resolution to $\Delta\tilde{\nu} \approx 1/\delta_{\max}$.

Now track the **trading rule** between resolution and measurement time: shrinking $\Delta\tilde{\nu}$ by a factor $k$ narrows each spectral bin by $k$, reducing signal per bin by $k$ while requiring $k\times$ longer mirror travel per scan. To restore the same signal-to-noise ratio (since $\text{SNR} \propto \Delta\tilde{\nu}\sqrt{N_{\text{scans}}}$ at fixed detector noise), the analyst must co-add $N_{\text{scans}} \propto k^2$ scans—requiring $k \times k^2 = k^3$ times more total acquisition time at fixed mirror speed!

### 3.2 Evanescent Penetration Depth $d_p$ from Complex Snell Refraction

For a plane electromagnetic wave incident from crystal medium $n_1$ onto sample medium $n_2 < n_1$ at angle $\theta$, Snell's law states $n_1 \sin\theta = n_2 \sin\theta_t$. When $\theta > \theta_c = \arcsin(n_2/n_1)$, $\sin\theta_t = (n_1/n_2)\sin\theta > 1$, so $\cos\theta_t$ becomes purely imaginary:

$$\cos\theta_t = \sqrt{1 - \sin^2\theta_t} = i\,\sqrt{\left(\frac{n_1}{n_2}\right)^2\sin^2\theta - 1}.$$

In medium $2$, the wave vector component normal to the interface is $k_{2,z} = \frac{2\pi n_2}{\lambda}\cos\theta_t = i\,\frac{2\pi}{\lambda}\sqrt{n_1^2 \sin^2\theta - n_2^2} \equiv i\,\gamma$, where $\lambda$ is the **vacuum** wavelength. Substituting $k_{2,z} = i\gamma$ into the transmitted electric field $E(z) = E_0 e^{i k_{2,z} z}$ converts wave propagation into pure exponential decay:

$$E(z) = E_0\,e^{-z / d_p}, \qquad d_p = \frac{1}{\gamma} = \frac{\lambda}{2\pi n_1 \sqrt{\sin^2\theta - (n_2/n_1)^2}}.$$

Notice a subtle distinction: $d_p$ is the $1/e$ decay depth of the **electric field amplitude** $E(z)$; optical intensity $I(z) \propto |E(z)|^2 = |E_0|^2 e^{-2z/d_p}$ decays twice as fast ($1/e$ at $d_p/2$), while effective ATR Beer–Lambert path length $d_e$ also depends on polarization ($s$ vs. $p$) and the refractive-index ratio $n_2/n_1$.

### 3.3 Bloch-Equation Steady-State Magnetization and the Ernst Flip Angle

Between consecutive RF pulses separated by repetition period $T_R$, longitudinal nuclear magnetization $M_z(t)$ relaxes toward thermal equilibrium $M_0$ according to the longitudinal Bloch differential equation:

$$\frac{dM_z}{dt} = \frac{M_0 - M_z}{T_1}.$$

Integrating from $t = 0^+$ (immediately after a pulse of flip angle $\theta$, when $M_z(0^+) = M_z^{-}\cos\theta$) to $t = T_R^-$ (just before the next pulse) yields:

$$M_z(T_R^-) = M_0\left(1 - E_1\right) + M_z(0^+)\,E_1, \qquad E_1 = \exp\!\left(-\frac{T_R}{T_1}\right).$$

In dynamic steady state ($M_z(T_R^-) = M_z^{-}$), substituting $M_z(0^+) = M_z^{-}\cos\theta$ and solving for $M_z^{-}$ gives:

$$M_z^{-} = M_0\,\frac{1 - E_1}{1 - E_1 \cos\theta}.$$

The observable transverse signal detected immediately after each flip-angle-$\theta$ pulse is $M_{xy}(0^+) = M_z^{-}\sin\theta$, yielding the exact **Bloch steady-state signal**:

$$M_{\text{ss}}(\theta) = M_0\,\frac{(1 - E_1)\sin\theta}{1 - E_1 \cos\theta}.$$

Check two crucial regimes:
1. **Quantitative $90^\circ$ pulse ($\theta = \pi/2$, $\sin\theta = 1, \cos\theta = 0$):** The denominator simplifies to $1$, giving pure recovery $M_{\text{ss}}(90^\circ) = M_0(1 - e^{-T_R/T_1})$. Setting $T_R \ge 5 T_{1,\max}$ ensures $E_1 \le e^{-5} = 0.00674$, capping differential saturation bias below $0.7\%$ across all protons regardless of individual $T_1$ differences.
2. **Optimal SNR per scan (Ernst angle $\theta_E$):** Differentiating $M_{\text{ss}}(\theta)$ with respect to $\theta$ and setting $\frac{d}{d\theta}\!\left(\frac{\sin\theta}{1 - E_1\cos\theta}\right) = \frac{\cos\theta - E_1}{(1 - E_1\cos\theta)^2} = 0$ proves the **Ernst-angle condition**:
   $$\cos\theta_E = E_1 = \exp\!\left(-\frac{T_R}{T_1}\right).$$
   For fast qualitative scanning ($T_R < T_1$), tilting to $\theta_E < 90^\circ$ maximizes SNR per unit time, **but** because $\theta_E$ depends on $T_1$, protons with different $T_1$ values experience unequal saturation factors $\frac{(1 - E_1)\sin\theta}{1 - E_1\cos\theta}$—re-introducing quantitative area bias unless $T_R$ is lengthened or $T_1$ factors are explicitly calibrated!

## 4. Quantitative Scaling and Regime Comparison

| Spectroscopic Modality | Observable & Selection Rule | Resolution / Path Scaling | Quantitative Calibration Need | Primary Bias / Trade-Off |
| --- | --- | --- | --- | --- |
| Transmission FTIR | Dipole ($\partial\mu/\partial Q \neq 0$) | $\Delta\tilde{\nu} \approx 1/\delta_{\max}$; time $\propto (\Delta\tilde{\nu})^{-3}$ | External Beer–Lambert standards | Fringing in thin films; strong $\text{H}_2\text{O}$ bands |
| ATR-FTIR | Evanescent dipole absorption | $d_p \propto \lambda = 1/\tilde{\nu}$ | ATR wavelength correction + calibration | Anomalous $n_2(\tilde{\nu})$ shift; contact pressure |
| Spontaneous Raman | Polarizability ($\partial\alpha/\partial Q \neq 0$) | Intensity $\propto \nu_0^4$; $\text{H}_2\text{O}$ weak | Internal standard (laser/focus drift) | Electronic fluorescence at short $\lambda_0$ |
| $90^\circ$ qNMR ($T_R \ge 5 T_{1,\max}$) | Nuclear spin magnetization ($^1\text{H}$) | $f_{\text{rec}} = 1 - e^{-T_R/T_1} \ge 99.33\%$ | Primary molar ratio (no analyte standard!) | Long experiment time; $\sim \text{mM}$ LOQ |
| Ernst-angle fast NMR ($\theta_E < 90^\circ$) | Steady-state $M_{\text{ss}}(\theta_E)$ | $\cos\theta_E = e^{-T_R/T_1}$ | Biased unless $T_1$-corrected | Unequal $T_1$ causes systematic integral bias |

## 5. Worked Example: ATR Penetration Depth, qNMR $T_1$ Bias, and Ernst Angle

1. **ATR penetration depth:** Consider an internal reflection crystal with $n_1 = 2.40$ against an aqueous/organic sample of $n_2 = 1.40$ at $\theta = 45.0^\circ$ ($\sin\theta = 0.70711$, $\sin^2\theta = 0.5000$) and wavenumber $\tilde{\nu} = 1600\text{ cm}^{-1}$ ($\lambda = 6.25\ \mu\text{m}$). First compute $(n_2/n_1)^2 = (1.40/2.40)^2 = 0.34028$, so $\sqrt{0.5000 - 0.34028} = 0.39965$. Then:
   $$d_p = \frac{6.25\ \mu\text{m}}{2\pi(2.40)(0.39965)} = 1.037\ \mu\text{m}.$$
   At $3200\text{ cm}^{-1}$ ($\lambda = 3.125\ \mu\text{m}$), $d_p$ halves to $0.519\ \mu\text{m}$.
2. **qNMR $T_1$ saturation bias and molar purity:** Synthetic analyte `SynthAnal-6` ($N_A = 2$ protons, $T_{1,A} = 4.00\text{ s}$) is mixed with internal standard `IS-6` ($C_{\text{IS}} = 10.0\text{ mM}$, $N_{\text{IS}} = 3$ protons, $T_{1,\text{IS}} = 1.00\text{ s}$). With an inadequate repetition time $T_R = 5.00\text{ s}$, `IS-6` recovers $1 - e^{-5.00} = 0.9933$ whereas `SynthAnal-6` recovers only $1 - e^{-5.00/4.00} = 0.7135$. If the true concentration is $C_A = 15.0\text{ mM}$ (ideal area ratio $A_A/A_{\text{IS}} = \frac{15.0 \times 2}{10.0 \times 3} = 1.000$), the observed saturated ratio drops to $1.000 \times (0.7135 / 0.9933) = 0.7183$, giving an apparent biased concentration of $10.78\text{ mM}$ ($-28.2\%$ bias). Extending $T_R$ to $5 \times 4.00 = 20.0\text{ s}$ raises $f_{\text{rec},A}$ to $0.9933$, eliminating differential saturation bias.
3. **Ernst-angle trade-off check:** If `SynthAnal-6` ($T_{1,A} = 4.00\text{ s}$) were pulsed rapidly at $T_R = 2.00\text{ s}$ ($E_1 = e^{-0.500} = 0.6065$), its optimal Ernst angle is $\theta_E = \arccos(0.6065) = 52.66^\circ$, yielding $M_{\text{ss}}(52.66^\circ)/M_0 = 0.4949$ versus $0.3935$ for a $90^\circ$ pulse ($+25.8\%$ higher SNR per scan)—yet `IS-6` ($T_1 = 1.00\text{ s}$, $E_1 = 0.1353$) at the same $52.66^\circ$ pulse gives $M_{\text{ss}}/M_0 = 0.7489$, leaving a $-33.9\%$ differential quantification bias!

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Anomalous refractive-index dispersion in ATR-FTIR:** Near intense infrared absorption bands, Kramers–Kronig dispersion causes sample refractive index $n_2(\tilde{\nu})$ to swing rapidly across the peak, lowering $n_2$ on the high-wavenumber side and raising $n_2$ on the low-wavenumber side (approaching $n_1\sin\theta$). This shifts ATR peaks to lower wavenumbers and creates asymmetric low-wavenumber tails relative to transmission spectra.
2. **Fluorescence competition and self-heating in Raman:** Trace colored impurities fluoresce with cross sections $\sim 10^{6}\text{–}10^{10}\times$ larger than spontaneous Raman scattering, forcing a shift to longer near-IR wavelengths ($785\text{ nm}$ or $1064\text{ nm}$) at steep $\nu_0^4$ intensity loss, while tight laser focusing can thermally alter dark solids.
3. **$^{13}\text{C}$ satellites and Lorentzian wing truncation in qNMR:** Natural-abundance $^{13}\text{C}$ ($1.07\%$) splits $1.1\%$ of each C–H proton integral into two $^{13}\text{C}$ satellites at $\pm J_{\text{CH}}/2$; integrating inside the satellites on one peak while including them on another introduces $\sim 1\%$ systematic error. Similarly, integrating less than $\pm 20\,\text{FWHM}$ around a Lorentzian line truncates $> 1.5\%$ of peak tail area.
4. **Non-uniform RF excitation and phase/baseline drift:** Finite RF pulse durations excite off-resonance peaks near spectral edges with lower effective flip angle than center peaks, while slight first-order phase errors corrupt numerical integration limits.

### 6.2 Scope Boundaries

All interferometric, evanescent-wave, and Bloch-relaxation models above are idealized synthetic physical frameworks. No spectrometer shimming instructions, pulse-sequence code, laser safety SOPs, or clinical metabolite thresholds are included.
