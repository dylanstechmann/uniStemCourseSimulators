# Polyatomic Normal Modes, Point-Group Symmetry, and Vibrational Classification

**Course:** Physical Chemistry (partial version 0.5.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with survey-level symmetry reasoning and no operational, clinical, or regulatory claims.

## 1. Why Polyatomic Vibrations Require Mode Counting and Symmetry

A diatomic molecule has only one vibrational normal mode because its two atoms define a single internuclear distance. A polyatomic molecule with $N$ atoms has $3N$ Cartesian displacement coordinates, so its internal motion is much richer. Three coordinates describe translation of the whole molecule, and rotations of the whole molecule consume either three coordinates (nonlinear) or two coordinates (linear), because rotation about the internuclear axis of a linear molecule does not change nuclear positions. The remaining internal vibrational degrees of freedom are therefore

$$f_{\text{vib}} = 3N - 6 \quad (\text{nonlinear}), \qquad f_{\text{vib}} = 3N - 5 \quad (\text{linear}).$$

This counting rule is exact within the rigid-molecule, point-nucleus, Born–Oppenheimer model. It immediately predicts three modes for water ($N = 3$, nonlinear), four modes for carbon dioxide ($N = 3$, linear), six modes for ammonia ($N = 4$, nonlinear), and seven modes for a linear four-atom chain such as a synthetic model acetylene analogue. A nonlinear five-atom molecule such as a synthetic methane analogue has $3(5) - 6 = 9$ modes, whereas a linear five-atom chain has $3(5) - 5 = 10$. Double counting or failing to remove rotations produces the most common introductory error: students report $3N$ "vibrations" without subtracting the six or five external degrees of freedom.

Mode counting alone, however, does not explain which vibrations are stretches, which are bends, which are degenerate, or which will appear in infrared and Raman spectra. Symmetry supplies that organizing structure. Point-group operations leave the equilibrium nuclear framework invariant, and the vibrational displacement pattern of each normal mode must transform according to an irreducible representation of that point group. For small high-symmetry molecules, a survey-level character-table analysis classifies all modes without constructing a full force-constant matrix. This reading deliberately stays at that survey level: we use symmetry to count, reduce, and label modes, while leaving explicit Hessian diagonalization and quantum-chemical frequency calculations outside scope.

## 2. Point-Group Survey: Operations, Characters, and Orthogonality

A molecular point group is the set of symmetry operations that map the equilibrium nuclear configuration onto itself. The total number of operations in the group is its order $h$. Operations that are related by the group's symmetry form classes, and a character table lists the irreducible representations (irreps) $\Gamma_i$ together with the character $\chi_i(g)$ of each operation on each irrep. For the $C_{2v}$ point group relevant to bent triatomics such as water, $h = 4$, and the four operations are $E$, $C_2(z)$, $\sigma_v(xz)$, and $\sigma_v'(yz)$:

| $C_{2v}$ | $E$ | $C_2(z)$ | $\sigma_v(xz)$ | $\sigma_v'(yz)$ | linear functions | quadratic functions |
| --- | ---: | ---: | ---: | ---: | --- | --- |
| $A_1$ | 1 | 1 | 1 | 1 | $z$ | $x^2, y^2, z^2$ |
| $A_2$ | 1 | 1 | -1 | -1 | $R_z$ | $xy$ |
| $B_1$ | 1 | -1 | 1 | -1 | $x, R_y$ | $xz$ |
| $B_2$ | 1 | -1 | -1 | 1 | $y, R_x$ | $yz$ |

Every $C_{2v}$ irrep is one-dimensional, which is why $C_{2v}$ molecules have no symmetry-required degeneracies. In higher groups such as $D_{\infty h}$ (linear centrosymmetric molecules such as CO$_2$), two-dimensional irreps such as $\Pi$ occur, and every mode belonging to $\Pi$ is doubly degenerate. The orientation convention matters: placing water in the $xz$ plane with the $C_2$ axis along $z$ makes the asymmetric stretch transform as $B_1$. Choosing the $yz$ plane instead would swap the $B_1$ and $B_2$ labels, so every symmetry assignment must state its axis convention.

Character tables satisfy exact orthogonality relations. For irreps $\Gamma_i$ and $\Gamma_j$ of a finite group with order $h$,

$$\sum_{g \in G} \chi_i(g)\,\chi_j(g) = h\,\delta_{ij}.$$

For example, in $C_{2v}$ the characters of $A_1$ are $(1,1,1,1)$ and those of $B_1$ are $(1,-1,1,-1)$. Their inner product is $1(1) + 1(-1) + 1(1) + 1(-1) = 0$, confirming orthogonality, while the squared norm of $A_1$ is $1 + 1 + 1 + 1 = 4 = h$. A second relation states that summing over all irreps for two fixed operations $g$ and $g'$ gives $h\,\delta_{gg'}$. These identities are not decoration: they guarantee that a reducible representation has a unique decomposition into irreps and they provide a self-check on every reduction table.

## 3. Reducing the $3N$ Cartesian Representation

To classify vibrations, first form the reducible representation $\Gamma_{3N}$ spanned by all $3N$ Cartesian atom displacements. Its character for an operation $g$ is obtained by counting atoms that are not moved to a different site and multiplying by the trace of the Cartesian transformation on one such atom. Atoms that are exchanged contribute zero because they move to a different basis position. After the operations, a mirror reflection has Cartesian trace $+1$ (one coordinate unchanged, one inverted, one unchanged in the mirror plane), a $C_2$ rotation has trace $-1$, and the identity has trace $+3$ per atom.

For water in the $xz$ plane, $C_2$ preserves the oxygen atom and swaps the two hydrogens, so its character is the oxygen contribution $-1$. The molecular-plane reflection $\sigma_v(xz)$ leaves all three atoms in place and contributes $3(+1) = 3$. The perpendicular reflection $\sigma_v'(yz)$ preserves oxygen and swaps the hydrogens, contributing the oxygen trace $+1$. Hence

$$\Gamma_{3N}(\text{H}_2\text{O}) = (9,\,-1,\,3,\,1) \quad \text{for } (E, C_2, \sigma_v(xz), \sigma_v'(yz)).$$

The multiplicity $n_i$ of irrep $\Gamma_i$ in a reducible representation follows from the reduction formula

$$n_i = \frac{1}{h}\sum_{g \in G} N_g\,\chi_{\Gamma}(g)\,\chi_i(g),$$

where $N_g$ is the number of group operations in the class of $g$; all $C_{2v}$ classes contain a single operation. Applying this formula gives

$$n_{A_1} = \frac{9 - 1 + 3 + 1}{4} = 3, \quad n_{A_2} = \frac{9 - 1 - 3 - 1}{4} = 1,$$
$$n_{B_1} = \frac{9 + 1 + 3 - 1}{4} = 3, \quad n_{B_2} = \frac{9 + 1 - 3 + 1}{4} = 2.$$

The total dimension check is $3 + 1 + 3 + 2 = 9 = 3N$, as required. Next remove the external degrees of freedom. Translations transform as the linear functions $(z, x, y)$, contributing $A_1 + B_1 + B_2$; rotations transform as $(R_z, R_y, R_x)$, contributing $A_2 + B_1 + B_2$. Subtracting these six external modes gives

$$\Gamma_{\text{vib}}(\text{H}_2\text{O}) = (3A_1 + A_2 + 3B_1 + 2B_2) - (A_1 + B_1 + B_2) - (A_2 + B_1 + B_2) = 2A_1 + B_1.$$

The dimension is $2 + 1 = 3$, matching $3N - 6 = 3$ and confirming internal consistency. Note that $A_2$ disappears completely from the vibrational representation of water because the only $A_2$ coordinate in $\Gamma_{3N}$ is the rotation $R_z$.

For linear carbon dioxide ($D_{\infty h}$, $N = 3$), the same procedure gives $3N - 5 = 4$ vibrational modes. In the standard labels these are the totally symmetric stretch $\Sigma_g^+$, the antisymmetric stretch $\Sigma_u^+$, and the doubly degenerate bend $\Pi_u$. Dimension count: $1 + 1 + 2 = 4$. The subscript $g$ or $u$ records parity under inversion ($g$ = gerade, unchanged; $u$ = ungerade, sign reversed), while $\Sigma$ denotes zero projection of vibrational angular momentum on the molecular axis and $\Pi$ denotes unit projection with a two-dimensional degeneracy. The bending motion preserves the linear axis at first order while displacing oxygen and carbons perpendicular to it in two perpendicular planes, which is why $\Pi_u$ is doubly degenerate.

## 4. Symmetry-Adapted Stretches and Bends

Symmetry-adapted internal coordinates are constructed by combining local bond stretches and angle bends so that the combination transforms as a single irrep. For water, label the two O–H stretches $r_1$ and $r_2$ and the H–O–H angle bend $\theta$. Under the $C_2$ operation, $r_1$ and $r_2$ exchange; under the swapping reflection $\sigma_v'(yz)$ they also exchange; under the molecular-plane reflection $\sigma_v(xz)$ each bond maps to itself. The normalized symmetric combination $r_1 + r_2$ is invariant under all four operations and therefore transforms as $A_1$, while the normalized antisymmetric combination $r_1 - r_2$ changes sign under $C_2$ and $\sigma_v'(yz)$ and transforms as $B_1$. The angle bend $\theta$ is unchanged by every operation and therefore also transforms as $A_1$. The resulting assignment is

$$\text{H}_2\text{O}: \quad \nu_1(A_1)\ \text{symmetric stretch}, \quad \nu_2(A_1)\ \text{bend}, \quad \nu_3(B_1)\ \text{antisymmetric stretch}.$$

No two modes of the same irrep are required to be degenerate; they can mix if they have similar harmonic frequencies, an effect known as mode mixing. Symmetry only labels the irreducible subspace, not the exact eigenvectors or frequencies. A synthetic bent triatomic $XY_2$ with the same $C_{2v}$ geometry and equal $X$–$Y$ bond lengths has the identical symmetry reduction $2A_1 + B_1$ regardless of the atomic masses or force constants, although its frequencies and the degree of stretch–bend mixing will differ. If the two terminal atoms are chemically distinct ($XYZ$ bent), the group lowers to $C_s$ and the three modes split into $2A' + A''$. This illustrates a central survey lesson: geometry and element identities determine the point group, and the point group determines the irreducible labels and degeneracies, while force constants determine numerical wavenumbers.

## 5. Worked Example: Classifying Synthetic $XY_2$, Water, and Carbon Dioxide

Consider a synthetic bent triatomic $XY_2$ with $X$ at the origin, two identical $Y$ atoms in the $xz$ plane, $C_2$ along $z$, bond lengths $1.10\text{ \AA}$, and masses $m_X = 32.0\ u$, $m_Y = 1.00\ u$. It is nonlinear with $N = 3$, so $3N - 6 = 3$ vibrational modes. Construct $\Gamma_{3N}$: the identity gives $3 \times 3 = 9$; the $C_2$ operation fixes $X$ and swaps the two $Y$ atoms, giving $-1$; the molecular-plane reflection fixes all three atoms, giving $3(+1) = 3$; the swapping reflection fixes $X$ and exchanges the $Y$ atoms, giving $+1$. Thus the characters are $(9, -1, 3, 1)$, the same reduction as water: $3A_1 + A_2 + 3B_1 + 2B_2$. Removing translations $A_1 + B_1 + B_2$ and rotations $A_2 + B_1 + B_2$ leaves $2A_1 + B_1$, so there are two $A_1$ modes (a symmetric stretch and a bend) and one $B_1$ mode (an antisymmetric stretch).

For water, the equal-mass idealization is not exact because the two hydrogens are light and the oxygen is heavy, but the symmetry labels are unchanged. Its three measured fundamental regions are approximately $3657\text{ cm}^{-1}$ ($A_1$ symmetric stretch), $1595\text{ cm}^{-1}$ ($A_1$ bend), and $3756\text{ cm}^{-1}$ ($B_1$ asymmetric stretch), all distinct because $C_{2v}$ has no multidimensional irreps. For carbon dioxide, $D_{\infty h}$ gives $3N - 5 = 4$ modes: $\Sigma_g^+$ symmetric stretch near $1333\text{ cm}^{-1}$ (Raman-active), $\Sigma_u^+$ asymmetric stretch near $2349\text{ cm}^{-1}$ (IR-active), and the doubly degenerate $\Pi_u$ bend near $667\text{ cm}^{-1}$ (IR-active). The contrast between the three-mode bent triatomic and the four-mode linear triatomic follows directly from the two-versus-three rotational subtraction and the appearance of a degenerate $\Pi_u$ bend.

A second check uses the orthogonality sum for the reduced basis. If we had mistakenly assigned water's asymmetric stretch to $B_2$, the inner product of the $B_2$ characters $(1,-1,-1,1)$ with the $B_1$ characters $(1,-1,1,-1)$ would be $1 + 1 - 1 - 1 = 0$, showing those two irreps are orthogonal and the labels cannot be interchanged without changing the axis convention. Checking that the irrep dimensions sum to $3N$, that the vibrational dimensions sum to $3N-6$ or $3N-5$, and that every character row is orthogonal to the others catches most classification mistakes before any spectroscopic assignment is attempted.

## 6. Survey-Level Scope, Model Limits, and Non-Operational Boundaries

The methods in this reading are intentionally bounded. We treat molecular frameworks as rigid equilibrium geometries, use real point groups and ordinary character tables, and classify vibrational modes by irreducible representation. We do not construct symmetry-adapted linear combinations of delocalized molecular orbitals, project full Cartesian force-constant matrices, compute ab initio frequencies, or handle Jahn–Teller distortions, non-rigid fluxional molecules, or site-symmetry correlation in crystals. For linear molecules we quote standard $D_{\infty h}$ labels rather than deriving the infinite-group character table from scratch. For bent triatomics we use the common $C_{2v}$ table and state the molecular-plane convention explicitly.

Real vibrational spectra can deviate from these idealized assignments through anharmonic coupling, Fermi resonances between nearly degenerate levels, Coriolis coupling in degenerate modes, hydrogen bonding, and condensed-phase solvent shifts. Those effects change intensities and peak positions and can mix modes of the same symmetry, but they do not change the point-group mode count or the symmetry species of the harmonic normal coordinates. All examples of molecules, masses, bond lengths, and wavenumbers are synthetic or textbook-level teaching illustrations in an unreviewed, formative-only course. Nothing in this reading is an instrument operating procedure, a spectroscopic calibration protocol, or a claim of experimental or clinical qualification.
