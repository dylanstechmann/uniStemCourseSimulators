# Polymer cure conversion, shrinkage warpage and laminate stiffness bounds

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. All resins, fibers, laminates, scans, and deflections are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No oven/autoclave time-temperature schedules, feeds/speeds, bag consumables, standard-specific compliance, or production release is supplied.

## Learning objectives

1. Compute calorimetric degree of conversion ($\alpha = 1 - \Delta H_{\text{res}} / \Delta H_{\text{total}}$) and glass-transition sensitivity while distinguishing resin chemistry from void-free consolidation.
2. Derive longitudinal iso-strain (Voigt) and transverse iso-stress (Reuss) composite stiffness bounds from continuum equilibrium and compatibility, retaining fiber-alignment and interfacial limits.
3. Derive the equal-modulus thin-bilayer cure-shrinkage curvature and midspan deflection bound ($\delta = 3\Delta\varepsilon L^2 / (16 h)$) and explain why symmetric layups zero extension–bending coupling ($B_{ij} = 0$).

## 1. Calorimetric degree of conversion and consolidation boundaries

Thermosetting polymers used in structural laminates, potting, and bonded joints cross-link exothermically from viscous oligomers into an insoluble three-dimensional glassy network. Because each newly formed covalent cross-link releases reaction heat proportional to the number of reacted functional groups, differential scanning calorimetry (DSC) defines the **calorimetric degree of conversion** $\alpha \in [0, 1]$ from the residual exotherm $\Delta H_{\text{res}}$ remaining in a processed sample relative to the total reaction enthalpy $\Delta H_{\text{total}}$ of completely uncured resin:

$$\alpha = \frac{\Delta H_{\text{total}} - \Delta H_{\text{res}}}{\Delta H_{\text{total}}} = 1 - \frac{\Delta H_{\text{res}}}{\Delta H_{\text{total}}}.$$

Reporting $\Delta H_{\text{res}} / \Delta H_{\text{total}}$ directly gives the *unreacted fraction* $1 - \alpha$, not conversion $\alpha$. Cross-link network topology raises the glass-transition temperature $T_g(\alpha)$ nonlinearly according to the empirical **DiBenedetto relation**:

$$\frac{T_g(\alpha) - T_{g0}}{T_{g\infty} - T_{g0}} = \frac{\lambda\,\alpha}{1 - (1 - \lambda)\,\alpha},$$

where $T_{g0}$ is uncured glass transition, $T_{g\infty}$ is fully reacted glass transition, and $\lambda \in (0, 1)$ is a structure ratio of segmental mobilities. Because $\lambda < 1$, the slope $dT_g / d\alpha$ steepens sharply as $\alpha \to 1$: missing the final $10\%$ of conversion can drop $T_g$ by tens of kelvins and compromise hot-wet modulus. Once $T_g(\alpha)$ rises to the local processing temperature, the matrix **vitrifies** and reaction transitions from chemical kinetics to sluggish solid-state diffusion.

Crucially, chemical conversion $\alpha$ never proves structural laminate quality. A sample with $\alpha = 0.92$ can still suffer $3\text{–}5\%$ entrapped voids, dry fiber bridging, or weak fiber–matrix sizing interfaces that slash interlaminar shear strength. This survey supplies no thermal ramp or dwell schedules; real qualification demands instrumented coupons and volumetric ultrasonic inspection.

## 2. First-principles derivations: Voigt/Reuss micromechanics and bilayer warpage

### A. Longitudinal Voigt (iso-strain) and transverse Reuss (iso-stress) stiffness bounds

Consider a void-free, perfectly bonded unidirectional composite lamina of fiber volume fraction $V_f$ and matrix volume fraction $V_m = 1 - V_f$, with longitudinal fiber modulus $E_f$, transverse fiber modulus $E_{f2}$ (equal to $E_f$ for isotropic glass fibers, much lower for anisotropic carbon fibers), and isotropic matrix modulus $E_m$.

1. **Longitudinal loading parallel to continuous fibers (Voigt upper bound):** Compatibility requires fibers and matrix to elongate together without interfacial slip ($\varepsilon_f = \varepsilon_m = \varepsilon_1$). Axial force equilibrium over unit cross-sectional area demands $\sigma_1 = V_f \sigma_f + (1 - V_f)\sigma_m$. Substituting linear Hooke's law ($\sigma_f = E_f \varepsilon_1$, $\sigma_m = E_m \varepsilon_1$) yields the exact parallel **Voigt modulus**:
   $$E_1 = \frac{\sigma_1}{\varepsilon_1} = V_f E_f + (1 - V_f) E_m.$$
2. **Transverse loading perpendicular to fibers (Reuss lower bound):** Idealizing the fibers and matrix as slabs loaded in series enforces uniform transverse stress ($\sigma_f = \sigma_m = \sigma_2$), while total transverse strain equals the volume-weighted sum of constituent strains ($\varepsilon_2 = V_f \varepsilon_f + (1 - V_f)\varepsilon_m$). Substituting $\varepsilon_f = \sigma_2 / E_{f2}$ and $\varepsilon_m = \sigma_2 / E_m$ yields the exact series **Reuss compliance and modulus**:
   $$\frac{1}{E_2} = \frac{V_f}{E_{f2}} + \frac{1 - V_f}{E_m} \implies E_2 = \left(\frac{V_f}{E_{f2}} + \frac{1 - V_f}{E_m}\right)^{-1}.$$

Notice the stark physical contrast: along the fiber axis, stiff fibers dominate $E_1$; perpendicular to the fibers, compliant resin dominates $E_2$ because the soft matrix absorbs almost all transverse deformation even at $V_f = 0.60$. Actual transverse stiffness sits above Reuss (captured semi-empirically by Halpin–Tsai models) due to 2D strain constraint, yet Reuss exposes the true matrix-dominated scaling immediately.

### B. Derivation of the $3/16$ equal-modulus bilayer warpage law

In classical laminate theory, midplane force resultants $\mathbf{N}$ and moment resultants $\mathbf{M}$ couple to midplane strains $\boldsymbol{\varepsilon}^0$ and curvatures $\boldsymbol{\kappa}$ through the $[A, B, D]$ stiffness matrices:

$$\begin{bmatrix}\mathbf{N} \\ \mathbf{M}\end{bmatrix} = \begin{bmatrix}\mathbf{A} & \mathbf{B} \\ \mathbf{B} & \mathbf{D}\end{bmatrix}\begin{bmatrix}\boldsymbol{\varepsilon}^0 \\ \boldsymbol{\kappa}\end{bmatrix}, \qquad B_{ij} = \frac{1}{2}\sum_{k=1}^{N} \bar{Q}_{ij}^{(k)}\left(z_k^2 - z_{k-1}^2\right).$$

When a layup is **symmetric** about the midplane $z = 0$ (such as $[0/90]_s$), every $+z$ ply cancels its $-z$ mirror pair, forcing $B_{ij} = 0$ and eliminating ideal in-plane-to-bending warpage.

Now consider an *unsymmetric* equal-modulus thin bilayer strip of width $b$, total thickness $h$ ($z \in [-h/2, +h/2]$), and unsupported span $L$, whose upper half ($0 < z \le h/2$) shrinks relative to its lower half ($-h/2 \le z < 0$) by net differential linear strain $\Delta\varepsilon$. Relative to the average contraction, the upper half carries free misfit $-\Delta\varepsilon / 2$ (generating internal tensile restraint $+E\Delta\varepsilon / 2$ when held flat) and the lower half carries $-E\Delta\varepsilon / 2$. Integrating this antisymmetric stress across thickness gives the internal bending moment per unit width:

$$M' = \int_0^{h/2} \left(+\frac{E\,\Delta\varepsilon}{2}\right) z\,dz + \int_{-h/2}^{0} \left(-\frac{E\,\Delta\varepsilon}{2}\right) z\,dz = 2\left(\frac{E\,\Delta\varepsilon}{2}\right)\left[\frac{z^2}{2}\right]_0^{h/2} = \frac{E\,\Delta\varepsilon\,h^2}{8}.$$

Dividing by unit-width bending rigidity $D' = E h^3 / 12$ yields constant free-strip curvature:

$$\kappa = \frac{M'}{D'} = \frac{E\,\Delta\varepsilon\,h^2 / 8}{E\,h^3 / 12} = \frac{3\,\Delta\varepsilon}{2\,h}.$$

For small deflection ($\kappa L \ll 1$), a circular arc of radius $R = 1/\kappa$ spanning chord length $L$ bows at midspan by $\delta = R - \sqrt{R^2 - (L/2)^2} \approx \frac{L^2}{8 R} = \frac{\kappa L^2}{8}$. Substituting $\kappa = \frac{3\Delta\varepsilon}{2h}$ derives the exact midspan warpage bound:

$$\delta = \frac{1}{8}\left(\frac{3\,\Delta\varepsilon}{2\,h}\right) L^2 = \frac{3\,\Delta\varepsilon\,L^2}{16\,h}.$$

The quadratic $L^2 / h$ sensitivity explains why wide, thin unsymmetric panels distort millimeters under sub-percent shrinkage gradients.

## 3. Quantitative polymer cure and laminate regime comparison

| Composite / Cure Regime | Governing Analytical Law | Dominant Physical Driver | Primary Fabrication Failure Mode |
| --- | --- | --- | --- |
| Calorimetric resin conversion | $\alpha = 1 - \Delta H_{\text{res}} / \Delta H_{\text{total}}$ | Cross-link exotherm & vitrification | Under-cured low $T_g$ or thick-section exotherm char |
| Longitudinal unidirectional ply | $E_1 = V_f E_f + (1 - V_f) E_m$ | Continuous fiber fraction & alignment | Fiber waviness microbuckling in compression |
| Transverse unidirectional ply | $E_2 = (V_f / E_{f2} + (1 - V_f)/E_m)^{-1}$ | Matrix modulus $E_m$ & fiber–matrix bond | Transverse matrix cracking & void debonding |
| Balanced symmetric layup | $B_{ij} = 0$ ($[0/90]_s$) | Midplane mirror symmetry | Tool-part thermal friction & corner spring-in |
| Unsymmetric bilayer strip | $\delta = 3\Delta\varepsilon L^2 / (16 h)$ | Differential shrinkage $\Delta\varepsilon$, aspect $L^2/h$ | Severe out-of-plane bow & assembly preload stress |

## 4. Worked synthetic examples

1. **Conversion, Voigt axial stiffness, and bilayer warpage:** Residual exotherm $\Delta H_{\text{res}} = 48\text{ J/g}$ out of $\Delta H_{\text{total}} = 400\text{ J/g}$ gives $\alpha = 1 - 48/400 = 0.88$. With $V_f = 0.60$, $E_f = 230\text{ GPa}$, and $E_m = 4\text{ GPa}$, the Voigt upper bound is $E_1 = 0.60 \times 230 + 0.40 \times 4 = 139.6\text{ GPa}$. For an unsymmetric equal-modulus strip ($\Delta\varepsilon = 0.004$, $L = 100\text{ mm}$, $h = 2.0\text{ mm}$), $\delta = (3 \times 0.004 \times 100^2) / (16 \times 2.0) = 120 / 32 = 3.75\text{ mm}$ (omitting $3/16$ gives $20.0\text{ mm}$).
2. **Transverse Reuss stiffness lower bound:** Consider a fictional unidirectional ply with $V_f = 0.60$, transverse fiber modulus $E_{f2} = 24\text{ GPa}$, and matrix modulus $E_m = 4.0\text{ GPa}$:
   $$\frac{1}{E_2} = \frac{0.60}{24} + \frac{0.40}{4.0} = 0.025 + 0.100 = 0.125\text{ GPa}^{-1} \implies E_2 = 8.0\text{ GPa}.$$
   Mistakenly applying the Voigt linear average yields $0.60 \times 24 + 0.40 \times 4.0 = 16.0\text{ GPa}$—overpredicting transverse compliance resistance by $100\%$.

## 5. Fabrication failure modes and model-boundary limits

1. **Voids and resin-rich pockets:** Even $2\text{–}3\%$ void volume degrades interlaminar shear and compressive strength drastically despite high DSC conversion $\alpha$.
2. **Corner spring-in on symmetric laminates:** Even when $B_{ij} = 0$ eliminates flat-plate warpage, anisotropic through-thickness versus in-plane thermal contraction closes curved L-bracket angles ($\Delta\theta = \theta(\alpha_{\text{in}} - \alpha_{\text{th}})\Delta T$), requiring tooling compensation evidence.
3. **Thick-section exotherm runaway:** Thick thermoset stacks conduct reaction heat out slowly, driving core temperatures above matrix degradation limits while thin flanges under-cure.
4. **Non-operational boundary:** No autoclave pressure, ramp rate, dwell duration, vacuum-bag recipe, or named authorized human release is supplied by these screening bounds.

## 6. Scope and sources

Comparator context is linked from [MIT OCW 3.063 Polymer Physics](https://ocw.mit.edu/courses/3-063-polymer-physics-spring-2007/pages/syllabus/) and [MIT OCW 3.11 Mechanics of Materials](https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/pages/syllabus/) without importing course schedules, labs, or processing parameters. This package remains partial, unreviewed, and formative-only.
