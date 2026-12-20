# Quantum Harmonic Oscillator, Ladder Operators, and Coherent States

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Ubiquity of Harmonic Quantization

Any smooth potential energy curve $V(x)$ expanded around a stable equilibrium minimum $x_{\text{eq}}$ obeys $V(x) = V(x_{\text{eq}}) + \frac{1}{2} V''(x_{\text{eq}})(x - x_{\text{eq}})^2 + \mathcal{O}((x - x_{\text{eq}})^3)$. Defining effective angular frequency $\omega = \sqrt{V''(x_{\text{eq}})/m}$, the **1D quantum harmonic oscillator (QHO)** Hamiltonian is:

$$\hat{H} = \frac{\hat{p}^2}{2m} + \frac{1}{2} m\omega^2 \hat{x}^2, \qquad [\hat{x}, \hat{p}] = i\hbar.$$

Beyond small-amplitude molecular bond vibrations and crystalline normal modes (phonons), the identical quadratic operator algebra governs single modes of the quantized electromagnetic field (photons), superconducting LC microwave resonators, and ion-trap motional states. Rather than solving the Hermite differential equation by Frobenius power series, Paul Dirac introduced an elegant algebraic factorization in terms of **creation and annihilation ladder operators** that yields the exact energy spectrum, normalized eigenstates, virial moments, and minimum-uncertainty coherent states directly from $[\hat{x}, \hat{p}] = i\hbar$.

## 2. First-Principles Derivation: Dirac Ladder Algebra, Exact Eigenstates, and Coherent-State Oscillation

### 2.1 Algebraic Factorization via Dirac Ladder Operators

Factoring $u^2 + v^2 = (u - iv)(u + iv)$ for non-commuting operators introduces a commutator remainder. Define the dimensionless **annihilation** ($\hat{a}$) and **creation** ($\hat{a}^\dagger$) operators using the natural oscillator length scale $x_0 \equiv \sqrt{\hbar / (m\omega)}$:

$$\hat{a} \equiv \sqrt{\frac{m\omega}{2\hbar}}\left(\hat{x} + \frac{i\hat{p}}{m\omega}\right), \qquad \hat{a}^\dagger \equiv \sqrt{\frac{m\omega}{2\hbar}}\left(\hat{x} - \frac{i\hat{p}}{m\omega}\right).$$

Because $\hat{x}$ and $\hat{p}$ are Hermitian, $\hat{a}^\dagger$ is the exact Hermitian adjoint of $\hat{a}$. Computing their commutator directly from $[\hat{x}, \hat{p}] = i\hbar$ yields:

$$[\hat{a}, \hat{a}^\dagger] = \frac{m\omega}{2\hbar}\left[\hat{x} + \frac{i\hat{p}}{m\omega},\,\hat{x} - \frac{i\hat{p}}{m\omega}\right] = \frac{m\omega}{2\hbar}\left(-\frac{i}{m\omega}[\hat{x}, \hat{p}] + \frac{i}{m\omega}[\hat{p}, \hat{x}]\right) = \frac{-2i(i\hbar)}{2\hbar} = 1.$$

Evaluating the Hermitian **number operator** $\hat{N} \equiv \hat{a}^\dagger \hat{a}$ gives:

$$\hat{a}^\dagger \hat{a} = \frac{m\omega}{2\hbar}\left(\hat{x}^2 + \frac{\hat{p}^2}{m^2\omega^2} + \frac{i}{m\omega}[\hat{x}, \hat{p}]\right) = \frac{1}{\hbar\omega}\left(\frac{\hat{p}^2}{2m} + \frac{1}{2}m\omega^2 \hat{x}^2\right) - \frac{1}{2}.$$

Rearranging factorizes the Hamiltonian cleanly as:

$$\hat{H} = \hbar\omega\left(\hat{a}^\dagger \hat{a} + \frac{1}{2}\right) = \hbar\omega\left(\hat{N} + \frac{1}{2}\right).$$

Using $[\hat{A}\hat{B}, \hat{C}] = \hat{A}[\hat{B}, \hat{C}] + [\hat{A}, \hat{C}]\hat{B}$ establishes the fundamental stepping commutators:

$$[\hat{N}, \hat{a}] = -\hat{a}, \qquad [\hat{N}, \hat{a}^\dagger] = +\hat{a}^\dagger \implies [\hat{H}, \hat{a}] = -\hbar\omega\,\hat{a}, \qquad [\hat{H}, \hat{a}^\dagger] = +\hbar\omega\,\hat{a}^\dagger.$$

### 2.2 Exact Spectrum $E_n = \left(n + \frac{1}{2}\right)\hbar\omega$ and Normalized Fock Eigenstates

Suppose $|\nu\rangle$ is a normalized eigenstate of $\hat{N}$ with eigenvalue $\nu$ (energy $E = (\nu + \frac{1}{2})\hbar\omega$). Three algebraic facts uniquely determine the entire spectrum:

1. **Lower bound ($\nu \ge 0$):** Because $\nu = \langle\nu|\hat{a}^\dagger \hat{a}|\nu\rangle = \|\hat{a}|\nu\rangle\|^2 \ge 0$, no negative eigenvalue can exist, and $\nu = 0$ holds if and only if $\hat{a}|\nu\rangle = 0$.
2. **Stepping action:** Applying $\hat{N}$ to $\hat{a}|\nu\rangle$ and $\hat{a}^\dagger|\nu\rangle$ gives $\hat{N}(\hat{a}|\nu\rangle) = (\nu - 1)(\hat{a}|\nu\rangle)$ and $\hat{N}(\hat{a}^\dagger|\nu\rangle) = (\nu + 1)(\hat{a}^\dagger|\nu\rangle)$.
3. **Integer quantization:** Repeatedly applying $\hat{a}$ lowers $\nu$ by $1$ per step. To avoid violating $\nu \ge 0$, the downward chain **must terminate** on a unique ground state $|0\rangle$ obeying $\hat{a}|0\rangle = 0$, forcing $\nu = n \in \{0, 1, 2, \dots\}$ and:
   $$E_n = \hbar\omega\left(n + \frac{1}{2}\right), \qquad n = 0, 1, 2, \dots$$

Computing the squared norms $\|\hat{a}|n\rangle\|^2 = \langle n|\hat{a}^\dagger \hat{a}|n\rangle = n$ and $\|\hat{a}^\dagger|n\rangle\|^2 = \langle n|\hat{a}\hat{a}^\dagger|n\rangle = \langle n|(\hat{N} + 1)|n\rangle = n + 1$ fixes the normalization constants (choosing real positive phases):

$$\hat{a}|n\rangle = \sqrt{n}\,|n - 1\rangle, \qquad \hat{a}^\dagger|n\rangle = \sqrt{n + 1}\,|n + 1\rangle, \qquad |n\rangle = \frac{(\hat{a}^\dagger)^n}{\sqrt{n!}}|0\rangle.$$

In position representation ($\hat{p} = -i\hbar\frac{d}{dx}$), the ground-state annihilation condition $\hat{a}\psi_0(x) = 0$ reduces to a first-order separable ODE:

$$\left(x + \frac{\hbar}{m\omega}\frac{d}{dx}\right)\psi_0(x) = 0 \implies \psi_0(x) = \left(\frac{m\omega}{\pi\hbar}\right)^{1/4}\exp\!\left(-\frac{m\omega x^2}{2\hbar}\right).$$

Applying $\frac{(\hat{a}^\dagger)^n}{\sqrt{n!}}$ recursively generates all normalized Hermite–Gaussian wavefunctions $\psi_n(x) = \left(\frac{m\omega}{\pi\hbar}\right)^{1/4}\frac{1}{\sqrt{2^n n!}} H_n\!\left(\frac{x}{x_0}\right) e^{-x^2/(2x_0^2)}$.

Inverting the ladder definitions expresses $\hat{x} = \sqrt{\frac{\hbar}{2m\omega}}(\hat{a} + \hat{a}^\dagger)$ and $\hat{p} = i\sqrt{\frac{m\hbar\omega}{2}}(\hat{a}^\dagger - \hat{a})$, yielding all Fock-state expectation values without evaluating a single integral:

$$\langle n|\hat{x}|n\rangle = \langle n|\hat{p}|n\rangle = 0, \qquad \langle n|\hat{x}^2|n\rangle = \frac{\hbar}{2m\omega}(2n + 1), \qquad \langle n|\hat{p}^2|n\rangle = \frac{m\hbar\omega}{2}(2n + 1).$$

Consequently, every Fock state obeys the exact **quantum virial theorem** $\langle n|\hat{T}|n\rangle = \langle n|\hat{V}|n\rangle = \frac{1}{2}E_n$ and uncertainty product $\sigma_x^{(n)}\sigma_p^{(n)} = \left(n + \frac{1}{2}\right)\hbar$, saturating the Heisenberg bound $\hbar/2$ uniquely at $n = 0$.

### 2.3 Coherent States and Minimum-Uncertainty Classical Oscillation

Energy eigenstates $|n\rangle$ have strictly stationary centroids $\langle\hat{x}(t)\rangle = 0$, raising a natural question: which quantum state reproduces a classical oscillating pendulum? Glauber's **coherent state** $|\alpha\rangle$ is defined as the right eigenstate of the non-Hermitian annihilation operator $\hat{a}$ with arbitrary complex eigenvalue $\alpha = |\alpha|e^{i\phi_0} \in \mathbb{C}$:

$$\hat{a}|\alpha\rangle = \alpha|\alpha\rangle.$$

Expanding $|\alpha\rangle = \sum_{n=0}^\infty c_n |n\rangle$ and matching coefficients of $|n\rangle$ in $\sum_{n=1}^\infty c_n\sqrt{n}|n-1\rangle = \alpha\sum_{n=0}^\infty c_n |n\rangle$ yields the recursion $c_n = \frac{\alpha}{\sqrt{n}} c_{n-1} = \frac{\alpha^n}{\sqrt{n!}} c_0$. Enforcing $\sum_{n=0}^\infty |c_n|^2 = |c_0|^2 e^{|\alpha|^2} = 1$ gives the normalized Fock expansion with **Poissonian number distribution**:

$$|\alpha\rangle = e^{-|\alpha|^2/2}\sum_{n=0}^\infty \frac{\alpha^n}{\sqrt{n!}}|n\rangle, \qquad P(n) = |\langle n|\alpha\rangle|^2 = e^{-|\alpha|^2}\frac{|\alpha|^{2n}}{n!},$$

having mean excitation $\bar{n} = \langle\alpha|\hat{N}|\alpha\rangle = |\alpha|^2$, number standard deviation $\sigma_n = |\alpha| = \sqrt{\bar{n}}$, and mean energy $\langle\alpha|\hat{H}|\alpha\rangle = \hbar\omega\left(|\alpha|^2 + \frac{1}{2}\right)$.

Time evolution under $\hat{H}$ attaches $e^{-i(n + 1/2)\omega t}$ to each $|n\rangle$, which simply rotates $\alpha \mapsto \alpha(t) = \alpha e^{-i\omega t}$:

$$|\alpha(t)\rangle = e^{-i\omega t/2} e^{-|\alpha|^2/2}\sum_{n=0}^\infty \frac{\left(\alpha e^{-i\omega t}\right)^n}{\sqrt{n!}}|n\rangle = e^{-i\omega t/2}\,|\alpha e^{-i\omega t}\rangle.$$

A coherent state remains a coherent state forever! Evaluating expectations using $\hat{a}|\alpha(t)\rangle = \alpha(t)|\alpha(t)\rangle$ and $\langle\alpha(t)|\hat{a}^\dagger = \alpha^*(t)\langle\alpha(t)|$:

$$\langle\hat{x}(t)\rangle = \sqrt{\frac{\hbar}{2m\omega}}\left(\alpha(t) + \alpha^*(t)\right) = \sqrt{\frac{2\hbar}{m\omega}}\,|\alpha|\cos(\omega t - \phi_0),$$

$$\langle\hat{p}(t)\rangle = -m\omega\sqrt{\frac{2\hbar}{m\omega}}\,|\alpha|\sin(\omega t - \phi_0),$$

while computing $\langle\hat{x}^2\rangle - \langle\hat{x}\rangle^2$ and $\langle\hat{p}^2\rangle - \langle\hat{p}\rangle^2$ (putting $\hat{a}^\dagger$ to the left of $\hat{a}$ via $\hat{a}\hat{a}^\dagger = \hat{a}^\dagger\hat{a} + 1$) reveals **time-independent minimum-uncertainty widths** identical to the ground state:

$$\sigma_x(t) = \sqrt{\frac{\hbar}{2m\omega}}, \qquad \sigma_p(t) = \sqrt{\frac{m\hbar\omega}{2}}, \qquad \sigma_x(t)\,\sigma_p(t) = \frac{\hbar}{2} \quad (\text{for all } t).$$

Unlike a free wavepacket (Module 7), the harmonic confining potential continually refocuses dispersion, allowing a coherent Gaussian packet to oscillate back and forth at $\omega$ without spreading!

## 3. Quantitative Scaling & Regime Comparison Table

| Harmonic State Class | Energy $\langle\hat{H}\rangle$ | Centroid $\langle\hat{x}(t)\rangle$ | Uncertainty Product $\sigma_x \sigma_p$ | Physical / Correspondence Signature |
| --- | --- | --- | --- | --- |
| Ground state $|0\rangle$ | $\frac{1}{2}\hbar\omega$ | $0$ (stationary) | $\frac{\hbar}{2}$ (minimum) | Zero-point vacuum fluctuations; Gaussian profile |
| Excited Fock state $|n\rangle$ | $\left(n + \frac{1}{2}\right)\hbar\omega$ | $0$ (stationary) | $\left(n + \frac{1}{2}\right)\hbar$ | $n$ nodes; sharp number ($\sigma_n = 0$); classical turning points at $\pm x_0\sqrt{2n+1}$ |
| Two-level superposition $\frac{|0\rangle + |1\rangle}{\sqrt{2}}$ | $\hbar\omega$ | $\sqrt{\frac{\hbar}{2m\omega}}\cos(\omega t)$ | Oscillates $> \frac{\hbar}{2}$ | Single-quantum dipole beat at $\omega$; bounded oscillation |
| Coherent state $|\alpha\rangle$ | $\left(|\alpha|^2 + \frac{1}{2}\right)\hbar\omega$ | $\sqrt{\frac{2\hbar}{m\omega}}|\alpha|\cos(\omega t - \phi_0)$ | $\frac{\hbar}{2}$ (constant for all $t$) | Non-spreading classical trajectory; Poisson $\sigma_n/\bar{n} = |\alpha|^{-1} \to 0$ |
| Thermal equilibrium ($k_B T \gg \hbar\omega$) | $k_B T$ | $0$ (mixed state) | $\approx \frac{k_B T}{\omega} \gg \frac{\hbar}{2}$ | Geometric Bose weights $P(n) \propto e^{-n\beta\hbar\omega}$ |

## 4. Worked Example: Zero-Point Scale, Fock RMS Width, and Coherent-State Amplitude

Evaluate a synthetic 1D harmonic oscillator with effective mass $m = 1.6735 \times 10^{-27}\text{ kg}$ (proton-scale) and angular frequency $\omega = 4.00 \times 10^{14}\text{ rad/s}$:

1. **Zero-point energy and natural length scale:**
   $$E_0 = \frac{1}{2}\hbar\omega = 0.5(1.054572 \times 10^{-34})(4.00 \times 10^{14}) = 2.1091 \times 10^{-20}\text{ J} = 131.64\text{ meV},$$
   $$\sigma_{x,0} = \sqrt{\frac{\hbar}{2 m \omega}} = \sqrt{\frac{1.054572 \times 10^{-34}}{2(1.6735 \times 10^{-27})(4.00 \times 10^{14})}} = 8.8752 \times 10^{-12}\text{ m} = 8.875\text{ pm}.$$
2. **$n = 2$ Fock-state RMS displacement:**
   $$x_{\text{rms}, 2} = \sqrt{\frac{5\hbar}{2 m \omega}} = \sqrt{5}\,\sigma_{x,0} = 1.9846 \times 10^{-11}\text{ m} = 19.85\text{ pm}.$$
3. **Two-level superposition $|\Psi(0)\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$:**
   Average energy is $\langle H \rangle = \frac{1}{2}(E_0 + E_1) = \hbar\omega = 263.29\text{ meV}$, and $\langle x(t) \rangle = \sigma_{x,0}\cos(\omega t)$ oscillates with peak amplitude $8.875\text{ pm}$.
4. **Coherent state $|\alpha\rangle$ with mean energy $\langle H \rangle = 6.50\,\hbar\omega$:**
   From $\langle H \rangle = \hbar\omega(|\alpha|^2 + 0.50)$, the mean quantum number is $\bar{n} = |\alpha|^2 = 6.00$ ($|\alpha| = \sqrt{6.00} = 2.4495$, $\sigma_n = 2.4495$). Its classical-like peak displacement amplitude is:
   $$x_{\max} = \sqrt{\frac{2\hbar}{m\omega}}\,|\alpha| = 2\sigma_{x,0}\sqrt{6.00} = 2(8.8752\text{ pm})(2.4495) = 43.48\text{ pm} = 0.04348\text{ nm},$$
   while its wavepacket width remains frozen at $\sigma_x(t) = 8.875\text{ pm}$ at every instant.

## 5. Model Breakdown & Experimental Confounders

1. **Anharmonicity and Morse dissociation:** Real diatomic bonds soften at large stretch ($V_{\text{Morse}}(x) = D_e(1 - e^{-\beta x})^2$), compressing higher vibrational spacing as $\Delta E_{n\to n+1} = \hbar\omega(1 - 2\chi_e(n+1))$ until the spectrum merges into a dissociation continuum. In anharmonic oscillators, coherent states **do** dephase and collapse before undergoing fractional quantum revivals.
2. **Radiative and bath decoherence (damped harmonic oscillator):** Coupling an optical cavity mode or mechanical resonator to a thermal environment induces finite decay rate $\kappa$ and thermal photon noise $\bar{n}_{\text{th}}$, turning pure coherent states into decaying displaced thermal states described by the Lindblad master equation.
3. **Kerr nonlinearity and squeezed states:** In superconducting Josephson transmon qubits, a weak quartic cosine nonlinearity ($\hat{H} \approx \hbar\omega \hat{a}^\dagger \hat{a} - \frac{\alpha_K}{2}\hat{a}^\dagger\hat{a}^\dagger\hat{a}\hat{a}$) deliberately breaks the equal $\hbar\omega$ ladder spacing so microwave pulses address the $|0\rangle \leftrightarrow |1\rangle$ transition without leaking into $|2\rangle$.
4. **Selection-rule confounders in spectroscopy:** Ideal electric-dipole absorption allows only $\Delta n = \pm 1$ transitions because $\hat{x} \propto \hat{a} + \hat{a}^\dagger$; observing weak $\Delta n = \pm 2$ overtones in laboratory IR spectra directly reveals mechanical anharmonicity or nonlinear dipole-moment curvature.

*Scope boundary:* All oscillator masses, frequencies, and coherent-state displacements above are idealized synthetic theoretical exercises without experimental vibrational spectroscopy or quantum-hardware fabrication claims.
