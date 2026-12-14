# Polymer cure conversion, shrinkage warpage and laminate stiffness bounds

**Status:** Original reading in partial Materials Engineering for Fabrication 0.3.0; unreviewed and formative-only. All resins, fibers, laminates, scans and deflections are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No oven/autoclave time-temperature schedules, bag consumables, standard-specific compliance or production release is supplied.

## Learning objectives

1. Compute calorimetric degree of conversion ($\alpha = 1 - \Delta H_{\text{res}} / \Delta H_{\text{total}}$) and distinguish chemical conversion from void-free structural consolidation.
2. Bound directional laminate stiffness using Voigt longitudinal ($E_1$) and Reuss transverse ($E_2$) rule-of-mixtures limits while preserving fiber-waviness and interfacial assumptions.
3. Evaluate differential cure-shrinkage warpage sensitivity in symmetric versus unsymmetric layups using a declared thin-strip curvature bound.

## Calorimetric degree of conversion and consolidation limits

Thermoset matrices used in structural composites and encapsulated assemblies cross-link exothermically from liquid oligomers into a glassy three-dimensional network. In analytical design review, residual reaction enthalpy $\Delta H_{\text{res}}$ measured after processing relative to total uncured reaction enthalpy $\Delta H_{\text{total}}$ defines the calorimetric degree of conversion $\alpha$:

> Degree of conversion: `α = 1 − (ΔH_res / ΔH_total)`

Here $\alpha = 0$ corresponds to completely unreacted resin and $\alpha = 1$ corresponds to complete consumption of calorimetrically detectable reactive groups. For a fictional epoxy matrix with $\Delta H_{\text{total}} = 400\text{ J/g}$ and measured residual enthalpy $\Delta H_{\text{res}} = 48\text{ J/g}$:

> `α = 1 − (48 / 400) = 1 − 0.12 = 0.88` (88% conversion)

Reporting $\Delta H_{\text{res}} / \Delta H_{\text{total}} = 0.12$ directly confuses the *unreacted fraction* with conversion $\alpha$. In an alternate synthetic scan with $\Delta H_{\text{total}} = 360\text{ J/g}$ and $\Delta H_{\text{res}} = 54\text{ J/g}$, $\alpha = 1 - 54/360 = 0.85$.

High calorimetric conversion is necessary for matrix glass-transition development and chemical resistance, yet it never suffices for structural readiness. An under-consolidated laminate with 4% entrapped voids, dry fiber bridging or contaminated ply interfaces can still measure $\alpha = 0.92$ in a small resin sample while losing interlaminar shear strength. Moreover, vitrification slows diffusion-controlled cross-linking, so thin and thick sections of the same part can exhibit spatially varying $\alpha$ and exotherm gradients. This course states no processing time-temperature schedules; real thermal-cycle qualification requires instrumented coupon and destructive/NDE evidence.

## Rule-of-mixtures bounds on composite laminate stiffness

Continuous-fiber plies are strongly anisotropic: axial stiffness along the fiber axis approaches a parallel iso-strain (Voigt) average, whereas transverse and shear stiffnesses are matrix-dominated and closer to a series iso-stress (Reuss) bound. For fiber volume fraction $V_f$, fiber modulus $E_f$ and matrix modulus $E_m$:

> Longitudinal Voigt upper bound: `E_1 = V_f × E_f + (1 − V_f) × E_m`

> Transverse Reuss lower bound: `E_2 = 1 / [ (V_f / E_f) + ((1 − V_f) / E_m) ]`

For a fictional carbon-polymer ply with $V_f = 0.60$, $E_f = 230\text{ GPa}$ and $E_m = 4\text{ GPa}$:

> `E_1 = 0.60 × 230 + 0.40 × 4 = 138 + 1.6 = 139.6 GPa`

Applying the harmonic Reuss expression to the fiber axis gives only $\sim 9.75\text{ GPa}$, severely underpredicting axial stiffness because fibers and matrix share strain rather than stress along the 1-direction. In an alternate synthetic ply with $V_f = 0.55$, $E_f = 240\text{ GPa}$ and $E_m = 3.5\text{ GPa}$, $E_1 = 0.55 \times 240 + 0.45 \times 3.5 = 133.575\text{ GPa}$.

In classical laminate theory, balanced symmetric stacking sequences (such as $[0/90]_s$) eliminate extension–bending coupling ($B_{ij} = 0$) and lower effective axial modulus relative to unidirectional plies because off-axis plies contribute mostly transverse stiffness. Furthermore, $E_1$ assumes straight, perfectly aligned, void-free fibers with complete interfacial load transfer. Fiber waviness, resin-rich pockets or matrix microcracking push measured coupon stiffness below the Voigt idealization, especially in compression where fiber microbuckling governs failure.

## Differential shrinkage warpage in unsymmetric versus symmetric strips

Cross-linking polymerization reduces free volume, creating chemical cure shrinkage alongside thermal contraction upon cooling. When ply orientations or resin-rich layers create a through-thickness mismatch in linear shrinkage strain $\Delta \varepsilon$, an unconstrained laminate develops internal bending moments unless the layup is symmetric about its midplane ($B_{ij} = 0$).

To quantify sensitivity without full tensor laminate software, consider a declared simplified equal-modulus thin-bilayer strip model of total thickness $h$ and unsupported span $L$ experiencing differential linear shrinkage strain $\Delta \varepsilon$ between its upper and lower halves:

> Midspan warpage deflection bound: `δ = (3 × Δε × L²) / (16 × h)`

For a fictional unsymmetric strip with $\Delta \varepsilon = 0.004$, span $L = 100\text{ mm}$ and total thickness $h = 2.0\text{ mm}$:

> `δ = (3 × 0.004 × 100²) / (16 × 2.0) = 120 / 32 = 3.75 mm`

Omitting the geometric prefactor $3/16$ and computing $\Delta \varepsilon L^2 / h = 20.0\text{ mm}$ overstates free bilayer deflection by more than fivefold. In an alternate synthetic strip with $\Delta \varepsilon = 0.003$, $L = 120\text{ mm}$ and $h = 1.5\text{ mm}$, $\delta = (3 \times 0.003 \times 14{,}400) / (16 \times 1.5) = 129.6 / 24 = 5.4\text{ mm}$.

Notice the strong quadratic scaling with span $L^2$ and inverse scaling with thickness $h$: thin, wide asymmetric panels distort dramatically under tiny shrinkage mismatches. Balancing and symmetrizing ply stacks eliminates ideal midplane coupling ($B_{ij} = 0$), though tool-part thermal friction, resin bleed gradients and spring-in at curved corners can still warp nominally symmetric parts.

## Common mistakes and review boundaries

Do not report residual unreacted fraction $\Delta H_{\text{res}}/\Delta H_{\text{total}}$ as conversion $\alpha$, apply the Reuss lower bound to axial fiber-direction stiffness, or assume zero warpage on asymmetric or corner-radiused parts without dimensional inspection. Comparator context is linked from [MIT OCW 3.063 Polymer Physics](https://ocw.mit.edu/courses/3-063-polymer-physics-spring-2007/pages/syllabus/) and [MIT OCW 3.11 Mechanics of Materials](https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/pages/syllabus/) without importing course schedules, labs or processing parameters.
