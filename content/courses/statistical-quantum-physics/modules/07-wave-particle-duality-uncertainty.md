# Wave-Particle Duality, Compton Scattering, de Broglie Waves, and Uncertainty

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Photons, Photoelectric Thresholds, and Compton Kinematics

Classical electrodynamics treated light strictly as a continuous wave, failing to explain why photoemission exhibits an instantaneous frequency threshold $\nu_0$ independent of intensity. Einstein's photon hypothesis quantizes electromagnetic field energy in packets $E = h\nu = \hbar\omega$ and momentum $p = h/\lambda = \hbar k$, yielding the photoelectric maximum kinetic energy $K_{\max} = h\nu - \phi$, where $\phi$ is the material work function.

Confirming photon momentum directly requires relativistic elastic scattering of a photon off a stationary free electron (**Compton scattering**). Conserving four-momentum $(E/c, \mathbf{p})$ across scattering angle $\theta$ produces the wavelength shift independent of incident wavelength:

$$\Delta\lambda = \lambda' - \lambda = \lambda_C (1 - \cos\theta), \qquad \lambda_C \equiv \frac{h}{m_e c} = 2.42631 \times 10^{-12}\text{ m} = 2.42631\text{ pm},$$

where $\lambda_C$ is the **electron Compton wavelength**. Notice that maximum energy transfer to the electron occurs at backscattering ($\theta = 180^\circ$, $\Delta\lambda = 2\lambda_C$).

## 2. de Broglie Matter Waves, Wave Packets, and Dispersion

De Broglie extended wave-particle duality symmetrically to massive particles via $\lambda = h/p$ and $\omega = E/\hbar$. For non-relativistic kinetic energy $K = p^2 / (2m)$ (or relativistic total energy $E = \sqrt{(pc)^2 + (m c^2)^2}$), matter waves exhibit dispersion $\omega(k) = \hbar k^2 / (2m)$. A localized particle corresponds to a Fourier superposition (**wave packet**) $\psi(x, 0) = \frac{1}{\sqrt{2\pi}} \int \phi(k) e^{i k x} dk$. Its envelope propagates at the **group velocity** rather than the phase velocity $v_p = \omega/k$:

$$v_g = \left.\frac{d\omega}{dk}\right|_{k_0} = \frac{\hbar k_0}{m} = \frac{p_0}{m} = v_{\text{particle}}.$$

Because $d^2\omega/dk^2 = \hbar/m \neq 0$, a free-particle Gaussian wave packet of initial position standard deviation $\sigma_x(0)$ spreads over time according to:

$$\sigma_x(t) = \sigma_x(0)\sqrt{1 + \left(\frac{\hbar t}{2 m \sigma_x(0)^2}\right)^2}.$$

## 3. Fourier Reciprocity and the Heisenberg Uncertainty Principle

In wave mechanics, position space $\psi(x)$ and momentum space $\phi(p)$ form a Fourier transform pair. Any localized wave packet of spatial width $\Delta x$ necessarily spans a momentum spread $\Delta p$ obeying the **Heisenberg uncertainty inequality** (for standard deviations $\sigma_x = \sqrt{\langle x^2\rangle - \langle x\rangle^2}$ and $\sigma_p = \sqrt{\langle p^2\rangle - \langle p\rangle^2}$):

$$\sigma_x\,\sigma_p \ge \frac{\hbar}{2},$$

with equality achieved uniquely by a minimum-uncertainty Gaussian packet. More generally, for any pair of Hermitian operators $\hat{A}, \hat{B}$, Robertson's uncertainty relation states $\sigma_A \sigma_B \ge \frac{1}{2}|\langle [\hat{A}, \hat{B}] \rangle|$. Uncertainty is therefore an intrinsic property of quantum states rather than a limit of imperfect classical instruments.

## 4. Worked Example: Compton Shift, de Broglie Wavelength, and Wave-Packet Spreading

Consider an X-ray photon of initial wavelength $\lambda = 0.0500\text{ nm}$ ($50.0\text{ pm}$) Compton-scattering at $\theta = 90^\circ$ off a free electron, and separately a non-relativistic electron accelerated from rest through $\Delta V = 150\text{ V}$ localized initially to $\sigma_x(0) = 0.200\text{ nm}$:

1. **Compton scattered wavelength and photon energy loss:**
   $$\Delta\lambda = \lambda_C(1 - \cos 90^\circ) = 2.42631\text{ pm}, \qquad \lambda' = 50.000 + 2.42631 = 52.4263\text{ pm}.$$
   Incident photon energy is $E_\gamma = hc/\lambda = 24.797\text{ keV}$, and scattered energy is $E'_\gamma = hc/\lambda' = 23.649\text{ keV}$, transferring $1.148\text{ keV}$ to the recoil electron.
2. **Electron de Broglie wavelength at $K = 150\text{ eV} = 2.4033 \times 10^{-17}\text{ J}$:**
   $$p = \sqrt{2 m_e K} = \sqrt{2(9.10938 \times 10^{-31})(2.4033 \times 10^{-17})} = 6.6170 \times 10^{-24}\text{ kg}\cdot\text{m/s},$$
   $$\lambda_{\text{dB}} = \frac{h}{p} = \frac{6.62607 \times 10^{-34}}{6.6170 \times 10^{-24}} = 1.0014 \times 10^{-10}\text{ m} = 0.1001\text{ nm}.$$
3. **Minimum momentum spread and characteristic spreading time:**
   $$\sigma_{p,\min} = \frac{\hbar}{2\sigma_x(0)} = \frac{1.054572 \times 10^{-34}}{2(2.00 \times 10^{-10})} = 2.6364 \times 10^{-25}\text{ kg}\cdot\text{m/s},$$
   with spreading timescale $\tau_{\text{spread}} = \frac{2 m_e \sigma_x(0)^2}{\hbar} = 6.910 \times 10^{-16}\text{ s}$.

## 5. Model Assumptions and Scope Boundaries

Compton's free-electron formula assumes target binding energy is negligible compared with photon recoil energy (otherwise coherent Rayleigh scattering off the entire atom dominates). Non-relativistic de Broglie formulas $\lambda = h/\sqrt{2 m K}$ require $K \ll m c^2$; at high voltages relativistic kinematics $p = \sqrt{K^2 + 2 K m c^2}/c$ is mandatory. All numerical problems above are synthetic conceptual exercises with no clinical X-ray dosimetry or imaging instrumentation guidance.
