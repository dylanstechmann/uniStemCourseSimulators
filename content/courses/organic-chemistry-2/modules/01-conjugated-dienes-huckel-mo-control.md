# Conjugated Dienes, Hückel Molecular Orbitals & Kinetic vs. Thermodynamic Control

**Module:** 1 (`organic-chemistry-2-1`) | **Scope:** Theoretical & synthetic physical-organic modeling (`organic-chemistry-2`, v0.2.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [OpenStax Organic Chemistry 14.1](https://openstax.org/books/organic-chemistry/pages/14-1-stability-of-conjugated-dienes-molecular-orbital-theory).

## 1. Hückel Molecular-Orbital Ladder for Linear Polyenes

When $n$ $sp^2$-hybridized $p_z$ orbitals overlap linearly along a conjugated polyene chain (such as 1,3-butadiene with $n = 4$, hexa-1,3,5-triene with $n = 6$, or octa-1,3,5,7-tetraene with $n = 8$), Hückel molecular-orbital (HMO) theory diagonalizes an $n \times n$ nearest-neighbor interaction matrix parameterized by the Coulomb integral $\alpha$ (the energy of an isolated $2p_z$ electron) and the resonance integral $\beta < 0$ (the stabilizing nearest-neighbor $\pi$-overlap integral). Under the standard HMO approximations—zero overlap $S_{ij} = \delta_{ij}$, uniform diagonal $\alpha$, and nearest-neighbor coupling $\beta$—the eigenvalues for an open linear chain of $n$ conjugated carbons are given analytically by:

$$E_k = \alpha + 2\beta \cos\!\left(\frac{k\pi}{n+1}\right), \qquad k = 1, 2, \dots, n.$$

Because $\beta$ is negative, $k = 1$ yields the lowest-energy bonding molecular orbital ($\psi_1$, zero vertical nodes), and each increment in $k$ introduces one additional vertical node ($k - 1$ nodes) until $k = n$ produces the highest antibonding orbital ($\psi_n$, $n - 1$ nodes). For an even-carbon neutral polyene with $n$ $\pi$-electrons filling the lowest $n/2$ orbitals ($k = 1, \dots, n/2$), the Highest Occupied Molecular Orbital (HOMO) is $k = n/2$ and the Lowest Unoccupied Molecular Orbital (LUMO) is $k = n/2 + 1$. Their dimensionless energy separation in units of $|\beta|$ is:

$$\frac{\Delta E_{\text{HOMO–LUMO}}}{|\beta|} = 2\left[\cos\!\left(\frac{(n/2)\pi}{n+1}\right) - \cos\!\left(\frac{(n/2+1)\pi}{n+1}\right)\right] = -4\cos\!\left(\frac{(n/2+1)\pi}{n+1}\right) = 4\sin\!\left(\frac{\pi}{2(n+1)}\right).$$

As conjugation length $n$ grows, $\Delta E_{\text{HOMO–LUMO}}$ narrows monotonically: from $2.000|\beta|$ for ethene ($n = 2$), to $1.236|\beta|$ for 1,3-butadiene ($n = 4$), to $0.890|\beta|$ for hexa-1,3,5-triene ($n = 6$), and $0.695|\beta|$ for octa-1,3,5,7-tetraene ($n = 8$). Simultaneously, the total $\pi$-electron energy $E_{\pi} = 2\sum_{k=1}^{n/2} E_k$ falls below the localized reference energy of $n/2$ isolated ethylenic double bonds ($n\alpha + n\beta$), defining the Hückel delocalization energy:

$$\text{DE}_{\pi} = E_{\pi} - (n\alpha + n\beta).$$

For 1,3-butadiene ($n = 4$), $E_1 = \alpha + 1.618\beta$ and $E_2 = \alpha + 0.618\beta$, so $E_{\pi} = 4\alpha + 4.472\beta$ and $\text{DE}_{\pi} = 0.472\beta$ (a stabilization of $0.472|\beta|$ relative to two non-conjugated alkenes). Notice that this thermodynamic stabilization also appears in heats of hydrogenation: hydrogenating 1,3-butadiene releases roughly $15\text{ kJ/mol}$ less heat than twice the hydrogenation enthalpy of 1-butene.

## 2. First-Principles Derivation: Secular Recurrence, Coulson Bond Orders & Peierls Band Gap

### 2.1 Tridiagonal Hückel Secular Equation and Normalized LCAO Eigenvectors

Express each molecular orbital as a linear combination of atomic $2p_z$ orbitals, $\psi_k = \sum_{j=1}^{n} c_{jk}\phi_j$. Applying the variational principle $\partial \langle \psi_k | \hat{H} | \psi_k \rangle / \partial c_{jk} = 0$ under the HMO matrix elements $H_{jj} = \alpha$, $H_{j,j\pm 1} = \beta$, $H_{ij} = 0$ for $|i - j| > 1$, and $S_{ij} = \delta_{ij}$ produces a homogeneous linear difference equation for every carbon site $j = 1, \dots, n$:

$$(\alpha - E_k) c_{jk} + \beta\left(c_{j-1,k} + c_{j+1,k}\right) = 0, \qquad c_{0,k} = c_{n+1,k} = 0.$$

Dividing through by $\beta$ and introducing the dimensionless energy variable $x = (\alpha - E)/\beta$ transforms the secular system into a three-term recurrence:

$$c_{j+1,k} + x\,c_{jk} + c_{j-1,k} = 0.$$

The secular determinant $D_n(x)$ of this $n \times n$ tridiagonal matrix satisfies the Chebyshev recurrence $D_n(x) = x D_{n-1}(x) - D_{n-2}(x)$ with $D_0(x) = 1$ and $D_1(x) = x$. Substituting the trigonometric ansatz $x = -2\cos\theta$ yields the closed-form identity $D_n(-2\cos\theta) = (-1)^n \sin((n+1)\theta)/\sin\theta$ and standing-wave amplitudes $c_{jk} = A\sin(j\theta)$. Enforcing the hard-wall boundary condition $c_{n+1,k} = A\sin((n+1)\theta) = 0$ selects exactly $n$ distinct roots:

$$\theta_k = \frac{k\pi}{n+1}, \qquad E_k = \alpha - \beta x_k = \alpha + 2\beta\cos\!\left(\frac{k\pi}{n+1}\right), \qquad k = 1, 2, \dots, n.$$

Normalizing $\sum_{j=1}^{n} c_{jk}^2 = 1$ via the trigonometric sum $\sum_{j=1}^{n} \sin^2(jk\pi/(n+1)) = (n+1)/2$ yields the exact LCAO expansion coefficients:

$$c_{jk} = \sqrt{\frac{2}{n+1}}\sin\!\left(\frac{jk\pi}{n+1}\right).$$

From these coefficients, the **Coulson $\pi$-bond order** between adjacent carbons $r$ and $r+1$ sums the weighted orbital overlap across all occupied MOs (with occupation $n_k = 2$ for $k = 1, \dots, n/2$):

$$P_{r,r+1} = \sum_{k=1}^{n/2} n_k\, c_{rk}\, c_{r+1,k} = \frac{4}{n+1}\sum_{k=1}^{n/2} \sin\!\left(\frac{rk\pi}{n+1}\right)\sin\!\left(\frac{(r+1)k\pi}{n+1}\right).$$

For 1,3-butadiene ($n = 4$), evaluating $P_{12}$ and $P_{23}$ explicitly gives:

$$P_{12} = P_{34} = \frac{4}{5}\left[\sin\!\left(\frac{\pi}{5}\right)\sin\!\left(\frac{2\pi}{5}\right) + \sin\!\left(\frac{2\pi}{5}\right)\sin\!\left(\frac{4\pi}{5}\right)\right] = \frac{2}{\sqrt{5}} = 0.8944,$$

$$P_{23} = \frac{4}{5}\left[\sin\!\left(\frac{2\pi}{5}\right)\sin\!\left(\frac{3\pi}{5}\right) + \sin\!\left(\frac{4\pi}{5}\right)\sin\!\left(\frac{6\pi}{5}\right)\right] = \frac{1}{\sqrt{5}} = 0.4472.$$

Notice the physical meaning of this derivation: in Lewis notation, $\text{C}_2\text{–C}_3$ is drawn as a pure single bond ($P = 0$) and $\text{C}_1\text{=C}_2$ as a full double bond ($P = 1$). Hückel eigenvectors prove that delocalization transfers $\pi$-electron density into the central bond ($P_{23} = 0.4472$), shortening $\text{C}_2\text{–C}_3$ relative to an alkane single bond and creating a rotational barrier separating the *s-trans* and *s-cis* conformers. Meanwhile, total $\pi$-energy satisfies the exact bond-order sum rule $E_{\pi} = n\alpha + 2\beta\sum_{r=1}^{n-1} P_{r,r+1}$: for 1,3-butadiene, $2(0.8944 + 0.4472 + 0.8944) = 4.4721$, recovering $E_{\pi} = 4\alpha + 4.4721\beta$ identically.

### 2.2 Free-Electron Box Scaling and Alternating-$\beta$ Peierls Gap

In the complementary 1D free-electron particle-in-a-box model, $n$ $\pi$-electrons occupy standing-wave eigenstates $E_m = \frac{m^2 h^2}{8 m_e L_{\text{eff}}^2}$ inside a box of effective length $L_{\text{eff}} = (n + 1)l_0$ (extending half a bond length past each terminal carbon, with mean $\text{C–C}$ spacing $l_0 \approx 1.40 \times 10^{-10}\text{ m}$). Promoting an electron from $m_{\text{HOMO}} = n/2$ to $m_{\text{LUMO}} = n/2 + 1$ yields:

$$\Delta E_{\text{PIB}} = \frac{h^2}{8 m_e L_{\text{eff}}^2}\left[\left(\frac{n}{2}+1\right)^2 - \left(\frac{n}{2}\right)^2\right] = \frac{h^2}{8 m_e L_{\text{eff}}^2}(n+1) = \frac{h^2}{8 m_e l_0^2}\frac{1}{n+1}.$$

Both uniform-$\beta$ HMO ($\Delta E_{\text{HMO}} = 4|\beta|\sin(\pi / (2(n+1))) \sim 2\pi|\beta|/(n+1)$) and particle-in-a-box predict $\Delta E \propto (n+1)^{-1} \to 0$ as $n \to \infty$. Introducing two distinct resonance integrals—$\beta_d$ for shorter double bonds and $\beta_s$ for longer single bonds ($|\beta_d| > |\beta_s|$)—yields the Su–Schrieffer–Heeger (dimerized chain) dispersion relation:

$$E_{\pm}(q) = \alpha \pm \sqrt{\beta_d^2 + \beta_s^2 + 2\beta_d\beta_s\cos(2ql_0)}, \qquad \lim_{n \to \infty}\Delta E_{\text{gap}} = 2\left|\beta_d - \beta_s\right| > 0.$$

Thus, single/double bond-length alternation (a one-dimensional **Peierls distortion**) opens a permanent finite optical band gap even in an infinite conjugated polyacetylene chain.

## 3. UV-Vis Absorption Shifts & Kinetic vs. Thermodynamic Control

Narrowing the HOMO–LUMO energy gap shifts the lowest-energy $\pi \to \pi^*$ electronic absorption band to longer wavelength ($\lambda_{\max}$, a bathochromic or red shift). Relating transition energy to photon wavelength via Planck's constant ($h = 6.62607 \times 10^{-34}\text{ J}\cdot\text{s}$), speed of light ($c = 2.99792 \times 10^{8}\text{ m/s}$), and Avogadro's constant ($N_A = 6.02214 \times 10^{23}\text{ mol}^{-1}$) gives the molar photon conversion factor:

$$\Delta E\ [\text{kJ/mol}] = \frac{N_A h c}{\lambda \times 10^{-6}} = \frac{119627}{\lambda\ [\text{nm}]}.$$

For example, ethene absorbs near $165\text{ nm}$ ($725\text{ kJ/mol}$), 1,3-butadiene near $217\text{ nm}$ ($551\text{ kJ/mol}$), and all-trans-hexa-1,3,5-triene near $258\text{ nm}$ ($464\text{ kJ/mol}$).

When an unsymmetrical conjugated diene such as 1,3-butadiene reacts with a Brønsted acid $\text{H–X}$ (in a synthetic gas-phase or idealized solution free-energy model), protonation at a terminal carbon ($C_1$) generates a resonance-stabilized allylic carbocation intermediate bearing positive charge density at $C_2$ and $C_4$. Subsequent nucleophilic capture at $C_2$ yields the 1,2-adduct, whereas capture at $C_4$ yields the 1,4-adduct. Whether the 1,2- or 1,4-adduct dominates depends on whether the competing two-product manifold operates under **kinetic control** or **thermodynamic control**:

- Under **kinetic control** (low thermal energy $RT$, negligible reverse ionization rate $k_{-1,2}, k_{-1,4} \ll t_{\text{rxn}}^{-1}$), the product ratio equals the forward rate-constant ratio:
  $$\frac{[P_{1,2}]}{[P_{1,4}]} = \frac{k_{1,2}}{k_{1,4}} = \exp\!\left(\frac{\Delta G^\ddagger_{1,4} - \Delta G^\ddagger_{1,2}}{R T}\right) = \exp\!\left(\frac{\Delta\Delta G^\ddagger}{R T}\right).$$
  Because $C_2$ often carries higher electrostatic charge density or experiences tight ion-pair proximity to the departing $\text{X}^-$, $\Delta G^\ddagger_{1,2} < \Delta G^\ddagger_{1,4}$ frequently holds, favoring the 1,2-adduct rapidly.
- Under **thermodynamic control** (higher $RT$ or longer reaction time enabling reversible ionization back to the allylic cation, $k_{-1,2} t_{\text{rxn}} \gg 1$), the equilibrium ratio reflects product standard free energies:
  $$\frac{[P_{1,4}]}{[P_{1,2}]} = K_{\text{eq}} = \exp\!\left(\frac{\Delta G^\circ_{1,2} - \Delta G^\circ_{1,4}}{R T}\right).$$
  Because the 1,4-adduct possesses a more highly substituted internal double bond, it is typically more stable ($\Delta G^\circ_{1,4} < \Delta G^\circ_{1,2}$), dominating once full equilibration is reached. Notice also the time-evolution crossover: the characteristic equilibration timescale $\tau_{\text{eq}} \approx (k_{-1,2} + k_{-1,4})^{-1}$ shrinks exponentially with temperature as $\exp(+\Delta G^\ddagger_{\text{rev}} / RT)$, explaining why shifting temperature by $60\text{–}100\text{ K}$ flips an isolated 1,2-major mixture cleanly into a 1,4-major mixture.

## 4. Quantitative Scaling and Regime Comparison

The table below compares open-chain HMO invariants, Coulson central bond orders, and naive 1D particle-in-a-box optical estimates ($l_0 = 1.40\text{ Å}$) across homologous even polyenes:

| Polyene ($n$ carbons) | $\Delta E_{\text{HOMO–LUMO}} / |\beta|$ | $\text{DE}_{\pi} / |\beta|$ | Terminal $P_{12}$ / Central $P_{n/2,n/2+1}$ | PIB $\Delta E$ ($\text{kJ/mol}$) | PIB $\lambda_{\max}$ ($\text{nm}$) | Regime behavior |
| --- | ---: | ---: | --- | ---: | ---: | --- |
| Ethene ($n = 2$) | $2.0000$ | $0.0000$ | $1.0000$ / — | $617.0$ | $193.9$ | Isolated $\pi$-bond reference |
| 1,3-Butadiene ($n = 4$) | $1.2361$ | $0.4721$ | $0.8944$ / $0.4472$ | $370.2$ | $323.1$ | Partial central double-bond character |
| Hexa-1,3,5-triene ($n = 6$) | $0.8901$ | $0.9879$ | $0.8711$ / $0.7849$ | $264.4$ | $452.4$ | Narrowed gap; $P_{34} < P_{12}$ |
| Octa-1,3,5,7-tetraene ($n = 8$) | $0.6946$ | $1.5175$ | $0.8610$ / $0.4946$ | $205.7$ | $581.6$ | PIB strongly overestimates red shift |
| Deca-1,3,5,7,9-pentaene ($n = 10$) | $0.5693$ | $2.0533$ | $0.8554$ / $0.7523$ | $168.3$ | $710.9$ | Peierls alternation dominates real gap |

## 5. Worked Numerical Example

Consider synthetic linear triene **SynthTriene-1** ($n = 6$ conjugated carbons) with effective $\beta_{\text{eff}} = -260.0\text{ kJ/mol}$ and a competing 1,2- vs. 1,4-addition manifold at $T = 298.15\text{ K}$ ($RT = 2.47896\text{ kJ/mol}$):

1. **Hückel HOMO–LUMO gap:** For $n = 6$, HOMO is $k = 3$ and LUMO is $k = 4$:
   $$\frac{\Delta E}{|\beta|} = 2\left[\cos\!\left(\frac{3\pi}{7}\right) - \cos\!\left(\frac{4\pi}{7}\right)\right] = 4\cos\!\left(\frac{3\pi}{7}\right) = 0.89008.$$
   In energy units, $\Delta E_{\text{HMO}} = 0.89008 \times 260.0 = 231.4\text{ kJ/mol}$.
2. **Coulson $\pi$-bond order check:** For 1,3-butadiene ($n = 4$), $P_{23} = 1/\sqrt{5} = 0.4472$, confirming nearly half a $\pi$-bond across the formal $\text{C}_2\text{–C}_3$ single bond.
3. **UV-Vis wavelength:** A synthetic polyene with experimental transition energy $\Delta E_{\text{obs}} = 450.0\text{ kJ/mol}$ corresponds to:
   $$\lambda_{\max} = \frac{119627}{450.0} = 265.8\text{ nm}.$$
4. **Kinetic vs. thermodynamic selectivity:** If $\Delta G^\ddagger_{1,4} - \Delta G^\ddagger_{1,2} = +4.20\text{ kJ/mol}$ while $\Delta G^\circ_{1,2} - \Delta G^\circ_{1,4} = +5.60\text{ kJ/mol}$ at $298.15\text{ K}$, then under strict kinetic control $[P_{1,2}]/[P_{1,4}] = \exp(4.20 / 2.47896) = 5.443$, whereas at full equilibrium $[P_{1,4}]/[P_{1,2}] = \exp(5.60 / 2.47896) = 9.574$.

## 6. Model Breakdown and Experimental Confounders

Idealized Hückel and two-state selectivity models break down in four predictable regimes:

- **Bond-length alternation and electron correlation:** Uniform-$\beta$ HMO and 1D particle-in-a-box both force $\Delta E \to 0$ as $n \to \infty$, dramatically overestimating $\lambda_{\max}$ once $n \ge 6$ (compare PIB $452\text{ nm}$ against measured hexa-1,3,5-triene $258\text{ nm}$). Real polyenes retain Peierls bond alternation ($|\beta_d| \neq |\beta_s|$) and strong two-electron configuration interaction (splitting the dark $2\,{}^{1}A_g$ and bright $1\,{}^{1}B_u$ excited states).
- **Non-planarity and torsional decoupling:** Steric substituents near internal single bonds twist the dihedral angle $\theta$ away from $0^\circ$ or $180^\circ$, scaling nearest-neighbor resonance by $\beta(\theta) = \beta_0\cos\theta$; at $\theta = 90^\circ$, conjugation vanishes entirely and $\lambda_{\max}$ collapses back toward isolated alkenes.
- **Solvatochromism and vibronic broadening:** Polar solvents differentially stabilize dipolar excited states relative to ground states, shifting $\lambda_{\max}$ independently of chain length, while Franck–Condon vibrational progressions split a single electronic transition into multiple absorption shoulders.
- **Incomplete equilibration and ion-pair memory:** Between strict kinetic and strict thermodynamic limits lies a mixed time-dependent regime where product ratios drift continuously with conversion; additionally, solvent polarity governs whether tight ion-pair proximity accelerates 1,2-capture or dissociates into solvent-separated ions.

## 7. Assumptions and Scope Boundaries

HMO eigenvalues assume zero overlap, uniform $\beta$ (except where Peierls dimerization is explicitly parameterized), and single-determinant orbitals without electron correlation. Kinetic vs. thermodynamic ratios assume strictly first-order irreversible capture or complete chemical equilibrium without side polymerization. All parameters are synthetic teaching models; no experimental reagent preparation, solvent handling, or clinical claims are included.
