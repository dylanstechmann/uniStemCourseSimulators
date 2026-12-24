# Radiation Quantities, Source Spectra & Detector Taxonomy

## Learning aims

This reading establishes the measurement vocabulary used throughout the course: activity, emission probability, fluence rate, count rate, pulse height and efficiency. Every later calculation starts from a chain in which a source emits radiation, the radiation reaches an active volume, and the detector converts deposited energy into an electrical or optical signal. Confusing the links in that chain is the most common source of order-of-magnitude errors in counting laboratories.

## Source quantities

Activity $A$ is the expected number of nuclear transformations per unit time, measured in becquerels (1 Bq = 1 s$^{-1}$). A source of activity $A$ emitting $P_\gamma$ photons of a given energy per transformation produces an emission rate $A P_\gamma$. For a radionuclide with half-life $T_{1/2}$, decay is exponential:

$$A(t) = A_0 \exp(-\lambda t), \qquad \lambda = \frac{\ln 2}{T_{1/2}}.$$

The emitted radiation field is described by fluence $\Phi$ (particles per unit area) or fluence rate $\phi$ (particles per unit area per second, cm$^{-2}$ s$^{-1}$). For an isotropic point source at distance $d$, the uncollided fluence rate is approximately $A P_\gamma / (4\pi d^2)$. Attenuation, scattering and finite geometry modify that idealization, which is why detector efficiency must be measured rather than assumed.

A detector does not count transformations. It records events in which radiation deposits energy in the active volume. If the detector registers $C$ counts in a measurement time $t$, the measured count rate is $m = C/t$. The intrinsic full-energy-peak efficiency $\varepsilon_{\mathrm{int}}$ is the probability that a gamma ray incident on the detector produces a count in the full-energy peak. The geometric fraction $\Omega/4\pi$ describes the fraction of emitted photons that intersect the detector. The absolute peak efficiency is the product

$$\varepsilon_{\mathrm{abs}} = \varepsilon_{\mathrm{int}} \, \frac{\Omega}{4\pi} \, T_{\mathrm{window}} \, T_{\mathrm{dead}},$$

where window and dead-time transmission factors are one in an ideal measurement and less than one in practice.

## Detector taxonomy

Radiation detection families differ primarily in how they convert deposited energy. Gas-filled detectors collect charge from electron-ion pairs created along a particle track; their output depends on gas gain and operating voltage. Scintillation detectors convert energy to optical photons and then to photoelectrons, offering fast timing and high stopping power for gamma rays. Semiconductor detectors create electron-hole pairs with low average energy per pair, yielding excellent energy resolution. Neutron detectors rely on conversion reactions such as $^3$He(n,p)T or $^{10}$B(n,$\alpha$)$^7$Li, often embedded in a moderator.

Alpha particles have short ranges and require thin windows or internal/surface geometry. Beta particles need low-Z windows and are sensitive to backscatter and self-absorption. Gamma and X-rays require high-Z or high-density stopping media. Neutrons are electrically neutral and therefore need a conversion nucleus. These physical differences motivate the detector-selection tables used later in the course.

## Efficiency and its perils

Three efficiencies must be kept separate. Total efficiency counts any interaction that produces a signal. Peak efficiency counts only events whose full energy is captured in the photopeak. Geometric efficiency depends on source-detector distance and collimation. A detector can have high total efficiency and low peak efficiency; a thin NaI counter and a large plastic scintillator both detect gamma rays, but only the former resolves photopeaks useful for nuclide identification. Always state which efficiency is being used and how it was calibrated.

## Model limitations

The exponential source law assumes a single radionuclide and negligible detector dead time or background. Real chains include progeny ingrowth and equilibrium states. The point-source fluence formula fails for extended sources or strong attenuation. Detector efficiency is energy dependent and must be interpolated from calibration sources rather than treated as constant. Finally, all examples in this package are synthetic: they exercise the algebra and the diagnostic reasoning, not operational radiation protection or source handling.

## Derivation: from transformations to recorded counts

A reproducible count-rate calculation can be built as a product of conditional probabilities. Start with the number of transformations in a short interval, $dN=A(t)\,dt$. The expected number of photons of the chosen line emitted in that interval is $A(t)P_\gamma\,dt$. The probability that such a photon intersects the active volume is the geometric fraction $g=\Omega/4\pi$. Once inside, the probability that it deposits its full energy is the intrinsic peak efficiency $\varepsilon_{\mathrm{int}}(E)$, and the probability that the electronics records the pulse in the chosen peak region is the window/processing factor $w$. For a thin source and negligible attenuation, the differential count rate in the photopeak is therefore

$$dm_{\mathrm{peak}}=A(t)P_\gamma g \varepsilon_{\mathrm{int}}(E) w\,dt.$$

Integrating over the counting interval and multiplying by live-time fraction gives the expected peak counts. The absolute peak efficiency quoted in laboratory work is the product $\varepsilon_{\mathrm{abs}}=g\varepsilon_{\mathrm{int}}w$ in the same geometry. This decomposition explains why an efficiency measured with a point source at 25 cm cannot be inserted into a calculation for a 5 cm extended sample: the geometric factor and the attenuation factor both change.

For a decaying source counted for a time comparable with its half-life, the integral is not $A_0 t$. With $A(t)=A_0e^{-\lambda t}$,

$$N_{\mathrm{peak}}=\varepsilon_{\mathrm{abs}}P_\gamma\frac{A_0}{\lambda}\left(1-e^{-\lambda t_c}\right)e^{-\lambda t_d},$$

where $t_d$ is a delay before counting. In the limit $\lambda t_c\ll1$ this reduces to $N_{\mathrm{peak}}\approx\varepsilon_{\mathrm{abs}}P_\gamma A_0t_c$. The correction factor $1-e^{-\lambda t_c}$ is the decay-during-counting factor; applying it after the count is equivalent to integrating the time-dependent rate.

## Fully worked example

A synthetic $^{137}$Cs check source has $A_0=1.85$ MBq at the start of a measurement, $P_\gamma=0.851$ for the 662 keV line, intrinsic peak efficiency $0.032$, geometric fraction $0.18$ and window factor $0.97$. The half-life is 30.0 years, so decay during a 600 s count is negligible. The expected photopeak count rate is

$$m=1.85\times10^6\times0.851\times0.032\times0.18\times0.97=8.80\times10^3\ \mathrm{cps}.$$

In 600 s the expected peak counts are $5.28\times10^6$. If the measured peak area is $4.90\times10^6$, the implied absolute efficiency is $4.90\times10^6/(1.85\times10^6\times0.851\times600)=0.00519$, which is about 7% below the product above because the synthetic example intentionally includes an unmodeled attenuation factor of about 0.93 in the sample holder. That discrepancy is the point of the exercise: the product formula is a bookkeeping model, and a measured efficiency captures geometry, attenuation and processing in one number only for that exact configuration.

## Regimes and model breakdown

The point-source, thin-sample model is appropriate when the source is small compared with the detector distance, attenuation in the source and holder is negligible, and count rates are low enough that dead time and pile-up are unimportant. It breaks down for extended sources, strongly self-absorbing samples, close geometries with true-coincidence summing, high count rates, and nuclides with complex decay schemes. In those regimes, use a calibrated efficiency for the actual geometry, correct for attenuation and summing, and propagate the calibration uncertainty. The practice items `decay-activity-12y`, `solid-angle-fraction` and `intrinsic-peak-efficiency` exercise the three links separately; the virtual lab later combines them.
