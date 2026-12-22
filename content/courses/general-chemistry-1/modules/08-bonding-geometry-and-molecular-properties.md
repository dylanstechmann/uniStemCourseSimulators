# Bonding, geometry and molecular properties

## Learning objectives

1. Count valence electrons and formal charges in selected Lewis structures.
2. Distinguish electron-domain geometry from molecular shape and bond-vector polarity.
3. Relate intermolecular interactions to properties while stating model limitations.

## Electron accounting before a drawing

A Lewis structure tracks valence electrons and connectivity. For a species of net ionic charge $q$ built from main-group atoms with neutral valence-electron counts $V_a$, the total valence-electron budget $N_{\mathrm{val}}$ and each atom's **formal charge** $\mathrm{FC}_a$ follow strict conservation rules:

$$
N_{\mathrm{val}} = \sum_{a} V_a - q, \qquad \mathrm{FC}_a = V_a - N_{\mathrm{nb},a} - \frac{1}{2} N_{\mathrm{b},a}, \qquad \sum_{a} \mathrm{FC}_a = q.
$$

Here $N_{\mathrm{nb},a}$ is the number of nonbonding (lone-pair) electrons assigned to atom $a$, and $N_{\mathrm{b},a}$ is the number of bonding electrons shared by atom $a$. Add electrons for negative charge ($q < 0$) and subtract them for positive charge ($q > 0$). Thus $\mathrm{CO}_2$ has $N_{\mathrm{val}} = 4 + 2(6) = 16$ valence electrons, and $\mathrm{NH}_4^+$ has $N_{\mathrm{val}} = 5 + 4(1) - 1 = 8$. An ion's charge is part of its electron budget; using the neutral-atom total without the charge correction changes the problem.

In the conventional ammonium ($\mathrm{NH}_4^+$) Lewis structure, nitrogen has four single bonds ($N_{\mathrm{b}} = 8$) and no lone pair ($N_{\mathrm{nb}} = 0$). Nitrogen therefore has formal charge $\mathrm{FC}_{\mathrm{N}} = 5 - 0 - 8/2 = +1$, and each hydrogen has $\mathrm{FC}_{\mathrm{H}} = 1 - 0 - 2/2 = 0$, summing to $+1 + 4(0) = +1$. Formal charge is a bookkeeping assignment, not a claim that the entire physical charge density sits at one atom.

For water ($\mathrm{H}_2\mathrm{O}$), oxygen supplies $6$ valence electrons and the two hydrogens supply $2$ more ($N_{\mathrm{val}} = 8$). Two $\mathrm{O{-}H}$ bonds use $4$ electrons, leaving $4$ as two oxygen lone pairs ($\mathrm{FC}_{\mathrm{O}} = 6 - 4 - 4/2 = 0$). For carbon dioxide ($\mathrm{CO}_2$), the conventional two-double-bond structure ($\mathrm{O{=}C{=}O}$) satisfies the octets with two lone pairs on each oxygen. A multiple bond counts as one direction or electron domain in the introductory geometry model, although its electron density and bond strength differ from a single bond.

## Geometry and shape

VSEPR describes arrangements that reduce repulsion among valence electron domains. A double or triple bond counts as one domain. Three domains have trigonal planar electron-domain geometry with ideal angles of $120^\circ$. In the introductory $\mathrm{BF}_3$ model all three domains are bonds, so the molecule itself is trigonal planar. When one of three domains is a lone pair, as in the introductory $\mathrm{SO}_2$ model, the molecular shape is bent and the angle is expected to be somewhat smaller than $120^\circ$.

Four equivalent domains have tetrahedral electron-domain geometry. Placing four symmetric unit vectors $\hat{u}_1, \hat{u}_2, \hat{u}_3, \hat{u}_4$ so that $\sum_{i=1}^{4} \hat{u}_i = \vec{0}$ and every pair shares the same angle $\theta_{\mathrm{tet}}$ ($\hat{u}_i \cdot \hat{u}_j = \cos\theta_{\mathrm{tet}}$ for $i \ne j$) determines the exact ideal tetrahedral angle:

$$
0 = \left|\sum_{i=1}^{4} \hat{u}_i\right|^2 = 4 + 12\cos\theta_{\mathrm{tet}} \implies \cos\theta_{\mathrm{tet}} = -\frac{1}{3} \implies \theta_{\mathrm{tet}} = \arccos\!\left(-\frac{1}{3}\right) \approx 109.471^\circ.
$$

Water has four domains but only two bonded atoms, so its molecular shape is bent. Ammonia ($\mathrm{NH}_3$) has three bonds and one lone pair, giving a trigonal pyramidal molecular shape. Electron-domain geometry includes lone pairs; molecular shape describes atom positions.

These labels are models, not numerical guarantees that all bond angles equal ideal values. Lone pairs, different substituents and multiple bonding can alter angles. A structure with two bonding domains and no central lone pair, such as the introductory $\mathrm{CO}_2$ model, is linear ($\theta = 180^\circ$). Its symmetric geometry matters when combining bond dipoles.

A geometric drawing must also distinguish a two-dimensional representation from the three-dimensional molecule. Four lines on a page do not make a tetrahedral molecule square planar. More advanced bonding and coordination examples can require models beyond the simple main-group VSEPR cases used here. This lesson does not assign every metal complex a shape from an elementary domain count.

## Bond polarity versus molecular polarity

A bond dipole $\vec{\mu}_i$ is a vector. Molecular polarity depends on the vector sum $\vec{\mu}_{\mathrm{net}} = \sum_i \vec{\mu}_i$ and the full electron distribution. Two equal collinear bond vectors pointing in opposite directions cancel ($\vec{\mu}_1 + \vec{\mu}_2 = \vec{0}$), as in the symmetric two-bond model of $\mathrm{CO}_2$. Polar bonds do not therefore imply a polar molecule. Conversely, a bent arrangement generally prevents that simple cancellation.

For a synthetic two-bond model with equal bond dipole magnitudes $|\vec{\mu}_1| = |\vec{\mu}_2| = \mu$ separated by bond angle $\theta$, the law of cosines yields the resultant magnitude:

$$
\left|\vec{\mu}_{\mathrm{net}}\right| = \left|\vec{\mu}_1 + \vec{\mu}_2\right| = \sqrt{\mu^2 + \mu^2 + 2\mu^2\cos\theta} = 2\mu\cos\!\left(\frac{\theta}{2}\right).
$$

Assigning each bond a synthetic dipole magnitude $\mu = 1$ arbitrary dipole unit and separation angle $\theta = 104.5^\circ$ gives $|\vec{\mu}_{\mathrm{net}}| = 2\cos(104.5^\circ/2) = 2\cos(52.25^\circ) \approx 1.224435$ units. This is vector geometry with deliberately assigned dipoles, not the measured dipole moment of water. If the separation were $\theta = 180^\circ$, $\cos(90^\circ) = 0$ and the same equal vectors would sum to zero. Different bond magnitudes ($\mu_1 \ne \mu_2$) would not completely cancel merely because they were opposite.

Resonance structures describe alternative electron-bookkeeping forms for one delocalized species. The molecule is not assumed to switch repeatedly between drawings as a classical process. Equivalent resonance contributors can imply equal average bond character; one drawing alone may misrepresent the actual electron distribution. Counting valid contributors is not the same as counting distinct molecular species in a sample.

## Molecular orbitals, bond order and magnetism

Lewis structures count localized electron pairs and predict many main-group shapes. They do not explain every bond-strength or magnetic result. In the introductory molecular-orbital (MO) model, atomic orbitals combine into molecular orbitals spread over both nuclei. Bonding MOs lower energy and add electron density between the nuclei; antibonding MOs, marked with an asterisk ($*$), oppose bonding. Once electrons are filled in the stated order, calculate the **bond order**:

$$
\mathrm{BO} = \frac{N_{\mathrm{bonding}} - N_{\mathrm{antibonding}}}{2}.
$$

A positive bond order supports a net bond in this simple model. Among closely related species, removing an electron from an antibonding orbital lowers $N_{\mathrm{antibonding}}$ by $1$ and raises bond order by $0.5$; this is a qualitative comparison, not a formula for exact bond energy or length.

For second-row homonuclear diatomics, the supplied relative orbital ordering matters:

$$
\begin{aligned}
\mathrm{N}_2\ (10\ \mathrm{e}^-)&:\ (\sigma_{2s})^2 (\sigma_{2s}^*)^2 (\pi_{2p})^4 (\sigma_{2p})^2, && \mathrm{BO} = \frac{8 - 2}{2} = 3 \quad (\text{diamagnetic}), \\
\mathrm{O}_2\ (12\ \mathrm{e}^-)&:\ (\sigma_{2s})^2 (\sigma_{2s}^*)^2 (\sigma_{2p})^2 (\pi_{2p})^4 (\pi_{2p}^*)^2, && \mathrm{BO} = \frac{8 - 4}{2} = 2 \quad (2\ \text{unpaired } \mathrm{e}^-,\ \text{paramagnetic}), \\
\mathrm{O}_2^+\ (11\ \mathrm{e}^-)&:\ (\sigma_{2s})^2 (\sigma_{2s}^*)^2 (\sigma_{2p})^2 (\pi_{2p})^4 (\pi_{2p}^*)^1, && \mathrm{BO} = \frac{8 - 3}{2} = 2.5 \quad (1\ \text{unpaired } \mathrm{e}^-,\ \text{paramagnetic}).
\end{aligned}
$$

In the $\mathrm{N}_2$ model, the two $\pi_{2p}$ orbitals lie below $\sigma_{2p}$, reflecting $s$–$p$ mixing. $\mathrm{N}_2$ has $10$ valence electrons, giving $8$ bonding and $2$ antibonding electrons, so $\mathrm{BO} = 3$; all occupied orbitals are paired, making this model diamagnetic. For $\mathrm{O}_2$, use $\sigma_{2p}$ below $\pi_{2p}$. Its $12$ valence electrons fill $\sigma_{2s}$, $\sigma_{2s}^*$, $\sigma_{2p}$, and $\pi_{2p}$, then by Hund's rule place one electron with parallel spin into each of the two degenerate $\pi_{2p}^*$ orbitals before pairing. There are $8$ bonding and $4$ antibonding electrons, so $\mathrm{BO} = 2$, and the two unpaired electrons make the molecule paramagnetic. Removing one electron to form $\mathrm{O}_2^+$ removes it from a $\pi_{2p}^*$ orbital and raises the model bond order to $2.5$.

This comparison illustrates why a Lewis single/double/triple-bond drawing cannot by itself account for $\mathrm{O}_2$'s unpaired electrons. The orbital order and occupancy are assumptions of a qualitative diatomic model. It omits calculated orbital energies, electron correlation details and quantitative dissociation energies. MIT OpenCourseWare's [5.111SC Unit II](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/unit-ii-chemical-bonding-structure/) includes molecular-orbital theory after periodic, Lewis and VSEPR instruction; its [Lecture 13](https://ocw.mit.edu/courses/5-111sc-principles-of-chemical-science-fall-2014/pages/unit-ii-chemical-bonding-structure/lecture-13/) is used as a link-only scope comparator. No lecture text, question or figure is reproduced.

## Interactions and properties

All molecules exhibit dispersion interactions. Polar molecules can also have permanent-dipole interactions. Introductory hydrogen bonding involves an appropriate hydrogen attached to an electronegative atom and a compatible acceptor; simply containing an oxygen or nitrogen is not enough to establish every donor role. In ammonium ($\mathrm{NH}_4^+$), nitrogen's conventional Lewis structure has no available lone pair, so its role differs from ammonia's ($\mathrm{NH}_3$) even though both contain nitrogen and hydrogen.

“Like dissolves like” is a qualitative starting point, not a quantitative solubility theorem. Dissolution depends on the energy and entropy changes associated with separating old interactions and forming new ones. Ionic compounds are not guaranteed to be highly soluble merely because water is polar. The existing partitioning lesson provides a separate equilibrium model for distributing a specified solute between two phases.

## Worked example

For $\mathrm{NH}_4^+$, start with $N_{\mathrm{val}} = 5 + 4(1) - 1 = 8$ valence electrons, assign them to four $\mathrm{N{-}H}$ bonds and calculate nitrogen formal charge $\mathrm{FC}_{\mathrm{N}} = 5 - 0 - 8/2 = +1$. Four bonding domains give tetrahedral geometry ($\theta_{\mathrm{tet}} \approx 109.471^\circ$). For $\mathrm{O}_2$, $12$ valence electrons fill $8$ bonding and $4$ antibonding MOs, giving $\mathrm{BO} = (8 - 4)/2 = 2$ and two unpaired $\pi_{2p}^*$ electrons. For $\mathrm{O}_2^+$, removing one antibonding electron raises bond order to $\mathrm{BO} = (8 - 3)/2 = 2.5$. Lewis electron accounting, molecular shape, dipole-vector sums and delocalized MO occupancy answer related but distinct questions.

## Common mistakes and checks

Do not forget the ionic charge $q$ in the electron budget $N_{\mathrm{val}} = \sum V_a - q$. Do not equate formal charge with a complete measured charge distribution. Do not count a double bond as two independent VSEPR directions. Distinguish molecular shape from electron-domain geometry, and check vector cancellation ($\sum \vec{\mu}_i$) before inferring polarity. A qualitative interaction label alone does not provide a numerical boiling point or solubility.

## Limits of this lesson

The dipole magnitudes are synthetic, and the molecular examples illustrate standard introductory models. The lesson does not perform a quantum electronic-structure calculation or predict actual property values for an unknown material. No experimental procedure is supplied. Original instruction has substantial AI assistance and uses the existing chemistry scope reference without copied teaching text. The package remains partial, unreviewed and formative-only.
