# Semiconductor Detectors: HPGe, Si & CZT Depletion, Leakage & Resolution

## Charge generation and collection

In a semiconductor detector, ionizing radiation creates electron-hole pairs with average pair-creation energy $w$: about 2.96 eV in germanium at 77 K and 3.6 eV in silicon at room temperature. Because $w$ is much smaller than the 26–30 eV per ion pair in gases, a 1 MeV gamma produces about $3.4 \times 10^5$ pairs in germanium, giving superior statistical resolution. The Fano factor $F$ is less than one because pair creation is not purely Poisson; for germanium, $F \approx 0.1$–0.15.

The intrinsic energy resolution from pair statistics is

$$\mathrm{FWHM}_{\mathrm{int}} = 2.355 \, E \sqrt{\frac{F \, w}{E}} = 2.355 \sqrt{F \, w \, E},$$

when $E$ and $w$ are in the same units. For a 1.332 MeV gamma in HPGe with $F = 0.12$ and $w = 2.96$ eV, the number of pairs is $1.332 \times 10^6/2.96 \approx 4.5 \times 10^5$, and the intrinsic FWHM is about 1.62 keV. Observed HPGe FWHM is usually 1.8–2.2 keV at 1.33 MeV because of incomplete charge collection, trapping, leakage current and electronic noise.

## Depletion and geometry

A semiconductor diode is operated under reverse bias to create a depletion region with a strong electric field. For a junction with doping concentration $N$, the depletion width grows as $W \propto \sqrt{V/N}$. A fully depleted detector ensures that the entire active volume is sensitive and that charge is collected quickly. High-purity germanium (HPGe) achieves very low net impurity concentrations, allowing large volumes (tens to hundreds of cm$^3$) to be fully depleted with moderate bias. Silicon detectors are typically thin and are used for charged particles, X-rays and low-energy gamma rays; their stopping power for high-energy gammas is small. CZT (CdZnTe) offers high atomic number and room-temperature operation, but hole trapping, charge collection non-uniformity and polarization limit energy resolution and large-volume uniformity.

## Leakage current and noise

Reverse-biased diodes have leakage current from thermal generation and surface effects. Leakage current adds shot noise and drifts with temperature; in HPGe, cooling to 77 K is required to suppress it. Silicon detectors are often cooled or operated with long shaping times to reduce noise, while CZT operates at room temperature but with significant leakage and trapping. The preamplifier, shaping time and detector capacitance together determine electronic noise; longer shaping reduces series noise but increases leakage-current noise and pile-up.

## HPGe vs. scintillator

HPGe provides excellent energy resolution—often 0.1–0.2% at 1.33 MeV versus 6–8% for NaI(Tl)—which allows identification of closely spaced gamma lines and accurate peak-area analysis in complex mixtures. The cost is cryogenic operation, larger size and cost, and lower efficiency per unit volume for high-energy gammas compared with large NaI(Tl) crystals. Peak-to-Compton ratios are much higher for HPGe, improving low-level detection.

## Practical limits

Dead layers, incomplete charge collection and ballistic deficit distort spectra. Calibration must be performed with sources covering the energy range of interest, and efficiency curves must account for geometry and attenuation in the detector housing. All detector parameters used in this package are synthetic teaching values. Real semiconductor detectors require manufacturer calibration, radiation-damage monitoring and qualified health-physics oversight; this course does not authorize operation, calibration or safety decisions for them.

## Derivation: Fano statistics and depletion

The number of electron-hole pairs is $N=E/w$. If pair creation were a Poisson process, $\operatorname{Var}(N)=N$ and the energy resolution would be limited by $\sqrt{N}$. In fact the total energy is fixed, so the number of pairs and the energy lost to phonons are anti-correlated; the variance is reduced by the Fano factor:

$$\operatorname{Var}(N)=F N,\qquad F<1.$$

The pulse height is proportional to $N$, so the intrinsic standard deviation in energy is $\sigma_E=w\sqrt{FN}=w\sqrt{FE/w}=\sqrt{FwE}$. Converting to FWHM gives $\mathrm{FWHM}_{\mathrm{int}}=2.355\sqrt{FwE}$ when $w$ and $E$ are in the same units. For $E=1.332$ MeV, $w=2.96$ eV and $F=0.12$, $N=4.50\times10^5$ and

$$\mathrm{FWHM}_{\mathrm{int}}=2.355\sqrt{0.12\times2.96\times1.332\times10^6}\ \mathrm{eV}=1.62\ \mathrm{keV}.$$

The observed linewidth is larger, typically 1.8–2.2 keV, because trapping, incomplete charge collection, ballistic deficit and preamplifier noise add in quadrature.

Depletion follows from Poisson's equation. For a one-sided abrupt junction with donor concentration $N_D$, the depletion width is

$$W=\sqrt{\frac{2\varepsilon V}{qN_D}},$$

so the voltage needed to deplete a width $W$ grows as $N_DW^2$. High-purity germanium reduces $N_D$ enough to deplete tens of centimeters at a few kilovolts. The capacitance falls as the depletion width grows, reducing series noise, but the depleted volume must still be large enough to stop the gamma ray. Detector efficiency and resolution therefore pull in different directions when the bias or geometry is changed.

## Fully worked example

A synthetic HPGe detector has an active diameter of 5.0 cm and a depletion depth of 2.0 cm. Its volume is $\pi(2.5)^2(2.0)=39.3$ cm$^3$. At 1332 keV, the photopeak efficiency depends on the probability of full-energy absorption, not simply on the geometric solid angle. Suppose a calibrated point source gives 68,750 net peak counts in 300 s from a 37 kBq $^{60}$Co source with $P_\gamma=0.999$. The absolute peak efficiency is

$$\varepsilon=\frac{68{,}750}{37{,}000\times0.999\times300}=6.20\times10^{-3}.$$

A 1.62 keV intrinsic FWHM at 1332 keV is 0.122% resolution; the observed 2.1 keV linewidth is 0.158%. The additional broadening is consistent with electronic noise and charge trapping, not with a worse Fano factor alone. If the detector is cooled insufficiently, leakage current rises, the noise term grows and the peak broadens; if the bias is too low, the depletion region does not cover the full volume and the efficiency falls.

## Regimes and model breakdown

The Fano formula assumes full charge collection and negligible trapping. It fails for damaged detectors, for low electric fields where ballistic deficit is significant, and for very high rates where pile-up and space charge distort the field. Silicon is excellent for low-energy X-rays and charged particles but has low stopping power for MeV gammas; CZT offers room-temperature operation but hole trapping and polarization make large-volume uniformity difficult. The practice items `fano-fwhm-hpge-1332`, `hpege-resolution-sigma` and `semiconductor-select` exercise the resolution and selection algebra. Real detector calibration, bias setting, cryogen handling and radiation-damage assessment remain outside this synthetic course.

A useful diagnostic is to compare the measured FWHM at two energies: statistical broadening scales approximately as $\sqrt{E}$ for a fixed Fano factor and pair energy, while electronic noise is often nearly energy independent. Deviations from that pattern point to trapping, microphonic noise or an incomplete charge-collection layer.
