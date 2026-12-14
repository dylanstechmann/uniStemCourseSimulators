# Solidification, casting shrinkage and thermal-mismatch stress

**Status:** Original reading in partial Materials Engineering for Fabrication 0.3.0; unreviewed and formative-only. All alloys, molds, castings, thermal excursions and stress values are fictional and synthetic. Fabrication readiness is the review objective, never an achieved claim. No pouring temperatures, mold preheat recipes, gating schematics, standard-specific compliance or production release is supplied.

## Learning objectives

1. Apply Chvorinov solidification-time scaling ($t_s = B (V/A)^n$) to compare casting and riser cooling hierarchy without fabricating pouring schedules.
2. Recompute linearized isotropic pattern shrinkage allowances ($L_{\text{pattern}} = L_{\text{part}}(1 + \beta_V / 3)$) and separate volumetric feeding demand from linear dimensional compensation.
3. Bound constrained thermoelastic residual stress ($\sigma_{\text{th}} = E_{\text{eff}} |\alpha_1 - \alpha_2| \Delta T$) while recognizing yield-strength truncation, relaxation and interfacial debonding limits.

## Solidification time and Chvorinov modulus hierarchy

When molten metal freezes inside a sand or investment mold, latent heat of fusion must leave through the mold wall before the liquid core can solidify. Under idealized one-dimensional heat extraction controlled by a semi-infinite insulating mold wall, dimensional analysis shows that total solidification time scales quadratically with the volume-to-surface-area ratio, known as the casting modulus $M = V/A$:

> Chvorinov scaling model: `t_s = B × (V / A)^n` (with classical sand-mold exponent `n = 2`)

Here $V$ is casting or section volume ($\text{cm}^3$), $A$ is heat-transferring surface area ($\text{cm}^2$), and $B$ is an empirical mold constant ($\text{min/cm}^2$) capturing alloy latent heat, thermal properties and mold diffusivity in a simplified lumped model. Doubling the modulus $M = V/A$ quadruples the predicted solidification time when $n = 2$.

In design review, the key comparative use of Chvorinov scaling is directional feeding verification rather than predicting exact shakeout times. A feeder riser intended to supply liquid metal to compensate for liquid-to-solid contraction must solidify *after* the casting section it feeds ($M_{\text{riser}} > M_{\text{casting}}$). If a thin connecting neck freezes early, the riser isolates and shrinkage porosity forms inside the casting interior even if total riser volume looks generous.

Real castings depart from $n = 2$ at sharp corners, internal cores that saturate thermally, chilled metallic inserts, or thin sections where interface resistance dominates over mold conduction. Therefore, a synthetic Chvorinov number is a screening comparison only; it never substitutes for coupled thermal-fluid solidification simulation, radiographic inspection or destructive sectioning evidence.

## Worked example: Chvorinov solidification scaling

Consider a fictional aluminum-silicon bracket section with volume $V = 240\text{ cm}^3$, cooling surface area $A = 120\text{ cm}^2$, mold constant $B = 2.5\text{ min/cm}^2$ and declared exponent $n = 2$. The casting modulus is $M = 240 / 120 = 2.0\text{ cm}$, giving:

> `t_s = 2.5 × (2.0)² = 2.5 × 4.0 = 10.0 min`

A common error is forgetting to square $M$ and computing $2.5 \times 2.0 = 5.0\text{ min}$. In an alternate synthetic geometry with $V = 450\text{ cm}^3$, $A = 150\text{ cm}^2$ and $B = 3.2\text{ min/cm}^2$, $M = 3.0\text{ cm}$ and $t_s = 3.2 \times 9.0 = 28.8\text{ min}$. Notice that a riser feeding the $2.0\text{ cm}$ section must maintain an effective modulus comfortably above $2.0\text{ cm}$ across its feeding path, accounting for any non-cooling contact faces subtracted from $A$.

## Volumetric contraction versus linearized pattern allowance

Cast metals contract in three distinct stages: liquid cooling to the liquidus, liquid-to-solid phase transformation shrinkage, and solid-state thermal contraction down to ambient temperature. Liquid and freezing contractions occur while fluid or mushy metal can still flow, so they are managed by risers and feeding paths; failing to feed them creates centerline porosity, sink marks or hot tears. Solid-state contraction after a rigid skeleton forms is what shrinks the solidified part’s external dimensions.

For small, isotropic solid-state volumetric contraction fraction $\beta_V \ll 1$, differentiating $V = L^3$ gives $\Delta V / V \approx 3\,\Delta L / L$, so the linear shrinkage fraction is approximately $\beta_V / 3$. Under that declared linearized isotropic pattern-allowance model:

> Pattern span: `L_pattern = L_part × (1 + β_V / 3)`

For a fictional part span $L_{\text{part}} = 150\text{ mm}$ and declared linearized volumetric contraction $\beta_V = 0.06$, the pattern span is $150 \times (1 + 0.06 / 3) = 150 \times 1.02 = 153.0\text{ mm}$. Applying the full volumetric fraction $0.06$ directly to a linear dimension ($159.0\text{ mm}$) overcorrects by a factor of three. For an alternate span $L_{\text{part}} = 200\text{ mm}$ and $\beta_V = 0.045$, the pattern span is $200 \times (1 + 0.045 / 3) = 203.0\text{ mm}$.

In real tooling, rigid mold cores, thick-to-thin junctions and anisotropic cooling restrain contraction unevenly, causing hindered-contraction distortion and residual stress rather than uniform scaling. Thus a single pattern allowance factor is a starting design-review check; dimensional qualification still requires first-article inspection evidence across critical datum features.

## Constrained thermoelastic residual stress bounds

Whenever two bonded materials—or an outer solidified shell and a slower-cooling inner core—undergo a temperature change $\Delta T$ while geometrically constrained against free differential expansion, thermal mismatch strain $\Delta \varepsilon_{\text{th}} = |\alpha_1 - \alpha_2|\,\Delta T$ converts into internal stress. Under a simplified one-dimensional perfectly rigid-constraint thermoelastic bound with effective modulus $E_{\text{eff}}$:

> Thermoelastic stress magnitude bound: `σ_th = E_eff × |α_1 − α_2| × ΔT`

Suppose a fictional constrained bimaterial housing experiences a thermal excursion $\Delta T = 150\text{ K}$ with $E_{\text{eff}} = 80{,}000\text{ MPa}$, $\alpha_1 = 22 \times 10^{-6}\text{ K}^{-1}$ and $\alpha_2 = 12 \times 10^{-6}\text{ K}^{-1}$. The differential expansion coefficient is $|22 - 12| \times 10^{-6} = 10 \times 10^{-6}\text{ K}^{-1}$, yielding:

> `σ_th = 80,000 × 10 × 10⁻⁶ × 150 = 120.0 MPa`

Adding the expansion coefficients ($22 + 12 = 34 \times 10^{-6}\text{ K}^{-1}$) instead of taking their difference produces an erroneous $408.0\text{ MPa}$ because mismatch depends only on *relative* contraction. In an alternate synthetic case with $E_{\text{eff}} = 100{,}000\text{ MPa}$, $\alpha_1 = 18 \times 10^{-6}\text{ K}^{-1}$, $\alpha_2 = 10 \times 10^{-6}\text{ K}^{-1}$ and $\Delta T = 125\text{ K}$, $\sigma_{\text{th}} = 100{,}000 \times 8 \times 10^{-6} \times 125 = 100.0\text{ MPa}$.

Crucially, $\sigma_{\text{th}}$ is an *elastic upper bound*, not an exact stress prediction. If $\sigma_{\text{th}}$ exceeds the temperature-dependent yield strength of either constituent, plastic flow or hot tearing caps the stress while locking in permanent distortion. At elevated temperatures, creep relaxation reduces stress; conversely, sharp fillets concentrate it, and brittle interfaces may crack or debond before reaching $\sigma_{\text{th}}$.

## Common mistakes and review boundaries

Do not omit the exponent $n = 2$ in Chvorinov comparisons, confuse volumetric contraction $\beta_V$ with linear pattern allowance $\beta_V / 3$, or sum thermal expansion coefficients instead of subtracting them. Never treat a Chvorinov number or elastic mismatch bound as a pouring recipe, mold-design sign-off or casting qualification. Comparator context is linked from [MIT OCW 3.044 Materials Processing](https://ocw.mit.edu/courses/3-044-materials-processing-spring-2013/pages/syllabus/) without importing lectures, assignments or process parameters.
