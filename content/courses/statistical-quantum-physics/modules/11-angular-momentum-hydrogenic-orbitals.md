# Angular Momentum Quantization, Central Potentials, and Hydrogenic Orbitals

**Course:** Statistical Mechanics & Quantum Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental calibration, clinical, or regulatory claims.

## 1. Orbital Angular Momentum Algebra and Eigenstates

In three dimensions, orbital angular momentum $\hat{\mathbf{L}} = \hat{\mathbf{r}} \times \hat{\mathbf{p}}$ obeys cyclic commutation relations $[\hat{L}_x, \hat{L}_y] = i\hbar \hat{L}_z$ (and permutations). Because distinct Cartesian components do not commute, at most one component—conventionally $\hat{L}_z = -i\hbar \frac{\partial}{\partial\phi}$—can share simultaneous eigenstates with the squared magnitude $\hat{L}^2 = \hat{L}_x^2 + \hat{L}_y^2 + \hat{L}_z^2$.

Using angular ladder operators $\hat{L}_\pm = \hat{L}_x \pm i\hat{L}_y$ shows that simultaneous eigenstates—the **spherical harmonics** $Y_l^m(\theta, \phi)$—satisfy quantized eigenvalues:

$$\hat{L}^2 Y_l^m = \hbar^2 l(l + 1) Y_l^m, \qquad \hat{L}_z Y_l^m = \hbar m Y_l^m,$$

where $l = 0, 1, 2, \dots$ and $m \in \{-l, -l+1, \dots, +l\}$ ($2l + 1$ states per $l$). For any state with $l > 0$, $|\mathbf{L}| = \hbar\sqrt{l(l+1)} > \hbar l \ge |L_z|$, so the angular momentum vector never aligns strictly along the $z$-axis (transverse components retain nonzero quantum uncertainty $\langle L_x^2 + L_y^2\rangle = \hbar^2[l(l+1) - m^2]$).

## 2. Central-Potential Separation and Effective Centrifugal Barrier

For any spherically symmetric potential $V(r)$, separating $\psi_{nlm}(r,\theta,\phi) = R_{nl}(r) Y_l^m(\theta, \phi) = \frac{u_{nl}(r)}{r} Y_l^m(\theta, \phi)$ reduces the 3D Schrödinger equation to a 1D radial equation on $r > 0$:

$$-\frac{\hbar^2}{2\mu}\frac{d^2 u}{dr^2} + \left[V(r) + \frac{\hbar^2 l(l+1)}{2\mu r^2}\right] u(r) = E\,u(r), \qquad u(0) = 0,$$

where $\mu = \frac{m_1 m_2}{m_1 + m_2}$ is the reduced mass. The $\frac{\hbar^2 l(l+1)}{2\mu r^2}$ term acts as a repulsive **centrifugal barrier** pushing high-$l$ states away from the origin ($R_{nl}(r) \propto r^l$ near $r \to 0$).

## 3. Hydrogenic Bound States, Rydberg Spectrum, and Radial Probability Density

For an electron in the Coulomb field of nuclear charge $+Z e$, $V(r) = -\frac{Z e^2}{4\pi \varepsilon_0 r}$, normalizable solutions exist only at discrete principal quantum numbers $n = 1, 2, 3, \dots$ with $0 \le l \le n - 1$:

$$E_n = -\frac{Z^2 R_y}{n^2} \approx -\frac{13.6057\,Z^2}{n^2}\text{ eV}, \qquad a_0 = \frac{4\pi\varepsilon_0 \hbar^2}{\mu e^2} \approx 0.0529177\text{ nm},$$

where $R_y = 13.6057\text{ eV}$ (infinite-mass Rydberg limit) and $a_0$ is the Bohr radius. Including both orbital degeneracy ($2l+1$) and electron spin ($2$), the non-relativistic Coulomb degeneracy of level $n$ is $2 \sum_{l=0}^{n-1}(2l+1) = 2 n^2$, because $1/r$ possesses an accidental Runge-Lenz symmetry mixing different $l$ values at identical $n$.

The **radial probability density** to find the electron in shell $[r, r+dr]$ is $P_{nl}(r) = r^2 |R_{nl}(r)|^2$ (note the crucial $r^2$ Jacobian factor). For the hydrogenic $1s$ ground state ($n=1, l=0$), $R_{10}(r) = 2(Z/a_0)^{3/2} e^{-Zr/a_0}$, giving $P_{10}(r) = 4 (Z/a_0)^3 r^2 e^{-2Zr/a_0}$. Differentiating $dP_{10}/dr = 0$ locates the most probable radius $r_{\text{mp}} = a_0/Z$, whereas the mean radius is $\langle r \rangle_{10} = \frac{3}{2} a_0/Z$. More generally, for circular states ($l = n - 1$), $r_{\text{mp}} = n^2 a_0 / Z$, and across all $(n, l)$ states $\langle r \rangle_{nl} = \frac{a_0}{2Z}\left[3n^2 - l(l+1)\right]$.

## 4. Worked Example: Hydrogenic Transitions, Angular Magnitude, and $\text{He}^+$ Radial Shells

Consider a singly ionized helium ion $\text{He}^+$ ($Z = 2$, neglecting reduced-mass shift) and a $3d$ electron ($n = 3, l = 2$):

1. **Lyman-$\alpha$ analog ($n = 2 \to 1$) photon energy and wavelength in $\text{He}^+$ ($Z = 2$):**
   $$E_1 = -13.6057 \times 4 = -54.4228\text{ eV}, \qquad E_2 = -13.6057 \times \frac{4}{4} = -13.6057\text{ eV},$$
   $$\Delta E = E_2 - E_1 = 40.817\text{ eV}, \qquad \lambda = \frac{hc}{\Delta E} = \frac{1239.842\text{ eV}\cdot\text{nm}}{40.817\text{ eV}} = 30.376\text{ nm}.$$
2. **Angular momentum magnitude and maximum $L_z$ for $l = 2$:**
   $$|\mathbf{L}| = \hbar\sqrt{2(3)} = \sqrt{6}\,\hbar = 2.4495\,\hbar, \qquad L_{z,\max} = 2\hbar, \qquad \theta_{\min} = \arccos\!\left(\frac{2}{\sqrt{6}}\right) = 35.26^\circ.$$
3. **Most probable and mean radius for $\text{He}^+$ ($Z = 2$) in $1s$ ($n=1, l=0$):**
   $$r_{\text{mp}, 1s} = \frac{a_0}{2} = 0.02646\text{ nm}, \qquad \langle r \rangle_{1s} = \frac{3 a_0}{4} = 0.03969\text{ nm}.$$

## 5. Model Assumptions and Scope Boundaries

The pure Coulomb hydrogenic model neglects finite nuclear reduced mass ($\mu \approx m_e(1 - m_e/M_{\text{nuc}})$), relativistic fine structure (spin-orbit coupling $\propto \alpha^2 Z^4$), Lamb QED shifts, and multi-electron screening in $Z > 1$ neutral atoms (which lifts the $l$-degeneracy so $E_{ns} < E_{np} < E_{nd}$). All spectra above are idealized pedagogical exercises without astrophysical spectroscopy or radiological isotope claims.
