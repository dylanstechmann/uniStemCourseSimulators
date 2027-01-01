# IR and Raman Selection Rules, Polarizability Tensors, and Depolarization Ratios

**Course:** Physical Chemistry (partial version 0.5.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with model-level selection-rule reasoning and no instrument operating or clinical claims.

## 1. Two Complementary Spectroscopic Probes: Dipole and Polarizability Derivatives

Infrared absorption and Raman scattering both probe vibrational transitions, but they couple to different molecular properties. In the electric-dipole approximation, a vibrational fundamental $v = 0 \to 1$ is IR-active when the transition dipole moment between the two vibrational states is nonzero. Expanding the molecular dipole moment $\boldsymbol{\mu}(\mathbf{Q})$ in normal coordinates $Q_k$ around equilibrium gives

$$\boldsymbol{\mu}_{fi} = \langle v_f | \hat{\boldsymbol{\mu}}(\mathbf{Q}) | v_i \rangle \approx \left(\frac{\partial \boldsymbol{\mu}}{\partial Q_k}\right)_0 \langle v_f | Q_k | v_i \rangle.$$

For a harmonic oscillator, $\langle 1 | Q_k | 0 \rangle$ is nonzero, so the fundamental is IR-active whenever the dipole derivative $(\partial \boldsymbol{\mu}/\partial Q_k)_0$ is nonzero and the mode has the same symmetry as a Cartesian component $x$, $y$, or $z$. Overtone intensity arises from electrical anharmonicity (quadratic and higher dipole derivatives) or mechanical anharmonicity (mixing of harmonic states), so overtones are generally weaker than fundamentals in ordinary IR absorption.

Raman scattering, by contrast, is an inelastic two-photon process in which the incident electric field induces an oscillating dipole through the molecular polarizability tensor $\boldsymbol{\alpha}(\mathbf{Q})$:

$$\boldsymbol{\mu}_{\text{ind}} = \boldsymbol{\alpha}(\mathbf{Q})\,\mathbf{E}.$$

Within the Placzek approximation (far from electronic resonance, harmonic vibrations, and neglect of rotational–vibrational coupling), the Raman transition amplitude is proportional to the polarizability derivative $(\partial \alpha_{ij}/\partial Q_k)_0$ contracted with the incident and scattered polarization vectors, and the mode is Raman-active when at least one component of the derivative tensor is nonzero. Because the polarizability tensor is a real symmetric second-rank tensor in nonresonant Raman scattering, its independent components transform like the quadratic functions $x^2$, $y^2$, $z^2$, $xy$, $xz$, and $yz$. Thus IR activity looks for linear (vector) irreps, while ordinary Raman activity looks for symmetric quadratic irreps.

The antisymmetric part of a general second-rank tensor transforms like rotations $R_x, R_y, R_z$ and is odd under exchange of tensor indices. In ordinary nonresonant electric-dipole Raman scattering the polarizability tensor is symmetric (for real, nonmagnetic, nonresonant matter), so antisymmetric components do not contribute to the standard Raman tensor and are not used to assign vibrational Raman activity. They become relevant in chiral or resonance-sensitive techniques such as Raman optical activity, which lie outside the survey model used here. Keeping symmetric and antisymmetric tensor components distinct prevents the common mistake of declaring a mode Raman-active merely because it matches a rotation irrep in a character table.

## 2. Reading Selection Rules from Character Tables

For a mode of symmetry $\Gamma_{\text{vib}}$, the symmetry selection rules are compact:

- **IR-active** if $\Gamma_{\text{vib}}$ matches the irrep of at least one of $x$, $y$, or $z$ in the character table.
- **Raman-active (ordinary Placzek)** if $\Gamma_{\text{vib}}$ matches the irrep of at least one symmetric quadratic function $x^2, y^2, z^2, xy, xz, yz$.

For $C_{2v}$ bent triatomics such as water in the $xz$ plane, the linear functions are $z(A_1)$, $x(B_1)$, $y(B_2)$, and the quadratic functions are $x^2, y^2, z^2(A_1)$, $xy(A_2)$, $xz(B_1)$, $yz(B_2)$. Water's vibrational modes are $2A_1 + B_1$. Both $A_1$ and $B_1$ appear in the linear-function column and in the quadratic-function column, so all three water fundamentals are both IR-active and Raman-active. The $A_1$ modes acquire IR intensity through the $z$ dipole derivative and Raman activity through the isotropic and $xx, yy, zz$ polarizability derivatives, while the $B_1$ asymmetric stretch acquires IR intensity through the $x$ dipole derivative and Raman activity through the $xz$ off-diagonal polarizability derivative.

For linear centrosymmetric carbon dioxide ($D_{\infty h}$), translations transform as $\Sigma_u^+$ ($z$) and $\Pi_u$ ($x, y$), while symmetric quadratic polarizability components transform as $\Sigma_g^+$ ($z^2$, $x^2 + y^2$) and $\Pi_g$ ($xz, yz$). The vibrational modes are $\Sigma_g^+$ symmetric stretch, $\Sigma_u^+$ asymmetric stretch, and $\Pi_u$ doubly degenerate bend. Therefore the $\Sigma_g^+$ stretch is Raman-active but IR-inactive; the $\Sigma_u^+$ and $\Pi_u$ modes are IR-active but Raman-inactive. The bend is doubly degenerate in both the mode count and the IR activity, giving three IR-active normal modes (one asymmetric stretch plus the two components of the bend) at two distinct IR-active frequencies.

## 3. The Centrosymmetric Mutual-Exclusion Rule

The mutual-exclusion rule is a direct consequence of inversion parity in a molecule possessing a center of inversion. Let $i$ be the inversion operation. A vibrational coordinate that is unchanged by inversion has gerade ($g$) parity; one that changes sign has ungerade ($u$) parity. The electric dipole operator transforms as a vector, which is odd under inversion, so a dipole-allowed transition must couple states of opposite parity in $g/u$ terms: $(\partial\boldsymbol{\mu}/\partial Q_k)_0$ is nonzero only if $Q_k$ has $u$ symmetry. The polarizability tensor is quadratic in the electric-field coupling coordinates and is even under inversion, so $(\partial \alpha_{ij}/\partial Q_k)_0$ is nonzero only if $Q_k$ has $g$ symmetry. Therefore, within the harmonic and Placzek approximations, no vibrational mode of a centrosymmetric molecule can be both IR-active and Raman-active:

$$\Gamma_{\text{vib}} \subset \text{linear }(u) \quad \text{and} \quad \Gamma_{\text{vib}} \subset \text{quadratic }(g) \quad \Rightarrow \quad \text{mutually exclusive}.$$

CO$_2$ is the standard illustration: its Raman spectrum is dominated by the $\Sigma_g^+$ symmetric stretch, whereas its IR spectrum shows the $\Sigma_u^+$ asymmetric stretch and the $\Pi_u$ bend. Water, lacking an inversion center, violates mutual exclusion and shows all three fundamentals in both techniques. According to the rule is a diagnosis of symmetry, not a guarantee of intensity: a $u$ mode can be IR-active by symmetry yet extremely weak if the dipole derivative is accidentally small, and a $g$ mode can be Raman-active by symmetry yet weak if the polarizability derivative is small. Symmetry determines whether a band is allowed, not how strong it will be.

## 4. Raman Depolarization Ratios and Tensor Invariants

Depolarization measures the polarization of Raman-scattered light relative to the linearly polarized incident beam. Let $I_\parallel$ be the scattered intensity with analyzer polarization parallel to the incident polarization and $I_\perp$ the intensity with analyzer perpendicular to it, measured at $90^\circ$ scattering from an isotropic sample. The depolarization ratio is

$$\rho = \frac{I_\perp}{I_\parallel}.$$

For a randomly oriented gas or liquid sample and nonresonant electric-dipole Raman scattering, the intensities are expressed through two rotational invariants of the polarizability derivative tensor: the isotropic invariant $a$ (the mean of the diagonal derivative components) and the anisotropy $\gamma$. The standard Placzek intensity combinations are proportional to $45a^2 + 4\gamma^2$ for parallel polarization and $3\gamma^2$ for perpendicular polarization, so

$$\rho = \frac{3\gamma^2}{45a^2 + 4\gamma^2}.$$

Because the denominator is positive and contains $45a^2 \ge 0$, the ratio lies in the range

$$0 \le \rho \le \frac{3}{4}.$$

The upper bound $3/4$ is attained when $a = 0$, which is the case for nontotally symmetric modes: their isotropic polarizability derivative vanishes by symmetry, leaving only anisotropic scattering. Totally symmetric modes generally have $a \neq 0$, so their depolarization ratios are strictly below $3/4$; in the limit of a large isotropic invariant compared with the anisotropy, $\rho$ approaches zero and the Raman band is strongly polarized. Thus a measured depolarization ratio near $0.75$ suggests a nontotally symmetric assignment, while a ratio well below $0.75$ is consistent with a totally symmetric mode, always provided the sample is isotropic and the measurement is far from resonance.

The relation can be inverted for the anisotropy-to-isotropic ratio. Setting $\rho = 3\gamma^2/(45a^2 + 4\gamma^2)$ and solving for $\gamma^2/a^2$ (with $a \neq 0$) gives

$$\frac{\gamma^2}{a^2} = \frac{45\rho}{3 - 4\rho}, \qquad \frac{\gamma}{a} = \sqrt{\frac{45\rho}{3 - 4\rho}}.$$

For example, a band with $\rho = 0.300$ has $\gamma/a = \sqrt{45(0.300)/(3 - 1.200)} = \sqrt{13.5/1.8} = \sqrt{7.5} \approx 2.739$. As $\rho \to 3/4$, the denominator $3 - 4\rho$ approaches zero and the ratio diverges, recovering the $a = 0$ limit. The formula also shows that a depolarization measurement only determines the ratio of two tensor invariants for a single band; it cannot determine the absolute magnitude of the polarizability derivative or replace a full polarized Raman tensor analysis.

## 5. Qualitative Intensity Concepts

Symmetry selection rules answer whether a transition is allowed, but relative intensities depend on magnitudes of derivatives, populations, and experimental factors. For IR absorption, integrated band intensity is proportional to the square of the dipole derivative along the normal coordinate, $|\partial\boldsymbol{\mu}/\partial Q_k|_0^2$, times the difference in vibrational state populations and any frequency-dependent local-field correction. Strongly polar bonds and modes that produce large oscillating dipole changes therefore tend to show strong IR fundamentals, while symmetric stretches of nearly nonpolar bonds can be weak or forbidden. For Raman scattering, the differential cross section scales approximately with the fourth power of the scattered frequency, $(\tilde{\nu}_0 - \tilde{\nu}_k)^4$, times a tensor factor involving $45a^2$ and $\gamma^2$, times the Boltzmann population factor for the initial vibrational state. Consequently, high-frequency stretches can gain Raman intensity from the frequency factor even when their polarizability derivative is modest, and low-wavenumber lattice or bending bands can be weak.

Two additional qualitative points follow from the tensor structure. First, a totally symmetric mode can borrow Raman intensity from the isotropic invariant $a$, so its parallel-polarized spectrum often dominates over the perpendicular component. Second, a degenerate mode such as $\Pi_u$ in CO$_2$ has multiple components whose tensor contributions average over orientations; depolarization of a degenerate band can differ from the simple nondegenerate single-mode formula and must be interpreted with care. Resonance Raman scattering, when the incident photon energy approaches an electronic transition, can enhance selected modes by orders of magnitude and break the simple Placzek intensity relations, so symmetry labels remain valid for the harmonic mode classification while intensity patterns may depart strongly from the far-from-resonance model. These are qualitative guidelines, not numerical predictions for any real instrument or sample.

## 6. Worked Synthetic Calculations: Activity Table and Depolarization Arithmetic

Consider a synthetic bent triatomic $XY_2$ with $C_{2v}$ symmetry (molecular plane $xz$, $C_2$ along $z$) from the preceding lesson. Its three vibrational modes are $2A_1 + B_1$. Using the $C_{2v}$ character table, $A_1$ contains $z$ and $x^2, y^2, z^2$, so the two $A_1$ modes (symmetric stretch and bend) are both IR- and Raman-active. $B_1$ contains $x$ and $xz$, so the $B_1$ asymmetric stretch is also both IR- and Raman-active. None of the three modes is forbidden by symmetry in either technique.

Now assign synthetic tensor invariants to its $A_1$ symmetric stretch: $a = 2.40$ arbitrary units and $\gamma = 1.80$ arbitrary units. Then

$$45a^2 = 45(2.40)^2 = 45(5.76) = 259.2, \qquad 4\gamma^2 = 4(1.80)^2 = 4(3.24) = 12.96,$$
$$\rho = \frac{3(1.80)^2}{259.2 + 12.96} = \frac{9.72}{272.16} = 0.03571.$$

The small value $\rho \approx 0.0357 \ll 0.75$ is consistent with a totally symmetric mode having a large isotropic polarizability derivative. For a synthetic nontotally symmetric $B_1$ mode with $a = 0$ and $\gamma = 2.10$, the same formula gives

$$\rho = \frac{3(2.10)^2}{0 + 4(2.10)^2} = \frac{3}{4} = 0.750,$$

the exact upper limit expected when the isotropic invariant vanishes. For a synthetic intermediate mode with $a = 1.20$ and $\gamma = 2.40$,

$$\rho = \frac{3(2.40)^2}{45(1.20)^2 + 4(2.40)^2} = \frac{17.28}{64.8 + 23.04} = \frac{17.28}{87.84} = 0.1967,$$

again below $0.75$ because $a \neq 0$. Finally, if a synthetic Raman measurement gives $I_\parallel = 250.0$ counts and $I_\perp = 50.0$ counts, then $\rho = 50.0/250.0 = 0.200$, and the implied invariant ratio is $\gamma/a = \sqrt{45(0.200)/(3 - 0.800)} = \sqrt{9.0/2.2} = \sqrt{4.091} \approx 2.023$. These arithmetic checks show how symmetry labels, tensor components, and depolarization measurements fit together before any real spectrum is interpreted.

## 7. Model Limits, Real-Spectrum Deviations, and Non-Operational Scope

The selection rules derived here rely on several explicit model assumptions: the harmonic approximation for fundamentals, the Placzek approximation far from electronic resonance, an isotropic sample with randomly oriented molecules, electric-dipole coupling, and a symmetric real polarizability tensor. Real spectra can show weak overtones and combination bands through anharmonicity, intensity borrowing through Fermi resonance, hydrogen-bonding shifts, solvent-dependent polarizability changes, surface-enhanced Raman scattering, orientation-dependent single-crystal tensors, and resonance enhancement that invalidates the simple Placzek intensity expressions. Forced symmetry breaking by isotopic substitution or chemical modification can also activate formally forbidden bands. Such observations do not invalidate the point-group classification; they show where the idealized intensity model must be extended.

All molecules, tensor invariants, intensities, and depolarization ratios in this reading are synthetic teaching models in an unreviewed, formative-only course package. The reading does not provide laser or spectrometer operating instructions, optical alignment procedures, instrument calibration protocols, hazardous-material handling guidance, or clinical, regulatory, or commercial claims. Depolarization ratios are presented as algebraic diagnostic quantities within the stated model, not as certified measurements or analytical-service specifications.
