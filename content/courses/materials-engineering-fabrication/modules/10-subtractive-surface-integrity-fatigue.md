# Subtractive mechanics, surface-integrity geometry and fatigue-notch sensitivity

**Status:** Original reading in partial Materials Engineering for Fabrication 0.3.0; unreviewed and formative-only. All cutting forces, tool radii, surface geometries, notch factors and materials are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No machine speeds, feeds, toolpaths, coolant recipes, standard-specific compliance or production release is supplied.

## Learning objectives

1. Decompose orthogonal cutting forces onto the shear plane ($F_s = F_c \cos\phi - F_t \sin\phi$) for mechanistic force-balance review without prescribing spindle speeds or feed rates.
2. Compute idealized geometric cusp height ($h_{\text{cusp}} = s^2 / (8 R)$) and explain why kinematic roughness is only a lower-bound geometric envelope.
3. Calculate fatigue notch factor ($K_f = 1 + q(K_t - 1)$) and relate subsurface residual stress, microcracks and surface finish to cyclic life risk.

## Mechanistic cutting-force decomposition without machine settings

Material removal by single-point or multi-tooth cutting concentrates intense plastic shear along a primary shear zone inclined at shear angle $\phi$ to the cutting velocity vector. In Merchant’s classic two-dimensional orthogonal cutting model, a dynamometer measures two orthogonal force components: the cutting force $F_c$ parallel to tool travel and the thrust force $F_t$ perpendicular to the finished surface. Projecting the resultant force vector onto the shear plane yields the shear force $F_s$:

> Shear-plane force component: `F_s = F_c × cos(φ) − F_t × sin(φ)`

Notice the minus sign: while $F_c \cos\phi$ drives shear along the plane, the thrust component $F_t \sin\phi$ opposes motion along the upward-inclined shear plane and instead increases normal compressive stress across it.

For a fictional dynamometer record with $F_c = 800\text{ N}$, $F_t = 300\text{ N}$ and shear angle $\phi$ satisfying $\cos\phi = 0.8$ and $\sin\phi = 0.6$:

> `F_s = 800 × 0.8 − 300 × 0.6 = 640 − 180 = 460 N`

Adding $F_t \sin\phi$ ($640 + 180 = 820\text{ N}$) violates vector projection and overestimates shear work. In an alternate synthetic case with $F_c = 950\text{ N}$, $F_t = 400\text{ N}$, $\cos\phi = 0.8$ and $\sin\phi = 0.6$, $F_s = 950(0.8) - 400(0.6) = 760 - 240 = 520\text{ N}$.

In design review, mechanistic force ratios matter because excessive thrust $F_t$ relative to part wall stiffness deflects thin ribs, causes dimensional taper and induces chatter, while high cutting energy raises surface temperatures that can alter near-surface microstructure. This model provides force-balance intuition only; it supplies no cutting velocities, chip loads, tool geometries or machine-control commands.

## Kinematic cusp height and surface-integrity limits

When a round-nosed cutter or ball-end profile of radius $R$ traverses adjacent passes separated by geometric stepover spacing $s$ (with $s \ll R$), circular arcs intersect to leave periodic ridges called cusps or scallops. Approximating each circular arc near its trough by a parabola $y \approx x^2 / (2R)$ evaluated at $x = s/2$ gives the theoretical kinematic cusp height:

> Idealized kinematic cusp height: `h_cusp = s² / (8 × R)`

For a fictional radius $R = 5.0\text{ mm}$ and geometric spacing $s = 0.40\text{ mm}$:

> `h_cusp = 0.40² / (8 × 5.0) = 0.16 / 40 = 0.004 mm = 4.0 μm`

Forgetting the factor of 8 and dividing $s^2 / R$ yields $32\ \mu\text{m}$, an eightfold overestimate. In an alternate geometry with $R = 4.0\text{ mm}$ and $s = 0.48\text{ mm}$, $h_{\text{cusp}} = 0.48^2 / (8 \times 4.0) = 0.2304 / 32 = 0.0072\text{ mm} = 7.2\ \mu\text{m}$.

Crucially, $h_{\text{cusp}}$ is an *optimistic geometric lower bound*. Real machined surfaces exhibit additional roughness from spindle runout, tool deflection, vibration chatter, built-up edge tearing and grain pullout. More importantly, profilometer $R_a$ alone captures only surface topography, never **surface integrity**. Two parts with identical $R_a = 1.6\ \mu\text{m}$ can behave completely differently in fatigue if one retains beneficial compressive residual stress from controlled finishing while the other suffers abusive thermal-damage tensile residual stress, recast white layers or subsurface microcracks (common risks in aggressive grinding or thermal EDM routes).

## Fatigue notch sensitivity and stress-concentration knockdown

Surface scratches, fillet transitions and machining cusps act as geometric stress risers quantified by the theoretical elastic stress concentration factor $K_t = \sigma_{\max} / \sigma_{\text{nom}}$. Under cyclic loading, however, localized plastic blunting and finite material-microstructure grain length scales often make the observed endurance-limit knockdown factor $K_f$ smaller than $K_t$ (or approaching $K_t$ in very brittle or high-strength alloys). The standard empirical Neuber/Peterson parameterization relates them via material notch sensitivity $q \in [0, 1]$:

> Fatigue notch factor: `K_f = 1 + q × (K_t − 1)`

When $q = 0$, the notch produces no fatigue knockdown ($K_f = 1$); when $q = 1$, full elastic stress concentration applies ($K_f = K_t$). For a fictional fillet with $K_t = 2.6$ and synthetic notch sensitivity $q = 0.75$:

> `K_f = 1 + 0.75 × (2.6 − 1) = 1 + 0.75 × 1.6 = 2.2`

Multiplying $q \times K_t$ directly ($0.75 \times 2.6 = 1.95$) violates the $q \to 0 \implies K_f = 1$ boundary condition. In an alternate synthetic geometry with $K_t = 3.0$ and $q = 0.65$, $K_f = 1 + 0.65 \times (3.0 - 1) = 2.3$.

In design review, $K_f$ scales down nominal endurance strength ($\sigma_{e,\text{notched}} = \sigma_{e,\text{smooth}} / K_f$) only if surface integrity is otherwise neutral. Tensile residual stresses from thermal abuse, corrosive pits or undetected microcracks shift mean stress upward and bypass $K_f$ estimates, requiring physical coupon fatigue testing and surface-integrity audit evidence before claiming cyclic life capability.

## Common mistakes and review boundaries

Do not add $F_t \sin\phi$ in shear-plane force decomposition, omit the factor of 8 in cusp geometry, multiply $q$ by $K_t$ instead of $(K_t - 1)$, or treat profilometer $R_a$ as proof of subsurface fatigue integrity. Comparator context is linked from [MIT OCW 2.002 Mechanics and Materials II](https://ocw.mit.edu/courses/2-002-mechanics-and-materials-ii-spring-2004/pages/syllabus/) and [MIT OCW 3.11 Mechanics of Materials](https://ocw.mit.edu/courses/3-11-mechanics-of-materials-fall-1999/pages/syllabus/) without importing lectures, labs or machine-control instructions.
