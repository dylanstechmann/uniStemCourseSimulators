# Implicit branches and local surface charts

Differentiating a constraint supplies a candidate derivative, but it also requires a chosen branch and a usable coordinate chart. The earlier held-variable reading tracks differential constraints algebraically. This original foundation makes local graph assumptions explicit, derives exact second derivatives without freezing varying denominators, and distinguishes a failed coordinate chart from a genuinely singular geometric object. All fields, surfaces and paths are synthetic mathematics, not measured surfaces.

## When an equation defines a local graph

Suppose a continuously differentiable ($C^1$) scalar function $F(x, y, z)$ satisfies $F(x_0, y_0, z_0) = 0$ and the nonvanishing partial-derivative condition $F_z(x_0, y_0, z_0) \ne 0$. The **Implicit Function Theorem** guarantees an open neighborhood $U$ of $(x_0, y_0)$ and an open interval $I$ around $z_0$ on which the equation $F(x, y, z) = 0$ defines a locally unique $C^1$ graph $z = g(x, y)$ passing through $(x_0, y_0, z_0)$. Differentiating the identity $F(x, y, g(x, y)) = 0$ by the multivariable chain rule yields the first partial derivatives of the local chart:

$$
\begin{aligned}
F_x + F_z\,g_x &= 0 \implies g_x(x, y) = -\frac{F_x\bigl(x, y, g(x, y)\bigr)}{F_z\bigl(x, y, g(x, y)\bigr)}, \\[6pt]
F_y + F_z\,g_y &= 0 \implies g_y(x, y) = -\frac{F_y\bigl(x, y, g(x, y)\bigr)}{F_z\bigl(x, y, g(x, y)\bigr)}.
\end{aligned}
$$

This guarantee is strictly **local**: it neither selects a single global branch over the entire domain nor proves that every input $(x, y)$ admits a real solution $z$. Conversely, a vanishing partial $F_z(x_0, y_0, z_0) = 0$ means only that this *sufficient* theorem hypothesis fails for solving $z$ as a smooth graph over $(x, y)$; it does not automatically prove that no differentiable graph exists for every equation. One must inspect the actual relation and alternative coordinate projections before drawing a stronger negative conclusion.

If a smooth surface has nonzero full gradient $\nabla F = (F_x, F_y, F_z) \ne \mathbf{0}$ at a point where $F_z = 0$, then either $F_x \ne 0$ or $F_y \ne 0$, so solving for $x = h(y, z)$ or $y = k(x, z)$ supplies a valid local chart there. On the unit sphere along its equator $z = 0$, the upper-$z$ graph chart becomes vertical ($F_z = 2z = 0$) while the sphere itself remains completely smooth. Chart failure and geometric singularity are distinct mathematical statements.

## Worked upper-sphere chart

Consider the unit sphere $F(x, y, z) = x^2 + y^2 + z^2 - 1 = 0$ and select the positive upper-hemisphere branch $z = g(x, y) = \sqrt{1 - x^2 - y^2}$ for $x^2 + y^2 < 1$. Because $F_x = 2x$, $F_y = 2y$, and $F_z = 2z > 0$ on the open upper hemisphere, the implicit first derivatives and graph surface-area factor are

$$
\begin{aligned}
g_x &= -\frac{2x}{2z} = -\frac{x}{z}, \qquad
g_y = -\frac{2y}{2z} = -\frac{y}{z}, \\[4pt]
\mathbf{r}_x \times \mathbf{r}_y &= (-g_x,\, -g_y,\, 1), \qquad
\sqrt{1 + g_x^2 + g_y^2} = \sqrt{1 + \frac{x^2 + y^2}{z^2}} = \sqrt{\frac{z^2 + x^2 + y^2}{z^2}} = \frac{1}{z}.
\end{aligned}
$$

At the point $(0.6, 0, 0.8)$ on the upper sphere, these formulas evaluate to

$$
g_x(0.6, 0) = -\frac{0.6}{0.8} = -0.75, \qquad
g_y(0.6, 0) = 0, \qquad
\sqrt{1 + g_x^2 + g_y^2} = \frac{1}{0.8} = 1.25.
$$

This scalar factor $1.25$ is not a flat planar change-of-variables Jacobian; it converts projected $xy$-area $dx\,dy$ into curved graph surface area $dS = \sqrt{1 + g_x^2 + g_y^2}\,dx\,dy$. Surface flux integrals instead use the oriented area vector $d\mathbf{S} = (-g_x, -g_y, 1)\,dx\,dy$ directly; multiplying that vector by $\sqrt{1 + g_x^2 + g_y^2}$ a second time would double-count the geometric stretch factor.

## Distinct rehearsal and second derivatives

Now evaluate the same upper-sphere chart at the distinct rehearsal point $\left(\tfrac{1}{3},\, \tfrac{2}{3},\, \tfrac{2}{3}\right)$ (verified on the sphere: $\tfrac{1}{9} + \tfrac{4}{9} + \tfrac{4}{9} = 1$). The first slopes and scalar graph area factor are

$$
g_x = -\frac{1/3}{2/3} = -\frac{1}{2}, \qquad
g_y = -\frac{2/3}{2/3} = -1, \qquad
\sqrt{1 + g_x^2 + g_y^2} = \sqrt{1 + \frac{1}{4} + 1} = \frac{3}{2}.
$$

To find second derivatives implicitly, differentiate $g_x = -x/z$ and $g_y = -y/z$ *while remembering that $z = g(x, y)$ varies with both $x$ and $y$* — never freeze the denominator $z$ as a constant:

$$
\begin{aligned}
g_{xx} &= \frac{\partial}{\partial x}\!\left(-\frac{x}{z}\right)
= -\frac{z - x\,g_x}{z^2}
= -\frac{1}{z} - \frac{x^2}{z^3}, \\[6pt]
g_{xy} &= \frac{\partial}{\partial y}\!\left(-\frac{x}{z}\right)
= \frac{x\,g_y}{z^2}
= -\frac{xy}{z^3}, \\[6pt]
g_{yy} &= \frac{\partial}{\partial y}\!\left(-\frac{y}{z}\right)
= -\frac{z - y\,g_y}{z^2}
= -\frac{1}{z} - \frac{y^2}{z^3}.
\end{aligned}
$$

Evaluating all three Hessian entries at $\left(\tfrac{1}{3},\, \tfrac{2}{3},\, \tfrac{2}{3}\right)$ (where $z = 2/3$ and $z^3 = 8/27$) gives

$$
\begin{aligned}
g_{xx} &= -\frac{3}{2} - \frac{1/9}{8/27} = -\frac{3}{2} - \frac{3}{8} = -\frac{15}{8}, \\
g_{xy} &= -\frac{2/9}{8/27} = -\frac{3}{4}, \\
g_{yy} &= -\frac{3}{2} - \frac{4/9}{8/27} = -\frac{3}{2} - \frac{3}{2} = -3.
\end{aligned}
$$

Directly differentiating the explicit square root $g(x, y) = (1 - x^2 - y^2)^{1/2}$ twice provides an independent algebraic check on every entry. Notice also that Hessian values at a single point do not bound the Taylor linearization error across a neighborhood; a certified remainder bound requires bounding $\|H_g\|$ throughout the whole displacement segment.

Now consider a smooth curve constrained to the upper sphere passing through $\left(\tfrac{1}{3},\, \tfrac{2}{3},\, \tfrac{2}{3}\right)$ with horizontal velocity components $\dot{x} = 0.1$ and $\dot{y} = 0.05$. Differentiating $z(t) = g(x(t), y(t))$ gives the vertical velocity and three-dimensional speed:

$$
\begin{aligned}
\dot{z} &= g_x\,\dot{x} + g_y\,\dot{y}
= \left(-\frac{1}{2}\right)(0.1) + (-1)(0.05) = -0.1, \\
\|\mathbf{v}\| &= \sqrt{\dot{x}^2 + \dot{y}^2 + \dot{z}^2}
= \sqrt{(0.1)^2 + (0.05)^2 + (-0.1)^2}
= \sqrt{0.0225} = 0.15.
\end{aligned}
$$

Checking orthogonality against the sphere's normal vector $\nabla F = (2x, 2y, 2z) = \left(\tfrac{2}{3}, \tfrac{4}{3}, \tfrac{4}{3}\right)$ confirms $\nabla F \cdot \mathbf{v} = \tfrac{2}{3}(0.1) + \tfrac{4}{3}(0.05) + \tfrac{4}{3}(-0.1) = 0$. This tangency condition enforces motion along the constraint surface; it does not mean the curve is stationary.

## A fold exposes local and global distinctions

Examine the separate planar implicit curve $F(x, y) = y^3 - 3y + x = 0$. Its partial derivatives are $F_x = 1$ and $F_y = 3y^2 - 3$.

At the origin $(0, 0)$, $F_y(0, 0) = -3 \ne 0$, so the Implicit Function Theorem yields a unique local branch $y(x)$ near $(0, 0)$ with derivative

$$
y'(0) = -\frac{F_x(0, 0)}{F_y(0, 0)} = -\frac{1}{-3} = \frac{1}{3}.
$$

Yet globally at $x = 0$, the cubic equation $y^3 - 3y = y(y^2 - 3) = 0$ has **three** distinct real solutions: $y \in \{-\sqrt{3},\, 0,\, \sqrt{3}\}$. Local uniqueness near one selected point never erases distant branches of the same global level set.

At the fold point $(2, 1)$, $F_y(2, 1) = 3(1)^2 - 3 = 0$ while $F_x(2, 1) = 1 \ne 0$. Solving the relation explicitly in the *other* direction gives a smooth global graph $x = 3y - y^3$, whose first and second derivatives at $y = 1$ satisfy

$$
x(1) = 2, \qquad \frac{dx}{dy}(1) = 3 - 3(1)^2 = 0, \qquad \frac{d^2 x}{dy^2}(1) = -6(1) = -6 < 0.
$$

Thus $x(y)$ achieves a strict local maximum of $2$ at $y = 1$: near $(2, 1)$ there are two real $y$-values for $x < 2$ and zero nearby $y$-values for $x > 2$. Consequently, no single differentiable function $y(x)$ can represent the curve on an open neighborhood of $x = 2$. Nevertheless, the curve itself is completely smooth and regular at $(2, 1)$ because $\nabla F(2, 1) = (1, 0) \ne \mathbf{0}$ and $x(y) = 3y - y^3$ is a regular horizontal chart.

Notice that the explicit fold geometry — not the condition $F_y = 0$ by itself — establishes graph failure here. By contrast, the equation $G(x, y) = (y - x)^3 = 0$ has $\nabla G = (0, 0)$ at every point along its solution set, yet still defines the perfectly smooth global graph $y = x$. Always distinguish a geometric curve or surface, its particular algebraic equation, and the hypotheses of a given theorem.

## Verification and scope

Always record the base point, selected branch, held variables, nonvanishing partial condition ($F_z \ne 0$ or $F_y \ne 0$), first and second derivatives, and an independent substitution check. Cross-check implicit derivatives against explicit branch differentiation whenever a closed form exists, and verify every constrained path velocity against $\nabla F \cdot \mathbf{v} = 0$. Local coordinate charts support surface integrals and constrained optimization, but they never supply global extrema or boundary comparisons automatically.

[MIT OCW 18.02SC Fall 2010 Unit 2](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/2.-partial-derivatives/) and its constrained-differential scope are link-only comparators. This selected local-branch/fold extension clarifies those operations without claiming general manifold theory. All explanations, points and problems are original and AI-assisted; no source proof, problem, figure or data is imported. Broader analysis, measured workload and qualified review remain open; the course stays partial and unreviewed.
