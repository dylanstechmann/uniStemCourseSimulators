# Neutron Detection: He-3, BF3, Li-6, Moderators & Activation Foils

## Why neutrons need conversion

Neutrons are electrically neutral and do not produce direct ionization. Detection therefore relies on a nuclear reaction whose charged products deposit energy in the detector. The most common thermal-neutron reactions are

$$^3\mathrm{He} + n \to p + T + 0.764\ \mathrm{MeV},$$

$$^{10}\mathrm{B} + n \to \alpha + ^7\mathrm{Li} + 2.79\ \mathrm{MeV}\ (\text{ground state}),$$

$$^6\mathrm{Li} + n \to \alpha + T + 4.78\ \mathrm{MeV}.$$

The $Q$ value is shared between the products as kinetic energy, with the lighter product receiving the larger share by momentum conservation. In $^3$He, the proton receives about 573 keV and the triton about 191 keV. In $^{10}$B, the alpha receives about 1.78 MeV and the lithium about 1.01 MeV. These charged products have short ranges and deposit their energy in the gas or solid, producing a large pulse that can be separated from gamma-induced compton electrons by pulse height.

## Detector configurations

$^3$He proportional counters are widely used for thermal and epithermal neutrons because of their high thermal capture cross section (about 5330 barns) and low gamma sensitivity. The gas is usually pressurized to increase efficiency; the wall effect reduces the measured pulse height for events near the wall and creates a low-energy tail. BF$_3$ counters use boron trifluoride gas, are less expensive but more toxic and have lower maximum gain; the $^{10}$B reaction has a 2.31 MeV excited-state branch that produces a lower-energy alpha.

$^6$Li-loaded scintillators, such as LiI(Eu) or lithium glass, offer fast timing and high efficiency in compact geometries. They are also sensitive to gamma rays, so pulse-shape or pulse-height discrimination is needed. Plastic scintillators loaded with $^{10}$B or $^6$Li are used for fast neutron detection through recoil protons and capture reactions, with pulse-shape discrimination against gamma events.

## Moderation and geometry

Fast neutrons must be slowed before capture. Elastic scattering on hydrogen is most efficient because a neutron can lose up to all its energy in a head-on collision with a proton of equal mass. Moderators are therefore hydrogen-rich materials such as polyethylene, water or paraffin. The detector response depends on moderator thickness, geometry, and surrounding material. A bare $^3$He tube detects mostly thermal neutrons; adding a polyethylene moderator extends sensitivity to fast neutrons at the cost of lower efficiency and a response that is not flat with energy.

The measured count rate is an integral over the neutron spectrum weighted by the detector response function $R(E)$:

$$m = \int \phi(E) R(E) \, dE.$$

A single count rate cannot determine the spectrum; unfolding requires multiple detectors with different response functions or a known spectrum shape. This is a central identifiability issue in neutron measurement and is analogous to the gamma efficiency problem.

## Activation foils

Activation foils measure neutron fluence via the induced activity of a product nuclide. For a foil with $N$ target atoms, cross section $\sigma$, fluence rate $\phi$, irradiation time $t_{\mathrm{irr}}$ and product half-life $T_{1/2}$,

$$A(t_{\mathrm{irr}}) = N \sigma \phi \left(1 - e^{-\lambda t_{\mathrm{irr}}}\right), \qquad \lambda = \frac{\ln 2}{T_{1/2}}.$$

The activity at the end of irradiation is usually measured after a cooling time; the count rate is corrected for decay and for detector efficiency. Foils can be selected for thermal or fast neutrons by choosing the reaction threshold; cadmium covers absorb thermal neutrons and allow epithermal discrimination. The saturation factor $(1 - e^{-\lambda t_{\mathrm{irr}}})$ means that long irradiations produce an activity approaching $N\sigma\phi$, while short irradiations produce an activity proportional to time.

## Scope

All fluxes, cross sections and foil activities in this package are synthetic. Real neutron measurements require controlled sources or reactors, calibrated instruments and radiation-protection oversight. This course does not describe source construction, shielding design for real facilities, or operating procedures.

## Derivation: activation and dose

For neutron activation, the production rate per target nucleus is $R=\sigma\phi$, where $\sigma$ is the reaction cross section and $\phi$ is the neutron fluence rate. During irradiation for time $t_i$, the number of product nuclei satisfies

$$\frac{dN}{dt}=R N_t-\lambda N,$$

where $N_t$ is the number of target nuclei and $\lambda=\ln2/T_{1/2}$. Starting from zero, the solution at the end of irradiation is

$$N(t_i)=\frac{RN_t}{\lambda}\left(1-e^{-\lambda t_i}\right).$$

After a waiting time $t_w$, the activity is $A=\lambda N(t_i)e^{-\lambda t_w}$. The count rate in a detector is $\varepsilon P_\gamma A$, so the measured counts constrain the product $\sigma\phi$, not $\sigma$ and $\phi$ separately. If the cross section is known from a evaluated library and the geometry is calibrated, the fluence rate can be inferred; otherwise only a relative comparison is possible.

For dose, the simplest model is $D=\Phi E_{\mathrm{dep}}$, where $\Phi$ is the fluence and $E_{\mathrm{dep}}$ is the energy deposited per particle in the sensitive volume. For neutrons, the quality factor $Q$ depends on energy, so the equivalent dose is $H=\sum_i w_iD_i$ or, in a continuous spectrum, $\int Q(E)D_E\,dE$. A detector that measures only thermal neutrons cannot infer the fast-neutron dose without a spectrum or a calibrated response function. The same limitation applies to a rem-meter whose calibration assumes a particular spectrum.

## Fully worked example

A synthetic foil has $N_t=2.0\times10^{20}$ target nuclei, cross section $5.0\times10^{-24}$ cm$^2$, and is exposed to $\phi=1.0\times10^8$ cm$^{-2}$s$^{-1}$ for 300 s. The production rate is $R=\sigma\phi=5.0\times10^{-16}$ s$^{-1}$ per target, so $RN_t=1.0\times10^5$ s$^{-1}$. With a 54 s half-life, $\lambda=0.01284$ s$^{-1}$ and $1-e^{-\lambda t_i}=1-e^{-3.85}=0.979$. The saturation number of product nuclei is $N_{\mathrm{sat}}=RN_t/\lambda=7.79\times10^6$ nuclei; the saturation activity is $A_{\mathrm{sat}}=\lambda N_{\mathrm{sat}}=RN_t=1.00\times10^5$ Bq. The activity at the end of irradiation is $A=RN_t(1-e^{-\lambda t_i})=1.00\times10^5(0.979)=9.79\times10^4$ Bq. After 60 s cooling, it is $9.79\times10^4e^{-0.770}=4.53\times10^4$ Bq. Immediately after irradiation, a detector with 4% absolute peak efficiency and 0.80 gamma emission probability would see $9.79\times10^4(0.04)(0.80)=3.13\times10^3$ cps; after 60 s cooling the rate is $4.53\times10^4(0.04)(0.80)=1.45\times10^3$ cps. The pre-cooling rate is high enough that dead time and pile-up must be considered.

For a thermal-neutron flux of $2.0\times10^4$ cm$^{-2}$s$^{-1}$ and a $^{10}$B(n,alpha) event depositing 2.31 MeV, a simple fluence-to-dose conversion might assign an effective dose per fluence of $1.0\times10^{-13}$ Sv cm$^2$. The resulting dose rate is $2.0\times10^4\times1.0\times10^{-13}=2.0\times10^{-9}$ Sv/s, or 7.2 $\mu$Sv/h. That number is only as good as the spectrum assumption; a fast component would change the quality factor and the detector response.

## Regimes and model breakdown

Activation analysis assumes a constant flux, a known cross section, negligible burn-up and a simple decay chain. It fails for high flux, strong self-shielding, competing reactions and short-lived products lost during transfer. Dose conversion assumes a known spectrum and a defined phantom; it is not a property of the detector alone. Personal dosimeters integrate over a complex field and require calibration to the expected spectrum. All values here are synthetic and must not be used for shielding, dosimetry or safety decisions. The practice items `activation-saturation-activity`, `neutron-dose-rate` and `neutron-detector-select` exercise the calculation chain and the selection logic; the module 15 lesson and guide connect it to the capstone.
