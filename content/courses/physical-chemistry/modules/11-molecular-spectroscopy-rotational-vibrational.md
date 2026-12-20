# Molecular Spectroscopy: Rotational, Anharmonic Vibrational, and Franck–Condon Transitions

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Pure Rotational Spectroscopy and Centrifugal Distortion

Light absorption and stimulated emission are governed by the electric-dipole **transition moment** $\boldsymbol{\mu}_{fi} = \langle \psi_f | \hat{\boldsymbol{\mu}} | \psi_i \rangle$, whose squared magnitude sets the radiative line intensity (Fermi's golden rule). For pure rotational (microwave) spectroscopy, the gross selection rule demands a nonzero permanent electric dipole moment ($\mu_0 \neq 0$, rendering homonuclear $\text{N}_2, \text{O}_2$ and symmetric $\text{CO}_2, \text{CH}_4$ microwave-inactive), while the specific selection rule allows only $\Delta J = \pm 1$. At high rotational quantum numbers $J$, centrifugal force stretches the chemical bond slightly, adding a negative quartic **centrifugal distortion** correction $D_J \approx 4 B^3 / \tilde{\nu}_e^2$ to the rotational term value:

$$\tilde{F}(J) = B J(J + 1) - D_J J^2(J + 1)^2, \qquad \tilde{\nu}_{J \to J+1} = 2 B (J + 1) - 4 D_J (J + 1)^3 \quad [\text{cm}^{-1}].$$

Rigid-rotor lines thus appear at constant spacing $2B$, enabling direct bond-length inversion $r_e = \sqrt{h / (8\pi^2 c \mu B)}$, while tiny high-$J$ convergence measures bond stiffness via $D_J$.

## 2. Anharmonic Vibrational Bands and Electronic Transitions

Infrared vibrational absorption requires the dipole moment to vary along the normal coordinate ($(\partial\mu/\partial x)_0 \neq 0$). Real diatomic potential curves soften at large extension and dissociate smoothly to a finite equilibrium well depth $D_e$, accurately modeled by the **Morse potential** $V(x) = D_e(1 - e^{-a x})^2$. Anharmonicity causes vibrational spacings to compress progressively toward the dissociation limit and relaxes strict harmonic selection rules to allow weak overtones ($v = 0 \to 2, 3, \dots$). At optical/UV wavelengths, electronic excitation occurs on femtosecond timescales far faster than nuclear vibration, producing vertical vibronic progressions governed by the **Franck–Condon principle**.

## 3. First-Principles Derivation: Dipole Selection Rules, Morse Birge–Sponer Convergence, $P/R$-Branch Structure, and Franck–Condon Overlap

### 3.1 Electric-Dipole Selection Rules ($\Delta J = \pm 1$, $\Delta v = \pm 1$)

Expand the diatomic dipole operator along bond stretch $x = r - r_e$ around equilibrium:

$$\hat{\mu}_z(x, \theta) = \hat{\mu}(x)\cos\theta = \left[\mu_0 + \left(\frac{d\mu}{dx}\right)_0 x + \frac{1}{2}\left(\frac{d^2\mu}{dx^2}\right)_0 x^2 + \cdots\right]\cos\theta.$$

For a separable rovibrational eigenstate $|v, J, m_J\rangle = |v\rangle |J, m_J\rangle$, the $z$-polarized transition dipole moment factorizes cleanly into vibrational and rotational integrals:

$$\langle v', J', m_J' | \hat{\mu}_z | v, J, m_J \rangle = \left[\mu_0 \delta_{v'v} + \left(\frac{d\mu}{dx}\right)_0 \langle v' | \hat{x} | v \rangle + \cdots\right]\langle J', m_J' | \cos\theta | J, m_J \rangle.$$

Evaluating each factor analytically proves both specific selection rules:
1. **Vibrational selection rule ($\Delta v = \pm 1$):** Substituting the harmonic ladder operator $\hat{x} = \sqrt{\frac{\hbar}{2\mu\omega}}(\hat{a} + \hat{a}^\dagger)$ gives:
   $$\langle v' | \hat{x} | v \rangle = \sqrt{\frac{\hbar}{2\mu\omega}}\left(\sqrt{v}\,\delta_{v',v-1} + \sqrt{v+1}\,\delta_{v',v+1}\right),$$
   which vanishes unless $\Delta v = v' - v = \pm 1$ (and requires electrical dipole slope $(d\mu/dx)_0 \neq 0$). Mechanical anharmonicity (mixing harmonic states) and electrical anharmonicity ($\frac{1}{2}\mu'' x^2$ containing $\hat{a}^2, \hat{a}^{\dagger 2}$) unlock weaker overtones $\Delta v = \pm 2, \pm 3$.
2. **Rotational selection rule ($\Delta J = \pm 1$):** Applying the exact spherical-harmonic recurrence identity:
   $$\cos\theta\,Y_J^{m_J}(\theta, \phi) = \sqrt{\frac{(J+1)^2 - m_J^2}{(2J+1)(2J+3)}}\,Y_{J+1}^{m_J} + \sqrt{\frac{J^2 - m_J^2}{(2J-1)(2J+1)}}\,Y_{J-1}^{m_J}$$
   and invoking orthonormality $\langle J', m_J' | J'', m_J'' \rangle = \delta_{J'J''}\delta_{m_J' m_J''}$ proves that $\langle J', m_J' | \cos\theta | J, m_J \rangle$ is nonzero if and only if $\Delta J = \pm 1$ (with $\Delta m_J = 0$ for $z$-polarized light, or $\Delta m_J = \pm 1$ for $x, y$ polarizations).

### 3.2 Anharmonic Morse Oscillator and Birge–Sponer Convergence

Expanding the Morse potential $V(x) = D_e(1 - e^{-a x})^2 \approx D_e a^2 x^2 - D_e a^3 x^3 + \cdots$ identifies the harmonic force constant $k = 2 D_e a^2$ and harmonic wavenumber $\tilde{\nu}_e = \frac{a}{2\pi c}\sqrt{2 D_e / \mu}$. Solving the 1D Schrödinger equation with $V(x)$ analytically yields the exact quadratic vibrational term values:

$$\tilde{G}(v) = \tilde{\nu}_e\left(v + \frac{1}{2}\right) - \tilde{\nu}_e x_e\left(v + \frac{1}{2}\right)^2 \quad [\text{cm}^{-1}], \qquad x_e = \frac{h c \tilde{\nu}_e}{4 D_e} = \frac{\tilde{\nu}_e}{4 \tilde{D}_e}.$$

Directly evaluating transition wavenumbers from $v = 0$ separates $\tilde{\nu}_e$ and $\tilde{\nu}_e x_e$:

$$\tilde{\nu}_{0\to 1} = \tilde{G}(1) - \tilde{G}(0) = \tilde{\nu}_e - 2\tilde{\nu}_e x_e, \qquad \tilde{\nu}_{0\to 2} = \tilde{G}(2) - \tilde{G}(0) = 2\tilde{\nu}_e - 6\tilde{\nu}_e x_e.$$

Eliminating $\tilde{\nu}_e$ gives the diagnostic anharmonicity defect $2\tilde{\nu}_{0\to 1} - \tilde{\nu}_{0\to 2} = 2\tilde{\nu}_e x_e$. Successive level gaps $\Delta\tilde{G}_{v+1/2} = \tilde{G}(v+1) - \tilde{G}(v) = \tilde{\nu}_e - 2\tilde{\nu}_e x_e(v + 1)$ decrease strictly linearly with $v$ and converge to zero at the dissociation bound $v_{\max} + 1 = 1/(2 x_e)$. Summing all spacings from $v = 0$ to $v_{\max}$ (the triangular area under the **Birge–Sponer** plot $\Delta\tilde{G}_{v+1/2}$ vs. $v + 1$) yields:

$$\tilde{D}_e = \frac{\tilde{\nu}_e^2}{4\tilde{\nu}_e x_e}, \qquad \tilde{D}_0 = \tilde{D}_e - \tilde{G}(0) = \frac{\tilde{\nu}_e^2}{4\tilde{\nu}_e x_e} - \left(\frac{1}{2}\tilde{\nu}_e - \frac{1}{4}\tilde{\nu}_e x_e\right).$$

### 3.3 Rovibrational $P/R$-Branch Line Spacing and Combination Differences

Because vibrational stretching slightly increases average bond length, the effective rotational constant decreases linearly with $v$: $B_v = B_e - \alpha_e(v + \frac{1}{2})$. Writing rovibrational term values $\tilde{S}(v, J) = \tilde{G}(v) + B_v J(J+1)$ for a $v = 0 \to 1$ band ($\Delta J = \pm 1$; $\Delta J = 0$ $Q$-branch forbidden for $^1\Sigma$ linear molecules) generates the **R-branch** ($J \to J+1$, $J \ge 0$) and **P-branch** ($J \to J-1$, $J \ge 1$):

$$\tilde{\nu}_R(J) = \tilde{\nu}_{01} + (B_1 + B_0)(J + 1) + (B_1 - B_0)(J + 1)^2,$$

$$\tilde{\nu}_P(J) = \tilde{\nu}_{01} - (B_1 + B_0)J + (B_1 - B_0)J^2.$$

Defining the unified running index $m = J + 1$ ($m = 1, 2, \dots$ for $R$) and $m = -J$ ($m = -1, -2, \dots$ for $P$) unifies both branches into a single parabola $\tilde{\nu}(m) = \tilde{\nu}_{01} + (B_1 + B_0)m - \alpha_e m^2$. Near band center, $R(0) - P(1) = 2(B_1 + B_0) \approx 4 B_e$ defines the characteristic central gap. Subtracting pairs of lines sharing a common upper or lower state isolates $B_0$ and $B_1$ independently via **combination differences**:

$$\tilde{\nu}_R(J - 1) - \tilde{\nu}_P(J + 1) = 4 B_0\left(J + \frac{1}{2}\right), \qquad \tilde{\nu}_R(J) - \tilde{\nu}_P(J) = 4 B_1\left(J + \frac{1}{2}\right).$$

Because $B_1 - B_0 = -\alpha_e < 0$, $P$-branch lines spread apart at high $J$ while $R$-branch lines crowd together and eventually fold back at a **band head** $m_{\text{head}} = (B_1 + B_0)/(2\alpha_e)$.

### 3.4 Franck–Condon Vibronic Overlap and Poisson Intensity Progression

Within the Born–Oppenheimer factorization $|\Psi_{ev}\rangle = |\psi_e(\mathbf{r}; R)\rangle |\chi_v(R)\rangle$ and dipole operator $\hat{\boldsymbol{\mu}} = \hat{\boldsymbol{\mu}}_e + \hat{\boldsymbol{\mu}}_N$, electronic orthogonality ($\langle \psi_{e'} | \psi_{e''} \rangle = 0$) annihilates the nuclear dipole term, leaving:

$$\boldsymbol{\mu}_{fi} = \int \chi_{v'}^*(R)\,\boldsymbol{\mu}_{e'e''}(R)\,\chi_{v''}(R)\,dR \approx \boldsymbol{\mu}_{e'e''}(R_e)\,\langle \chi_{v'} | \chi_{v''} \rangle.$$

Vibronic peak intensities therefore scale with the squared vibrational overlap integral—the **Franck–Condon factor** $F_{v'v''} = |\langle v' | v'' \rangle|^2$. For two harmonic electronic states sharing angular frequency $\omega$ but displaced in equilibrium bond length by $\Delta R = R_e' - R_e''$, expressing the displaced ground state $|0''\rangle = \hat{D}(-\sqrt{S_{\text{HR}}})|0'\rangle$ via the coherent displacement operator with dimensionless **Huang–Rhys factor** $S_{\text{HR}} = \frac{\mu \omega}{2\hbar}(\Delta R)^2$ yields the exact **Poisson progression** from $v'' = 0$:

$$F_{v', 0} = |\langle v' | 0'' \rangle|^2 = \frac{S_{\text{HR}}^{v'}}{v'!}\,e^{-S_{\text{HR}}}, \qquad \sum_{v'=0}^\infty F_{v', 0} = 1.$$

When $\Delta R = 0$ ($S_{\text{HR}} = 0$), only the $0 \to 0$ vertical transition appears; when bond length elongates strongly upon excitation ($S_{\text{HR}} > 1$), the absorption envelope shifts cleanly to peak near $v' \approx S_{\text{HR}}$ while fluorescence mirrors it red-shifted (Stokes shift).

## 4. Quantitative Scaling and Regime Comparison

| Spectroscopic domain | Typical wavenumber [$\text{cm}^{-1}$] | Primary selection rules | Dominant structural observable | Leading non-ideal correction |
| --- | --- | --- | --- | --- |
| Pure rotational (microwave) | $0.5\text{–}100$ | $\mu_0 \neq 0$, $\Delta J = \pm 1$ | Bond length $r_e$ from $2B$ spacing | Centrifugal distortion $-4 D_J (J+1)^3$ |
| Rovibrational IR ($0 \to 1$) | $400\text{–}4000$ | $(d\mu/dx)_0 \neq 0$, $\Delta v = \pm 1$, $\Delta J = \pm 1$ | Force constant $k$; $B_0, B_1$ via $P/R$ | Vibration–rotation $\alpha_e$, band head |
| Anharmonic overtone IR ($0 \to 2, 3$) | $2000\text{–}12{,}000$ | Morse mixing / $\mu'' \neq 0$ | $\tilde{\nu}_e x_e$ and Birge–Sponer $D_0$ | Cubic Dunham $\tilde{\nu}_e y_e$ & long-range tail |
| Vibronic UV–vis (Franck–Condon) | $12{,}500\text{–}50{,}000$ | Dipole-allowed $\psi_{e'} \leftrightarrow \psi_{e''}$; no $\Delta v$ restriction | Excited-state shift $|\Delta R|$ via $S_{\text{HR}}$ | Frequency mismatch ($\omega' \neq \omega''$) & Herzberg–Teller |

## 5. Worked Example: Morse Parameters and Birge–Sponer Dissociation

Suppose a synthetic diatomic shows its IR fundamental at $\tilde{\nu}_{0\to 1} = 2140.0\text{ cm}^{-1}$ and first overtone at $\tilde{\nu}_{0\to 2} = 4252.0\text{ cm}^{-1}$:

1. **Extract anharmonicity $\tilde{\nu}_e x_e$ and harmonic $\tilde{\nu}_e$:**
   $$2\tilde{\nu}_{0\to 1} - \tilde{\nu}_{0\to 2} = 2(\tilde{\nu}_e - 2\tilde{\nu}_e x_e) - (2\tilde{\nu}_e - 6\tilde{\nu}_e x_e) = 2\tilde{\nu}_e x_e = 4280.0 - 4252.0 = 28.0\text{ cm}^{-1},$$
   giving $\tilde{\nu}_e x_e = 14.0\text{ cm}^{-1}$ and $\tilde{\nu}_e = 2140.0 + 2(14.0) = 2168.0\text{ cm}^{-1}$.
2. **Zero-point energy and Morse dissociation energy:**
   $$\tilde{G}(0) = \frac{2168.0}{2} - \frac{14.0}{4} = 1080.5\text{ cm}^{-1}, \qquad \tilde{D}_e = \frac{(2168.0)^2}{4(14.0)} = 83{,}932.6\text{ cm}^{-1},$$
   $$\tilde{D}_0 = \tilde{D}_e - \tilde{G}(0) = 82{,}852.1\text{ cm}^{-1} = 991.1\text{ kJ/mol}.$$

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Linear Birge–Sponer overestimation of true $D_0$:** Real covalent potentials decay at long range as $-C_6 / r^6$ (softer than the exponential Morse wall), causing high-$v$ Birge–Sponer plots to curve downward; extrapolating linearly from $v = 0, 1, 2$ routinely overestimates true experimental $D_0$ by $15\text{–}30\%$ (while ionic bonds with $-1/r$ tails curve upward and underestimate $D_0$).
2. **Fundamental-only harmonic/Morse degeneracy:** Observing only $\tilde{\nu}_{0\to 1}$ determines $\tilde{\nu}_e - 2\tilde{\nu}_e x_e$ alone and cannot distinguish a harmonic oscillator from an anharmonic Morse bond unless an overtone ($\tilde{\nu}_{0\to 2}$) or hot band ($1 \to 2$) is recorded.
3. **Thermal $J$-population and nuclear-spin alternation:** Rovibrational line intensities depend not only on transition dipoles but also on Boltzmann populations $(2J+1)e^{-hcBJ(J+1)/(k_B T)}$ and, for symmetric homonuclear diatomics, nuclear-spin statistical weights that attenuate or extinguish alternating odd/even $J$ lines.
4. **Doppler, collisional, and solvent broadening:** Finite gas temperature ($v_{\text{th}}$), pressure broadening, and condensed-phase solvent collisions smear discrete $P/R$ lines into continuous vibrational envelopes, obscuring $B_0, B_1$ unless jet-cooled or low-pressure high-resolution spectra are acquired.

### 6.2 Scope Boundaries

All spectral constants, potentials, and intensities above are synthetic instructional models with no analytical-instrument operating protocols, laser-safety directives, or clinical diagnostic claims.
