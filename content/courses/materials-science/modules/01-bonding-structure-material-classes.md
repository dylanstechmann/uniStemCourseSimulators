# Bonding, structure, material classes and functional properties

**Status:** Original reading in partial Materials Science 0.3.0; unreviewed and formative-only. All named specimens and numerical scenarios are synthetic fictional teaching constructions, not measurements, design allowables or approved materials.

## 1. From interatomic interactions to structure–property chains

Materials science begins with a deceptively simple question: why can two substances with similar composition exhibit order-of-magnitude differences in stiffness, conductivity, or environmental stability? A rigorous answer follows the coupled **processing–structure–properties–performance** chain within a stated service environment. The chain is bidirectional rather than a single formula: processing alters defect populations and microstructure, microstructure controls properties, and service exposure (stress, temperature, chemistry, radiation) can evolve microstructure during use. No single link—especially a bonding label alone—predicts component behavior without quantitative evidence across length scales.

General Chemistry I provides the required preparation for electron configurations, electronegativity, stoichiometry, and thermochemistry. Physics: Mechanics and Calculus I support quantitative transport and elastic models, while Statics & Mechanics of Materials retains full stress, strain, beam, and structural-failure derivations not duplicated here.

Four idealized bonding models organize atomic cohesion:
- **Ionic bonding** arises from nondirectional electrostatic attraction between unlike ions, favoring close-packed charge-neutral coordination polyhedra constrained by cation-to-anion radius ratios.
- **Covalent bonding** shares valence electron density directionally along hybridized orbitals, fixing bond angles and low coordination numbers (such as tetrahedral $Z = 4$).
- **Metallic bonding** delocalizes valence electrons across positive ion cores, favoring high-symmetry close-packed lattices ($Z = 12$ or $8$) and accommodating slip without immediate electrostatic cleavage.
- **Secondary (van der Waals and hydrogen) bonding** couples induced or permanent dipoles with energies one to two orders of magnitude below primary bonds, governing interchain cohesion in polymers and molecular solids.

Real solids commonly display mixed character. Using Pauling electronegativities $\chi_A$ and $\chi_B$, an empirical fractional ionic character model is:

$$f_{\text{ionic}} = 1 - \exp\!\left[-\frac{1}{4}(\chi_A - \chi_B)^2\right]$$

Bonding models motivate hypotheses rather than guaranteed outcomes. Calling a fictional solid "metallic" does not assign a conductivity, yield strength, or corrosion rate because defects, grains, solutes, and temperature intervene. Conversely, high measured resistivity never uniquely proves ionic bonding.

## 2. First-principles derivations: potential wells, stiffness, expansion, and density

### A. Interatomic potential well and Young's modulus scaling

Consider an isolated pair of atoms separated by center-to-center distance $r$. Modeling long-range attraction and short-range Pauli-exclusion repulsion with a Mie-type pair potential gives:

$$U(r) = -\frac{A}{r^m} + \frac{B}{r^n}, \qquad n > m > 0$$

For ionic pairs, the attractive Coulomb term has $m = 1$ with $A = \alpha_M |z_1 z_2| e^2 / (4\pi\varepsilon_0)$ (where $\alpha_M$ is the Madelung constant), whereas dispersive van der Waals interactions take the Lennard-Jones exponents $m = 6$, $n = 12$. The net interatomic force $F(r) = -\mathrm{d}U/\mathrm{d}r$ vanishes at the equilibrium bond length $r_0$:

$$F(r) = -\frac{\mathrm{d}U}{\mathrm{d}r} = -\frac{m A}{r^{m+1}} + \frac{n B}{r^{n+1}} = 0 \implies r_0 = \left(\frac{n B}{m A}\right)^{\frac{1}{n - m}}$$

Substituting $B = (m/n) A r_0^{n - m}$ back into $U(r_0)$ yields the equilibrium bond energy (cohesive well depth) $U_0$:

$$U_0 = U(r_0) = -\frac{A}{r_0^m}\left(1 - \frac{m}{n}\right)$$

Expanding $U(r)$ in a Taylor series around $r_0$ for small displacement $\delta = r - r_0$ produces a harmonic spring term plus an anharmonic cubic correction:

$$U(r_0 + \delta) \approx U_0 + \frac{1}{2} S_0 \delta^2 - \frac{1}{6} g_0 \delta^3, \qquad S_0 \equiv \left.\frac{\mathrm{d}^2 U}{\mathrm{d}r^2}\right|_{r_0} = \frac{m(n - m) A}{r_0^{m+2}} = \frac{m n |U_0|}{r_0^2}$$

Here $S_0$ is the microscopic bond stiffness (in $\text{N/m}$). Applying a small tensile force $F \approx S_0 \delta$ across an effective atomic cross-sectional area $r_0^2$ generates engineering stress $\sigma \approx F/r_0^2$ and engineering strain $\varepsilon = \delta/r_0$. Taking the ratio proves why elastic modulus scales directly with bond-well curvature:

$$E = \frac{\sigma}{\varepsilon} \approx \frac{S_0 \delta / r_0^2}{\delta / r_0} = \frac{S_0}{r_0} = \frac{m n |U_0|}{r_0^3}$$

Two structural consequences follow immediately. First, deep, narrow wells (large $|U_0|$ and small $r_0$, as in stiff covalent and ionic ceramics) yield high $E$ and high melting temperature $T_m$. Second, **linear thermal expansion** $\alpha_L$ originates from asymmetry ($g_0 > 0$) of the potential well: at finite thermal energy $k_B T$, the Boltzmann-averaged displacement $\langle \delta \rangle \approx \frac{g_0 k_B T}{2 S_0^2}$ shifts outward, giving:

$$\alpha_L = \frac{1}{r_0}\frac{\mathrm{d}\langle \delta \rangle}{\mathrm{d}T} \approx \frac{g_0 k_B}{2 r_0 S_0^2} \propto \frac{1}{E\,r_0^3}$$

Thus strongly bonded, high-modulus solids typically exhibit lower thermal expansion coefficients, whereas weakly bonded polymers with shallow, highly asymmetric secondary-bond wells exhibit low $E$ and high $\alpha_L$.

### B. Theoretical crystal density and 1D thermal resistance

For an idealized defect-free crystal with $n_{\text{cell}}$ atoms per unit cell of molar mass $M$, unit-cell volume $V_c$, and Avogadro's constant $N_A = 6.022 \times 10^{23}\text{ mol}^{-1}$, theoretical mass density is:

$$\rho_{\text{th}} = \frac{n_{\text{cell}} M}{V_c N_A}$$

In cubic crystals with atomic radius $R$, hard-sphere contact fixes $V_c = a^3$ via $a = 2R$ for simple cubic ($n_{\text{cell}} = 1$), $a = 4R/\sqrt{3}$ for BCC ($n_{\text{cell}} = 2$), and $a = 2\sqrt{2}\,R$ for FCC ($n_{\text{cell}} = 4$). For a fictional FCC metal with $R = 0.140\text{ nm}$ ($1.40 \times 10^{-8}\text{ cm}$) and $M = 60.0\text{ g/mol}$, the lattice edge is $a = 2\sqrt{2}(1.40 \times 10^{-8}) = 3.9598 \times 10^{-8}\text{ cm}$, giving $V_c = 6.2090 \times 10^{-23}\text{ cm}^3$ and $\rho_{\text{th}} = (4 \times 60.0)/(6.2090 \times 10^{-23} \times 6.022 \times 10^{23}) \approx \mathbf{6.4188\text{ g/cm}^3}$. Separately, for an inventory specimen of mass $54\text{ g}$ and bulk volume $20\text{ cm}^3$, bulk density is $\rho = 54/20 = \mathbf{2.7\text{ g/cm}^3}$. Bulk density equals $\rho_{\text{th}}$ only when porosity and secondary phases vanish; open-pore versus closed-pore volume conventions must always be declared.

For steady one-dimensional heat conduction through an isotropic slab of thickness $L$, normal cross-sectional area $A$, and constant thermal conductivity $k$, integrating Fourier's law $q = -kA\,\mathrm{d}T/\mathrm{d}x$ across temperature drop $\Delta T$ yields the geometry-dependent thermal resistance:

$$R_{\text{th}} = \frac{\Delta T}{q} = \frac{L}{k A}$$

With fictional inputs $L = 0.020\text{ m}$, $k = 200\text{ W/(m}\cdot\text{K)}$, and $A = 0.005\text{ m}^2$, the denominator is $200 \times 0.005 = 1.0\text{ W}\cdot\text{m/K}$ and $R_{\text{th}} = \mathbf{0.020\text{ K/W}}$. Likewise, electrical resistance $R_{\text{el}} = \rho_{\text{el}} L / A$ depends on geometry, whereas resistivity $\rho_{\text{el}}$ is an intensive material descriptor at fixed temperature and microstructure. When a fictional treatment shifts resistivity from $2.0$ to $8.0$ arbitrary units, the fractional percentage increase is $[(8.0 - 2.0)/2.0] \times 100\% = \mathbf{300\%}$, whereas the final value is $400\%$ of the initial value.

### C. Ashby material-selection performance indices

When comparing material classes for mass-minimized structural components, single properties ($E$ or $\rho$ alone) are insufficient. Consider a stiffness-limited tie rod of fixed length $L$ and required axial stiffness $S_{\text{axial}} = E A / L$ with mass $m = \rho A L$. Eliminating the free cross-sectional area $A = S_{\text{axial}} L / E$ yields:

$$m = \left(S_{\text{axial}} L^2\right)\left(\frac{\rho}{E}\right) \implies M_{\text{tie}} = \frac{E}{\rho}$$

Minimizing mass maximizes the specific stiffness $M_{\text{tie}} = E/\rho$. For a square-section bending beam of fixed length $L$ and stiffness $S_{\text{beam}} = C_1 E I / L^3$ with second moment of area $I = b^4 / 12 = A^2 / 12$, eliminating $A = \sqrt{12 S_{\text{beam}} L^3 / (C_1 E)}$ yields:

$$m = \left(\frac{12 S_{\text{beam}} L^5}{C_1}\right)^{1/2}\left(\frac{\rho}{E^{1/2}}\right) \implies M_{\text{beam}} = \frac{E^{1/2}}{\rho}$$

For a flat plate in bending (width $w$ fixed, thickness $t$ free, $I = w t^3 / 12$), an analogous elimination gives $M_{\text{plate}} = E^{1/3}/\rho$. Changing geometry from axial tension to plate bending shifts the modulus exponent from $1$ to $1/3$, explaining why low-density foams, polymers, and composites can outperform dense steels in panels despite lower absolute $E$.

## 3. Quantitative structure–property and Ashby regime comparison

| Material class | Dominant bonding | Typical $E$ (GPa) | Typical $\alpha_L$ ($10^{-6}\text{ K}^{-1}$) | Dominant transport carrier | Key Ashby stiffness index | Primary structural confounder |
| --- | --- | --- | --- | --- | --- | --- |
| Metals and alloys | Metallic (delocalized) | $40\text{–}400$ | $8\text{–}25$ | Free electrons ($k$, $\sigma$ coupled) | High $E$, moderate $E/\rho$ | Dislocation density, grain size, alloying |
| Technical ceramics | Ionic / covalent network | $150\text{–}500$ | $1\text{–}10$ | Phonons (electronic usually low) | Very high $E/\rho$ and $E^{1/2}/\rho$ | Pre-existing flaws, porosity, brittle scatter |
| Thermoplastic / thermoset polymers | Covalent chain + secondary interchain | $0.5\text{–}5$ | $40\text{–}200$ | Phonons (short mean free path) | Competitive $E^{1/3}/\rho$ in panels | Viscoelastic creep, $T_g$ proximity, crystallinity |
| Aligned fiber composites | Mixed primary + engineered interface | $20\text{–}250$ (axial) | Anisotropic (near $0$ axial) | Direction-dependent matrix/fiber | Superior $E/\rho$ and $E^{1/2}/\rho$ | Transverse weakness, delamination, voids |

Class labels organize hypotheses across structural scales: electronic bonding, molecular architecture, crystal or amorphous arrangement, microstructure (grains, pores, precipitates), and component geometry. Fictional candidates such as `Boralith` cannot be identified as real alloys from density or modulus alone, nor is any composite automatically superior once anisotropy, joining, and interfacial failures enter.

## 4. Failure modes, confounders, and model-boundary limits

1. **Pair-potential idealization limits:** The scalar Mie potential $U(r)$ omits many-body electron-gas embedding in metals and angular covalent bond-bending stiffness; it gives scaling intuition for $E$ and $\alpha_L$, not validated elastic constants.
2. **Porosity bias in density:** Open pores depress bulk density below $\rho_{\text{th}}$ without shifting crystal spacing; bulk versus skeletal volume conventions must be declared.
3. **Contact resistance and spreading:** Steady 1D $R_{\text{th}} = L/(kA)$ omits contact resistance, lateral spreading, radiation, transients, and $k(T)$, supplying no thermal design or operating setting.
4. **Conflating stiffness, strength, and toughness:** High bond curvature $S_0$ raises $E$, yet fracture resistance depends independently on flaws and plastic-zone dissipation.
5. **Unverified Ashby screening:** Maximizing $E^{1/2}/\rho$ ignores hard constraints (temperature, corrosion, fracture, fatigue). Missing evidence remains unknown and cannot be waived by a performance index.

All numerical exercises use small synthetic values for auditable arithmetic; no instrument operating procedure, heat-treatment recipe, standard-specific compliance or material approval follows from this reading.

The official [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) and [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) serve as link-only scope comparators; existing General Chemistry and Classical Mechanics records provide prerequisite links only.
