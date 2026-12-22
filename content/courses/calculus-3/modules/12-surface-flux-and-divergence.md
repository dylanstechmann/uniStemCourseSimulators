# Surface flux and the divergence theorem

## Learning objectives

1. Construct an oriented area element for a parameterized or graph surface.
2. Compute selected surface fluxes directly and by a volume divergence integral.
3. Interpret negative outward transfer, closed boundaries and field regularity.

## Density versus total transfer

A vector flux $\mathbf{J}$ describes amount crossing unit area per unit time in each spatial direction. Given a unit normal field $\mathbf{n}$ on an oriented surface $S$, the dot product $\mathbf{J} \cdot \mathbf{n}$ is the signed normal flux density, and the total transfer rate across $S$ is the surface flux integral

$$
Q_S = \iint_S \mathbf{J} \cdot \mathbf{n}\,dA = \iint_S \mathbf{J} \cdot d\mathbf{A}.
$$

Multiplying a flux density by area converts units from amount/(area·time) to amount/time. A negative flux across an outward-oriented boundary indicates net *inward* transfer, not a negative amount stored inside the region.

For a smooth parameterized surface $\mathbf{r}(u, v)$ over a parameter region $R$, the tangent vectors $\mathbf{r}_u$ and $\mathbf{r}_v$ define the oriented area vector $d\mathbf{A}$ and scalar area element $dA$:

$$
\begin{aligned}
d\mathbf{A} &= (\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv, \qquad
dA = \|\mathbf{r}_u \times \mathbf{r}_v\|\,du\,dv, \\
\iint_S \mathbf{J} \cdot d\mathbf{A}
&= \iint_R \mathbf{J}\bigl(\mathbf{r}(u, v)\bigr) \cdot (\mathbf{r}_u \times \mathbf{r}_v)\,du\,dv,
\end{aligned}
$$

with cross-product order chosen to match the declared orientation ($\mathbf{r}_u \times \mathbf{r}_v$ or $\mathbf{r}_v \times \mathbf{r}_u$). Equivalently, writing $\mathbf{n} = (\mathbf{r}_u \times \mathbf{r}_v) / \|\mathbf{r}_u \times \mathbf{r}_v\|$ cancels $\|\mathbf{r}_u \times \mathbf{r}_v\|$ against $dA$: do not normalize the cross product and forget $dA$, and do not multiply by $\|\mathbf{r}_u \times \mathbf{r}_v\|$ twice.

## A sloped graph

For a smooth graph $z = g(x, y)$ parameterized by $\mathbf{r}(x, y) = (x, y, g(x, y))$ over a planar domain $D$, the partial tangents are $\mathbf{r}_x = (1, 0, g_x)$ and $\mathbf{r}_y = (0, 1, g_y)$. Their cross product gives the **upward** oriented area vector and scalar surface-area factor:

$$
\begin{aligned}
\mathbf{r}_x \times \mathbf{r}_y &= (-g_x,\, -g_y,\, 1), \\
d\mathbf{A} &= (-g_x,\, -g_y,\, 1)\,dx\,dy, \qquad
dA = \sqrt{1 + g_x^2 + g_y^2}\,dx\,dy.
\end{aligned}
$$

Consider the sloped synthetic patch $z = g(x, y) = x + y$ over the unit square $D = [0, 1] \times [0, 1]$. Here $g_x = 1$ and $g_y = 1$, so

$$
\mathbf{r}_x \times \mathbf{r}_y = (-1, -1, 1), \qquad
\operatorname{Area}(S) = \int_0^1 \int_0^1 \sqrt{1 + 1^2 + 1^2}\,dx\,dy = \sqrt{3}, \qquad
\mathbf{n} = \frac{(-1, -1, 1)}{\sqrt{3}}.
$$

Evaluating upward flux through $S$ for the vertical field $\mathbf{J}_1 = (0, 0, z)$ and the constant field $\mathbf{J}_2 = (2, 0, 5)$ gives

$$
\begin{aligned}
\iint_S \mathbf{J}_1 \cdot d\mathbf{A}
&= \int_0^1 \int_0^1 (0, 0, x + y) \cdot (-1, -1, 1)\,dx\,dy
= \int_0^1 \int_0^1 (x + y)\,dx\,dy = 1, \\[4pt]
\iint_S \mathbf{J}_2 \cdot d\mathbf{A}
&= \int_0^1 \int_0^1 (2, 0, 5) \cdot (-1, -1, 1)\,dx\,dy
= \int_0^1 \int_0^1 (-2 + 0 + 5)\,dx\,dy = 3.
\end{aligned}
$$

Notice two essential features: in $\mathbf{J}_1$, the slope factor $\sqrt{3}$ cancels automatically through $d\mathbf{A} = (-g_x, -g_y, 1)\,dx\,dy$ and must not be multiplied in a second time; in $\mathbf{J}_2$, the horizontal component $J_x = 2$ contributes $-2$ because the plane is tilted. Reversing the normal to downward negates both fluxes ($-1$ and $-3$) while leaving the surface area $\sqrt{3}$ unchanged. For a closed surface, "outward" relative to the enclosed volume replaces "upward" and points in different coordinate directions on different faces.

## Divergence and a closed boundary

Let $V \subset \mathbb{R}^3$ be a compact solid region with a piecewise smooth, closed, outward-oriented boundary surface $\partial V$, and let $\mathbf{J} = (J_x, J_y, J_z)$ be $C^1$ on an open neighborhood of $V$. Gauss's **divergence theorem** states

$$
\iint_{\partial V} \mathbf{J} \cdot \mathbf{n}\,dA
= \iiint_V (\nabla \cdot \mathbf{J})\,dV, \qquad
\nabla \cdot \mathbf{J} = \frac{\partial J_x}{\partial x} + \frac{\partial J_y}{\partial y} + \frac{\partial J_z}{\partial z}.
$$

The boundary $\partial V$ must include *every* enclosing face. Applying the divergence theorem to an open patch without its closing surfaces computes the wrong quantity.

**Unit sphere check.** For $\mathbf{J}(x, y, z) = (x, y, z)$ on the unit ball $V = \{x^2 + y^2 + z^2 \le 1\}$, $\nabla \cdot \mathbf{J} = 1 + 1 + 1 = 3$. On $\partial V$, $\mathbf{n} = (x, y, z)$ gives $\mathbf{J} \cdot \mathbf{n} = 1$ everywhere:

$$
\iint_{\partial V} \mathbf{J} \cdot \mathbf{n}\,dA = 1 \cdot 4\pi = 4\pi, \qquad
\iiint_V 3\,dV = 3 \cdot \frac{4\pi}{3} = 4\pi.
$$

**Non-uniform divergence on a box.** For $\mathbf{J}(x, y, z) = (x^2, y, z)$ on the rectangular box $V = [0, 2] \times [0, 1] \times [0, 1]$, $\nabla \cdot \mathbf{J} = 2x + 1 + 1 = 2x + 2$ varies with $x$. Both the volume integral and the sum over all six outward faces give $8$:

$$
\begin{aligned}
\iiint_V (2x + 2)\,dV &= \int_0^1 \int_0^1 \int_0^2 (2x + 2)\,dx\,dy\,dz
= \left[x^2 + 2x\right]_0^2 \cdot 1 \cdot 1 = 8, \\[4pt]
\iint_{\partial V} \mathbf{J} \cdot \mathbf{n}\,dA
&= \underbrace{2^2 \cdot (1 \times 1)}_{x = 2} + \underbrace{1 \cdot (2 \times 1)}_{y = 1} + \underbrace{1 \cdot (2 \times 1)}_{z = 1} + \underbrace{0 + 0 + 0}_{x, y, z = 0}
= 4 + 2 + 2 = 8.
\end{aligned}
$$

Each face area matters ($1$ on the $x$-faces versus $2$ on the $y$- and $z$-faces), and the varying derivative $2x + 2$ cannot simply be evaluated at one arbitrary interior point and multiplied by volume.

## Diffusion sign

Consider the synthetic concentration field $C(x, y, z) = 10 + x^2 + y^2 + z^2$ with constant diffusivity $D = 0.5$ in consistent units. By Fick's first law, the diffusive flux vector is

$$
\mathbf{J} = -D\,\nabla C = -0.5\,(2x, 2y, 2z) = (-x, -y, -z), \qquad
\nabla \cdot \mathbf{J} = -3.
$$

On the closed sphere $S_2$ of radius $R = 2$ (outward unit normal $\mathbf{n} = \mathbf{r}/2$, surface area $4\pi R^2 = 16\pi$, enclosed volume $\tfrac{4}{3}\pi R^3 = 32\pi/3$), both routes give the same negative outward transfer:

$$
\begin{aligned}
\iint_{S_2} \mathbf{J} \cdot \mathbf{n}\,dA
&= \iint_{S_2} (-\mathbf{r}) \cdot \left(\frac{\mathbf{r}}{2}\right) dA
= (-2)(16\pi) = -32\pi, \\
\iiint_{V_2} (\nabla \cdot \mathbf{J})\,dV
&= (-3)\left(\frac{32\pi}{3}\right) = -32\pi.
\end{aligned}
$$

The negative sign represents net **inward** supply, because concentration increases radially outward and molecules diffuse down their gradient toward the interior.

If diffusivity $D(x, y, z)$ varies spatially, the product rule for divergence yields

$$
\nabla \cdot (-D\,\nabla C) = -\nabla D \cdot \nabla C - D\,\nabla^2 C.
$$

Replacing $\nabla \cdot (-D\nabla C)$ by $-D\nabla^2 C$ requires spatially constant $D$. Note also that an irregular closed boundary still satisfies the divergence theorem provided it is closed and piecewise smooth and $\mathbf{J}$ is $C^1$ throughout the enclosed volume; singularities inside $V$ require separate treatment.

## Worked example

For the sloped patch $z = x + y$ over $[0, 1]^2$, form the cross product $(1, 0, 1) \times (0, 1, 1) = (-1, -1, 1)$. Its norm $\sqrt{3}$ confirms the surface area $\sqrt{3}$. Dotting $\mathbf{J} = (0, 0, z)$ into $(-1, -1, 1)$ gives the integrand $x + y$ and total flux $1$.

For the diffusive sphere of radius $2$, dot $\mathbf{J} = -\mathbf{r}$ with the outward unit normal $\mathbf{n} = \mathbf{r}/2$ to obtain constant outward flux density $\mathbf{J} \cdot \mathbf{n} = -2$, integrate over area $16\pi$ to get $-32\pi$, and verify against the volume integral $(-3)(32\pi/3) = -32\pi$. The first surface is open and oriented upward; the second is closed and oriented outward.

## Common mistakes and checks

Do not sum unsigned face magnitudes when calculating net outward flux. Do not omit a closing face when applying the divergence theorem. Keep flux-density units (amount/(area·time)) distinct from transfer-rate units (amount/time). Inspect the entire enclosed volume for singularities and smoothness before invoking the divergence theorem. Verify an oriented area vector's *direction* (upward or outward) as well as its magnitude.

## Limits of this lesson

All fields, diffusivities and geometries are synthetic teaching constructions, with no real tissue parameter, oxygen experiment or device specification. The lesson covers selected regular surfaces and constant scalar diffusivity, not general tensor transport. Practice checks calculations and conditions rather than a written theorem proof. Original content was developed with substantial AI assistance. The package remains partial, unreviewed and formative-only.
