# Bose-Einstein Photon Gas, Planck Blackbody Spectrum, and Debye Phonon Heat Capacity

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Non-Conserved Bosons and the Planck Distribution

Photons inside a thermal cavity of volume $V$ at temperature $T$ and quantized lattice vibrations (phonons) in a crystal share two defining properties: they obey Bose-Einstein statistics with unlimited mode occupation $n_k = 0, 1, 2, \dots$, and their total particle number is not conserved because walls emit and absorb quanta freely. Minimizing Helmholtz free energy with respect to $N$ fixes the chemical potential identically to zero ($\mu = 0$).

Summing the geometric series $z_k = \sum_{n=0}^\infty e^{-n \beta \hbar \omega_k} = (1 - e^{-\beta \hbar \omega_k})^{-1}$ yields the **Planck mean occupation number**:

$$\langle n(\omega) \rangle = \frac{1}{e^{\beta \hbar \omega} - 1}.$$

For electromagnetic radiation in a cavity with $2$ transverse polarizations and dispersion $\omega = c k$, the mode density per unit volume and angular frequency is $g(\omega) = \omega^2 / (\pi^2 c^3)$, yielding **Planck's spectral energy density**:

$$u(\omega, T) = \frac{\hbar}{\pi^2 c^3} \frac{\omega^3}{e^{\hbar \omega / (k_B T)} - 1}, \qquad u(\lambda, T) = \frac{8\pi h c}{\lambda^5 \left(e^{h c / (\lambda k_B T)} - 1\right)}.$$

## 2. Wien Displacement, Stefan-Boltzmann Law, and Radiation Pressure

Setting $\partial u(\lambda, T)/\partial \lambda = 0$ locates the wavelength peak $\lambda_{\text{peak}} T = b_{\text{Wien}} \approx 2.89777 \times 10^{-3}\text{ m}\cdot\text{K}$ (corresponding to $x = hc / (\lambda k_B T) \approx 4.96511$). Integrating $u(\omega, T)$ over all frequencies using $\int_0^\infty \frac{x^3 dx}{e^x - 1} = \frac{\pi^4}{15}$ produces the total energy density and hemispherical emitted flux (**Stefan-Boltzmann law**):

$$u_{\text{tot}}(T) = a_{\text{rad}} T^4 = \frac{\pi^2 k_B^4}{15 (\hbar c)^3} T^4, \qquad j^\star = \frac{c}{4} u_{\text{tot}} = \sigma_{\text{SB}} T^4,$$

where $a_{\text{rad}} = 7.56573 \times 10^{-16}\text{ J/(m}^3\cdot\text{K}^4)$ and $\sigma_{\text{SB}} = 5.67037 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4)$. Because photons are ultrarelativistic ($\epsilon = p c$), radiation pressure is $P = \frac{1}{3} u_{\text{tot}}$ and photon gas entropy is $S = \frac{4}{3} a_{\text{rad}} V T^3$, remaining proportional to $T^3$ and non-singular as $T \to 0$.

## 3. Debye Phonon Spectrum and the $T^3$ Heat-Capacity Law

Unlike Einstein's single-frequency oscillator model, the **Debye model** treats coupled crystal vibrations as collective acoustic sound waves ($1$ longitudinal + $2$ transverse branches) with linear dispersion $\omega = v_s k$ truncated at a cutoff **Debye frequency** $\omega_D$ (or **Debye temperature** $\Theta_D = \hbar \omega_D / k_B$) chosen so the total number of modes equals $3N$. Integrating $\hbar \omega \langle n(\omega) \rangle$ up to $\omega_D$ gives:

$$U_{\text{Debye}}(T) = 9 N k_B T \left(\frac{T}{\Theta_D}\right)^3 \int_0^{\Theta_D / T} \frac{x^3 dx}{e^x - 1}.$$

Two asymptotic regimes govern crystalline lattice heat capacity:
- **High-temperature Dulong-Petit limit ($T \gg \Theta_D$):** Expanding $e^x - 1 \approx x$ recovers $C_V \to 3 N k_B = 3 R$ per mole of atoms.
- **Low-temperature Debye $T^3$ limit ($T \ll \Theta_D$):** Extending the upper limit to $\infty$ yields $\int_0^\infty \frac{x^3 dx}{e^x - 1} = \frac{\pi^4}{15}$ and:

$$C_{V,\text{Debye}}(T) \approx \frac{12\pi^4}{5} N k_B \left(\frac{T}{\Theta_D}\right)^3 = 233.785\,R\,\left(\frac{T}{\Theta_D}\right)^3 \quad [\text{per mole}].$$

## 4. Worked Example: Cavity Radiance and Cryogenic Debye Heat Capacity

Consider a blackbody cavity of volume $V = 2.00 \times 10^{-4}\text{ m}^3$ at $T_{\text{cav}} = 1500\text{ K}$, and separately $1.00\text{ mol}$ of an insulating synthetic crystal with $\Theta_D = 300\text{ K}$ at $T = 10.0\text{ K}$:

1. **Wien peak and total cavity energy:**
   $$\lambda_{\text{peak}} = \frac{2.89777 \times 10^{-3}}{1500} = 1.9318 \times 10^{-6}\text{ m} = 1.932\text{ }\mu\text{m},$$
   $$U_{\text{rad}} = a_{\text{rad}} V T_{\text{cav}}^4 = (7.56573 \times 10^{-16})(2.00 \times 10^{-4})(1500)^4 = 7.6603 \times 10^{-7}\text{ J}.$$
2. **Low-$T$ Debye molar heat capacity ($T / \Theta_D = 10.0 / 300 = 1/30$):**
   $$C_{V,\text{Debye}} = \frac{12\pi^4}{5} (8.31446) \left(\frac{1}{30}\right)^3 = \frac{1943.79}{27000} = 0.07199\text{ J/(mol}\cdot\text{K)}.$$

## 5. Model Assumptions and Scope Boundaries

Planck's cavity equations assume an ideal optically thick blackbody emitter ($\epsilon = 1$) in thermal equilibrium with cavity walls much larger than $\lambda_{\text{peak}}$. The Debye model replaces discrete Brillouin-zone dispersion and optical phonon branches with an isotropic linear acoustic spectrum and a spherical cutoff; it accurately captures the universal $T^3$ lattice scaling at $T \lesssim \Theta_D / 20$ but omits electronic contributions ($\propto T$) in metals and magnetic excitations. All numbers above are synthetic teaching inputs without instrument calibration claims.
