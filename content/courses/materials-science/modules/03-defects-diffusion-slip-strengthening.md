# Defects, diffusion, slip and strengthening

**Status:** Original reading in partial Materials Science 0.3.0; unreviewed and formative-only. All alloys, defect parameters, diffusivities and strengthening outcomes are synthetic fictional teaching models. They are not measured material properties, heat-treatment recipes, processing prescriptions or material approvals.

## 1. Crystal imperfections across dimensionalities

An ideal infinite crystal provides a geometric reference state, not a complete model of engineering solids. Real crystals contain thermodynamically stabilized and processing-induced imperfections spanning four dimensionalities:
- **Zero-dimensional (point) defects:** vacancies (unoccupied lattice sites), self-interstitials, and substitutional or interstitial solute atoms. In ionic solids, charge neutrality further couples point defects into stoichiometric **Schottky** (cation–anion vacancy pairs) and **Frenkel** (vacancy–interstitial pairs) equilibria.
- **One-dimensional (line) defects:** edge, screw, and mixed **dislocations**, characterized by a line tangent vector $\hat{\mathbf{t}}$ and a **Burgers vector** $\mathbf{b}$ measuring the lattice-vector closure failure of a Burgers circuit around the core ($\mathbf{b} \perp \hat{\mathbf{t}}$ for pure edge; $\mathbf{b} \parallel \hat{\mathbf{t}}$ for pure screw).
- **Two-dimensional (planar) defects:** grain boundaries, twin boundaries, stacking faults, phase interfaces, and free surfaces.
- **Three-dimensional (volume) defects:** pores, voids, precipitates, and nonmetallic inclusions.

These defects couple strongly: vacancies mediate substitutional atomic diffusion, solutes segregate to dislocation cores (Cottrell atmospheres), and grain boundaries can simultaneously block low-temperature dislocation slip while acting as fast short-circuit diffusion paths at elevated temperature. No defect category is universally "good" or "bad" outside a declared property, temperature, and environment.

## 2. First-principles derivations: vacancies, diffusion, slip, and strengthening

### A. Equilibrium vacancy concentration from free-energy minimization

Forming $n_v$ non-interacting vacancies on $N$ total atomic sites raises enthalpy by $n_v Q_v$ (where $Q_v$ is vacancy formation energy per site) while generating configurational mixing entropy $S_{\text{conf}} = k_B \ln \frac{N!}{n_v!(N - n_v)!}$ plus a local vibrational entropy shift $n_v \Delta S_v^{\text{vib}}$. Applying Stirling's approximation ($\ln M! \approx M\ln M - M$) gives the Gibbs free-energy change:

$$\Delta G(n_v) = n_v\left(Q_v - T\Delta S_v^{\text{vib}}\right) + k_B T\left[n_v \ln\frac{n_v}{N} + (N - n_v)\ln\frac{N - n_v}{N}\right]$$

Minimizing with respect to $n_v$ ($\partial \Delta G / \partial n_v = 0$) under the dilute limit $n_v \ll N$ yields the equilibrium vacancy fraction:

$$\ln\frac{n_v}{N - n_v} = -\frac{Q_v - T\Delta S_v^{\text{vib}}}{k_B T} \implies X_v \equiv \frac{n_v}{N} \approx \exp\!\left(\frac{\Delta S_v^{\text{vib}}}{k_B}\right)\exp\!\left(-\frac{Q_v}{k_B T}\right)$$

Equilibrium vacancies are therefore thermodynamically unavoidable at any $T > 0\text{ K}$ and grow exponentially with temperature.

### B. Random-walk Arrhenius diffusion and steady-state Fick flux

In one-dimensional lattice hopping across nearest-neighbor jump distance $\alpha$ with thermally activated jump frequency $\Gamma = \nu_0 \exp(-Q_m / RT)$ (incorporating both migration barrier $Q_m$ and, for vacancy diffusion, vacancy availability $X_v \propto \exp(-Q_v / RT)$), mean-square displacement grows linearly with time as $\langle x^2 \rangle = 2 D t$, connecting microscopic hops to the macroscopic **Arrhenius diffusivity**:

$$D(T) = D_0 \exp\!\left(-\frac{Q}{R T}\right)$$

where $Q$ is total activation energy (in $\text{J/mol}$), $R = 8.314\text{ J/(mol}\cdot\text{K)}$, and $T$ is absolute temperature in kelvin. For fictional inputs $D_0 = 1.0 \times 10^{-5}\text{ m}^2/\text{s}$, $Q = 80{,}000\text{ J/mol}$, and $T = 1000\text{ K}$, the dimensionless exponent is $-80{,}000 / (8.314 \times 1000) = -9.62232\dots$, giving:

$$D = 1.0 \times 10^{-5} \exp(-9.62232\dots) = \mathbf{6.62335\dots \times 10^{-10}\text{ m}^2/\text{s}}$$

Substituting Celsius for kelvin or dropping the negative sign invalidates the calculation completely.

For steady one-dimensional diffusion with constant $D$ and fixed boundary concentrations separated by thickness $\Delta x$, Fick's first law $J = -D\,\mathrm{d}C/\mathrm{d}x$ yields constant flux magnitude $J = D\,\Delta C / \Delta x$ directed down the concentration gradient. With fictional $D = 1.0 \times 10^{-10}\text{ m}^2/\text{s}$, $\Delta C = 0.80\text{ mol/m}^3$, and $\Delta x = 0.0020\text{ m}$, steady flux magnitude is:

$$J = \frac{1.0 \times 10^{-10} \times 0.80}{0.0020} = \mathbf{4.0 \times 10^{-8}\text{ mol/(m}^2\cdot\text{s)}}$$

### C. Schmid's law, dislocation line energy, and Hall–Petch pile-up

In a perfect crystal, rigid shear of an entire atomic plane requires theoretical shear stress $\tau_{\text{th}} \approx G / (2\pi)$ (tens of GPa). Dislocations reduce slip resistance by orders of magnitude by propagating localized bond breaking along close-packed planes and directions. In a single crystal under uniaxial stress $\sigma = F / A_0$, let $\phi$ be the angle between the tensile axis and the slip-plane normal, and $\lambda$ be the angle between the tensile axis and the slip direction. The slip-plane area is $A_s = A_0 / \cos\phi$, and the force component along the slip direction is $F_s = F\cos\lambda$. Dividing $F_s$ by $A_s$ proves **Schmid's law** for the resolved shear stress $\tau_R$:

$$\tau_R = \frac{F \cos\lambda}{A_0 / \cos\phi} = \sigma \cos\phi\cos\lambda \implies \sigma_y = \frac{\tau_{\text{CRSS}}}{\cos\phi\cos\lambda}$$

Slip initiates when $\tau_R$ reaches the material's critical resolved shear stress $\tau_{\text{CRSS}}$. For a fictional crystal with $\tau_{\text{CRSS}} = 18.0\text{ MPa}$, $\phi = 45.0^\circ$, and $\lambda = 60.0^\circ$, the Schmid factor is $m_S = \cos 45^\circ \cos 60^\circ = \sqrt{2}/4 \approx 0.3536$, requiring $\sigma_y = 18.0 / (\sqrt{2}/4) = 36\sqrt{2} \approx \mathbf{50.91\text{ MPa}}$ to initiate slip.

The elastic strain field surrounding a dislocation stores energy per unit length scaling as $E_{\text{line}} \approx \frac{1}{2} G b^2$, where $G$ is shear modulus and $b = |\mathbf{b}|$. Because $E_{\text{line}} \propto b^2$, slip strongly favors shortest lattice vectors (lowest $b$, Frank's rule). Strengthening mechanisms raise yield stress by placing elastic or geometric barriers in the path of gliding dislocations:
- **Grain-size (Hall–Petch) strengthening:** When $N_p$ coplanar dislocations pile up across a grain of diameter $d$ under effective shear stress $\tau_{\text{eff}} = \tau - \tau_0$, continuum pile-up mechanics gives $N_p \propto \tau_{\text{eff}} d / (Gb)$ and lead-dislocation stress concentration $\tau_{\text{tip}} = N_p \tau_{\text{eff}} \propto \tau_{\text{eff}}^2 d / (Gb)$. Requiring $\tau_{\text{tip}}$ to reach a critical boundary-transmission stress $\tau_c$ yields the **Hall–Petch relation**:
  $$\sigma_y = \sigma_0 + k_y d^{-1/2}$$
  For fictional inputs $\sigma_0 = 100\text{ MPa}$, $k_y = 0.50\text{ MPa}\cdot\text{m}^{1/2}$, and $d = 4.0 \times 10^{-6}\text{ m}$, $\sqrt{d} = 0.0020\text{ m}^{1/2}$, giving $\sigma_y = 100 + 0.50 / 0.0020 = \mathbf{350\text{ MPa}}$.
- **Work (strain) hardening (Taylor relation):** Intersecting forest dislocations of areal density $\rho_d$ (mean spacing $\ell \approx \rho_d^{-1/2}$) require shear stress $\Delta\tau \approx \alpha G b / \ell = \alpha G b \sqrt{\rho_d}$, or in uniaxial polycrystals (with Taylor orientation factor $M$):
  $$\Delta\sigma_{\text{work}} = \alpha M G b \sqrt{\rho_d}$$
- **Precipitation strengthening (Orowan looping vs. shearing):** Impenetrable precipitates of edge-to-edge spacing $\lambda_p$ force dislocations to bow to radius $\lambda_p/2$, requiring $\Delta\tau_{\text{Orowan}} \approx G b / \lambda_p$. Small coherent particles are sheared instead ($\Delta\tau_{\text{shear}} \propto f_p^{1/2} r_p^{1/2}$), creating a peak-aged crossover between under-aged shearing and over-aged looping.
- **Solid-solution strengthening (Fleischer scaling):** Dilute solute atomic fraction $c$ introduces size and modulus misfit fields, giving $\Delta\sigma_{\text{ss}} \propto G\,\varepsilon_s^{3/2} c^{1/2}$.

## 3. Quantitative defect, diffusion, and strengthening regime comparison

| Mechanism | Controlling defect / scale | Characteristic scaling law | Typical trade-off channel | Regime breakdown boundary |
| --- | --- | --- | --- | --- |
| Lattice vacancy diffusion | Point vacancies ($X_v$) | $D = D_0 \exp(-Q/RT)$ | Rapid coarsening / creep at high $T$ | Short-circuit grain-boundary paths at $T \lesssim 0.5\,T_m$ |
| Grain-boundary (Hall–Petch) | Grain diameter $d$ | $\Delta\sigma_y = k_y d^{-1/2}$ | High-$T$ creep accelerates as $d$ shrinks | Inverse Hall–Petch ($d \lesssim 15\text{ nm}$, boundary sliding) |
| Work hardening (Taylor) | Dislocation density $\rho_d$ | $\Delta\sigma_y = \alpha M G b \sqrt{\rho_d}$ | Drops uniform ductility; raises residual stress | Thermal recovery and recrystallization anneal out $\rho_d$ |
| Solid-solution hardening | Solute fraction $c$ | $\Delta\sigma_y \propto c^{1/2}$ | Increases electrical resistivity; lowers $k$ | Exceeding solubility limit triggers precipitation |
| Precipitation (shearing / Orowan) | Particle radius $r_p$, spacing $\lambda_p$ | $\Delta\tau \propto r_p^{1/2}$ then $Gb/\lambda_p$ | Over-aging coarsens $\lambda_p$; local corrosion risk | Dissolution or Ostwald ripening at elevated $T$ |

## 4. Failure modes, confounders, and model-boundary limits

1. **Inverse Hall–Petch and high-temperature reversal:** Extrapolating $\sigma_y = \sigma_0 + k_y d^{-1/2}$ to nanometer grain sizes fails because grains can no longer sustain dislocation pile-ups and grain-boundary sliding takes over. At elevated temperatures ($T > 0.4\,T_m$), fine grains also accelerate Coble diffusion creep ($\dot{\varepsilon} \propto d^{-3}$), reversing the room-temperature advantage of grain refinement.
2. **Non-uniqueness of Arrhenius fits and steady flux:** Measuring one diffusivity or steady flux $J$ neither identifies the atomic jump mechanism (vacancy vs. interstitial vs. boundary) nor validates steady state in transient problems (addressed in Lesson 9).
3. **Ductility, toughness, and corrosion trade-offs:** Raising $\sigma_y$ via cold work, solutes, or precipitates frequently reduces tensile elongation, fracture toughness, or localized corrosion resistance. Attributing an observed strength gain exclusively to one mechanism requires matched composition, grain-size, dislocation-density, and precipitate measurements.
4. **Non-additive superposition:** Linear summation $\sigma_y = \sigma_0 + \sum \Delta\sigma_i$ is only an idealized bound; obstacles of comparable strength often combine in quadrature ($\sqrt{\Delta\sigma_1^2 + \Delta\sigma_2^2}$). Missing microstructural metrics remain unknown and no heat-treatment recipe or fabrication setting is provided.

The official [MIT 3.091SC Fall 2010 syllabus](https://ocw.mit.edu/courses/3-091sc-introduction-to-solid-state-chemistry-fall-2010/pages/syllabus/) and [MIT 3.012 Fall 2005 calendar](https://ocw.mit.edu/courses/3-012-fundamentals-of-materials-science-fall-2005/pages/calendar/) provide link-only comparator context for defects and kinetics; dislocation-core atomistics and processing design remain deferred.
