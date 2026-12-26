# Plasma State, Quasineutrality, Debye Shielding, Plasma Parameter & Plasma Frequency

## Learning aims

Ordinary neutral gases interact exclusively through short-range binary collisions that transfer momentum only when two molecules approach within a few angstroms. Ionizing even a fraction of a gas transforms its dynamics completely: freed electrons and ions exert long-range inverse-square Coulomb forces simultaneously across millions of neighbors, enabling collective electromagnetic oscillations, electrostatic charge shielding, and magnetic confinement. Yet not every ionized gas qualifies as a plasma. A candle flame or weakly ionized spark may contain free charges without exhibiting collective behavior if electrostatic shielding fails inside the apparatus or if neutral collisions overwhelm electromagnetic restoring forces. This opening module establishes the quantitative definition of the plasma state above introductory electromagnetism (`physics-em`) and statistical mechanics (`statistical-quantum-physics`): deriving the **Debye shielding length** ($\lambda_D$) from Poisson's equation and Boltzmann electron equilibrium, evaluating the **plasma parameter** ($N_D$) and Coulomb coupling parameter ($\Gamma$) to verify weakly coupled collective screening, deriving the **electron plasma oscillation frequency** ($\omega_{pe}, f_{pe}$) and thermal speed ($v_{\mathrm{th},e}$), and enforcing the three quantitative plasma criteria ($L \gg \lambda_D$, $N_D \gg 1$, and $\omega_{pe}\tau_{en} \gg 1$) across laboratory RF discharges and magnetic-confinement fusion cores.

## The plasma state, temperature conventions, and the three plasma criteria

In plasma physics, kinetic temperature $T_j$ of species $j$ (electrons $e$ or ions $i$) is routinely stated directly in energy units—electron-volts ($\mathrm{eV}$) or kiloelectron-volts ($\mathrm{keV}$)—using the exact elementary charge conversion $1\ \mathrm{eV} = e \times 1\ \mathrm{V} = 1.60217663 \times 10^{-19}\ \mathrm{J}$, which corresponds to a Kelvin temperature of $T_K = e / k_B = 11{,}604.5\ \mathrm{K/eV}$. A low-temperature argon plasma-etching discharge at $T_e = 4.0\ \mathrm{eV}$ therefore has an electron kinetic temperature near $46{,}400\ \mathrm{K}$ while its heavy ions and neutral gas remain near room temperature ($0.026\ \mathrm{eV}$), whereas a burning deuterium–tritium (D–T) tokamak core at $T_e = T_i = 14.0\ \mathrm{keV}$ exceeds $1.62 \times 10^8\ \mathrm{K}$. Because electrons are at least $1836$ times lighter than protons (and $3671$ times lighter than deuterons), electron–ion energy equipartition proceeds much more slowly than electron–electron thermalization, allowing steady non-equilibrium discharges to sustain $T_e \gg T_i$.

To classify an ionized gas of characteristic system dimension $L$ (such as chamber radius or tokamak minor radius $a$), electron number density $n_e$, and electron–neutral collision mean time $\tau_{en}$ as a genuine **collective plasma**, three dimensionless inequalities must hold simultaneously:

1. **Macroscopic quasineutrality ($L \gg \lambda_D$):** Local charge imbalances created by inserting a biased probe, chamber wall, or test ion are screened out exponentially over the Debye length $\lambda_D$. Only when the apparatus is vastly wider than $\lambda_D$ does the bulk volume maintain $n_e \approx \sum_i Z_i n_i$ without net space charge distorting the interior potential.
2. **Collective statistical shielding ($N_D \gg 1$):** The derivation of smooth exponential Debye shielding treats the surrounding electron cloud as a continuous fluid rather than discrete point charges. That continuum approximation holds strictly when the **plasma parameter**—the number of electrons inside one Debye sphere of volume $\frac{4\pi}{3}\lambda_D^3$—is large ($N_D \gg 1$). Equivalently, the average thermal kinetic energy $k_B T_e$ vastly exceeds the mean nearest-neighbor electrostatic potential energy $e^2 / (4\pi\varepsilon_0 n_e^{-1/3})$, placing the system in the **weakly coupled plasma** regime ($\Gamma \ll 1$).
3. **Electromagnetic dominance over neutral drag ($\omega_{pe}\tau_{en} \gg 1$):** Free electrons displaced relative to stationary ions oscillate electrostatically at the electron plasma frequency $\omega_{pe}$. If neutral-gas collisions interrupt electrons faster than one oscillation period ($\omega_{pe}\tau_{en} \lesssim 1$), the medium behaves as a collisional weakly ionized gas governed by ordinary neutral aerodynamics rather than collective plasma waves.

| Synthetic plasma regime | $n_e$ ($\mathrm{m^{-3}}$) | $T_e$ | $\lambda_D$ | $N_D$ | $f_{pe}$ | Collective status |
|---|---:|---:|---:|---:|---:|---|
| RF argon PVD/etch chamber | $1.00 \times 10^{16}$ | $4.00\ \mathrm{eV}$ | $148.7\ \mu\mathrm{m}$ | $1.38 \times 10^5$ | $0.898\ \mathrm{GHz}$ | Weakly coupled plasma |
| Tokamak scrape-off edge | $2.00 \times 10^{19}$ | $50.0\ \mathrm{eV}$ | $11.8\ \mu\mathrm{m}$ | $1.37 \times 10^5$ | $40.2\ \mathrm{GHz}$ | Collective magnetized edge |
| Compact D–T fusion core | $1.00 \times 10^{20}$ | $10.0\ \mathrm{keV}$ | $74.34\ \mu\mathrm{m}$ | $1.72 \times 10^8$ | $89.79\ \mathrm{GHz}$ | Strongly collective ideal plasma |

## Derivation: Debye shielding, plasma parameter, and cold electron plasma oscillations

### 1. Spherical Debye shielding length ($\lambda_D$)

Insert a stationary positive test charge $+q_t$ at the origin ($r = 0$) of an infinite, uniform, quasineutral plasma having unperturbed density $n_0$ and isothermal electron temperature $T_e$. Over the rapid electron response timescale, heavy ions remain essentially immobile at uniform background density $n_i(r) = n_0$, while mobile electrons relax into Boltzmann thermal equilibrium with the electrostatic potential $\phi(r)$ (vanishing as $r \to \infty$):

$$
n_e(r) = n_0 \exp\!\left(\frac{e\,\phi(r)}{k_B T_e}\right).
$$

Substituting the net charge density $\rho_q(r) = e\,[n_0 - n_e(r)] + q_t\,\delta^{(3)}(\mathbf{r})$ into Gauss's law (Poisson's equation) produces the nonlinear Poisson–Boltzmann equation:

$$
\nabla^2 \phi(r) = -\frac{\rho_q(r)}{\varepsilon_0} = \frac{e\,n_0}{\varepsilon_0}\left[\exp\!\left(\frac{e\,\phi(r)}{k_B T_e}\right) - 1\right] - \frac{q_t}{\varepsilon_0}\,\delta^{(3)}(\mathbf{r}).
$$

Outside the immediate microscopic core around $q_t$, electrostatic potential energy is weak compared to thermal energy ($|e\phi| \ll k_B T_e$). Expanding the exponential to first order ($\exp(u) - 1 \approx u$) linearizes the spherical differential equation for $r > 0$:

$$
\frac{1}{r^2}\frac{d}{dr}\!\left(r^2\frac{d\phi}{dr}\right) = \frac{n_0 e^2}{\varepsilon_0 k_B T_e}\,\phi(r) \equiv \frac{1}{\lambda_D^2}\,\phi(r),
$$

where the **electron Debye length** $\lambda_D$ emerges directly as the fundamental electrostatic screening scale:

$$
\lambda_D = \sqrt{\frac{\varepsilon_0\,k_B T_e}{n_e\,e^2}} = \sqrt{\frac{\varepsilon_0\,T_{e,\mathrm{eV}}}{n_e\,e}} \approx 7.434 \times 10^3\,\sqrt{\frac{T_{e,\mathrm{eV}}}{n_e\ [\mathrm{m^{-3}}]}} \quad (\mathrm{m}).
$$

Solving the linearized Helmholtz equation subject to $\phi(r) \to q_t / (4\pi\varepsilon_0 r)$ as $r \to 0$ and $\phi(\infty) = 0$ yields the screened **Debye–Hückel (Yukawa) potential**:

$$
\phi(r) = \frac{q_t}{4\pi\varepsilon_0\,r}\,\exp\!\left(-\frac{r}{\lambda_D}\right).
$$

Notice the counterintuitive temperature and density scalings: raising electron temperature $T_e$ **increases** $\lambda_D \propto T_e^{1/2}$ because hotter electrons possess more thermal kinetic energy to escape the test charge's potential well, weakening tight localization; conversely, raising density $n_e$ packs more screening electrons per unit volume, shrinking $\lambda_D \propto n_e^{-1/2}$. If ions also respond isothermally on slow timescales ($T_i$ finite), total inverse-squared screening adds in parallel: $\lambda_{D,\mathrm{tot}}^{-2} = \lambda_{De}^{-2} + \lambda_{Di}^{-2}$.

### 2. Plasma parameter ($N_D$) and Coulomb coupling parameter ($\Gamma$)

The number of electrons enclosed within a single Debye sphere of radius $\lambda_D$ is

$$
N_D = \frac{4\pi}{3}\,n_e\,\lambda_D^3 = \frac{4\pi}{3}\,n_e^{-1/2}\left(\frac{\varepsilon_0\,k_B T_e}{e^2}\right)^{3/2}.
$$

Pause to examine the density exponent $n_e^{-1/2}$ carefully! **Increasing plasma density $n_e$ at fixed temperature $T_e$ actually *decreases* $N_D$!** Because $\lambda_D^3$ shrinks as $n_e^{-3/2}$ faster than $n_e$ grows linearly, denser cold plasmas move *closer* to strong interparticle coupling, whereas hotter, more tenuous plasmas become *more* ideal and collective. Defining the Wigner–Seitz mean inter-electron spacing $a_e = (3 / (4\pi n_e))^{1/3}$ and the dimensionless **Coulomb coupling parameter** $\Gamma = e^2 / (4\pi\varepsilon_0 a_e k_B T_e)$ reveals an exact algebraic link:

$$
\Gamma = \frac{1}{3\,N_D^{2/3}} \quad \implies \quad N_D \gg 1 \iff \Gamma \ll 1.
$$

Thus large $N_D$ guarantees simultaneously that statistical fluid shielding is smooth AND that ideal-gas pressure $p_e = n_e k_B T_e$ holds without non-ideal liquid-like electrostatic correlation corrections.

### 3. Electron plasma frequency ($\omega_{pe}$) and thermal speed ($v_{\mathrm{th},e}$)

Now displace a uniform cold slab of electrons ($T_e \to 0$) by a small horizontal distance $\xi(t)$ relative to a rigid uniform ion background of density $n_0$. Surface charge layers $\sigma_q = \pm n_0 e \xi$ form at the displaced slab faces, generating a uniform restoring electric field inside the slab via Gauss's law: $E = n_0 e \xi / \varepsilon_0$. Applying Newton's second law to an individual electron of mass $m_e$ gives simple harmonic motion:

$$
m_e\,\frac{d^2 \xi}{dt^2} = -e\,E = -\frac{n_0 e^2}{\varepsilon_0}\,\xi \quad \implies \quad \frac{d^2\xi}{dt^2} + \omega_{pe}^2\,\xi = 0,
$$

defining the **electron plasma angular frequency** $\omega_{pe}$ and linear cyclic frequency $f_{pe}$:

$$
\omega_{pe} = \sqrt{\frac{n_e\,e^2}{\varepsilon_0\,m_e}}, \qquad f_{pe} = \frac{\omega_{pe}}{2\pi} \approx 8.979\,\sqrt{n_e\ [\mathrm{m^{-3}}]} \quad (\mathrm{Hz}).
$$

Notice that $\omega_{pe}$ depends solely on electron density $n_e$ (never on temperature or system size) and sets the cutoff frequency below which unmagnetized electromagnetic waves cannot propagate into a plasma (Module 7). Defining the most probable 1D/3D Maxwellian electron thermal speed $v_{\mathrm{th},e} = \sqrt{2 k_B T_e / m_e}$ connects the spatial and temporal collective scales by a clean identity:

$$
\lambda_D\,\omega_{pe} = \sqrt{\frac{\varepsilon_0 k_B T_e}{n_e e^2}}\,\sqrt{\frac{n_e e^2}{\varepsilon_0 m_e}} = \sqrt{\frac{k_B T_e}{m_e}} = \frac{v_{\mathrm{th},e}}{\sqrt{2}}.
$$

Physically, a thermal electron traverses roughly one Debye length during one radian of a plasma oscillation—meaning electrons rearrange fast enough on timescale $\omega_{pe}^{-1}$ to establish and maintain Debye shielding dynamically!

## Fully worked example

Evaluate all collective plasma parameters across both a high-temperature synthetic tokamak core and a low-temperature laboratory RF discharge using CODATA SI constants ($e = 1.60217663 \times 10^{-19}\ \mathrm{C}$, $\varepsilon_0 = 8.85418781 \times 10^{-12}\ \mathrm{F/m}$, $m_e = 9.1093837 \times 10^{-31}\ \mathrm{kg}$).

1. **Compact tokamak core Debye length and plasma frequency ($n_e = 1.00 \times 10^{20}\ \mathrm{m^{-3}}$, $T_e = 10.0\ \mathrm{keV}$):**
   - Convert electron temperature to Joules: $k_B T_e = 10.0 \times 10^3 \times 1.60217663 \times 10^{-19} = 1.60218 \times 10^{-15}\ \mathrm{J}$.
   - Electron Debye length:

$$
\lambda_D = \sqrt{\frac{(8.85419 \times 10^{-12})(1.60218 \times 10^{-15})}{(1.00 \times 10^{20})(1.60218 \times 10^{-19})^2}} = \sqrt{5.52635 \times 10^{-9}} = 7.434 \times 10^{-5}\ \mathrm{m} = 74.34\ \mu\mathrm{m}.
$$

   - Because tokamak minor radius $a \approx 1.1\ \mathrm{m} \approx 1.48 \times 10^4\,\lambda_D$, macroscopic quasineutrality holds to four orders of magnitude! Quadrupling density to $n_e = 4.00 \times 10^{20}\ \mathrm{m^{-3}}$ at the same $10.0\ \mathrm{keV}$ shrinks $\lambda_D$ by $\sqrt{4} = 2\times$ to $37.17\ \mu\mathrm{m}$.
   - Electron plasma frequency at $n_e = 1.00 \times 10^{20}\ \mathrm{m^{-3}}$:

$$
\omega_{pe} = \sqrt{\frac{(1.00 \times 10^{20})(1.60218 \times 10^{-19})^2}{(8.85419 \times 10^{-12})(9.10938 \times 10^{-31})}} = 5.641 \times 10^{11}\ \mathrm{rad/s}, \qquad f_{pe} = \frac{\omega_{pe}}{2\pi} = 89.79\ \mathrm{GHz}.
$$

   Electromagnetic microwave probes below $89.79\ \mathrm{GHz}$ reflect off this core density layer (forming the basis of microwave reflectometry in Module 7).

2. **Laboratory RF argon plasma Debye sphere parameter ($n_e = 1.00 \times 10^{16}\ \mathrm{m^{-3}}$, $T_e = 4.00\ \mathrm{eV}$):**
   - Here $\lambda_D = 7.434 \times 10^3 \sqrt{4.00 / 10^{16}} = 1.4868 \times 10^{-4}\ \mathrm{m} = 148.7\ \mu\mathrm{m}$.
   - Number of electrons inside a Debye sphere:

$$
N_D = \frac{4\pi}{3}\,(1.00 \times 10^{16})\,(1.4868 \times 10^{-4})^3 = 1.377 \times 10^5 \gg 1.
$$

   - Coupling parameter $\Gamma = 1 / (3 N_D^{2/3}) = 1.25 \times 10^{-4} \ll 1$, confirming an ideal weakly coupled plasma. Now audit what happens if RF power quadruples density to $n_e = 4.00 \times 10^{16}\ \mathrm{m^{-3}}$ at fixed $T_e = 4.00\ \mathrm{eV}$: $\lambda_D$ drops by half to $74.34\ \mu\mathrm{m}$, AND $N_D$ drops by half to $6.884 \times 10^4$ because $N_D \propto n_e^{-1/2}$!

3. **Electron thermal speed at $T_e = 9.00\ \mathrm{eV}$:**
   - Thermal kinetic energy $k_B T_e = 9.00 \times 1.60217663 \times 10^{-19} = 1.44196 \times 10^{-18}\ \mathrm{J}$.

$$
v_{\mathrm{th},e} = \sqrt{\frac{2\,k_B T_e}{m_e}} = \sqrt{\frac{2(1.44196 \times 10^{-18})}{9.10938 \times 10^{-31}}} = 1.779 \times 10^6\ \mathrm{m/s} = 1779\ \mathrm{km/s}.
$$

   Even in a gentle $9\ \mathrm{eV}$ laboratory plasma, electrons race at roughly $0.59\%$ of the speed of light—which is why floating walls immediately charge negatively to hold back the fast electron flux (Module 9).

## Regimes, assumptions, and non-operational scope boundaries

Linearized Debye shielding ($\phi \propto r^{-1} e^{-r/\lambda_D}$) breaks down inside nonlinear wall sheaths where $|e\phi| \gtrsim k_B T_e$ (requiring the full nonlinear Child–Langmuir and Bohm sheath treatment of Module 9), in strongly coupled dusty or ultracold plasmas where $N_D \lesssim 1$ ($\Gamma \gtrsim 1$), and in dense degenerate inertial-confinement plasmas where Fermi energy exceeds $k_B T_e$. Likewise, cold-plasma oscillation frequency $\omega_{pe}$ acquires finite-temperature Bohm–Gross dispersion ($\omega^2 = \omega_{pe}^2 + 3 k^2 k_B T_e / m_e$) and collisionless Landau damping whenever phase speed approaches $v_{\mathrm{th},e}$. All numerical plasma scenarios in this personal hobby and learning open-source STEM module are `synthetic-original` unclassified educational models developed with substantial AI assistance (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no reactor licensing, RF-radiation or high-voltage electrical safety clearance, pressure/vacuum-vessel mechanical certification, Professional Engineer (PE) design stamp, university academic credit, or HR credentialing**.
