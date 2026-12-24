# Scintillation Detectors: PMT/SiPM, Light Yield, Gain & Resolution

## Scintillation physics

In a scintillator, ionizing radiation promotes electrons to excited states; de-excitation produces optical photons, often in the near-ultraviolet to blue range. Inorganic crystals such as NaI(Tl), CsI(Na) and BGO have high density and high effective $Z$, making them efficient gamma-ray absorbers. Organic scintillators (plastic, liquid) are hydrogen-rich and fast, suitable for neutron detection and timing, but have lower effective $Z$ and lower photopeak efficiency for gamma rays.

The number of scintillation photons produced is approximately $N_{\mathrm{ph}} = E \cdot Y$, where $Y$ is the light yield in photons per MeV. A NaI(Tl) crystal has a light yield near 38,000 photons/MeV at room temperature; plastic scintillators are typically around 10,000 photons/MeV. Scintillation is not perfectly linear with deposited energy, especially at low energies and near the iodine K-edge, and this non-proportionality broadens the photopeak.

## Light collection and photodetectors

Only a fraction of photons reach the photodetector. The collection efficiency depends on crystal wrapping, optical coupling, photocathode coverage and internal reflections. The photodetector converts a photon to a photoelectron with quantum efficiency $QE$. For a bialkali photocathode, $QE$ is about 20–25% at 420 nm. The mean number of detected photoelectrons is

$$N_{\mathrm{pe}} = E \, Y \, (f_{\mathrm{col}} \, QE),$$

where $f_{\mathrm{col}}$ is the collection efficiency. For a 662 keV gamma in NaI(Tl) with combined factor 0.22, $N_{\mathrm{pe}} \approx 5.5 \times 10^3$. The statistical contribution to energy resolution is

$$\frac{\sigma_E}{E} \approx \frac{\sqrt{N_{\mathrm{pe}}}}{N_{\mathrm{pe}}} = \frac{1}{\sqrt{N_{\mathrm{pe}}}},$$

and the full width at half maximum is $R_{\mathrm{FWHM}} = 2.355/\sqrt{N_{\mathrm{pe}}}$. For the example above this is 3.2%, while observed NaI(Tl) resolution at 662 keV is about 7%; the excess comes from photoelectron multiplication noise, crystal non-proportionality, optical losses and electronic noise.

## Photomultiplier tubes

A PMT accelerates photoelectrons through a chain of dynodes, each releasing secondary electrons. The gain after $n$ dynode stages with secondary emission ratio $\delta$ is $G = \delta^n$. With $\delta \approx 5$ and $n = 10$, $G \approx 10^7$. Gain drifts with temperature and high voltage; it is stabilized by feedback or by using the Compton edge or a reference LED. PMTs have low dark noise when cooled and large area, but they are bulky, fragile, sensitive to magnetic fields and require high-voltage supplies. Dynode statistical noise contributes an excess variance factor $\approx \delta/(\delta - 1)$ to the resolution.

## Silicon photomultipliers and trade-offs

SiPMs are arrays of Geiger-mode avalanche photodiodes operating below breakdown voltage. They are compact, insensitive to magnetic fields and operate at low bias, which makes them attractive for compact or field instruments. However, they exhibit dark count rates, optical crosstalk, afterpulsing and saturation when the number of incident photons approaches the microcell count. Temperature control or gain stabilization is important. For high-resolution gamma spectroscopy, NaI(Tl)+PMT remains a robust choice; for fast timing or compact neutron detectors, plastic+SiPM may be preferable. Detector selection is therefore a multi-objective trade-off among efficiency, resolution, rate capability, portability and stability, not a single figure of merit.

## Derivation: from photons to resolution

The mean number of photoelectrons is $N_{\mathrm{pe}}=E Y \eta$, where $\eta$ combines collection efficiency and quantum efficiency. If each photoelectron is amplified independently with mean gain $G$ and variance $\sigma_G^2$, the variance of the anode charge is approximately $N_{\mathrm{pe}}(\sigma_G^2+G^2)$ rather than $N_{\mathrm{pe}}G^2$. Dividing by the mean squared gives the excess noise factor

$$F_{\mathrm{ex}}=\frac{\sigma_Q^2}{\bar Q^2}=1+\frac{\sigma_G^2}{G^2}.$$

For a PMT dynode chain with secondary-emission ratio $\delta$, $F_{\mathrm{ex}}\approx\delta/(\delta-1)$, which is close to one for $\delta\approx5$ but grows for low-gain dynodes. The relative variance of the pulse height is then

$$\left(\frac{\sigma_E}{E}\right)^2\approx\frac{F_{\mathrm{ex}}}{N_{\mathrm{pe}}}+\left(\frac{\sigma_{\mathrm{int}}}{E}\right)^2+\left(\frac{\sigma_{\mathrm{noise}}}{E}\right)^2,$$

where the second term represents intrinsic non-proportionality and the third electronic noise and baseline fluctuations. The FWHM resolution is $2.355$ times the relative standard deviation. This expression explains why increasing light yield helps only until other terms dominate, and why a high-light-yield crystal can still have a resolution floor set by non-proportionality.

## Fully worked example

A synthetic NaI(Tl) crystal has $Y=38{,}000$ photons/MeV, collection efficiency 0.45 and photocathode quantum efficiency 0.22, so $\eta=0.099$. For a 662 keV gamma, $N_{\mathrm{ph}}=0.662\times38{,}000=25{,}156$ and $N_{\mathrm{pe}}=25{,}156\times0.099=2{,}490$. The Poisson-limited relative standard deviation is $1/\sqrt{2{,}490}=0.0200$, or 2.0%, and the corresponding FWHM is $2.355(0.0200)=0.0472$, or 4.7%. If the measured FWHM is 7.0%, the excess FWHM is $\sqrt{0.070^2-0.047^2}=0.052$, or 5.2%, from non-proportionality, optical losses and electronics. A PMT with ten dynodes and $\delta=5$ has gain $5^{10}=9.77\times10^6$; a 1% gain drift shifts the peak by 1%, which is why gain stabilization matters for long counts.

## Regimes and model breakdown

The statistical model assumes independent photoelectrons and negligible dark counts. It fails at very low light levels, where the discrete photoelectron spectrum is visible, and at very high rates, where PMT afterpulsing and base-circuit nonlinearity matter. SiPMs add correlated noise from crosstalk and afterpulsing, and their finite microcell count produces saturation when many photons arrive in one pixel. Inorganic crystals may have hygroscopic surfaces, temperature-dependent light yield and afterglow. Organic scintillators have fast decay and good timing but low photopeak efficiency. The practice items `nai-photoelectrons-662`, `pmt-dynode-gain`, `scint-fwhm-statistical` and `scint-resolution-excess` test the algebra; the module 13 lab provides no scintillation data, so the discussion remains conceptual and synthetic.

## Timing and selection consequences

Scintillation detectors are often chosen for timing rather than energy resolution. The decay time of the scintillator, the transit-time spread of the photodetector and the shaping electronics set the coincidence window. A fast plastic scintillator can resolve nanosecond-scale coincidences but produces a broad Compton continuum and weak photopeaks; an inorganic crystal gives a much better photopeak but has a longer decay and greater afterglow. In a compact instrument, a SiPM may replace a PMT because it tolerates magnetic fields and low bias, but its dark-count rate and crosstalk must be included in the noise budget. The correct selection is therefore driven by the measurement requirement: peak identification, timing, portability, rate capability or cost. A single resolution number cannot capture those trade-offs.

A practical rule is to state the resolution at a specified energy and count rate, because both photoelectron statistics and gain drift depend on the operating point. Quoting a single best-case FWHM without the energy, shaping time and rate is not enough to compare detectors.
