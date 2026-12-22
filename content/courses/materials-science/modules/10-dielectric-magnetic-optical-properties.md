# Dielectric, magnetic and optical functional properties

**Status:** Original reading in partial Materials Science 0.3.0; unreviewed and formative-only. All permittivities, susceptibilities, refractive indices, absorption coefficients and geometries are synthetic fictional models. They are not measured datasheet specifications, circuit designs, instrument procedures or material approvals.

## 1. Dielectric polarization, local fields, and AC relaxation loss

Unlike conductors, idealized dielectrics suppress long-range free-charge conduction and respond to an electric field $E$ by displacing bound charges to generate volumetric dipole moment density (polarization) $P$. In a linear isotropic dielectric, electric displacement $D$ links to vacuum permittivity $\varepsilon_0 = 8.854 \times 10^{-12}\text{ F/m}$ and relative permittivity $\varepsilon_r = 1 + \chi_e$ via $D = \varepsilon_0 E + P = \varepsilon_r \varepsilon_0 E$.

For an idealized parallel-plate slab of plate area $A$ and thickness $d$ (neglecting fringing fields), Gauss's law gives surface charge density $\sigma_q = D = \varepsilon_r \varepsilon_0 (V / d)$ and capacitance $C = Q / V = \varepsilon_r \varepsilon_0 A / d$. With fictional inputs $\varepsilon_r = 25$, $A = 2.0 \times 10^{-4}\text{ m}^2$, and $d = 1.0 \times 10^{-3}\text{ m}$:

$$C = \frac{25 \times 8.854 \times 10^{-12} \times 2.0 \times 10^{-4}}{1.0 \times 10^{-3}} = 4.427 \times 10^{-11}\text{ F} = \mathbf{44.27\text{ pF}}$$

Microscopically, $N$ polarizable units per unit volume with polarizability $\alpha_p$ experience the Lorentz local field $E_{\text{loc}} = E + P / (3\varepsilon_0)$ inside a symmetric cubic cavity. Substituting $P = N\alpha_p E_{\text{loc}} = \varepsilon_0(\varepsilon_r - 1)E$ and solving for $\varepsilon_r$ derives the **Clausius–Mossotti relation**:

$$\frac{\varepsilon_r - 1}{\varepsilon_r + 2} = \frac{N \alpha_p}{3 \varepsilon_0}$$

Four physical polarization mechanisms—**electronic** (optical, $\lesssim 10^{15}\text{ Hz}$), **ionic** (infrared, $\lesssim 10^{13}\text{ Hz}$), **dipolar/orientational** (microwave–MHz), and **interfacial/space-charge** (sub-kHz)—drop out sequentially as driving frequency $\omega = 2\pi f$ exceeds their relaxation rates. Modeling dipolar lag with single relaxation time $\tau$ produces the complex permittivity $\varepsilon_r^*(\omega) = \varepsilon_r'(\omega) - i\varepsilon_r''(\omega)$ via the **Debye relaxation equations**:

$$\varepsilon_r'(\omega) = \varepsilon_\infty + \frac{\varepsilon_s - \varepsilon_\infty}{1 + \omega^2\tau^2}, \qquad \varepsilon_r''(\omega) = \frac{(\varepsilon_s - \varepsilon_\infty)\,\omega\tau}{1 + \omega^2\tau^2}, \qquad \tan\delta \equiv \frac{\varepsilon_r''}{\varepsilon_r'}$$

Notice that imaginary loss $\varepsilon_r''$ peaks sharply at $\omega\tau = 1$ (where $\varepsilon_r'$ steps down from static $\varepsilon_s$ to high-frequency $\varepsilon_\infty$). Integrating the in-phase displacement current over an AC cycle gives volumetric dielectric power dissipation:

$$p_{\text{loss}} = \omega \varepsilon_0 \varepsilon_r'' E_{\text{rms}}^2 = \omega \varepsilon_0 \varepsilon_r' \tan\delta\,E_{\text{rms}}^2$$

Thus a high-$\varepsilon_r'$ ceramic that shrinks capacitor volume can still fail thermally or undergo dielectric breakdown if $\tan\delta$ spikes near operating frequency or if pores concentrate local electric fields.

## 2. Magnetic response: susceptibility, Curie–Weiss scaling, and core losses

Magnetic dipoles originate from electron orbital and spin angular momentum, scaled by the Bohr magneton $\mu_B = q\hbar / (2 m_e) = 9.274 \times 10^{-24}\text{ A}\cdot\text{m}^2$. Under applied magnetic field strength $H$ (in $\text{A/m}$), volumetric magnetization $M$ combines with $H$ and vacuum permeability $\mu_0 = 4\pi \times 10^{-7}\text{ T}\cdot\text{m/A}$ to produce magnetic flux density:

$$B = \mu_0(H + M)$$

In a linear unsaturated medium where $M = \chi_m H$ and relative permeability is $\mu_r = 1 + \chi_m$, $B = \mu_0(1 + \chi_m)H$. For a fictional linear soft-magnetic core with $H = 1000\text{ A/m}$ and $\chi_m = 499$ ($\mu_r = 500$), $M = 499{,}000\text{ A/m}$ and:

$$B = 4\pi \times 10^{-7} \times (1000 + 499{,}000) = 0.2\pi = \mathbf{0.6283185\dots\text{ T}}$$

Different atomic exchange couplings yield sharply contrasting $\chi_m(T)$ regimes:
- **Diamagnets:** weak, temperature-independent negative $\chi_m \sim -10^{-5}$ from Lenz-law orbital perturbation.
- **Paramagnets:** weak positive $\chi_m = C_{\text{Curie}} / T$ ($\sim 10^{-5}\text{–}10^{-3}$) from thermal randomization of non-interacting dipoles.
- **Ferromagnets and ferrimagnets:** strong quantum exchange aligns domains spontaneously below the **Curie temperature** $T_C$, producing saturation magnetization $M_s$ and nonlinear **hysteresis loops** with remanence $B_r$ and coercivity $H_c$. Above $T_C$, thermal disorder restores paramagnetic **Curie–Weiss** scaling:

$$\chi_m(T) = \frac{C_{\text{Curie}}}{T - T_C} \qquad (T > T_C)$$

Under cyclic AC excitation at frequency $f$, two distinct volumetric core-loss channels dissipate energy: hysteresis loop loss $P_h = f \oint H\,\mathrm{d}B$ (scaling linearly with $f$ and coercivity $H_c$) and classical conductive eddy-current loss $P_e \propto f^2 B_{\max}^2 t_{\text{lam}}^2 / \rho_{\text{el}}$ (scaling quadratically with frequency $f$ and lamination thickness $t_{\text{lam}}$, and inversely with electrical resistivity $\rho_{\text{el}}$). **Soft magnets** demand low $H_c$ and high $\rho_{\text{el}}$ (via laminations or insulating ferrites) to minimize AC loss, whereas **hard permanent magnets** maximize $H_c$, $B_r$, and the second-quadrant energy product $|BH|_{\max}$. Precipitates, dislocations, and grain boundaries that strengthen metals mechanically also pin magnetic domain walls and raise $H_c$, creating a fundamental mechanical–magnetic trade-off.

## 3. Optical refraction, Fresnel reflection, bandgap edge, and Beer–Lambert bulk loss

Electromagnetic wave propagation in a non-magnetic medium ($\mu_r \approx 1$) is governed by the complex refractive index $\tilde{n} = n + i k_{\text{ext}}$, where real index $n = c/v$ sets phase velocity (with $n^2 \approx \varepsilon_r'$ at optical frequencies) and extinction coefficient $k_{\text{ext}}$ governs exponential field damping $\exp(-2\pi k_{\text{ext}} x / \lambda_0)$. Because optical intensity scales as $|E|^2$, internal bulk intensity follows **Beer–Lambert attenuation** with absorption coefficient $\alpha = 4\pi k_{\text{ext}} / \lambda_0$:

$$I_{\text{bulk}}(x) = I_0 \exp(-\alpha x), \qquad \alpha = \frac{4\pi k_{\text{ext}}}{\lambda_0}$$

At a smooth planar interface between media of real indices $n_0$ and $n$ at normal incidence (assuming $k_{\text{ext}} \ll n$), matching tangential electric and magnetic fields across the boundary yields the **single-surface Fresnel reflectance**:

$$R = \left(\frac{n - n_0}{n + n_0}\right)^2$$

Summing the infinite geometric series of incoherent internal reflections inside a plane-parallel slab of thickness $x$ yields exact total transmittance $T_{\text{tot}}$ and its single-pass approximation (valid when $R^2 e^{-2\alpha x} \ll 1$):

$$T_{\text{tot}} = \frac{(1 - R)^2 e^{-\alpha x}}{1 - R^2 e^{-2\alpha x}} \approx (1 - R)^2 e^{-\alpha x}$$

For two worked synthetic optical audits:
1. **Surface Fresnel loss:** Normal-incidence light entering a fictional crystal of $n = 2.00$ from air ($n_0 = 1.00$) loses $R = [(2.00 - 1.00)/(2.00 + 1.00)]^2 = (1/3)^2 = 1/9 \approx \mathbf{11.11\%}$ at the first surface alone, even if bulk absorption is zero.
2. **Bulk Beer–Lambert attenuation:** Light entering the bulk at internal intensity $I_0 = 100\text{ W/m}^2$ with $\alpha = 200\text{ m}^{-1}$ over $x = 0.0050\text{ m}$ has optical depth $\alpha x = 1.0$, leaving $I_{\text{bulk}} = 100 e^{-1} = \mathbf{36.7879\dots\text{ W/m}^2}$.

Intrinsic electronic transparency in semiconductors and insulators requires photon energy $h\nu = h c / \lambda_0$ to lie below the bandgap $E_g$ (defining the **optical absorption cutoff wavelength** $\lambda_c = h c / E_g \approx 1240\text{ eV}\cdot\text{nm} / E_g$): wide-gap solids ($E_g > 3.1\text{ eV}$) transmit visible light ($1.8\text{–}3.1\text{ eV}$) unless pores, birefringent grain boundaries, or color-center defects scatter or absorb photons.

## 4. Quantitative functional-property regime comparison

| Functional channel | Governing law | Controlling material parameter | Frequency / thermal regime | Primary engineering trade-off |
| --- | --- | --- | --- | --- |
| Linear dielectric storage & loss | $C = \varepsilon_r \varepsilon_0 A/d$; $p_{\text{loss}} = \omega\varepsilon_0\varepsilon_r'' E_{\text{rms}}^2$ | $\varepsilon_r'(\omega)$, $\tan\delta$, breakdown field | Debye relaxation peak at $\omega\tau = 1$ | High $\varepsilon_r'$ vs. AC heating and breakdown |
| Soft ferromagnet / ferrite | $B = \mu_0(1+\chi_m)H$; $P_{\text{core}} = P_h + P_e$ | Low $H_c$, high $M_s$, high $\rho_{\text{el}}$ | Below $T_C$; eddy losses grow as $f^2$ | Mechanical strengthening pins walls, raising $H_c$ |
| Hard permanent magnet | Large $B_r$, $H_c$, $(BH)_{\max}$ | High anisotropy, pinning defects | Thermal demagnetization as $T \to T_C$ | Brittleness and corrosion sensitivity of rare-earth phases |
| Transparent optical window | $R = [(n-n_0)/(n+n_0)]^2$; $I = I_0 e^{-\alpha x}$ | $E_g > h\nu$, low $n$, pore-free grains | Below band edge ($\lambda_0 > h c / E_g$) | High $n$ raises Fresnel reflection even when $\alpha \approx 0$ |

## 5. Failure modes, confounders, and evidence boundaries

1. **Confounding surface reflection with bulk absorption:** Measuring total transmittance on a single slab thickness cannot separate Fresnel surface loss $R$ from bulk $\alpha$; multi-thickness slopes ($\ln T$ vs. $x$) or independent ellipsometry are required.
2. **Nonlinear breakdown of scalar $\varepsilon_r$ and $\mu_r$:** Ferroelectric hysteresis, magnetic saturation ($B \to \mu_0(H + M_s)$), and frequency dispersion invalidate single-point linear constants outside their measured field and frequency window.
3. **Microstructural scattering and dielectric flaws:** Even a single-crystal-transparent ceramic becomes opaque if micron-scale pores scatter visible wavelengths (Mie scattering), and isolated voids initiate dielectric partial discharge well below intrinsic breakdown strength.
4. **Non-operational evidence limit:** Single-point synthetic scalar values never establish broadband circuit reliability, core loss compliance, optical certification, or material approval; missing frequency-sweep, hysteresis, or breakdown records remain unknown.

The official [MIT 3.024 Spring 2013 syllabus](https://ocw.mit.edu/courses/3-024-electronic-optical-and-magnetic-properties-of-materials-spring-2013/pages/syllabus/) and [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) supply link-only scope comparators; broadband spectroscopy, micromagnetics, and optical device design remain deferred.
