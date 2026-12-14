# Aromaticity, Frost Circles, EAS Directing Effects & Hammett $\rho\sigma$ Linear Free-Energy Relationships

**Module:** 4 (`organic-chemistry-2-4`) | **Scope:** Theoretical & synthetic physical-organic modeling (`organic-chemistry-2`, v0.1.0). Link-only comparators: [MIT OCW 5.13](https://ocw.mit.edu/courses/5-13-organic-chemistry-ii-fall-2006/pages/syllabus/) and [MIT OCW 5.43](https://ocw.mit.edu/courses/5-43-advanced-organic-chemistry-spring-2007/pages/syllabus/).

## 1. Hückel Cyclic Eigenvalues & Frost-Circle Construction

For a cyclic, planar, fully conjugated monocyclic polygon of $n$ $sp^2$ atoms, periodic boundary conditions ($\psi_{n+j} = \psi_j$) replace the open-chain Hückel eigenvalues with the **Frost-circle** (inscribed-polygon) formula:

$$E_k = \alpha + 2\beta \cos\!\left(\frac{2\pi k}{n}\right), \qquad k = 0, 1, 2, \dots, n-1.$$

Geometrically, inscribing a regular $n$-gon inside a circle of radius $2|\beta|$ centered at $\alpha$ with one **vertex pointing straight down** ($k = 0$, $E_0 = \alpha + 2\beta$, single non-degenerate lowest MO) yields the exact MO energy diagram by reading off the vertical heights of all $n$ vertices! Every level above $k = 0$ (except $k = n/2$ when $n$ is even, which is a single level at $\alpha - 2\beta$) appears as a **degenerate pair** ($\pm k$).

This degeneracy structure explains Hückel's $4n+2$ vs. $4n$ rule quantitatively:
- **Aromatic ($4n+2$ $\pi$-electrons):** Two electrons fill the non-degenerate $k = 0$ level, and each $4$-electron shell fills a degenerate pair cleanly, producing a closed-shell singlet with high delocalization energy. For benzene ($n = 6, 6\pi$), $E_0 = \alpha + 2\beta$ and $E_{1,5} = \alpha + \beta$, giving $E_{\pi} = 6\alpha + 8\beta$ and delocalization energy $\text{DE}_{\pi} = 2\beta$ ($2|\beta|$ stabilization relative to three isolated double bonds). For cyclopentadienyl anion ($n = 5, 6\pi$), $E_0 = \alpha + 2\beta$ and $E_{1,4} = \alpha + 2\beta\cos(2\pi/5) = \alpha + 0.61803\beta$, giving $E_{\pi} = 6\alpha + 6.4721\beta$ ($\text{DE}_{\pi} = 2.4721|\beta|$!).
- **Antiaromatic ($4n$ $\pi$-electrons):** The final two electrons half-fill a degenerate nonbonding pair at $E = \alpha$ (as in square cyclobutadiene, $n = 4$), yielding an open-shell diradical or undergoing Jahn–Teller distortion / non-planar puckering (cyclooctatetraene, $n = 8$) to become nonaromatic.

## 2. Electrophilic Aromatic Substitution (EAS) & Wheland $\sigma$-Complex Control

In EAS ($\text{Ar–H} + \text{E}^+ \to \text{Ar–E} + \text{H}^+$), rate-determining attack of $\text{E}^+$ breaks aromaticity to form a cyclohexadienyl cation (**Wheland $\sigma$-complex**). By the Hammond postulate, the transition state resembles this high-energy intermediate, so substituent effects on rate and regioselectivity reflect $\sigma$-complex stabilization:

- **$\pi$-Donor / Resonance Activators ($-\text{NR}_2, -\text{OR}, -\text{NHCOR}$):** Lone-pair donation places a fourth closed-octet resonance contributor directly onto the heteroatom for **ortho** and **para** attack, sharply lowering $\Delta G^\ddagger_{o,p}$.
- **Inductive Donors ($-\text{R}$):** Hyperconjugation and $\sigma$-induction stabilize positive charge on the ipso carbon in *ortho/para* $\sigma$-complexes, giving modest activation and *ortho/para* selectivity.
- **Halogens ($-\text{F}, -\text{Cl}, -\text{Br}, -\text{I}$):** Inductively withdrawing ($\sigma_I > 0$, slowing overall rate relative to benzene) yet $\pi$-donating into the *ortho/para* $\sigma$-complex, making halogens **deactivating *ortho/para* directors**.
- **$\pi$-Acceptors / Strong Electron Withdrawers ($-\text{NO}_2, -\text{CN}, -\text{COR}, -\text{SO}_3\text{H}, -\text{NR}_3^+$):** Destabilize all positions, especially *ortho/para* complexes where positive charge sits adjacent to the electron-poor substituent, leaving **meta** as the least-disfavored pathway.

## 3. Quantitative Hammett $\rho\sigma$ Linear Free-Energy Relationships (LFER)

Louis Hammett formalized substituent electronics into a quantitative linear free-energy relationship using the ionization of *meta*- and *para*-substituted benzoic acids in water at $298.15\text{ K}$ as the reference standard ($\rho \equiv 1.00$):

$$\sigma_X \equiv \log_{10}\!\left(\frac{K_a(X\text{-C}_6\text{H}_4\text{CO}_2\text{H})}{K_a(\text{C}_6\text{H}_5\text{CO}_2\text{H})}\right) = \text{p}K_a(\text{H}) - \text{p}K_a(X).$$

Electron-withdrawing substituents stabilize benzoate anion and have $\sigma > 0$ (e.g., $\sigma_p(\text{NO}_2) = +0.78$, $\sigma_m(\text{Cl}) = +0.37$, $\sigma_p(\text{Cl}) = +0.23$), whereas electron-donating substituents destabilize negative charge and have $\sigma < 0$ (e.g., $\sigma_p(\text{OMe}) = -0.27$, $\sigma_p(\text{Me}) = -0.17$, $\sigma_p(\text{NMe}_2) = -0.83$). Note that *meta*-OMe is inductively withdrawing ($\sigma_m(\text{OMe}) = +0.12$) because resonance donation cannot reach the *meta* carboxylate!

For any reaction rate constant $k_X$ or equilibrium constant $K_X$ in a homologous aromatic series:

$$\log_{10}\!\left(\frac{k_X}{k_H}\right) = \rho\,\sigma_X, \qquad \log_{10}\!\left(\frac{K_X}{K_H}\right) = \rho\,\sigma_X.$$

The **reaction constant $\rho$** measures both the sign and magnitude of charge development between reactant and transition state (or product):
- **$\rho > 0$:** Negative charge builds up (or positive charge is lost) in the transition state—accelerated by EWGs (e.g., $\text{S}_\text{N}\text{Ar}$ or ester hydrolysis).
- **$\rho < 0$:** Positive charge builds up (or negative charge is lost) in the transition state—accelerated by EDGs (e.g., EAS or solvolysis of benzylic halides). When direct resonance stabilization of a full positive charge occurs at the *para* position, standard $\sigma_p$ underpredicts acceleration and **Okamoto–Brown $\sigma^+$** constants (e.g., $\sigma_p^+(\text{OMe}) = -0.78$) restore linearity.

## 4. Worked Numerical Example

Evaluate synthetic benzoic acid ionization and EAS-like solvolysis models **SynthLFER-4**:

1. **Frost-Circle $\pi$-Energy:** For the aromatic cyclopentadienyl anion ($n = 5$, $6\pi$), $E_0 = \alpha + 2\beta$ (2e) and $E_{1,4} = \alpha + 2\beta\cos(2\pi/5) = \alpha + 0.61803\beta$ (4e), yielding $E_{\pi} = 6\alpha + [2(2) + 4(0.61803)]\beta = 6\alpha + 6.4721\beta$.
2. **Hammett Equilibrium Prediction:** Benzoic acid has $\text{p}K_a(\text{H}) = 4.20$ at $298.15\text{ K}$ ($\rho = 1.00$). For a synthetic *para*-substituted benzoic acid with $\sigma_p = +0.66$ (cyano-like), $\text{p}K_a(X) = 4.20 - (1.00)(+0.66) = 3.54$.
3. **Hammett Rate Ratio & $\rho$ Extraction:** Suppose an aryl ester alkaline hydrolysis series has $\rho = +2.40$. Replacing $-\text{H}$ ($\sigma = 0$) with $-\text{NO}_2$ ($\sigma_p = +0.78$) changes the rate constant by:
   $$\frac{k_{\text{NO}_2}}{k_H} = 10^{(2.40)(0.78)} = 10^{1.872} = 74.47.$$
   Conversely, if a cationic reaction gives $k_{\text{OMe}}/k_H = 120$ at $\sigma_p^+(\text{OMe}) = -0.78$, then $\rho^+ = \log_{10}(120) / (-0.78) = 2.079 / (-0.78) = -2.666$, confirming strong positive-charge development in the transition state.

## 5. Assumptions and Scope Boundaries

Frost circles ignore $\sigma$-ring strain and $\text{C–C}$ bond-length alternation. Hammett LFERs break down at *ortho* positions (steric and hydrogen-bonding proximity effects) and when the rate-determining step changes across a substituent series (producing concave or V-shaped Hammett plots). All values are synthetic model benchmarks.
