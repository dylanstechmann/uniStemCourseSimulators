# Molecular Orbital Theory: $\mathrm{H}_2^+$, Secular Determinants, and Hückel $\pi$-Systems

**Course:** Physical Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Born–Oppenheimer Separation and LCAO-MO Foundations

Because atomic nuclei are at least $1836$ times heavier than electrons, electrons adjust almost instantaneously to slow nuclear displacements. The **Born–Oppenheimer approximation** separates total molecular motion by clamping nuclei at fixed internuclear coordinates $\mathbf{R}$, solving the electronic Schrödinger equation $\hat{H}_{\text{el}}(\mathbf{R})\psi_{\text{el}}(\mathbf{r}; \mathbf{R}) = E_{\text{el}}(\mathbf{R})\psi_{\text{el}}(\mathbf{r}; \mathbf{R})$, and treating $V(\mathbf{R}) = E_{\text{el}}(\mathbf{R}) + V_{NN}(\mathbf{R})$ as the effective potential energy surface guiding vibration and rotation.

In **Linear Combination of Atomic Orbitals (LCAO-MO)** theory, molecular orbitals are constructed as linear superpositions $\psi = \sum_\mu c_\mu \phi_\mu$ of atom-centered basis functions. Occupying the resulting MOs via Aufbau and Hund's rules determines **bond order** $\text{BO} = \frac{1}{2}(n_{\text{bond}} - n_{\text{antibond}})$ and magnetic spin state (predicting $\text{O}_2$'s triplet diradical ground state with two unpaired $\pi_{2p}^*$ electrons). Across second-row homonuclear diatomics ($\text{Li}_2$ through $\text{N}_2$), narrow $2s$–$2p$ gaps mix $\sigma_{2s}$ and $\sigma_{2p_z}$, pushing $\sigma_{2p}$ *above* $\pi_{2p}$, whereas larger $2s$–$2p$ separation in $\text{O}_2$ and $\text{F}_2$ restores $\sigma_{2p} < \pi_{2p}$.

## 2. Heteronuclear Polarity and Conjugated $\pi$-Delocalization

When two interacting orbitals differ in energy ($H_{AA} \neq H_{BB}$), covalent mixing shrinks as $|H_{AA} - H_{BB}|$ widens, and the lower-energy bonding MO localizes predominantly on the more electronegative center (lower Coulomb integral $\alpha$). For planar conjugated hydrocarbons, **Hückel molecular orbital (HMO) theory** separates orthogonal $\pi$-orbitals ($2p_z$) from the $\sigma$-framework under four controlled approximations: (i) zero overlap between distinct centers ($S_{ij} = \delta_{ij}$), (ii) uniform carbon Coulomb integral $H_{ii} = \alpha$, (iii) uniform nearest-neighbor resonance integral $H_{ij} = \beta < 0$ across bonded pairs, and (iv) $H_{ij} = 0$ for non-adjacent atoms.

## 3. First-Principles Derivation: LCAO-MO Secular Determinant for $\mathrm{H}_2^+$ and Cyclic Hückel Frost-Circle Eigenvalues

### 3.1 Variational Derivation of the $\mathrm{H}_2^+$ Secular Determinant $\det(\mathbf{H} - E\mathbf{S}) = 0$

For the one-electron diatomic ion $\mathrm{H}_2^+$ at internuclear separation $R$, form the real two-basis trial orbital $\psi = c_A \phi_A + c_B \phi_B$ from normalized $1s$ atomic orbitals centered on nuclei $A$ and $B$. Evaluating the Rayleigh–Ritz energy functional $E(c_A, c_B) = \langle \psi | \hat{H} | \psi \rangle / \langle \psi | \psi \rangle$ gives:

$$E(c_A, c_B) = \frac{c_A^2 H_{AA} + 2 c_A c_B H_{AB} + c_B^2 H_{BB}}{c_A^2 + 2 c_A c_B S_{AB} + c_B^2},$$

where $H_{\mu\nu} = \langle \phi_\mu | \hat{H} | \phi_\nu \rangle$ and $S_{AB} = \langle \phi_A | \phi_B \rangle$. Requiring $\frac{\partial E}{\partial c_A} = 0$ and $\frac{\partial E}{\partial c_B} = 0$ yields the linear **secular equations**:

$$(H_{AA} - E)\,c_A + (H_{AB} - E S_{AB})\,c_B = 0, \qquad (H_{AB} - E S_{AB})\,c_A + (H_{BB} - E)\,c_B = 0.$$

Nontrivial coefficients $(c_A, c_B) \neq (0, 0)$ exist if and only if the **secular determinant** vanishes:

$$\det(\mathbf{H} - E\mathbf{S}) = \det\begin{pmatrix} H_{AA} - E & H_{AB} - E S_{AB} \\ H_{AB} - E S_{AB} & H_{BB} - E \end{pmatrix} = 0.$$

For homonuclear $\mathrm{H}_2^+$ ($H_{AA} = H_{BB} = \alpha$, $H_{AB} = \beta$, $S_{AB} = S$), expanding gives $(\alpha - E)^2 = (\beta - E S)^2$, or $\alpha - E = \mp(\beta - E S)$, solving directly for the symmetric bonding ($\sigma_g$, $+$) and antisymmetric antibonding ($\sigma_u^*$, $-$) energies and normalized orbitals:

$$E_\pm = \frac{\alpha \pm \beta}{1 \pm S}, \qquad \psi_\pm = \frac{1}{\sqrt{2(1 \pm S)}}\left(\phi_A \pm \phi_B\right).$$

Comparing stabilization $\Delta E_{\text{stab}} = \alpha - E_+$ against antibonding destabilization $\Delta E_{\text{destab}} = E_- - \alpha$ exposes the decisive physical effect of nonzero overlap $S > 0$:

$$\Delta E_{\text{stab}} = \frac{S\alpha - \beta}{1 + S}, \qquad \Delta E_{\text{destab}} = \frac{S\alpha - \beta}{1 - S} \implies \frac{\Delta E_{\text{destab}}}{\Delta E_{\text{stab}}} = \frac{1 + S}{1 - S} > 1.$$

Because $\beta < S\alpha < 0$ for attractive binding (since $\hat{H} = \hat{H}_A - \frac{1}{r_B} + \frac{1}{R}$ gives $\alpha = E_{1s} + J + \frac{1}{R}$ and $\beta = S E_{1s} + K + \frac{S}{R}$, so $\beta - S\alpha = K - S J < 0$), the antibonding orbital always rises *more* than the bonding orbital falls! Filling both orbitals with four electrons (as in $\mathrm{He}_2$, $\sigma_g^2\sigma_u^{*2}$) therefore produces net Pauli destabilization:

$$\Delta E(\mathrm{He}_2) = 2 E_+ + 2 E_- - 4\alpha = \frac{4 S\,(S\alpha - \beta)}{1 - S^2} > 0,$$

explaining quantitatively why $\mathrm{He}_2$ is unbound while $\mathrm{H}_2^+$ ($1\text{ e}^-$), $\mathrm{H}_2$ ($2\text{ e}^-$), and $\mathrm{He}_2^+$ ($3\text{ e}^-$) form stable bonds. For hydrogen $1s$ orbitals, the analytical overlap integral is $S(R) = e^{-R/a_0}\left(1 + \frac{R}{a_0} + \frac{R^2}{3 a_0^2}\right)$, decaying exponentially with internuclear separation.

### 3.2 Cyclic Polyene Hückel Secular Equations, Frost Circle, and Aromatic Delocalization Energy

Consider a planar cyclic conjugated ring of $N$ equivalent $sp^2$ carbon atoms ($\text{C}_N\text{H}_N$, with periodic index identification $c_{m + N} = c_m$). Under Hückel approximations ($\mathbf{S} = \mathbf{I}$), the secular equation at site $m \in \{0, 1, \dots, N - 1\}$ reads:

$$\beta\,c_{m - 1} + (\alpha - E)\,c_m + \beta\,c_{m + 1} = 0.$$

Because the Hamiltonian is invariant under cyclic ring rotation ($m \mapsto m + 1$), Bloch's discrete translation theorem dictates complex exponential eigenvectors $c_m^{(k)} = \frac{1}{\sqrt{N}}\exp\!\left(i\frac{2\pi k m}{N}\right)$ for $k \in \{0, 1, \dots, N - 1\}$. Substituting this ansatz into the difference equation cancels $c_m^{(k)}$ identically:

$$\left[\alpha - E_k + \beta\left(e^{-i 2\pi k / N} + e^{+i 2\pi k / N}\right)\right] c_m^{(k)} = 0 \implies E_k = \alpha + 2\beta\cos\!\left(\frac{2\pi k}{N}\right).$$

This exact analytical spectrum yields the geometric **Frost–Musulin circle**: inscribing a regular $N$-gon vertex-down inside a circle of radius $2|\beta|$ centered at energy $\alpha$ places every vertex at the exact orbital energy $E_k$:
- $k = 0$ is always a single nondegenerate bottom bonding level at $E_0 = \alpha + 2\beta$.
- Levels $k$ and $N - k$ ($1 \le k < N/2$) satisfy $\cos\!\left(\frac{2\pi(N-k)}{N}\right) = \cos\!\left(\frac{2\pi k}{N}\right)$, forming **doubly degenerate** $\pi$-pairs.
- For even $N$, $k = N/2$ forms a single nondegenerate top antibonding level at $\alpha - 2\beta$.

Filling the unique $k = 0$ orbital ($2\text{ e}^-$) plus $n$ complete doubly degenerate pairs ($4n\text{ e}^-$) produces a closed-shell diamagnetic configuration with **$4n + 2$ $\pi$-electrons** (**Hückel's aromaticity rule**), maximizing stabilization. By contrast, **$4n$ $\pi$-electrons** half-fill a degenerate HOMO pair (diradical antiaromaticity), inviting geometric Jahn–Teller bond alternation. Defining **$\pi$-delocalization energy** $E_{\text{deloc}} = E_{\pi,\text{localized}} - E_{\pi,\text{ring}}$ relative to $N_{\text{e}}/2$ isolated ethylene bonds ($E_{\text{eth}} = 2\alpha + 2\beta$ per pair) quantifies aromatic stabilization directly:
- **Cyclobutadiene ($N = 4$, $4\text{ e}^-$):** $E_\pi = 2(\alpha + 2\beta) + 2(\alpha) = 4\alpha + 4\beta \implies E_{\text{deloc}} = 0$ (antiaromatic).
- **Benzene ($N = 6$, $6\text{ e}^-$):** $E_\pi = 2(\alpha + 2\beta) + 4(\alpha + \beta) = 6\alpha + 8\beta \implies E_{\text{deloc}} = 2|\beta|$.
- **Tropylium cation ($N = 7$, $6\text{ e}^-$):** $E_\pi = 2(\alpha + 2\beta) + 4\left(\alpha + 2\beta\cos\frac{2\pi}{7}\right) = 6\alpha + 8.9879\beta \implies E_{\text{deloc}} = 2.9879|\beta|$.

For linear $N$-carbon polyenes (open boundary conditions $c_0 = c_{N+1} = 0$), standing-wave eigenvectors $c_m^{(k)} = \sqrt{\frac{2}{N+1}}\sin\!\left(\frac{\pi k m}{N+1}\right)$ give $E_k = \alpha + 2\beta\cos\!\left(\frac{\pi k}{N+1}\right)$ ($k = 1, \dots, N$), recovering ethylene ($\alpha \pm \beta$), allyl ($\alpha \pm \sqrt{2}\beta, \alpha$), and 1,3-butadiene ($\alpha \pm 1.6180\beta, \alpha \pm 0.6180\beta$, $E_{\text{deloc}} = (2\sqrt{5} - 4)|\beta| = 0.4721|\beta|$).

## 4. Quantitative Scaling and Regime Comparison

| Conjugated / diatomic system | Topology & $\pi$-count | Occupied Hückel levels (in units of $\beta$ from $\alpha$) | Total $E_\pi$ | $E_{\text{deloc}} / |\beta|$ | Electronic character |
| --- | --- | --- | --- | --- | --- |
| Ethylene ($N = 2$) | Linear, $2\text{ e}^-$ | $+1.000$ (doubly occ.) | $2\alpha + 2.000\beta$ | $0$ (reference) | Localized $\pi$-bond |
| Cyclopropenyl cation ($N = 3$) | Cyclic, $2\text{ e}^-$ ($4n+2$) | $+2.000$ (doubly occ.) | $2\alpha + 4.000\beta$ | $+2.000$ | Strongly aromatic closed shell |
| Cyclobutadiene ($N = 4$) | Cyclic, $4\text{ e}^-$ ($4n$) | $+2.000$ ($2\text{ e}^-$); $0, 0$ ($2\text{ e}^-$) | $4\alpha + 4.000\beta$ | $0.000$ | Antiaromatic; rectangular Jahn–Teller distortion |
| 1,3-Butadiene ($N = 4$) | Linear, $4\text{ e}^-$ | $+1.618$, $+0.618$ (each $2\text{ e}^-$) | $4\alpha + 4.472\beta$ | $+0.472$ | Moderate linear conjugation |
| Benzene ($N = 6$) | Cyclic, $6\text{ e}^-$ ($4n+2$) | $+2.000$; $+1.000, +1.000$ | $6\alpha + 8.000\beta$ | $+2.000$ | Archetypal aromatic ($D_{6h}$) |
| Tropylium cation ($N = 7$) | Cyclic, $6\text{ e}^-$ ($4n+2$) | $+2.000$; $+1.247, +1.247$ | $6\alpha + 8.988\beta$ | $+2.988$ | Enhanced aromatic $\pi$-delocalization |

## 5. Worked Example: Asymmetric Secular Determinant and Butadiene Delocalization

Consider a synthetic heteronuclear $2$-orbital $\pi$-system with $\alpha_A = -7.00\text{ eV}$, $\alpha_B = -9.00\text{ eV}$, $\beta = -2.40\text{ eV}$, and $S = 0$:

1. **Secular roots:** $(E - \alpha_A)(E - \alpha_B) - \beta^2 = 0$ gives:
   $$E_\pm = \frac{\alpha_A + \alpha_B}{2} \mp \sqrt{\left(\frac{\alpha_A - \alpha_B}{2}\right)^2 + \beta^2} = -8.00 \mp \sqrt{1.00^2 + (-2.40)^2} = -8.00 \mp 2.600 = -10.60\text{ eV},\; -5.40\text{ eV}.$$
2. **Butadiene $\pi$-delocalization energy:** With $\beta = -75.0\text{ kJ/mol}$, $E_{\text{deloc}} = (2\sqrt{5} - 4)|\beta| = 0.472136 \times 75.0 = 35.41\text{ kJ/mol}$.

## 6. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Experimental Confounders

1. **Empirical $\beta$ non-transferability:** Because Hückel omits electron–electron repulsion and overlap $S$, fitting $\beta$ to thermochemical hydrogenation enthalpies gives $|\beta| \approx 75\text{–}85\text{ kJ/mol}$, whereas fitting UV–vis HOMO–LUMO $\pi \to \pi^*$ optical transitions yields $|\beta| \approx 230\text{–}280\text{ kJ/mol}$—a factor-of-three discrepancy reflecting omitted exchange/correlation integrals.
2. **Breakdown of planarity and equal-bond assumptions in large annulenes:** Ring strain and steric H–H clashes twist [10]-annulene out of planarity, suppressing $\pi$-overlap; very large $(4n+2)$ annulenes ($N \gtrsim 22$) undergo spontaneous Peierls bond-length alternation because $\sigma$-bond compression outweighs dwindling $\pi$-delocalization gain.
3. **Minimal-basis LCAO dissociation error:** Restricted single-determinant LCAO-MO forces $50\%$ ionic character ($\text{H}^+\text{H}^-$) into $\mathrm{H}_2$ even as $R \to \infty$, predicting the wrong dissociation limit unless configuration interaction (mixing $\sigma_g^2$ and $\sigma_u^{*2}$) or unrestricted orbitals are introduced.
4. **Conical intersections and Born–Oppenheimer failure:** Near avoided crossings or photochemical conical intersections where electronic surfaces meet ($\Delta E_{\text{el}} \to 0$), nonadiabatic derivative couplings $\langle \psi_i | \nabla_{\mathbf{R}} \psi_j \rangle$ diverge, invalidating single-surface nuclear dynamics.

### 6.2 Scope Boundaries

All secular parameters, orbital energies, and conjugated rings above are synthetic instructional models with no chemical synthesis recipes, materials-manufacturing specifications, or pharmacological structure–activity claims.
