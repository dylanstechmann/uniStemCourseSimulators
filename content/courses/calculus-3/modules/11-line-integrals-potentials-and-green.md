# Line integrals, potentials and Green's theorem

## Learning objectives

1. Distinguish scalar arc-length integrals from oriented vector work integrals.
2. Calculate potential differences and test when a field is conservative.
3. Relate planar circulation to a curl integral while checking orientation and domain holes.

## Two kinds of path accumulation

Given a smooth parameterized curve $\mathbf{r}(t)$ for $a \le t \le b$, a scalar field $C$ integrates against the nonnegative arc-length element $ds = \|\mathbf{r}'(t)\|\,dt$, whereas a vector field $\mathbf{F}$ integrates against the oriented tangent displacement $d\mathbf{r} = \mathbf{r}'(t)\,dt$:

$$
\begin{aligned}
\text{Scalar arc-length integral:} \qquad &\int_C C\,ds = \int_a^b C\bigl(\mathbf{r}(t)\bigr)\,\|\mathbf{r}'(t)\|\,dt, \\
\text{Oriented vector work/circulation:} \qquad &\int_C \mathbf{F} \cdot d\mathbf{r} = \int_a^b \mathbf{F}\bigl(\mathbf{r}(t)\bigr) \cdot \mathbf{r}'(t)\,dt.
\end{aligned}
$$

Reversing a single traversal preserves the scalar arc-length integral ($\int_{-C} C\,ds = \int_C C\,ds$) but negates the vector line integral ($\int_{-C} \mathbf{F}\cdot d\mathbf{r} = -\int_C \mathbf{F}\cdot d\mathbf{r}$). A physical work interpretation also requires compatible force and displacement units.

For the synthetic straight path $\mathbf{r}(t) = (3t, 4t)$, $0 \le t \le 1$, and scalar field $C(x, y) = x$, the tangent velocity is $\mathbf{r}'(t) = (3, 4)$ with constant speed $\|\mathbf{r}'(t)\| = \sqrt{3^2 + 4^2} = 5$, and $C(\mathbf{r}(t)) = 3t$. Thus

$$
\int_C C\,ds = \int_0^1 (3t)(5)\,dt = \int_0^1 15t\,dt = \left[\frac{15}{2}\,t^2\right]_0^1 = 7.5
$$

in the corresponding scalar-times-length units. Omitting the speed factor $5$ would integrate with respect to the parameter $t$ instead of arc length $s$. Replacing arc length by endpoint displacement works only because this particular path is a straight one-way segment.

## A potential supplies endpoint values

A vector field $\mathbf{F}$ is **conservative** on a domain $\Omega$ if $\mathbf{F} = \nabla\varphi$ for some $C^1$ scalar potential $\varphi$ defined on all of $\Omega$. Along any smooth path $\mathbf{r}(t)$ from $\mathbf{a} = \mathbf{r}(a)$ to $\mathbf{b} = \mathbf{r}(b)$ lying inside $\Omega$, the chain rule turns the integrand into an exact time derivative, giving the Fundamental Theorem of Line Integrals:

$$
\int_C \nabla\varphi \cdot d\mathbf{r}
= \int_a^b \nabla\varphi\bigl(\mathbf{r}(t)\bigr) \cdot \mathbf{r}'(t)\,dt
= \int_a^b \frac{d}{dt}\,\varphi\bigl(\mathbf{r}(t)\bigr)\,dt
= \varphi(\mathbf{b}) - \varphi(\mathbf{a}).
$$

Take the planar field $\mathbf{F}(x, y) = (2xy, x^2)$. Checking partial derivatives confirms $\mathbf{F} = \nabla\varphi$ globally on $\mathbb{R}^2$ for $\varphi(x, y) = x^2 y$. Therefore:

$$
\begin{aligned}
\text{From } (0, 0) \text{ to } (2, 1): &\quad \int_C \mathbf{F} \cdot d\mathbf{r} = \varphi(2, 1) - \varphi(0, 0) = (2^2)(1) - 0 = 4, \\[4pt]
\text{Along } \mathbf{r}(t) = (t, t^2),\; 0 \le t \le 1: &\quad \int_0^1 (2t^3, t^2) \cdot (1, 2t)\,dt = \int_0^1 4t^3\,dt = 1 = \varphi(1, 1) - \varphi(0, 0).
\end{aligned}
$$

Path independence does not mean every pair of endpoints yields the same work; it means *fixed* endpoints yield the same work along every admissible path inside $\Omega$. Consequently, every closed loop inside the potential's domain has zero circulation ($\oint_C \nabla\varphi \cdot d\mathbf{r} = 0$). A field may also admit a potential only on a restricted subdomain; that domain is an essential part of the claim.

For a $C^1$ planar field $\mathbf{F} = (P, Q)$ on an open set $\Omega$, equality of mixed partials ($\varphi_{xy} = \varphi_{yx}$) yields the necessary local condition

$$
\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} = 0.
$$

If $\Omega$ is **simply connected** (every closed loop in $\Omega$ can be shrunk to a point without leaving $\Omega$), this zero-curl condition is also sufficient for a global potential on $\Omega$. A hole in $\Omega$ can obstruct the global conclusion. "Curl zero" must always be paired with domain topology rather than treated as a universal certificate of path independence.

## Circulation and Green's theorem

Let $D \subset \mathbb{R}^2$ be a compact region bounded by a positively oriented, piecewise smooth, simple closed curve $\partial D$, and let $\mathbf{F} = (P, Q)$ be $C^1$ on an open neighborhood of $D$. Green's circulation theorem states

$$
\oint_{\partial D} \bigl(P\,dx + Q\,dy\bigr)
= \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dA.
$$

Positive orientation keeps the interior of $D$ on the left as one walks along $\partial D$: counterclockwise on an outer boundary, and clockwise on the inner boundary of any hole.

For the rotation field $\mathbf{F}(x, y) = (-y, x)$, the scalar curl is constant: $Q_x - P_y = 1 - (-1) = 2$. Comparing direct parameterization with Green's theorem on the unit disk $D_1$ and rectangle $R = [0, 2] \times [0, 1]$ gives

$$
\begin{aligned}
\text{Unit circle } \mathbf{r}(t) = (\cos t, \sin t): &\quad
\oint_{\partial D_1} \mathbf{F} \cdot d\mathbf{r} = \int_0^{2\pi} (-\sin t, \cos t) \cdot (-\sin t, \cos t)\,dt = \int_0^{2\pi} 1\,dt = 2\pi, \\
&\quad \iint_{D_1} 2\,dA = 2 \cdot \operatorname{Area}(D_1) = 2\pi; \\[6pt]
\text{Rectangle } R = [0, 2] \times [0, 1]: &\quad
\oint_{\partial R} \mathbf{F} \cdot d\mathbf{r} = \iint_R 2\,dA = 2 \times (2 \cdot 1) = 4.
\end{aligned}
$$

Reversing either boundary orientation negates the circulation ($-2\pi$ and $-4$). The geometric region in Green's theorem must match the oriented boundary: a self-crossing path or a loop traversed multiple times requires splitting or multiplicity accounting rather than applying the simple-boundary formula blindly.

## A hole changes the conclusion

Consider the planar vortex field defined on the punctured plane $\mathbb{R}^2 \setminus \{(0, 0)\}$:

$$
\mathbf{F}(x, y) = \left(-\frac{y}{x^2 + y^2},\; \frac{x}{x^2 + y^2}\right), \qquad (x, y) \ne (0, 0).
$$

Direct differentiation away from the origin shows its scalar curl vanishes identically:

$$
\begin{aligned}
\frac{\partial Q}{\partial x} &= \frac{(x^2 + y^2) - x(2x)}{(x^2 + y^2)^2} = \frac{y^2 - x^2}{(x^2 + y^2)^2}, \\
\frac{\partial P}{\partial y} &= -\frac{(x^2 + y^2) - y(2y)}{(x^2 + y^2)^2} = \frac{y^2 - x^2}{(x^2 + y^2)^2}, \\
\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y} &= 0 \qquad \forall (x, y) \ne (0, 0).
\end{aligned}
$$

Yet on the counterclockwise unit circle $C_1$: $\mathbf{r}(t) = (\cos t, \sin t)$, $0 \le t \le 2\pi$,

$$
\oint_{C_1} \mathbf{F} \cdot d\mathbf{r}
= \int_0^{2\pi} (-\sin t, \cos t) \cdot (-\sin t, \cos t)\,dt = 2\pi \ne 0.
$$

This does **not** contradict Green's theorem: $\mathbf{F}$ is singular at the origin inside the unit disk, so the $C^1$ hypothesis fails on the disk (and $\mathbb{R}^2 \setminus \{(0, 0)\}$ is not simply connected).

On an annulus $A = \{r_0 \le r \le 1\}$ excluding the origin ($0 < r_0 < 1$), $\mathbf{F}$ is smooth throughout $A$, and Green's theorem applies to the complete oriented boundary $\partial A = C_{\text{outer}}^{(\text{CCW})} \cup C_{\text{inner}}^{(\text{CW})}$:

$$
\oint_{C_{\text{outer}}^{(\text{CCW})}} \mathbf{F} \cdot d\mathbf{r}
+ \oint_{C_{\text{inner}}^{(\text{CW})}} \mathbf{F} \cdot d\mathbf{r}
= 2\pi + (-2\pi) = 0 = \iint_A (Q_x - P_y)\,dA.
$$

Omitting the clockwise inner boundary changes the topological boundary of $A$ and breaks the theorem identity.

## Worked example

Compare the conservative field $\mathbf{F}_1 = (2xy, x^2)$, the rotation field $\mathbf{F}_2 = (-y, x)$, and the vortex field $\mathbf{F}_3 = (-y/(x^2 + y^2),\, x/(x^2 + y^2))$. For $\mathbf{F}_1$, identifying $\varphi = x^2 y$ gives work $\varphi(2, 1) - \varphi(0, 0) = 4$ from $(0, 0)$ to $(2, 1)$ along any smooth path. For $\mathbf{F}_2$, the counterclockwise unit circle has curl integral $2 \times \pi = 2\pi$, matching direct parameterization. For $\mathbf{F}_3$, the unit circle integral is still $2\pi$ even though $Q_x - P_y = 0$ everywhere away from $(0, 0)$: the excised origin prevents applying Green's theorem to the filled disk. Formula, orientation and domain topology all jointly govern the answer.

## Common mistakes and checks

Do not substitute scalar $ds$ for vector $d\mathbf{r}$ in work integrals, and do not drop $\|\mathbf{r}'(t)\|$ from a scalar line integral. Do not infer a global potential from $Q_x - P_y = 0$ without checking simple connectivity and singularities. State the loop orientation and every hole's boundary direction explicitly. Verify any candidate potential $\varphi$ by differentiating *every* coordinate component ($\varphi_x = P$ and $\varphi_y = Q$); matching only one component leaves an undetermined function of the other variable.

## Limits of this lesson

Fields and curves are synthetic. The lesson develops selected smooth planar examples and a domain counterexample, not every generalized form of Green's theorem. It establishes no physical vortex mechanism or force law. Practice checks selected values and conditions, not proof quality. Original instruction has substantial AI assistance; the package remains partial, unreviewed and formative-only.
