# Stokes' theorem and spatial balances

## Learning objectives

1. Relate oriented boundary circulation to curl flux through a spanning surface.
2. Apply volume balance signs to net boundary transfer, sources, sinks and storage.
3. Check smoothness, singularities and modeling assumptions before choosing a vector-field theorem.

## A boundary and its spanning surface

For an oriented, piecewise smooth surface $S \subset \mathbb{R}^3$ with positively oriented boundary curve $\partial S$ and a $C^1$ vector field $\mathbf{F} = (F_1, F_2, F_3)$ defined on an open neighborhood of $S$, **Stokes' theorem** states

$$
\oint_{\partial S} \mathbf{F} \cdot d\mathbf{r}
= \iint_S (\nabla \times \mathbf{F}) \cdot \mathbf{n}\,dA,
$$

where the three-dimensional curl is

$$
\nabla \times \mathbf{F}
= \det\begin{bmatrix}
\mathbf{i} & \mathbf{j} & \mathbf{k} \\
\dfrac{\partial}{\partial x} & \dfrac{\partial}{\partial y} & \dfrac{\partial}{\partial z} \\[6pt]
F_1 & F_2 & F_3
\end{bmatrix}
= \left(\frac{\partial F_3}{\partial y} - \frac{\partial F_2}{\partial z},\;
\frac{\partial F_1}{\partial z} - \frac{\partial F_3}{\partial x},\;
\frac{\partial F_2}{\partial x} - \frac{\partial F_1}{\partial y}\right).
$$

The boundary direction along $\partial S$ follows the right-hand rule with the chosen surface normal $\mathbf{n}$: curling fingers around $\partial S$ points the thumb along $\mathbf{n}$. Reversing $\mathbf{n}$ requires reversing the boundary direction and negates both sides of the identity.

For the synthetic field $\mathbf{F}(x, y, z) = (-y/2,\, x/2,\, z)$, the curl is constant everywhere:

$$
\nabla \times \mathbf{F} = \left(0 - 0,\; 0 - 0,\; \frac{1}{2} - \left(-\frac{1}{2}\right)\right) = (0, 0, 1).
$$

On the upward-oriented unit disk $D_1$ in the $xy$-plane ($\mathbf{n} = (0, 0, 1)$), the curl flux equals $\iint_{D_1} 1\,dA = \pi$, matching circulation around the counterclockwise unit circle when viewed from $+z$. On a disk of radius $2$, the curl flux and counterclockwise circulation both equal $4\pi$. The $z$-component of $\mathbf{F}$ does not enter the horizontal circle's work integral, yet it must still be checked when evaluating $\partial F_3/\partial y$ and $\partial F_3/\partial x$ in $\nabla \times \mathbf{F}$.

Stokes' theorem relates circulation around a curve to curl flux through an *open* spanning surface, whereas the divergence theorem relates outward flux through a *closed* surface to volume divergence inside. An open surface can span a Stokes boundary; it cannot by itself serve as the complete closed boundary required by the divergence theorem.

## A theorem-selection sequence: circulation and closed-surface flux

Start by identifying the integral type and its geometric domain. Circulation, $\oint_C \mathbf{F} \cdot d\mathbf{r}$, is a line integral around an oriented closed curve $C$. If $C$ bounds a planar region $D$, Green's theorem converts it to an area integral of scalar curl; if $C$ bounds an oriented surface $S$ in $\mathbb{R}^3$, Stokes' theorem converts it to curl flux across $S$, provided the boundary direction and surface normal satisfy the right-hand rule.

For $\mathbf{F} = (-y/2, x/2, 0)$ and the radius-$2$ circle $C$ in $z = 0$ traversed counterclockwise as seen from $+z$, $\mathbf{r}(t) = (2\cos t, 2\sin t, 0)$ for $0 \le t \le 2\pi$ confirms Green and Stokes directly:

$$
\begin{aligned}
\oint_C \mathbf{F} \cdot d\mathbf{r}
&= \int_0^{2\pi} (-\sin t,\, \cos t,\, 0) \cdot (-2\sin t,\, 2\cos t,\, 0)\,dt
= \int_0^{2\pi} 2\,dt = 4\pi, \\
\iint_{D_2} (\nabla \times \mathbf{F}) \cdot \mathbf{k}\,dA
&= \iint_{D_2} 1\,dA = \pi(2)^2 = 4\pi.
\end{aligned}
$$

Clockwise traversal reverses the sign to $-4\pi$.

For a surface flux integral, first ask whether the surface is the *entire closed boundary* of a solid volume $V$. Take $\mathbf{H}(x, y, z) = (x/3, y/3, z/3)$ on the solid cylinder $V = \{0 \le r \le 2,\; 0 \le \theta \le 2\pi,\; 0 \le z \le 3\}$. Here $\partial V$ is closed and piecewise smooth, $\mathbf{H}$ is $C^1$ throughout $V$, the normal points outward, and $\nabla \cdot \mathbf{H} = 1/3 + 1/3 + 1/3 = 1$, so the divergence theorem gives

$$
\iint_{\partial V} \mathbf{H} \cdot \mathbf{n}\,dS
= \iiint_V 1\,dV
= \int_0^3 \int_0^{2\pi} \int_0^2 r\,dr\,d\theta\,dz
= (3)(2\pi)(2) = 12\pi.
$$

A direct face-by-face calculation verifies both sign and completeness:

$$
\begin{aligned}
\text{Lateral wall } (r = 2,\; \mathbf{n} = \hat{\mathbf{r}},\; \mathbf{H}\cdot\mathbf{n} = \tfrac{2}{3}): &\quad \frac{2}{3}\bigl(2\pi \cdot 2 \cdot 3\bigr) = 8\pi, \\
\text{Top cap } (z = 3,\; \mathbf{n} = \mathbf{k},\; \mathbf{H}\cdot\mathbf{n} = 1): &\quad 1 \cdot \pi(2)^2 = 4\pi, \\
\text{Bottom cap } (z = 0,\; \mathbf{n} = -\mathbf{k},\; \mathbf{H}\cdot\mathbf{n} = 0): &\quad 0, \\
\text{Total closed flux:} &\quad 8\pi + 4\pi + 0 = 12\pi.
\end{aligned}
$$

If only the top disk is requested, that disk is open and the divergence theorem does not apply to it alone; compute its surface integral directly ($4\pi$) or close the boundary and subtract the other faces. Omitting the cylindrical Jacobian $r$ or dropping an end cap breaks the balance.

Use the recommended [Linear Algebra basis and coordinate-transformation refresher](../../linear-algebra/modules/02-vector-spaces-bases-and-coordinate-transforms.md) when component or orientation conventions are uncertain. Represent vectors and normals in one consistent frame before taking dot or cross products.

## A tilted triangle

Let $S$ be the flat triangle with vertices $A = (0, 0, 0)$, $B = (1, 0, 0)$ and $C = (0, 1, 1)$, with boundary $\partial S$ traversed $A \to B \to C \to A$. By the right-hand rule, the edge cross product $(B - A) \times (C - A)$ gives twice the oriented triangle area vector $\mathbf{A}$:

$$
\begin{aligned}
(B - A) \times (C - A) &= (1, 0, 0) \times (0, 1, 1) = (0, -1, 1), \\
\mathbf{A} &= \frac{1}{2}\,(0, -1, 1) = \left(0,\, -\frac{1}{2},\, \frac{1}{2}\right), \qquad
\|\mathbf{A}\| = \frac{\sqrt{2}}{2}.
\end{aligned}
$$

Because $\nabla \times \mathbf{F} = (0, 0, 1)$ is constant, Stokes' theorem evaluates the boundary circulation by a single dot product:

$$
\oint_{\partial S} \mathbf{F} \cdot d\mathbf{r}
= (\nabla \times \mathbf{F}) \cdot \mathbf{A}
= (0, 0, 1) \cdot \left(0,\, -\frac{1}{2},\, \frac{1}{2}\right)
= \frac{1}{2}.
$$

Although the triangle's unsigned area is $\sqrt{2}/2$, its curl flux is $1/2$ because only the area projected perpendicular to $\nabla \times \mathbf{F}$ contributes. Integrating $\mathbf{F}$ directly along the three edges $AB$, $BC$, and $CA$ confirms the same value $1/2$ and independently checks the boundary orientation.

## Storage, sources and sinks

For a fixed control volume $V$ with stored amount $M(t) = \iiint_V C\,dV$, net outward boundary transfer $Q_{\text{out}} = \iint_{\partial V} \mathbf{J} \cdot \mathbf{n}\,dA$, and volumetric source and sink rates $s$ and $r$, integral and local conservation read

$$
\begin{aligned}
\frac{dM}{dt} &= \iiint_V (s - r)\,dV - Q_{\text{out}}, \\
\frac{\partial C}{\partial t} + \nabla \cdot \mathbf{J} &= s - r.
\end{aligned}
$$

Outward transfer ($Q_{\text{out}} > 0$) removes stored amount; negative $Q_{\text{out}}$ represents net inward supply and therefore *adds* to $dM/dt$. At steady state ($dM/dt = 0$, $\partial C/\partial t = 0$), $Q_{\text{out}} = \iiint_V (s - r)\,dV$ and $\nabla \cdot \mathbf{J} = s - r$. With no source ($s = 0$) and a uniform sink $r > 0$, $\nabla \cdot \mathbf{J} = -r < 0$ and $Q_{\text{out}} = -r\,\operatorname{Vol}(V) < 0$: inward supply balances internal consumption.

Consider the synthetic flux field $\mathbf{J}(x, y, z) = (-2x, -3y, -4z)$ on the box $V = [0, 2] \times [0, 1] \times [0, 1]$ (volume $\operatorname{Vol}(V) = 2$). Its divergence is $\nabla \cdot \mathbf{J} = -2 - 3 - 4 = -9$, giving

$$
\begin{aligned}
Q_{\text{out}} &= \iiint_V (-9)\,dV = (-9)(2) = -18\;\text{amount units/s}, \\
\text{Steady state } (s = 0,\; dM/dt = 0): &\quad r = -\frac{Q_{\text{out}}}{\operatorname{Vol}(V)} = \frac{18}{2} = 9\;\text{amount units/(m}^3\text{·s)}, \\
\text{Elevated sink } (s = 0,\; r = 12): &\quad \frac{dM}{dt} = (0 - 12)(2) - (-18) = -24 + 18 = -6\;\text{amount units/s}, \\
\text{Source and sink at steady state } (s = 2,\; r = 9): &\quad Q_{\text{out}} = (2 - 9)(2) = -14\;\text{amount units/s}.
\end{aligned}
$$

When $r = 12$, the box loses stored amount at rate $6$ despite net inward supply of $18$, because total consumption ($24$) exceeds supply. These calculations remain stipulated mathematical balance models, not inferred biological oxygen-consumption measurements.

## Singularities and theorem scope

Consider the inverse-square radial field defined on $\mathbb{R}^3 \setminus \{\mathbf{0}\}$:

$$
\mathbf{F}(\mathbf{r}) = \frac{\mathbf{r}}{\|\mathbf{r}\|^3}
= \frac{(x, y, z)}{\left(x^2 + y^2 + z^2\right)^{3/2}}, \qquad \mathbf{r} \ne \mathbf{0}.
$$

Direct differentiation shows $\nabla \cdot \mathbf{F} = 0$ at every $\mathbf{r} \ne \mathbf{0}$, yet on the outward-oriented sphere $S_R$ of any radius $R > 0$ (with $\mathbf{n} = \mathbf{r}/R$ and $\mathbf{F}\cdot\mathbf{n} = 1/R^2$),

$$
\iint_{S_R} \mathbf{F} \cdot \mathbf{n}\,dA = \frac{1}{R^2}\left(4\pi R^2\right) = 4\pi \ne 0.
$$

The divergence theorem does not fail; its $C^1$ hypothesis fails at the origin $\mathbf{0}$ enclosed inside the ball. On a spherical shell $W = \{a \le \|\mathbf{r}\| \le 1\}$ ($0 < a < 1$) that excludes the origin, $\mathbf{F}$ is smooth throughout $W$, and the complete outward boundary of $W$ comprises the outward outer sphere $S_1$ and the *inward-facing* inner sphere $-S_a$:

$$
\iint_{S_1} \mathbf{F} \cdot \mathbf{n}\,dA + \iint_{-S_a} \mathbf{F} \cdot \mathbf{n}\,dA
= 4\pi + (-4\pi) = 0 = \iiint_W (\nabla \cdot \mathbf{F})\,dV.
$$

Likewise, a spanning surface crossing a field singularity violates Stokes' smoothness hypothesis even if its boundary line integral is well-defined. Any replacement spanning surface must lie wholly in the smooth domain and induce the identical boundary orientation.

## Worked example

For $\mathbf{J} = (-2x, -3y, -4z)$ on $[0, 2] \times [0, 1] \times [0, 1]$, the three positive-coordinate faces contribute $(-4)(1) = -4$ on $x = 2$, $(-3)(2) = -6$ on $y = 1$, and $(-4)(2) = -8$ on $z = 1$, while the three zero-coordinate faces contribute $0$. Their sum is $-18$, matching $\nabla \cdot \mathbf{J} \times \operatorname{Vol}(V) = (-9)(2) = -18$. Substituting $Q_{\text{out}} = -18$ into the storage balance confirms steady storage when $r = 9$ and storage loss $dM/dt = -6$ when $r = 12$.

For the tilted triangle and the separate circulation field $\mathbf{F} = (-y/2, x/2, z)$, dotting $\nabla \times \mathbf{F} = (0, 0, 1)$ with the oriented area vector $(0, -1/2, 1/2)$ rather than the unsigned area $\sqrt{2}/2$ produces the exact circulation $1/2$. Flux transfer and boundary circulation use related differential geometry but answer distinct physical questions.

## Common mistakes and checks

Do not infer a volumetric sink from boundary flux alone without stating storage and source assumptions. Do not reverse a boundary curve's orientation independently of its spanning surface normal. Distinguish local divergence density (amount/(volume·time)) from volume-integrated transfer (amount/time). Check for singularities throughout the entire interior region, not merely on its outer boundary.

## Limits of this lesson

All fields and balance rates are synthetic. They establish no tissue oxygen demand, experimental protocol or unique reaction mechanism. Moving boundaries, nonsmooth conservation laws and variable diffusion tensors are outside this increment. Practice checks numbers and selected assumptions rather than written proofs or causal identification. Original material has substantial AI assistance; the package remains partial, unreviewed and formative-only.
