# Electrostatics in Ionic Solutions: Debye–Hückel Screening, Gouy–Chapman & Donnan Equilibrium

**Course:** Biophysics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Bjerrum Length and Electrolytic Screening

Charged macromolecules (DNA with $-2e$ per base pair, acidic proteins, lipid bilayers) interact in an aqueous electrolyte ($\varepsilon_r \approx 78.4$ at $298\text{ K}$) where mobile counterions rearrange to screen bare Coulomb fields. Two fundamental length scales govern electrostatic strength and range:

1. **Bjerrum length ($\ell_B$):** The separation at which the bare Coulomb energy between two elementary charges equals $k_B T$:
   $$\ell_B = \frac{e^2}{4\pi \varepsilon_0 \varepsilon_r k_B T} \approx 0.714\text{ nm}\quad (\text{water, } 298\text{ K}).$$
   Water's high dielectric constant reduces Coulomb attraction nearly eightyfold relative to vacuum ($\ell_B^{\text{vac}} \approx 56\text{ nm}$), keeping monovalent ions largely dissociated.
2. **Ionic strength ($I$) and Debye screening length ($\lambda_D$):** For species of molar concentration $c_i$ and valence $z_i$, ionic strength is $I = \frac{1}{2}\sum_i c_i z_i^2$. In water at $298\text{ K}$, $\lambda_D \approx \frac{0.304\text{ nm}}{\sqrt{I\text{ (mol/L)}}}$—yielding $\lambda_D \approx 0.785\text{ nm}$ at physiological $I = 0.15\text{ M}$, comparable to $\ell_B$ itself.

## 2. First-Principles Derivation: Poisson–Boltzmann, Gouy–Chapman & Donnan Equilibrium

### 2.1 Linearized Poisson–Boltzmann Equation and Debye–Hückel Screening
At mean-field equilibrium in a uniform dielectric continuum ($\varepsilon = \varepsilon_0 \varepsilon_r$), mobile ion number densities follow the Boltzmann distribution $n_i(\mathbf{r}) = n_{i,\infty} \exp\!\left(-\frac{z_i e \psi(\mathbf{r})}{k_B T}\right)$, where $n_{i,\infty} = 1000\,N_A c_i$ is bulk density at $\psi \to 0$. Substituting the mobile charge density $\rho_f(\mathbf{r}) = \sum_i z_i e\, n_i(\mathbf{r})$ into Poisson's equation $\nabla^2 \psi = -\rho_f / (\varepsilon_0 \varepsilon_r)$ yields the nonlinear **Poisson–Boltzmann (PB) equation**:

$$\nabla^2 \psi(\mathbf{r}) = -\frac{e}{\varepsilon_0 \varepsilon_r} \sum_i z_i n_{i,\infty} \exp\!\left(-\frac{z_i e \psi(\mathbf{r})}{k_B T}\right).$$

When electrostatic energy is weak compared with thermal energy ($|z_i e \psi| \ll k_B T$, i.e., $|\psi| \ll 25.7\text{ mV}$ for $z=1$ at $298\text{ K}$), expand the exponential to first order: $\exp(-z_i e\psi / k_B T) \approx 1 - z_i e \psi / (k_B T)$. The zeroth-order sum vanishes identically by bulk electroneutrality ($\sum_i z_i n_{i,\infty} = 0$), leaving the linear **Debye–Hückel equation**:

$$\nabla^2 \psi = \kappa_D^2 \psi, \qquad \kappa_D^2 \equiv \frac{e^2}{\varepsilon_0 \varepsilon_r k_B T} \sum_i z_i^2 n_{i,\infty} = \frac{2 N_A e^2 (1000\,I)}{\varepsilon_0 \varepsilon_r k_B T} = 8\pi \ell_B (1000\,N_A I).$$

The inverse screening constant defines the **Debye length** $\lambda_D = \kappa_D^{-1} = \sqrt{\frac{\varepsilon_0 \varepsilon_r k_B T}{2 N_A e^2 (1000\,I)}}$ (where $I$ is in $\text{mol/L}$). Around a point charge $q$ in 3D, solving $\frac{1}{r}\frac{d^2(r\psi)}{dr^2} = \kappa_D^2 (r\psi)$ subject to $\psi(\infty) = 0$ and the bare Coulomb limit as $r \to 0$ yields the screened Yukawa potential $\psi(r) = \frac{q}{4\pi \varepsilon_0 \varepsilon_r r} e^{-r/\lambda_D}$.

### 2.2 Exact 1D Nonlinear Gouy–Chapman Solution (Grahame Equation)
Near a planar lipid membrane carrying uniform surface charge density $\sigma$ at $x = 0$, $|\psi_0|$ routinely exceeds $25.7\text{ mV}$, breaking linearization. For a symmetric $z\!:\!z$ electrolyte ($n_{+,\infty} = n_{-,\infty} = n_\infty$) occupying $x \ge 0$, the 1D PB equation becomes:

$$\frac{d^2\psi}{dx^2} = \frac{2 z e n_\infty}{\varepsilon_0 \varepsilon_r} \sinh\!\left(\frac{z e \psi}{k_B T}\right).$$

Introduce the dimensionless potential $y(x) \equiv \frac{z e \psi(x)}{k_B T}$ so that $y''(x) = \kappa_D^2 \sinh y$ (with $\kappa_D^2 = 2 z^2 e^2 n_\infty / (\varepsilon_0 \varepsilon_r k_B T)$). Multiply both sides by $2 y'$ and integrate from the neutral bulk ($x \to \infty$, where $y = 0$ and $y' = 0$) to arbitrary $x$:

$$(y')^2 = 2 \kappa_D^2 (\cosh y - 1) = 4 \kappa_D^2 \sinh^2\!\left(\frac{y}{2}\right) \implies \frac{dy}{dx} = -2 \kappa_D \sinh\!\left(\frac{y}{2}\right),$$

choosing the negative root so $|y(x)|$ decays monotonically toward zero as $x$ increases. Applying Gauss's law across the planar interface ($\sigma = -\varepsilon_0 \varepsilon_r \left.\frac{d\psi}{dx}\right|_{x=0} = -\frac{\varepsilon_0 \varepsilon_r k_B T}{z e} y'(0)$, assuming zero field inside the hydrophobic bilayer core) produces the exact **Grahame / Gouy–Chapman relation**:

$$\sigma = \frac{2 \varepsilon_0 \varepsilon_r k_B T}{z e \lambda_D} \sinh\!\left(\frac{z e \psi_0}{2 k_B T}\right) = \sqrt{8 \varepsilon_0 \varepsilon_r k_B T n_\infty}\, \sinh\!\left(\frac{z e \psi_0}{2 k_B T}\right).$$

In the weak-potential limit ($|y_0| \ll 2$), $\sinh(y_0/2) \approx y_0/2$ recovers the planar Debye–Hückel capacitor $\sigma \approx \varepsilon_0 \varepsilon_r \psi_0 / \lambda_D$. In the high-charge regime ($|y_0| \gg 2$), $\sinh(y_0/2) \approx \frac{1}{2}e^{|y_0|/2}$, so $|\psi_0|$ grows only logarithmically with $|\sigma|$ while counterions condense within the Gouy–Chapman thickness $\lambda_{\text{GC}} = \frac{e}{2\pi z \ell_B |\sigma|/e}$.

### 2.3 Electroneutral Donnan Equilibrium Derivation
Now enclose impermeant anionic macromolecules of net fixed charge concentration $-c_{\text{fix}}$ ($c_{\text{fix}} > 0$) inside a semi-permeable compartment equilibrated with an external $1\!:\!1$ salt reservoir ($K^+ A^-$) of bulk concentration $c_0$. Equal electrochemical potentials ($\tilde{\mu}_i^{\text{in}} = \tilde{\mu}_i^{\text{out}}$) for permeable $K^+$ and $A^-$ yield:

$$\frac{[K^+]_{\text{in}}}{c_0} = \exp\!\left(-\frac{F \Delta\phi}{RT}\right) \equiv r_D, \qquad \frac{[A^-]_{\text{in}}}{c_0} = \exp\!\left(+\frac{F \Delta\phi}{RT}\right) = \frac{1}{r_D} \implies [K^+]_{\text{in}}[A^-]_{\text{in}} = c_0^2.$$

Enforcing bulk intracellular electroneutrality $[K^+]_{\text{in}} - [A^-]_{\text{in}} - c_{\text{fix}} = 0$ gives the quadratic $r_D^2 - \frac{c_{\text{fix}}}{c_0} r_D - 1 = 0$, whose unique positive root defines the **Donnan ratio**, potential, and excess osmotic pressure:

$$r_D = \frac{c_{\text{fix}}}{2 c_0} + \sqrt{\left(\frac{c_{\text{fix}}}{2 c_0}\right)^2 + 1}, \qquad \Delta\phi_{\text{Donnan}} = -\frac{RT}{F} \ln r_D, \qquad \Delta\Pi = RT\!\left(\sqrt{c_{\text{fix}}^2 + 4 c_0^2} - 2 c_0 + c_M\right).$$

Because $\sqrt{c_{\text{fix}}^2 + 4c_0^2} > 2 c_0$ for any $c_{\text{fix}} > 0$, fixed internal charge always elevates internal mobile osmolarity and creates inward osmotic swelling pressure unless offset by active pumps or cell-wall tension.

## 3. Quantitative Scaling & Regime Comparison

| Electrostatic Regime | Dimensionless Parameter | Governing Equation / Scaling | Typical Aqueous Biological Scale ($298\text{ K}$) |
| --- | --- | --- | --- |
| Weak-field Debye–Hückel | $|z e \psi_0| / (k_B T) \ll 1$ | $\psi(x) = \psi_0 e^{-x/\lambda_D}$, $\psi_0 = \sigma \lambda_D / (\varepsilon_0 \varepsilon_r)$ | $|\psi_0| \ll 25.7\text{ mV}$; $\lambda_D = 0.785\text{ nm}$ at $0.15\text{ M}$ |
| Nonlinear Gouy–Chapman | $|z e \psi_0| / (k_B T) \gtrsim 1$ | $\sigma = \frac{2\varepsilon_0\varepsilon_r k_B T}{z e \lambda_D}\sinh(z e \psi_0 / 2 k_B T)$ | Charged PS bilayers ($|\psi_0| \sim 40\text{–}100\text{ mV}$) |
| Counterion condensation | $\lambda_{\text{GC}} \ll \lambda_D$ (or Manning $\xi = \ell_B/b > 1$) | Logarithmic $\psi_0(\sigma)$; counterion layer $\sim \lambda_{\text{GC}}$ | dsDNA ($\xi \approx 4.2$); high-$\sigma$ bilayers |
| Salt-dominated Donnan | $c_{\text{fix}} / (2 c_0) \ll 1$ | $r_D \approx 1 + \frac{c_{\text{fix}}}{2c_0}$, $\Delta\Pi_{\text{mob}} \approx RT \frac{c_{\text{fix}}^2}{4 c_0}$ | High-salt gels; modest swelling pressure |
| Charge-dominated Donnan | $c_{\text{fix}} / (2 c_0) \gg 1$ | $r_D \approx c_{\text{fix}} / c_0$, co-ions strongly excluded | Low-salt cartilage/hydrogel matrices |

## 4. Worked Example: Synthetic Electrolyte Screening, Grahame & Donnan Partitioning

Consider a synthetic buffer at $T = 298.15\text{ K}$ ($RT/F = 25.693\text{ mV}$, $\varepsilon_r = 78.4$).

1. **Ionic strength with $100\text{ mM}$ NaCl + $10\text{ mM}$ $\text{MgCl}_2$:**
   $$I = \frac{1}{2}\left[0.100(1)^2 + 0.100(-1)^2 + 0.010(+2)^2 + 0.020(-1)^2\right] = 0.130\text{ M} \implies \lambda_D = \frac{0.304}{\sqrt{0.130}} = 0.843\text{ nm}.$$
2. **Gouy–Chapman vs. linear capacitor at $\psi_0 = -60.0\text{ mV}$ in $100\text{ mM}$ $1\!:\!1$ salt ($\lambda_D = 0.961\text{ nm}$):**
   Linear Debye–Hückel predicts $\sigma_{\text{lin}} = \varepsilon_0 \varepsilon_r \psi_0 / \lambda_D = -0.0433\text{ C/m}^2$, whereas exact Grahame with $e\psi_0/(2 k_B T) = -1.168$ yields $\sigma_{\text{GC}} = \frac{2\varepsilon_0\varepsilon_r k_B T}{e\lambda_D}\sinh(-1.168) = -0.0539\text{ C/m}^2$ ($-0.336\,e/\text{nm}^2$)—a $24.3\%$ nonlinear enhancement.
3. **Donnan partitioning in $c_0 = 100\text{ mM}$ $1\!:\!1$ salt with $c_{\text{fix}} = 60\text{ mM}$:**
   $c_{\text{fix}}/(2 c_0) = 0.30 \implies r_D = 0.30 + \sqrt{0.09 + 1} = 1.3440$, giving $[K^+]_{\text{in}} = 134.4\text{ mM}$, $[A^-]_{\text{in}} = 74.40\text{ mM}$, and $\Delta\phi_{\text{Donnan}} = -25.693\ln(1.3440) = -7.59\text{ mV}$.

## 5. Model Breakdown, Experimental Confounders, and Boundaries

### Model Breakdown & Experimental Confounders
- **Finite ion size and Stern-layer saturation:** Point-charge PB theory allows unphysically large surface counterion densities ($> 10\text{ M}$) at high $|\psi_0|$; hydrated ion radii ($0.3\text{–}0.5\text{ nm}$) cap interfacial density and introduce a compact Stern capacitance in series with the diffuse layer.
- **Multivalent ion–ion correlations and charge inversion:** When the plasma coupling parameter $\Xi = 2\pi z^3 \ell_B^2 |\sigma|/e \gg 1$ (common for $\text{Mg}^{2+}$, $\text{Ca}^{2+}$, or polyamines), mean-field PB misses lateral counterion correlations that cause overcharging and like-charge DNA condensation.
- **Dielectric decrement and image charges:** Water's dielectric constant drops inside hydration shells and near low-$\varepsilon_r$ hydrophobic bilayers ($\varepsilon_{\text{bilayer}} \approx 2$), generating repulsive image-charge barriers ignored by homogeneous-$\varepsilon_r$ models.
- **Non-equilibrium pump-leak steady states:** Real cells avoid Donnan osmotic lysis through ATP-driven $\text{Na}^+/\text{K}^+$ extrusion rather than passive Donnan equilibrium, and activity coefficients ($\gamma_\pm < 1$) shift real osmotic pressures below ideal van 't Hoff predictions.

All scenarios are synthetic models for educational study only.
