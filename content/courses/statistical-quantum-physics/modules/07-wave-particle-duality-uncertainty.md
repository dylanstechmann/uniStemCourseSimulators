# Wave-Particle Duality, Compton Scattering, de Broglie Waves, and Uncertainty

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Photons, Relativistic Compton Kinematics, and Matter Waves

Early twentieth-century spectroscopy and scattering experiments broke the classical dichotomy between localized particles and continuous waves. In the **photoelectric effect**, monochromatic light of frequency $\nu$ ejects electrons instantaneously whenever $\nu > \nu_0 = \phi / h$, independent of intensity, with maximum kinetic energy $K_{\max} = h\nu - \phi$ (where $\phi$ is the surface work function). Einstein's photon postulate assigns every electromagnetic mode discrete energy $E = h\nu = \hbar\omega$ and momentum $p = E/c = h/\lambda = \hbar k$.

Direct confirmation of photon momentum arises in **Compton scattering** of a photon off a stationary free electron of rest mass $m_e$. Conserving relativistic energy $E_\gamma + m_e c^2 = E'_\gamma + \sqrt{(p_e c)^2 + (m_e c^2)^2}$ and vector momentum $\mathbf{p}_\gamma = \mathbf{p}'_\gamma + \mathbf{p}_e$ across scattering angle $\theta$ eliminates $p_e$ to yield the wavelength shift independent of incident $\lambda$:

$$\Delta\lambda = \lambda' - \lambda = \lambda_C\,(1 - \cos\theta), \qquad \lambda_C \equiv \frac{h}{m_e c} = 2.42631 \times 10^{-12}\text{ m} = 2.42631\text{ pm},$$

with maximum recoil energy transfer at backscattering ($\theta = 180^\circ$, $\Delta\lambda = 2\lambda_C$). De Broglie symmetrically attributed wave properties $\lambda = h/p$ and $\omega = E/\hbar$ to massive particles, establishing the wave-mechanical foundation for wavepackets, dispersion broadening, and intrinsic quantum uncertainty.

## 2. First-Principles Derivation: Phase vs. Group Velocity, Gaussian Wavepacket Dispersion, and Heisenberg Uncertainty

### 2.1 Matter-Wave Dispersion, Phase Velocity, and Group Velocity

A single monochromatic de Broglie plane wave $e^{i(kx - \omega t)}$ extends uniformly over all space and cannot represent a localized particle. Instead, construct a localized 1D **wavepacket** via a Fourier superposition over wavenumbers $k$ concentrated tightly around a carrier wavenumber $k_0$:

$$\psi(x, t) = \frac{1}{\sqrt{2\pi}} \int_{-\infty}^{\infty} \phi(k)\,e^{i\left[k x - \omega(k) t\right]}\,dk.$$

Expand the dispersion relation $\omega(k)$ in a Taylor series around $k_0$:

$$\omega(k) = \omega(k_0) + \left.\frac{d\omega}{dk}\right|_{k_0} (k - k_0) + \frac{1}{2}\left.\frac{d^2\omega}{dk^2}\right|_{k_0} (k - k_0)^2 + \cdots$$

Keeping the linear term pulls out the carrier phase factor $e^{i(k_0 x - \omega_0 t)}$ (whose constant-phase crests travel at the **phase velocity** $v_p = \omega(k_0)/k_0$), leaving the modulating envelope evaluated at $x - \omega'(k_0) t$:

$$\psi(x, t) \approx e^{i(k_0 x - \omega_0 t)}\,\frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty} \phi(k)\,e^{i(k - k_0)\left(x - v_g t\right)}\,dk = e^{i(k_0 x - \omega_0 t)}\,\psi_{\text{env}}(x - v_g t, 0),$$

where the **group velocity** $v_g \equiv \left.\frac{d\omega}{dk}\right|_{k_0}$ tracks the envelope centroid. For a non-relativistic free particle of mass $m$, $E = \frac{p^2}{2m}$ gives quadratic dispersion $\omega(k) = \frac{\hbar k^2}{2m}$, so:

$$v_p = \frac{\omega}{k} = \frac{\hbar k}{2m} = \frac{p}{2m}, \qquad v_g = \frac{d\omega}{dk} = \frac{\hbar k}{m} = \frac{p}{m} = v_{\text{classical}} = 2 v_p.$$

Remarkably, even for relativistic dispersion $\omega(k) = \sqrt{c^2 k^2 + (mc^2/\hbar)^2}$, $v_p = E/p > c$ exceeds light speed while $v_g = d\omega/dk = p c^2 / E = v_{\text{classical}} < c$ matches the physical particle velocity exactly.

### 2.2 Exact Free-Particle Gaussian Wavepacket Dispersion Broadening

Because the non-relativistic dispersion curvature $\frac{d^2\omega}{dk^2} = \frac{\hbar}{m} \neq 0$ is nonzero, higher-$k$ Fourier components outrun lower-$k$ components, inevitably broadening any localized free wavepacket. Consider an initially real, normalized minimum-uncertainty Gaussian packet centered at $x = 0$ with carrier momentum $p_0 = \hbar k_0$ and initial spatial standard deviation $\sigma_0 \equiv \sigma_x(0)$:

$$\psi(x, 0) = \left(2\pi\sigma_0^2\right)^{-1/4} \exp\!\left(-\frac{x^2}{4\sigma_0^2} + i k_0 x\right).$$

Taking its exact Fourier transform $\phi(k) = \frac{1}{\sqrt{2\pi}}\int_{-\infty}^{\infty} \psi(x, 0) e^{-ikx}\,dx$ via Gaussian completion of the square gives a Gaussian in $k$-space with width $\sigma_k = 1/(2\sigma_0)$:

$$\phi(k) = \left(\frac{2\sigma_0^2}{\pi}\right)^{1/4} \exp\!\left(-\sigma_0^2 (k - k_0)^2\right).$$

Each plane-wave component evolves under the free Schrödinger propagator by multiplying $\phi(k)$ by $e^{-i\omega(k)t} = \exp\!\left(-i\frac{\hbar k^2}{2m}t\right)$. Transforming back to position space requires a Gaussian integral with complex variance parameter $\alpha(t) \equiv \sigma_0^2 + i\frac{\hbar t}{2m}$:

$$\psi(x, t) = \frac{1}{\sqrt{2\pi}}\left(\frac{2\sigma_0^2}{\pi}\right)^{1/4} \int_{-\infty}^{\infty} \exp\!\left[-\alpha(t)(k - k_0)^2 + i(k - k_0)(x - v_g t) + i(k_0 x - \omega_0 t)\right] dk.$$

Evaluating the Gaussian integral $\int_{-\infty}^\infty e^{-\alpha u^2 + i u y}\,du = \sqrt{\pi/\alpha}\,e^{-y^2/(4\alpha)}$ and taking the squared modulus $|\psi(x, t)|^2$ (using $\operatorname{Re}(1/\alpha) = \frac{\sigma_0^2}{|\alpha|^2} = \frac{\sigma_0^2}{\sigma_0^4 + (\hbar t / (2m))^2}$) yields an exact normalized Gaussian at every time $t$:

$$|\psi(x, t)|^2 = \frac{1}{\sqrt{2\pi\,\sigma_x(t)^2}}\exp\!\left(-\frac{(x - v_g t)^2}{2\sigma_x(t)^2}\right),$$

whose spatial standard deviation broadens hyperbolically according to:

$$\sigma_x(t) = \sigma_0\sqrt{1 + \left(\frac{\hbar t}{2 m \sigma_0^2}\right)^2} = \sigma_0\sqrt{1 + \left(\frac{t}{\tau_{\text{spread}}}\right)^2}, \qquad \tau_{\text{spread}} \equiv \frac{2 m \sigma_0^2}{\hbar}.$$

Notice the clean physical interpretation at long times ($t \gg \tau_{\text{spread}}$): $\sigma_x(t) \approx \frac{\hbar t}{2 m \sigma_0} = \frac{\sigma_p}{m} t = \sigma_v\,t$, showing that asymptotic quantum spreading is driven directly by the initial velocity spread $\sigma_v = \sigma_p / m$ demanded by the uncertainty principle! Meanwhile $|\phi(k, t)|^2 = |\phi(k, 0)|^2$ stays strictly constant, so $\sigma_p$ never changes while $\sigma_x(t)\sigma_p$ grows above $\hbar/2$ as the packet develops a quadratic position-dependent phase chirp.

### 2.3 Operator Robertson Proof and Fourier Minimum of Heisenberg Uncertainty

Let $\hat{A}$ and $\hat{B}$ be arbitrary Hermitian operators, and define shifted fluctuation operators $\Delta\hat{A} \equiv \hat{A} - \langle\hat{A}\rangle$ and $\Delta\hat{B} \equiv \hat{B} - \langle\hat{B}\rangle$, so variances are squared norms $\sigma_A^2 = \|\Delta\hat{A}|\psi\rangle\|^2$ and $\sigma_B^2 = \|\Delta\hat{B}|\psi\rangle\|^2$. Applying the **Cauchy–Schwarz inequality** in Hilbert space gives:

$$\sigma_A^2 \sigma_B^2 = \langle f|f\rangle\langle g|g\rangle \ge |\langle f|g\rangle|^2, \qquad |f\rangle \equiv \Delta\hat{A}|\psi\rangle,\ |g\rangle \equiv \Delta\hat{B}|\psi\rangle.$$

Decomposing the product $\Delta\hat{A}\Delta\hat{B} = \frac{1}{2}\{\Delta\hat{A}, \Delta\hat{B}\} + \frac{1}{2}[\Delta\hat{A}, \Delta\hat{B}]$ into a Hermitian anticommutator (real expectation value) and an anti-Hermitian commutator (purely imaginary expectation value) gives $|\langle f|g\rangle|^2 = \left(\frac{1}{2}\langle\{\Delta\hat{A}, \Delta\hat{B}\}\rangle\right)^2 + \left(\frac{1}{2i}\langle[\hat{A}, \hat{B}]\rangle\right)^2$. Dropping the non-negative anticommutator square proves **Robertson's uncertainty inequality**:

$$\sigma_A\,\sigma_B \ge \frac{1}{2}\left|\langle[\hat{A}, \hat{B}]\rangle\right|.$$

Substituting the canonical commutator $[\hat{x}, \hat{p}] = i\hbar$ ($\hat{p} = -i\hbar\frac{d}{dx}$) yields the **Heisenberg uncertainty principle**:

$$\sigma_x\,\sigma_p \ge \frac{\hbar}{2}.$$

Equality holds **if and only if** two conditions vanish simultaneously: (i) Cauchy–Schwarz collinearity $|g\rangle = \lambda |f\rangle$, and (ii) vanishing covariance $\langle\{\Delta\hat{x}, \Delta\hat{p}\}\rangle = 0$ (forcing $\lambda = -i\gamma$ purely imaginary with $\gamma > 0$). Solving $\left(-i\hbar\frac{d}{dx} - \langle p\rangle\right)\psi(x) = -i\gamma(x - \langle x\rangle)\psi(x)$ integrates uniquely to the **minimum-uncertainty Gaussian wavepacket** $\psi(x) \propto \exp\!\left[-\frac{(x - \langle x\rangle)^2}{4\sigma_0^2} + \frac{i\langle p\rangle x}{\hbar}\right]$ with $\sigma_0^2 = \frac{\hbar}{2\gamma}$ and $\sigma_p = \frac{\hbar}{2\sigma_0}$. Any non-Gaussian profile (such as a boxcar or Lorentzian) strictly exceeds $\hbar/2$.

## 3. Quantitative Scaling & Regime Comparison Table

| Wave–Particle Regime | Governing Relation | Characteristic Scale | Validity Condition | Breakdown / Crossover Signature |
| --- | --- | --- | --- | --- |
| Photoelectric emission | $K_{\max} = h\nu - \phi$ | Threshold $\lambda_0 = hc/\phi$ | Single-photon weak-field limit | Multiphoton ionization in ultraintense lasers |
| Free-electron Compton shift | $\Delta\lambda = \lambda_C(1 - \cos\theta)$ | $\lambda_C = 2.4263\text{ pm}$ | $E_\gamma \gg E_{\text{bind}}$ (X-ray/$\gamma$-ray) | Coherent Rayleigh scattering when $E_\gamma \lesssim E_{\text{bind}}$ |
| Non-relativistic de Broglie | $\lambda_{\text{dB}} = h/\sqrt{2 m K}$ | $v_g = p/m = 2 v_p$ | $K \ll m c^2$ ($K \ll 511\text{ keV}$ for $e^-$) | Relativistic $p = \sqrt{K^2 + 2Km c^2}/c$ required |
| Free Gaussian dispersion | $\sigma_x(t) = \sigma_0\sqrt{1 + (t/\tau)^2}$ | $\tau_{\text{spread}} = \frac{2m\sigma_0^2}{\hbar}$ | Free particle ($V = 0$); minimum initial $\sigma_x\sigma_p = \hbar/2$ | Confining potential or external chirp alters spreading |
| Heisenberg / Robertson bound | $\sigma_A\sigma_B \ge \frac{1}{2}|\langle[\hat{A}, \hat{B}]\rangle|$ | $\sigma_x\sigma_p \ge \hbar/2$ | All normalized Hilbert states | Energy–time $\Delta E\,\Delta t \ge \hbar/2$ is dynamical, not operator commutator |

## 4. Worked Example: Compton Shift, de Broglie Wavelength, and Gaussian Dispersion Broadening

Evaluate three linked wave-particle problems using CODATA constants:

1. **Compton scattering at $\theta = 90^\circ$ ($\lambda = 0.0500\text{ nm} = 50.00\text{ pm}$):**
   $$\Delta\lambda = \lambda_C(1 - \cos 90^\circ) = 2.42631\text{ pm}, \qquad \lambda' = 50.000 + 2.42631 = 52.4263\text{ pm}.$$
   Incident photon energy is $E_\gamma = hc/\lambda = 24.797\text{ keV}$, scattered energy is $E'_\gamma = hc/\lambda' = 23.649\text{ keV}$, transferring $1.148\text{ keV}$ kinetic energy to the recoil electron.
2. **Non-relativistic electron de Broglie wavelength ($K = 150\text{ eV} = 2.4033 \times 10^{-17}\text{ J}$):**
   Since $K / (m_e c^2) = 2.94 \times 10^{-4} \ll 1$, non-relativistic kinematics is accurate to $0.015\%$:
   $$p = \sqrt{2 m_e K} = 6.6170 \times 10^{-24}\text{ kg}\cdot\text{m/s}, \qquad \lambda_{\text{dB}} = \frac{h}{p} = 0.10014\text{ nm}.$$
   With $\sigma_x(0) = 0.200\text{ nm}$, the minimum momentum spread is $\sigma_{p,\min} = \hbar/(2\sigma_x(0)) = 2.6364 \times 10^{-25}\text{ kg}\cdot\text{m/s}$ and spreading timescale is $\tau_{\text{spread}} = 2 m_e \sigma_0^2/\hbar = 0.6910\text{ fs}$.
3. **Free Gaussian wavepacket broadening ($\sigma_0 = 0.250\text{ nm}$ electron after $t = 2.00\text{ fs}$):**
   The characteristic spreading time is:
   $$\tau_{\text{spread}} = \frac{2(9.109384 \times 10^{-31})(2.50 \times 10^{-10})^2}{1.054572 \times 10^{-34}} = 1.0798 \times 10^{-15}\text{ s} = 1.080\text{ fs}.$$
   After $t = 2.00\text{ fs}$ ($t/\tau_{\text{spread}} = 1.8523$), the spatial standard deviation more than doubles:
   $$\sigma_x(2.00\text{ fs}) = 0.250\sqrt{1 + 1.8523^2} = 0.250\sqrt{4.4309} = 0.5262\text{ nm},$$
   showing how atomic-scale free electrons delocalize over femtosecond intervals.

## 5. Model Breakdown & Experimental Confounders

1. **Bound-electron Doppler broadening (Compton profile):** Real target electrons are bound in atomic or metallic orbitals with nonzero initial momentum distribution. Consequently, scattered X-rays show a Doppler-broadened Compton peak alongside an unshifted elastic Rayleigh peak when recoil energy does not overwhelm core-shell binding energy.
2. **Relativistic kinematics and Klein–Nishina cross sections:** For electron acceleration voltages above $\sim 20\text{ kV}$ (such as transmission electron microscopy), non-relativistic $\lambda = h/\sqrt{2m_e K}$ overestimates wavelength significantly; for high-energy photons ($E_\gamma \gtrsim m_e c^2$), scattering intensity shifts strongly forward via the QED Klein–Nishina formula and pair production opens above $1.022\text{ MeV}$.
3. **Decoherence vs. intrinsic uncertainty in interferometry:** Loss of matter-wave interference fringes in molecular or electron diffraction can stem either from quantum path entanglement (**which-way** environmental scattering) or from classical thermal momentum spread in the source—distinct mechanisms that must not be conflated with the fundamental $\sigma_x\sigma_p \ge \hbar/2$ bound.
4. **Energy–time relation vs. Robertson commutator:** Because time $t$ is a classical parameter rather than a Hermitian operator in non-relativistic quantum mechanics, $\Delta E\,\Delta t \ge \hbar/2$ (Mandelstam–Tamm bound) measures the minimum time $\tau_Q = \sigma_Q / |d\langle Q\rangle/dt|$ for an observable to shift by one standard deviation, not an operator commutator uncertainty.

*Scope boundary:* All photon wavelengths, electron kinetic energies, and wavepacket parameters above are synthetic conceptual exercises with no clinical X-ray imaging, radiation dosimetry, or electron-microscopy instrument calibration claims.
