# Quantum Harmonic Oscillator, Barrier Tunneling, and Rigid Rotor Angular Momentum

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Quantum Harmonic Oscillator

Near a stable bond equilibrium $x = r - r_e$, expanding the potential energy gives $V(x) = \frac{1}{2} k x^2$, with classical angular frequency $\omega = \sqrt{k/\mu}$ and wavenumber $\tilde{\nu} = \frac{1}{2\pi c}\sqrt{k/\mu}$, where $\mu = m_1 m_2 / (m_1 + m_2)$ is the reduced mass. Solving $\hat{H}\psi_v = E_v\psi_v$ (equivalently via ladder operators $\hat{a}_\pm$) produces equally spaced energy levels and Hermite-polynomial–Gaussian wavefunctions:

$$E_v = \left(v + \frac{1}{2}\right) h \nu = \left(v + \frac{1}{2}\right)\hbar\omega \quad (v = 0, 1, 2, \dots), \qquad \psi_v(x) = N_v H_v(\alpha^{1/2} x)\,e^{-\alpha x^2/2},$$

where $\alpha = \mu\omega / \hbar$. By the virial theorem for a quadratic potential, $\langle T \rangle = \langle V \rangle = E_v / 2$, and the ground state ($v=0$) has zero-point energy $\frac{1}{2}h\nu$ with no nodes ($v$ nodes in state $v$). Notice that $\psi_0$ decays smoothly into the classically forbidden region ($|x| > x_{\text{turn}}$).

## 2. Quantum Mechanical Tunneling Through a Rectangular Barrier

When a particle of energy $E < V_0$ encounters a rectangular barrier of height $V_0$ and width $a$, the wavefunction decays exponentially inside the barrier as $e^{-\kappa x}$ with decay constant $\kappa = \sqrt{2 m (V_0 - E)} / \hbar$. In the thick-barrier limit ($\kappa a \gg 1$), the transmission probability scales exponentially:

$$T_{\text{tunnel}} \approx 16\frac{E}{V_0}\left(1 - \frac{E}{V_0}\right)\,e^{-2\kappa a}, \qquad T_{\text{WKB}} \approx \exp\left(-\frac{2}{\hbar}\int_{x_1}^{x_2}\sqrt{2m[V(x) - E]}\,dx\right).$$

Because $\kappa \propto \sqrt{m}$, substituting deuterium ($2\text{ u}$) for protium ($1\text{ u}$) decreases tunneling transmission dramatically, producing large primary kinetic isotope effects at low temperatures.

## 3. Rigid Rotor and Angular Momentum Quantization

A diatomic molecule with bond length $r_e$ rotating in 3D space has moment of inertia $I = \mu r_e^2$ and rotational Hamiltonian $\hat{H}_{\text{rot}} = \hat{L}^2 / (2I)$. Its eigenfunctions are the spherical harmonics $Y_J^{m_J}(\theta, \phi)$, which simultaneously diagonalize $\hat{L}^2$ and $\hat{L}_z$:

$$\hat{L}^2 Y_J^{m_J} = \hbar^2 J(J+1) Y_J^{m_J}, \qquad \hat{L}_z Y_J^{m_J} = \hbar m_J Y_J^{m_J} \quad (m_J = -J, \dots, +J),$$

yielding rotational energy $E_J = \frac{\hbar^2}{2I} J(J+1) = h c B J(J+1)$ with rotational constant $B = \frac{h}{8\pi^2 c I}$ (in $\text{cm}^{-1}$) and $(2J+1)$-fold degeneracy.

## 4. Worked Example: Synthetic Oscillator, Tunneling, and Rigid Rotor

1. **Harmonic oscillator force constant:** A synthetic diatomic of reduced mass $\mu = 6.857\text{ u} = 1.1386 \times 10^{-26}\text{ kg}$ has fundamental vibrational wavenumber $\tilde{\nu} = 1900\text{ cm}^{-1}$ ($\nu = c\tilde{\nu} = 5.6961 \times 10^{13}\text{ s}^{-1}$):
   $$k = (2\pi\nu)^2 \mu = (3.5789 \times 10^{14})^2 (1.1386 \times 10^{-26}) = 1458.4\text{ N/m}.$$
2. **Rectangular tunneling decay exponent:** An electron ($m_e$) with $E = 2.00\text{ eV}$ incident on a $V_0 = 5.00\text{ eV}$ barrier of width $a = 0.400\text{ nm}$ has $V_0 - E = 3.00\text{ eV} = 4.8065 \times 10^{-19}\text{ J}$:
   $$\kappa = \frac{\sqrt{2 m_e (V_0 - E)}}{\hbar} = 8.8736 \times 10^9\text{ m}^{-1}, \qquad T_{\text{approx}} = 16(0.40)(0.60)\,e^{-2(8.8736)(0.40)} = 3.84\,e^{-7.0989} = 3.173 \times 10^{-3}.$$
3. **Rigid rotor rotational constant:** For $\mu = 1.1386 \times 10^{-26}\text{ kg}$ and $r_e = 1.250 \times 10^{-10}\text{ m}$, $I = 1.7791 \times 10^{-46}\text{ kg}\cdot\text{m}^2$ and $B = \frac{h}{8\pi^2 c I} = 1.573\text{ cm}^{-1}$.

## 5. Model Assumptions and Scope Boundaries

The harmonic oscillator and rigid rotor neglect bond dissociation, centrifugal stretching, and vibration–rotation coupling; real potentials follow anharmonic Morse curves. The thick-barrier tunneling formula requires $\kappa a \gg 1$; exact transmission uses hyperbolic matching across both barrier walls. All examples are synthetic conceptual calculations.
