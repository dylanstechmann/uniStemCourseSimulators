# Grand Canonical Ensemble, Chemical Potential, Thermal Wavelength, and Gibbs Paradox

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Open Systems and the Grand Canonical Partition Function

When a system exchanges both energy and particles with a large thermal-chemical reservoir at temperature $T$ and chemical potential $\mu$, the reservoir entropy expansion adds a particle term $-\mu \Delta N / T$ alongside $-\Delta E / T$. Summing over all particle numbers $N \ge 0$ and all $N$-particle microstates $s$ defines the **grand canonical partition function** $\mathcal{Z}$ and **grand potential** $\Phi_G$:

$$\mathcal{Z}(T, V, \mu) = \sum_{N=0}^\infty \sum_{s(N)} e^{-\beta(E_s - \mu N)} = \sum_{N=0}^\infty \lambda^N Z_N(T, V), \qquad \Phi_G(T, V, \mu) = -k_B T \ln \mathcal{Z} = -P V,$$

where $\lambda \equiv e^{\beta\mu}$ is the **absolute activity** (fugacity). All thermodynamic averages follow directly from partial derivatives of $\ln \mathcal{Z}$:

$$\langle N \rangle = k_B T \left(\frac{\partial \ln \mathcal{Z}}{\partial \mu}\right)_{T,V}, \qquad \sigma_N^2 = \langle N^2 \rangle - \langle N \rangle^2 = (k_B T)^2 \left(\frac{\partial^2 \ln \mathcal{Z}}{\partial \mu^2}\right)_{T,V} = k_B T \langle N \rangle^2 \frac{\kappa_T}{V},$$

linking grand-canonical particle fluctuations directly to isothermal compressibility $\kappa_T = -\frac{1}{V}(\partial V/\partial P)_{T,N}$.

## 2. Gibbs Paradox, Indistinguishability, and the Sackur-Tetrode Equation

If $N$ identical non-interacting gas molecules are erroneously treated as distinguishable ($Z_N = z_1^N$), the resulting classical entropy $S = N k_B \ln(V / \lambda_{\text{th}}^3) + \frac{3}{2} N k_B$ fails to be extensive: doubling $V$ and $N$ adds an unphysical $N k_B \ln 2$ mixing entropy when separating and recombining identical gases (**Gibbs paradox**). Quantum mechanics resolves this cleanly: identical particles share a single symmetric or antisymmetric $N$-body state, reducing the high-temperature ($n\lambda_{\text{th}}^3 \ll 1$) configuration count by $1/N!$:

$$Z_N(T, V) = \frac{z_1^N}{N!} = \frac{1}{N!}\left(\frac{g_s V}{\lambda_{\text{th}}^3}\right)^N, \qquad \mathcal{Z} = \sum_{N=0}^\infty \frac{(\lambda z_1)^N}{N!} = \exp\!\left(\lambda z_1\right),$$

where $g_s$ is internal spin degeneracy. Applying $\ln N! \approx N\ln N - N$ yields the **Sackur-Tetrode entropy** for a monatomic ideal gas ($g_s = 1$) and the corresponding chemical potential:

$$S = N k_B \left[\ln\!\left(\frac{V}{N \lambda_{\text{th}}^3}\right) + \frac{5}{2}\right], \qquad \mu = -k_B T \ln\!\left(\frac{g_s V}{N \lambda_{\text{th}}^3}\right) = k_B T \ln\!\left(\frac{n \lambda_{\text{th}}^3}{g_s}\right).$$

In the classical dilute regime ($n \lambda_{\text{th}}^3 \ll 1$), $\mu$ is strictly negative; as density increases or temperature drops until $n \lambda_{\text{th}}^3 \sim 1$, wavefunctions overlap and classical Boltzmann statistics breaks down.

## 3. Langmuir Lattice Adsorption in the Grand Canonical Ensemble

The grand canonical ensemble simplifies independent surface-site or lattice-gas problems. Consider $M$ distinguishable binding sites on a synthetic substrate, where each site can hold $0$ particles ($E = 0$) or $1$ particle ($E = -\varepsilon_b < 0$). Because sites are independent, $\mathcal{Z} = z_{\text{site}}^M$ with single-site sum $z_{\text{site}} = 1 + e^{\beta(\mu + \varepsilon_b)}$. The fractional site occupancy $\theta = \langle N \rangle / M$ is:

$$\theta = \frac{e^{\beta(\mu + \varepsilon_b)}}{1 + e^{\beta(\mu + \varepsilon_b)}} = \frac{P}{P + P_0(T)}, \qquad P_0(T) = \frac{k_B T}{\lambda_{\text{th}}^3} e^{-\beta\varepsilon_b},$$

recovering the Langmuir adsorption isotherm directly from equilibrium statistical mechanics by equating the adsorbate chemical potential $\mu$ to that of an ideal gas reservoir at pressure $P$.

## 4. Worked Example: Quantum Concentration, Chemical Potential, and Sackur-Tetrode Entropy

Evaluate a synthetic monatomic gas ($g_s = 1$) of atomic mass $m = 6.6465 \times 10^{-27}\text{ kg}$ (comparable to helium-4) at $T = 300\text{ K}$ and number density $n = N/V = 2.414 \times 10^{25}\text{ m}^{-3}$:

1. **Thermal de Broglie wavelength $\lambda_{\text{th}}$:**
   $$\lambda_{\text{th}} = \frac{6.62607015 \times 10^{-34}}{\sqrt{2\pi (6.6465 \times 10^{-27})(1.380649 \times 10^{-23})(300)}} = \frac{6.62607 \times 10^{-34}}{1.31526 \times 10^{-23}} = 5.0378 \times 10^{-11}\text{ m}.$$
2. **Degeneracy parameter $n \lambda_{\text{th}}^3$:**
   $$n \lambda_{\text{th}}^3 = (2.414 \times 10^{25})(5.0378 \times 10^{-11})^3 = 3.0867 \times 10^{-6} \ll 1,$$
   confirming the classical Boltzmann regime is well satisfied.
3. **Chemical potential and molar Sackur-Tetrode entropy:**
   $$\mu = k_B T \ln(n \lambda_{\text{th}}^3) = (1.380649 \times 10^{-23})(300)(-12.6884) = -5.2555 \times 10^{-20}\text{ J} = -0.3280\text{ eV},$$
   $$S_m = R \left[-\ln(n \lambda_{\text{th}}^3) + \frac{5}{2}\right] = 8.31446 \times (12.6884 + 2.5000) = 126.28\text{ J/(mol}\cdot\text{K)}.$$

## 5. Model Assumptions and Scope Boundaries

The Sackur-Tetrode formula is valid only when $n\lambda_{\text{th}}^3 \ll 1$ and $k_B T$ is well below electronic excitation energies; it diverges unphysically to $-\infty$ as $T \to 0$ because quantum Bose or Fermi statistics takes over before that limit. The Langmuir model assumes strictly localized non-interacting adsorbates with single-occupancy saturation. All numeric examples are synthetic theoretical calculations with no experimental calibration or industrial process claims.
