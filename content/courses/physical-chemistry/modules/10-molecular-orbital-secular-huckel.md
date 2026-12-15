# Molecular Orbital Theory: $H_2^+$, Secular Determinants, and Huckel $\pi$-Systems

**Course:** Physical Chemistry (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, clinical, or regulatory claims.

## 1. Born–Oppenheimer Approximation and LCAO-MO for $H_2^+$

Because nuclei are thousands of times heavier than electrons, the **Born–Oppenheimer approximation** freezes internuclear distance $R$ while solving the electronic Schrödinger equation, defining a potential energy surface $V(R)$. Expanding a molecular orbital as a linear combination of atomic orbitals (LCAO-MO), $\psi = c_A \phi_A + c_B \phi_B$, and applying the variational principle yields the $2 \times 2$ **secular equations** and secular determinant:

$$\det\begin{pmatrix} H_{AA} - E & H_{AB} - E S_{AB} \\ H_{AB} - E S_{AB} & H_{BB} - E \end{pmatrix} = 0,$$

where $\alpha = H_{AA} = H_{BB}$ is the Coulomb integral, $\beta = H_{AB}$ is the resonance (exchange) integral, and $S = S_{AB} = \langle \phi_A | \phi_B \rangle$ is the overlap integral. For symmetric homonuclear $H_2^+$, solving gives bonding ($+$) and antibonding ($-$) energies:

$$E_\pm = \frac{\alpha \pm \beta}{1 \pm S}.$$

Because $\beta < 0$ and $S > 0$, $E_+ < \alpha$ stabilizes the molecule, whereas the antibonding orbital is destabilized *more* than the bonding orbital is stabilized ($|E_- - \alpha| > |\alpha - E_+|$) whenever $S > 0$. This overlap asymmetry explains why $\text{He}_2$ ($\sigma_g^2 \sigma_u^{*2}$) is net repulsive!

## 2. Homonuclear Diatomic Configurations and Heteronuclear Polarity

Filling molecular orbitals according to Aufbau and Hund's rules determines **bond order** $\text{BO} = \frac{1}{2}(n_{\text{bond}} - n_{\text{antibond}})$ and paramagnetism (unpaired spins, such as $\text{O}_2$ with two degenerate $\pi_{2p}^*$ electrons). For second-row diatomics $\text{B}_2, \text{C}_2, \text{N}_2$, small $2s$–$2p$ separation mixes $\sigma_{2s}$ and $\sigma_{2p_z}$, pushing $\sigma_{2p}$ *above* $\pi_{2p}$; in $\text{O}_2$ and $\text{F}_2$, larger $2s$–$2p$ gaps restore $\sigma_{2p} < \pi_{2p}$. In heteronuclear diatomics ($H_{AA} \neq H_{BB}$), the bonding orbital concentrates amplitude on the more electronegative atom (lower $\alpha$).

## 3. Huckel Molecular Orbital Theory for Conjugated $\pi$-Systems

For planar conjugated hydrocarbons, **Huckel MO theory** applies four simplifying approximations: (i) all $p_z$ overlap integrals vanish ($S_{ij} = \delta_{ij}$), (ii) all carbon Coulomb integrals equal $\alpha$, (iii) nearest-neighbor bonded $\beta_{ij} = \beta < 0$, and (iv) non-nearest neighbors have $\beta_{ij} = 0$. Defining $x = (\alpha - E)/\beta$, the secular determinant becomes a sparse adjacency polynomial:

- **Ethylene ($N=2$):** $x^2 - 1 = 0 \implies E = \alpha \pm \beta$.
- **Allyl ($N=3$, linear):** $E = \alpha + \sqrt{2}\beta,\; \alpha,\; \alpha - \sqrt{2}\beta$.
- **1,3-Butadiene ($N=4$, linear):** $E = \alpha \pm 1.6180\beta,\; \alpha \pm 0.6180\beta$, giving total $\pi$-energy $4\alpha + 4.4721\beta$ and **delocalization energy** $E_{\text{deloc}} = 0.4721|\beta|$ relative to two isolated ethylenes ($4\alpha + 4\beta$).
- **Benzene ($N=6$, cyclic):** $E = \alpha + 2\beta,\; \alpha + \beta\text{ (doubly deg.)},\; \alpha - \beta\text{ (doubly deg.)},\; \alpha - 2\beta$, giving $E_{\pi} = 6\alpha + 8\beta$ and $E_{\text{deloc}} = 2|\beta|$.

## 4. Worked Example: Asymmetric Secular Determinant and Butadiene Bond Order

Consider a synthetic heteronuclear $2$-orbital $\pi$-system with $\alpha_A = -7.00\text{ eV}$, $\alpha_B = -9.00\text{ eV}$, $\beta = -2.40\text{ eV}$, and $S = 0$:

1. **Secular roots:** $(E - \alpha_A)(E - \alpha_B) - \beta^2 = 0$ gives:
   $$E_\pm = \frac{\alpha_A + \alpha_B}{2} \mp \sqrt{\left(\frac{\alpha_A - \alpha_B}{2}\right)^2 + \beta^2} = -8.00 \mp \sqrt{1.00^2 + (-2.40)^2} = -8.00 \mp 2.600 = -10.60\text{ eV},\; -5.40\text{ eV}.$$
2. **Butadiene $\pi$-delocalization energy:** With $\beta = -75.0\text{ kJ/mol}$, $E_{\text{deloc}} = (2\sqrt{5} - 4)|\beta| = 0.472136 \times 75.0 = 35.41\text{ kJ/mol}$.

## 5. Model Assumptions and Scope Boundaries

Huckel theory omits $\sigma$–$\pi$ coupling, explicit electron–electron repulsion, and bond-alternating $\beta$ variation; quantitative thermochemistry or excited-state splittings require ab initio multireference or TD-DFT methods. No synthetic chemistry procedures or pharmacological structure–activity claims are included.
