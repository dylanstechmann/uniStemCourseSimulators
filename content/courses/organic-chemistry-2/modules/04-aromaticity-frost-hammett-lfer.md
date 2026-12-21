# Aromaticity, Frost Circles, EAS Directing Effects & Hammett $\rho\sigma$ Linear Free-Energy Relationships

**Module:** 4 (`organic-chemistry-2-4`) | **Scope:** Theoretical & synthetic physical-organic modeling (`organic-chemistry-2`, v0.2.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [MIT OCW 5.43](https://ocw.mit.edu/courses/5-43-advanced-organic-chemistry-spring-2007/pages/syllabus/).

## 1. Hückel Cyclic Eigenvalues & Frost-Circle Construction

For a cyclic, planar, fully conjugated monocyclic polygon of $n$ $sp^2$ atoms, periodic boundary conditions ($\psi_{n+j} = \psi_j$) replace the open-chain Hückel eigenvalues with the **Frost-circle** (inscribed-polygon) formula:

$$E_k = \alpha + 2\beta \cos\!\left(\frac{2\pi k}{n}\right), \qquad k = 0, 1, 2, \dots, n-1.$$

Geometrically, inscribing a regular $n$-gon inside a circle of radius $2|\beta|$ centered at $\alpha$ with one **vertex pointing straight down** ($k = 0$, $E_0 = \alpha + 2\beta$, single non-degenerate lowest MO) yields the exact MO energy diagram by reading off the vertical heights of all $n$ vertices. Every level above $k = 0$ (except $k = n/2$ when $n$ is even, which is a single level at $\alpha - 2\beta$) appears as a **degenerate pair** ($\pm k$).

This degeneracy structure explains Hückel's $4n+2$ vs. $4n$ rule quantitatively:
- **Aromatic ($4n+2$ $\pi$-electrons):** Two electrons fill the non-degenerate $k = 0$ level, and each $4$-electron shell fills a degenerate pair cleanly, producing a closed-shell singlet with high delocalization energy. For benzene ($n = 6, 6\pi$), $E_0 = \alpha + 2\beta$ and $E_{1,5} = \alpha + \beta$, giving $E_{\pi} = 6\alpha + 8\beta$ and delocalization energy $\text{DE}_{\pi} = 2\beta$ ($2|\beta|$ stabilization relative to three isolated double bonds). For cyclopentadienyl anion ($n = 5, 6\pi$), $E_0 = \alpha + 2\beta$ and $E_{1,4} = \alpha + 2\beta\cos(2\pi/5) = \alpha + 0.61803\beta$, giving $E_{\pi} = 6\alpha + 6.4721\beta$ ($\text{DE}_{\pi} = 2.4721|\beta|$).
- **Antiaromatic ($4n$ $\pi$-electrons):** The final two electrons half-fill a degenerate nonbonding pair at $E = \alpha$ (as in square cyclobutadiene, $n = 4$), yielding an open-shell diradical or undergoing Jahn–Teller distortion / non-planar puckering (cyclooctatetraene, $n = 8$) to become nonaromatic.

## 2. First-Principles Derivation: Bloch Cyclic Eigenvalues, Hammett LFER & Mechanistic Curvature

### 2.1 Discrete Translational Symmetry (Bloch's Theorem) for Monocyclic Annulenes

Consider a regular cyclic polyene of $n$ identical carbons labeled $j = 0, 1, \dots, n-1$ modulo $n$. The Hückel Hamiltonian commutes with the cyclic shift operator $\hat{T}$ ($\hat{T}\phi_j = \phi_{j+1 \bmod n}$), which obeys $\hat{T}^n = \hat{I}$. Consequently, the simultaneous eigenstates of $\hat{H}$ and $\hat{T}$ must carry $n$-th roots of unity as eigenvalues of $\hat{T}$:

$$c_{jk} = \frac{1}{\sqrt{n}}\exp\!\left(\frac{2\pi i j k}{n}\right), \qquad k = 0, 1, \dots, n-1.$$

Substituting $c_{jk}$ into the site secular equation $(\alpha - E_k)c_{jk} + \beta(c_{j-1,k} + c_{j+1,k}) = 0$ and dividing by $c_{jk}$ immediately yields the Frost-circle spectrum without evaluating a determinant:

$$E_k = \alpha + \beta\left(e^{-2\pi i k/n} + e^{+2\pi i k/n}\right) = \alpha + 2\beta\cos\!\left(\frac{2\pi k}{n}\right).$$

Because $\cos(2\pi(n-k)/n) = \cos(2\pi k/n)$, the complex conjugate pair $(k, n-k)$ is strictly degenerate for every $0 < k < n/2$; taking real linear combinations $\cos(2\pi j k/n)$ and $\sin(2\pi j k/n)$ yields the familiar real standing-wave $\pi$-MOs of benzene and related annulenes. Summing $E_k$ over occupied levels for the tropylium cation ($n = 7, 6\pi$) gives $E_{\pi} = 2(\alpha + 2\beta) + 4(\alpha + 2\beta\cos(2\pi/7)) = 6\alpha + 8.9879\beta$, an extraordinary $\text{DE}_{\pi} = 2.9879|\beta|$ stabilization relative to three localized double bonds ($6\alpha + 6\beta$).

### 2.2 Thermodynamic Derivation of Hammett $\rho\sigma$ and Yukawa–Tsuno Extensions

Under Eyring transition-state theory, the rate ratio between a *meta*- or *para*-substituted aromatic substrate ($X$) and the unsubstituted parent ($H$) maps onto the difference in substituent-induced activation free energies:

$$\log_{10}\!\left(\frac{k_X}{k_H}\right) = -\frac{\Delta G^\ddagger_X - \Delta G^\ddagger_H}{2.302585\, R T} = -\frac{\Delta\Delta G^\ddagger_X}{2.302585\, R T}.$$

Hammett's **extrathermodynamic linear free-energy postulate** states that for remote *meta* and *para* substituents free of steric contact, the electronic perturbation $\Delta\Delta G^\ddagger_X$ is proportional to the corresponding standard ionization free-energy perturbation $\Delta\Delta G^\circ_{\text{ion},X}$ of benzoic acids in water at $298.15\text{ K}$:

$$\Delta\Delta G^\ddagger_X = \rho\,\Delta\Delta G^\circ_{\text{ion},X} \implies \log_{10}\!\left(\frac{k_X}{k_H}\right) = \rho\,\sigma_X, \qquad \sigma_X \equiv \log_{10}\!\left(\frac{K_a(X)}{K_a(H)}\right) = \text{p}K_a(H) - \text{p}K_a(X).$$

When a developing carbocation (or carbanion) in the transition state conjugates **directly** through the $\pi$-system with a *para*-donor (or *para*-acceptor), standard $\sigma_p$ underestimates the resonance interaction because benzoic acid's $-\text{CO}_2^-$ group is insulated from direct conjugation with the ring. Brown defined $\sigma^+$ using $t$-cumyl chloride solvolysis ($\text{ArCMe}_2\text{Cl} \to \text{ArC}^+\text{Me}_2 + \text{Cl}^-$) as a full through-resonance scale, and Yukawa and Tsuno interpolated continuously between zero direct resonance ($r = 0$) and full cumyl-like resonance ($r = 1$):

$$\log_{10}\!\left(\frac{k_X}{k_H}\right) = \rho\left[\sigma_p + r\left(\sigma_p^+ - \sigma_p\right)\right].$$

### 2.3 Exact Steady-State Proof of Concave-Down vs. Concave-Up Hammett Curvature

Non-linear Hammett plots are powerful mechanistic diagnostics rather than experimental noise. Consider two contrasting kinetic architectures:

1. **Sequential two-step mechanism (change in rate-determining step):** For $\text{A} \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} \text{I} \xrightarrow{k_2} \text{P}$, the steady-state effective rate constant is:
   $$k_{\text{obs}} = \frac{k_1 k_2}{k_{-1} + k_2} = \frac{k_1}{1 + k_{-1}/k_2}.$$
   Taking the logarithm gives $\log_{10} k_{\text{obs}} = \log_{10} k_1 - \log_{10}(1 + k_{-1}/k_2)$. Because $k_{\text{obs}} \le \min(k_1, K_1 k_2)$, the observed rate always tracks the **slower** of the two sequential steps, forcing the Hammett curve to bend **concave downward** (opening downward, like an inverted V or arch) across the substituent where $k_{-1} = k_2$.
2. **Parallel competing pathways (change in mechanism):** For two independent routes $\text{A} \xrightarrow{k_A} \text{P}$ and $\text{A} \xrightarrow{k_B} \text{P}$ with opposite $\rho$ signs (e.g., $\rho_A < 0$ for $\text{S}_\text{N}1$ and $\rho_B > 0$ for $\text{S}_\text{N}2$), the observed rate constant is the sum:
   $$k_{\text{obs}} = k_A + k_B = k_{A,H} 10^{\rho_A \sigma} + k_{B,H} 10^{\rho_B \sigma}.$$
   Because $k_{\text{obs}} \ge \max(k_A, k_B)$, the observed rate always follows the **faster** parallel pathway, forcing the Hammett curve to bend **concave upward** (V-shaped or U-shaped).

## 3. Electrophilic Aromatic Substitution (EAS) & Wheland $\sigma$-Complex Control

In EAS ($\text{Ar–H} + \text{E}^+ \to \text{Ar–E} + \text{H}^+$), rate-determining attack of $\text{E}^+$ breaks aromaticity to form a cyclohexadienyl cation (**Wheland $\sigma$-complex**). By the Hammond postulate, the transition state resembles this high-energy intermediate, so substituent effects on rate and regioselectivity reflect $\sigma$-complex stabilization:

- **$\pi$-Donor / Resonance Activators ($-\text{NR}_2, -\text{OR}, -\text{NHCOR}$):** Lone-pair donation places a fourth closed-octet resonance contributor directly onto the heteroatom for **ortho** and **para** attack, sharply lowering $\Delta G^\ddagger_{o,p}$.
- **Inductive Donors ($-\text{R}$):** Hyperconjugation and $\sigma$-induction stabilize positive charge on the ipso carbon in *ortho/para* $\sigma$-complexes, giving modest activation and *ortho/para* selectivity.
- **Halogens ($-\text{F}, -\text{Cl}, -\text{Br}, -\text{I}$):** Inductively withdrawing ($\sigma_I > 0$, slowing overall rate relative to benzene) yet $\pi$-donating into the *ortho/para* $\sigma$-complex, making halogens **deactivating *ortho/para* directors**.
- **$\pi$-Acceptors / Strong Electron Withdrawers ($-\text{NO}_2, -\text{CN}, -\text{COR}, -\text{SO}_3\text{H}, -\text{NR}_3^+$):** Destabilize all positions, especially *ortho/para* complexes where positive charge sits adjacent to the electron-poor substituent, leaving **meta** as the least-disfavored pathway.

Representative Hammett parameters confirm these trends numerically: $\sigma_p(\text{NO}_2) = +0.78$, $\sigma_m(\text{Cl}) = +0.37$, $\sigma_p(\text{Cl}) = +0.23$, $\sigma_m(\text{OMe}) = +0.12$ (inductively withdrawing when resonance cannot reach the *meta* site), $\sigma_p(\text{Me}) = -0.17$, $\sigma_p(\text{OMe}) = -0.27$ ($\sigma_p^+(\text{OMe}) = -0.78$), and $\sigma_p(\text{NMe}_2) = -0.83$. Reaction constant $\rho > 0$ diagnoses negative charge buildup in the transition state (e.g., $\text{S}_\text{N}\text{Ar}$, ester hydrolysis), whereas $\rho < 0$ diagnoses positive charge buildup (e.g., EAS, benzylic solvolysis).

## 4. Quantitative Scaling and Regime Comparison

The table below compares Frost-circle cyclic stability across $n = 3\text{–}8$ rings and Yukawa–Tsuno resonance interpolation for a cationic series ($\rho = -3.20$, $p\text{-OMe}$ with $\sigma_p = -0.27, \sigma_p^+ = -0.78$):

| System / LFER regime | Ring / resonance parameter | Closed-shell / $\sigma_{\text{eff}}$ value | Delocalization $\text{DE}_{\pi}/|\beta|$ or $k_X/k_H$ | Physical classification |
| --- | --- | ---: | ---: | --- |
| Cyclopropenyl cation ($\text{C}_3\text{H}_3^+, 2\pi$) | $n = 3$, $k = 0$ doubly filled | $E_{\pi} = 2\alpha + 4.000\beta$ | $2.0000$ | Aromatic ($4n+2, n=0$) |
| Square cyclobutadiene ($\text{C}_4\text{H}_4, 4\pi$) | $n = 4$, half-filled $E = \alpha$ | $E_{\pi} = 4\alpha + 4.000\beta$ | $0.0000$ | Antiaromatic ($4n$, Jahn–Teller distorts) |
| Cyclopentadienyl anion ($\text{C}_5\text{H}_5^-, 6\pi$) | $n = 5$, $E_{1,4} = \alpha + 0.618\beta$ | $E_{\pi} = 6\alpha + 6.472\beta$ | $2.4721$ | Aromatic ($4n+2, n=1$) |
| Benzene ($\text{C}_6\text{H}_6, 6\pi$) | $n = 6$, $E_{1,5} = \alpha + \beta$ | $E_{\pi} = 6\alpha + 8.000\beta$ | $2.0000$ | Aromatic archetype |
| Tropylium cation ($\text{C}_7\text{H}_7^+, 6\pi$) | $n = 7$, $E_{1,6} = \alpha + 1.247\beta$ | $E_{\pi} = 6\alpha + 8.988\beta$ | $2.9879$ | Aromatic ($4n+2, n=1$) |
| Yukawa–Tsuno ($r = 0.00$, pure $\sigma_p$) | $\rho = -3.20$, $p\text{-OMe}$ | $\sigma_{\text{eff}} = -0.2700$ | $k_X/k_H = 7.31$ | No direct resonance with TS cation |
| Yukawa–Tsuno ($r = 0.65$, partial) | $\rho = -3.20$, $p\text{-OMe}$ | $\sigma_{\text{eff}} = -0.6015$ | $k_X/k_H = 84.10$ | Partial benzylic resonance |
| Yukawa–Tsuno ($r = 1.00$, pure $\sigma_p^+$) | $\rho = -3.20$, $p\text{-OMe}$ | $\sigma_{\text{eff}} = -0.7800$ | $k_X/k_H = 313.3$ | Full cumyl-like direct resonance |

## 5. Worked Numerical Example

Evaluate synthetic benzoic acid ionization and EAS-like solvolysis models **SynthLFER-4**:

1. **Frost-Circle $\pi$-Energy:** For the aromatic cyclopentadienyl anion ($n = 5$, $6\pi$), $E_0 = \alpha + 2\beta$ (2e) and $E_{1,4} = \alpha + 2\beta\cos(2\pi/5) = \alpha + 0.61803\beta$ (4e), yielding $E_{\pi} = 6\alpha + [2(2) + 4(0.61803)]\beta = 6\alpha + 6.4721\beta$.
2. **Hammett Equilibrium Prediction:** Benzoic acid has $\text{p}K_a(\text{H}) = 4.20$ at $298.15\text{ K}$ ($\rho = 1.00$). For a synthetic *para*-substituted benzoic acid with $\sigma_p = +0.66$ (cyano-like), $\text{p}K_a(X) = 4.20 - (1.00)(+0.66) = 3.54$.
3. **Hammett Rate Ratio & $\rho$ Extraction:** Suppose an aryl ester alkaline hydrolysis series has $\rho = +2.40$. Replacing $-\text{H}$ ($\sigma = 0$) with $-\text{NO}_2$ ($\sigma_p = +0.78$) changes the rate constant by:
   $$\frac{k_{\text{NO}_2}}{k_H} = 10^{(2.40)(0.78)} = 10^{1.872} = 74.47.$$
   Conversely, if a cationic reaction gives $k_{\text{OMe}}/k_H = 120$ at $\sigma_p^+(\text{OMe}) = -0.78$, then $\rho^+ = \log_{10}(120) / (-0.78) = 2.079 / (-0.78) = -2.666$, confirming strong positive-charge development in the transition state.

## 6. Model Breakdown and Experimental Confounders

Frost-circle and single-parameter Hammett models encounter four principal confounders:

- **$\sigma$-Frame strain and non-planarity:** Frost circles compute only $\pi$-electron delocalization and ignore $\sigma$-framework distortion. Consequently, $[10]$-annulene satisfies $4n+2$ ($10\pi$) yet fails to be aromatic because internal $\text{H}\cdots\text{H}$ repulsion forces the ring non-planar, breaking continuous $p_z$ overlap. Conversely, cyclooctatetraene ($8\pi$) escapes antiaromaticity by adopting a non-planar tub conformation.
- ***Ortho* proximity and steric effects:** Single-parameter Hammett $\sigma$ values apply strictly to *meta* and *para* substituents. *Ortho* groups introduce steric hindrance to solvation, intramolecular hydrogen bonding, and torsional twisting of the reactive functional group out of conjugation, requiring multi-parameter Taft ($\sigma^*, E_s$) or Swain–Lupton separations.
- **Diffusion-controlled selectivity ceiling in EAS:** With hyper-reactive electrophiles (such as $\text{NO}_2^+$ reacting with anisole or activated arenes), encounter-complex formation approaches the solvent diffusion limit ($k_{\text{diff}} \sim 10^{9}\text{–}10^{10}\text{ M}^{-1}\text{s}^{-1}$). Substrate selectivity ($k_X / k_H$) flattens toward $1$ even while intramolecular positional (*ortho/para*) selectivity remains steep, invalidating naive single-step Hammett $\rho$ extraction.
- **Solvent and temperature dependence of $\rho$:** Because $\rho \propto 1/(\varepsilon T)$ scales inversely with solvent dielectric constant $\varepsilon$ and temperature $T$ (electrostatic screening weakens through-space field transmission), $\rho$ values measured in low-polarity aprotic media routinely exceed aqueous values for the same mechanism.

## 7. Assumptions and Scope Boundaries

Frost circles ignore $\sigma$-ring strain and $\text{C–C}$ bond-length alternation. Hammett LFERs assume constant mechanism, constant solvent dielectric screening, and absence of *ortho* steric distortion across the substituent series. All values are synthetic model benchmarks without wet-lab nitration/halogenation recipes or clinical claims.
