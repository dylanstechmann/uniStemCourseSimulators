# Vascular scaffolds: wall stress, collapse, compliance and wall shear stress

A scaffold for a blood vessel is a tube that must carry pressure and flow for weeks to months while it degrades and the host builds a new wall. Three questions are mechanical. How much stress does the pressure put in the wall? When the wall weakens, will it collapse under the loads that surround it? And how much do flow and shear stress on the lumen change if the lumen narrows? Each has a short first-order answer that shows which numbers matter most, and the answers give the framework for the package's case: a degradable vascular scaffold that is open at first and later narrows. All values are synthetic and the formulas are textbook-level estimates; they are not a design method for any device.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute hoop stress, strain and pulsatile distension of a thin-walled tube from pressure, radius, thickness and modulus.
2. Estimate the external pressure at which a tube buckles, and when a degrading wall falls below a given load.
3. Compute how narrowing changes flow and wall shear stress, and evaluate what these numbers do and do not show.

## Wall stress: thin-wall Laplace law and thick-wall Lamé correction

Cut a cylindrical vascular scaffold of inner radius $r_i$ (mean radius $R$), wall thickness $h$, and axial length $\ell$ longitudinally in half under internal pressure $P$. Balancing the outward pressure force $2 R \ell P$ against the resisting hoop force $2 h \ell \sigma_\theta$ across the two wall faces yields the **thin-wall Laplace hoop stress** (valid when $h/r_i \lesssim 0.1$):

$$\sigma_\theta = \frac{P R}{h}$$

Pressure must be in pascals ($1\text{ mmHg} = 133.322\text{ Pa}$). **Synthetic values:** $P = 120\text{ mmHg} = 15,999\text{ Pa}$, $R = 2.0\text{ mm}$ and $h = 0.40\text{ mm}$ give $\sigma_\theta = 15,999 \times 2.0 / 0.40 =$ **80.0 kPa**. With a wall modulus $E = 2.0\text{ MPa}$ the strain is $\sigma_\theta/E =$ 0.040. The stress grows in proportion to the radius and falls in proportion to the thickness: a thinner wall, or one that dilates, carries more stress.

**Thick-wall Lamé correction.** Many electrospun and cast vascular scaffolds have $h/r_i = 0.20$–$0.50$, where stress varies markedly across the wall thickness. Solving axisymmetric elastic equilibrium $\frac{d\sigma_r}{dr} + \frac{\sigma_r - \sigma_\theta}{r} = 0$ with boundary conditions $\sigma_r(r_i) = -P_i$ and $\sigma_r(r_o) = 0$ (where $r_o = r_i + h$) gives the exact **Lamé circumferential stress** profile and its maximum at the inner lumen ($r = r_i$):

$$\sigma_\theta(r) = \frac{P_i r_i^2}{r_o^2 - r_i^2}\left(1 + \frac{r_o^2}{r^2}\right), \qquad \sigma_{\theta,\max} = \sigma_\theta(r_i) = P_i \frac{r_o^2 + r_i^2}{r_o^2 - r_i^2}$$

At $h/r_i = 0.30$ ($r_i = 2.00\text{ mm}$, $r_o = 2.60\text{ mm}$) under $P_i = 16.0\text{ kPa}$, thin-wall Laplace predicts $P_i r_i / h = 53.3\text{ kPa}$, whereas Lamé gives a peak inner-lumen stress of $16.0 \times (6.76 + 4.00)/(6.76 - 4.00) = 62.4\text{ kPa}$—so thin-wall Laplace underestimates inner-wall peak tension by $14.5\%$.

## Compliance and pulsatile distension

Pressure changes with each heartbeat. Define **diametral compliance** $C_d$ as fractional diameter change per unit pulse pressure $\Delta P$, and **compliance mismatch** relative to the native host artery $C_{\text{nat}}$:

$$C_d = \frac{\Delta D / D_0}{\Delta P} \approx \frac{R}{h E}, \qquad \frac{\Delta C}{C_{\text{nat}}} = \frac{C_{\text{nat}} - C_{\text{graft}}}{C_{\text{nat}}}$$

For a pulse pressure of $40\text{ mmHg}$ ($5,333\text{ Pa}$), the radial strain of the $R = 2.0\text{ mm}$, $h = 0.40\text{ mm}$, $E = 2.0\text{ MPa}$ wall is $\Delta P R / (h E) = 5,333\text{ Pa} \times (2.0\text{ mm} / 0.40\text{ mm}) / (2,000,000\text{ Pa}) = 0.0133$, or **1.33%**, which corresponds to a distension of 3.3% per 100 mmHg. A native artery of this size is typically more distensible than a synthetic tube, and a mismatch in compliance ($\Delta C / C_{\text{nat}} \to 1$ for a rigid graft) concentrates suture-line wall stress and disturbs local flow at the anastomosis; the strength of that evidence varies, and the number above is one input to a comparison, not a verdict.

## Collapse under external load: buckling

A long thin tube loaded by external pressure (from surrounding tissue, for example) can buckle, collapsing its cross-section, at the Levy/Timoshenko critical pressure:

$$P_{\text{cr}} = \frac{E}{4(1 - \nu^2)}\left(\frac{h}{R}\right)^3$$

With $E = 2.0\text{ MPa}$, $\nu = 0.3$, $h/R = 0.2$, $P_{\text{cr}} = 4,396\text{ Pa} =$ **33.0 mmHg**. The cube makes thickness the strongest lever: halving $h$ to $0.20\text{ mm}$ lowers $P_{\text{cr}}$ by a factor of eight to 4.1 mmHg. During degradation the modulus falls. If $E(t) = E_0 e^{-k t}$ with $k = 0.02\text{ day}^{-1}$, the wall can resist an external load of $10\text{ mmHg}$ only while $E \ge$ 0.607 MPa, which fails at $t = \ln(E_0/E)/k = \ln(2.0/0.607)/0.02 =$ **59.7 days**. A design that supports a vessel for ten weeks must keep its modulus, and its thickness, above the level that the surrounding load requires until the host wall can take over.

## Flow and Poiseuille endothelial wall shear stress

For steady, fully developed, laminar flow of an incompressible Newtonian fluid of viscosity $\mu$ through a cylindrical lumen of radius $r$ driven by pressure drop $\Delta P$ over length $\ell$, integrating the radial momentum balance $\frac{1}{r}\frac{d}{dr}(r\tau_{rz}) = -\frac{\Delta P}{\ell}$ with no-slip $u(r) = 0$ yields the parabolic velocity profile $u(\xi) = \frac{\Delta P}{4\mu\ell}(r^2 - \xi^2)$. Integrating $Q = \int_0^r 2\pi\xi\,u(\xi)\,d\xi$ and evaluating $\tau_w = \mu |du/d\xi|_{\xi=r}$ gives **Hagen–Poiseuille flow** and **endothelial wall shear stress**:

$$Q = \frac{\pi r^4 \Delta P}{8\mu\ell}, \qquad \tau_w = \frac{4\mu Q}{\pi r^3}$$

With a synthetic blood-like viscosity $\mu = 3.5\text{ mPa}\cdot\text{s}$ and $Q = 4\text{ mL/s}$, a lumen of radius $2.0\text{ mm}$ has $\tau_w =$ **2.23 Pa**. If tissue growth narrows the radius by $20\%$ to $1.6\text{ mm}$, then at the same pressure drop the flow falls to $(0.8)^4 =$ **0.41** of its value, a loss of $59\%$; if instead the flow is held constant, the shear stress rises by $(1/0.8)^3 =$ 1.95 to 4.35 Pa. Both effects are steep because of the high powers of the radius. Low and oscillatory wall shear has been associated with intimal thickening in many studies, and high shear has its own effects, but shear stress is one input among several (injury, inflammation, compliance, the material itself), so a computed value cannot by itself explain why a scaffold narrowed.

### Quantitative vascular wall-thickness trade-off table

Values below compare dimensionless stress, buckling, and compliance scaling across wall-thickness ratios $h/r_i$ ($\nu = 0.30$):

| Thickness ratio $h/r_i$ | Thin-wall Laplace $\sigma_\theta/P_i$ | Exact Lamé inner $\sigma_{\theta,\max}/P_i$ | Laplace underestimation | Buckling ratio $P_{\text{cr}}/E$ | Compliance scaling $C_d E = r_i/h$ | Mechanical trade-off |
| ---: | ---: | ---: | ---: | ---: | ---: | --- |
| $0.05$ | $20.00$ | $20.51$ | $2.5\%$ | $3.43 \times 10^{-5}$ | $20.0$ | High compliance, but extreme wall stress and buckling risk |
| $0.10$ | $10.00$ | $10.52$ | $5.0\%$ | $2.75 \times 10^{-4}$ | $10.0$ | Thin-wall boundary ($5\%$ error); sensitive to early thinning |
| $0.20$ | $5.00$ | $5.55$ | $9.8\%$ | $2.20 \times 10^{-3}$ | $5.0$ | $8\times$ stronger buckling resistance than $h/r_i = 0.10$, half the compliance |
| $0.30$ | $3.33$ | $3.90$ | $14.5\%$ | $7.42 \times 10^{-3}$ | $3.3$ | Thick-wall Lamé needed; stiffer graft increases compliance mismatch |
| $0.50$ | $2.00$ | $2.60$ | $23.1\%$ | $3.43 \times 10^{-2}$ | $2.0$ | High collapse margin, severe compliance mismatch and diffusion barrier |

## Common mistakes

- Using pressure in mmHg in a formula that needs pascals.
- Using the thin-wall formula for a thick wall without checking h/R.
- Treating a wall modulus measured dry as the modulus in a wet, degrading, cell-filled wall.
- Forgetting that the buckling pressure depends on the cube of the thickness.
- Assuming that a 20% narrowing of the radius costs 20% of the flow.
- Reading a computed wall shear stress as the cause of narrowing.

## Worked example

**Problem.** A synthetic tube has R = 1.5 mm, h = 0.30 mm, E = 1.5 MPa and carries 100 mmHg. Find the hoop stress and strain, the buckling pressure, and the effect of narrowing the radius from 1.5 to 1.2 mm at 3 mL/s.

**Step 1: stress and strain.** σ = 13,332 × 1.5/0.30 = 66.7 kPa, so the strain is 66.7 kPa / 1.5 MPa = 0.044.

**Step 2: buckling.** P_cr = 1.5 MPa/(4 × (1 − 0.3²)) × (0.30/1.5)³ = 3,297 Pa = 24.7 mmHg.

**Step 3: flow and shear.** At the same pressure drop, flow falls to (1.2/1.5)⁴ = 0.41; at 3 mL/s the shear stress rises from 3.96 Pa to 7.74 Pa, a factor of 1.95.

**Step 4: reading the result.** A modest loss of radius removes more than half the flow capacity at fixed pressure and nearly doubles the shear stress at fixed flow, so small geometric changes are large functional ones.

## Limits of this lesson

All numbers are synthetic. The thin-wall formula, the buckling formula for a long tube and Poiseuille flow assume a homogeneous, isotropic, linear-elastic wall, steady flow and a Newtonian fluid. Real vessels are pulsatile, anisotropic and viscoelastic, blood is shear-thinning, and degrading scaffolds change thickness and modulus together. Nothing here is a design or safety calculation for any device or evidence about any patient.
