# Beam deflection and stiffness: three-point bending, superposition and what the span and thickness control

The bending stress formula of the earlier lessons answers whether a beam is strong enough. A second question is how much it moves. A bone plate that is strong but too flexible lets a fracture move, a cantilever probe has to be soft enough to be bent by a small force and stiff enough to read it, and a thin polymer strip in a bench test is converted into a modulus only through its deflection. This lesson gives the beam equation, the standard deflection formulas for the cases that come up most often, the three-point bend test as a way to measure a flexural modulus, and the limits of the small-deflection theory. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the second moment of area of a rectangular section and use the standard formulas to find the deflection and stiffness of cantilever and simply supported beams.
2. Obtain a flexural modulus and the maximum stress from three-point bending data.
3. Evaluate how thickness and span control stiffness, and when the simple beam formulas are not valid.

## The beam equation and standard cases

For a slender beam of linear-elastic material, the moment–curvature relation is $\kappa = 1/\rho = M/(EI)$. Under small slopes ($|y'| \ll 1$), $\kappa \approx d^2 y / dx^2$, giving the Euler–Bernoulli governing differential equations:

$$EI\,\frac{d^2 y}{dx^2} = M(x), \qquad EI\,\frac{d^4 y}{dx^4} = w(x).$$

Integrating twice and applying the kinematic boundary conditions (clamped end: $y = 0, y' = 0$; pinned support: $y = 0, M = 0$) yields the standard deflection formulas. The flexural rigidity $EI$ is the only way material stiffness and section geometry enter.

| Case | Maximum deflection |
|---|---|
| Cantilever, load $P$ at the tip | $\delta_{\max} = \dfrac{P L^3}{3 E I}$ |
| Cantilever, uniform load $w$ per length | $\delta_{\max} = \dfrac{w L^4}{8 E I}$ |
| Simply supported, load $P$ at the centre | $\delta_{\max} = \dfrac{P L^3}{48 E I}$ |
| Simply supported, uniform load $w$ per length | $\delta_{\max} = \dfrac{5 w L^4}{384 E I}$ |

For a rectangular section of width $b$ and depth $h$, the second moment of area about the bending axis is $I = bh^3/12$, with $h$ the dimension in the direction of the load. A bar that is $5\text{ mm}$ wide and $1\text{ mm}$ thick is $25$ times stiffer when loaded on edge than when loaded flat, because $I$ scales with the cube of depth: $5^3/(5 \times 1^3) = 25$.

## A synthetic three-point bend

**Synthetic strip:** span $L = 20\text{ mm}$, width $b = 5\text{ mm}$, thickness $h = 1\text{ mm}$, and $E = 3\text{ GPa}$, loaded at its centre by $P = 2\text{ N}$. Substituting $I = bh^3/12$, $M_{\max} = PL/4$, and $c = h/2$ yields the central deflection, bending stiffness, and peak outer-fiber stress:

$$I = \frac{b h^3}{12}, \qquad \delta = \frac{P L^3}{48 E I} = \frac{P L^3}{4 E b h^3}, \qquad k = \frac{P}{\delta} = \frac{4 E b h^3}{L^3}, \qquad \sigma_{\max} = \frac{M_{\max} c}{I} = \frac{3 P L}{2 b h^2}.$$

Evaluating the strip gives I = 5 × 1³/12 = **0.4167 mm⁴**, EI = 1250 N·mm², central deflection δ = PL³/(48EI) = 2 × 20³/(48 × 1250) = **0.2667 mm**, stiffness k = 48EI/L³ = **7.5 N/mm**, and outer-fiber stress σ = 3PL/(2bh²) = **12.0 MPa**. The deflection is 1.3% of the span, so small-slope theory is adequate.

## What controls the stiffness

From $k = 4Ebh^3/L^3$, bending stiffness scales linearly with width $b$, with the **cube of thickness** ($h^3$), and inversely with the **cube of span** ($L^{-3}$). Halving the thickness multiplies the stiffness by 0.125, one eighth, and doubling the span has the same effect, whereas peak stress $\sigma_{\max} = 3PL/(2bh^2)$ scales only with $h^{-2}$ and $L$. Therefore a thin beam can be limited by deflection long before it is limited by stress. The same scaling governs a clamped cylindrical pillar of length $L$ and diameter $d$, whose tip stiffness is $k = 3EI/L^3 = 3\pi E d^4 / (64 L^3)$.

**Cantilever and distributed loads.** For the same strip clamped at one end with length 20 mm and loaded with 0.05 N at the tip, δ = PL³/(3EI) = 0.05 × 20³/(3 × 1250) = **0.10667 mm**. For the simply supported strip under a uniform load of w = 0.02 N/mm (a total of 0.4 N), δ = 5wL⁴/(384EI) = **0.03333 mm**.

## Measuring the flexural modulus

A three-point bend test measures the initial linear force–deflection slope $m = P/\delta$. Inverting $k = 4Ebh^3/L^3$ recovers the flexural modulus and shows how thickness measurement error propagates:

$$E = \frac{L^3 m}{4 b h^3}, \qquad \frac{\Delta E}{E} \approx \frac{\Delta m}{m} + 3\frac{\Delta L}{L} - \frac{\Delta b}{b} - 3\frac{\Delta h}{h}.$$

For a strip with b = 6 mm, h = 1.2 mm and span L = 24 mm, and a slope of m = 11.2 N/mm, E = 24³ × 11.2/(4 × 6 × 1.2³) = **3733 MPa**. Because $h$ enters cubed, a $5\%$ thickness error produces roughly a $15\%$ error in $E$, which is why thickness is measured at several points. Soft or hydrated samples need low forces, a check that the supports do not indent the sample, and a statement of the conditions in which the modulus applies.

## Superposition and the limits of the theory

For linear elastic material and small deflections, the deflection from several loads is the sum of the deflections from each. A complex loading is therefore built from the standard cases. The small-deflection theory breaks down when the deflection is no longer small compared with the span (about 10% is a common limit for the simple formulas), when the material is not linear, and when the beam is short and thick, so that shear deformation adds a significant fraction to the deflection. A common rule of thumb is that the span should be at least 16 times the thickness for a flexural modulus test of an isotropic material; anisotropic materials, such as fibre composites, need a larger ratio because their shear stiffness is low compared with their bending stiffness.

## Common mistakes

- Using h where b belongs in I = bh³/12, or the reverse.
- Applying the cantilever formula to a simply supported beam.
- Mixing units: newtons, millimetres and MPa are consistent; metres with MPa are not.
- Expecting a stronger material to give a stiffer beam.
- Forgetting that the thickness enters as a cube in the modulus calculation.
- Using beam theory for a short, thick specimen or a deflection that is not small.

## Worked example

**Problem.** A synthetic strip has b = 4 mm, h = 0.8 mm, span L = 16 mm and E = 2400 MPa, with a central load of 1.3 N. Find the deflection, stiffness and maximum stress, and the thickness needed for a stiffness of 10 N/mm with the same width and span.

**Step 1: section.** I = 4 × 0.8³/12 = 0.17067 mm⁴.

**Step 2: deflection.** δ = 1.3 × 16³/(48 × 2400 × 0.17067) = 0.2708 mm, which is 1.7% of the span.

**Step 3: stiffness and stress.** k = 48EI/L³ = 4.80 N/mm and σ = 3PL/(2bh²) = 12.19 MPa.

**Step 4: required thickness.** From k = 4Ebh³/L³, h³ = kL³/(4Eb) = 10 × 16³/(4 × 2400 × 4) = 1.0667 mm³, so h = 1.022 mm. A change in thickness of 28% raises the stiffness by a factor of 2.08. The span-to-thickness ratio of the original strip is 20, so beam theory is adequate for it; the thicker strip has a ratio of 15.7, slightly below the usual 16, so a check for shear deformation would be wanted.

## Limits of this lesson

All numbers are synthetic. The lesson covers straight beams of linear elastic, isotropic material in small deflection, with the textbook support conditions. It does not cover shear deformation in short beams, large deflection, plasticity, composites or viscoelastic creep, and the three-point bend arithmetic is not a test method for any real material.
