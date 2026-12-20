# Quantum Harmonic Oscillator, Barrier Tunneling, and Rigid Rotor Angular Momentum

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. The Quantum Harmonic Oscillator

Expanding any smooth molecular potential energy curve $V(r)$ to second order around equilibrium bond length $r_e$ ($x = r - r_e$) gives the harmonic potential $V(x) = \frac{1}{2} k x^2$, with force constant $k = (d^2 V / dr^2)_{r_e}$, reduced mass $\mu = m_1 m_2 / (m_1 + m_2)$, classical angular frequency $\omega = \sqrt{k/\mu}$, and spectroscopic wavenumber $\tilde{\nu} = \frac{1}{2\pi c}\sqrt{k/\mu}$. Solving $\hat{H}\psi_v = E_v\psi_v$ yields uniformly spaced quantized levels and Hermite–Gaussian wavefunctions:

$$E_v = \left(v + \frac{1}{2}\right)\hbar\omega = \left(v + \frac{1}{2}\right)h\nu \quad (v = 0, 1, 2, \dots), \qquad \psi_v(x) = N_v\,H_v(\alpha^{1/2} x)\,e^{-\alpha x^2/2},$$

where $\alpha = \mu\omega/\hbar$ and $N_v = (\alpha/\pi)^{1/4}(2^v v!)^{-1/2}$. State $v$ possesses exactly $v$ nodes, alternating even/odd parity $(-1)^v$, virial energy partition $\langle T \rangle = \langle V \rangle = E_v / 2$, and nonvanishing amplitude inside the classically forbidden region $|x| > x_{\text{turn}} = \sqrt{(2v+1)/\alpha}$ (for $v = 0$, $15.73\%$ of the probability lies outside the classical turning points).

## 2. Quantum Tunneling and Rigid-Rotor Quantization

Unlike classical particles that reflect completely whenever $E < V_0$, quantum wavefunctions decay exponentially inside classically forbidden barriers as $e^{-\kappa x}$ with $\kappa = \sqrt{2 m (V_0 - E)}/\hbar$, giving finite transmission probability across finite barrier widths $a$. Because $\kappa \propto \sqrt{m}$, light particles (electrons, protons) tunnel far more readily than heavier isotopes (deuterons, heavy nuclei), producing anomalously large kinetic isotope effects ($k_{\text{H}}/k_{\text{D}}$) at low temperatures. Separately, free rotation of a rigid diatomic with moment of inertia $I = \mu r_e^2$ is governed by $\hat{H}_{\text{rot}} = \hat{L}^2 / (2 I)$, whose spherical-harmonic eigenstates $Y_J^{m_J}(\theta, \phi)$ quantize angular momentum magnitude and projection simultaneously.

## 3. First-Principles Derivation: Oscillator Ladder Algebra, Exact vs. WKB Tunneling, and Rigid-Rotor Eigenvalues

### 3.1 Harmonic Oscillator Ladder Operators and Hermite Eigenstates

Define dimensionless lowering ($\hat{a}$) and raising ($\hat{a}^\dagger$) operators from canonical $\hat{x}$ and $\hat{p}$:

$$\hat{a} = \sqrt{\frac{\mu\omega}{2\hbar}}\left(\hat{x} + \frac{i}{\mu\omega}\hat{p}\right), \qquad \hat{a}^\dagger = \sqrt{\frac{\mu\omega}{2\hbar}}\left(\hat{x} - \frac{i}{\mu\omega}\hat{p}\right).$$

Evaluating their commutator directly from $[\hat{x}, \hat{p}] = i\hbar$:

$$[\hat{a}, \hat{a}^\dagger] = \frac{\mu\omega}{2\hbar}\left(-\frac{i}{\mu\omega}[\hat{x}, \hat{p}] + \frac{i}{\mu\omega}[\hat{p}, \hat{x}]\right) = \frac{1}{2\hbar}\left(-i(i\hbar) + i(-i\hbar)\right) = 1.$$

Multiplying $\hat{a}^\dagger \hat{a}$ exposes the exact factored Hamiltonian in terms of the Hermitian number operator $\hat{N} = \hat{a}^\dagger \hat{a}$:

$$\hat{a}^\dagger \hat{a} = \frac{\mu\omega}{2\hbar}\left(\hat{x}^2 + \frac{\hat{p}^2}{\mu^2\omega^2} + \frac{i}{\mu\omega}[\hat{x}, \hat{p}]\right) = \frac{\hat{H}}{\hbar\omega} - \frac{1}{2} \implies \hat{H} = \hbar\omega\left(\hat{a}^\dagger\hat{a} + \frac{1}{2}\right).$$

From $[\hat{N}, \hat{a}] = -\hat{a}$ and $[\hat{N}, \hat{a}^\dagger] = +\hat{a}^\dagger$, acting on an eigenstate $\hat{H}|v\rangle = E_v|v\rangle$ shifts energy by $\mp\hbar\omega$: $\hat{H}(\hat{a}|v\rangle) = (E_v - \hbar\omega)(\hat{a}|v\rangle)$ and $\hat{H}(\hat{a}^\dagger|v\rangle) = (E_v + \hbar\omega)(\hat{a}^\dagger|v\rangle)$. Because $\langle v|\hat{N}|v\rangle = \|\hat{a}|v\rangle\|^2 \ge 0$, the downward ladder cannot descend below zero and must terminate at a ground state satisfying $\hat{a}|0\rangle = 0$:

$$\left(x + \frac{\hbar}{\mu\omega}\frac{d}{dx}\right)\psi_0(x) = 0 \implies \frac{d\psi_0}{\psi_0} = -\alpha x\,dx \implies \psi_0(x) = \left(\frac{\alpha}{\pi}\right)^{1/4} e^{-\alpha x^2/2},$$

with zero-point energy $E_0 = \frac{1}{2}\hbar\omega$. Climbing via $|v\rangle = \frac{(\hat{a}^\dagger)^v}{\sqrt{v!}}|0\rangle$ yields $E_v = (v + \frac{1}{2})\hbar\omega$ and generates the Hermite polynomials $H_v(\xi) = (-1)^v e^{\xi^2}\frac{d^v}{d\xi^v}e^{-\xi^2}$. Expressing $\hat{x} = \sqrt{\frac{\hbar}{2\mu\omega}}(\hat{a} + \hat{a}^\dagger)$ and $\hat{p} = i\sqrt{\frac{\mu\omega\hbar}{2}}(\hat{a}^\dagger - \hat{a})$ proves immediately that $\langle x^2 \rangle_v = \frac{\hbar}{\mu\omega}(v + \frac{1}{2})$, $\langle p^2 \rangle_v = \mu\omega\hbar(v + \frac{1}{2})$, $\langle T \rangle = \langle V \rangle = \frac{1}{2}E_v$, and $\sigma_x \sigma_p = (v + \frac{1}{2})\hbar$—so the $v = 0$ Gaussian saturates the Heisenberg lower bound $\hbar / 2$ identically.

### 3.2 Exact and WKB Rectangular-Barrier Tunneling Transmission $T(E)$

Consider a particle of mass $m$ and energy $0 < E < V_0$ incident from $x < 0$ onto a rectangular potential barrier $V(x) = V_0$ on $0 \le x \le a$. Define $k = \sqrt{2 m E}/\hbar$ and $\kappa = \sqrt{2 m (V_0 - E)}/\hbar$. The stationary wavefunctions in the three regions are:

$$\psi_{\text{I}}(x) = e^{i k x} + r\,e^{-i k x}, \qquad \psi_{\text{II}}(x) = A e^{\kappa x} + B e^{-\kappa x}, \qquad \psi_{\text{III}}(x) = t\,e^{i k x}.$$

Enforcing continuity of both $\psi$ and $d\psi/dx$ at $x = 0$ and $x = a$ eliminates $r, A, B$ algebraically:
- At $x = a$: $A e^{\kappa a} = \frac{1}{2}\left(1 + \frac{ik}{\kappa}\right)t e^{ika}$ and $B e^{-\kappa a} = \frac{1}{2}\left(1 - \frac{ik}{\kappa}\right)t e^{ika}$.
- Propagating back to $x = 0$ via $A + B = 1 + r$ and $\kappa(A - B) = ik(1 - r)$ gives:

$$\frac{e^{-i k a}}{t} = \cosh(\kappa a) + \frac{i}{2}\left(\frac{\kappa}{k} - \frac{k}{\kappa}\right)\sinh(\kappa a).$$

Taking the squared modulus $T_{\text{exact}} = |t|^2$ and noting $\cosh^2(\kappa a) = 1 + \sinh^2(\kappa a)$ together with $\frac{1}{4}\left(\frac{\kappa}{k} - \frac{k}{\kappa}\right)^2 + 1 = \frac{(\kappa^2 + k^2)^2}{4 k^2 \kappa^2} = \frac{V_0^2}{4 E (V_0 - E)}$ proves the **exact rectangular-barrier transmission formula**:

$$T_{\text{exact}}(E) = \left[1 + \frac{V_0^2}{4 E (V_0 - E)}\,\sinh^2(\kappa a)\right]^{-1}.$$

Two essential limiting cases follow immediately:
1. **Thick-barrier limit ($\kappa a \gg 1$):** Substituting $\sinh(\kappa a) \approx \frac{1}{2}e^{\kappa a}$ and neglecting the $1$ in brackets gives:
   $$T_{\text{thick}}(E) \approx 16\,\frac{E}{V_0}\left(1 - \frac{E}{V_0}\right)\,e^{-2\kappa a}.$$
2. **Smooth-barrier WKB approximation:** Partitioning any slowly varying potential $V(x) > E$ between turning points $[x_1, x_2]$ into infinitesimal rectangular slices accumulates the phase integral:
   $$T_{\text{WKB}}(E) \approx \exp\!\left(-\frac{2}{\hbar}\int_{x_1}^{x_2}\sqrt{2 m\,[V(x) - E]}\,dx\right).$$

### 3.3 3D Rigid-Rotor Eigenvalues and Angular Momentum Algebra

For a linear rigid rotor of fixed internuclear distance $r_e$ and moment of inertia $I = \mu r_e^2$, transforming the kinetic energy into spherical polar coordinates $(\theta, \phi)$ yields $\hat{H}_{\text{rot}} = \hat{L}^2 / (2 I)$, where:

$$\hat{L}^2 = -\hbar^2\left[\frac{1}{\sin\theta}\frac{\partial}{\partial\theta}\!\left(\sin\theta\frac{\partial}{\partial\theta}\right) + \frac{1}{\sin^2\theta}\frac{\partial^2}{\partial\phi^2}\right], \qquad \hat{L}_z = -i\hbar\frac{\partial}{\partial\phi}.$$

Because $[\hat{L}_i, \hat{L}_j] = i\hbar\epsilon_{ijk}\hat{L}_k$ implies $[\hat{L}^2, \hat{L}_z] = 0$, the operators share simultaneous spherical-harmonic eigenstates $Y_J^{m_J}(\theta, \phi) = \Theta_{J,m_J}(\theta)\Phi_{m_J}(\phi)$. Single-valuedness $\Phi(\phi + 2\pi) = \Phi(\phi)$ quantizes $\Phi_{m_J}(\phi) = (2\pi)^{-1/2} e^{i m_J \phi}$ with integer $m_J \in \mathbb{Z}$. Introducing angular ladder operators $\hat{L}_\pm = \hat{L}_x \pm i\hat{L}_y$ obeying $\hat{L}^2 = \hat{L}_\mp \hat{L}_\pm + \hat{L}_z^2 \pm \hbar \hat{L}_z$ forces the azimuthal ladder to terminate at $\pm J$ ($\hat{L}_+|J, J\rangle = 0$ and $\hat{L}_-|J, -J\rangle = 0$), proving:

$$\hat{L}^2 Y_J^{m_J} = \hbar^2 J(J+1)\,Y_J^{m_J}, \qquad \hat{L}_z Y_J^{m_J} = \hbar m_J\,Y_J^{m_J} \quad (m_J = -J, \dots, +J),$$

with $(2 J + 1)$-fold rotational degeneracy and quantized rotational energies:

$$E_J = \frac{\hbar^2}{2 I}\,J(J + 1) = h c B\,J(J + 1), \qquad B = \frac{h}{8\pi^2 c I} \quad [\text{cm}^{-1}].$$

## 4. Quantitative Scaling and Regime Comparison

| Model system / regime | Control parameter | Eigenvalue or transmission law | Mass scaling | Breakdown mechanism |
| --- | --- | --- | --- | --- |
| Harmonic oscillator (low $v$) | $v \ll D_e / (h\nu)$ | $E_v = (v + \frac{1}{2})\hbar\omega$ | $\omega \propto \mu^{-1/2}$ | Morse anharmonicity lowers high-$v$ spacings toward dissociation |
| Thin-barrier tunneling | $\kappa a \lesssim 1.5$ | $T_{\text{exact}} = [1 + \frac{V_0^2}{4E(V_0-E)}\sinh^2(\kappa a)]^{-1}$ | Exponential in $\sqrt{m}$ | Thick-barrier $16(E/V_0)(1-E/V_0)e^{-2\kappa a}$ overestimates $T$ |
| Deep / WKB tunneling | $\kappa a \gtrsim 2.5$ | $T \propto \exp(-2\int\kappa(x)\,dx)$ | Huge H/D KIE ($k_{\text{H}}/k_{\text{D}} \gg 7$) | Breaks down near barrier crest ($E \to V_0$) where $\kappa \to 0$ |
| Rigid diatomic rotor | $J \lesssim 20$, $T \gg \Theta_{\text{rot}}$ | $E_J = h c B J(J + 1)$, deg. $2J + 1$ | $B \propto \mu^{-1} r_e^{-2}$ | Centrifugal stretching $-D_J J^2(J+1)^2$ at high $J$ |
| Symmetric / asymmetric top | 3 principal inertias $I_a, I_b, I_c$ | $E_{J,K} = hc[BJ(J+1) + (A-B)K^2]$ (sym.) | Coupled inertia tensor | Asymmetric tops ($I_a \neq I_b \neq I_c$) require matrix diagonalization |

## 5. Worked Example: Synthetic Oscillator, Tunneling, and Rigid Rotor

1. **Harmonic oscillator force constant:** A synthetic diatomic of reduced mass $\mu = 6.857\text{ u} = 1.1386 \times 10^{-26}\text{ kg}$ has fundamental vibrational wavenumber $\tilde{\nu} = 1900\text{ cm}^{-1}$ ($\nu = c\tilde{\nu} = 5.6961 \times 10^{13}\text{ s}^{-1}$):
   $$k = (2\pi\nu)^2 \mu = (3.5789 \times 10^{14})^2 (1.1386 \times 10^{-26}) = 1458.4\text{ N/m}.$$
2. **Rectangular tunneling decay exponent:** An electron ($m_e$) with $E = 2.00\text{ eV}$ incident on a $V_0 = 5.00\text{ eV}$ barrier of width $a = 0.400\text{ nm}$ has $V_0 - E = 3.00\text{ eV} = 4.8065 \times 10^{-19}\text{ J}$:
   $$\kappa = \frac{\sqrt{2 m_e (V_0 - E)}}{\hbar} = 8.8736 \times 10^9\text{ m}^{-1}, \qquad T_{\text{approx}} = 16(0.40)(0.60)\,e^{-2(8.8736)(0.40)} = 3.84\,e^{-7.0989} = 3.173 \times 10^{-3}.$$
   (Comparing with $T_{\text{exact}} = [1 + (25/24)\sinh^2(3.5494)]^{-1} = 3.168 \times 10^{-3}$ confirms $0.16\%$ accuracy at $\kappa a = 3.55$, whereas at $\kappa a \approx 1$ the error exceeds $15\%$.)
3. **Rigid rotor rotational constant:** For $\mu = 1.1386 \times 10^{-26}\text{ kg}$ and $r_e = 1.250 \times 10^{-10}\text{ m}$, $I = 1.7791 \times 10^{-46}\text{ kg}\cdot\text{m}^2$ and $B = \frac{h}{8\pi^2 c I} = 1.573\text{ cm}^{-1}$.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Multidimensional corner-cutting in chemical proton transfer:** Real reaction barriers live on multidimensional potential energy surfaces where light hydrogen atoms cut inside the minimum-energy path curvature; 1D rectangular or Eckart WKB models systematically underestimate tunneling rates unless small-curvature tunneling (SCT) paths are evaluated.
2. **Anharmonicity and Fermi resonances:** Real molecular potentials soften at large amplitude, causing overtones to red-shift below $2\tilde{\nu}_{01}$; in polyatomics, near-degenerate overtones and fundamentals of matching symmetry mix via Fermi resonance, splitting peaks and distorting naive harmonic force constants.
3. **Vibration–rotation coupling and isotopic mass effects:** Because the average bond length expands in higher vibrational states ($\langle r \rangle_v > r_e$), measured rotational constant $B_v = B_e - \alpha_e(v + \frac{1}{2})$ systematically underestimates equilibrium $B_e$ and overestimates $r_e$ unless corrected across $v = 0, 1$.
4. **Dissipative thermal friction in condensed-phase tunneling:** Coupling a tunneling coordinate to fluctuating solvent phonons suppresses coherent tunneling and shifts crossover temperatures relative to isolated 1D gas-phase barriers.

### 6.2 Scope Boundaries

All molecular parameters, barriers, and spectral constants above are synthetic conceptual teaching models with no scanning-tunneling instrumentation, isotope-separation, or clinical claims.
