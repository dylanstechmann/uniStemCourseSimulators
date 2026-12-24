# Shielding, Detection & Source-Term Screening

A nuclear integration study usually has a detector on one side of a shield and a source on the other. The detector does not see the source activity directly. It sees a count rate shaped by geometry, attenuation, scattering, efficiency, and counting statistics. The shield does not reduce a source term to zero. It changes the energy and angular distribution that reaches the detector. This reading develops a multilayer transmission screen, a detection-limit screen, and a source-term proxy, and it states what none of them can establish.

## Multilayer transmission

For a narrow-beam photon through a single slab, the uncollided transmission is $e^{-\mu x}$, where $\mu$ is the linear attenuation coefficient and $x$ is the thickness. A buildup factor $B$ accounts for scattered photons that reach the detector:

$$T_1=B_1e^{-\mu_1x_1}.$$

For two slabs in series, the simple screening model multiplies the layer transmissions:

$$T=T_1T_2=B_1B_2e^{-(\mu_1x_1+\mu_2x_2)}.$$

The multiplication is exact only for the idealized model in which each layer's buildup factor is defined for the spectrum entering that layer. In a real shield, the spectrum changes from layer to layer, and a single buildup factor per material is not generally transferable. The capstone uses the product form because it is transparent and because the exercise is about uncertainty and identifiability, not about a shield-design code.

If a layer has zero thickness, its transmission is one. If a coefficient is zero, that layer is transparent and contributes no optical depth. Both limits should be tested. A negative thickness or a negative attenuation coefficient is invalid. A buildup factor less than one is not physical for the usual definitions. If the total optical depth is zero, the only bounded transmission is the uncollided value, so a buildup factor other than one is rejected rather than allowed to create a transmitted rate above the incident rate.

## Count rate and activity

A detector with full-energy-peak efficiency $\varepsilon$ and a gamma emission probability $P_\gamma$ observes a net peak count rate

$$r=\varepsilon P_\gamma A T,$$

where $A$ is the source activity and $T$ is the transmission from source to detector. This equation is a chain, and each factor is uncertain. Inverting it gives an inferred activity,

$$A=\frac{r}{\varepsilon P_\gamma T}.$$

The inversion is algebraically simple but epistemically dangerous. A single count rate constrains only the product $\varepsilon P_\gamma A T$. If efficiency, emission probability, and transmission are not independently known, the activity is not identifiable. A second measurement, such as a different shield thickness or a calibrated source, is needed to separate the factors.

## Detection limits

For a paired blank and gross count, the Currie detection limit can be written with a variance $V=\mu_b(1+t_g/t_b)$, where $\mu_b$ is the blank expectation scaled to the gross counting time. Then

$$L_c=1.645\sqrt{V},\qquad L_d=2.71+3.29\sqrt{V}.$$

The minimum detectable activity is

$$\mathrm{MDA}=\frac{L_d}{t_g\varepsilon P_\gamma T}.$$

The factor $T$ is sometimes omitted when the efficiency is defined at the detector and the source is calibrated in the same geometry. In an integration study, the geometry must be stated. If the activity is below the MDA, the result is an upper bound, not a detection. A positive net count is not sufficient evidence of a source.

## Source-term screening

A source term is a release rate or inventory available for transport. A full source-term analysis includes inventory, chemical form, release fraction, transport, deposition, and dose. The capstone uses a deliberately narrow proxy:

$$\dot S=A T f_{\text{release}},$$

where $f_{\text{release}}$ is an arbitrary declared fraction. The proxy has units of activity per time if $A$ is activity and the release fraction is per time, or activity if the fraction is dimensionless and the result is an inventory available for release. The memo must state which convention is used. The exercise does not convert the proxy to dose, because that would require dosimetric and exposure models outside the boundary.

The source-term proxy is useful for comparing candidates and for showing how a shield change propagates to a release metric. It is not useful for compliance. A candidate with a smaller proxy is not automatically safer; the result depends on the assumed release fraction, the chemical form, and the transport pathway, none of which the proxy resolves.

## Identifiability

Consider two measurements: a count rate and a transmission at one thickness. The count rate gives one equation in $A$, $\varepsilon$, and $T$. The transmission gives one equation in $\mu$ and $B$. Even if $T$ is known, $A$ and $\varepsilon$ remain degenerate. Even if $A$ is known, $\mu$ and $B$ remain degenerate at a single thickness. The capstone asks students to demonstrate this degeneracy rather than to pretend that a nonlinear fit can solve it.

Orthogonal probes break degeneracy. A second thickness separates $\mu$ from $B$ if the buildup model is correct. A calibrated source separates $A$ from $\varepsilon$. A live-time sweep separates dead time from source strength. An independent energy measurement separates isotopes. The memo should name the probe and state the expected separation relative to its uncertainty.

## Derivation

Start with the narrow-beam attenuation law $dI/I=-\mu dx$. Integrate over one layer to obtain $I/I_0=e^{-\mu x}$. Multiply by a buildup factor $B$ to account for scattered radiation that reaches the detector. For two layers, apply the first layer to the incident intensity, then apply the second layer to the intensity leaving the first. The product follows. The derivation assumes that each layer is homogeneous and that the buildup factor is defined for the spectrum at that layer.

For the count-rate chain, start with the activity $A$, multiply by the emission probability per decay, the fractional solid angle or geometric efficiency, the intrinsic peak efficiency, and the transmission. The result is counts per second in the full-energy peak. Inverting the chain gives the activity. The inversion is only as good as the independence of the factors.

For the Currie limit, start with the null distribution of the net counts. The decision limit is the net count above which the false-positive probability is 5%. The detection limit adds a 5% false-negative allowance. The coefficients 1.645, 2.71, and 3.29 come from the normal approximation and the paired blank variance. The derivation is statistical, not radiological.

## Fully worked example

A synthetic source has a net peak rate of 1.5 cps, efficiency 0.25, and emission probability 0.85. With a two-layer shield of 5 cm at $\mu_1=0.20$ cm⁻¹, $B_1=1.05$, and 2 cm at $\mu_2=0.25$ cm⁻¹, $B_2=1.02$, the transmission is

$$T=1.05e^{-1.0}\times1.02e^{-0.5}=0.2390.$$

The inferred activity is

$$A=\frac{1.5}{0.25\times0.85\times0.2390}=29.54\ \text{Bq}.$$

If the transmission is omitted, the inferred activity is 7.06 Bq. The difference is a factor of about 4.18, showing that transmission must be carried explicitly in the inversion. For a blank of 600 counts in 600 s and a gross time of 600 s, $V=1200$, $L_d=116.68$ counts, and the MDA at the detector is $116.68/(600\times0.25\times0.85)=0.915$ Bq before the transmission factor. Including transmission raises the MDA by $1/T$, to about 3.83 Bq. That is the correct direction: a shield that reduces the signal also makes a smaller activity harder to detect.

The source-term proxy with $f_{\text{release}}=10^{-4}$ per second is $29.54\times0.2390\times10^{-4}=7.06\times10^{-4}$ Bq/s under the stated convention. The number is illustrative. It is not a dose rate, a release authorization, or a compliance result.

## Limits and review questions

The transmission model is narrow-beam plus a declared buildup factor. It does not resolve spectrometry, scattering angles, or secondary radiation. The detection model assumes Poisson counting and a well-known blank. The source-term proxy is a bookkeeping device. None of these supports a radiation-safety program, a license condition, or a waste classification.

A reviewer should ask whether efficiency and transmission are independently calibrated, whether the MDA includes the same geometry as the activity inference, whether the buildup factor is valid for the spectrum, and whether the source-term proxy has a declared unit convention. If the answer to any of these is no, the conclusion is a model-consistent screening statement, not an operational determination.

## References

Link-only references and comparators; no source prose, figures, problems or data are imported:

- `nsic-nist-xcom` — NIST XCOM: Photon Cross Sections Database, National Institute of Standards and Technology. https://www.nist.gov/pml/xcom-photon-cross-sections-database
- `nsic-doe-nuclear-physics-v1` — DOE Fundamentals Handbook — Nuclear Physics and Reactor Theory, Volume 1, U.S. Department of Energy. https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1019-93_VOL1.pdf
- `nsic-iaea-nuclear-energy` — IAEA — What is Nuclear Energy? The Fundamentals of Nuclear Power, International Atomic Energy Agency. https://www.iaea.org/newscenter/news/what-is-nuclear-energy-the-fundamentals-of-nuclear-power
