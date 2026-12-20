# Angular Momentum Quantization, Central Potentials, and Hydrogenic Orbitals

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Rotational Symmetry in Three Dimensions

When a quantum particle moves in a spherically symmetric central potential $V(r)$ depending solely on radial distance $r = |\mathbf{r}|$, the Hamiltonian $\hat{H} = \frac{\hat{\mathbf{p}}^2}{2\mu} + V(r)$ is invariant under all 3D spatial rotations. By Noether's theorem in quantum mechanics, the generators of infinitesimal rotations—the three Cartesian components of **orbital angular momentum** $\hat{\mathbf{L}} = \hat{\mathbf{r}} \times \hat{\mathbf{p}}$—all commute with $\hat{H}$: $[\hat{H}, \hat{L}_i] = 0$.

Unlike classical vectors whose three components can be known simultaneously, distinct Cartesian components of $\hat{\mathbf{L}}$ fail to commute with each other, enforcing a purely algebraic quantization of both squared magnitude $\hat{L}^2$ and projection $\hat{L}_z$. Separating the 3D Schrödinger equation into spherical harmonics $Y_\ell^m(\theta, \phi)$ and a 1D radial equation then explains centrifugal barriers, hydrogenic Rydberg spectra, nodal topology, and the accidental $n^2$ orbital degeneracy of the $1/r$ Coulomb potential.

## 2. First-Principles Derivation: Angular Momentum Algebra, Centrifugal Radial Equation, and Coulomb Degeneracy

### 2.1 Commutator Algebra and Algebraic Quantization of $\hat{L}^2$ and $\hat{L}_z$

From $\hat{L}_i = \sum_{j,k} \varepsilon_{ijk} \hat{r}_j \hat{p}_k$ and canonical commutators $[\hat{r}_a, \hat{p}_b] = i\hbar\delta_{ab}$, direct expansion proves the cyclic **$SO(3)$ angular-momentum commutator algebra**:

$$[\hat{L}_x, \hat{L}_y] = i\hbar\hat{L}_z, \qquad [\hat{L}_y, \hat{L}_z] = i\hbar\hat{L}_x, \qquad [\hat{L}_z, \hat{L}_x] = i\hbar\hat{L}_y,$$

or compactly $[\hat{L}_i, \hat{L}_j] = i\hbar\sum_k \varepsilon_{ijk}\hat{L}_k$. While distinct components do not commute, the **Casimir operator** $\hat{L}^2 \equiv \hat{L}_x^2 + \hat{L}_y^2 + \hat{L}_z^2$ commutes with every component:

$$[\hat{L}^2, \hat{L}_z] = [\hat{L}_x^2, \hat{L}_z] + [\hat{L}_y^2, \hat{L}_z] = \hat{L}_x(-i\hbar\hat{L}_y) + (-i\hbar\hat{L}_y)\hat{L}_x + \hat{L}_y(i\hbar\hat{L}_x) + (i\hbar\hat{L}_x)\hat{L}_y = 0.$$

Hence $\hat{L}^2$ and $\hat{L}_z$ share simultaneous normalized eigenstates $|\lambda, m\rangle$ obeying $\hat{L}^2|\lambda, m\rangle = \hbar^2\lambda|\lambda, m\rangle$ and $\hat{L}_z|\lambda, m\rangle = \hbar m|\lambda, m\rangle$. Introduce the **angular ladder operators** $\hat{L}_\pm \equiv \hat{L}_x \pm i\hat{L}_y$ (note $\hat{L}_+^\dagger = \hat{L}_-$). Their commutators and operator products follow directly from $[\hat{L}_i, \hat{L}_j] = i\hbar\varepsilon_{ijk}\hat{L}_k$:

$$[\hat{L}_z, \hat{L}_\pm] = \pm\hbar\hat{L}_\pm, \qquad [\hat{L}^2, \hat{L}_\pm] = 0, \qquad \hat{L}_\mp \hat{L}_\pm = \hat{L}_x^2 + \hat{L}_y^2 \mp \hbar\hat{L}_z = \hat{L}^2 - \hat{L}_z^2 \mp \hbar\hat{L}_z.$$

Applying $\hat{L}_z(\hat{L}_\pm|\lambda, m\rangle) = \hbar(m \pm 1)(\hat{L}_\pm|\lambda, m\rangle)$ shows $\hat{L}_\pm$ steps $m$ by $\pm 1$ while keeping $\lambda$ fixed. Because $\langle\lambda, m|(\hat{L}_x^2 + \hat{L}_y^2)|\lambda, m\rangle = \hbar^2(\lambda - m^2) \ge 0$, $m^2$ is strictly bounded above by $\lambda$. Therefore the ladder must terminate at both a top state $m_{\max} \equiv \ell$ ($\hat{L}_+|\lambda, \ell\rangle = 0$) and a bottom state $m_{\min}$ ($\hat{L}_-|\lambda, m_{\min}\rangle = 0$):

1. Applying $\hat{L}_-\hat{L}_+ = \hat{L}^2 - \hat{L}_z^2 - \hbar\hat{L}_z$ to $|\lambda, \ell\rangle$ gives $\lambda - \ell^2 - \ell = 0 \implies \lambda = \ell(\ell + 1)$.
2. Applying $\hat{L}_+\hat{L}_- = \hat{L}^2 - \hat{L}_z^2 + \hbar\hat{L}_z$ to $|\lambda, m_{\min}\rangle$ gives $\lambda = m_{\min}(m_{\min} - 1) = \ell(\ell + 1)$, which (since $m_{\min} \le \ell$) forces $m_{\min} = -\ell$.
3. Because stepping from $-\ell$ to $+\ell$ takes an integer number $k = 2\ell \in \{0, 1, 2, \dots\}$ of unit steps, abstract angular momentum allows integer or half-integer $\ell$. For **orbital** angular momentum in position space ($\hat{L}_z = -i\hbar\frac{\partial}{\partial\phi}$), single-valuedness $\psi(\phi + 2\pi) = \psi(\phi)$ restricts $e^{im(\phi+2\pi)} = e^{im\phi}$, forcing integer $\ell \in \{0, 1, 2, \dots\}$ and $m \in \{-\ell, -\ell + 1, \dots, +\ell\}$ ($2\ell + 1$ states):

$$\hat{L}^2 Y_\ell^m(\theta, \phi) = \hbar^2 \ell(\ell + 1) Y_\ell^m(\theta, \phi), \qquad \hat{L}_z Y_\ell^m(\theta, \phi) = \hbar m\,Y_\ell^m(\theta, \phi).$$

Notice that for $\ell > 0$, $|\mathbf{L}| = \hbar\sqrt{\ell(\ell+1)} > \hbar\ell \ge |L_z|$, so the transverse uncertainty $\langle\hat{L}_x^2 + \hat{L}_y^2\rangle = \hbar^2[\ell(\ell+1) - m^2] > 0$ prevents the angular-momentum vector from ever aligning strictly along $\hat{\mathbf{z}}$.

### 2.2 Separation in Spherical Coordinates and Effective Centrifugal Potential

Writing the 3D Laplacian in spherical coordinates isolates the angular derivatives precisely into $-\hat{L}^2/\hbar^2$:

$$\nabla^2\psi = \frac{1}{r}\frac{\partial^2(r\psi)}{\partial r^2} - \frac{\hat{L}^2}{\hbar^2 r^2}\psi.$$

Substituting the product ansatz $\psi_{n\ell m}(r, \theta, \phi) = R_{n\ell}(r) Y_\ell^m(\theta, \phi) = \frac{u_{n\ell}(r)}{r} Y_\ell^m(\theta, \phi)$ converts the 3D TISE into an exact 1D Schrödinger equation for the reduced radial function $u_{n\ell}(r) = r R_{n\ell}(r)$ on $r \in (0, \infty)$ with boundary condition $u_{n\ell}(0) = 0$ (required for finite radial probability at the origin):

$$-\frac{\hbar^2}{2\mu}\frac{d^2 u_{n\ell}}{dr^2} + V_{\text{eff}}(r)\,u_{n\ell}(r) = E\,u_{n\ell}(r), \qquad V_{\text{eff}}(r) \equiv V(r) + \frac{\hbar^2 \ell(\ell + 1)}{2\mu r^2},$$

where $\mu = \frac{m_e M_{\text{nuc}}}{m_e + M_{\text{nuc}}}$ is the reduced mass. For a hydrogenic Coulomb potential $V(r) = -\frac{Z e^2}{4\pi\varepsilon_0 r}$, rewriting $V_{\text{eff}}(r)$ in terms of the Bohr radius $a_0 = \frac{4\pi\varepsilon_0 \hbar^2}{\mu e^2} \approx 0.0529177\text{ nm}$ and Rydberg constant $R_y = \frac{\hbar^2}{2\mu a_0^2} \approx 13.6057\text{ eV}$ gives:

$$V_{\text{eff}}(r) = -\frac{2 Z R_y a_0}{r} + \frac{\ell(\ell + 1) R_y a_0^2}{r^2}.$$

For $\ell \ge 1$, the repulsive $1/r^2$ **centrifugal barrier** dominates at small $r$ (forcing $R_{n\ell}(r) \propto r^\ell$ near $r = 0$, so only $s$-orbitals with $\ell = 0$ have nonzero density at the nucleus!), while the $-1/r$ Coulomb well dominates at large $r$. Differentiating $\frac{d V_{\text{eff}}}{dr} = 0$ locates the **effective radial potential minimum**:

$$\frac{2 Z R_y a_0}{r_{\min}^2} - \frac{2\ell(\ell + 1) R_y a_0^2}{r_{\min}^3} = 0 \implies r_{\min} = \frac{\ell(\ell + 1)}{Z}\,a_0, \qquad V_{\text{eff}}(r_{\min}) = -\frac{Z^2 R_y}{\ell(\ell + 1)}.$$

### 2.3 Hydrogenic Spectrum, Radial Probability Density, and $n^2$ Degeneracy

For bound states ($E < 0$), define dimensionless radial coordinate $\rho = \kappa r$ with $\kappa = \sqrt{-2\mu E}/\hbar$ and asymptotic decay $u(\rho) = \rho^{\ell+1} e^{-\rho} v(\rho)$. Substituting into the radial ODE yields the **associated Laguerre recursion** for $v(\rho) = \sum_{j=0}^\infty c_j \rho^j$:

$$\frac{c_{j+1}}{c_j} = \frac{2(j + \ell + 1) - \rho_0}{(j + 1)(j + 2\ell + 2)}, \qquad \rho_0 \equiv \frac{2 Z}{\kappa a_0}.$$

If the series does not terminate, $v(\rho) \sim e^{2\rho}$ and $u(\rho) \sim e^{+\rho}$ diverges unnormalizably as $r \to \infty$. Requiring truncation at radial node count $n_r = j_{\max} \in \{0, 1, 2, \dots\}$ sets $\rho_0 = 2(n_r + \ell + 1) \equiv 2n$, quantizing the **principal quantum number** $n = n_r + \ell + 1 \in \{1, 2, 3, \dots\}$ with $0 \le \ell \le n - 1$ and yielding the exact **Rydberg spectrum**:

$$E_n = -\frac{\hbar^2 \kappa^2}{2\mu} = -\frac{Z^2 R_y}{n^2} \approx -\frac{13.6057\,Z^2}{n^2}\text{ eV}.$$

Remarkably, $E_n$ depends **only on $n = n_r + \ell + 1$** and is completely independent of $\ell$, even though $V_{\text{eff}}(r)$ depends explicitly on $\ell(\ell + 1)$! Summing the $(2\ell + 1)$ magnetic substates across all $\ell = 0, \dots, n - 1$ gives the **orbital shell degeneracy** $n^2$ (and $2n^2$ including electron spin):

$$g_{\text{orb}}(n) = \sum_{\ell=0}^{n-1} (2\ell + 1) = n^2, \qquad g_{\text{total}}(n) = 2 n^2.$$

This "accidental" $\ell$-degeneracy is a direct consequence of a hidden **$SO(4)$ dynamical symmetry** unique to the pure $1/r$ Coulomb potential, generated by the conserved quantum **Laplace–Runge–Lenz vector** $\hat{\mathbf{A}} = \frac{1}{2\mu}(\hat{\mathbf{p}}\times\hat{\mathbf{L}} - \hat{\mathbf{L}}\times\hat{\mathbf{p}}) - \frac{Ze^2}{4\pi\varepsilon_0}\frac{\hat{\mathbf{r}}}{r}$. Finally, the probability of finding the electron in spherical shell $[r, r+dr]$ is $P_{n\ell}(r)\,dr = r^2 |R_{n\ell}(r)|^2\,dr = |u_{n\ell}(r)|^2\,dr$, with exact $n - \ell - 1$ radial nodes, circular-orbit ($\ell = n - 1$) peak $r_{\text{mp}} = n^2 a_0 / Z$, and expectation value $\langle r \rangle_{n\ell} = \frac{a_0}{2Z}\left[3n^2 - \ell(\ell + 1)\right]$.

## 3. Quantitative Scaling & Regime Comparison Table

| Hydrogenic Orbital / Property | Quantum Numbers $(n, \ell, m)$ | Radial Nodes $n - \ell - 1$ | Energy & Radial Scale | Physical / Symmetry Signature |
| --- | --- | --- | --- | --- |
| $1s$ ground state | $(1, 0, 0)$ | $0$ | $E_1 = -Z^2 R_y$, $r_{\text{mp}} = \frac{a_0}{Z}$, $\langle r\rangle = \frac{3a_0}{2Z}$ | Zero centrifugal barrier; finite $|\psi(0)|^2 \propto Z^3$ |
| $2s$ vs. $2p$ shell | $(2, 0, 0)$ vs. $(2, 1, m)$ | $1$ vs. $0$ | Degenerate $E_2 = -\frac{Z^2 R_y}{4}$; $\langle r\rangle = \frac{6a_0}{Z}$ vs. $\frac{5a_0}{Z}$ | $2s$ penetrates nucleus; $2p$ sits in $\ell=1$ pocket |
| Circular state ($3d, 4f, \dots$) | $(n, n-1, m)$ | $0$ | $r_{\text{mp}} = \frac{n^2 a_0}{Z}$; $r_{\min} = \frac{n(n-1)a_0}{Z}$ | Closest quantum analog to circular Bohr orbit |
| General shell $n$ | $0 \le \ell \le n-1$, $|m| \le \ell$ | $0 \le n_r \le n-1$ | $g_{\text{orb}} = n^2$, $g_{\text{tot}} = 2n^2$ | Protected by $SO(4)$ Runge–Lenz symmetry |
| Screened multi-electron atom | $V(r) \neq -Z/r$ | $n - \ell - 1$ preserved | $E_{ns} < E_{np} < E_{nd}$ | Core penetration breaks $SO(4)$ $\ell$-degeneracy |

## 4. Worked Example: $\text{He}^+$ Transitions, Centrifugal Potential Minimum, and Angular Vector Cone

Analyze singly ionized helium $\text{He}^+$ ($Z = 2$, infinite-nuclear-mass limit $R_y = 13.6057\text{ eV}$, $a_0 = 0.0529177\text{ nm}$):

1. **Lyman-$\alpha$ analog ($n = 2 \to 1$) photon energy and wavelength:**
   $$E_1 = -4 R_y = -54.4228\text{ eV}, \qquad E_2 = -R_y = -13.6057\text{ eV},$$
   $$\Delta E = E_2 - E_1 = 40.817\text{ eV}, \qquad \lambda = \frac{hc}{\Delta E} = \frac{1239.842\text{ eV}\cdot\text{nm}}{40.817\text{ eV}} = 30.376\text{ nm}.$$
2. **$1s$ radial probability peak and mean radius ($Z = 2$):**
   $$r_{\text{mp}, 1s} = \frac{a_0}{2} = 0.02646\text{ nm}, \qquad \langle r \rangle_{1s} = \frac{3 a_0}{4} = 0.03969\text{ nm}.$$
3. **Angular momentum vector cone and centrifugal potential minimum for $3d$ ($n = 3, \ell = 2$) in $\text{He}^+$ ($Z = 2$):**
   - Angular magnitude and minimum polar angle: $|\mathbf{L}| = \hbar\sqrt{2(3)} = \sqrt{6}\,\hbar = 2.4495\,\hbar$, $L_{z,\max} = 2\hbar$, $\theta_{\min} = \arccos(2/\sqrt{6}) = 35.26^\circ$.
   - Mean radius: $\langle r \rangle_{3d} = \frac{a_0}{2(2)}[3(9) - 6] = 5.25\,a_0 = 0.2778\text{ nm}$ (for hydrogen $Z = 1$, $10.5\,a_0$).
   - Effective radial potential minimum from $\frac{d V_{\text{eff}}}{dr} = 0$:
     $$r_{\min} = \frac{\ell(\ell + 1)}{Z} a_0 = \frac{6}{2} a_0 = 3 a_0 = 0.1588\text{ nm}, \qquad V_{\text{eff}}(r_{\min}) = -\frac{Z^2 R_y}{\ell(\ell + 1)} = -\frac{4(13.6057)}{6} = -9.0705\text{ eV}.$$
     Notice that $V_{\text{eff}}(r_{\min}) = -9.0705\text{ eV}$ lies cleanly below the $n = 3$ bound eigenvalue $E_3 = -\frac{4}{9} R_y = -6.0470\text{ eV}$, confining the nodeless $3d$ radial wavefunction cleanly inside the centrifugal trough.

## 5. Model Breakdown & Experimental Confounders

1. **Finite nuclear mass and isotope shift:** Replacing bare $m_e$ by reduced mass $\mu = m_e / (1 + m_e/M_{\text{nuc}})$ lowers hydrogen transition frequencies by $0.054\%$ relative to infinite-mass $R_\infty$, producing the measurable spectroscopic **isotope shift** between hydrogen ($^1\text{H}$) and deuterium ($^2\text{H}$).
2. **Relativistic fine structure and QED Lamb shift:** Relativistic kinetic corrections ($\propto p^4$), spin–orbit coupling $\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$, and the Darwin contact term split the $2n^2$ degeneracy at order $\mathcal{O}(\alpha^2 Z^4 R_y)$ into $j = \ell \pm 1/2$ sublevels, while vacuum fluctuations lift the remaining $2s_{1/2}$–$2p_{1/2}$ degeneracy (**Lamb shift**).
3. **Hyperfine nuclear-spin splitting:** Magnetic dipole coupling between electron spin and nuclear spin splits the hydrogen $1s$ ground state into $F = 1$ and $F = 0$ levels separated by the iconic $21\text{ cm}$ ($1420\text{ MHz}$) line.
4. **Multi-electron screening and exchange correlation:** In neutral atoms with $Z \ge 2$, inter-electronic repulsion destroys the pure $1/r$ $SO(4)$ symmetry; lower-$\ell$ orbitals penetrate core shells more effectively and see higher effective nuclear charge $Z_{\text{eff}}$, ordering subshells $E_{ns} < E_{np} < E_{nd}$ and driving the periodic table's Aufbau filling sequence.

*Scope boundary:* All hydrogenic transition wavelengths, radial shells, and centrifugal barrier energies above are idealized theoretical models without astrophysical metrology, radiological isotope analysis, or clinical spectroscopy claims.
