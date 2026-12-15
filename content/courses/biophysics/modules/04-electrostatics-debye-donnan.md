# Electrostatics in Ionic Solutions: Debye–Hückel Screening, Gouy–Chapman & Donnan Equilibrium

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Bjerrum Length and Electrolytic Screening

Charged macromolecules (DNA with $-2e$ per base pair, acidic proteins, lipid bilayers) interact in an aqueous electrolyte ($\varepsilon_r \approx 78.4$ at $298\text{ K}$) where mobile counterions rearrange to screen bare Coulomb fields. Two fundamental length scales characterize electrostatic strength and range:

1. **Bjerrum length ($\ell_B$):** The separation at which the electrostatic interaction energy between two elementary charges equals thermal energy $k_B T$:
   $$\ell_B = \frac{e^2}{4\pi \varepsilon_0 \varepsilon_r k_B T}.$$
   In water at $298\text{ K}$, $\ell_B \approx 0.714\text{ nm}$. Because water's high dielectric permittivity reduces Coulomb forces nearly eightyfold relative to vacuum ($\ell_B^{\text{vac}} \approx 56\text{ nm}$), monovalent ions remain largely dissociated rather than forming tight ion pairs.

2. **Ionic strength ($I$) and Debye screening length ($\lambda_D$):** For dissolved ions of molar concentration $c_i$ and valence $z_i$, ionic strength is $I = \frac{1}{2}\sum_i c_i z_i^2$. Linearizing the Poisson–Boltzmann equation for small electrostatic potentials ($|z_i e \psi| \ll k_B T$) yields the Debye–Hückel equation $\nabla^2 \psi = \kappa_D^2 \psi$, where the inverse screening length $\kappa_D = 1/\lambda_D$ satisfies:
   $$\lambda_D = \sqrt{\frac{\varepsilon_0 \varepsilon_r k_B T}{2 N_A e^2 I}} = \frac{1}{\sqrt{8\pi \ell_B N_A (1000\,I)}} \approx \frac{0.304\text{ nm}}{\sqrt{I\text{ (mol/L)}}}\quad \text{(aqueous, } 298\text{ K)}.$$
   Thus, at physiological ionic strength $I \approx 0.15\text{ M}$, $\lambda_D \approx 0.785\text{ nm}$—comparable to the Bjerrum length itself. Electrostatic repulsion between two proteins decays exponentially as $\psi(r) \propto \frac{e^{-r/\lambda_D}}{r}$, becoming negligible beyond a few nanometers unless ionic strength drops sharply.

## 2. Gouy–Chapman Surface Potential for Charged Membranes

Near a planar membrane carrying uniform surface charge density $\sigma$ (for instance, negatively charged phosphatidylserine headgroups), the linearized Debye–Hückel approximation breaks down when $|\psi_0| \gtrsim k_B T / e \approx 25.7\text{ mV}$ at $298\text{ K}$. Solving the exact 1D nonlinear Poisson–Boltzmann equation for a symmetric $z\!:\!z$ electrolyte gives the **Grahame / Gouy–Chapman relation**:

$$\sigma = \sqrt{8 \varepsilon_0 \varepsilon_r k_B T n_\infty}\, \sinh\!\left(\frac{z e \psi_0}{2 k_B T}\right) = \frac{2 \varepsilon_0 \varepsilon_r k_B T}{z e \lambda_D} \sinh\!\left(\frac{z e \psi_0}{2 k_B T}\right),$$

where $n_\infty = 1000 N_A c_\infty$ is the bulk ion number density. In the weak-potential limit ($|z e \psi_0| \ll 2 k_B T$), $\sinh(u) \approx u$ recovers the planar capacitor formula $\psi_0 \approx \sigma \lambda_D / \varepsilon_0 \varepsilon_r$. In the strong-potential limit ($|z e \psi_0| \gg k_B T$), counterions condense tightly near the surface, causing $\psi_0$ to grow only logarithmically with $\sigma$ while local surface ion concentrations follow the Boltzmann factor $c_i(0) = c_\infty e^{-z_i e \psi_0 / (k_B T)}$.

## 3. Donnan Equilibrium and Osmotic Pressure Across Semi-Permeable Membranes

Suppose a membrane-enclosed compartment contains impermeant macromolecular fixed charges at net charge concentration $z_M c_M$ (for example, intracellular anionic proteins and nucleic acids with negative net charge $-c_{\text{fix}}$, meaning fixed negative charge density $c_{\text{fix}} > 0$) bathed by an external reservoir of monovalent salt $K^+ A^-$ at bulk concentration $c_0$. Permeable ions $K^+$ and $A^-$ equilibrate their electrochemical potentials across the membrane, requiring equal ion chemical activities and **electroneutrality** inside:

$$[K^+]_{\text{in}} [A^-]_{\text{in}} = c_0^2 \quad \text{(Donnan product)}, \qquad [K^+]_{\text{in}} - [A^-]_{\text{in}} - c_{\text{fix}} = 0.$$

Solving the quadratic yields the **Donnan ratio** $r_D \equiv [K^+]_{\text{in}} / c_0$:

$$r_D = \frac{c_{\text{fix}}}{2 c_0} + \sqrt{\left(\frac{c_{\text{fix}}}{2 c_0}\right)^2 + 1}, \qquad \Delta \phi_{\text{Donnan}} = -\frac{RT}{F} \ln r_D.$$

Because $[K^+]_{\text{in}} + [A^-]_{\text{in}} = \sqrt{c_{\text{fix}}^2 + 4 c_0^2} > 2 c_0$, total mobile ion concentration is always higher inside the compartment containing fixed charges, generating a Donnan osmotic pressure $\Delta \Pi = RT\left(\sqrt{c_{\text{fix}}^2 + 4c_0^2} - 2 c_0 + c_M\right)$ that drives cell swelling unless opposed by active ion pumping or a rigid cell wall.

## 4. Worked Example: Synthetic Electrolyte Screening & Donnan Partitioning

Consider a synthetic compartment bathed in $c_0 = 100\text{ mM}$ monovalent salt ($I = 0.100\text{ M}$ plus $10\text{ mM}$ divalent $\text{MgCl}_2$ in a separate buffer comparison) at $T = 298\text{ K}$ ($RT/F = 25.69\text{ mV}$).

1. **Ionic strength with $100\text{ mM}$ NaCl + $10\text{ mM}$ $\text{MgCl}_2$:**
   $$I = \frac{1}{2}\left[0.100(1)^2 + 0.100(-1)^2 + 0.010(+2)^2 + 0.020(-1)^2\right] = \frac{1}{2}(0.200 + 0.040 + 0.020) = 0.130\text{ M}.$$
   Debye length: $\lambda_D = 0.304 / \sqrt{0.130} = 0.843\text{ nm}$. (Omitting the factor of $z^2 = 4$ on $\text{Mg}^{2+}$ underestimates $I$ as $0.115\text{ M}$ and overestimates $\lambda_D$.)
2. **Donnan partitioning in pure $c_0 = 100\text{ mM}$ monovalent salt with $c_{\text{fix}} = 60\text{ mM}$ anionic equivalents:**
   $$\frac{c_{\text{fix}}}{2 c_0} = \frac{60}{200} = 0.30 \implies r_D = 0.30 + \sqrt{0.30^2 + 1} = 0.30 + 1.0440 = 1.3440.$$
   Thus $[K^+]_{\text{in}} = 134.4\text{ mM}$, $[A^-]_{\text{in}} = 100^2 / 134.4 = 74.40\text{ mM}$ (check: $134.40 - 74.40 = 60.0\text{ mM}$), and $\Delta\phi_{\text{Donnan}} = -25.69 \ln(1.3440) = -7.59\text{ mV}$.

## 5. Model Assumptions and Boundaries

Poisson–Boltzmann and Donnan equations treat ions as point charges in a uniform dielectric continuum, neglecting finite ion size, ion–ion correlations (especially strong for multivalent cations like $\text{Mg}^{2+}$ or spermine), and specific chemical binding. Living cells are not in pure passive Donnan equilibrium because ATP-driven pumps maintain steep steady-state gradients. All scenarios are synthetic models for educational study only.
