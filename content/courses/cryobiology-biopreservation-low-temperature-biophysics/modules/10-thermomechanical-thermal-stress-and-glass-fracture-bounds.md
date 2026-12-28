# Thermo-Mechanical Stress, Differential Thermal Contraction & Vitrified-Glass Fracture Bounds Near $T_g$

## Learning aims

Eliminating every ice crystal through vitrification (Module 8) and outrunning devitrification via nanowarming (Module 9) still leaves a dramatic macroscopic failure mode capable of shattering an entire centimeter-scale glassy sample with an audible snap: **thermo-mechanical fracture**! Above the glass transition $T_g$, vitrification cocktails behave as viscous liquids whose Maxwell viscoelastic relaxation time $\tau_{\mathrm{rel}} = \eta / G$ lets internal shear stresses dissipate harmlessly in milliseconds. The instant temperature crosses **below $T_g$**, however, viscosity shoots past $10^{12}\ \mathrm{Pa\cdot s}$, locking the amorphous solution into a **brittle elastic solid** whose tensile strength ($\sigma_{\mathrm{lim}} \approx 3\text{–}4\ \mathrm{MPa}$) and fracture toughness ($K_{Ic} \approx 0.10\text{–}0.15\ \mathrm{MPa}\sqrt{\mathrm{m}}$) are roughly five times lower than ordinary window glass!

This module develops the solid-mechanics and fracture bounds governing cryogenic glass integrity: linear elastic **biaxial and uniaxial thermal stresses** ($\sigma_{\mathrm{th}} = E\alpha_T \Delta T / (1 - \nu)$), the **steady parabolic center-to-wall temperature gradient** $\Delta T_{\mathrm{cw}} = B a^2 / (2\alpha_{\mathrm{th}})$ inside a cooled or warmed vitrified slab, the resulting **maximum crack-free cooling rate** $B_{\max}$ scaling inversely as $a^{-2}$, **linear-elastic fracture mechanics (LEFM)** critical surface flaw size $a_c = (1/\pi)(K_{Ic}/(Y\sigma))^2$, container-wall differential thermal-expansion mismatch, and **annealing holds just above $T_g$** that drain locked-in stress before brittle descent to $77\ \mathrm{K}$.

Every elastic modulus, fracture toughness, and slab geometry in this lesson is a `synthetic-original` computational teaching model authored for an AI-assisted personal hobby and learning STEM project. It is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical, carrying zero clinical preservation, human organ/tissue-banking, or FDA/AATB certification claims.

## Why glasses crack below $T_g$ and survive rapid cooling above $T_g$

Cooling a vitrifiable construct involves two radically different mechanical regimes separated by the glass transition temperature $T_g$ ($\approx 145\text{–}150\ \mathrm{K}$):

1. **Liquid-viscoelastic regime ($T > T_g$):** Here cooling must be *fast* ($B > \mathrm{CCR}$) to outrun ice crystallization, inevitably creating spatial temperature differences across the slab. Yet because viscosity $\eta(T)$ remains low enough for viscous molecular flow ($\tau_{\mathrm{rel}} = \eta / G \ll \text{cooling time}$), thermal contraction strains relax continuously without accumulating permanent elastic tension!
2. **Brittle elastic glassy regime ($T < T_g$):** Once the sample vitrifies below $T_g$, ice crystallization is already kinetically frozen out (Module 8)—so fast cooling is *no longer needed*! Unfortunately, continuing rapid plunging straight from $T_g$ ($148\ \mathrm{K}$) down to liquid nitrogen ($77\ \mathrm{K}$) creates huge temperature differences across a brittle solid with linear thermal expansion coefficient $\alpha_T \approx 1.0 \times 10^{-4}\ \mathrm{K}^{-1}$ (nearly $20\times$ higher than borosilicate glass!). While the colder outer crust tries to shrink faster than the warmer core, tensile stress concentrates at the surface during cooling (and inside the core during rapid surface warming), snapping cracks straight through the sample!

That physical asymmetry inspires **two-stage annealed vitrification**: cool *rapidly* from $T_m$ down to just above $T_g$ ($T_g + 5\ \mathrm{K}$), pause briefly to let temperature equilibrate and viscoelastic stresses relax completely, and then cool *gently* ($1\text{–}5\ \mathrm{K/min}$) from $T_g$ down to storage temperature ($77\text{–}125\ \mathrm{K}$)!

## Derivation: thermal stress, parabolic slab gradient, $B_{\max}$, and LEFM crack depth

Consider a brittle vitrified solid below $T_g$ with Young's modulus $E$, Poisson's ratio $\nu$, and linear thermal expansion coefficient $\alpha_T$ subjected to an unaccommodated thermal strain $\varepsilon_{\mathrm{th}} = \alpha_T\,\Delta T$. Under full **uniaxial constraint** (one axis clamped, perpendicular axes free to contract), Hooke's law yields $\sigma_{\mathrm{uni}} = E\,\alpha_T\,\Delta T$. Under full **biaxial in-plane constraint** (such as a chilled thin surface crust bonded onto a warmer rigid core, where $\varepsilon_{xx} = \varepsilon_{yy} = -\alpha_T\Delta T$ and out-of-plane stress $\sigma_{zz} = 0$), plane-stress Hooke's law yields the **biaxial constrained thermal stress**:

$$
\varepsilon_{xx} = \frac{1}{E}(\sigma_{xx} - \nu\sigma_{yy}) = \frac{1 - \nu}{E}\sigma_{\mathrm{th}} \implies \sigma_{\mathrm{th}} = \frac{E\,\alpha_T\,\Delta T}{1 - \nu}.
$$

Now connect $\Delta T$ directly to cooling rate $B$ ($\mathrm{K/s}$) inside a planar symmetric slab occupying $-a \le x \le +a$ (half-thickness $a$, thermal diffusivity $\alpha_{\mathrm{th}}$) undergoing steady cooling ($\partial T / \partial t = -B$ everywhere). The 1D heat equation simplifies to an elementary second-order ODE:

$$
\alpha_{\mathrm{th}}\,\frac{d^2 T}{dx^2} = -B \implies T(x) - T_{\mathrm{wall}} = \frac{B}{2\,\alpha_{\mathrm{th}}}\bigl(a^2 - x^2\bigr).
$$

Evaluating at the centerline ($x = 0$) yields the **steady parabolic center-to-wall temperature difference**:

$$
\Delta T_{\mathrm{cw}} = T(0) - T(a) = \frac{B\,a^2}{2\,\alpha_{\mathrm{th}}}.
$$

What is the peak tensile thermal stress at the cooled outer wall ($x = \pm a$) of a *traction-free* unbonded slab? Because the slab is free to contract overall at its spatial mean temperature $\bar{T} = T_{\mathrm{wall}} + \frac{2}{3}\Delta T_{\mathrm{cw}}$ (since $\frac{1}{a}\int_0^a (1 - x^2/a^2)\,dx = 2/3$), the effective constrained temperature deficit at the outer wall equals $\bar{T} - T_{\mathrm{wall}} = \frac{2}{3}\Delta T_{\mathrm{cw}} = B a^2 / (3\alpha_{\mathrm{th}})$! Substituting into the biaxial stress formula yields the **peak free-slab thermal stress** and the **maximum crack-free cooling rate $B_{\max}$** against brittle tensile limit $\sigma_{\mathrm{lim}}$:

$$
\sigma_{\max} = \frac{E\,\alpha_T}{1 - \nu}\left(\frac{2}{3}\Delta T_{\mathrm{cw}}\right) = \frac{E\,\alpha_T\,B\,a^2}{3(1 - \nu)\,\alpha_{\mathrm{th}}},
$$

$$
B_{\max}\,(\mathrm{K/s}) = \frac{3(1 - \nu)\,\alpha_{\mathrm{th}}\,\sigma_{\mathrm{lim}}}{E\,\alpha_T\,a^2}, \qquad B_{\max}\,(\mathrm{K/min}) = 60\,B_{\max}(\mathrm{K/s}).
$$

Stare at the $a^{-2}$ denominator! Doubling vitrified slab half-thickness ($a \to 2a$) cuts the crack-free cooling rate ceiling **$4$-fold**—and raising cooling rate above $B_{\max}$ launches brittle fracture!

Even if a glass is cooled infinitely slowly ($\Delta T_{\mathrm{cw}} \to 0$), **container-wall thermal expansion mismatch** can STILL shatter it! If vitrified CPA ($\alpha_{\mathrm{CPA}} \approx 1.05 \times 10^{-4}\ \mathrm{K}^{-1}$) adheres rigidly to a borosilicate glass vial ($\alpha_{\mathrm{vial}} \approx 5.0 \times 10^{-6}\ \mathrm{K}^{-1}$) while cooling $\Delta T$ below $T_g$, differential contraction generates huge uniaxial tensile mismatch stress:

$$
\sigma_{\mathrm{mismatch}} = E\,\bigl(\alpha_{\mathrm{CPA}} - \alpha_{\mathrm{vial}}\bigr)\,\Delta T,
$$

explaining why flexible polymer bags or non-wetting hydrophobic coatings dramatically outperform rigid glass vials in vitrification storage!

Finally, linear-elastic fracture mechanics (LEFM) links applied tensile stress $\sigma$ and glass Mode-I fracture toughness $K_{Ic}$ to the **critical surface crack depth $a_c$** (with dimensionless edge-crack geometry factor $Y \approx 1.12$) above which catastrophic brittle cleavage propagates at acoustic speed:

$$
K_I = Y\,\sigma\sqrt{\pi\,a} = K_{Ic} \implies a_c = \frac{1}{\pi}\left(\frac{K_{Ic}}{Y\,\sigma}\right)^2.
$$

Tiny sub-millimeter scratches, entrapped gas microbubbles, or crystallite inclusions exceeding $a_c$ act as lethal stress concentrators!

## Fully worked example

Evaluate five thermo-mechanical stress and glass fracture benchmarks on a synthetic vitrified aqueous CPA glass ($E = 3000\ \mathrm{MPa}$, $\alpha_T = 1.00 \times 10^{-4}\ \mathrm{K}^{-1}$, $\nu = 0.250$, $\alpha_{\mathrm{th}} = 5.00 \times 10^{-7}\ \mathrm{m^2/s}$, $\sigma_{\mathrm{lim}} = 3.20\ \mathrm{MPa}$, $K_{Ic} = 0.120\ \mathrm{MPa}\sqrt{\mathrm{m}}$, $Y = 1.12$):

1. **Constrained biaxial thermal stress $\sigma_{\mathrm{th}}$ for $\Delta T = 15.0\ \mathrm{K}$ vs. $\Delta T = 25.0\ \mathrm{K}$:**
   At $\Delta T = 15.0\ \mathrm{K}$:
   $$
   \sigma_{\mathrm{th}}(15.0\ \mathrm{K}) = \frac{(3000\ \mathrm{MPa})(1.00 \times 10^{-4}\ \mathrm{K}^{-1})(15.0\ \mathrm{K})}{1 - 0.250} = \frac{4.500}{0.750} = 6.00\ \mathrm{MPa}.
   $$
   Raising the thermal gradient to $\Delta T = 25.0\ \mathrm{K}$ boosts biaxial stress linearly to $\sigma_{\mathrm{th}}(25.0\ \mathrm{K}) = 10.00\ \mathrm{MPa}$—over three times the $3.20\ \mathrm{MPa}$ brittle tensile limit!

2. **Steady parabolic center-to-wall temperature difference $\Delta T_{\mathrm{cw}}$ ($a = 5.00\ \mathrm{mm} = 0.00500\ \mathrm{m}$, $B = 0.400\ \mathrm{K/s}$):**
   $$
   \Delta T_{\mathrm{cw}} = \frac{(0.400)(0.00500)^2}{2(5.00 \times 10^{-7})} = \frac{1.000 \times 10^{-5}}{1.000 \times 10^{-6}} = 10.00\ \mathrm{K}.
   $$

3. **LEFM critical surface crack depth $a_c$ at tensile stress $\sigma = 3.20\ \mathrm{MPa}$ ($K_{Ic} = 0.120\ \mathrm{MPa}\sqrt{\mathrm{m}}$, $Y = 1.12$):**
   $$
   a_c = \frac{1}{\pi}\left(\frac{0.120}{(1.12)(3.20)}\right)^2 = \frac{1}{\pi}(0.033482)^2 = 3.568 \times 10^{-4}\ \mathrm{m} = 0.357\ \mathrm{mm}.
   $$
   Any microscopic bubble or ice inclusion just $0.36\ \mathrm{mm}$ wide triggers instant brittle fracture at $3.20\ \mathrm{MPa}$!

4. **Maximum crack-free cooling rate $B_{\max}$ for a free vitrified slab of half-thickness $a = 4.00\ \mathrm{mm}$ ($\sigma_{\mathrm{lim}} = 3.20\ \mathrm{MPa}$):**
   $$
   B_{\max}(\mathrm{K/s}) = \frac{3(0.750)(5.00 \times 10^{-7})(3.20)}{(3000)(1.00 \times 10^{-4})(0.00400)^2} = \frac{3.600 \times 10^{-6}}{4.800 \times 10^{-6}} = 0.750\ \mathrm{K/s},
   $$
   $$
   B_{\max}(\mathrm{K/min}) = 60(0.750) = 45.0\ \mathrm{K/min}.
   $$

5. **Rigid glass-vial thermal expansion mismatch audit ($\alpha_{\mathrm{CPA}} = 1.05 \times 10^{-4}\ \mathrm{K}^{-1}$, $\alpha_{\mathrm{vial}} = 5.0 \times 10^{-6}\ \mathrm{K}^{-1}$, $\Delta T = 50.0\ \mathrm{K}$ below $T_g$):**
   Differential expansion is $\Delta\alpha = 1.00 \times 10^{-4}\ \mathrm{K}^{-1}$, yielding uniaxial wall-adhesion mismatch stress:
   $$
   \sigma_{\mathrm{mismatch}} = (3000\ \mathrm{MPa})(1.00 \times 10^{-4}\ \mathrm{K}^{-1})(50.0\ \mathrm{K}) = 15.00\ \mathrm{MPa},
   $$
   nearly five times above glass tensile strength—demonstrating why compliant containers and stress-relaxation annealing just above $T_g$ are essential!

## Regimes and model breakdown

Three realistic mechanics phenomena extend our linear elastic slab screening formulas:

- **Viscoelastic Maxwell/KWW stress memory across the $T_g$ transition band:** The glass transition is not an infinitely sharp cliff; structural relaxation spans a $15\text{–}25\ \mathrm{K}$ viscoelastic zone where partial stress relaxation competes against rising modulus $E(T)$ during cooling.
- **Partial-crystallization composite toughness:** Tiny dispersed devitrified ice pockets alter both local $\alpha_T$ and elastic modulus sharply, acting as internal mismatch stress concentrators that drop macroscopic fracture toughness well below pure glass $K_{Ic}$.
- **Weibull probabilistic volume scaling of brittle strength:** Like ceramics, brittle glasses fail at their largest randomly distributed flaw, so larger-volume constructs have statistically lower mean fracture strength than tiny straws.

All elastic constants, fracture toughness values, and slab cooling limits in this lesson are `synthetic-original` computational teaching models belonging to an AI-assisted personal hobby and learning STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical vitrification, human organ preservation, or FDA/AATB certification claims.
