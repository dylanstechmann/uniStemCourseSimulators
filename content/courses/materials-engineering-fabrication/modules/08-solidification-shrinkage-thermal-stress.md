# Solidification, casting shrinkage and thermal-mismatch stress

**Status:** Original reading in partial Materials Engineering for Fabrication 0.4.0; unreviewed and formative-only. All alloys, molds, castings, thermal excursions, and stress values are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No pouring temperatures, feeds/speeds, mold preheat recipes, gating schematics, standard-specific compliance, or production release is supplied.

## Learning objectives

1. Derive Chvorinov's solidification-time scaling law ($t_s = B(V/A)^2$) from one-dimensional semi-infinite mold conduction and evaluate directional riser-feeding hierarchies without fabricating pouring recipes.
2. Derive linearized isotropic pattern shrinkage allowances ($L_{\text{pattern}} = L_{\text{part}}(1 + \beta_V / 3)$) from volumetric contraction geometry while separating liquid feeding demand from solid-state dimensional shrinkage.
3. Derive uniaxial and biaxial plane-stress constrained thermoelastic mismatch bounds while identifying yield truncation, creep relaxation, and interfacial debonding boundaries.

## 1. First-principles derivation of Chvorinov's solidification law

When molten metal freezes inside an insulating sand or ceramic investment mold, latent heat of fusion $L_f$ and superheat $c_p \Delta T_{\text{sh}}$ must conduct outward through the mold wall. Model the mold wall as a semi-infinite medium ($x \ge 0$) initially at uniform temperature $T_0$, whose mold–metal interface ($x = 0$) jumps instantly to constant solidification temperature $T_m$ for $t > 0$ (assuming negligible interfacial contact resistance, i.e., large Biot number $\text{Bi} \gg 1$, and pure-metal or narrow-freezing-range solidification). Temperature $T(x, t)$ inside the mold obeys the one-dimensional heat diffusion equation:

$$\frac{\partial T}{\partial t} = \alpha_m \frac{\partial^2 T}{\partial x^2}, \qquad \alpha_m = \frac{k_m}{\rho_m c_m},$$

where $k_m$, $\rho_m$, $c_m$, and $\alpha_m$ are mold thermal conductivity, density, specific heat, and thermal diffusivity. Introducing the Boltzmann similarity variable $\eta = \frac{x}{2\sqrt{\alpha_m t}}$ yields the classical error-function profile:

$$T(x, t) = T_0 + (T_m - T_0)\operatorname{erfc}\!\left(\frac{x}{2\sqrt{\alpha_m t}}\right).$$

Applying Fourier's law at $x = 0$ gives the transient heat flux leaving the casting surface:

$$q''(t) = -k_m \left.\frac{\partial T}{\partial x}\right|_{x=0} = \frac{k_m\,(T_m - T_0)}{\sqrt{\pi\,\alpha_m\,t}}.$$

Integrating the heat extracted over cooling surface area $A$ from $t = 0$ to complete solidification time $t_s$ and equating it to total solidification enthalpy $\rho_s V H_{\text{eff}}$ (where $H_{\text{eff}} = L_f + c_p \Delta T_{\text{sh}}$ and $\rho_s$ is metal density):

$$Q_{\text{extracted}} = A \int_0^{t_s} \frac{k_m (T_m - T_0)}{\sqrt{\pi \alpha_m}}\,t^{-1/2}\,dt = \frac{2 A k_m (T_m - T_0)}{\sqrt{\pi \alpha_m}}\sqrt{t_s} = \rho_s V H_{\text{eff}}.$$

Squaring both sides isolates $t_s$ and derives **Chvorinov's rule** directly from Fourier heat transport:

$$t_s = \underbrace{\frac{\pi}{4}\left(\frac{\rho_s H_{\text{eff}}}{T_m - T_0}\right)^2 \frac{1}{k_m \rho_m c_m}}_{B}\left(\frac{V}{A}\right)^2 = B\,M^2, \qquad M = \frac{V}{A}.$$

This derivation proves *both* why the classical insulating-mold exponent equals $n = 2$ (from $\int t^{-1/2}\,dt \propto t^{1/2}$ squared) and why the lumped mold constant $B$ ($\text{min/cm}^2$) varies inversely with mold heat-extraction capacity $k_m \rho_m c_m$. For directional solidification, a feeder riser must freeze *after* the casting section it feeds: $M_{\text{riser}} > M_{\text{casting}}$ (commonly screened at $M_{\text{riser}} \ge 1.2\,M_{\text{casting}}$), and every connecting neck along the feed path must stay molten throughout solidification.

## 2. Volumetric contraction versus linearized pattern allowance

Solidifying alloys contract through three physically separate stages: (1) liquid cooling to the liquidus, (2) liquid-to-solid freezing contraction (typically $3\text{–}7\%$ by volume in metals, except gray cast iron graphite expansion), and (3) solid-state thermal contraction down to ambient temperature. Stages 1 and 2 require molten riser feeding; failing to feed them leaves internal shrinkage pipes, centerline porosity, or surface sinks. Stage 3 occurs after a rigid solid skeleton forms and governs final external part dimensions.

Let a solid body undergo small isotropic solid-state volumetric contraction fraction $\beta_V = \Delta V / V \ll 1$. For a cube of final edge $L_{\text{part}}$ expanded back to pattern span $L_{\text{pattern}} = L_{\text{part}}(1 + \beta_L)$, volume scaling gives:

$$(1 + \beta_L)^3 = 1 + 3\beta_L + 3\beta_L^2 + \beta_L^3 = 1 + \beta_V.$$

Dropping higher-order terms ($\beta_L^2, \beta_L^3 \ll \beta_L$) yields the exact linearized linear shrinkage fraction $\beta_L \approx \beta_V / 3$ and pattern span:

$$L_{\text{pattern}} = L_{\text{part}}\left(1 + \frac{\beta_V}{3}\right).$$

Applying $\beta_V$ directly to a linear span overcompensates by a factor of three. Exact cubic inversion $(1 + \beta_V)^{1/3} - 1$ differs from $\beta_V / 3$ by roughly $-\beta_V^2 / 9$ (only $-0.04\%$ at $\beta_V = 0.06$), well within linearization accuracy, whereas mechanical restraint from rigid sand cores often causes far larger anisotropic distortion.

## 3. Constrained thermoelastic mismatch stress: uniaxial versus biaxial bounds

When two bonded solids—or a solidified outer shell and hotter inner core, or a thin ceramic coating on a metallic substrate—cool by $\Delta T$ while prevented from freely contracting differentially, total strain compatibility enforces $\varepsilon_{\text{el},1} + \alpha_1 \Delta T = \varepsilon_{\text{el},2} + \alpha_2 \Delta T$.

1. **One-dimensional (uniaxial) rigid-constraint bound:** With effective axial modulus $E_{\text{eff}}$ resisting mismatch strain $\Delta\varepsilon_{\text{th}} = |\alpha_1 - \alpha_2|\,\Delta T$, Hooke's law gives:
   $$\sigma_{\text{th,1D}} = E_{\text{eff}}\,|\alpha_1 - \alpha_2|\,\Delta T.$$
2. **Two-dimensional (biaxial plane-stress) coating/cladding bound:** Consider a thin isotropic film or cladding ($E_f, \nu_f, \alpha_f$) rigidly bonded across a flat thick substrate ($\alpha_s$) with $\sigma_{zz} = 0$ and equal in-plane stresses $\sigma_{xx} = \sigma_{yy} = \sigma_{\text{biax}}$. By 2D isotropic Hooke's law, in-plane elastic strain is $\varepsilon_{xx} = \frac{1}{E_f}(\sigma_{xx} - \nu_f \sigma_{yy}) = \frac{1 - \nu_f}{E_f}\sigma_{\text{biax}}$. Equating this elastic strain to the thermal mismatch $|\alpha_f - \alpha_s|\Delta T$ yields the **biaxial thermoelastic stress bound**:
   $$\sigma_{\text{biax}} = \frac{E_f}{1 - \nu_f}\,|\alpha_f - \alpha_s|\,\Delta T.$$

Because $1 / (1 - \nu_f) \approx 1.43$ for $\nu_f = 0.30$, Poisson lateral constraint amplifies elastic stress in bonded coatings, weld overlays, and bimetallic plates by over $40\%$ relative to uniaxial estimates. Both formulas depend strictly on the *difference* $|\alpha_1 - \alpha_2|$, never the sum $\alpha_1 + \alpha_2$.

## 4. Quantitative solidification and thermal-stress regime comparison

| Thermal / Solidification Regime | Governing Dimensionless / Analytical Criterion | Scaling Law | Primary Fabrication Failure Mode |
| --- | --- | --- | --- |
| Insulating sand/ceramic mold | High Biot number ($\text{Bi} \gg 1$), mold conduction controls | $t_s = B(V/A)^2$ ($n = 2$) | Isolated hot spots & centerline shrinkage |
| Metallic chill / die casting | Low-to-moderate $\text{Bi}$, interface resistance significant | $t_s \propto (V/A)^n$ ($1 \le n < 2$) | Cold shuts, misruns, thermal fatigue of die |
| Directional riser feeding | Open neck path, $M_{\text{riser}} > M_{\text{casting}}$ | $t_{s,\text{riser}} / t_{s,\text{cast}} = (M_r / M_c)^2$ | Neck freeze-off isolating shrinkage cavity |
| Isotropic free solid contraction | Unrestrained cooling, $\beta_V \ll 1$ | $L_{\text{pattern}} = L_{\text{part}}(1 + \beta_V/3)$ | Core restraint causing bow & hindered tears |
| Uniaxial thermal constraint | 1D rigid fixture or bar mismatch | $\sigma_{\text{th,1D}} = E_{\text{eff}}|\Delta\alpha|\Delta T$ | Yield truncation, creep relaxation, buckling |
| Biaxial bonded coating / plate | Thin film on thick substrate ($\sigma_{zz} = 0$) | $\sigma_{\text{biax}} = \frac{E_f}{1 - \nu_f}|\Delta\alpha|\Delta T$ | Mud-cracking (tension) or spallation (compression) |

## 5. Worked synthetic examples

1. **Chvorinov time, pattern allowance, and 1D mismatch:** For $V = 240\text{ cm}^3$, $A = 120\text{ cm}^2$, and $B = 2.5\text{ min/cm}^2$ ($n = 2$), $M = 2.0\text{ cm}$ and $t_s = 2.5 \times 2.0^2 = 10.0\text{ min}$ (omitting the square gives $5.0\text{ min}$). For $L_{\text{part}} = 150\text{ mm}$ and $\beta_V = 0.06$, $L_{\text{pattern}} = 150(1 + 0.06/3) = 153.0\text{ mm}$. For $E_{\text{eff}} = 80{,}000\text{ MPa}$, $\alpha_1 = 22 \times 10^{-6}\text{ K}^{-1}$, $\alpha_2 = 12 \times 10^{-6}\text{ K}^{-1}$, and $\Delta T = 150\text{ K}$, $\sigma_{\text{th,1D}} = 80{,}000 \times 10 \times 10^{-6} \times 150 = 120.0\text{ MPa}$ (summing $\alpha_1 + \alpha_2$ gives an erroneous $408.0\text{ MPa}$).
2. **Biaxial coating thermoelastic bound:** A fictional ceramic coating ($E_f = 140{,}000\text{ MPa}$, $\nu_f = 0.30$, $\alpha_f = 8 \times 10^{-6}\text{ K}^{-1}$) bonded to a thick alloy substrate ($\alpha_s = 15 \times 10^{-6}\text{ K}^{-1}$) cools by $\Delta T = 200\text{ K}$:
   $$\sigma_{\text{biax}} = \frac{140{,}000}{1 - 0.30} \times |8 - 15| \times 10^{-6} \times 200 = 200{,}000 \times 7 \times 10^{-6} \times 200 = 280.0\text{ MPa}.$$
   Omitting the $1 / (1 - \nu_f)$ biaxial factor yields only $196.0\text{ MPa}$, severely underestimating spallation or cracking stress.

## 6. Fabrication failure modes and model-boundary limits

1. **Corner divergence and internal-core thermal saturation:** Sharp internal mold corners heat from two sides simultaneously, slowing local cooling and lowering effective $n$, which creates hot spots missed by lumped $V/A$ ratios.
2. **Hot tearing in mushy alloys:** Wide freezing-range alloys held in tension by rigid cores while still semi-solid develop interdendritic hot tears well below room-temperature yield stress.
3. **Yield truncation and creep relaxation:** Both $\sigma_{\text{th,1D}}$ and $\sigma_{\text{biax}}$ are *elastic upper bounds*; plastic yielding caps stress at $\sigma_y(T)$ while locking in permanent warpage, high-temperature creep relaxes stress over time, and brittle interfaces crack or delaminate prior to reaching the elastic bound.
4. **Non-operational boundary:** These analytical scalings inform design-review geometry and NDE questions only; pouring schedules, mold preheat recipes, radiographic acceptance, and named authorized human release remain outside this course.

## 7. Scope and sources

Comparator context is linked from [MIT OCW 3.044 Materials Processing](https://ocw.mit.edu/courses/3-044-materials-processing-spring-2013/pages/syllabus/) without importing lectures, assignments, or process parameters. All scenarios are synthetic, and this package remains partial, unreviewed, and formative-only.
