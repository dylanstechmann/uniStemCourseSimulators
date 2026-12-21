# Bose-Einstein Photon Gas, Planck Blackbody Spectrum, and Debye Phonon Heat Capacity

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Non-Conserved Bosons and Zero Chemical Potential

Thermal electromagnetic radiation inside a heated cavity (photons) and quantized collective elastic vibrations inside a crystal (phonons) represent the two canonical massless-like bosonic gases of statistical physics. Both obey Bose–Einstein statistics with unrestricted integer occupation numbers $n_{\mathbf{k},\alpha} \in \{0, 1, 2, \dots\}$ per normal mode $(\mathbf{k}, \alpha)$, and neither conserves total particle number: cavity walls freely emit and absorb photons, while anharmonic lattice couplings create and annihilate phonons to maintain thermal equilibrium at fixed temperature $T$ and volume $V$.

Minimizing the Helmholtz free energy $F(T, V, N)$ with respect to the unconstrained equilibrium boson count $N$ imposes:

$$\mu = \left(\frac{\partial F}{\partial N}\right)_{T,V} = 0.$$

Setting $\mu = 0$ in the Bose–Einstein occupation derived in Module 4 yields the universal **Planck distribution** for every normal mode of angular frequency $\omega$:

$$\langle n(\omega) \rangle = \frac{1}{e^{\beta\hbar\omega} - 1}, \qquad \beta \equiv \frac{1}{k_B T}.$$

Combining this single-mode occupation with exact 3D wavevector mode counting resolves both the classical Rayleigh–Jeans ultraviolet catastrophe for blackbody radiation and the low-temperature failure of the Einstein solid model for crystalline heat capacity.

## 2. First-Principles Derivation: 3D Mode Density, Planck Radiance, Stefan–Boltzmann Integration, and Debye Phonons

### 2.1 3D Electromagnetic Cavity Mode Density and Planck Spectral Radiance

Consider electromagnetic standing waves inside a cubic cavity of side length $L$ and volume $V = L^3$. Imposing periodic (or vanishing-wall) boundary conditions quantizes wavevectors on a cubic reciprocal lattice with spacing $\Delta k_i = \frac{2\pi}{L}$ (periodic, $k_i \in \frac{2\pi}{L}\mathbb{Z}$) or $\Delta k_i = \frac{\pi}{L}$ (standing waves in the positive octant $k_i > 0$). Either boundary condition produces the identical asymptotic number of wavevector states per unit volume in spherical shell $[k, k+dk]$:

$$\frac{dN_{\mathbf{k}}}{V} = \frac{4\pi k^2\,dk}{(2\pi)^3} = \frac{k^2\,dk}{2\pi^2}.$$

Electromagnetic waves in vacuum have **two independent transverse polarizations** ($g_{\text{pol}} = 2$) and linear dispersion $\omega = c k$ ($dk = d\omega / c$). Multiplying by $g_{\text{pol}} = 2$ yields the exact **3D electromagnetic mode density** per unit angular frequency $g(\omega)$:

$$g(\omega)\,d\omega = 2 \cdot \frac{V}{2\pi^2}\left(\frac{\omega}{c}\right)^2 \frac{d\omega}{c} = \frac{V\,\omega^2}{\pi^2 c^3}\,d\omega.$$

Multiplying the mode density per unit volume $g(\omega)/V$ by the mean thermal energy per mode $\hbar\omega\,\langle n(\omega)\rangle$ (omitting the temperature-independent zero-point offset $\frac{1}{2}\hbar\omega$) gives **Planck's spectral energy density** in frequency and wavelength forms (via $|\,d\omega| = \frac{2\pi c}{\lambda^2} d\lambda$):

$$u(\omega, T) = \frac{\hbar}{\pi^2 c^3}\,\frac{\omega^3}{e^{\hbar\omega/(k_B T)} - 1}, \qquad u(\lambda, T) = \frac{8\pi h c}{\lambda^5\left(e^{hc/(\lambda k_B T)} - 1\right)}.$$

Notice the two classical limits embedded within $u(\omega, T)$:
- **Rayleigh–Jeans low-frequency limit ($\hbar\omega \ll k_B T$):** Expanding $e^{\beta\hbar\omega} - 1 \approx \beta\hbar\omega$ cancels $\hbar$ completely, giving $u_{\text{RJ}}(\omega, T) = \frac{\omega^2 k_B T}{\pi^2 c^3}$, which diverges quadratically as $\omega \to \infty$ (the classical **ultraviolet catastrophe**).
- **Wien high-frequency limit ($\hbar\omega \gg k_B T$):** Exponential Boltzmann suppression $u(\omega, T) \approx \frac{\hbar\omega^3}{\pi^2 c^3} e^{-\beta\hbar\omega}$ cuts off high-frequency modes cleanly. Differentiating $u(\lambda, T)$ with respect to $\lambda$ yields the transcendental peak condition $(5 - x)e^x = 5$ with root $x^* = \frac{hc}{\lambda_{\text{peak}} k_B T} \approx 4.965114$, giving **Wien's displacement law**:

$$\lambda_{\text{peak}}\,T = b_{\text{Wien}} = \frac{hc}{x^* k_B} = 2.89777 \times 10^{-3}\text{ m}\cdot\text{K}.$$

### 2.2 Exact Stefan–Boltzmann Integration via $\zeta(4) = \pi^4 / 90$ and Radiation Pressure

Integrating $u(\omega, T)$ over all frequencies $\omega \in [0, \infty)$ with the dimensionless substitution $x = \frac{\hbar\omega}{k_B T}$ ($d\omega = \frac{k_B T}{\hbar} dx$) yields the total electromagnetic energy density $u_{\text{tot}}(T)$:

$$u_{\text{tot}}(T) = \int_0^\infty u(\omega, T)\,d\omega = \frac{(k_B T)^4}{\pi^2 (\hbar c)^3}\int_0^\infty \frac{x^3}{e^x - 1}\,dx.$$

Evaluate the dimensionless Bose integral exactly by expanding $(e^x - 1)^{-1} = \sum_{m=1}^\infty e^{-mx}$ and integrating term by term using $\int_0^\infty x^3 e^{-mx}\,dx = \frac{\Gamma(4)}{m^4} = \frac{6}{m^4}$:

$$\int_0^\infty \frac{x^3}{e^x - 1}\,dx = 6 \sum_{m=1}^\infty \frac{1}{m^4} = 6\,\zeta(4) = 6\left(\frac{\pi^4}{90}\right) = \frac{\pi^4}{15}.$$

Substituting $6\zeta(4) = \pi^4 / 15$ gives the exact radiation constant $a_{\text{rad}}$ and total energy density:

$$u_{\text{tot}}(T) = a_{\text{rad}}\,T^4, \qquad a_{\text{rad}} = \frac{\pi^2 k_B^4}{15 (\hbar c)^3} = 7.56573 \times 10^{-16}\text{ J/(m}^3\cdot\text{K}^4).$$

For isotropic cavity radiation exiting through a small aperture of unit area, photons moving at angle $\theta \in [0, \pi/2]$ to the surface normal carry normal velocity $c\cos\theta$ into solid angle $d\Omega = 2\pi\sin\theta\,d\theta$, giving the hemispherical **Stefan–Boltzmann radiant flux** $j^\star$:

$$j^\star = \frac{u_{\text{tot}}}{4\pi}\int_0^{\pi/2} (c\cos\theta)\,(2\pi\sin\theta\,d\theta) = \frac{c}{4}\,u_{\text{tot}} = \sigma_{\text{SB}}\,T^4, \qquad \sigma_{\text{SB}} = \frac{\pi^2 k_B^4}{60 \hbar^3 c^2} = 5.67037 \times 10^{-8}\text{ W/(m}^2\cdot\text{K}^4).$$

Similarly, computing the photon grand potential $\Phi_G = k_B T \int_0^\infty g(\omega)\ln\!\left(1 - e^{-\beta\hbar\omega}\right) d\omega$ and integrating by parts immediately proves the exact **ultrarelativistic equation of state** and photon entropy:

$$\Phi_G = -P V = -\frac{1}{3} U_{\text{rad}} \implies P = \frac{1}{3} u_{\text{tot}} = \frac{1}{3} a_{\text{rad}} T^4, \qquad S = -\left(\frac{\partial \Phi_G}{\partial T}\right)_V = \frac{4}{3} a_{\text{rad}} V T^3.$$

### 2.3 Debye Acoustic Phonon Dispersion, Mode Cutoff, and $T^3$ vs. Dulong–Petit Limits

Inside a crystalline solid of $N$ atoms in volume $V$ (atomic number density $n = N/V$), low-frequency elastic waves propagate along **three acoustic polarization branches** ($1$ longitudinal mode at speed $v_L$ and $2$ transverse modes at speed $v_T$). Defining an isotropic effective sound speed $v_s$ through the inverse-cube branch average $\frac{3}{v_s^3} = \frac{1}{v_L^3} + \frac{2}{v_T^3}$, the acoustic phonon mode density mirrors the photon derivation with $3$ polarizations instead of $2$:

$$g_{\text{ph}}(\omega)\,d\omega = \frac{3 V \omega^2}{2\pi^2 v_s^3}\,d\omega.$$

Unlike electromagnetic fields in vacuum, a discrete crystal of $N$ atoms has strictly $3N$ mechanical degrees of freedom. Debye replaced the true Brillouin zone by an isotropic sphere in $\mathbf{k}$-space truncated at a maximum **Debye cutoff frequency** $\omega_D$ chosen so that total mode count equals $3N$:

$$3N = \int_0^{\omega_D} \frac{3 V \omega^2}{2\pi^2 v_s^3}\,d\omega = \frac{V \omega_D^3}{2\pi^2 v_s^3} \implies \omega_D = v_s\left(6\pi^2 n\right)^{1/3}, \qquad \Theta_D \equiv \frac{\hbar\omega_D}{k_B} = \frac{\hbar v_s}{k_B}\left(6\pi^2 n\right)^{1/3}.$$

Notice that $g_{\text{ph}}(\omega) = 9N \omega^2 / \omega_D^3$ for $0 \le \omega \le \omega_D$. Substituting into $U_{\text{Debye}}(T) = \int_0^{\omega_D} \hbar\omega\,g_{\text{ph}}(\omega)\langle n(\omega)\rangle\,d\omega$ with $x = \hbar\omega/(k_B T)$ and upper limit $x_D = \Theta_D / T$ yields:

$$U_{\text{Debye}}(T) = 9 N k_B T \left(\frac{T}{\Theta_D}\right)^3 \int_0^{\Theta_D / T} \frac{x^3}{e^x - 1}\,dx.$$

Differentiating with respect to $T$ produces the general Debye heat capacity, which exhibits two celebrated asymptotic regimes:
1. **High-temperature Dulong–Petit limit ($T \gg \Theta_D$, $x_D \ll 1$):** Expanding $e^x - 1 \approx x$ inside the integral gives $\int_0^{x_D} x^2\,dx = \frac{1}{3} x_D^3 = \frac{1}{3}(\Theta_D/T)^3$, canceling $(T/\Theta_D)^3$ exactly to recover classical equipartition:
   $$U_{\text{Debye}}(T) \to 3 N k_B T, \qquad C_{V,\text{Debye}}(T) \to 3 N k_B = 3 R \quad (\text{per mole}).$$
2. **Low-temperature Debye $T^3$ law ($T \ll \Theta_D$, $x_D \to \infty$):** Extending the upper limit to $\infty$ introduces only exponentially small $\mathcal{O}(e^{-\Theta_D/T})$ error and reuses the exact Riemann zeta value $\int_0^\infty \frac{x^3 dx}{e^x - 1} = 6\zeta(4) = \frac{\pi^4}{15}$:
   $$U_{\text{Debye}}(T) \approx \frac{3\pi^4}{5} N k_B \frac{T^4}{\Theta_D^3} \implies C_{V,\text{Debye}}(T) = \left(\frac{\partial U_{\text{Debye}}}{\partial T}\right)_V \approx \frac{12\pi^4}{5} N k_B \left(\frac{T}{\Theta_D}\right)^3.$$

In $d$ spatial dimensions with linear dispersion $\omega \propto k$, the same phase-space scaling yields $C_V \propto T^d$ ($T^2$ in 2D graphene sheets, $T^1$ in 1D chains), proving how geometry governs cryogenic thermal scaling.

## 3. Quantitative Scaling & Regime Comparison Table

| Boson System / Regime | Mode Density $g(\omega)/V$ | Governing Energy / Heat Capacity | Dimensionless Parameter | Physical / Experimental Signature |
| --- | --- | --- | --- | --- |
| Blackbody cavity (all $T$) | $\frac{\omega^2}{\pi^2 c^3}$ ($2$ transverse) | $u_{\text{tot}} = a_{\text{rad}} T^4$, $P = \frac{1}{3} u_{\text{tot}}$, $C_V \propto V T^3$ | $x = \hbar\omega/(k_B T)$ | Unbounded $\omega$; universal $T^4$ radiance and Wien shift |
| Rayleigh–Jeans tail | $\frac{\omega^2}{\pi^2 c^3}$ | $u(\omega, T) \approx \frac{\omega^2 k_B T}{\pi^2 c^3}$ | $x \ll 1$ ($\lambda \gg hc/(k_B T)$) | Valid for radio/microwave; UV divergence if uncutoff |
| Low-$T$ Debye solid | $\frac{3\omega^2}{2\pi^2 v_s^3}$ ($3$ acoustic) | $C_V = \frac{12\pi^4}{5} R \left(\frac{T}{\Theta_D}\right)^3 = 233.79\,R\,(T/\Theta_D)^3$ | $T / \Theta_D \lesssim 0.05$ | Power-law $T^3$ decay; strictly beats Einstein exponential |
| High-$T$ Debye solid | Cutoff at $\omega_D = v_s(6\pi^2 n)^{1/3}$ | $C_V = 3 R\left[1 - \frac{1}{20}(\Theta_D/T)^2 + \cdots\right]$ | $T / \Theta_D \gtrsim 1$ | Saturates smoothly at Dulong–Petit $3R = 24.94\text{ J/(mol}\cdot\text{K)}$ |
| General $d$-D acoustic lattice | $g(\omega) \propto \omega^{d-1}$ | $C_V \propto (T/\Theta_D)^d$ as $T \to 0$ | $T \ll \Theta_D$ | 2D layers scale as $T^2$; 1D nanowires scale as $T^1$ |

## 4. Worked Example: Cavity Radiance, Debye $T^3$ Heat Capacity, and Acoustic Cutoff Temperature

Evaluate three quantitative benchmarks across synthetic photon and phonon models:

1. **Blackbody cavity peak wavelength, total energy, and radiation pressure ($V = 2.00 \times 10^{-4}\text{ m}^3$, $T_{\text{cav}} = 1500\text{ K}$):**
   $$\lambda_{\text{peak}} = \frac{2.89777 \times 10^{-3}\text{ m}\cdot\text{K}}{1500\text{ K}} = 1.9318 \times 10^{-6}\text{ m} = 1.932\ \mu\text{m},$$
   $$U_{\text{rad}} = a_{\text{rad}} V T_{\text{cav}}^4 = (7.56573 \times 10^{-16})(2.00 \times 10^{-4})(1500)^4 = 7.6603 \times 10^{-7}\text{ J},$$
   $$P_{\text{rad}} = \frac{U_{\text{rad}}}{3 V} = \frac{7.6603 \times 10^{-7}}{6.00 \times 10^{-4}} = 1.2767 \times 10^{-3}\text{ Pa} = 1.277\text{ mPa}.$$
2. **Low-$T$ Debye molar heat capacity ($1.00\text{ mol}$ insulator, $\Theta_D = 300\text{ K}$, $T = 10.0\text{ K}$):**
   With $T/\Theta_D = 1/30$:
   $$C_{V,\text{Debye}} = \frac{12\pi^4}{5}(8.31446)\left(\frac{1}{30}\right)^3 = \frac{1943.79}{27000} = 0.07199\text{ J/(mol}\cdot\text{K)}.$$
3. **Debye temperature from 3D acoustic mode counting ($n = 5.00 \times 10^{28}\text{ m}^{-3}$, $v_s = 3200\text{ m/s}$):**
   Computing the spherical cutoff wavevector $k_D = (6\pi^2 n)^{1/3} = (6\pi^2 \times 5.00 \times 10^{28})^{1/3} = 1.4360 \times 10^{10}\text{ m}^{-1}$ gives $\omega_D = v_s k_D = 4.5951 \times 10^{13}\text{ rad/s}$ and:
   $$\Theta_D = \frac{\hbar \omega_D}{k_B} = \frac{(1.054572 \times 10^{-34})(4.5951 \times 10^{13})}{1.380649 \times 10^{-23}} = 350.98\text{ K}.$$

## 5. Model Breakdown & Experimental Confounders

1. **Optical phonon branches and Brillouin-zone curvature:** Polyatomic crystals with $p \ge 2$ atoms per primitive cell possess $3$ acoustic branches plus $3(p - 1)$ high-frequency **optical branches** that do not vanish as $k \to 0$. Moreover, real acoustic dispersion curves $\omega(k)$ flatten near Brillouin-zone boundaries (Van Hove singularities), making an empirically fitted $\Theta_D(T)$ vary by $10\text{–}30\%$ between $T \ll \Theta_D$ and intermediate temperatures.
2. **Electronic and magnetic cryogenic heat-capacity confounders:** In metals, the linear-in-$T$ Sommerfeld electronic heat capacity $\gamma_e T$ dominates over Debye $\beta_{\text{ph}} T^3$ below a few kelvin (requiring $C_V/T$ vs. $T^2$ plots to separate them), while ferromagnetic magnons contribute a $T^{3/2}$ term and trace paramagnetic impurities add low-$T$ Schottky peaks.
3. **Non-blackbody emissivity and cavity finite-size cutoffs:** Real emitters exhibit frequency- and angle-dependent emissivity $\epsilon(\omega, \theta) < 1$ (gray-body or selective spectral lines), and microcavities whose dimensions approach $\lambda_{\text{peak}}$ violate the continuous mode-density approximation $g(\omega) \propto \omega^2$, producing discrete Casimir/Purcell mode shifts.
4. **High-temperature anharmonicity and $C_P - C_V$ thermal expansion:** Above $\Theta_D$, anharmonic lattice terms allow $C_P$ to climb steadily past $3R$ via $C_P - C_V = T V \alpha_V^2 / \kappa_T$, confounding direct comparison to constant-volume Dulong–Petit predictions.

*Scope boundary:* All cavity volumes, acoustic speeds, and Debye temperatures above are synthetic pedagogical models without experimental radiometry calibration, pyrometer metrology, or cryostat hardware certification claims.
