# Polymers, ceramics, composites and orientation bounds

**Status:** Original reading in partial Materials Science 0.3.0; unreviewed and formative-only. All chain populations, ceramic porosity models, constituent moduli and material names are synthetic fictional examples. They are not supplier data, design allowables, processing protocols or material approvals.

## 1. Polymer chain-length distributions, crystallinity, and thermal transitions

Synthetic polymerization produces a statistical distribution of chain lengths rather than a single molecular weight. Describing a discrete population of $N_i$ chains having molar mass $M_i$ requires at least two distribution moments—the **number-average** $M_n$ and **weight-average** $M_w$ molar masses—and their ratio, the **polydispersity index (PDI or dispersity $\text{Đ}$)**:

$$M_n = \frac{\sum_i N_i M_i}{\sum_i N_i}, \qquad M_w = \frac{\sum_i N_i M_i^2}{\sum_i N_i M_i}, \qquad \text{PDI} = \frac{M_w}{M_n}$$

Notice the exact statistical proof that $\text{PDI} \ge 1$. Defining the number-weighted variance $\sigma_M^2 = \langle M^2 \rangle - \langle M \rangle^2 = \frac{\sum N_i M_i^2}{\sum N_i} - M_n^2$ and dividing by $M_n^2$ yields:

$$\text{PDI} = \frac{M_w}{M_n} = \frac{\langle M^2 \rangle}{M_n^2} = 1 + \left(\frac{\sigma_M}{M_n}\right)^2 \ge 1$$

Equality ($\text{PDI} = 1$) holds strictly for a monodisperse population ($\sigma_M = 0$); any breadth weights heavy chains more strongly in $M_w$ than in $M_n$. For a fictional sample containing $10$ chains at $20\text{ kg/mol}$, $20$ chains at $40\text{ kg/mol}$, and $10$ chains at $80\text{ kg/mol}$ ($\sum N_i = 40$):
- First moment: $\sum N_i M_i = 10(20) + 20(40) + 10(80) = 1800\text{ kg/mol}$, so $M_n = 1800 / 40 = \mathbf{45.0\text{ kg/mol}}$.
- Second moment: $\sum N_i M_i^2 = 10(400) + 20(1600) + 10(6400) = 100{,}000$, so $M_w = 100{,}000 / 1800 = \mathbf{55.5556\dots\text{ kg/mol}}$.
- Dispersity: $\text{PDI} = 55.5556\dots / 45.0 = \mathbf{1.234568\dots}$ (dimensionless).

In ideal stoichiometric step-growth polymerization at fractional conversion $p$, Carothers' equation gives number-average degree of polymerization $\bar{X}_n = 1/(1 - p)$ and $\text{PDI} = 1 + p \to 2$ as $p \to 1$, illustrating why high chain length demands extreme conversion purity.

Thermal transitions distinguish amorphous from crystalline structure. The **glass transition temperature** $T_g$ marks the kinetic onset of cooperative segmental motion in amorphous domains (accompanied by a step change in heat capacity and a $10^2\text{–}10^3$-fold modulus drop), whereas the **melting temperature** $T_m$ marks a first-order thermodynamic loss of long-range chain-folded crystalline order. Semicrystalline polymers exhibit both $T_g$ and $T_m$, whereas fully amorphous polymers exhibit only $T_g$. Under a two-phase additive-volume model with amorphous density $\rho_a$, crystal density $\rho_c$, and measured bulk density $\rho$, mass-fraction crystallinity $w_c$ follows from $1/\rho = w_c/\rho_c + (1 - w_c)/\rho_a$:

$$w_c = \frac{\rho_c(\rho - \rho_a)}{\rho(\rho_c - \rho_a)}$$

## 2. First-principles derivations: viscoelasticity, ceramic porosity, and composite bounds

### A. Linear viscoelastic Maxwell and Kelvin–Voigt models

Polymers between $T_g$ and $T_m$ (or under sustained loads) combine elastic spring storage ($\sigma = E\varepsilon$) and viscous dashpot dissipation ($\sigma = \eta\dot{\varepsilon}$). Connecting a spring $E$ and dashpot $\eta$ in **series** yields the **Maxwell model** ($\dot{\varepsilon} = \dot{\sigma}/E + \sigma/\eta$), which describes **stress relaxation** under constant step strain $\varepsilon_0$ ($\dot{\varepsilon} = 0$):

$$\frac{\mathrm{d}\sigma}{\mathrm{d}t} + \frac{E}{\eta}\sigma = 0 \implies \sigma(t) = E\varepsilon_0 \exp\!\left(-\frac{t}{\tau}\right), \qquad \tau \equiv \frac{\eta}{E}$$

Connecting the same elements in **parallel** yields the **Kelvin–Voigt model** ($\sigma = E\varepsilon + \eta\dot{\varepsilon}$), which describes retarded **viscoelastic creep** under constant stress $\sigma_0$ starting from $\varepsilon(0) = 0$:

$$\eta\frac{\mathrm{d}\varepsilon}{\mathrm{d}t} + E\varepsilon = \sigma_0 \implies \varepsilon(t) = \frac{\sigma_0}{E}\left[1 - \exp\!\left(-\frac{t}{\tau}\right)\right]$$

Above $T_g$, segment relaxation times $\tau(T)$ shift dramatically with temperature; over $T_g < T < T_g + 100\text{ K}$, the empirical Williams–Landel–Ferry (WLF) shift factor $\log_{10} a_T = -C_1(T - T_g)/(C_2 + T - T_g)$ links higher temperature to shorter effective loading times (time–temperature superposition).

### B. Ceramic porosity sensitivity and flaw statistics

Ceramics rely on strong directional ionic/covalent bonds that yield high modulus and thermal stability but restrict dislocation slip at ambient temperatures, making strength governed by pre-existing flaws and pores rather than yield stress. Residual pore volume fraction $P$ reduces both load-bearing cross section and local stiffness; empirical micromechanical bounds show rapid elastic degradation $E(P) \approx E_0(1 - 1.9P + 0.9P^2)$ for small spherical pores and exponential flexural strength decay:

$$\sigma_f(P) \approx \sigma_0 \exp(-b P)$$

where $b$ typically ranges from $4$ to $7$, so even $10\%$ porosity ($P = 0.10$) can halve fracture strength. Because largest-flaw size varies randomly across specimens, brittle ceramic reliability is evaluated probabilistically via the Weibull weakest-link survival law (applied quantitatively in Module 12).

### C. Voigt–Reuss composite bounds and critical fiber transfer length

Consider a two-phase aligned continuous-fiber composite with fiber volume fraction $V_1 = V_f$, matrix fraction $V_2 = 1 - V_f$, and isotropic constituent moduli $E_1, E_2 > 0$.
- **Longitudinal iso-strain (Voigt upper bound):** Loading parallel to perfectly bonded fibers enforces equal strain $\varepsilon_1 = \varepsilon_2 = \varepsilon_c$, while force equilibrium partitions stress as $\sigma_c = V_1 \sigma_1 + V_2 \sigma_2 = (V_1 E_1 + V_2 E_2)\varepsilon_c$, giving:
  $$E_V = V_1 E_1 + V_2 E_2$$
- **Transverse iso-stress (Reuss lower bound):** Loading perpendicular to fibers idealizes uniform stress $\sigma_1 = \sigma_2 = \sigma_c$, while displacements add in series as $\varepsilon_c = V_1 \varepsilon_1 + V_2 \varepsilon_2 = \left(\frac{V_1}{E_1} + \frac{V_2}{E_2}\right)\sigma_c$, giving:
  $$E_R = \left(\frac{V_1}{E_1} + \frac{V_2}{E_2}\right)^{-1} = \frac{E_1 E_2}{V_1 E_2 + V_2 E_1}$$

Applying the Cauchy–Schwarz inequality to $(\sqrt{V_1 E_1}, \sqrt{V_2 E_2})$ and $(\sqrt{V_1/E_1}, \sqrt{V_2/E_2})$ proves that $E_V / E_R = (V_1 E_1 + V_2 E_2)(V_1/E_1 + V_2/E_2) \ge (V_1 + V_2)^2 = 1$, so $E_R \le E_V$ strictly for every $E_1 \ne E_2$. For fictional inputs $V_1 = 0.60$, $V_2 = 0.40$, $E_1 = 200\text{ GPa}$, and $E_2 = 20\text{ GPa}$:

$$E_V = 0.60(200) + 0.40(20) = \mathbf{128.0\text{ GPa}}, \qquad E_R = \left(\frac{0.60}{200} + \frac{0.40}{20}\right)^{-1} = \frac{1}{0.023} = \mathbf{43.478\dots\text{ GPa}}$$

For discontinuous short fibers of diameter $d_f$ and fracture strength $\sigma_f^*$ embedded in a matrix transferring interfacial shear stress $\tau_i$, axial force balance on a half-fiber of length $l_c/2$ ($\sigma_f^* \cdot \frac{\pi d_f^2}{4} = \tau_i \cdot \pi d_f \frac{l_c}{2}$) derives the **critical fiber length**:

$$l_c = \frac{\sigma_f^* d_f}{2 \tau_i}$$

Only fibers much longer than $l_c$ ($l \gg l_c$) approach continuous-fiber axial reinforcement; when $l < l_c$, interfacial pull-out occurs before fiber fracture.

## 3. Quantitative polymer, ceramic, composite, and Ashby regime comparison

| System / model | Governing equation | Dominant control variable | Typical Ashby stiffness advantage | Primary mechanical or thermal failure mode |
| --- | --- | --- | --- | --- |
| Polymer chain population | $\text{PDI} = M_w / M_n = 1 + (\sigma_M/M_n)^2$ | Tail chains, branching, entanglement | Low $\rho$ boosts $E^{1/3}/\rho$ panels | Melt-viscosity shift, crazing, brittle low-$M_n$ tail |
| Viscoelastic polymer | $\sigma(t) = E\varepsilon_0 e^{-t/\tau}$ / $\varepsilon(t) = \frac{\sigma_0}{E}(1-e^{-t/\tau})$ | Temperature relative to $T_g$, $\tau = \eta/E$ | Damping and lightweight compliance | Creep deflection and stress relaxation above $T_g$ |
| Porous technical ceramic | $\sigma_f(P) = \sigma_0 \exp(-bP)$ | Pore fraction $P$, flaw size $a$, Weibull $m$ | High $E/\rho$ and high-$T$ stability | Flaw-sensitive catastrophic brittle fracture |
| Aligned continuous composite | $E_R \le E_{\text{eff}} \le E_V$ | Fiber fraction $V_f$, angle $\theta$, interface $\tau_i$ | Highest axial $E/\rho$ and $E^{1/2}/\rho$ | Matrix cracking, transverse splitting, delamination |
| Short-fiber composite | $l_c = \sigma_f^* d_f / (2\tau_i)$ | Aspect ratio $l/d_f$ vs. $l_c/d_f$ | Moldable moderate $E^{1/2}/\rho$ | Fiber pull-out and stress concentration at fiber ends |

## 4. Failure modes, confounders, and evidence boundaries

1. **Distribution-shape blindness of $M_n$, $M_w$, and PDI:** Two bimodal or skewed polymer populations can share identical $M_n$ and $M_w$ while exhibiting completely different melt elasticity, crystallization rates, or fracture behavior.
2. **Rate- and history-dependent thermal transitions:** Measured $T_g$ shifts upward with heating rate and physical aging; a single unexplained thermal peak cannot automatically distinguish $T_g$, $T_m$, decomposition, or solvent loss, so blank thermal fields in characterization records remain unknown.
3. **Bounds are not design allowables:** Voigt and Reuss formulas ignore Poisson mismatch, fiber waviness, voids, and imperfect interfacial bonding. A single scalar "composite modulus" without loading direction is physically incomplete, and a measurement outside $[E_R, E_V]$ signals violated assumptions or input errors rather than a data point to discard.
4. **No universal class shortcut:** Polymers, ceramics, and composites cannot be ranked honestly without declared hard constraints, environment, direction, and sensitivity analysis. Missing evidence remains unknown, and polymer synthesis, ceramic sintering, composite layup, fabrication settings, and material approvals are deliberately excluded.

The official [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/), [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/), and [MIT 3.051J Materials for Biomedical Applications](https://ocw.mit.edu/courses/3-051j-materials-for-biomedical-applications-spring-2006/) serve as link-only scope comparators; no biomedical compatibility claim, source prose, or operational recipe is imported.
