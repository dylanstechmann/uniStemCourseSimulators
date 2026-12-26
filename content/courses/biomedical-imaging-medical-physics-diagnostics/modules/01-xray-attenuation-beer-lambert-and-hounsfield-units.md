# X-Ray Production, Beer–Lambert Polyenergetic Attenuation & Hounsfield Units (HU)

## Learning aims

Quantitative X-ray transmission imaging transforms invisible interior density and atomic-number variations inside an opaque object into reproducible maps of linear attenuation coefficient $\mu(\mathbf{r}, E)$. Rather than stopping at qualitative grayscale shadows, modern computed tomography (CT) anchors every reconstructed voxel to a calibrated physical scale—Hounsfield Units (HU)—referenced against distilled water and dry air. Building that quantitative bridge requires tracing the complete physics chain from the X-ray tube anode to the detector: electron deceleration producing a continuous bremsstrahlung spectrum bounded sharply by the Duane–Hunt minimum wavelength cutoff, monochromatic Beer–Lambert exponential attenuation and half-value layer (HVL) metrology, competing photoelectric and Compton photon-matter interactions across atomic number $Z$ and energy $E$, polychromatic spectral hardening through finite slab thicknesses, and linear HU normalization across synthetic water, polyethylene, PMMA acrylic, Delrin acetal, and PTFE fluoropolymer phantom rods.

Every phantom geometry, attenuation coefficient, and tube parameter analyzed in this module is strictly a `synthetic-original` benchtop calibration model built for an AI-assisted personal hobby and learning STEM project. The treatment is unreviewed, formative-only, strictly non-clinical, and strictly non-diagnostic: it makes zero human imaging claims, provides zero patient radiological exposure or clinical dosimetry protocols, and confers zero FDA 510(k) or radiation-safety equipment authorization.

## X-ray tube spectra and the Duane–Hunt wavelength limit

In a vacuum X-ray tube, thermionically emitted electrons accelerate across a high peak potential $V_p$ (typically $40\text{–}120\ \mathrm{kV}$ on synthetic phantom or desktop micro-CT benches) before striking a high-atomic-number refractory anode such as tungsten ($Z = 74$). Over $99\%$ of incident electron kinetic energy converts into lattice heat; the remaining fraction produces X-ray photons through two distinct physical processes:

1. **Bremsstrahlung (braking radiation):** Incident electrons deflect in the screened Coulomb field of anode nuclei, radiating a continuous energy spectrum spanning from low energies up to a strict upper energy ceiling $E_{\max} = q V_p$, corresponding to an electron surrendering $100\%$ of its kinetic energy in a single radiative encounter.
2. **Characteristic K-shell fluorescence lines:** Whenever $q V_p$ exceeds the anode's inner-shell binding energy (for tungsten, $E_K \approx 69.5\ \mathrm{keV}$), incident electrons eject bound K-shell electrons; outer L- and M-shell electrons cascade downward to fill vacancies, emitting sharp monoenergetic lines ($K_\alpha \approx 59\ \mathrm{keV}$, $K_\beta \approx 67\ \mathrm{keV}$) superimposed on the smooth bremsstrahlung continuum.

Converting maximum photon energy $E_{\max} = h c_0 / \lambda_{\min} = q V_p$ gives the **Duane–Hunt minimum wavelength cutoff**:

$$
\lambda_{\min} = \frac{h c_0}{q V_p} = \frac{1239.842\ \mathrm{eV\cdot nm}}{V_p\,(\mathrm{V})}.
$$

Notice a vital operational distinction between tube peak voltage $V_p$ and tube current $I_{\mathrm{tube}}$ (often expressed in $\mathrm{mA}$): raising tube current scales total photon flux linearly across every energy bin without shifting $\lambda_{\min}$ or changing spectral shape, whereas raising $V_p$ shifts $\lambda_{\min}$ shorter, extends the spectrum to higher maximum photon energy, and raises total bremsstrahlung output power roughly as $V_p^2 Z I_{\mathrm{tube}}$. Because very soft low-energy photons ($E < 20\ \mathrm{keV}$) are completely absorbed near the entrance surface of a water phantom without ever reaching the detector, tube windows and thin metallic pre-filters (such as $1\text{–}3\ \mathrm{mm}$ aluminum) strip away the lowest energies, raising the beam's effective mean energy before phantom incidence.

## Derivation: Beer–Lambert attenuation, HVL, polychromatic hardening & Hounsfield Units

Consider a narrow, well-collimated monochromatic X-ray beam of photon energy $E$ and initial intensity (energy fluence rate or photon count rate per unit area) $I_0$ entering a homogeneous phantom slab along axis $x$. Across an infinitesimal slice of thickness $dx$, the fractional probability that a photon undergoes an attenuating interaction (absorption or out-of-beam scattering) equals $\mu(E)\,dx$, where $\mu(E)$ is the **linear attenuation coefficient** (units $\mathrm{cm}^{-1}$ or $\mathrm{mm}^{-1}$):

$$
\frac{dI}{dx} = -\mu(E)\,I(x).
$$

Separating variables and integrating from entrance $x = 0$ ($I = I_0$) through slab thickness $L$ yields the **monochromatic Beer–Lambert exponential attenuation law**:

$$
I(L) = I_0 \exp\!\bigl(-\mu(E)\,L\bigr), \qquad p \equiv -\ln\!\left(\frac{I(L)}{I_0}\right) = \mu(E)\,L.
$$

For an inhomogeneous phantom whose attenuation varies continuously along ray path $\ell$, the exponent generalizes directly into the **attenuation line integral** (the fundamental observable inverted by CT tomography in Module 2):

$$
p = -\ln\!\left(\frac{I}{I_0}\right) = \int_{\text{ray}} \mu\bigl(\mathbf{r}(\ell), E\bigr)\,d\ell.
$$

Dividing $\mu$ by physical mass density $\rho$ ($\mathrm{g/cm^3}$) defines the **mass attenuation coefficient** $\mu / \rho$ (units $\mathrm{cm^2/g}$). Because atomic interaction cross-sections per atom are fixed at a given energy $E$, $\mu / \rho$ for a single pure chemical substance depends solely on elemental composition and photon energy—remaining invariant even if foam, vapor, or compressed polymer changes bulk density $\rho$. Conversely, linear attenuation $\mu = (\mu / \rho)\,\rho$ scales directly with mass density.

Setting transmitted intensity $I(\mathrm{HVL}) = I_0 / 2$ defines the **half-value layer** ($\mathrm{HVL}$), the slab thickness required to halve monochromatic beam intensity:

$$
\frac{1}{2} = \exp(-\mu\,\mathrm{HVL}) \implies \mathrm{HVL} = \frac{\ln 2}{\mu} \approx \frac{0.69315}{\mu}.
$$

Across the $30\text{–}120\ \mathrm{keV}$ diagnostic phantom energy band, linear attenuation splits into two dominant microscopic channels (plus minor coherent Rayleigh scattering; pair production does not turn on until $2 m_e c_0^2 = 1.022\ \mathrm{MeV}$):

$$
\mu(E) = \mu_{\mathrm{pe}}(E) + \mu_{\mathrm{C}}(E) + \mu_{\mathrm{R}}(E), \qquad \left(\frac{\mu}{\rho}\right)_{\mathrm{pe}} \propto \frac{Z^3}{E^3}, \qquad \left(\frac{\mu}{\rho}\right)_{\mathrm{C}} \propto \frac{Z}{A}\,f_{\mathrm{KN}}(E).
$$

Photoelectric absorption completely consumes the incident photon to eject an inner-shell photoelectron, exhibiting sharp discontinuous upward jumps (**K-edges**) whenever $E$ crosses a shell binding energy (such as $33.2\ \mathrm{keV}$ for iodine in saline-iodine phantom contrast rods). Its steep $Z^3 / E^3$ scaling gives high-$Z$ elements dramatic attenuation contrast at $35\text{–}60\ \mathrm{keV}$. By contrast, Compton incoherent scattering interacts with weakly bound outer electrons; since electron density per unit mass ($Z / A \approx 0.5\ \mathrm{mol\ e^-/g}$ for all light elements except hydrogen) is nearly uniform across water, acrylic, and polyethylene, Compton attenuation tracks physical density $\rho$ closely and falls only gently with energy according to the Klein–Nishina factor $f_{\mathrm{KN}}(E)$.

When a **polychromatic** tube spectrum with normalized energy fluence weights $w(E)$ ($\int w(E)\,dE = 1$) traverses thickness $L$, every energy bin attenuates at its own rate $\mu(E)$:

$$
\frac{I_{\mathrm{poly}}(L)}{I_0} = \int_{0}^{E_{\max}} w(E)\,\exp\!\bigl(-\mu(E)\,L\bigr)\,dE, \qquad \mu_{\mathrm{eff}}(L) \equiv -\frac{1}{L}\ln\!\left(\frac{I_{\mathrm{poly}}(L)}{I_0}\right).
$$

Because low-energy photons suffer much higher $\mu(E)$ than high-energy photons, the transmitted spectrum shifts progressively toward higher mean energy—**beam hardening**. Consequently, $\mu_{\mathrm{eff}}(L)$ decreases monotonically with thickness $L$, and every successive half-value layer is strictly thicker than the first ($\mathrm{HVL}_2 > \mathrm{HVL}_1$).

Finally, because raw $\mu$ values drift with tube voltage and filtration, CT scanners map reconstructed linear attenuation $\mu_t$ onto the dimensionless **Hounsfield Unit (HU)** scale anchored to distilled water ($\mu_w$) at $0\ \mathrm{HU}$ and dry air ($\mu_{\mathrm{air}} \approx 0$) at $-1000\ \mathrm{HU}$:

$$
\mathrm{HU} = 1000\,\frac{\mu_t - \mu_w}{\mu_w}.
$$

Verify both anchors immediately: setting $\mu_t = \mu_w$ gives $\mathrm{HU} = 0$, and setting $\mu_t = 0$ gives $\mathrm{HU} = -1000$. Throughout this course's synthetic $70\ \mathrm{keV}$ effective-energy phantom baseline, distilled water carries $\mu_w = 0.1950\ \mathrm{cm}^{-1}$ ($\rho_w = 1.000\ \mathrm{g/cm^3}$).

## Fully worked example

Evaluate five quantitative calibration tasks on our synthetic $70\ \mathrm{keV}$ effective-energy desktop phantom bench ($\mu_w = 0.1950\ \mathrm{cm}^{-1}$):

1. **Monochromatic water transmission ($L = 10.0\ \mathrm{cm}$ and $15.0\ \mathrm{cm}$):**
   At $L = 10.0\ \mathrm{cm}$, optical depth is $\mu_w L = (0.1950)(10.0) = 1.950$, giving transmitted intensity percentage:
   $$
   100\,\frac{I(10.0)}{I_0} = 100\,e^{-1.950} = 14.23\%.
   $$
   Extending the water path by $+5.0\ \mathrm{cm}$ to $L = 15.0\ \mathrm{cm}$ raises $\mu_w L = 2.925$ and cuts transmission nearly threefold to $100\,e^{-2.925} = 5.37\%$.

2. **Half-value layer of a PMMA acrylic slab ($\mu = 0.2250\ \mathrm{cm}^{-1}$):**
   $$
   \mathrm{HVL} = \frac{\ln 2}{0.2250\ \mathrm{cm}^{-1}} = \frac{0.69315}{0.2250} = 3.081\ \mathrm{cm}.
   $$
   Traversing two HVLs ($6.16\ \mathrm{cm}$) of monochromatic acrylic reduces beam intensity by $2^{-2} = 25\%$.

3. **Hounsfield Unit calibration of a PTFE fluoropolymer rod ($\mu_t = 0.3705\ \mathrm{cm}^{-1}$):**
   $$
   \mathrm{HU}_{\mathrm{PTFE}} = 1000\,\frac{0.3705 - 0.1950}{0.1950} = 1000\,\frac{0.1755}{0.1950} = +900.0\ \mathrm{HU}.
   $$
   Similarly, a polyethylene rod ($\mu = 0.1755\ \mathrm{cm}^{-1}$) calibrates at $-100.0\ \mathrm{HU}$ and a PMMA acrylic cylinder ($\mu = 0.2184\ \mathrm{cm}^{-1}$) calibrates at $+120.0\ \mathrm{HU}$.

4. **Duane–Hunt cutoff wavelength at $V_p = 80.0\ \mathrm{kV}$:**
   $$
   \lambda_{\min} = \frac{1239.842\ \mathrm{eV\cdot nm}}{80{,}000\ \mathrm{eV}} = 0.01550\ \mathrm{nm} \quad (15.50\ \mathrm{pm}).
   $$

5. **Two-bin polychromatic beam hardening across $L = 10.0\ \mathrm{cm}$ of water:**
   Suppose equal $50\%$ flux bins sit at $40\ \mathrm{keV}$ ($\mu_1 = 0.268\ \mathrm{cm}^{-1}$) and $80\ \mathrm{keV}$ ($\mu_2 = 0.184\ \mathrm{cm}^{-1}$). The naive arithmetic mean attenuation is $0.2260\ \mathrm{cm}^{-1}$, yet total transmitted fraction is:
   $$
   T_{\mathrm{poly}} = 0.5\,e^{-2.68} + 0.5\,e^{-1.84} = 0.5(0.06856) + 0.5(0.15882) = 0.11369.
   $$
   Taking the negative logarithm over $L = 10.0\ \mathrm{cm}$ recovers apparent attenuation:
   $$
   \mu_{\mathrm{eff}} = -\frac{\ln(0.11369)}{10.0} = 0.2174\ \mathrm{cm}^{-1},
   $$
   which sits $3.8\%$ below the $0.2260\ \mathrm{cm}^{-1}$ entrance average because the $80\ \mathrm{keV}$ photons now constitute $70\%$ of the surviving beam!

## Regimes and model breakdown

Three physical boundaries mark where simple monochromatic Beer–Lambert attenuation and static HU tables fail:

- **Broad-beam Compton scatter contamination:** Beer–Lambert assumes narrow-beam geometry where every scattered photon misses the detector. In wide cone-beam phantoms without anti-scatter grids, scattered photons strike the detector and elevate measured intensity above $I_0 e^{-\mu L}$, biasing apparent $\mu$ downward (analyzed in Module 3).
- **Strong K-edge spectral nonlinearity:** High-$Z$ inserts such as iodine or dense aluminum exhibit severe beam hardening across polychromatic spectra; their reconstructed HU drifts strongly with tube kVp and surrounding phantom diameter, violating universal single-value HU constancy (demonstrated in Module 13 row `C6`).
- **Low-flux photon starvation:** When $\mu L \gg 5$ (for example behind metal rods), detected counts approach zero or electronic dark noise, turning $-\ln(I / I_0)$ heavily biased and noisy.

All attenuation tables and tube parameters in this lesson are `synthetic-original` water, polymer, and acrylic phantom models belonging to an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and non-diagnostic, providing zero human imaging protocols, zero patient radiological exposure guidance, and zero FDA 510(k) device clearance.
