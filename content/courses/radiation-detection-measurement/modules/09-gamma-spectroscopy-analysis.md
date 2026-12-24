# Gamma Spectroscopy: Photopeak Fitting, FWHM, Efficiency, Escape & Coincidence Summing

## Anatomy of a gamma spectrum

A gamma spectrum contains photopeaks, Compton continuum, backscatter peaks, escape peaks, X-ray peaks and sometimes annihilation peaks. A photopeak occurs when a gamma ray deposits its full energy in the detector, including any secondary radiation that is subsequently captured. The centroid of the peak identifies the gamma energy; the area determines the emission rate; the width determines the resolution. In a sodium iodide spectrum, peaks sit on a substantial Compton continuum; in HPGe, peaks are narrow and the continuum is lower relative to the peaks.

Photopeak fitting typically uses a Gaussian plus a local background model. The centroid $\mu$, standard deviation $\sigma$ and area $A_p$ are fitted. The full width at half maximum is $\mathrm{FWHM} = 2.3548\,\sigma$, and the energy resolution is $R = \mathrm{FWHM}/E$. For a symmetric Gaussian, reporting $\sigma$ and FWHM is equivalent. Real peaks may be asymmetric because of incomplete charge collection, summing or detector non-uniformity; a simple Gaussian then biases the centroid and area. In synthetic exercises, a Gaussian model is adequate when the data are generated with one.

## Efficiency calibration

The full-energy-peak efficiency $\varepsilon(E)$ is calibrated with sources of known activity and emission probability, measured in a fixed geometry. For a source with activity $A$, emission probability $P_\gamma$, live time $t$ and net peak area $N_p$,

$$N_p = A \, P_\gamma \, \varepsilon(E) \, t, \qquad \varepsilon(E) = \frac{N_p}{A P_\gamma t}.$$

Because $\varepsilon$ depends on energy, distance, detector type and sample geometry, a calibration curve must span the energies of interest. A log-log interpolation $\ln \varepsilon = c_0 + c_1 \ln E + c_2 (\ln E)^2$ is common. Extrapolating a calibration far outside its energy range introduces large uncertainty, and using a calibration from a different geometry is a frequent systematic error.

## Escape peaks and summing

At high gamma energies, pair production in the detector can create positrons that annihilate, producing two 511 keV photons. If one escapes, the recorded energy is $E - 511$ keV; if both escape, $E - 1022$ keV. These single-escape and double-escape peaks are useful features but can be mistaken for full-energy peaks if the spectrum is not understood. Escape peaks are strongest in small or low-$Z$ detectors and at energies above the pair-production threshold.

True-coincidence summing occurs when two or more gammas from a cascade are emitted within the detector's resolving time and both deposit energy. The recorded event then appears at the sum energy, removing counts from the individual photopeaks. Random summing is similar but involves unrelated events; it increases with rate and shaping time. Coincidence summing is most severe when the source is close to the detector and when the decay scheme has high cascade multiplicity. Corrections require measured coincidence-summing factors or Monte Carlo models; a first-order bound uses the total efficiency and the gamma multiplicity.

## Area uncertainty and reporting

The statistical uncertainty in a peak area is approximately $\sqrt{N_p + 2N_b}$ when the background under a peak is estimated by averaging side channels, where $N_b$ is the background counts under the peak region (factor 2 accounts for the background estimate). Fitting uncertainties add a systematic component. Peak area should be corrected for dead time/live time, decay during counting, attenuation in source and holder, and coincidence summing where relevant. The limit of detection for a peak depends on background, efficiency and the Currie formalism. In this course the spectra and peak areas are synthetic; no real isotope identification or radiological release decision should be made from them.

## Derivation: peak area to activity

For a Gaussian peak with height $h$, centroid $c_0$ and standard deviation $\sigma_c$, the area is $A_p=\sqrt{2\pi}h\sigma_c$. In energy units the same area is $\sqrt{2\pi}h\sigma_E$, but MCA software usually reports the area after fitting the continuum. The activity follows from

$$A=\frac{N_p}{P_\gamma\varepsilon(E)t_{\mathrm{live}}},$$

where $N_p$ is the net peak area and $t_{\mathrm{live}}$ is the live time. This expression assumes the peak area has already been corrected for dead time through live time, for background through the continuum model, and for coincidence summing if the source is close. If the peak sits on a large continuum, the background subtraction contributes additional variance; fitting the continuum jointly with the peak is preferable to subtracting a scalar background after the fit.

For a single escape peak, the expected energy is $E-511$ keV; for a double escape, $E-1022$ keV. The intensity ratio of escape to full-energy peaks depends on detector size, geometry and pair-production probability. A small detector may show strong escape peaks while a large detector absorbs the annihilation photons and suppresses them. Therefore an escape interpretation requires the parent line, the detector response and a consistent energy difference, not just a peak at a convenient energy.

## Fully worked example

A synthetic $^{60}$Co source has activity 37 kBq and emits the 1332 keV line with $P_\gamma=0.999$. A 300 s live-time measurement with absolute peak efficiency $6.20\times10^{-4}$ gives

$$N_p=37{,}000\times0.999\times6.20\times10^{-4}\times300=6{,}875\ \mathrm{counts}.$$

If true-coincidence summing removes 12% of the 1332 keV events, the observed area is $6{,}050$ counts. Dividing by $(1-0.12)$ recovers $6{,}875$ only if the summing factor is known for this geometry. A second line at 1173 keV has its own efficiency and summing factor; using one line's efficiency for the other introduces an energy-dependent bias. A peak at 821 keV in a spectrum with a 1332 keV parent is consistent with a single-escape interpretation, but the same energy could arise from another nuclide; the identification must use all lines and the decay scheme.

The area uncertainty from counting statistics is approximately $\sqrt{N_p+2N_b}$. If $N_p=6050$ and the continuum under the peak is $N_b=1200$, the standard uncertainty is $\sqrt{6050+2400}=92$ counts, or 1.5%. Adding a 3% efficiency uncertainty gives a combined activity uncertainty of about 3.4%, dominated by calibration rather than counting.

## Regimes and model breakdown

Gaussian fitting is adequate for isolated peaks with stable gain and modest count rates. It fails for asymmetric peaks, unresolved doublets, strong summing, or spectra with rate-dependent gain shifts. Efficiency curves interpolated far from calibration points, or transferred between geometries, are a major systematic error. At high count rates, pile-up creates sum peaks and distorts the continuum even after live-time correction. In this synthetic package, every peak and efficiency is invented for teaching; no isotope identification or release decision should be inferred. The practice items `photopeak-efficiency-cobalt`, `coincidence-summing-corrected` and `escape-peak-identification` exercise the links.
