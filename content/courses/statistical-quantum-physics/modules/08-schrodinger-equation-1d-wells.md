# Time-Independent Schrödinger Equation, Probability Current, and 1D Wells

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Schrödinger Wave Mechanics and Stationary States

The non-relativistic dynamics of a quantum particle of mass $m$ moving in a real scalar potential $V(\mathbf{r}, t)$ is governed by the **time-dependent Schrödinger equation (TDSE)**:

$$i\hbar\frac{\partial \Psi(\mathbf{r}, t)}{\partial t} = \hat{H}\Psi(\mathbf{r}, t) = \left[-\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r}, t)\right]\Psi(\mathbf{r}, t).$$

Under Born's statistical interpretation, $\rho(\mathbf{r}, t) \equiv |\Psi(\mathbf{r}, t)|^2$ is the probability density per unit volume, requiring global normalization $\int |\Psi(\mathbf{r}, t)|^2\,d^3r = 1$ for bound states. When the potential $V(\mathbf{r})$ is static, separating variables $\Psi(\mathbf{r}, t) = \psi(\mathbf{r}) e^{-i E t/\hbar}$ converts the TDSE into the eigenvalue problem known as the **time-independent Schrödinger equation (TISE)**:

$$-\frac{\hbar^2}{2m}\nabla^2\psi(\mathbf{r}) + V(\mathbf{r})\psi(\mathbf{r}) = E\,\psi(\mathbf{r}).$$

Because $\hat{H}$ is Hermitian on square-integrable functions satisfying physical boundary conditions, all energy eigenvalues $E$ are strictly real, eigenstates with distinct eigenvalues are orthogonal, and any general state $\Psi(\mathbf{r}, 0) = \sum_n c_n \psi_n(\mathbf{r})$ evolves simply by attaching stationary phase factors $e^{-i E_n t / \hbar}$ to each basis component.

## 2. First-Principles Derivation: Continuity Conservation, Infinite vs. Finite Square Wells, and the Nodal Theorem

### 2.1 Local Probability Conservation and Probability Current $\mathbf{J}$

To verify that Schrödinger evolution conserves total probability locally (not merely globally), differentiate $\rho = \Psi^*\Psi$ with respect to time using the TDSE and its complex conjugate $-i\hbar\frac{\partial \Psi^*}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\Psi^* + V\Psi^*$ (valid because $V(\mathbf{r}, t)$ is real):

$$\frac{\partial \rho}{\partial t} = \Psi^*\frac{\partial \Psi}{\partial t} + \frac{\partial \Psi^*}{\partial t}\Psi = \frac{1}{i\hbar}\left[\Psi^*\left(-\frac{\hbar^2}{2m}\nabla^2\Psi + V\Psi\right) - \left(-\frac{\hbar^2}{2m}\nabla^2\Psi^* + V\Psi^*\right)\Psi\right].$$

The potential terms $\Psi^* V \Psi - V \Psi^*\Psi$ cancel identically! Applying the vector product rule $\nabla\cdot(\Psi^*\nabla\Psi - \Psi\nabla\Psi^*) = \Psi^*\nabla^2\Psi - \Psi\nabla^2\Psi^*$ casts the remainder into an exact **continuity equation**:

$$\frac{\partial |\Psi|^2}{\partial t} + \nabla\cdot\mathbf{J} = 0, \qquad \mathbf{J}(\mathbf{r}, t) \equiv \frac{\hbar}{2 m i}\left(\Psi^*\nabla\Psi - \Psi\nabla\Psi^*\right) = \frac{\hbar}{m}\operatorname{Im}\!\left(\Psi^*\nabla\Psi\right).$$

Integrating over all space and applying the divergence theorem gives $\frac{d}{dt}\int |\Psi|^2 d^3r = -\oint \mathbf{J}\cdot d\mathbf{A} = 0$ for normalizable wavefunctions vanishing at infinity. In 1D:
- Any real stationary bound state $\psi_n(x)$ (or real state multiplied by a constant global phase $e^{i\phi_0}$) has $\operatorname{Im}(\psi^*\psi') = 0$, hence zero net probability flux $J = 0$.
- A traveling plane wave $\psi(x) = A e^{i k x}$ carries uniform steady flux $J = |A|^2 (\hbar k / m) = \rho\,v_{\text{group}}$.
- Across any finite potential discontinuity at $x = x_0$, integrating the 1D TISE from $x_0 - \epsilon$ to $x_0 + \epsilon$ as $\epsilon \to 0$ proves that **both $\psi(x)$ and $\psi'(x)$ must be continuous** (guaranteeing continuous $J$); only an infinite Dirac-delta spike or infinite hard wall permits a jump in $\psi'(x)$.

### 2.2 Exact Infinite 1D Square Well Spectrum and Correspondence Limit

For an impenetrable box $V(x) = 0$ on $0 < x < L$ and $V(x) = \infty$ outside, finiteness of kinetic energy forces $\psi(x) = 0$ for $x \le 0$ and $x \ge L$, so continuity of $\psi$ imposes Dirichlet boundary conditions $\psi(0) = \psi(L) = 0$. Inside the well, $\psi'' + k^2\psi = 0$ with $k = \sqrt{2mE}/\hbar$ has general solution $A\sin(kx) + B\cos(kx)$. Setting $\psi(0) = 0$ forces $B = 0$, and setting $\psi(L) = A\sin(kL) = 0$ for nontrivial $A \neq 0$ quantizes $k_n L = n\pi$ ($n = 1, 2, 3, \dots$):

$$\psi_n(x) = \sqrt{\frac{2}{L}}\sin\!\left(\frac{n\pi x}{L}\right), \qquad E_n = \frac{\hbar^2 k_n^2}{2m} = \frac{n^2 \pi^2 \hbar^2}{2 m L^2} = \frac{n^2 h^2}{8 m L^2}.$$

Integrating $x^2 \psi_n^2(x)$ by parts yields the exact spatial moments:

$$\langle x \rangle_n = \frac{L}{2}, \qquad \langle x^2 \rangle_n = L^2\left(\frac{1}{3} - \frac{1}{2 n^2 \pi^2}\right), \qquad \sigma_x^{(n)} = L\sqrt{\frac{1}{12} - \frac{1}{2 n^2 \pi^2}}.$$

Since $\langle p^2 \rangle_n = 2 m E_n = (n\pi\hbar/L)^2$ and $\langle p \rangle_n = 0$, the ground-state uncertainty product is $\sigma_x^{(1)}\sigma_p^{(1)} = \hbar\sqrt{\frac{\pi^2}{12} - \frac{1}{2}} \approx 0.568\,\hbar > \frac{\hbar}{2}$ (strictly exceeding the Gaussian minimum). As $n \to \infty$, $\langle x^2 \rangle_n \to L^2/3$, reproducing the uniform classical box distribution (**Bohr correspondence principle**).

### 2.3 Symmetric Finite 1D Square Well and Transcendental Quantization

Consider a symmetric finite well of width $L = 2a$ and depth $V_0 > 0$: $V(x) = -V_0$ for $|x| < a$ and $V(x) = 0$ for $|x| > a$. Because $V(-x) = V(x)$, the Hamiltonian commutes with spatial parity $[\hat{H}, \hat{\Pi}] = 0$, allowing every bound eigenstate ($-V_0 < E < 0$) to be chosen either **even** ($\psi(-x) = +\psi(x)$) or **odd** ($\psi(-x) = -\psi(x)$). Defining interior wavenumber $k = \sqrt{2m(E + V_0)}/\hbar$ and exterior evanescent decay constant $\kappa = \sqrt{-2mE}/\hbar$:

- **Even solutions:** $\psi(x) = A\cos(kx)$ for $|x| < a$ and $\psi(x) = C e^{-\kappa |x|}$ for $|x| > a$. Matching logarithmic derivative $\psi'(a)/\psi(a)$ eliminates $A$ and $C$:
  $$-k\tan(ka) = -\kappa \implies k\tan(ka) = \kappa.$$
- **Odd solutions:** $\psi(x) = B\sin(kx)$ for $|x| < a$ and $\psi(x) = \operatorname{sgn}(x)\,D e^{-\kappa |x|}$ for $|x| > a$. Matching $\psi'(a)/\psi(a)$ gives:
  $$k\cot(ka) = -\kappa \implies -k\cot(ka) = \kappa.$$

Introduce the dimensionless variables $z \equiv k a$, $y \equiv \kappa a$, and **dimensionless well strength** $z_0 \equiv \frac{a}{\hbar}\sqrt{2 m V_0}$. Because $k^2 + \kappa^2 = 2 m V_0 / \hbar^2$, the pair $(z, y)$ lies on the quarter-circle $z^2 + y^2 = z_0^2$, converting both matching equations into dimensionless **transcendental bound-state equations**:

$$\tan z = \frac{\sqrt{z_0^2 - z^2}}{z} \quad (\text{even}), \qquad -\cot z = \frac{\sqrt{z_0^2 - z^2}}{z} \quad (\text{odd}).$$

Three structural theorems follow immediately by inspecting intersections of $\tan z$ and $-\cot z$ with the monotone decreasing curve $\sqrt{z_0^2 - z^2}/z$:
1. **Universal bound state in 1D:** Because $\sqrt{z_0^2 - z^2}/z \to +\infty$ as $z \to 0^+$ while $\tan z$ starts at $0$ and blows up at $\pi/2$, **every symmetric 1D attractive well supports at least one even bound state** regardless of how shallow $V_0$ is (unlike 3D spherical wells, which require $z_0 > \pi/2$).
2. **Exact bound-state count:** New states enter whenever $z_0$ crosses integer multiples of $\pi/2$ (odd states at $\pi/2, 3\pi/2, \dots$; even states at $0, \pi, 2\pi, \dots$), giving exactly $N_{\text{bound}} = \lceil 2 z_0 / \pi \rceil$ bound levels.
3. **Evanescent energy lowering:** Because the wavefunction leaks into $|x| > a$ with penetration depth $\delta = 1/\kappa$, the effective half-wavelength widens beyond $2a$, forcing $z_n < n\pi/2$ and strictly lowering $E_n + V_0 = \frac{\hbar^2 z_n^2}{2 m a^2}$ below the infinite-well value $E_{n,\infty} = \frac{\hbar^2 (n\pi/2)^2}{2 m a^2}$.

### 2.4 Non-Degeneracy and Sturm–Liouville Nodal Theorem in 1D

For any 1D bound state ($E < \lim_{|x|\to\infty} V(x)$), two linearly independent solutions $\psi_1, \psi_2$ at the same energy $E$ would have constant Wronskian $W = \psi_1 \psi_2' - \psi_1' \psi_2$ (since $W' = \psi_1\psi_2'' - \psi_1''\psi_2 = 0$). Because both must decay to zero at $x \to \pm\infty$, $W = 0$ identically, proving that **1D bound states are strictly non-degenerate**.

Furthermore, comparing two adjacent bound energies $E_n < E_{n+1}$ via the Sturm comparison identity $\frac{d}{dx}(\psi_n \psi_{n+1}' - \psi_n' \psi_{n+1}) = -\frac{2m}{\hbar^2}(E_{n+1} - E_n)\psi_n\psi_{n+1}$ shows that between any two consecutive zeros of $\psi_n$, the higher-energy state $\psi_{n+1}$ must curve more sharply toward the axis and cross zero at least once. By induction from the nodeless ground state $\psi_1$ (which minimizes kinetic curvature $\int |\psi'|^2 dx$), the $n$-th 1D bound state ($n = 1, 2, 3, \dots$) possesses **strictly $n - 1$ interior nodes**, alternating even and odd parity in symmetric potentials.

## 3. Quantitative Scaling & Regime Comparison Table

| 1D Potential Model | Quantization Condition | Energy Scaling $E_n$ | Bound-State Count & Nodes | Physical Limit / Signature |
| --- | --- | --- | --- | --- |
| Infinite square well ($L = 2a$) | $k_n L = n\pi$ ($z_n = n\pi/2$) | $\frac{n^2 h^2}{8 m L^2} \propto n^2 L^{-2}$ | Infinite; $n-1$ nodes | Hard walls; $\psi'(0), \psi'(L)$ discontinuous; zero penetration |
| Deep finite well ($z_0 \gg \pi/2$) | $z_n \approx \frac{n\pi}{2}\left(1 - \frac{1}{z_0}\right)$ | $E_n + V_0 \approx E_{n,\infty}\left(1 - \frac{2}{z_0}\right)$ | $\lceil 2 z_0 / \pi \rceil$ bound states | Penetration depth $\delta = 1/\kappa \ll a$ softens confinement |
| Shallow finite well ($z_0 \ll 1$) | $z_1 \approx z_0 - \frac{1}{2}z_0^3$ | $E_1 \approx -\frac{2 m a^2 V_0^2}{\hbar^2} = -V_0 z_0^2$ | Strictly $1$ even state ($0$ nodes) | Weakly bound halo ($\delta \gg a$); approaches $\delta$-well limit |
| Traveling plane wave ($E > V$) | Continuous $k = \sqrt{2m(E-V)}/\hbar$ | $E = V + \frac{\hbar^2 k^2}{2m}$ | Continuous spectrum | Steady flux $J = |A|^2 \hbar k / m \neq 0$; unnormalizable |
| Stationary bound superposition | $\Psi = c_1\psi_1 e^{-iE_1 t/\hbar} + c_2\psi_2 e^{-iE_2 t/\hbar}$ | $\langle H \rangle = |c_1|^2 E_1 + |c_2|^2 E_2$ | Sloshing $|\Psi|^2$ at $\omega_{21} = \frac{E_2 - E_1}{\hbar}$ | Nonzero oscillating current $J(x,t)$ while total norm conserved |

## 4. Worked Example: Infinite vs. Finite Quantum Well and Plane-Wave Flux

Consider an electron of effective mass $m^* = 0.20\,m_e$ confined in a 1D quantum well of width $L = 6.00\text{ nm}$ ($a = 3.00\text{ nm}$), first with infinite barriers and then with finite barrier height $V_0 = 250\text{ meV}$, plus a free-space plane wave with $|A|^2 = 1.00 \times 10^{9}\text{ m}^{-1}$ and $k = 5.00 \times 10^{9}\text{ m}^{-1}$:

1. **Infinite-well ground level and dipole transition wavelength:**
   $$E_{1,\infty} = \frac{(6.62607015 \times 10^{-34})^2}{8(0.20 \times 9.109384 \times 10^{-31})(6.00 \times 10^{-9})^2} = 8.3676 \times 10^{-21}\text{ J} = 52.23\text{ meV},$$
   $$E_{2,\infty} = 4 E_{1,\infty} = 208.91\text{ meV}, \qquad \Delta E_{2\leftarrow 1} = 3 E_{1,\infty} = 156.68\text{ meV} \implies \lambda = \frac{hc}{\Delta E} = 7.913\ \mu\text{m}.$$
2. **Finite-well ($V_0 = 250\text{ meV}$, $a = 3.00\text{ nm}$) transcendental ground state:**
   First compute the dimensionless well strength:
   $$z_0 = \frac{a}{\hbar}\sqrt{2 m^* V_0} = \frac{\pi}{2}\sqrt{\frac{V_0}{E_{1,\infty}}} = \frac{\pi}{2}\sqrt{\frac{250.0}{52.2264}} = 3.4367.$$
   Since $2 z_0 / \pi = 2.188$, the finite well supports exactly $\lceil 2.188 \rceil = 3$ bound states (two even, one odd). Solving the even transcendental condition $\tan z_1 = \sqrt{3.4367^2 - z_1^2}/z_1$ on $(0, \pi/2)$ yields $z_1 = 1.2108$ (with $\kappa_1 a = \sqrt{z_0^2 - z_1^2} = 3.2164$, so penetration depth $\delta_1 = a / 3.2164 = 0.933\text{ nm}$). The resulting ground-state energy above the well bottom is:
   $$E_1 + V_0 = \frac{\hbar^2 z_1^2}{2 m^* a^2} = E_{1,\infty}\left(\frac{2 z_1}{\pi}\right)^2 = 52.2264\left(\frac{2.4215}{\pi}\right)^2 = 31.03\text{ meV},$$
   a $40.6\%$ energy reduction relative to the infinite-wall idealization!
3. **Free-electron plane-wave probability current:**
   $$J = |A|^2 \frac{\hbar k}{m_e} = (1.00 \times 10^{9})\frac{(1.054572 \times 10^{-34})(5.00 \times 10^{9})}{9.109384 \times 10^{-31}} = 5.788 \times 10^{14}\text{ s}^{-1}.$$

## 5. Model Breakdown & Experimental Confounders

1. **Position-dependent effective mass (BenDaniel–Duke matching):** In real semiconductor heterostructures (e.g., GaAs/AlGaAs quantum wells), the barrier effective mass $m_b^*$ differs from the well effective mass $m_w^*$. Preserving probability current continuity $J \propto \frac{1}{m^*}\operatorname{Im}(\psi^*\psi')$ across the interface requires matching $\frac{1}{m^*}\frac{d\psi}{dx}$ rather than $\frac{d\psi}{dx}$, modifying the transcendental matching factor to $\frac{m_b^*}{m_w^*} k\tan(ka) = \kappa$.
2. **Band non-parabolicity and subband mixing:** At high confinement energies ($E_1 + V_0 \gtrsim 0.1\,E_g$), $E(k)$ deviates from quadratic $\hbar^2 k^2/(2m^*)$ via Kane $\mathbf{k}\cdot\mathbf{p}$ coupling to valence bands, shifting transition wavelengths redward relative to simple parabolic predictions.
3. **Self-consistent space-charge bending and excitonic binding:** Doped quantum wells accumulate electrostatic band bending (requiring coupled Poisson–Schrödinger solutions), while optical absorption spectra measure electron–hole **excitons** whose Coulomb binding energy shifts absorption peaks below bare single-particle intersubband gaps.
4. **Interface roughness and monolayer fluctuations:** Atomic-scale step fluctuations of $\pm 1$ monolayer ($\sim 0.3\text{ nm}$) in narrow wells shift $E_1 \propto L^{-2}$ by $10\text{–}15\%$, inhomogeneously broadening spectral peaks.

*Scope boundary:* All well widths, effective masses, and barrier offsets above are synthetic idealized models without semiconductor foundry process, epitaxial growth, or optoelectronics hardware certification claims.
