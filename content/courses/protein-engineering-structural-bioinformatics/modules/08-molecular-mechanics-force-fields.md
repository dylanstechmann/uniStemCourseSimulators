# Molecular Mechanics Force Fields: Bonded Terms, Lennard-Jones & Screened Electrostatics

## Learning aims

Atomistic molecular dynamics (MD), energy minimization, and physics-based protein design rely on empirical **molecular mechanics (MM) force fields**—classical analytical potential energy functions $U(\mathbf{r}_1, \dots, \mathbf{r}_N)$ parameterized against quantum chemistry and condensed-phase thermodynamic benchmarks to evaluate energies and forces millions of times faster than electronic-structure calculations. Understanding every term in $U(\mathbf{r})$ is essential for spotting numerical instabilities, steric clashes, dielectric artifacts, and broken physical assumptions in structural simulations. In this module we dissect Class I additive biomolecular force fields (bonded stretches, angle bends, periodic dihedrals, Lennard-Jones dispersion/repulsion, and Coulomb/Debye-Hückel electrostatics), derive equilibrium van der Waals contact radii and Lorentz-Berthelot combining rules, quantify the huge energetic contrast between buried low-dielectric and aqueous screened salt bridges, and examine the fundamental physical limits of fixed-charge harmonic models.

## Anatomy of a Class I additive molecular mechanics force field

A standard biomolecular force field (such as AMBER, CHARMM, or OPLS families) decomposes total potential energy $U(\mathbf{r})$ into local **bonded** terms acting along the covalent molecular graph and pairwise **nonbonded** terms acting through space between atoms separated by three or more bonds (with scaled $1\text{–}4$ corrections):

$$\begin{aligned}
U(\mathbf{r}) &= U_{\mathrm{bond}} + U_{\mathrm{angle}} + U_{\mathrm{dihedral}} + U_{\mathrm{LJ}} + U_{\mathrm{elec}}, \\
U_{\mathrm{bond}} &= \sum_{\mathrm{bonds}} \frac{1}{2}\,k_b\,(r - r_0)^2, \\
U_{\mathrm{angle}} &= \sum_{\mathrm{angles}} \frac{1}{2}\,k_\theta\,(\theta - \theta_0)^2, \\
U_{\mathrm{dihedral}} &= \sum_{\mathrm{torsions}} \frac{V_n}{2}\,\big[1 + \cos(n\phi - \gamma)\big].
\end{aligned}$$

Notice the vast stiffness hierarchy across bonded terms:
- Covalent bond stretching is extraordinarily stiff ($k_b \approx 200{,}000$ to $450{,}000\ \mathrm{kJ/(mol \cdot nm^2)}$): stretching a single C–C bond by just $0.012\ \mathrm{nm}$ ($0.12\ \text{\AA}$) costs $18.0\ \mathrm{kJ/mol}$! Because bond vibrations oscillate on $\sim 10\ \mathrm{fs}$ timescales, MD simulations routinely constrain X–H bond lengths (e.g., LINCS/SHAKE) to permit $2\ \mathrm{fs}$ integration timesteps.
- Valence angle bending ($k_\theta \approx 300$–$600\ \mathrm{kJ/(mol \cdot rad^2)}$) is moderately stiff, whereas proper dihedral rotations ($V_n \approx 1$–$15\ \mathrm{kJ/mol}$, except the planar peptide bond at $\sim 80\ \mathrm{kJ/mol}$) are soft and govern conformational transitions across side-chain rotamers ($\chi_1, \chi_2$) and backbone $(\phi, \psi)$ basins. Improper dihedrals (harmonic penalties on out-of-plane angle $\xi$) enforce planar aromatic rings, planar peptide groups, and L-amino-acid $\mathrm{C}_\alpha$ chirality!

## Derivation: Lennard-Jones interactions, combining rules, and dielectric electrostatic screening

### 1. Lennard-Jones 12–6 potential and Lorentz-Berthelot mixing

Nonbonded van der Waals interactions balance two distinct quantum-mechanical effects between neutral atoms separated by distance $r_{ij}$: attractive London dispersion (induced-dipole–induced-dipole correlation decaying as $-r_{ij}^{-6}$) and short-range Pauli exclusion repulsion (steep empirical $+r_{ij}^{-12}$ wall):

$$\begin{aligned}
U_{\mathrm{LJ}}(r) &= 4\,\varepsilon_{ij}\left[\left(\frac{\sigma_{ij}}{r}\right)^{12} - \left(\frac{\sigma_{ij}}{r}\right)^6\right].
\end{aligned}$$

Setting the radial force $F(r) = -dU_{\mathrm{LJ}}/dr = 0$ locates the equilibrium contact distance $r_{\min}$ and confirms the exact energy minimum and zero-crossing point:

$$\begin{aligned}
\frac{dU_{\mathrm{LJ}}}{dr} &= 4\,\varepsilon_{ij}\left[-\frac{12\,\sigma_{ij}^{12}}{r^{13}} + \frac{6\,\sigma_{ij}^{6}}{r^{7}}\right] = 0 \implies \left(\frac{\sigma_{ij}}{r_{\min}}\right)^6 = \frac{1}{2}, \\
r_{\min} &= 2^{1/6}\,\sigma_{ij} \approx 1.12246\,\sigma_{ij}, \\
U_{\mathrm{LJ}}(r_{\min}) &= -\varepsilon_{ij}, \qquad U_{\mathrm{LJ}}(\sigma_{ij}) = 0.
\end{aligned}$$

Pay close attention to the brutal asymmetry of the $r^{-12}$ steric wall! Moving two atoms just $10\%$ closer than $\sigma$ ($r = 0.90\,\sigma$) drives $(\sigma/r)^{12} - (\sigma/r)^6 = 3.54 - 1.88 = +1.66$, turning an attractive contact of $-\varepsilon$ into a massive $+6.6\,\varepsilon$ steric clash! This explains why raw crystal structures or unrelaxed homology models often exhibit huge positive initial energies until steepest-descent minimization relieves sub-angstrom overlaps.

For heteroatomic pairs $(i, j)$, AMBER and CHARMM compute cross-parameters via the **Lorentz-Berthelot combining rules** (arithmetic mean for diameter $\sigma$, geometric mean for well depth $\varepsilon$):

$$\begin{aligned}
\sigma_{ij} &= \frac{\sigma_i + \sigma_j}{2}, \qquad \varepsilon_{ij} = \sqrt{\varepsilon_i\,\varepsilon_j}.
\end{aligned}$$

### 2. Coulomb and Debye-Hückel screened electrostatics

Partial atomic charges $q_i, q_j$ (in elementary charge units $e$) separated by distance $r$ (in $\mathrm{nm}$) in a homogeneous medium of relative dielectric constant $\varepsilon_r$ interact via Coulomb's law with the molar electrostatic constant $k_e = \frac{N_A e^2}{4\pi \varepsilon_0} = 138.935\ \mathrm{kJ \cdot nm / (mol \cdot e^2)}$:

$$\begin{aligned}
U_{\mathrm{elec}}(r) &= \frac{138.935\,q_i q_j}{\varepsilon_r\,r}.
\end{aligned}$$

In physiological aqueous electrolyte solutions (ionic strength $I \approx 150\ \mathrm{mM}$ monovalent salt), mobile counterions form an ionic atmosphere that screens electrostatic interactions exponentially beyond the **Debye screening length** $\lambda_D$ ($\lambda_D \approx 0.78$–$0.80\ \mathrm{nm}$ at $150\ \mathrm{mM}$ salt, $298\ \mathrm{K}$), yielding the **Debye-Hückel screened potential**:

$$\begin{aligned}
U_{\mathrm{DH}}(r) &= \frac{138.935\,q_i q_j}{\varepsilon_r\,r}\,\exp\!\left(-\frac{r}{\lambda_D}\right).
\end{aligned}$$

Compare the magnitude immediately! A $+1 / -1$ salt bridge at $r = 0.30\ \mathrm{nm}$ inside a dry low-dielectric protein interior ($\varepsilon_r = 4.0$) feels a raw Coulomb attraction of $-115.8\ \mathrm{kJ/mol}$, whereas on a water-exposed surface ($\varepsilon_r = 78.4$) with $150\ \mathrm{mM}$ salt screening ($\lambda_D = 0.80\ \mathrm{nm}$) at $r = 0.40\ \mathrm{nm}$, the attraction drops more than $40$-fold to just $-2.69\ \mathrm{kJ/mol}$! (And remember from Module 9: burying that interior salt bridge also incurs a colossal Born desolvation penalty!)

## Fully worked example

Evaluate core bonded and nonbonded terms on a benign synthetic model pocket (`SynPocket-8`) using $k_e = 138.935\ \mathrm{kJ \cdot nm / (mol \cdot e^2)}$:

1. **Lennard-Jones interaction in the attractive well versus steric clash regime:**
   For an attractive carbon-pair contact with $\varepsilon = 0.80\ \mathrm{kJ/mol}$, $\sigma = 0.35\ \mathrm{nm}$, and separation $r = 0.40\ \mathrm{nm}$:

$$\begin{aligned}
\frac{\sigma}{r} &= \frac{0.35}{0.40} = 0.8750, \\
\left(\frac{\sigma}{r}\right)^6 &= (0.8750)^6 = 0.44880, \qquad \left(\frac{\sigma}{r}\right)^{12} = (0.44880)^2 = 0.20142, \\
U_{\mathrm{LJ}}(0.40\ \mathrm{nm}) &= 4(0.80)(0.20142 - 0.44880) = 3.20 \times (-0.24738) = -0.7916\ \mathrm{kJ/mol}.
\end{aligned}$$

   Now compress a second pair ($\varepsilon = 1.00\ \mathrm{kJ/mol}$, $\sigma = 0.36\ \mathrm{nm}$) into a mild steric clash at $r = 0.32\ \mathrm{nm}$ ($\sigma/r = 1.1250$):

$$\begin{aligned}
\left(\frac{\sigma}{r}\right)^6 &= 2.02729, \qquad \left(\frac{\sigma}{r}\right)^{12} = 4.10989, \\
U_{\mathrm{LJ}}(0.32\ \mathrm{nm}) &= 4(1.00)(4.10989 - 2.02729) = +8.330\ \mathrm{kJ/mol}.
\end{aligned}$$

   A compression of just $0.04\ \mathrm{nm}$ ($0.4\ \text{\AA}$) inside $\sigma$ injects $+8.33\ \mathrm{kJ/mol}$ of repulsive strain!

2. **Lorentz-Berthelot equilibrium contact radius:**
   For two heteroatoms with $\sigma_i = 0.34\ \mathrm{nm}$ and $\sigma_j = 0.38\ \mathrm{nm}$:

$$\begin{aligned}
\sigma_{ij} &= \frac{0.34 + 0.38}{2} = 0.360\ \mathrm{nm}, \\
r_{\min} &= 2^{1/6}\,\sigma_{ij} = 1.12246 \times 0.360 = 0.4041\ \mathrm{nm}.
\end{aligned}$$

3. **Harmonic covalent bond stretching strain:**
   With $k_b = 250{,}000\ \mathrm{kJ/(mol \cdot nm^2)}$ and stretch $\Delta r = r - r_0 = 0.012\ \mathrm{nm}$:

$$\begin{aligned}
U_{\mathrm{bond}} &= \frac{1}{2}(250{,}000)(0.012)^2 = 125{,}000 \times (1.44 \times 10^{-4}) = 18.0\ \mathrm{kJ/mol}.
\end{aligned}$$

4. **Buried unscreened Coulomb versus aqueous Debye-Hückel electrostatics:**
   For unit opposite charges ($q_1 = +1, q_2 = -1$):
   - Buried pocket ($\varepsilon_r = 4.0$, $r = 0.30\ \mathrm{nm}$):

$$\begin{aligned}
U_{\mathrm{elec}} &= \frac{138.935 \times (-1.0)}{4.0 \times 0.30} = -\frac{138.935}{1.20} = -115.8\ \mathrm{kJ/mol}.
\end{aligned}$$

   - Aqueous surface ($\varepsilon_r = 78.4$, $r = 0.40\ \mathrm{nm}$, $\lambda_D = 0.80\ \mathrm{nm}$):

$$\begin{aligned}
U_{\mathrm{DH}} &= \frac{138.935 \times (-1.0)}{78.4 \times 0.40}\,\exp\!\left(-\frac{0.40}{0.80}\right) = (-4.4303) \times 0.60653 = -2.687\ \mathrm{kJ/mol}.
\end{aligned}$$

## Regimes, model breakdown and biosafety/non-clinical scope

Class I additive force fields reproduce folded protein conformations, native fluctuations, and small-molecule hydration with impressive fidelity when simulated in explicit water with Particle Mesh Ewald (PME) long-range electrostatics, yet they fail fundamentally in four physical regimes:
- **Covalent bond making and breaking:** Because $U_{\mathrm{bond}} = \frac{1}{2}k_b(r - r_0)^2$ rises quadratically to infinity as $r \to \infty$, standard MM force fields cannot simulate enzymatic bond cleavage or proton transfer; simulating reaction mechanisms requires hybrid quantum-mechanics/molecular-mechanics (QM/MM) or reactive potentials.
- **Electronic polarizability omissions:** Fixed point charges cannot respond dynamically when a polar residue moves from aqueous bulk ($\varepsilon_r \approx 78$) into a hydrophobic active site ($\varepsilon_r \approx 2$–$4$), causing systematic errors in metalloprotein coordination, cation–$\pi$ interactions, and buried hydrogen-bond strengths unless polarizable force fields (such as Drude or AMOEBA) are used.
- **Fixed protonation states:** Standard MD locks Asp, Glu, His, Lys, and Cys protonation states before the run starts, missing microenvironment-induced $\mathrm{p}K_a$ shifts of $2$–$4$ units inside enzyme active sites unless constant-pH MD is employed.
- **Long-range truncation artifacts:** Hard electrostatic cutoffs create severe force discontinuities and artificial charge-layering; rigorous explicit-solvent simulations always treat long-range electrostatics with Ewald/PME summation.

All force-field potentials, atomic parameters, and pocket models in this module are strictly benign `synthetic-original` teaching exercises. This package is unreviewed, formative-only, non-clinical, and non-GMP, with zero laboratory protocols or hazardous agent modeling.
