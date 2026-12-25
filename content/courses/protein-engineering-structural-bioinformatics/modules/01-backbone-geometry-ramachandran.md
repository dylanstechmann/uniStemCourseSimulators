# Polypeptide Backbone Geometry, Peptide-Bond Planarity & Ramachandran Energetics

## Learning aims

Every functional property of a protein—its thermal folding stability, catalytic active-site pre-organization, molecular recognition interface, and resistance to aggregation—emerges directly from the covalent stereochemistry and conformational freedom of its polypeptide backbone. Rather than behaving as a freely jointed polymer chain with arbitrary internal bond angles, a polypeptide backbone behaves as a sequence of rigid planar peptide plates linked by swivel joints at each alpha-carbon ($\mathrm{C}_\alpha$). In this module we formalize the resonance stabilization of the peptide bond, derive the harmonic and cosine torsional energetics governing deviations from planarity ($\omega$), compute cis/trans Boltzmann isomer populations for non-proline versus proline residues, quantify canonical alpha-helix and beta-strand axial lengths and hydrogen-bonding topologies, and connect Ramachandran steric exclusion to the conformational entropy cost of protein folding.

## Covalent stereochemistry and planar peptide units

A polypeptide chain is built from repeating $-\mathrm{N}-\mathrm{C}_\alpha-\mathrm{C}'-$ backbone units connected by amide (peptide) bonds between the carbonyl carbon $\mathrm{C}'_i$ of residue $i$ and the amide nitrogen $\mathrm{N}_{i+1}$ of residue $i+1$. Lone-pair electron delocalization from the nitrogen $p$ orbital into the carbonyl $\pi^*$ antibonding orbital confers approximately $40\%$ partial double-bond character on the $\mathrm{C}'-\mathrm{N}$ linkage. This electronic resonance shortens the peptide $\mathrm{C}'-\mathrm{N}$ bond to approximately $0.133\ \mathrm{nm}$ (compared with $0.146\ \mathrm{nm}$ for a pure $\mathrm{C}_\alpha-\mathrm{N}$ single bond), slightly lengthens the $\mathrm{C}'=\mathrm{O}$ bond to $0.123\ \mathrm{nm}$, and creates a substantial rotational energy barrier around the peptide torsion angle $\omega$.

Because of this rotational barrier, six consecutive backbone atoms—$\mathrm{C}_{\alpha,i}$, $\mathrm{C}'_i$, $\mathrm{O}_i$, $\mathrm{N}_{i+1}$, $\mathrm{H}_{i+1}$, and $\mathrm{C}_{\alpha,i+1}$—lie nearly in a single plane. Two planar configurations exist:
1. **Trans peptide bond ($\omega \approx 180^\circ$):** places consecutive $\mathrm{C}_\alpha$ atoms and their bulky side chains on opposite sides of the $\mathrm{C}'-\mathrm{N}$ bond, minimizing steric repulsion. Over $99.9\%$ of non-proline peptide bonds in high-resolution macromolecular structures adopt the trans conformation.
2. **Cis peptide bond ($\omega \approx 0^\circ$):** places consecutive $\mathrm{C}_\alpha$ atoms on the same side of the peptide bond, creating severe steric crowding for standard L-amino acids. For X–Pro peptide bonds, however, the cyclic pyrrolidine ring covalently links the proline side chain back to the backbone nitrogen $\mathrm{N}$, creating comparable steric crowding against the preceding $\mathrm{C}_{\alpha,i}$ in *both* trans and cis geometries; consequently, cis-proline accounts for roughly $5\%$ to $30\%$ of X–Pro bonds depending on local sequence context and often acts as a rate-limiting folding isomerization bottleneck.

With bond lengths, bond angles, and $\omega$ largely constrained, the local backbone conformation of residue $i$ is specified by just two rotatable single-bond dihedral angles flanking $\mathrm{C}_{\alpha,i}$:
- **$\phi_i$ (phi):** rotation around the $\mathrm{N}_i-\mathrm{C}_{\alpha,i}$ bond, defined by atoms $\mathrm{C}'_{i-1}-\mathrm{N}_i-\mathrm{C}_{\alpha,i}-\mathrm{C}'_i$.
- **$\psi_i$ (psi):** rotation around the $\mathrm{C}_{\alpha,i}-\mathrm{C}'_i$ bond, defined by atoms $\mathrm{N}_i-\mathrm{C}_{\alpha,i}-\mathrm{C}'_i-\mathrm{N}_{i+1}$.

## Derivation: Peptide planarity strain, Boltzmann isomer equilibria, and backbone entropy

### 1. Torsional strain energy of peptide-bond non-planarity

Because peptide-bond resonance depends on orbital overlap proportional to $\cos^2\omega$, the periodic torsional energy penalty for twisting a trans peptide bond by an angle $\delta\omega = \omega - 180^\circ$ (or a cis bond by $\delta\omega = \omega$) is captured to leading order by a twofold cosine barrier of height $V_2$:

$$\begin{aligned}
E(\omega) &= \frac{V_2}{2}\,\big(1 - \cos(2\omega)\big), \\
\Delta E(\delta\omega) &= \frac{V_2}{2}\,\big(1 - \cos(2\,\delta\omega)\big) \approx V_2\,(\delta\omega_{\mathrm{rad}})^2 \quad \text{for } |\delta\omega| \ll 1\ \mathrm{rad}.
\end{aligned}$$

A typical resonance barrier $V_2 \approx 80.0\ \mathrm{kJ/mol}$ penalizes a $90^\circ$ twisted transition state by the full $80.0\ \mathrm{kJ/mol}$ (explaining why uncatalyzed cis/trans isomerization occurs on timescales of seconds to minutes at room temperature), while modest structural twists of $5^\circ$ to $15^\circ$ cost only $0.6$ to $5.4\ \mathrm{kJ/mol}$ and can be compensated by strong buried hydrogen-bond networks or active-site strain.

### 2. Equilibrium Boltzmann fraction of cis versus trans peptide bonds

For a two-state isomerization equilibrium $\text{trans} \rightleftharpoons \text{cis}$ with standard free-energy difference $\Delta G_{\mathrm{cis-trans}} = G_{\mathrm{cis}} - G_{\mathrm{trans}} > 0$, statistical mechanics fixes the equilibrium constant $K_{\mathrm{cis/trans}}$ and fractional cis population $f_{\mathrm{cis}}$ at absolute temperature $T$ (with $R = 8.3145 \times 10^{-3}\ \mathrm{kJ/(mol \cdot K)}$):

$$\begin{aligned}
K_{\mathrm{cis/trans}} &= \frac{[\mathrm{cis}]}{[\mathrm{trans}]} = \exp\!\left(-\frac{\Delta G_{\mathrm{cis-trans}}}{R T}\right), \\
f_{\mathrm{cis}} &= \frac{K_{\mathrm{cis/trans}}}{1 + K_{\mathrm{cis/trans}}} = \frac{1}{1 + \exp\!\left(\Delta G_{\mathrm{cis-trans}} / (R T)\right)}.
\end{aligned}$$

Notice the extreme exponential sensitivity to small steric free-energy differences: at $T = 298.15\ \mathrm{K}$ ($R T = 2.479\ \mathrm{kJ/mol}$), reducing $\Delta G_{\mathrm{cis-trans}}$ from $10.0\ \mathrm{kJ/mol}$ (typical non-proline steric penalty) to $2.0\ \mathrm{kJ/mol}$ (an X–Pro bond) increases the equilibrium cis population nearly $18$-fold, from $1.74\%$ to $30.86\%$.

### 3. Secondary-structure axial geometry and hydrogen-bond stoichiometry

Hard-sphere contact modeling by G. N. Ramachandran and colleagues demonstrated that simple van der Waals repulsion—principally clashes between the side-chain $\mathrm{C}_\beta$ atom of L-amino acids and adjacent backbone carbonyl oxygens or amide hydrogens—excludes roughly $70\%$ to $80\%$ of the $(\phi, \psi)$ torus. Two low-energy basins dominate folded globular proteins:

- **Right-handed $\alpha$-helix** ($\phi \approx -57^\circ$, $\psi \approx -47^\circ$): rises $0.15\ \mathrm{nm}$ per residue with $3.6$ residues per turn (helical pitch $0.54\ \mathrm{nm}$). Backbone carbonyl oxygen $i$ forms a linear hydrogen bond with amide proton $i + 4$, creating a $13$-atom hydrogen-bonded ring ($3.6_{13}$ helix). For an isolated $\alpha$-helix of $N_{\mathrm{res}} \ge 5$ residues, the first four amide NH groups and last four carbonyl C=O groups lack intra-helical partners, giving exact backbone hydrogen-bond count and axial length:

$$\begin{aligned}
L_{\alpha} &= 0.15\ \mathrm{nm} \times N_{\mathrm{res}}, \\
N_{\mathrm{HB},\alpha} &= N_{\mathrm{res}} - 4.
\end{aligned}$$

- **Extended $\beta$-strand** ($\phi \approx -139^\circ, \psi \approx +135^\circ$ for antiparallel; $\phi \approx -119^\circ, \psi \approx +113^\circ$ for parallel): adopts a nearly stretched pleated backbone rising approximately $0.34\ \mathrm{nm}$ per residue (more than twice the axial extension of an $\alpha$-helix of equal residue count!):

$$\begin{aligned}
L_{\beta} &= 0.34\ \mathrm{nm} \times N_{\mathrm{res}}, \\
\frac{L_{\beta}}{L_{\alpha}} &= \frac{0.34}{0.15} \approx 2.267.
\end{aligned}$$

Two amino acids break standard L-amino-acid Ramachandran symmetry: **glycine** lacks a $\mathrm{C}_\beta$ atom and therefore accesses a broad, nearly symmetric region including the left-handed $\alpha_L$ basin ($\phi \approx +60^\circ, \psi \approx +40^\circ$) critical for tight $\beta$-turns; **proline** locks $\phi$ into a narrow window around $-63^\circ \pm 15^\circ$ via its pyrrolidine ring and lacks an amide proton, preventing it from donating intra-helical $i \to i - 4$ hydrogen bonds and making it a strong helix breaker in interior positions while serving as an effective N-cap or turn initiator.

### 4. Conformational entropy penalty of fixing backbone dihedrals

Even after Ramachandran exclusion restricts each unfolded residue to an effective number $\Omega_u$ of accessible rotameric and backbone $(\phi, \psi)$ microstates (typically $\Omega_u \approx 6$ to $10$ for standard residues, higher for glycine, and roughly $2$ to $3$ for proline), folding locks each residue into roughly $\Omega_n \approx 1$ native basin. Treating $N$ independent residues in the unfolded chain gives the Boltzmann conformational entropy loss $\Delta S_{\mathrm{conf}}$ and corresponding destabilizing free-energy contribution $-T \Delta S_{\mathrm{conf}}$ opposing folding:

$$\begin{aligned}
\Delta S_{\mathrm{conf}} &= R \ln\!\left(\frac{\Omega_n^N}{\Omega_u^N}\right) = -N R \ln(\Omega_u), \\
-T \Delta S_{\mathrm{conf}} &= N R T \ln(\Omega_u).
\end{aligned}$$

This direct statistical-mechanical expression underpins one of the classic rational protein-engineering stabilization strategies: replacing a flexible glycine in a rigid loop with a $\beta$-branched or proline residue (where stereochemistry permits) reduces $\Omega_u$ in the *unfolded* state, shrinking the entropic cost of folding by $\Delta\Delta G_{\mathrm{ent}} \approx R T \ln(\Omega_{u,\mathrm{wt}} / \Omega_{u,\mathrm{mut}})$ without needing any new native enthalpic contacts!

## Fully worked example

Consider a benign synthetic linker and scaffold model (`SynLink-1`) analyzed at $T = 298.15\ \mathrm{K}$ ($R T = 2.47897\ \mathrm{kJ/mol}$, rounded to $2.479\ \mathrm{kJ/mol}$ in intermediate display):

1. **Alpha-helix axial length and hydrogen-bond stoichiometry:**
   For a $24$-residue synthetic $\alpha$-helical spacer ($N_{\mathrm{res}} = 24$):

$$\begin{aligned}
L_{\alpha} &= 24 \times 0.15\ \mathrm{nm} = 3.60\ \mathrm{nm}, \\
N_{\mathrm{HB},\alpha} &= 24 - 4 = 20\ \text{intra-helical backbone hydrogen bonds}, \\
N_{\mathrm{turns}} &= \frac{24}{3.6} = 6.67\ \text{helical turns}.
\end{aligned}$$

   Increasing the helical spacer to $36$ residues stretches the axial end-to-end length linearly to $36 \times 0.15 = 5.40\ \mathrm{nm}$. Comparing a $20$-residue segment folded as an $\alpha$-helix ($L_\alpha = 3.00\ \mathrm{nm}$) versus an extended $\beta$-strand ($L_\beta = 20 \times 0.34 = 6.80\ \mathrm{nm}$) yields the axial extension ratio $L_\beta / L_\alpha = 6.80 / 3.00 = 2.267$.

2. **Cis isomer fraction of a model X–Pro peptide bond:**
   Given $\Delta G_{\mathrm{cis-trans}} = 2.00\ \mathrm{kJ/mol}$ at $T = 298.15\ \mathrm{K}$ ($R T = 2.47897\ \mathrm{kJ/mol}$):

$$\begin{aligned}
\frac{\Delta G_{\mathrm{cis-trans}}}{R T} &= \frac{2.00}{2.47897} = 0.80679, \\
f_{\mathrm{cis}} &= \frac{1}{1 + \exp(0.80679)} = \frac{1}{1 + 2.2407} = 0.30858 \quad (30.86\%).
\end{aligned}$$

   By contrast, a non-proline peptide bond with $\Delta G_{\mathrm{cis-trans}} = 10.0\ \mathrm{kJ/mol}$ gives $f_{\mathrm{cis}} = 1 / (1 + \exp(4.0339)) = 1.74\%$, demonstrating quantitatively why cis peptide bonds concentrate heavily before proline residues.

3. **Peptide-bond torsional strain at $\delta\omega = 15^\circ$:**
   With barrier $V_2 = 80.0\ \mathrm{kJ/mol}$ and twist $\delta\omega = 15^\circ$ ($2\delta\omega = 30^\circ$, $\cos 30^\circ = \sqrt{3}/2 = 0.86603$):

$$\begin{aligned}
\Delta E(15^\circ) &= \frac{80.0}{2}\,\big(1 - \cos 30^\circ\big) = 40.0 \times (1 - 0.86603) = 5.359\ \mathrm{kJ/mol}.
\end{aligned}$$

   Notice that the small-angle quadratic approximation $V_2 (\delta\omega_{\mathrm{rad}})^2 = 80.0 \times (0.26180)^2 = 5.483\ \mathrm{kJ/mol}$ agrees within $2.3\%$ at $15^\circ$!

4. **Backbone conformational entropy penalty for a $10$-residue loop:**
   Fixing $N = 10$ residues from $\Omega_u = 8$ accessible unfolded backbone states each into a single native conformation ($\Omega_n = 1$) at $T = 298.15\ \mathrm{K}$ imposes:

$$\begin{aligned}
-T \Delta S_{\mathrm{conf}} &= 10 \times 2.47897 \times \ln(8) = 24.7897 \times 2.07944 = 51.55\ \mathrm{kJ/mol}.
\end{aligned}$$

   Overcoming just ten residues of backbone conformational entropy therefore requires more than $51\ \mathrm{kJ/mol}$ of favorable hydrophobic burial, packing, and hydrogen-bond enthalpy!

## Regimes, model breakdown and biosafety/non-clinical scope

Rigid-plane peptide geometry and hard-sphere Ramachandran steric maps provide a robust first-order geometric filter for structure validation and de novo backbone design, yet they break down in three important regimes:
- **Quantum-mechanical pyramidalization and strain:** High-resolution sub-angstrom crystal structures reveal genuine non-planar peptide twists ($\delta\omega$ up to $15^\circ$–$20^\circ$) and mild nitrogen pyramidalization stabilized by adjacent dipole-dipole interactions or catalytically strained active sites; treating $\omega = 180^\circ$ as infinitely stiff misses this subtle energetic reservoir.
- **Context-dependent neighbor coupling:** Classical Ramachandran plots treat residue $i$ as an isolated dipeptide ($\text{Ac-X-NHMe}$), ignoring steric and electrostatic coupling between neighboring residues $(i-1, i, i+1)$ and side-chain rotamer ($\chi_1$) dependence; modern backbone rotamer libraries condition $(\phi, \psi)$ distributions explicitly on $\chi_1$ and flanking amino acids.
- **Residual unfolded-state structure:** The independent-state entropy estimate $-N R \ln\Omega_u$ assumes a featureless random coil in the unfolded ensemble, whereas real denatured polypeptides retain local polyproline-II bias and nascent helical turns that alter the true folding entropy change.

All polypeptide spacer dimensions, torsional barriers, and entropy estimates in this module are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no academic credit, carries zero wet-lab synthesis or peptide-handling protocols, and makes strictly zero clinical, therapeutic, or GMP claims.
