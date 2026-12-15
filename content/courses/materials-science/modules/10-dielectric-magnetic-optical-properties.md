# Dielectric, magnetic and optical functional properties

**Status:** Original reading in partial Materials Science 0.2.0; unreviewed and formative-only. All permittivities, susceptibilities, absorption coefficients and geometries are synthetic fictional models. They are not measured datasheet specifications, circuit designs or material approvals.

## Dielectric polarization, capacitance and AC loss

Unlike conductors, idealized dielectrics lack long-range free-charge conduction and respond to an electric field $E$ by displacing bound charges to create a polarization density $P$. In a linear isotropic medium, electric displacement is $D = \varepsilon_0 E + P = \varepsilon_r \varepsilon_0 E$, where $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$ is vacuum permittivity and $\varepsilon_r = 1 + \chi_e$ is the relative permittivity (dielectric constant). Electronic, ionic, dipolar (orientational) and interfacial (space-charge) polarization mechanisms operate over different characteristic frequencies; therefore $\varepsilon_r$ is inherently frequency- and temperature-dependent rather than a single static constant.

For an idealized parallel-plate geometry of plate area $A$ and dielectric thickness $d$ (neglecting fringing fields), capacitance is $C = \varepsilon_r \varepsilon_0 A / d$. For a fictional dielectric slab with $\varepsilon_r = 25$, $A = 2.0 \times 10^{-4}\text{ m}^2$ and $d = 1.0 \times 10^{-3}\text{ m}$:

$$C = \frac{25 \times 8.854 \times 10^{-12} \times 2.0 \times 10^{-4}}{1.0 \times 10^{-3}} = 4.427 \times 10^{-11}\text{ F} = \mathbf{44.27\text{ pF}}$$

Under alternating fields of angular frequency $\omega = 2\pi f$, lagging polarization and residual leakage introduce a complex permittivity $\varepsilon_r^* = \varepsilon_r' - i\varepsilon_r''$ and loss tangent $\tan\delta = \varepsilon_r'' / \varepsilon_r'$. Volumetric dielectric power dissipation scales as $p_{\text{loss}} = \omega \varepsilon_0 \varepsilon_r'' E_{\text{rms}}^2$. A high $\varepsilon_r'$ that achieves compact capacitance can simultaneously suffer unacceptable dielectric heating or premature breakdown if $\tan\delta$ or porosity flaws are high—a classic functional trade-off.

## Magnetic response: susceptibility, permeability and hysteresis

Materials respond to an applied magnetic field strength $H$ (in A/m) with magnetization $M$ (in A/m), producing total magnetic flux density $B = \mu_0(H + M)$, where $\mu_0 = 4\pi \times 10^{-7}\text{ T}\cdot\text{m/A}$. In a linear regime, $M = \chi_m H$ and $\mu_r = 1 + \chi_m$, giving $B = \mu_0 \mu_r H$. Diamagnets exhibit weak negative susceptibility ($\chi_m \sim -10^{-5}$), paramagnets exhibit weak positive susceptibility ($\chi_m \sim +10^{-5}\text{ to }+10^{-3}$) obeying Curie or Curie–Weiss temperature scaling, and ferromagnets/ferrimagnets exhibit spontaneous domain alignment below a Curie temperature $T_C$ with large nonlinear $\mu_r$ and saturation magnetization $M_s$.

For a fictional linear soft-magnetic core operating below saturation with $H = 1000\text{ A/m}$ and $\chi_m = 499$ ($\mu_r = 1 + 499 = 500$), magnetization is $M = 499{,}000\text{ A/m}$ and flux density is:

$$B = 4\pi \times 10^{-7} \times (1000 + 499{,}000) = 4\pi \times 10^{-7} \times 500{,}000 = 0.2\pi = \mathbf{0.6283185\dots\text{ T}}$$

Beyond the linear approximation, cyclic reversal of $H$ traces a $B$–$H$ **hysteresis loop** characterized by remanence $B_r$ and coercivity $H_c$. The enclosed loop area $\oint H\,dB$ equals the volumetric hysteresis energy dissipated per cycle. Soft magnets combine low $H_c$ and narrow loops to minimize AC transformer/inductor losses, whereas hard (permanent) magnets require high $H_c$ and large energy product $(BH)_{\max}$ to resist demagnetization. Grain boundaries, precipitates and internal stresses that strengthen a metal mechanically often pin magnetic domain walls and raise $H_c$, demonstrating why mechanical optimization can degrade soft-magnetic performance.

## Optical refraction, Fresnel reflection and Beer–Lambert attenuation

Light propagating through a non-magnetic transparent dielectric slows down according to the real refractive index $n = c/v$. At normal incidence from air ($n_0 \approx 1.00$) onto a smooth planar boundary of index $n$, mismatch in optical impedance causes single-surface Fresnel reflection:

$$R = \left(\frac{n - n_0}{n + n_0}\right)^2$$

Inside the bulk thickness $x$, electronic band-to-band absorption, defect states or scattering attenuate transmitted intensity exponentially via the Beer–Lambert model (assuming monochromatic light and negligible multiple internal reflections):

$$I(x) \approx I_0 (1 - R)^2 \exp(-\alpha x) \quad \text{(single-pass surface-reflection and bulk-attenuation approximation), or for internal bulk attenuation alone: } I_{\text{bulk}}(x) = I_0 \exp(-\alpha x)$$

Separating boundary reflection from bulk absorption coefficient $\alpha$ (in $\text{m}^{-1}$) is essential: measuring only total transmittance on a single thickness confounds surface $R$ with bulk $\alpha$. For a fictional internal-attenuation exercise with incident intensity entering the bulk $I_0 = 100\text{ W/m}^2$, $\alpha = 200\text{ m}^{-1}$ and path thickness $x = 0.0050\text{ m}$, the optical depth is $\alpha x = 1.0$, yielding $I = 100 e^{-1} = \mathbf{36.78794\dots\text{ W/m}^2}$. Note that high-index materials raise surface reflection loss even when bulk $\alpha \approx 0$, and optical clarity in polycrystalline ceramics further requires sub-wavelength pore sizes and isotropic grains to avoid grain-boundary scattering.

## Evidence boundaries across functional channels

Dielectric permittivity, magnetic coercivity and optical absorption all depend strongly on microstructure, defects, frequency/wavelength and measurement temperature. Single-point scalar values cannot establish broadband performance, breakdown reliability or component fitness for service, and missing frequency-sweep or hysteresis records remain unresolved unknowns.

The official [MIT 3.024 Spring 2013 syllabus](https://ocw.mit.edu/courses/3-024-electronic-optical-and-magnetic-properties-of-materials-spring-2013/pages/syllabus/) and [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) supply link-only scope context for dielectric, magnetic and optical physics. No source prose, device protocol, standard-specific compliance or material approval is provided.
