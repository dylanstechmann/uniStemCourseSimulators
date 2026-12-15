# Time-Independent Schrödinger Equation, Probability Current, and 1D Wells

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Schrödinger Dynamics, Stationary States, and Probability Conservation

Quantum state evolution of a non-relativistic particle of mass $m$ in potential $V(x, t)$ obeys the time-dependent Schrödinger equation:

$$i\hbar \frac{\partial \Psi(x, t)}{\partial t} = \hat{H}\Psi = \left[-\frac{\hbar^2}{2m}\frac{\partial^2}{\partial x^2} + V(x, t)\right]\Psi(x, t),$$

where $|\Psi(x, t)|^2$ is the Born probability density. Taking the time derivative of $\rho = |\Psi|^2$ yields the local continuity equation $\partial\rho/\partial t + \partial J/\partial x = 0$ with **probability current density**:

$$J(x, t) = \frac{\hbar}{2 m i}\left(\Psi^* \frac{\partial \Psi}{\partial x} - \Psi \frac{\partial \Psi^*}{\partial x}\right) = \frac{\hbar}{m}\operatorname{Im}\!\left(\Psi^* \frac{\partial \Psi}{\partial x}\right).$$

For a time-independent potential $V(x)$, separating variables $\Psi(x, t) = \psi(x) e^{-i E t / \hbar}$ reduces the dynamics to the **time-independent Schrödinger equation (TISE)**:

$$-\frac{\hbar^2}{2m}\frac{d^2\psi}{dx^2} + V(x)\psi(x) = E\psi(x).$$

Normalizable stationary states have real $\psi(x)$ (up to a global phase) and therefore carry zero net current ($J = 0$), whereas plane-wave scattering states $A e^{i k x}$ carry uniform flux $J = |A|^2 (\hbar k / m)$.

## 2. Infinite Square Well and Node Counting

Confining a particle strictly to $0 < x < L$ ($V = 0$ inside, $V = \infty$ outside) enforces $\psi(0) = \psi(L) = 0$. Solving $\psi'' = -k^2\psi$ with $k = \sqrt{2mE}/\hbar$ quantizes wavevectors $k_n = n\pi/L$ ($n = 1, 2, 3, \dots$):

$$\psi_n(x) = \sqrt{\frac{2}{L}}\sin\!\left(\frac{n\pi x}{L}\right), \qquad E_n = \frac{n^2 \pi^2 \hbar^2}{2 m L^2} = \frac{n^2 h^2}{8 m L^2}.$$

Key structural properties hold across all 1D bound eigenstates:
- **Zero-point energy:** $E_1 > 0$ because confining $\Delta x \le L$ requires nonzero momentum spread $\Delta p \gtrsim \hbar/L$.
- **Node theorem:** The $n$-th bound state ($n = 1, 2, \dots$) has exactly $n - 1$ interior nodes; higher curvature corresponds to higher kinetic energy.
- **Orthonormality and expectation values:** $\int_0^L \psi_m^*(x)\psi_n(x)\,dx = \delta_{mn}$, $\langle x \rangle_n = L/2$, and $\langle x^2 \rangle_n = L^2\left(\frac{1}{3} - \frac{1}{2 n^2 \pi^2}\right)$. As $n \to \infty$, $\langle x^2 \rangle_n \to L^2/3$, matching the classical uniform box average (correspondence principle).

## 3. Finite Square Well, Even/Odd Parity, and Evanescent Tails

For a symmetric finite well $V(x) = -V_0$ for $|x| < a$ and $V(x) = 0$ for $|x| > a$ (bound states $-V_0 < E < 0$), parity symmetry $[H, \hat{\Pi}] = 0$ splits eigenstates into even and odd functions. Inside $|x| < a$, $k = \sqrt{2m(V_0 + E)}/\hbar$; outside $|x| > a$, $\kappa = \sqrt{-2mE}/\hbar$ governs exponential decay $\psi(x) \propto e^{-\kappa |x|}$. Matching $\psi'/\psi$ across $x = a$ yields transcendental quantization conditions in dimensionless variables $z = k a$ and $z_0 = \frac{a}{\hbar}\sqrt{2 m V_0}$:

$$\tan z = \frac{\sqrt{z_0^2 - z^2}}{z} \quad (\text{even}), \qquad -\cot z = \frac{\sqrt{z_0^2 - z^2}}{z} \quad (\text{odd}).$$

Every symmetric 1D attractive well possesses at least one even bound state regardless of how shallow $V_0$ is, whereas odd bound states appear only when $z_0 > \pi/2$. Penetration into the classically forbidden region lowers kinetic curvature and therefore lowers bound-state energies below infinite-well levels of identical width $L = 2a$.

## 4. Worked Example: Quantum Well Levels, Transition Wavelength, and Plane-Wave Flux

Consider an electron of effective mass $m^* = 0.20\,m_e$ confined to a 1D infinite quantum well of width $L = 6.00\text{ nm}$, and separately a free-space electron plane wave $\psi(x) = A e^{i k x}$ with $|A|^2 = 1.00 \times 10^{9}\text{ m}^{-1}$ and $k = 5.00 \times 10^{9}\text{ m}^{-1}$:

1. **Ground-state confinement energy $E_1$:**
   $$E_1 = \frac{(6.62607 \times 10^{-34})^2}{8 (0.20 \times 9.10938 \times 10^{-31})(6.00 \times 10^{-9})^2} = 8.3676 \times 10^{-21}\text{ J} = 52.23\text{ meV}.$$
2. **First dipole transition energy $\Delta E_{2\leftarrow 1}$ and photon wavelength:**
   $$E_2 = 4 E_1 = 208.90\text{ meV}, \qquad \Delta E = E_2 - E_1 = 3 E_1 = 156.68\text{ meV} = 2.5103 \times 10^{-20}\text{ J},$$
   $$\lambda = \frac{hc}{\Delta E} = \frac{1.98645 \times 10^{-25}}{2.5103 \times 10^{-20}} = 7.913 \times 10^{-6}\text{ m} = 7.913\text{ }\mu\text{m}.$$
3. **Plane-wave probability current:**
   $$J = |A|^2 \frac{\hbar k}{m_e} = (1.00 \times 10^{9})\frac{(1.054572 \times 10^{-34})(5.00 \times 10^{9})}{9.10938 \times 10^{-31}} = 5.788 \times 10^{14}\text{ s}^{-1}.$$

## 5. Model Assumptions and Scope Boundaries

The effective-mass infinite well ignores finite conduction-band offsets, non-parabolic band dispersion, and interface strain or self-consistent Coulomb band bending. Real heterostructures also break strict 1D separability when in-plane carrier scattering couples subbands. All parameters here are idealized synthetic models without semiconductor foundry or optoelectronics fabrication guidance.
