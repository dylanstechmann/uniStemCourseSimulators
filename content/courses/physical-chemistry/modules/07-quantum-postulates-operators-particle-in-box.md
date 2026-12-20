# Quantum Foundations: Postulates, Operators, Commutators, and Particle-in-a-Box Systems

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Breakdown of Classical Physics and the Postulates of Quantum Mechanics

Late-nineteenth-century classical physics failed to account for three foundational chemical phenomena: the ultraviolet divergence of classical blackbody radiation (resolved by Planck's quantized oscillators $E = n h\nu$), the frequency threshold of the photoelectric effect ($K_{\max} = h\nu - \Phi$, explained by Einstein's photons), and discrete atomic emission spectra. Extending wave–particle duality to matter via de Broglie's wavelength $\lambda = h / p$, Schrödinger formulated non-relativistic wave mechanics around a complex square-integrable state function $\Psi(\mathbf{r}, t)$ in Hilbert space.

The mathematical edifice rests on five **postulates of quantum mechanics**:
1. **State & Born Probability Rule:** The complete physical state is specified by a normalized wavefunction $\Psi(\mathbf{r}, t)$ ($\int |\Psi|^2\,d\tau = 1$), where $|\Psi(\mathbf{r}, t)|^2\,d\tau$ is the probability of locating the particle in volume element $d\tau$.
2. **Hermitian Observables:** Every measurable physical observable $A$ is represented by a linear **Hermitian operator** $\hat{A}$ satisfying $\langle \phi | \hat{A} \psi \rangle = \langle \hat{A} \phi | \psi \rangle$, with canonical coordinate-representation assignments $\hat{x} = x$ and $\hat{p}_x = -i\hbar\frac{\partial}{\partial x}$.
3. **Measurement & Eigenvalues:** Single measurements of $A$ yield only eigenvalues $a_n$ of $\hat{A}\psi_n = a_n\psi_n$; for a normalized superposition $|\Psi\rangle = \sum_n c_n |\psi_n\rangle$, outcome $a_n$ occurs with probability $|c_n|^2$.
4. **Expectation Values:** The ensemble mean of repeated measurements on identically prepared states is $\langle A \rangle = \langle \Psi | \hat{A} | \Psi \rangle = \sum_n |c_n|^2 a_n$.
5. **Time Evolution:** States evolve deterministically under the time-dependent Schrödinger equation $i\hbar\frac{\partial \Psi}{\partial t} = \hat{H}\Psi$, where $\hat{H} = -\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r})$; for time-independent $V(\mathbf{r})$, separating $\Psi(\mathbf{r}, t) = \psi(\mathbf{r}) e^{-i E t/\hbar}$ yields the time-independent eigenvalue equation $\hat{H}\psi = E\psi$.

## 2. Commutators and Simultaneous Observables

The **commutator** $[\hat{A}, \hat{B}] = \hat{A}\hat{B} - \hat{B}\hat{A}$ governs whether two observables can simultaneously possess sharp values. Applying $[\hat{x}, \hat{p}_x]$ to any differentiable test function $f(x)$ proves the canonical commutation relation:

$$[\hat{x}, \hat{p}_x]f(x) = x\left(-i\hbar\frac{df}{dx}\right) - \left(-i\hbar\frac{d}{dx}\right)(x f) = -i\hbar x f' + i\hbar(f + x f') = i\hbar\,f(x) \implies [\hat{x}, \hat{p}_x] = i\hbar.$$

Two Hermitian operators share a complete simultaneous eigenbasis if and only if $[\hat{A}, \hat{B}] = 0$; non-commuting observables obey an intrinsic lower bound on their joint statistical spreads $\sigma_A$ and $\sigma_B$.

## 3. First-Principles Derivation: Hermiticity Proofs, Robertson–Schrödinger Uncertainty, and 1D/3D Box Eigenstates

### 3.1 Real Eigenvalues and Orthogonality of Hermitian Operators

Let $\hat{A}$ be Hermitian, meaning $\langle \phi | \hat{A}\psi \rangle \equiv \int \phi^* (\hat{A}\psi)\,d\tau = \int (\hat{A}\phi)^* \psi\,d\tau \equiv \langle \hat{A}\phi | \psi \rangle$ for all square-integrable states in its domain, and let $\hat{A}\psi_n = a_n\psi_n$, $\hat{A}\psi_m = a_m\psi_m$. Evaluating $\langle \psi_m | \hat{A}\psi_n \rangle$ in two ways:

$$\langle \psi_m | \hat{A}\psi_n \rangle = a_n \langle \psi_m | \psi_n \rangle, \qquad \langle \hat{A}\psi_m | \psi_n \rangle = \langle a_m \psi_m | \psi_n \rangle = a_m^* \langle \psi_m | \psi_n \rangle.$$

Subtracting the two identical expressions yields the fundamental identity:

$$(a_n - a_m^*)\,\langle \psi_m | \psi_n \rangle = 0.$$

Two immediate theorems follow:
- **Real eigenvalues:** Setting $m = n$ with nontrivial $\langle \psi_n | \psi_n \rangle > 0$ forces $a_n - a_n^* = 0$, proving every eigenvalue $a_n \in \mathbb{R}$.
- **Orthogonality:** Setting $m \neq n$ for distinct eigenvalues ($a_n \neq a_m = a_m^*$) forces $\langle \psi_m | \psi_n \rangle = 0$. Within any $g$-fold degenerate subspace, linearly independent eigenstates can always be orthonormalized via Gram–Schmidt.

To verify that $\hat{p}_x = -i\hbar\frac{d}{dx}$ is Hermitian on wavefunctions vanishing at the boundaries ($\phi^*\psi|_{-\infty}^{\infty} = 0$), integrate by parts:

$$\int_{-\infty}^{\infty} \phi^*\left(-i\hbar\frac{d\psi}{dx}\right)dx = \Big[-i\hbar\phi^*\psi\Big]_{-\infty}^{\infty} + i\hbar\int_{-\infty}^{\infty} \frac{d\phi^*}{dx}\,\psi\,dx = \int_{-\infty}^{\infty}\left(-i\hbar\frac{d\phi}{dx}\right)^* \psi\,dx.$$

### 3.2 Generalized Robertson–Schrödinger Uncertainty Relation

For any normalized state $|\psi\rangle$ and two Hermitian operators $\hat{A}, \hat{B}$, define zero-mean deviation operators $\Delta\hat{A} = \hat{A} - \langle A \rangle$ and $\Delta\hat{B} = \hat{B} - \langle B \rangle$ (also Hermitian, with $[\Delta\hat{A}, \Delta\hat{B}] = [\hat{A}, \hat{B}]$) and vectors $|f\rangle = \Delta\hat{A}|\psi\rangle$, $|g\rangle = \Delta\hat{B}|\psi\rangle$. Their squared norms are the exact variances $\langle f | f \rangle = \langle (\Delta\hat{A})^2 \rangle = \sigma_A^2$ and $\langle g | g \rangle = \sigma_B^2$. By the Cauchy–Schwarz inequality in Hilbert space:

$$\sigma_A^2 \sigma_B^2 = \langle f | f \rangle \langle g | g \rangle \ge |\langle f | g \rangle|^2 = |\langle \psi | \Delta\hat{A}\Delta\hat{B} | \psi \rangle|^2.$$

Now decompose the operator product $\Delta\hat{A}\Delta\hat{B}$ into its symmetric (Hermitian) anticommutator and antisymmetric (anti-Hermitian) commutator:

$$\Delta\hat{A}\Delta\hat{B} = \frac{1}{2}\{\Delta\hat{A}, \Delta\hat{B}\} + \frac{1}{2}[\Delta\hat{A}, \Delta\hat{B}] = \frac{1}{2}\{\Delta\hat{A}, \Delta\hat{B}\} + \frac{i}{2}\left(\frac{1}{i}[\hat{A}, \hat{B}]\right).$$

Because $\{\Delta\hat{A}, \Delta\hat{B}\}$ and $\frac{1}{i}[\hat{A}, \hat{B}]$ are both Hermitian, their expectation values are purely real numbers $X$ and $Y$. Using $|X + i Y|^2 = X^2 + Y^2$ proves the **generalized Robertson–Schrödinger uncertainty relation**:

$$\sigma_A^2 \sigma_B^2 \ge \left(\frac{1}{2}\langle \{\Delta\hat{A}, \Delta\hat{B}\} \rangle\right)^2 + \left(\frac{1}{2i}\langle [\hat{A}, \hat{B}] \rangle\right)^2 \ge \frac{1}{4}\left|\langle [\hat{A}, \hat{B}] \rangle\right|^2.$$

Dropping the non-negative covariance term yields the Robertson bound $\sigma_A \sigma_B \ge \frac{1}{2}|\langle [\hat{A}, \hat{B}] \rangle|$, which for $[\hat{x}, \hat{p}_x] = i\hbar$ establishes Heisenberg's inequality $\sigma_x \sigma_p \ge \hbar / 2$.

### 3.3 1D and 3D Particle-in-a-Box Eigenstates, Zero-Point Energy, and Uncertainty Product

Confining mass $m$ to $0 \le x \le L$ with $V(x) = 0$ inside and $V = \infty$ outside imposes Dirichlet boundary conditions $\psi(0) = \psi(L) = 0$. Inside the well, $-\frac{\hbar^2}{2m}\psi'' = E\psi$ has general solution $\psi(x) = A\sin(k x) + B\cos(k x)$ with $k = \sqrt{2 m E}/\hbar$. Enforcing $\psi(0) = 0$ forces $B = 0$; enforcing $\psi(L) = A\sin(k L) = 0$ with $A \neq 0$ quantizes $k L = n\pi$ ($n = 1, 2, 3, \dots$; $n = 0$ yields the unnormalizable trivial solution $\psi \equiv 0$). Normalizing $\int_0^L A^2\sin^2(n\pi x/L)\,dx = A^2 L / 2 = 1$ gives $A = \sqrt{2/L}$ and quantized energies:

$$\psi_n(x) = \sqrt{\frac{2}{L}}\sin\!\left(\frac{n\pi x}{L}\right), \qquad E_n = \frac{n^2 \pi^2 \hbar^2}{2 m L^2} = \frac{n^2 h^2}{8 m L^2}.$$

Computing exact position and momentum moments in state $\psi_n$ demonstrates zero-point confinement quantitatively: $\langle x \rangle = L/2$, $\langle p_x \rangle = 0$, $\langle p_x^2 \rangle = 2 m E_n = n^2 \pi^2 \hbar^2 / L^2$, and by integration by parts:

$$\langle x^2 \rangle = \frac{2}{L}\int_0^L x^2\sin^2\!\left(\frac{n\pi x}{L}\right)dx = L^2\left(\frac{1}{3} - \frac{1}{2 n^2 \pi^2}\right) \implies \sigma_x = L\sqrt{\frac{1}{12} - \frac{1}{2 n^2 \pi^2}}.$$

Multiplying $\sigma_x$ by $\sigma_p = n\pi\hbar / L$ yields the exact $L$-independent uncertainty product:

$$\sigma_x \sigma_p = \frac{\hbar}{2}\sqrt{\frac{n^2 \pi^2}{3} - 2}.$$

At $n = 1$, $\sigma_x \sigma_p = 1.1358\,(\hbar/2) > \hbar/2$, confirming that Heisenberg confinement forbids zero kinetic energy ($E_1 > 0$). In a 3D box ($L_x \times L_y \times L_z$), separating $\psi(x,y,z) = X(x)Y(y)Z(z)$ adds three independent 1D eigenvalues:

$$E_{n_x,n_y,n_z} = \frac{h^2}{8 m}\left(\frac{n_x^2}{L_x^2} + \frac{n_y^2}{L_y^2} + \frac{n_z^2}{L_z^2}\right).$$

In a cubic box ($L_x = L_y = L_z = L$), distinct permutations yield $3$-fold (e.g., $(2,1,1)$) or $6$-fold (e.g., $(1,2,3)$) symmetry degeneracy, plus **accidental Pythagorean degeneracy** such as $(5,1,1), (1,5,1), (1,1,5)$ sharing $n_x^2 + n_y^2 + n_z^2 = 27$ with $(3,3,3)$ ($4$-fold total).

## 4. Quantitative Scaling and Regime Comparison

| Quantum confinement regime | Dimensionless index | Level spacing $\Delta E / E_1$ | Uncertainty $\sigma_x \sigma_p / (\hbar/2)$ | Node count & physical behavior |
| --- | --- | --- | --- | --- |
| 1D box ground state | $n = 1$ | Zero-point $E_1 = h^2/(8 m L^2)$ | $1.136$ | $0$ interior nodes; central density peak ($81.8\%$ in middle half) |
| 1D box low excited | $n = 2, 3, 4$ | $(2n + 1)$ grows linearly with $n$ | $3.341$ ($n=2$), $5.255$ ($n=3$) | $n - 1$ interior nodes; HOMO–LUMO scales as $(2n_{\text{H}} + 1)/L^2$ |
| 1D box correspondence limit | $n \gg 1$ | $\Delta E / E_n \approx 2/n \to 0$ | $\approx n\pi / \sqrt{3}$ | Local average $|\psi_n|^2 \to 1/L$ (classical uniform density) |
| Finite square well ($V_0 < \infty$) | $z_0 = \frac{L}{2\hbar}\sqrt{2mV_0}$ | Lower than infinite well | Larger $\sigma_x$, smaller $\sigma_p$ | Exponentially decaying evanescent tails penetrate walls |
| 3D cubic box symmetry | $N^2 = n_x^2 + n_y^2 + n_z^2$ | State density $\rho(E) \propto \sqrt{E}$ | Factorized per axis | $1$-, $3$-, $6$-fold permutation + accidental degeneracies |

## 5. Worked Example: Conjugated Polyene Box and Transition Wavelength

Modeling $\pi$-electrons in a synthetic conjugated chain of length $L = 0.850\text{ nm} = 8.50 \times 10^{-10}\text{ m}$ as free electrons ($m = m_e$) in a 1D box with $6$ $\pi$-electrons filling levels $n = 1, 2, 3$ (two spins per level):

1. **HOMO-to-LUMO transition ($n = 3 \to n = 4$):**
   $$\Delta E = \frac{(4^2 - 3^2) h^2}{8 m_e L^2} = \frac{7\,(6.62607 \times 10^{-34})^2}{8(9.10938 \times 10^{-31})(8.50 \times 10^{-10})^2} = 5.8396 \times 10^{-19}\text{ J}.$$
2. **Absorption wavelength:**
   $$\lambda = \frac{h c}{\Delta E} = \frac{6.62607 \times 10^{-34} \times 2.99792 \times 10^8}{5.8396 \times 10^{-19}} = 3.4017 \times 10^{-7}\text{ m} = 340.2\text{ nm}.$$
3. **1D ground-state probability in the central half $[L/4, 3L/4]$:** For $n = 1$, $\int_{L/4}^{3L/4} \frac{2}{L}\sin^2(\pi x/L)\,dx = \frac{1}{2} + \frac{1}{\pi} = 0.8183$.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Bond-length alternation (Peierls distortion) in long polyenes:** Free-electron 1D box models predict that the HOMO–LUMO gap $\Delta E \propto (N + 1)/N^2 \to 0$ as chain length $N \to \infty$, whereas real polyenes alternate short double and long single bonds, opening a persistent finite optical bandgap ($\sim 1.8\text{–}2.2\text{ eV}$) even in infinite polyacetylene.
2. **Finite barrier leakage and effective-mass renormalization:** In semiconductor quantum dots and quantum wells, finite band offsets allow wavefunction penetration into the barrier (lowering $E_n$ below infinite-wall predictions), and Bloch band curvature replaces free-electron mass $m_e$ with effective mass $m^* \ll m_e$.
3. **Electron–electron repulsion and solvent solvatochromism:** Independent-electron boxes ignore Coulombic exciton binding and polar solvent dielectric stabilization, shifting measured UV–vis absorption maxima by $20\text{–}80\text{ nm}$ relative to bare box wavelengths.
4. **Domain subtleties of Hermiticity:** On a finite interval $[0, L]$, $\hat{p}_x = -i\hbar\,d/dx$ fails to have self-adjoint eigenfunctions satisfying Dirichlet boundary conditions $\psi(0) = \psi(L) = 0$, explaining why $\psi_n(x)$ is a standing-wave superposition of $\pm k$ momenta rather than a momentum eigenstate.

### 6.2 Scope Boundaries

All quantum confinement models, chain lengths, and energies above are synthetic idealized instructional calculations with no nanoscale device fabrication, laser safety, or clinical/regulatory claims.
