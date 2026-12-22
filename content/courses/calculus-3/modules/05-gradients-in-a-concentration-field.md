# Gradients in a concentration field: partial derivatives, directional derivatives and what a cell can sense

During development and regeneration, cells often read their position from the concentration of a signaling molecule that spreads from a source. Whether a cell can tell which way the source lies depends on how steeply the concentration changes across its own body: the gradient. Multivariable calculus describes that precisely. This lesson computes partial derivatives and the gradient of a synthetic two-dimensional concentration field, finds directional derivatives and the direction of steepest increase, and uses Fick's law to turn the gradient into a diffusive flux.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute partial derivatives and the gradient vector of a two-variable concentration field at a point.
2. Calculate a directional derivative, identify the direction of steepest ascent and interpret the gradient's magnitude.
3. Apply Fick's law $\mathbf{J} = -D\nabla C$ and estimate the fractional concentration difference across a cell to judge whether a gradient is detectable.

## A synthetic concentration field

Suppose a point source at the origin maintains the steady radially symmetric Gaussian field

$$
C(x, y) = 100\,\exp\!\left(-\frac{x^2 + y^2}{2s^2}\right)\;\mu\mathrm{M}, \qquad s = 50\;\mu\mathrm{m},
$$

with Cartesian coordinates $x, y$ in $\mu\mathrm{m}$ and radial distance $r = \sqrt{x^2 + y^2}$. At the point $P = (30, 40)\;\mu\mathrm{m}$, the distance from the source is $r = \sqrt{30^2 + 40^2} = 50\;\mu\mathrm{m} = s$, giving

$$
C(30, 40) = 100\,\exp\!\left(-\frac{30^2 + 40^2}{2(50)^2}\right)
= 100\,e^{-2500/5000}
= 100\,e^{-0.5} \approx 60.65\;\mu\mathrm{M}.
$$

## Partial derivatives and the gradient

A partial derivative measures the rate of change in one coordinate direction while holding the other coordinate fixed. Differentiating $C(x, y)$ by the chain rule gives

$$
\begin{aligned}
\frac{\partial C}{\partial x} &= -\frac{2x}{2s^2}\,C(x, y) = -\frac{x}{s^2}\,C(x, y), \\
\frac{\partial C}{\partial y} &= -\frac{2y}{2s^2}\,C(x, y) = -\frac{y}{s^2}\,C(x, y).
\end{aligned}
$$

Collecting both partial derivatives produces the gradient vector $\nabla C = \left(\partial C/\partial x,\, \partial C/\partial y\right) = -(C/s^2)\,\mathbf{r}$, whose Euclidean magnitude is $\|\nabla C\| = (r/s^2)\,C$. Evaluating at $P = (30, 40)\;\mu\mathrm{m}$ (where $s^2 = 2500\;\mu\mathrm{m}^2$ and $C \approx 60.65\;\mu\mathrm{M}$):

$$
\begin{aligned}
\frac{\partial C}{\partial x}(30, 40) &= -\frac{30}{2500}\times 60.65 = -0.7278\;\mu\mathrm{M}/\mu\mathrm{m}, \\
\frac{\partial C}{\partial y}(30, 40) &= -\frac{40}{2500}\times 60.65 = -0.9704\;\mu\mathrm{M}/\mu\mathrm{m}, \\
\nabla C(30, 40) &= (-0.7278,\,-0.9704)\;\mu\mathrm{M}/\mu\mathrm{m}, \\
\|\nabla C(30, 40)\| &= \sqrt{(-0.7278)^2 + (-0.9704)^2} = \frac{50}{2500}\times 60.65 = 1.213\;\mu\mathrm{M}/\mu\mathrm{m}.
\end{aligned}
$$

## Directional derivatives and steepest ascent

The rate of change of $C$ per unit distance in the direction of a unit vector $\mathbf{u}$ ($\|\mathbf{u}\| = 1$) is the **directional derivative**

$$
D_{\mathbf{u}} C = \nabla C \cdot \mathbf{u} = \|\nabla C\|\,\cos\theta,
$$

where $\theta$ is the angle between $\mathbf{u}$ and $\nabla C$. At $P = (30, 40)\;\mu\mathrm{m}$, moving along the $+x$ direction $\mathbf{u} = (1, 0)$ gives $D_{\mathbf{u}} C = -0.7278\;\mu\mathrm{M}/\mu\mathrm{m}$: concentration falls because $P$ lies up and to the right of the source. Along the unit diagonal $\mathbf{u} = (1/\sqrt{2}, 1/\sqrt{2})$,

$$
D_{\mathbf{u}} C = \nabla C \cdot \left(\frac{1}{\sqrt{2}},\, \frac{1}{\sqrt{2}}\right)
= \frac{-0.7278 - 0.9704}{\sqrt{2}}
= -1.2009\;\mu\mathrm{M}/\mu\mathrm{m}.
$$

Because $\cos\theta \in [-1, 1]$, the largest rate of increase occurs when $\theta = 0$ (along $\nabla C$ itself), with maximum slope $+\|\nabla C\|$. At $P$, the unit vector in the direction of steepest ascent is

$$
\hat{\mathbf{u}}_{\max} = \frac{\nabla C}{\|\nabla C\|} = \left(-\frac{30}{50},\, -\frac{40}{50}\right) = (-0.6,\,-0.8),
$$

pointing straight back toward the source at the origin, as radial symmetry demands. Directions perpendicular to $\nabla C$ ($\theta = \pm \pi/2$) follow circular contour lines of constant concentration, where $D_{\mathbf{u}} C = 0$.

## From gradient to flux: Fick's law

Molecules diffuse from regions of higher concentration toward regions of lower concentration. In two or three dimensions, Fick's first law relates the diffusive flux vector $\mathbf{J}$ to the concentration gradient through the scalar diffusion coefficient $D > 0$:

$$
\mathbf{J} = -D\,\nabla C.
$$

The minus sign guarantees that flux points down the concentration gradient (away from the source here). With a synthetic diffusion coefficient $D = 10\;\mu\mathrm{m}^2/\mathrm{s}$, the flux vector and its magnitude at $P = (30, 40)\;\mu\mathrm{m}$ are

$$
\begin{aligned}
\mathbf{J}(30, 40) &= -10\,(-0.7278,\,-0.9704) = (7.278,\, 9.704)\;\mu\mathrm{M}\cdot\mu\mathrm{m}/\mathrm{s}, \\
\|\mathbf{J}(30, 40)\| &= D\,\|\nabla C(30, 40)\| = 10 \times 1.213 = 12.13\;\mu\mathrm{M}\cdot\mu\mathrm{m}/\mathrm{s},
\end{aligned}
$$

directed radially outward along $(0.6, 0.8)$. In a true steady state, the field must also satisfy a conservation balance of diffusion, production and removal ($\nabla \cdot \mathbf{J} = s - r$); this lesson takes $C(x, y)$ as given and examines only its local geometry.

## What a cell can sense

A cell of length $L = 10\;\mu\mathrm{m}$ aligned with $\nabla C$ experiences a first-order concentration difference across its ends of $\Delta C \approx \|\nabla C\|\,L$. At $P$, this yields

$$
\begin{aligned}
\Delta C &\approx \|\nabla C\|\,L = 1.213 \times 10 \approx 12.1\;\mu\mathrm{M}, \\
\frac{\Delta C}{C} &\approx \frac{\|\nabla C\|\,L}{C} = \frac{r}{s^2}\,L = \frac{50}{2500}\times 10 = 0.20 = 20\%.
\end{aligned}
$$

Cells that sense chemical gradients by comparing receptor occupancy across their surface are often described as able to detect fractional differences of a few percent across their length, but detection also depends on absolute concentration relative to receptor affinity $K_d$ and on binding noise. Far from the source, both $C$ and $\|\nabla C\|$ fall exponentially; the fractional difference $\|\nabla C\| L / C = (r / s^2) L$ grows linearly with distance $r$ in this Gaussian field, while the absolute concentration becomes too low to bind receptors reliably. Positional information is therefore best in an intermediate band of distances, not everywhere.

## Common mistakes

- Forgetting the chain-rule factor $-x/s^2$ or $-y/s^2$ when differentiating the Gaussian exponent.
- Using a non-unit vector $\mathbf{w}$ in $D_{\mathbf{u}} C = \nabla C \cdot \mathbf{u}$, which scales the answer by $\|\mathbf{w}\|$.
- Dropping the minus sign in Fick's law $\mathbf{J} = -D\nabla C$, so the computed flux points up the gradient.
- Judging detectability from the absolute gradient $\|\nabla C\|$ alone instead of the fractional difference $\|\nabla C\| L / C$ and the local concentration $C$.

## Worked example

**Problem.** At $Q = (60, 80)\;\mu\mathrm{m}$, twice as far from the source ($r = \sqrt{60^2 + 80^2} = 100\;\mu\mathrm{m}$), find $C$, $\|\nabla C\|$ and the fractional concentration difference across a $10\;\mu\mathrm{m}$ cell.

**Step 1 (concentration).** Substituting $x^2 + y^2 = 10{,}000\;\mu\mathrm{m}^2$ and $2s^2 = 5000\;\mu\mathrm{m}^2$:

$$
C(60, 80) = 100\,e^{-10000/5000} = 100\,e^{-2} \approx 13.53\;\mu\mathrm{M}.
$$

**Step 2 (gradient magnitude).** Using the radial gradient magnitude formula $\|\nabla C\| = (r/s^2)\,C$:

$$
\|\nabla C(60, 80)\| = \frac{100}{2500} \times 13.53 \approx 0.541\;\mu\mathrm{M}/\mu\mathrm{m}.
$$

**Step 3 (fractional difference and interpretation).** Across $L = 10\;\mu\mathrm{m}$,

$$
\frac{\|\nabla C\|\,L}{C} = \frac{0.541 \times 10}{13.53} = \frac{100}{2500}\times 10 = 0.40 = 40\%.
$$

The relative signal has doubled from $20\%$ to $40\%$, but the absolute concentration has fallen about $4.5$-fold ($e^{1.5} \approx 4.48$), so whether a cell there reads direction better depends on its receptor affinity and noise floor.

## Limits of this lesson

The field is synthetic and fixed in time. Real morphogen fields are shaped by production, degradation, binding to extracellular matrix and transport by flow; the lesson describes no specific signal or tissue.
