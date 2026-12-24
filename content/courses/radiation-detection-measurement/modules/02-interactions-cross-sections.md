# Photon, Charged-Particle & Neutron Interactions via Cross Sections

## Why interactions come first

A detector can only measure radiation through interactions that transfer energy to matter. The cross section $\sigma$ is the effective target area for a process; for a medium with number density $n$ of target nuclei, the macroscopic cross section is $\Sigma = n\sigma$ with units of inverse length. For a narrow beam, the uncollided intensity after thickness $x$ is

$$I(x) = I_0 \exp(-\mu x),$$

where $\mu$ is the linear attenuation coefficient. For photons it is conventional to tabulate the mass attenuation coefficient $\mu/\rho$, so $\mu = (\mu/\rho)\rho$. The mean free path is $1/\mu$ and the half-value layer is $\ln 2 / \mu$.

## Photon mechanisms

For photons in the 10 keV to 10 MeV range, three mechanisms dominate. Photoelectric absorption scales strongly with atomic number and falls with energy; it dominates at low energy and high $Z$. Compton scattering is the main interaction in low-$Z$ material at intermediate energies and produces a continuous recoil-electron spectrum with a Compton edge. Pair production requires a threshold of 1.022 MeV and grows with energy and $Z$. The relative importance of the three processes is why lead, concrete and water are not interchangeable shields and why photopeak efficiency depends on detector material.

Narrow-beam exponential attenuation ignores photons scattered into the detector. A broad-beam transmission is often written $T = B(\mu x) \exp(-\mu x)$, where the buildup factor $B \ge 1$ accounts for scattered radiation and depends on energy, material, thickness and geometry. When $B$ is not independently measured, $\mu$ and $B$ are partially confounded: many pairs can reproduce one transmission measurement, a degeneracy analyzed in the capstone case.

## Charged particles

Charged particles lose energy continuously through electromagnetic interactions. The stopping power $-dE/dx$ rises near the end of range, producing a Bragg peak for heavy ions and an asymmetric energy-loss distribution for electrons. The average energy needed to create an electron-ion pair, $W$, is approximately 30 eV in gases and 26 eV in argon. In scintillators the analogous quantity is the light yield per MeV; in semiconductors it is the electron-hole pair energy, about 2.96 eV in germanium at 77 K. These conversion constants set the statistical limit on energy resolution.

Beta particles additionally suffer backscattering, self-absorption and bremsstrahlung, all of which distort spectra. Thin sources, low-$Z$ holders and matched calibration standards are required to reduce bias.

## Neutrons

Because neutrons carry no charge, they do not interact electromagnetically. Slow neutrons are detected through exoergic capture or stripping reactions: $^3$He(n,p)T with $Q = 0.764$ MeV, $^{10}$B(n,$\alpha$)$^7$Li with $Q = 2.79$ MeV, and $^6$Li(n,$\alpha$)$^3$H with $Q = 4.78$ MeV. The reaction energy is shared between products by momentum conservation, with the lighter product receiving the larger share. Fast neutrons are first moderated by elastic scattering on hydrogen-rich material, then captured. Moderation length, wall effects and gamma sensitivity determine the design of a neutron counter.

## Cross-section data and scope

Evaluated libraries and databases such as NIST XCOM and NuDat3 provide reference cross sections and decay data. In this course, all numbers used in practice items and labs are synthetic or simplified teaching values. Real detector design requires temperature-, geometry- and material-specific data, uncertainty analysis, and qualified radiation-protection review that this formative package does not provide.

## Derivation: cross section to attenuation

Consider a beam of $I(x)$ particles per second crossing a slab of thickness $dx$ and area $S$. The number of target nuclei per unit volume is $n=\rho N_A/A_{\mathrm{molar}}$, so the slab contains $nS\,dx$ targets. If each target presents an effective area $\sigma$ to the beam, the probability of interaction per incident particle is $n\sigma\,dx$ for a thin slab. The change in beam intensity is

$$dI=-I\,n\sigma\,dx=-\mu I\,dx,$$

which integrates to $I(x)=I_0e^{-\mu x}$ with $\mu=n\sigma$. For a mixture, $\mu=\sum_i n_i\sigma_i$. For photons, tabulated mass attenuation coefficients $\mu/\rho$ absorb the density dependence, so $\mu=\rho(\mu/\rho)$. The same algebra applies to neutrons with $\Sigma=n\sigma$, but neutron cross sections are strongly energy dependent and a single-group $\Sigma$ may be inadequate for a broad spectrum.

The total cross section is the sum of partial cross sections for photoelectric absorption, Compton scattering, pair production and, for neutrons, elastic and inelastic scattering and capture. A detector's photopeak efficiency responds mainly to the partial cross sections that deposit the full gamma energy, whereas the total attenuation coefficient includes scattering events that may leave only part of the energy. This distinction prevents a common error: using a large total attenuation coefficient to predict photopeak efficiency.

## Fully worked example

A synthetic narrow beam of 662 keV photons has $I_0=2.5\times10^4$ s$^{-1}$ and passes through 6.0 cm of material with $\mu/\rho=0.087$ cm$^2$ g$^{-1}$ and $\rho=2.70$ g cm$^{-3}$. The linear coefficient is $\mu=0.087\times2.70=0.2349$ cm$^{-1}$, so the mean free path is 4.26 cm and the half-value layer is 2.95 cm. The narrow-beam transmission is

$$T=e^{-0.2349\times6.0}=e^{-1.409}=0.244.$$

The transmitted uncollided rate is $0.244\times2.5\times10^4=6.11\times10^3$ s$^{-1}$. A measured broad-beam transmission of 0.330 implies a buildup factor $B=0.330/0.244=1.35$. If a second thickness gives a different apparent $B$, the pair $(\mu,B)$ cannot be identified from transmission alone; the data constrain only the product $B e^{-\mu x}$. This is the degeneracy used in the module 17 case.

For a charged particle, the thin-slab attenuation language is less useful because energy loss is continuous and the particle slows until it stops. The range is obtained by integrating $dE/dx$, and the energy-deposition profile is not exponential. The same cross-section concept still applies to discrete nuclear reactions, but the detector signal is usually a pulse-height spectrum rather than a surviving beam.

## Regimes and model breakdown

The exponential law assumes a narrow beam, a homogeneous absorber, a single photon energy and no in-scattering. It fails for broad beams, thick shields with multiple scattering, heterogeneous materials, and energies near absorption edges where $\mu$ changes rapidly. Buildup factors are geometry- and spectrum-dependent, not material constants. For neutrons, moderation changes the energy spectrum as the beam penetrates, so a one-group removal cross section is an approximation. The practice items `photon-transmission-*` and `reaction-proton-partition` test the algebra; the capstone requires stating that a single transmission cannot separate attenuation from buildup.
