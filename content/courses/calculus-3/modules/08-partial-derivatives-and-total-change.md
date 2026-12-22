# Partial derivatives and total change

## Learning objectives

1. Calculate partial and mixed derivatives while stating which variables are held fixed.
2. Use tangent planes and the multivariable chain rule for local change along a path.
3. Distinguish differentiability from isolated partial derivatives and bound a local remainder.

## Holding a coordinate fixed

For a scalar function $f(x, y)$, the partial derivative $f_x = \partial f / \partial x$ measures change with respect to $x$ while $y$ stays fixed; $f_y = \partial f / \partial y$ holds $x$ fixed while varying $y$. Neither automatically gives the change along a path where both coordinates vary.

For the synthetic dimensionless field $f(x, y) = x^2 y + \sin y$, differentiating coordinate by coordinate and evaluating at $(2, 0)$ yields

$$
\begin{aligned}
f_x(x, y) &= 2xy, & f_x(2, 0) &= 0, \\
f_y(x, y) &= x^2 + \cos y, & f_y(2, 0) &= 2^2 + \cos 0 = 5.
\end{aligned}
$$

A zero $x$-partial at $(2, 0)$ does not mean the field is constant in a neighborhood; the $y$-direction still has slope $5$.

Computing the mixed second partial derivatives gives

$$
f_{xy}(x, y) = \frac{\partial}{\partial y}(2xy) = 2x, \qquad
f_{yx}(x, y) = \frac{\partial}{\partial x}(x^2 + \cos y) = 2x, \qquad
f_{xy}(2, 0) = f_{yx}(2, 0) = 4.
$$

Their equality here follows from Clairaut's (Schwarz's) theorem: continuity of the mixed second partials in an open neighborhood of the point is a sufficient condition for $f_{xy} = f_{yx}$. Equality is not obtained simply by swapping differentiation symbols without checking that the required derivatives exist and satisfy the theorem's hypotheses.

The gradient $\nabla f = (f_x, f_y)$ collects coordinate slopes and acts on a displacement $\mathbf{h} = (h_x, h_y)$ through the dot product $\nabla f \cdot \mathbf{h}$. Coordinates need a consistent physical scale if a Euclidean gradient norm $\|\nabla f\|$ is interpreted as slope per distance. When variables represent different physical kinds — such as time and temperature — their partials have different units and must not be combined into an unqualified spatial magnitude.

## Differentiability and a tangent plane

A function $f$ is **differentiable** at $\mathbf{a} = (a_x, a_y)$ if there is a linear approximation whose error vanishes faster than $\|\mathbf{h}\| = \sqrt{h_x^2 + h_y^2}$ as $\mathbf{h} \to \mathbf{0}$ along *every* approach direction:

$$
f(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h} + R_1(\mathbf{h}), \qquad
\lim_{\mathbf{h} \to \mathbf{0}} \frac{R_1(\mathbf{h})}{\|\mathbf{h}\|} = 0.
$$

The tangent-plane approximation $L(\mathbf{a} + \mathbf{h}) = f(\mathbf{a}) + \nabla f(\mathbf{a}) \cdot \mathbf{h}$ is therefore a statement about simultaneous small changes, not merely limits along coordinate axes.

For $f(x, y) = x^2 y + \sin y$ at $\mathbf{a} = (2, 0)$, we have $f(2, 0) = 0$ and $\nabla f(2, 0) = (0, 5)$, so the tangent-plane approximation is $L(2 + h_x, h_y) = 5 h_y$. At $\mathbf{h} = (0.1, 0.02)$:

$$
\begin{aligned}
L(2.1, 0.02) &= 0 + 0(0.1) + 5(0.02) = 0.1, \\
f(2.1, 0.02) &= (2.1)^2(0.02) + \sin(0.02) = 0.0882 + 0.01999867\ldots \approx 0.108199.
\end{aligned}
$$

The discrepancy $f(2.1, 0.02) - L(2.1, 0.02) \approx 0.008199$ comes from higher-order terms beyond the tangent plane (mainly $f_{xy}(2, 0)\,h_x h_y = 4(0.1)(0.02) = 0.008$). A linear approximation need not have zero error merely because one partial derivative vanishes.

Existence of both partial derivatives does **not** guarantee continuity or differentiability. Consider the standard counterexample

$$
g(x, y) = \begin{cases}
\dfrac{xy}{x^2 + y^2}, & (x, y) \ne (0, 0), \\[8pt]
0, & (x, y) = (0, 0).
\end{cases}
$$

Along either coordinate axis ($y = 0$ or $x = 0$), $g \equiv 0$, so both partial derivatives at the origin exist and equal zero: $g_x(0, 0) = g_y(0, 0) = 0$. Yet along the diagonal $y = x$ ($x \ne 0$),

$$
g(x, x) = \frac{x^2}{x^2 + x^2} = \frac{1}{2} \ne 0 = g(0, 0).
$$

Hence $g$ is not continuous at $(0, 0)$ and cannot be differentiable there. Axis data alone miss the jump; testing a few paths can disprove a limit, but cannot prove a general two-variable limit without a uniform bound over all approach directions.

## A path makes both coordinates change

For a differentiable field $f(x, y)$ and a differentiable path $\mathbf{r}(t) = (x(t), y(t))$, the multivariable chain rule gives the total rate of change along the moving point:

$$
\frac{df}{dt} = f_x\bigl(x(t), y(t)\bigr)\,x'(t) + f_y\bigl(x(t), y(t)\bigr)\,y'(t)
= \nabla f\bigl(\mathbf{r}(t)\bigr) \cdot \mathbf{r}'(t).
$$

Evaluate the partials at the point on the path $\mathbf{r}(t)$, not at an unrelated reference center. For $x(t) = 1 + t$ and $y(t) = t^2$, at $t = 1$ the point is $(2, 1)$ with velocity $(x'(1), y'(1)) = (1, 2)$. In $f(x, y) = x^2 y + \sin y$, we have $f_x(2, 1) = 4$ and $f_y(2, 1) = 4 + \cos 1$, giving

$$
\left.\frac{df}{dt}\right|_{t=1}
= 4(1) + (4 + \cos 1)(2)
= 12 + 2\cos 1 \approx 13.080605.
$$

The two terms carry distinct meanings: $f_x x'$ records horizontal motion through the $x$-slope, and $f_y y'$ records vertical motion through the $y$-slope. Directly substituting the path into $f$ gives $F(t) = (1 + t)^2 t^2 + \sin(t^2)$, whose derivative $F'(1) = 2(2)(1) + (4)(2) + 2\cos 1 = 12 + 2\cos 1$ provides an independent check.

If the scalar field also depends explicitly on time, $f(x(t), y(t), t)$, the chain rule adds the explicit local time derivative:

$$
\frac{df}{dt} = f_x\,x'(t) + f_y\,y'(t) + f_t = \nabla f \cdot \mathbf{v} + \frac{\partial f}{\partial t}.
$$

Motion through a static spatial field and explicit evolution of the field at a fixed location are different mechanisms. Their sum is often called the material derivative for a specified velocity field $\mathbf{v}$, though the mathematical chain rule does not by itself establish that a physical fluid or particle follows that velocity.

## A bounded quadratic remainder

For the quadratic field $q(x, y) = x^2 + y^2$, the gradient is $\nabla q = (2x, 2y)$ and the Hessian is $H_q = 2I_2$ everywhere. Centered at $\mathbf{a} = (1, 2)$, the exact expansion in $\mathbf{h} = (h_x, h_y)$ is

$$
\begin{aligned}
q(1 + h_x,\, 2 + h_y) &= 5 + 2 h_x + 4 h_y + \left(h_x^2 + h_y^2\right), \\
L(1 + h_x,\, 2 + h_y) &= 5 + 2 h_x + 4 h_y, \qquad
R_1(\mathbf{h}) = h_x^2 + h_y^2 = \|\mathbf{h}\|^2.
\end{aligned}
$$

At $\mathbf{h} = (0.1, -0.2)$, the tangent prediction is $5 + 0.2 - 0.8 = 4.4$, the exact value is $(1.1)^2 + (1.8)^2 = 1.21 + 3.24 = 4.45$, and the exact error is $0.05$.

More generally, if $f$ is $C^2$ on the closed line segment joining $\mathbf{a}$ and $\mathbf{a} + \mathbf{h}$ and the Hessian operator norm satisfies $\|H_f(\mathbf{x})\|_{\mathrm{op}} \le M$ throughout that segment, Taylor's theorem bounds the linearization remainder by

$$
\bigl|f(\mathbf{a} + \mathbf{h}) - f(\mathbf{a}) - \nabla f(\mathbf{a}) \cdot \mathbf{h}\bigr|
\le \frac{1}{2}\,M\,\|\mathbf{h}\|^2.
$$

For $q(x, y) = x^2 + y^2$, $M = \|2I_2\|_{\mathrm{op}} = 2$, so the bound gives $\tfrac{1}{2}(2)(0.1^2 + (-0.2)^2) = 0.05$ — matching the exact error. For a general non-quadratic function, evaluating the Hessian at a single point does not certify a remainder bound over a whole neighborhood; the bound $M$ must hold along the entire segment.

## Worked example

For $f(x, y) = x^2 y + \sin y$, compute the symbolic derivatives $f_x = 2xy$, $f_y = x^2 + \cos y$ and $f_{xy} = 2x$ before substituting coordinates. At $(2, 0)$, $f_x = 0$, $f_y = 5$ and $f_{xy} = 4$; the displacement $\mathbf{h} = (0.1, 0.02)$ gives the tangent prediction $0.1$ (exact value $0.108199$). Along the separate path $x(t) = 1 + t$, $y(t) = t^2$ at $t = 1$, evaluate the partials at $(2, 1)$ and include both velocity components to obtain $df/dt = 12 + 2\cos 1 \approx 13.080605$. These answers differ because they address distinct questions: a static tangent plane near $(2, 0)$ versus a moving-point rate at $(2, 1)$.

## Common mistakes and checks

Do not infer continuity or differentiability solely from existing coordinate partial derivatives. Do not omit a chain-rule contribution from any moving coordinate or explicit time dependence. Keep angles in radians when differentiating $\sin y$ or $\cos y$. Distinguish exact finite change, tangent prediction and a certified error bound. A second-order Taylor bound controls mathematical linearization error under its smoothness hypotheses, not input measurement uncertainty or physical-model mismatch.

## Limits of this lesson

All fields and paths are synthetic. The lesson develops selected smooth examples and a counterexample, not a full proof of every multivariable limit theorem. Practice checks numerical derivatives and chosen interpretations, not written proofs. Original content has substantial AI assistance. Mathematical accessibility and qualified review remain outstanding; the course remains partial, unreviewed and formative-only.
