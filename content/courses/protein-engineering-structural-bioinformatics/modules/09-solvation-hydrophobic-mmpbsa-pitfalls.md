# Implicit & Explicit Solvation, the Hydrophobic Effect & MM-PBSA/GBSA Energy Pitfalls

## Learning aims

Proteins do not fold or bind ligands in vacuum: liquid water is an active thermodynamic participant whose hydrogen-bond network drives hydrophobic core burial and opposes burying charged or polar side chains through enormous **desolvation penalties**. Computationally, modeling solvent spans a spectrum from fast continuum **implicit solvent** models (Born, Poisson-Boltzmann PB, and Generalized Born GB coupled with surface-area SASA terms) to expensive atomistic **explicit water** simulations. In this module we derive the Born ion solvation equation, quantify the delicate cancellation between buried electrostatic attraction and desolvation cost, formulate the nonpolar SASA hydrophobic burial model, dissect the MM-PBSA/GBSA end-state binding free-energy cycle, and expose four high-frequency pitfalls—large-number cancellation error, omitted receptor reorganization, conformational entropy noise, and missing discrete bridging waters—that routinely mislead naïve free-energy rankings.

## The hydrophobic effect and solvent thermodynamics

Why do nonpolar amino-acid side chains (Leu, Ile, Val, Phe, Trp) partition spontaneously out of water into the protein interior? At room temperature ($298\ \mathrm{K}$), transferring a small nonpolar alkane from liquid hydrocarbon into water is actually near-zero or slightly favorable in enthalpy ($\Delta H \approx 0$ to $-2\ \mathrm{kJ/mol}$), yet strongly *unfavorable* in entropy ($\Delta S \ll 0$)! Liquid water maintains its dense tetrahedral hydrogen-bond network around small nonpolar solutes by restricting water orientational configurations in the first hydration shell, imposing an entropic free-energy penalty roughly proportional to exposed nonpolar **Solvent-Accessible Surface Area (SASA)**.

When two hydrophobic patches bury upon protein folding or protein-ligand binding ($\Delta\mathrm{SASA} = \mathrm{SASA}_{\mathrm{bound}} - \mathrm{SASA}_{\mathrm{unbound}} < 0$), those constrained shell waters are released back into high-entropy bulk water, yielding a favorable nonpolar solvation free-energy change:

$$\Delta G_{\mathrm{np}} = \gamma\,\Delta\mathrm{SASA} + b,$$

where the effective microscopic surface tension coefficient $\gamma$ typically lies near $2.0$ to $3.0\ \mathrm{kJ/(mol \cdot nm^2)}$ (equivalently $0.020$ to $0.030\ \mathrm{kJ/(mol \cdot \text{\AA}^2)}$, depending on cavity vs. dispersion parameterization). At higher temperatures ($> 350\ \mathrm{K}$), the hydrophobic effect shifts from entropy-driven to enthalpy-driven, which directly generates the positive unfolding heat-capacity change $\Delta C_p > 0$ derived in Module 2!

## Derivation: Born desolvation, salt-bridge energy balance, and MM-PBSA/GBSA cycles

### 1. Continuum Born solvation model for a spherical ion

Consider moving a spherical ion of charge $q$ (in elementary charge units $e$) and cavity radius $a$ (in $\mathrm{nm}$) from vacuum ($\varepsilon_{\mathrm{in}} = 1$) into a continuum dielectric solvent of permittivity $\varepsilon_{\mathrm{out}}$ (for water at $298\ \mathrm{K}$, $\varepsilon_{\mathrm{out}} = 78.4$). Integrating the electrostatic charging work $W = \int_0^q \psi(q')\,dq'$ at the sphere boundary ($\psi = k_e q' / (\varepsilon a)$) in solvent minus vacuum yields the **Born solvation free energy**:

$$\begin{aligned}
\Delta G_{\mathrm{Born}} &= -\frac{138.935\,q^2}{2\,a}\left(1 - \frac{1}{\varepsilon_{\mathrm{out}}}\right)\ \mathrm{kJ/mol}.
\end{aligned}$$

Notice two critical scaling laws in $\Delta G_{\mathrm{Born}}$:
1. **Quadratic charge scaling ($q^2$):** A divalent ion ($q = \pm 2$, such as $\mathrm{Mg}^{2+}$ or $\mathrm{Zn}^{2+}$) has **$4\times$ larger** hydration energy than a monovalent ion of identical radius!
2. **Inverse-radius scaling ($1/a$):** Stripping water from a small charged group ($a = 0.20\ \mathrm{nm}$) moving from bulk water into a dry nonpolar core incurs a staggering desolvation penalty exceeding $+340\ \mathrm{kJ/mol}$!

Because proteins are irregularly shaped poly-atomic dielectrics with internal permittivity $\varepsilon_{\mathrm{in}} \approx 1$–$4$ embedded in aqueous salt ($\varepsilon_{\mathrm{out}} = 78.4$), exact continuum electrostatics solves the linearized **Poisson-Boltzmann (PB)** partial differential equation numerically on a 3D grid, while **Generalized Born (GB)** approximates PB analytically by assigning each atom an effective Born radius $R_i$ measuring how deeply it is buried inside the low-dielectric solute cavity.

### 2. Why buried salt bridges can be net destabilizing

Now combine Module 8's buried Coulomb attraction ($\Delta G_{\mathrm{pair,in}} < 0$) with the polar desolvation penalty required to strip hydration water from *both* charged partners ($\Delta G_{\mathrm{desolv}} > 0$) plus any favorable van der Waals/nonpolar packing ($\Delta G_{\mathrm{vdW/np}} < 0$):

$$\Delta G_{\mathrm{net}} = \Delta G_{\mathrm{pair,in}} + \Delta G_{\mathrm{desolv}} + \Delta G_{\mathrm{vdW/np}}.$$

Even though the direct electrostatic attraction inside a low-dielectric pocket is huge (say $-92.0\ \mathrm{kJ/mol}$), the desolvation cost of stripping bulk water from two oppositely charged side chains can easily reach $+108.0\ \mathrm{kJ/mol}$, yielding a *positive* (net destabilizing!) transfer energy unless hydrogen-bond geometry, local backbone dipoles, and packing optimize the interaction precisely! This explains why deeply buried unpaired charges are exceedingly rare in globular protein cores—and why substituting a buried salt bridge with a well-packed hydrophobic pair often *stabilizes* a protein scaffold!

### 3. MM-PBSA / MM-GBSA end-state free-energy decomposition and pitfalls

To estimate relative binding free energies $\Delta G_{\mathrm{bind}}$ from explicit-solvent MD trajectories without running computationally expensive alchemical free-energy perturbation (FEP), **MM-PBSA** (or **MM-GBSA**) strips explicit water molecules from saved trajectory snapshots and closes a thermodynamic cycle between vacuum molecular mechanics energy ($E_{\mathrm{MM}}$) and continuum solvation free energy ($G_{\mathrm{solv}} = G_{\mathrm{polar}} + G_{\mathrm{np}}$):

$$\begin{aligned}
\Delta G_{\mathrm{bind}} &= \Delta E_{\mathrm{MM}} + \Delta G_{\mathrm{polar,solv}} + \Delta G_{\mathrm{np,solv}} - T\Delta S_{\mathrm{conf}}, \\
\Delta E_{\mathrm{MM}} &= \Delta E_{\mathrm{internal}} + \Delta E_{\mathrm{vdW}} + \Delta E_{\mathrm{elec}}.
\end{aligned}$$

In the widely used **single-trajectory protocol**, unbound receptor and unbound ligand coordinates are extracted directly from the *complex* trajectory so $\Delta E_{\mathrm{internal}} = 0$ identically by cancellation. While fast, this approximation hides four severe quantitative traps:
1. **Large-number cancellation amplification:** For polar or charged interfaces, $\Delta E_{\mathrm{elec}}$ (e.g., $-180\ \mathrm{kJ/mol}$) and $\Delta G_{\mathrm{PB}}$ (e.g., $+245\ \mathrm{kJ/mol}$) are huge numbers of opposite sign whose sum is small! A modest $5\%$ sensitivity error in $\Delta G_{\mathrm{PB}}$—easily caused by changing internal dielectric $\varepsilon_{\mathrm{in}}$ from $1$ to $2$ or tweaking atomic radii—shifts total $\Delta G_{\mathrm{bind}}$ by $12\ \mathrm{kJ/mol}$ (a $125$-fold error in predicted $K_D$!).
2. **Omitted conformational reorganization energy ($\Delta G_{\mathrm{reorg}}$):** Because the single-trajectory protocol never simulates the free receptor or free ligand separately, it assumes zero strain upon binding ($\Delta E_{\mathrm{internal}} = 0$), systematically over-predicting affinity for flexible induced-fit pockets!
3. **Conformational entropy truncation:** Normal-mode or quasi-harmonic $-T\Delta S_{\mathrm{conf}}$ estimates converge notoriously slowly and are often omitted altogether, leaving an enthalpy-biased score that over-rewards large flexible ligands.
4. **Invisible bridging water molecules:** Replacing explicit solvent with a smooth continuum erases conserved structured water molecules that mediate essential hydrogen-bond bridges inside active sites and binding grooves, mis-ranking mutants that displace or require those discrete waters!

## Fully worked example

Audit solvation energetics and an MM-PBSA decomposition for a benign synthetic binder complex (`SynBind-Sol9`) at $T = 298.15\ \mathrm{K}$ ($k_e = 138.935\ \mathrm{kJ \cdot nm / (mol \cdot e^2)}$, $\varepsilon_{\mathrm{out}} = 78.4$):

1. **Born hydration free energy of monovalent ions:**
   For $|q| = 1$ and cavity radius $a = 0.20\ \mathrm{nm}$:

$$\begin{aligned}
1 - \frac{1}{78.4} &= 1 - 0.012755 = 0.987245, \\
\Delta G_{\mathrm{Born}}(0.20\ \mathrm{nm}) &= -\frac{138.935 \times 1^2}{2 \times 0.20} \times 0.987245 = -347.338 \times 0.987245 = -342.9\ \mathrm{kJ/mol}.
\end{aligned}$$

   Increasing the ion radius by $25\%$ to $a = 0.25\ \mathrm{nm}$ reduces the hydration magnitude proportionally to $-342.9 \times (0.20 / 0.25) = -274.3\ \mathrm{kJ/mol}$.

2. **Nonpolar hydrophobic SASA burial contribution:**
   Burying $6.40\ \mathrm{nm}^2$ of hydrophobic surface ($\Delta\mathrm{SASA} = -6.40\ \mathrm{nm}^2$) with $\gamma = 2.50\ \mathrm{kJ/(mol \cdot nm^2)}$ contributes:

$$\begin{aligned}
\Delta G_{\mathrm{np}} &= 2.50 \times (-6.40) = -16.0\ \mathrm{kJ/mol}.
\end{aligned}$$

3. **Buried salt-bridge desolvation balance:**
   Suppose transferring an ion pair into a buried cavity yields interior electrostatic attraction $\Delta G_{\mathrm{pair,in}} = -92.0\ \mathrm{kJ/mol}$, total desolvation penalty $\Delta G_{\mathrm{desolv}} = +108.0\ \mathrm{kJ/mol}$, and van der Waals/nonpolar packing $\Delta G_{\mathrm{vdW/np}} = -12.0\ \mathrm{kJ/mol}$:

$$\begin{aligned}
\Delta G_{\mathrm{net}} &= -92.0 + 108.0 - 12.0 = +4.0\ \mathrm{kJ/mol}.
\end{aligned}$$

   Despite $-92.0\ \mathrm{kJ/mol}$ of Coulomb attraction, desolvation tips the net balance $+4.0\ \mathrm{kJ/mol}$ unfavorable!

4. **MM-PBSA net free energy and cancellation sensitivity:**
   Given $\Delta E_{\mathrm{vdW}} = -145.0\ \mathrm{kJ/mol}$, $\Delta E_{\mathrm{elec}} = -180.0\ \mathrm{kJ/mol}$, $\Delta G_{\mathrm{PB}} = +245.0\ \mathrm{kJ/mol}$, $\Delta G_{\mathrm{np}} = -18.0\ \mathrm{kJ/mol}$, and $-T\Delta S_{\mathrm{conf}} = +62.0\ \mathrm{kJ/mol}$:

$$\begin{aligned}
\Delta G_{\mathrm{bind}} &= -145.0 - 180.0 + 245.0 - 18.0 + 62.0 = -36.0\ \mathrm{kJ/mol}.
\end{aligned}$$

   Notice the polar cancellation: $\Delta E_{\mathrm{elec}} + \Delta G_{\mathrm{PB}} = +65.0\ \mathrm{kJ/mol}$ is net *unfavorable*, meaning binding is driven by van der Waals plus nonpolar burial ($-163.0\ \mathrm{kJ/mol}$) overcoming both polar desolvation ($+65.0$) and entropy loss ($+62.0$)! And if a $5\%$ continuum modeling error perturbs a $+240.0\ \mathrm{kJ/mol}$ polar solvation term:

$$\begin{aligned}
\delta(\Delta G_{\mathrm{bind}}) &= 0.05 \times 240.0 = 12.0\ \mathrm{kJ/mol},
\end{aligned}$$

   which spans over two orders of magnitude in predicted $K_D$ ($\exp(12.0 / 2.479) \approx 126$-fold)!

## Regimes, model breakdown and biosafety/non-clinical scope

MM-PBSA and MM-GBSA perform best for ranking **congeneric series of rigid, closely related ligands or single-site conservative mutations** sharing identical net charge and binding mode, where systematic dielectric, entropy, and reorganization offsets partially cancel across analogs. They fail badly when comparing ligands of differing net formal charge, flexible scaffolds undergoing large induced-fit rearrangements, or metal/bridging-water-mediated pockets—regimes where rigorous explicit-solvent **alchemical free-energy perturbation (FEP / TI)** is required.

All solvation energies, SASA values, and MM-PBSA budgets in this module are strictly benign `synthetic-original` teaching abstractions. This package is unreviewed, formative-only, non-clinical, and non-GMP; it makes no therapeutic binding predictions, clinical candidate claims, or wet-lab claims.
