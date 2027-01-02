# Bloch theorem, reciprocal space and tight-binding bands

**Status:** Original reading in partial Materials Science 0.6.0; unreviewed and formative-only. All lattice constants, hopping energies, bandwidths and effective masses are synthetic fictional models. They are not measured band structures, semiconductor process recipes, device specifications or material approvals.

## 1. Periodic potentials, Bloch waves and reciprocal space

An electron moving in an idealized crystal experiences a lattice-periodic potential $V(\mathbf{r})$ satisfying $V(\mathbf{r}+\mathbf{R}) = V(\mathbf{r})$ for every crystal translation vector $\mathbf{R}$. The single-particle Hamiltonian is $H = -\frac{\hbar^2}{2m}\nabla^2 + V(\mathbf{r})$. Because translations commute with $H$, eigenstates can be chosen to transform with a definite phase under each lattice translation. **Bloch's theorem** states that every such eigenstate has the form

$$\psi_{n\mathbf{k}}(\mathbf{r}+\mathbf{R}) = e^{i\mathbf{k}\cdot\mathbf{R}}\psi_{n\mathbf{k}}(\mathbf{r}), \qquad \psi_{n\mathbf{k}}(\mathbf{r}) = e^{i\mathbf{k}\cdot\mathbf{r}}u_{n\mathbf{k}}(\mathbf{r})$$

where $u_{n\mathbf{k}}(\mathbf{r}+\mathbf{R}) = u_{n\mathbf{k}}(\mathbf{r})$ is periodic and $n$ is a band index. The Bloch wave is therefore a plane wave modulated by a lattice-periodic function; the crystal momentum is $\mathbf{p}_{\text{crystal}} = \hbar\mathbf{k}$, and $\mathbf{k}$ is defined only up to a reciprocal lattice vector $\mathbf{G}$.

Reciprocal lattice vectors obey $\mathbf{G}\cdot\mathbf{R} = 2\pi m$ for every translation $\mathbf{R}$ and integer $m$. For a one-dimensional chain with spacing $a$, $\mathbf{R} = na$ and $G = 2\pi n/a$, so the first Brillouin zone is $-\pi/a < k \le \pi/a$ and its boundaries lie at $k = \pm\pi/a$. For a two-dimensional square lattice with spacing $a$ along both axes, $\mathbf{G} = (2\pi/a)(h, \ell)$ and the first zone is the square $-\pi/a < k_x, k_y \le \pi/a$. Translating $\mathbf{k}$ by $\mathbf{G}$ merely re-labels the same physical state; plotting a dispersion outside the first zone without naming the reciprocal-vector shift creates an apparent duplicate branch rather than a new state.

## 2. Tight-binding construction and one- and two-dimensional dispersion

The **tight-binding** (linear combination of atomic orbitals) approach builds crystal states from localized atomic orbitals $\phi(\mathbf{r}-\mathbf{R})$ centered on lattice sites. A Bloch sum

$$\psi_{\mathbf{k}}(\mathbf{r}) = \frac{1}{\sqrt{N}}\sum_{\mathbf{R}} e^{i\mathbf{k}\cdot\mathbf{R}}\phi(\mathbf{r}-\mathbf{R})$$

satisfies Bloch's theorem by construction. Evaluating the expectation value of $H$ and retaining only a single orbital per site and nearest-neighbor overlap gives the generic dispersion

$$E(\mathbf{k}) = E_0 - \sum_{\mathbf{R}} t(\mathbf{R})e^{i\mathbf{k}\cdot\mathbf{R}}$$

where $E_0$ is a synthetic onsite energy and $t(\mathbf{R})$ is a positive hopping parameter for neighbors separated by $\mathbf{R}$. In one dimension, keeping nearest neighbors at $\mathbf{R} = \pm a$ gives

$$E(k) = E_0 - t\left(e^{ika} + e^{-ika}\right) = E_0 - 2t\cos(ka)$$

The band minimum sits at $k = 0$ with energy $E_0 - 2t$, the band maximum sits at the zone boundary $k = \pm\pi/a$ with energy $E_0 + 2t$, and the total **bandwidth** is $(E_0 + 2t) - (E_0 - 2t) = 4t$. Keeping the four nearest neighbors of a square two-dimensional lattice gives

$$E(k_x,k_y) = E_0 - 2t\left[\cos(k_x a) + \cos(k_y a)\right]$$

For this 2D square dispersion, the zone center $\Gamma = (0,0)$ has energy $E_0 - 4t$, the edge midpoint $X = (\pi/a,0)$ has energy $E_0$, the corner $M = (\pi/a,\pi/a)$ has energy $E_0 + 4t$, and the bandwidth is $8t$. Increasing the hopping magnitude $t$ widens the band and lowers the band-edge effective mass, whereas a narrower band implies more localized states and heavier carriers.

## 3. Zone boundaries, Bragg mixing and the origin of band gaps

In a nearly-free-electron description, the dispersion of a weak periodic potential is approximately parabolic, and at the Brillouin-zone boundary $k = \pm\pi/a$ the forward wave $e^{ikx}$ and the backward wave $e^{-ikx}$ have the same kinetic energy because they differ by the reciprocal vector $G = -2\pi/a$. A nonzero Fourier component $V_G$ of the periodic potential couples those two degenerate plane waves. Diagonalizing the two-state subspace produces standing waves proportional to $\cos(\pi x/a)$ and $\sin(\pi x/a)$ whose charge densities peak at different positions relative to the ion cores. The two standing waves acquire different electrostatic energies, so a **band gap** of approximately $2|V_G|$ opens at the zone boundary.

In the tight-binding language the same zone-boundary splitting appears as the energy difference between the bottom and top of a band built from overlapping atomic orbitals: bonding combinations are lowered and antibonding combinations raised, and the zone-boundary degeneracy is lifted when the periodic potential or overlap is included. A band gap is therefore not a property of a single free-electron parabola; it is the signature of coherent scattering by the periodic lattice potential. Real band gaps additionally depend on exchange-correlation effects, spin-orbit coupling, multiple orbitals and lattice distortions, none of which is captured quantitatively by the single-band nearest-neighbor model.

## 4. Group velocity, effective mass and band-edge dynamics

A semiclassical electron wavepacket built near crystal momentum $k$ moves with **group velocity**

$$v_g(k) = \frac{1}{\hbar}\frac{\mathrm{d}E}{\mathrm{d}k}$$

For the one-dimensional chain $E(k) = E_0 - 2t\cos(ka)$, differentiating gives

$$v_g(k) = \frac{2ta}{\hbar}\sin(ka), \qquad \frac{\mathrm{d}^2 E}{\mathrm{d}k^2} = 2ta^2\cos(ka)$$

The group velocity vanishes at $k = 0$ and at the zone boundaries $k = \pm\pi/a$, and reaches its largest magnitude at $ka = \pm\pi/2$. The **effective mass** incorporates lattice forces through the band curvature:

$$m^* = \hbar^2\left(\frac{\mathrm{d}^2 E}{\mathrm{d}k^2}\right)^{-1} = \frac{\hbar^2}{2ta^2\cos(ka)}$$

At the band bottom $k = 0$, $\cos(ka) = +1$, so $m^*$ is positive and the band is electron-like. At the zone boundary $k = \pm\pi/a$, $\cos(ka) = -1$, so $m^*$ is negative; a missing electron near the band top then behaves as a positively charged hole with positive effective mass. At $ka = \pi/2$ the curvature passes through zero and the effective mass diverges, even though the group velocity has its maximum there. Near a parabolic band edge, $E(k) \approx E_{\text{edge}} + \hbar^2(\Delta k)^2/(2m^*)$, which is why flat bands give heavy carriers and steep bands give light carriers. Band gap and effective mass are separate evidence channels: the gap controls thermal and optical thresholds, while curvature and scattering control transport.

## 5. Worked synthetic 1D-chain arithmetic

Consider a fictional chain with onsite energy $E_0 = 0$, nearest-neighbor hopping $t = 0.50\text{ eV}$, lattice constant $a = 0.40\text{ nm}$, $\hbar = 1.0546 \times 10^{-34}\text{ J}\cdot\text{s}$, $1\text{ eV} = 1.602 \times 10^{-19}\text{ J}$, and free-electron mass $m_e = 9.109 \times 10^{-31}\text{ kg}$. The synthetic band edges are $E(0) = -2t = -1.00\text{ eV}$ and $E(\pi/a) = +2t = +1.00\text{ eV}$, giving bandwidth $4t = 2.00\text{ eV}$; at $ka = \pi/2$ the energy is $E = 0\text{ eV}$. The first-zone-boundary wavevector magnitude is

$$k_{\text{zone}} = \frac{\pi}{a} = \frac{\pi}{0.40\text{ nm}} = \mathbf{7.85398\dots\text{ nm}^{-1}}$$

At $ka = \pi/2$, $\sin(ka) = 1$, so the group velocity magnitude is

$$|v_g| = \frac{2ta}{\hbar} = \frac{2(0.50 \times 1.602 \times 10^{-19})(0.40 \times 10^{-9})}{1.0546 \times 10^{-34}} \approx \mathbf{6.076 \times 10^5\text{ m/s}}$$

The band-bottom effective mass is

$$m^* = \frac{\hbar^2}{2ta^2} = \frac{(1.0546 \times 10^{-34})^2}{2(0.50 \times 1.602 \times 10^{-19})(0.40 \times 10^{-9})^2} = 4.339 \times 10^{-31}\text{ kg} \approx \mathbf{0.476\,m_e}$$

and the zone-boundary effective mass for the same synthetic chain is $-0.476\,m_e$. A 2D square analogue with $t_2 = 0.40\text{ eV}$ has $\Gamma$ energy $-4t_2 = -1.60\text{ eV}$, $X$ energy $0\text{ eV}$, $M$ energy $+4t_2 = +1.60\text{ eV}$ and bandwidth $8t_2 = 3.20\text{ eV}$.

| Normalized wavevector $ka/\pi$ | $ka$ | Synthetic $E(k)$ (eV) | $v_g$ (m/s) | $m^*/m_e$ |
| --- | --- | --- | --- | --- |
| 0 | 0 | -1.00 | 0 | +0.476 |
| 0.5 | $\pi/2$ | 0.00 | $6.076 \times 10^5$ | diverges |
| 1.0 | $\pi$ | +1.00 | 0 | -0.476 |

## 6. Quantitative regime and model comparison

| Concept | Synthetic relation | Standard assumption | Breakdown or limit |
| --- | --- | --- | --- |
| Bloch state | $\psi_{n\mathbf{k}} = e^{i\mathbf{k}\cdot\mathbf{r}}u_{n\mathbf{k}}$, $u$ periodic | Single-particle periodic potential | Ignores electron–electron correlations and needs an actual potential or DFT input |
| 1D tight-binding band | $E(k) = E_0 - 2t\cos(ka)$, width $4t$ | Single orbital, nearest-neighbor hopping | Longer-range hoppings, multiple orbitals and lattice distortion omitted |
| 2D square band | $E = E_0 - 2t[\cos(k_x a) + \cos(k_y a)]$, width $8t$ | Square lattice with equal nearest-neighbor hopping | Rectangular, hexagonal or anisotropic lattices have different dispersions |
| Zone boundary | $k = \pm\pi/a$, gap $\approx 2\lvert V_G\rvert$ | Nearly-free two-wave mixing or two-band coupling | Strong correlation, spin-orbit and multi-band effects renormalize real gaps |
| Band-edge dynamics | $v_g = \hbar^{-1}\mathrm{d}E/\mathrm{d}k$, $m^* = \hbar^2(\mathrm{d}^2E/\mathrm{d}k^2)^{-1}$ | Semiclassical parabolic edge, weak fields | High fields, scattering, crossings and non-parabolic bands violate the expansion |

## 7. Failure modes, confounders and non-operational boundaries

1. **Reciprocal-space aliasing:** Reporting a wavevector outside the first Brillouin zone without a reciprocal-vector shift double-counts the same state. Any comparison of synthetic $E(k)$ points must specify the zone convention and the sign of $t$.
2. **Curvature and mass confusion:** Negative effective mass at a band maximum is a curvature statement, not a negative inertial mass of a free electron. The band-bottom mass $0.476\,m_e$ is a synthetic model output, not a measured cyclotron or transport mass.
3. **Bandwidth does not equal band gap:** The tight-binding bandwidth $4t$ or $8t$ describes a single allowed band; the forbidden gap between bands requires a lattice-potential or multi-orbital argument and is not fixed by $t$ alone. Conflating the two misreads the origin of insulating behavior.
4. **Synthetic hoppings are not material data:** Every $t$, $a$, $E_0$ and mass above is invented for teaching arithmetic. No density-functional calculation, photoemission spectrum, transport measurement or device simulation was performed, and missing spectroscopic or scattering evidence remains unknown.
5. **Non-operational boundary:** These idealizations supply no semiconductor foundry process recipe, dopant or lithography instruction, reliability qualification, device design claim, standard-specific compliance or material approval.

The official [MIT 3.024 Spring 2013 syllabus](https://ocw.mit.edu/courses/3-024-electronic-optical-and-magnetic-properties-of-materials-spring-2013/pages/syllabus/) and [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) serve as link-only scope comparators; full DFT band calculations, many-body theory and real device engineering remain deferred.
