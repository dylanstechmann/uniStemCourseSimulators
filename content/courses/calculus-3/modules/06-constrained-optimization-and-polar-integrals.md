# Optimizing with and without constraints, and integrating over a disk in polar coordinates

Two multivariable skills recur in engineering biology. Optimization picks the best design when several variables interact, often under a constraint such as a fixed volume or budget. Multiple integrals add up a quantity spread over an area or volume, and choosing coordinates that match the geometry turns a hard integral into an easy one. This lesson finds and classifies an unconstrained critical point, uses Lagrange multipliers to design a culture vessel, and integrates a radially symmetric surface density over a disk in polar coordinates.

## Learning objectives

By the end of this lesson, you should be able to:

1. Find critical points of a two-variable function and classify them with the second-derivative (Hessian) test.
2. Solve a constrained optimization with a Lagrange multiplier and interpret the optimal design.
3. Set up and evaluate a double integral in polar coordinates, including the Jacobian factor $r$, for a radially symmetric quantity.

## Unconstrained critical points

Consider the quadratic objective $f(x, y) = x^2 + xy + y^2 - 3x$. Setting both first partial derivatives to zero locates the unique stationary point:

$$
\begin{aligned}
f_x(x, y) &= 2x + y - 3 = 0, \\
f_y(x, y) &= x + 2y = 0 \implies x = -2y, \\
2(-2y) + y - 3 &= -3y - 3 = 0 \implies y = -1,\quad x = 2,
\end{aligned}
$$

at which $f(2, -1) = 4 - 2 + 1 - 6 = -3$.

To classify $(2, -1)$, form the Hessian matrix $H_f$ and its discriminant $D = \det H_f = f_{xx} f_{yy} - (f_{xy})^2$:

$$
H_f = \begin{bmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{bmatrix}
= \begin{bmatrix} 2 & 1 \\ 1 & 2 \end{bmatrix}, \qquad
D = 2 \times 2 - 1^2 = 3 > 0, \qquad f_{xx} = 2 > 0.
$$

Because $D > 0$ and $f_{xx} > 0$, the Hessian is positive definite and $(2, -1)$ is a strict local minimum. Because $H_f$ is constant and positive definite on all of $\mathbb{R}^2$, $f$ is strictly convex, so $(2, -1)$ is also the unique global minimum. If $D < 0$ the point would be a saddle; if $D = 0$ the second-derivative test is inconclusive.

## Constrained optimization: a vessel with the least wall

A closed cylindrical vessel must hold a fixed internal volume $V = 100\;\mathrm{cm}^3$. Its total wall area (lateral side plus two circular ends) is $A(r, h) = 2\pi r^2 + 2\pi r h$, to be minimized for $r > 0, h > 0$ subject to the volume constraint $g(r, h) = \pi r^2 h - V = 0$. Because $\nabla g = (2\pi r h,\, \pi r^2) \ne \mathbf{0}$ everywhere in the positive quadrant, any interior constrained optimum satisfies the Lagrange multiplier condition $\nabla A = \lambda\,\nabla g$:

$$
\begin{aligned}
\frac{\partial A}{\partial r} &= 4\pi r + 2\pi h = \lambda \cdot 2\pi r h, \\
\frac{\partial A}{\partial h} &= 2\pi r = \lambda \cdot \pi r^2, \\
g(r, h) &= \pi r^2 h - V = 0.
\end{aligned}
$$

Since $r > 0$, dividing the second equation by $\pi r^2$ gives $\lambda = 2/r$. Substituting $\lambda = 2/r$ into the first equation yields

$$
4\pi r + 2\pi h = \left(\frac{2}{r}\right)(2\pi r h) = 4\pi h \implies 4\pi r = 2\pi h \implies h = 2r:
$$

the area-minimizing closed cylinder is as tall as it is wide ($h = \text{diameter}$). Applying the volume constraint $V = 100\;\mathrm{cm}^3$ fixes the physical dimensions and minimum area:

$$
\begin{aligned}
\pi r^2 (2r) &= 2\pi r^3 = V \implies r = \left(\frac{V}{2\pi}\right)^{1/3} = \left(\frac{100}{2\pi}\right)^{1/3} \approx 2.515\;\mathrm{cm}, \\
h &= 2r \approx 5.031\;\mathrm{cm}, \\
A &= 2\pi r^2 + 2\pi r (2r) = 6\pi r^2 \approx 119.3\;\mathrm{cm}^2.
\end{aligned}
$$

The multiplier has a direct sensitivity meaning: $\lambda = dA^*/dV$ at the optimum, measuring the extra wall area required per extra unit of volume:

$$
\lambda = \frac{dA^*}{dV} = \frac{2}{r} \approx \frac{2}{2.515} \approx 0.795\;\mathrm{cm}^{-1}.
$$

Real vessels depart from $h = 2r$ for practical reasons (headspace, mixing, handling, and differing costs of ends versus walls), and those effects can be added as extra terms or constraints.

## Integrating over a disk in polar coordinates

A signaling molecule bound to a flat surface has the synthetic radial density $\sigma(r) = 100\,\exp(-r^2/5000)\;\text{molecules}/\mu\mathrm{m}^2$, depending only on distance $r$ from a source. How many molecules lie within a disk of radius $R = 50\;\mu\mathrm{m}$?

In Cartesian coordinates the integral $\iint_D \sigma(\sqrt{x^2 + y^2})\,dx\,dy$ over a disk has curved limits $y = \pm\sqrt{R^2 - x^2}$. In polar coordinates $x = r\cos\theta$, $y = r\sin\theta$, the disk is simply the rectangle $0 \le r \le R$, $0 \le \theta \le 2\pi$, and the area element is $dA = r\,dr\,d\theta$ (the Jacobian factor $r$ reflects that a ring at larger radius has greater circumference $2\pi r$). Setting $u = r^2 / 5000$ (so $du = (r / 2500)\,dr$, or $r\,dr = 2500\,du$) evaluates the integral cleanly:

$$
\begin{aligned}
N(R) &= \int_0^{2\pi} \int_0^R 100\,e^{-r^2/5000}\,r\,dr\,d\theta
= 2\pi \times 100 \int_0^{R^2/5000} e^{-u}\,(2500\,du) \\
&= 2\pi \times 100 \times \frac{5000}{2}\,\left(1 - e^{-R^2/5000}\right)
= 500{,}000\pi\left(1 - e^{-R^2/5000}\right).
\end{aligned}
$$

Evaluating at $R = 50\;\mu\mathrm{m}$ (so $R^2/5000 = 0.5$ and $1 - e^{-0.5} \approx 0.3935$) and comparing with the improper integral over the entire plane ($R \to \infty$):

$$
\begin{aligned}
N(50) &= 500{,}000\pi\left(1 - e^{-0.5}\right) \approx 618{,}060\;\text{molecules}, \\
N(\infty) &= \lim_{R \to \infty} N(R) = 500{,}000\pi \approx 1{,}570{,}796\;\text{molecules}, \\
\frac{N(50)}{N(\infty)} &= 1 - e^{-0.5} \approx 39.3\%.
\end{aligned}
$$

The substitution $u = r^2 / 5000$ succeeds precisely because of the Jacobian factor $r$; forgetting $r$ leaves $\int e^{-r^2/5000}\,dr$, which has no elementary antiderivative and gives the wrong physical quantity.

## Common mistakes

- Omitting the Jacobian factor $r$ in polar area integrals $dA = r\,dr\,d\theta$.
- Concluding a local minimum from $f_{xx} > 0$ alone without checking $D = f_{xx} f_{yy} - (f_{xy})^2 > 0$.
- Solving the Lagrange gradient equations $\nabla A = \lambda \nabla g$ but forgetting to apply the constraint $g = 0$ to fix the scale.
- Treating $\lambda$ as a throwaway variable; under regularity it equals the sensitivity of the optimal objective to the constraint level.

## Worked example

**Problem.** An open-topped cylindrical dish (bottom disk and side wall, no lid) must hold $V = 100\;\mathrm{cm}^3$. What dimensions minimize the wall material?

**Step 1 (Lagrange system).** Minimize $A(r, h) = \pi r^2 + 2\pi r h$ subject to $g(r, h) = \pi r^2 h - V = 0$:

$$
\begin{aligned}
\frac{\partial A}{\partial r} &= 2\pi r + 2\pi h = \lambda \cdot 2\pi r h, \\
\frac{\partial A}{\partial h} &= 2\pi r = \lambda \cdot \pi r^2 \implies \lambda = \frac{2}{r}.
\end{aligned}
$$

Substituting $\lambda = 2/r$ into the first equation gives $2\pi r + 2\pi h = 4\pi h$, so $2\pi r = 2\pi h$ and therefore $h = r$.

**Step 2 (apply constraint).** Setting $h = r$ in $\pi r^2 h = V$ gives

$$
\pi r^3 = V \implies r = h = \left(\frac{V}{\pi}\right)^{1/3} = \left(\frac{100}{\pi}\right)^{1/3} \approx 3.169\;\mathrm{cm}.
$$

**Step 3 (minimum area and interpretation).** Substituting $h = r$ into $A$ yields

$$
A = \pi r^2 + 2\pi r^2 = 3\pi r^2 \approx 94.7\;\mathrm{cm}^2.
$$

Removing the lid makes the optimal dish squatter ($h = r$ instead of $h = 2r$), because widening the base no longer incurs the area cost of a top end.

## Limits of this lesson

All values are synthetic. The density field is a fixed illustration and the vessel model ignores wall thickness, manufacturing tolerances and operational constraints.
