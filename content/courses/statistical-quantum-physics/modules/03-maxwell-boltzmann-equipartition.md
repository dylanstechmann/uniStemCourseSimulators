# Classical Ideal Gas, Maxwell-Boltzmann Speeds, and Equipartition Limits

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Continuous Classical Phase Space and the Ideal Gas

Applying the canonical ensemble to a dilute gas of non-interacting particles transitions discrete sums over quantum states into continuous phase-space integrals. By the semiclassical correspondence principle (verified explicitly by counting particle-in-a-box eigenstates in $d$ spatial dimensions), each independent canonical coordinate-momentum pair $(q_j, p_j)$ occupies a quantum phase-space cell of area $h = 2\pi\hbar$. For a single monatomic particle of mass $m$ inside a 3D container of volume $V$ with translational Hamiltonian $H_{\text{tr}} = \frac{p_x^2 + p_y^2 + p_z^2}{2m}$, the single-particle translational partition function is:

$$z_{\text{tr}}(T, V) = \frac{1}{h^3}\int_V d^3r \int_{\mathbb{R}^3} d^3p\,\exp\!\left(-\frac{p_x^2 + p_y^2 + p_z^2}{2 m k_B T}\right) = \frac{V}{h^3}\left(\int_{-\infty}^{\infty} e^{-\beta p_x^2 / (2m)}\,dp_x\right)^3.$$

Evaluating the Gaussian integral $\int_{-\infty}^{\infty} e^{-\alpha u^2}\,du = \sqrt{\pi/\alpha}$ with $\alpha = \beta/(2m)$ yields:

$$z_{\text{tr}}(T, V) = \frac{V}{h^3}\left(2\pi m k_B T\right)^{3/2} = \frac{V}{\lambda_{\text{th}}^3}, \qquad \lambda_{\text{th}} \equiv \frac{h}{\sqrt{2\pi m k_B T}},$$

where $\lambda_{\text{th}}$ is the **thermal de Broglie wavelength**. Because internal molecular motions (electronic, rotational, and vibrational) decouple approximately from center-of-mass translation, the single-molecule partition function factorizes as $z_1 = z_{\text{tr}}\,z_{\text{rot}}\,z_{\text{vib}}\,z_{\text{el}}$, enabling clean separation of classical speed statistics, generalized equipartition, and quantum mode freeze-out.

## 2. First-Principles Derivation: Maxwell-Boltzmann Speeds, Generalized Equipartition, and the Gibbs Paradox

### 2.1 Maxwell-Boltzmann 3D Velocity and Speed Distribution

For a classical particle of mass $m$ in canonical equilibrium at temperature $T$, the probability density in 3D velocity space $\mathbf{v} = (v_x, v_y, v_z) = \mathbf{p}/m$ factorizes into three independent zero-mean Gaussian components, each with variance $\langle v_x^2 \rangle = k_B T / m$:

$$P(v_x, v_y, v_z)\,d^3v = \left(\frac{m}{2\pi k_B T}\right)^{3/2} \exp\!\left(-\frac{m(v_x^2 + v_y^2 + v_z^2)}{2 k_B T}\right) dv_x\,dv_y\,dv_z.$$

Transforming to spherical coordinates in velocity space with volume element $d^3v = v^2 \sin\theta\,dv\,d\theta\,d\phi$ and integrating over the solid angle $\int d\Omega = 4\pi$ converts the 3D isotropic Gaussian into the 1D **Maxwell-Boltzmann speed distribution** $f(v)$ on $v \in [0, \infty)$:

$$f(v)\,dv = 4\pi \left(\frac{m}{2\pi k_B T}\right)^{3/2} v^2 \exp\!\left(-\frac{m v^2}{2 k_B T}\right) dv.$$

Notice the physical origin of the $v^2$ prefactor: although the zero-velocity microstate $\mathbf{v} = \mathbf{0}$ has the highest probability density in Cartesian velocity space, the spherical shell of speeds $[v, v+dv]$ has surface area $4\pi v^2$, which vanishes at $v = 0$. The competition between the rising geometric shell weight $v^2$ and the decaying Boltzmann factor $e^{-mv^2/(2k_B T)}$ skews $f(v)$ positively and generates three distinct characteristic speeds:

1. **Most probable speed $v_{\text{mp}}$:** Setting $\frac{d}{dv}\!\left(v^2 e^{-\alpha v^2}\right) = (2v - 2\alpha v^3)e^{-\alpha v^2} = 0$ with $\alpha = m/(2k_B T)$ gives $\alpha v_{\text{mp}}^2 = 1$:
   $$v_{\text{mp}} = \sqrt{\frac{2 k_B T}{m}}.$$
2. **Mean speed $\bar{v} = \langle v \rangle$:** Using the standard integral $\int_0^\infty v^3 e^{-\alpha v^2}\,dv = \frac{1}{2\alpha^2}$:
   $$\bar{v} = 4\pi\left(\frac{\alpha}{\pi}\right)^{3/2}\frac{1}{2\alpha^2} = \frac{2}{\sqrt{\pi\alpha}} = \sqrt{\frac{8 k_B T}{\pi m}} \approx 1.12838\,v_{\text{mp}}.$$
3. **Root-mean-square speed $v_{\text{rms}} = \sqrt{\langle v^2 \rangle}$:** Using $\int_0^\infty v^4 e^{-\alpha v^2}\,dv = \frac{3\sqrt{\pi}}{8\alpha^{5/2}}$:
   $$\langle v^2 \rangle = 4\pi\left(\frac{\alpha}{\pi}\right)^{3/2}\frac{3\sqrt{\pi}}{8\alpha^{5/2}} = \frac{3}{2\alpha} = \frac{3 k_B T}{m} \implies v_{\text{rms}} = \sqrt{\frac{3 k_B T}{m}} \approx 1.22474\,v_{\text{mp}}.$$

The strict hierarchy $v_{\text{mp}} < \bar{v} < v_{\text{rms}}$ holds universally at every temperature because $\langle v^2 \rangle - \bar{v}^2 = \sigma_v^2 = (3 - 8/\pi)(k_B T/m) > 0$.

### 2.2 Generalized Equipartition Theorem and Virial Scaling

Let $\mathbf{x} = (q_1, \dots, q_f, p_1, \dots, p_f)$ denote the full set of canonical phase-space coordinates of a classical Hamiltonian $H(\mathbf{x})$. Compute the canonical expectation value $\left\langle x_i \frac{\partial H}{\partial x_j} \right\rangle$ directly by integrating over $x_j$ by parts:

$$\left\langle x_i \frac{\partial H}{\partial x_j} \right\rangle = \frac{1}{Z_{\text{cl}}}\int d\Gamma\, x_i \frac{\partial H}{\partial x_j} e^{-\beta H} = -\frac{1}{\beta Z_{\text{cl}}}\int d\Gamma\, x_i \frac{\partial}{\partial x_j}\!\left(e^{-\beta H}\right).$$

Integrating by parts with respect to $x_j$ gives a boundary term $\left[-\frac{1}{\beta Z_{\text{cl}}} x_i e^{-\beta H}\right]_{x_{j,\min}}^{x_{j,\max}}$ plus the volume integral. Whenever $H \to +\infty$ at the limits of $x_j$ (infinite momentum or confining potential walls), the boundary term vanishes identically, leaving $\frac{\partial x_i}{\partial x_j} = \delta_{ij}$:

$$\left\langle x_i \frac{\partial H}{\partial x_j} \right\rangle = \frac{\delta_{ij}}{\beta Z_{\text{cl}}} \int d\Gamma\, e^{-\beta H} = \delta_{ij}\,k_B T.$$

This **generalized equipartition theorem** immediately yields two powerful corollaries:
- **Quadratic terms:** For every independent coordinate entering as $H = \cdots + c_j x_j^2$, $x_j \frac{\partial H}{\partial x_j} = 2 c_j x_j^2$, so $\langle c_j x_j^2 \rangle = \frac{1}{2} k_B T$ per molecule ($\frac{1}{2} R T$ per mole).
- **Power-law / anharmonic potentials:** If a $d$-dimensional potential $V(\mathbf{r})$ is homogeneous of degree $n$ (so $V(\lambda \mathbf{r}) = \lambda^n V(\mathbf{r})$, e.g., $V(r) = c r^n$), Euler's homogeneous function theorem states $\sum_{i=1}^d r_i \frac{\partial V}{\partial r_i} = n V$. Summing the generalized equipartition identity over all $d$ position coordinates gives $n\langle V \rangle = d\,k_B T$, so:

$$\langle V \rangle = \frac{d}{n}\,k_B T, \qquad \langle K \rangle = \frac{d}{2}\,k_B T, \qquad C_{V,m} = d\left(\frac{1}{2} + \frac{1}{n}\right) R.$$

For a 3D quartic oscillator ($d = 3, n = 4$, $H = \frac{p^2}{2m} + c r^4$), classical potential energy is only $\frac{3}{4} k_B T$ instead of the harmonic $\frac{3}{2} k_B T$, giving $C_{V,m} = \frac{9}{4} R$ rather than $3R$!

### 2.3 Quantum Freezing-Out of Molecular Internal Modes

Classical equipartition breaks down whenever $k_B T$ falls below discrete quantum level spacings. For a heteronuclear diatomic molecule of moment of inertia $I$ and bond vibrational frequency $\omega$, define $\Theta_{\text{rot}} = \frac{\hbar^2}{2 I k_B}$ and $\Theta_{\text{vib}} = \frac{\hbar\omega}{k_B}$:
- **Rotational partition function:** $z_{\text{rot}} = \sum_{J=0}^\infty (2J+1)e^{-J(J+1)\Theta_{\text{rot}}/T}$. For $T \gg \Theta_{\text{rot}}$, Euler–Maclaurin summation gives $z_{\text{rot}} \approx T/\Theta_{\text{rot}}$ (or $T/(2\Theta_{\text{rot}})$ for symmetric homonuclear diatomics) and $C_{V,\text{rot}} \to R$. For $T \ll \Theta_{\text{rot}}$, rotation freezes out exponentially.
- **Vibrational partition function:** Summing $E_v = (v + \frac{1}{2})\hbar\omega$ gives $z_{\text{vib}} = \frac{e^{-u/2}}{1 - e^{-u}}$ with $u \equiv \Theta_{\text{vib}}/T$. Differentiating twice gives the exact **Einstein vibrational heat capacity**:

$$U_{\text{vib}} = N k_B \Theta_{\text{vib}}\left(\frac{1}{2} + \frac{1}{e^u - 1}\right), \qquad C_{V,\text{vib}} = R\,u^2\,\frac{e^u}{(e^u - 1)^2}.$$

As $T \gg \Theta_{\text{vib}}$ ($u \to 0$), $C_{V,\text{vib}} \to R$; as $T \ll \Theta_{\text{vib}}$ ($u \to \infty$), $C_{V,\text{vib}} \approx R u^2 e^{-u} \to 0$, explaining why room-temperature $\text{N}_2$ ($\Theta_{\text{vib}} \approx 3370\text{ K}$) exhibits $C_{V,m} \approx \frac{5}{2} R$ rather than $\frac{7}{2} R$.

### 2.4 Ideal-Gas Gibbs Paradox and the $1/N!$ Indistinguishability Factor

If $N$ identical monatomic gas particles are treated naively as distinguishable ($Z_N^{\text{dist}} = z_{\text{tr}}^N = (V / \lambda_{\text{th}}^3)^N$), computing $S = -\partial(-k_B T \ln Z_N^{\text{dist}})/\partial T$ yields:

$$S^{\text{dist}}(T, V, N) = N k_B \left[\ln\!\left(\frac{V}{\lambda_{\text{th}}^3}\right) + \frac{3}{2}\right].$$

This expression is **non-extensive**: removing a partition between two identical gas chambers $(T, V, N)$ and $(T, V, N)$ produces an unphysical entropy jump $\Delta S_{\text{mix}} = S^{\text{dist}}(T, 2V, 2N) - 2 S^{\text{dist}}(T, V, N) = 2 N k_B \ln 2 > 0$, even though reinserting the partition restores the identical macrostate reversibly (**Gibbs paradox**). Because identical quantum particles cannot be tagged, permuting $N$ particles among distinct occupied single-particle states leaves the physical quantum state unchanged, overcounting classical phase-space volume by $N!$ in the dilute regime ($n \lambda_{\text{th}}^3 \ll 1$):

$$Z_N = \frac{z_{\text{tr}}^N}{N!} = \frac{1}{N!}\left(\frac{V}{\lambda_{\text{th}}^3}\right)^N.$$

Applying Stirling's $\ln N! \approx N\ln N - N$ subtracts $N\ln N - N$ from $\ln Z_N^{\text{dist}}$, replacing $V$ with the intensive specific volume $V/N$ and adding $+1$ inside the brackets to restore exact extensivity (the **Sackur–Tetrode** form derived further in Module 4):

$$S(T, V, N) = N k_B \left[\ln\!\left(\frac{V}{N \lambda_{\text{th}}^3}\right) + \frac{5}{2}\right], \qquad \Delta S_{\text{mix}}(\text{identical gases}) = 0.$$

## 3. Quantitative Scaling & Regime Comparison Table

| Physical Regime | Characteristic Condition | Active Degrees / Energy | Molar Heat Capacity $C_{V,m}$ | Breakdown / Transition Boundary |
| --- | --- | --- | --- | --- |
| Monatomic ideal gas | $n\lambda_{\text{th}}^3 \ll 1$, $k_B T \ll \Delta E_{\text{el}}$ | $3$ translational quadratic terms | $\frac{3}{2} R = 12.47\text{ J/(mol}\cdot\text{K)}$ | Quantum degeneracy at $n\lambda_{\text{th}}^3 \sim 1$ or ionization |
| Cryogenic diatomic gas | $T \ll \Theta_{\text{rot}} \ll \Theta_{\text{vib}}$ | Translation only ($J=0, v=0$) | $\frac{3}{2} R$ | Rotational onset near $T \sim \Theta_{\text{rot}}$ |
| Room-$T$ diatomic gas | $\Theta_{\text{rot}} \ll T \ll \Theta_{\text{vib}}$ | $3$ trans. + $2$ rot. ($f = 5$) | $\frac{5}{2} R = 20.79\text{ J/(mol}\cdot\text{K)}$ | Vibrational excitation near $T \sim 0.2\,\Theta_{\text{vib}}$ |
| High-$T$ harmonic diatomic | $T \gg \Theta_{\text{vib}}$ | $3$ trans. + $2$ rot. + $2$ vib. ($f = 7$) | $\frac{7}{2} R = 29.10\text{ J/(mol}\cdot\text{K)}$ | Bond anharmonicity and thermal dissociation |
| 3D classical $r^n$ oscillator | $H = \frac{p^2}{2m} + c r^n$, $k_B T \gg \Delta E$ | $\langle K\rangle = \frac{3}{2}k_B T$, $\langle V\rangle = \frac{3}{n}k_B T$ | $3\left(\frac{1}{2} + \frac{1}{n}\right) R$ ($\frac{9}{4}R$ for $n=4$) | Quantum level discreteness at low $T$ |

## 4. Worked Example: Molecular Speeds, Vibrational Freeze-Out, and Anharmonic Equipartition

Evaluate a synthetic diatomic gas with molecular mass $m = 4.6517 \times 10^{-26}\text{ kg}$ ($28.01\text{ g/mol}$), vibrational temperature $\Theta_{\text{vib}} = 3000\text{ K}$, and rotational temperature $\Theta_{\text{rot}} = 2.88\text{ K}$ at $T = 600\text{ K}$, plus a separate classical 3D quartic oscillator model:

1. **Maxwell–Boltzmann characteristic speeds at $T = 600\text{ K}$:**
   $$v_{\text{mp}} = \sqrt{\frac{2(1.380649 \times 10^{-23})(600)}{4.6517 \times 10^{-26}}} = 596.80\text{ m/s},$$
   $$\bar{v} = \sqrt{\frac{4}{\pi}}\,v_{\text{mp}} = 673.41\text{ m/s}, \qquad v_{\text{rms}} = \sqrt{\frac{3}{2}}\,v_{\text{mp}} = 730.92\text{ m/s}.$$
2. **Partial vibrational excitation at $u = \Theta_{\text{vib}} / T = 3000 / 600 = 5.00$:**
   $$C_{V,\text{vib}} = R\,(5.00)^2\,\frac{e^{5.00}}{(e^{5.00} - 1)^2} = (8.31446)(25.0)\frac{148.413}{147.413^2} = 1.4196\text{ J/(mol}\cdot\text{K)}.$$
   Since $T = 600\text{ K} \gg \Theta_{\text{rot}}$, translation and rotation contribute $\frac{5}{2} R = 20.786\text{ J/(mol}\cdot\text{K)}$, yielding total $C_{V,m} = 22.206\text{ J/(mol}\cdot\text{K)}$ ($17.1\%$ of full vibrational equipartition).
3. **Generalized equipartition for a classical 3D quartic oscillator ($H = \frac{p^2}{2m} + c r^4$):**
   With $d = 3$ and $n = 4$, $\langle K \rangle = \frac{3}{2} k_B T$ and $\langle V \rangle = \frac{3}{4} k_B T$, so molar heat capacity is:
   $$C_{V,m} = \left(\frac{3}{2} + \frac{3}{4}\right) R = \frac{9}{4}(8.31446) = 18.708\text{ J/(mol}\cdot\text{K)},$$
   strictly lower than the harmonic Dulong–Petit value $3R = 24.943\text{ J/(mol}\cdot\text{K)}$ because the steeper quartic walls store half as much average potential energy per coordinate.

## 5. Model Breakdown & Experimental Confounders

1. **Homonuclear nuclear-spin symmetry (ortho/para states):** In symmetric diatomics such as $\text{H}_2$ ($\Theta_{\text{rot}} \approx 85\text{ K}$), total wavefunction antisymmetry under proton exchange couples even rotational $J$ exclusively to the nuclear spin singlet (para) and odd $J$ to the triplet (ortho). Because ortho–para conversion is slow without paramagnetic catalysts, cryogenic measurements often observe non-equilibrium frozen $3:1$ mixtures whose $C_{V,\text{rot}}(T)$ differs markedly from equilibrium curves.
2. **Real-gas intermolecular forces and virial corrections:** At high pressures or near the critical point, Lennard-Jones attraction and hard-core repulsion add interaction potential energy to $H$, producing nonzero internal pressure $(\partial U / \partial V)_T \neq 0$ and excess heat capacity beyond ideal-gas equipartition.
3. **Anharmonicity, centrifugal stretching, and dissociation:** Real molecular bonds soften at high vibrational amplitude (Morse potential), shrinking upper level spacings and pushing high-$T$ $C_{V,\text{vib}}$ slightly above $R$ before chemical dissociation absorbs large latent enthalpies.
4. **Relativistic speed cutoff:** The classical non-relativistic Maxwell-Boltzmann tail assigns nonzero probability to speeds $v > c$; when $k_B T \gtrsim 0.05\,m c^2$, it must be replaced by the relativistic **Maxwell–Jüttner distribution** $f(\gamma) \propto \gamma^2 \beta e^{-\gamma m c^2 / (k_B T)}$.

*Scope boundary:* All molecular masses, rotational/vibrational temperatures, and anharmonic oscillators above are synthetic pedagogical models without chemical process engineering, thermochemical database calibration, or industrial plant design claims.
