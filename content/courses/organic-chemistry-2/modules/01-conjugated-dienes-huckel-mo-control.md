# Conjugated Dienes, Hückel Molecular Orbitals & Kinetic vs. Thermodynamic Control

**Module:** 1 (`organic-chemistry-2-1`) | **Scope:** Theoretical & synthetic physical-organic modeling (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [OpenStax Organic Chemistry 14.1](https://openstax.org/books/organic-chemistry/pages/14-1-stability-of-conjugated-dienes-molecular-orbital-theory).

## 1. Hückel Molecular-Orbital Ladder for Linear Polyenes

When $n$ $sp^2$-hybridized $p_z$ orbitals overlap linearly along a conjugated polyene chain (such as 1,3-butadiene with $n = 4$, hexa-1,3,5-triene with $n = 6$, or octa-1,3,5,7-tetraene with $n = 8$), Hückel molecular-orbital (HMO) theory diagonalizes an $n \times n$ nearest-neighbor interaction matrix parameterized by the Coulomb integral $\alpha$ (the energy of an isolated $2p_z$ electron) and the resonance integral $\beta < 0$ (the stabilizing nearest-neighbor $\pi$-overlap integral). Under the standard HMO approximations—zero overlap $S_{ij} = \delta_{ij}$, uniform diagonal $\alpha$, and nearest-neighbor coupling $\beta$—the eigenvalues for an open linear chain of $n$ conjugated carbons are given analytically by:

$$E_k = \alpha + 2\beta \cos\!\left(\frac{k\pi}{n+1}\right), \qquad k = 1, 2, \dots, n.$$

Because $\beta$ is negative, $k = 1$ yields the lowest-energy bonding molecular orbital ($\psi_1$, zero vertical nodes), and each increment in $k$ introduces one additional vertical node ($k - 1$ nodes) until $k = n$ produces the highest antibonding orbital ($\psi_n$, $n - 1$ nodes). For an even-carbon neutral polyene with $n$ $\pi$-electrons filling the lowest $n/2$ orbitals ($k = 1, \dots, n/2$), the Highest Occupied Molecular Orbital (HOMO) is $k = n/2$ and the Lowest Unoccupied Molecular Orbital (LUMO) is $k = n/2 + 1$. Their dimensionless energy separation in units of $|\beta|$ is:

$$\frac{\Delta E_{\text{HOMO–LUMO}}}{|\beta|} = 2\left[\cos\!\left(\frac{(n/2)\pi}{n+1}\right) - \cos\!\left(\frac{(n/2+1)\pi}{n+1}\right)\right] = -4\cos\!\left(\frac{(n/2+1)\pi}{n+1}\right) = 4\sin\!\left(\frac{\pi}{2(n+1)}\right).$$

As conjugation length $n$ grows, $\Delta E_{\text{HOMO–LUMO}}$ narrows monotonically: from $2.000|\beta|$ for ethene ($n = 2$), to $1.236|\beta|$ for 1,3-butadiene ($n = 4$), to $0.890|\beta|$ for hexa-1,3,5-triene ($n = 6$), and $0.695|\beta|$ for octa-1,3,5,7-tetraene ($n = 8$). Simultaneously, the total $\pi$-electron energy $E_{\pi} = 2\sum_{k=1}^{n/2} E_k$ falls below the localized reference energy of $n/2$ isolated ethylenic double bonds ($n\alpha + n\beta$), defining the Hückel delocalization energy:

$$\text{DE}_{\pi} = E_{\pi} - (n\alpha + n\beta).$$

For 1,3-butadiene ($n = 4$), $E_1 = \alpha + 1.618\beta$ and $E_2 = \alpha + 0.618\beta$, so $E_{\pi} = 4\alpha + 4.472\beta$ and $\text{DE}_{\pi} = 0.472\beta$ (a stabilization of $0.472|\beta|$ relative to two non-conjugated alkenes). Notice that this thermodynamic stabilization also appears in heats of hydrogenation: hydrogenating 1,3-butadiene releases roughly $15\text{ kJ/mol}$ less heat than twice the hydrogenation enthalpy of 1-butene.

## 2. UV-Vis Absorption Shifts & Particle-in-a-Box Scaling

Narrowing the HOMO–LUMO energy gap shifts the lowest-energy $\pi \to \pi^*$ electronic absorption band to longer wavelength ($\lambda_{\max}$, a bathochromic or red shift). Relating transition energy to photon wavelength via Planck's constant ($h = 6.62607 \times 10^{-34}\text{ J}\cdot\text{s}$), speed of light ($c = 2.99792 \times 10^{8}\text{ m/s}$), and Avogadro's constant ($N_A = 6.02214 \times 10^{23}\text{ mol}^{-1}$) gives the molar photon conversion factor:

$$\Delta E\ [\text{kJ/mol}] = \frac{N_A h c}{\lambda \times 10^{-6}} = \frac{119627}{\lambda\ [\text{nm}]}.$$

For example, ethene absorbs near $165\text{ nm}$ ($725\text{ kJ/mol}$), 1,3-butadiene near $217\text{ nm}$ ($551\text{ kJ/mol}$), and all-trans-hexa-1,3,5-triene near $258\text{ nm}$ ($464\text{ kJ/mol}$). In a complementary 1D particle-in-a-box model of effective conjugated length $L_{\text{eff}} = (n + 1)l_0$, the HOMO–LUMO transition scales as $\Delta E = \frac{h^2}{8 m_e L_{\text{eff}}^2}(n + 1)$, predicting $\lambda_{\max} \propto L_{\text{eff}}^2 / (n + 1) \propto (n + 1)$. Both HMO and box models capture the same qualitative trend while ignoring electron-electron repulsion and bond-length alternation—which is why real infinite polyenes converge to a finite band gap rather than zero gap.

## 3. Kinetic vs. Thermodynamic Control in 1,2- and 1,4-Additions

When an unsymmetrical conjugated diene such as 1,3-butadiene reacts with a Brønsted acid $\text{H–X}$ (in a synthetic gas-phase or idealized solution free-energy model), protonation at a terminal carbon ($C_1$) generates a resonance-stabilized allylic carbocation intermediate bearing positive charge density at $C_2$ and $C_4$. Subsequent nucleophilic capture at $C_2$ yields the 1,2-adduct, whereas capture at $C_4$ yields the 1,4-adduct.

Whether the 1,2- or 1,4-adduct dominates depends on whether the reaction operates under **kinetic control** (irreversible product formation governed by activation barriers $\Delta G^\ddagger$) or **thermodynamic control** (reversible equilibration governed by product free energies $\Delta G^\circ$):

- Under **kinetic control** (low thermal energy $RT$, negligible reverse ionization), the product ratio equals the forward rate-constant ratio:
  $$\frac{[P_{1,2}]}{[P_{1,4}]} = \frac{k_{1,2}}{k_{1,4}} = \exp\!\left(\frac{\Delta G^\ddagger_{1,4} - \Delta G^\ddagger_{1,2}}{R T}\right) = \exp\!\left(\frac{\Delta\Delta G^\ddagger}{R T}\right).$$
  Because $C_2$ often carries higher electrostatic charge density or experiences ion-pair proximity to the departing $\text{X}^-$, $\Delta G^\ddagger_{1,2} < \Delta G^\ddagger_{1,4}$ frequently holds, favoring the 1,2-adduct rapidly.
- Under **thermodynamic control** (higher $RT$ enabling reversible ionization back to the allylic cation), the equilibrium ratio reflects product stability:
  $$\frac{[P_{1,4}]}{[P_{1,2}]} = K_{\text{eq}} = \exp\!\left(\frac{\Delta G^\circ_{1,2} - \Delta G^\circ_{1,4}}{R T}\right).$$
  Because the 1,4-adduct possesses a more highly substituted internal double bond, it is typically more stable ($\Delta G^\circ_{1,4} < \Delta G^\circ_{1,2}$), dominating once equilibration occurs.

## 4. Worked Numerical Example

Consider synthetic linear triene **SynthTriene-1** ($n = 6$ conjugated carbons) with effective $\beta_{\text{eff}} = -260.0\text{ kJ/mol}$ and a competing 1,2- vs. 1,4-addition manifold at $T = 298.15\text{ K}$ ($RT = 2.4790\text{ kJ/mol}$):

1. **Hückel HOMO–LUMO gap:** For $n = 6$, HOMO is $k = 3$ and LUMO is $k = 4$:
   $$\frac{\Delta E}{|\beta|} = 2\left[\cos\!\left(\frac{3\pi}{7}\right) - \cos\!\left(\frac{4\pi}{7}\right)\right] = 4\cos\!\left(\frac{3\pi}{7}\right) = 0.89008.$$
   In energy units, $\Delta E_{\text{HMO}} = 0.89008 \times 260.0 = 231.4\text{ kJ/mol}$.
2. **UV-Vis wavelength:** A synthetic polyene with experimental transition energy $\Delta E_{\text{obs}} = 450.0\text{ kJ/mol}$ corresponds to:
   $$\lambda_{\max} = \frac{119627}{450.0} = 265.8\text{ nm}.$$
3. **Kinetic vs. thermodynamic selectivity:** If $\Delta G^\ddagger_{1,4} - \Delta G^\ddagger_{1,2} = +4.20\text{ kJ/mol}$ while $\Delta G^\circ_{1,2} - \Delta G^\circ_{1,4} = +5.60\text{ kJ/mol}$ at $298.15\text{ K}$, then under strict kinetic control $[P_{1,2}]/[P_{1,4}] = \exp(4.20 / 2.47896) = 5.443$, whereas at full equilibrium $[P_{1,4}]/[P_{1,2}] = \exp(5.60 / 2.47896) = 9.574$.

## 5. Assumptions and Scope Boundaries

HMO eigenvalues assume zero overlap, uniform $\beta$ (neglecting single/double bond-length alternation), and zero electron correlation. Kinetic vs. thermodynamic ratios assume strictly first-order irreversible capture or complete chemical equilibrium without side polymerization. All parameters are synthetic teaching models; no experimental reagent preparation, solvent handling, or clinical claims are included.
