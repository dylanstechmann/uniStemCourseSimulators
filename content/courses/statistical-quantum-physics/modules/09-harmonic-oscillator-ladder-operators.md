# Quantum Harmonic Oscillator, Ladder Operators, and Two-Level Superpositions

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Algebraic Factorization and Ladder Operators

The 1D quantum harmonic oscillator $\hat{H} = \frac{\hat{p}^2}{2m} + \frac{1}{2}m\omega^2 \hat{x}^2$ models molecular vibrations, optical cavity modes, and lattice phonons. Rather than solving Hermite differential equations directly, define dimensionless creation ($\hat{a}^\dagger$) and annihilation ($\hat{a}$) operators:

$$\hat{a} = \sqrt{\frac{m\omega}{2\hbar}}\left(\hat{x} + \frac{i \hat{p}}{m\omega}\right), \qquad \hat{a}^\dagger = \sqrt{\frac{m\omega}{2\hbar}}\left(\hat{x} - \frac{i \hat{p}}{m\omega}\right), \qquad [\hat{a}, \hat{a}^\dagger] = 1.$$

Substituting $[\hat{x}, \hat{p}] = i\hbar$ rewrites the Hamiltonian in terms of the number operator $\hat{N} = \hat{a}^\dagger \hat{a}$:

$$\hat{H} = \hbar\omega \left(\hat{a}^\dagger \hat{a} + \frac{1}{2}\right), \qquad \hat{H}|n\rangle = E_n|n\rangle, \qquad E_n = \hbar\omega\left(n + \frac{1}{2}\right) \quad (n = 0, 1, 2, \dots).$$

Because $\langle \psi|\hat{a}^\dagger \hat{a}|\psi\rangle = \|\hat{a}|\psi\rangle\|^2 \ge 0$, the spectrum is bounded below by the ground state $\hat{a}|0\rangle = 0$ with nonzero zero-point energy $E_0 = \frac{1}{2}\hbar\omega$. The ladder operators step cleanly between adjacent Fock states:

$$\hat{a}|n\rangle = \sqrt{n}\,|n-1\rangle, \qquad \hat{a}^\dagger|n\rangle = \sqrt{n+1}\,|n+1\rangle.$$

## 2. Ground-State Wavefunction, Matrix Elements, and Virial Theorem

Solving $\hat{a}\psi_0(x) = 0$ yields the Gaussian ground state with characteristic length scale $x_0 = \sqrt{\hbar/(m\omega)}$:

$$\psi_0(x) = \left(\frac{m\omega}{\pi\hbar}\right)^{1/4} \exp\!\left(-\frac{m\omega x^2}{2\hbar}\right), \qquad \sigma_x = \sqrt{\frac{\hbar}{2 m\omega}}, \quad \sigma_p = \sqrt{\frac{m\hbar\omega}{2}}, \quad \sigma_x \sigma_p = \frac{\hbar}{2}.$$

Thus the harmonic ground state saturates the Heisenberg lower bound identically. Inverting the ladder definitions expresses $\hat{x} = \sqrt{\frac{\hbar}{2 m\omega}}(\hat{a} + \hat{a}^\dagger)$ and $\hat{p} = i\sqrt{\frac{m\hbar\omega}{2}}(\hat{a}^\dagger - \hat{a})$. Because $\hat{a}$ and $\hat{a}^\dagger$ shift $n$ by $\pm 1$, diagonal expectations $\langle n|\hat{x}|n\rangle = \langle n|\hat{p}|n\rangle = 0$ vanish, while quadratic expectations split potential and kinetic energy equally (quantum virial theorem):

$$\langle n|\hat{x}^2|n\rangle = \frac{\hbar}{2m\omega}(2n + 1), \qquad \langle n|\hat{V}|n\rangle = \langle n|\hat{T}|n\rangle = \frac{1}{2} E_n = \frac{1}{2}\hbar\omega\left(n + \frac{1}{2}\right).$$

## 3. Non-Stationary Superpositions and Time-Dependent Observables

While single eigenstates $|\psi_n\rangle$ yield time-independent probability densities, a coherent superposition $|\Psi(0)\rangle = c_0 |0\rangle + c_1 |1\rangle$ ($|c_0|^2 + |c_1|^2 = 1$) acquires a relative phase $e^{-i\omega t}$ between states:

$$|\Psi(t)\rangle = e^{-i\omega t / 2}\left(c_0|0\rangle + c_1 e^{-i\omega t}|1\rangle\right).$$

Evaluating $\langle \hat{x}(t) \rangle = \langle \Psi(t)|\hat{x}|\Psi(t)\rangle$ using $\langle 0|\hat{x}|1\rangle = \sqrt{\hbar / (2 m\omega)}$ produces classical harmonic oscillation at frequency $\omega$:

$$\langle \hat{x}(t) \rangle = 2\operatorname{Re}\!\left(c_0^* c_1 e^{-i\omega t}\right)\sqrt{\frac{\hbar}{2 m\omega}},$$

with energy expectation $\langle H \rangle = |c_0|^2 E_0 + |c_1|^2 E_1$ conserved at all times.

## 4. Worked Example: Oscillator Zero-Point Energy, Expectation Values, and Superposition Oscillation

Consider a synthetic 1D harmonic oscillator with effective mass $m = 1.6735 \times 10^{-27}\text{ kg}$ (proton-scale) and angular frequency $\omega = 4.00 \times 10^{14}\text{ rad/s}$:

1. **Ground-state zero-point energy and $n = 2$ RMS displacement:**
   $$E_0 = \frac{1}{2}\hbar\omega = 0.5 \times (1.054572 \times 10^{-34})(4.00 \times 10^{14}) = 2.1091 \times 10^{-20}\text{ J} = 131.64\text{ meV},$$
   $$\langle x^2 \rangle_{n=2} = \frac{\hbar(2\cdot 2 + 1)}{2m\omega} = \frac{5(1.054572 \times 10^{-34})}{2(1.6735 \times 10^{-27})(4.00 \times 10^{14})} = 3.9385 \times 10^{-22}\text{ m}^2 \implies x_{\text{rms},2} = 1.9846 \times 10^{-11}\text{ m}.$$
2. **Equal superposition $|\Psi(0)\rangle = \frac{1}{\sqrt{2}}(|0\rangle + |1\rangle)$:**
   Average energy is $\langle H \rangle = \frac{1}{2}(E_0 + E_1) = \frac{1}{2}(\frac{1}{2} + \frac{3}{2})\hbar\omega = \hbar\omega = 4.2183 \times 10^{-20}\text{ J}$. The position expectation oscillates as $\langle x(t) \rangle = \sqrt{\frac{\hbar}{2m\omega}}\cos(\omega t)$ with amplitude $x_{\max} = \sqrt{1.054572\times 10^{-34}/(2\times 1.6735\times 10^{-27}\times 4.00\times 10^{14})} = 8.875 \times 10^{-12}\text{ m}$.

## 5. Model Assumptions and Scope Boundaries

The harmonic potential $\frac{1}{2}m\omega^2 x^2$ accurately models small-amplitude displacements around equilibrium but fails at large energies where molecular bonds dissociate (Morse anharmonicity) or crystal potentials soften. Uncoupled oscillator states also neglect radiative damping and finite-temperature bath decoherence. All parameters above are idealized synthetic exercises rather than experimental vibrational spectroscopy data.
