# Line integrals, flux, and integral theorems

Vector fields can be accumulated along a path or measured across a boundary. The geometry and orientation determine the integral. Parameterize the curve, keep its direction explicit, and check that the chosen theorem applies to the region and field.

## Work along an oriented curve

For a smooth path $\mathbf{r}(t)$ from $t = a$ to $t = b$ and a continuous vector field $\mathbf{F}$, the oriented work (or circulation) line integral and the unsigned scalar arc-length integral are defined respectively by

$$
\begin{aligned}
\int_C \mathbf{F} \cdot d\mathbf{r} &= \int_a^b \mathbf{F}\bigl(\mathbf{r}(t)\bigr) \cdot \mathbf{r}'(t)\,dt, \\
\int_C f\,ds &= \int_a^b f\bigl(\mathbf{r}(t)\bigr)\,\|\mathbf{r}'(t)\|\,dt.
\end{aligned}
$$

The tangent vector $\mathbf{r}'(t)$ carries both direction and speed. Reversing the path reverses this integral ($\int_{-C} \mathbf{F} \cdot d\mathbf{r} = -\int_C \mathbf{F} \cdot d\mathbf{r}$). A scalar line integral $\int_C f\,ds$ instead uses the nonnegative arc-length element $ds = \|\mathbf{r}'(t)\|\,dt$ and does not change sign when the path direction is reversed.

For the counterclockwise unit circle $\mathbf{r}(t) = (\cos t, \sin t)$, $0 \le t \le 2\pi$, take the rotational field $\mathbf{F}(x, y) = (-y, x)$. Along the circle, $\mathbf{F}(\mathbf{r}(t)) = (-\sin t, \cos t) = \mathbf{r}'(t)$, so the circulation is

$$
\begin{aligned}
\oint_C \mathbf{F} \cdot d\mathbf{r}
&= \int_0^{2\pi} (-\sin t, \cos t) \cdot (-\sin t, \cos t)\,dt \\
&= \int_0^{2\pi} \left(\sin^2 t + \cos^2 t\right) dt
= \int_0^{2\pi} 1\,dt = 2\pi.
\end{aligned}
$$

Clockwise traversal ($\tilde{\mathbf{r}}(t) = (\cos t, -\sin t)$, $0 \le t \le 2\pi$) gives $-2\pi$. This signed result distinguishes circulation from unsigned path length.

## Green's theorem as a check

If $C = \partial D$ is a positively oriented (counterclockwise), piecewise smooth, simple closed planar boundary of a compact region $D$, and the field components $\mathbf{F} = (P, Q)$ have continuous first partial derivatives on an open neighborhood of $D$, Green's circulation form converts the boundary integral to an area integral of the scalar curl $Q_x - P_y$:

$$
\oint_C \mathbf{F} \cdot d\mathbf{r}
= \oint_C \bigl(P\,dx + Q\,dy\bigr)
= \iint_D \left(\frac{\partial Q}{\partial x} - \frac{\partial P}{\partial y}\right) dA.
$$

For $\mathbf{F} = (-y, x)$, we have $P = -y$ and $Q = x$, so $Q_x - P_y = 1 - (-1) = 2$. Over the unit disk $D = \{x^2 + y^2 \le 1\}$,

$$
\iint_D (Q_x - P_y)\,dA
= \int_0^{2\pi} \int_0^1 2\,r\,dr\,d\theta
= 2 \cdot \pi(1)^2 = 2\pi,
$$

matching the parameterized line integral. The match is a useful check on signs and orientation; reversing the boundary would reverse the circulation.

Rotating the unit tangent $\mathbf{T}\,ds = (dx, dy)$ clockwise by $90^\circ$ gives the outward unit normal element $\mathbf{n}\,ds = (dy, -dx)$ along a positively oriented outer boundary. Substituting into Green's theorem yields Green's flux form:

$$
\oint_C \mathbf{F} \cdot \mathbf{n}\,ds
= \oint_C \bigl(P\,dy - Q\,dx\bigr)
= \iint_D \left(\frac{\partial P}{\partial x} + \frac{\partial Q}{\partial y}\right) dA.
$$

It converts outward planar flux to the double integral of planar divergence $\nabla \cdot \mathbf{F} = P_x + Q_y$. For $\mathbf{F} = (x, y)$ on the unit circle, the outward unit normal is $\mathbf{n} = (\cos\theta, \sin\theta) = \mathbf{F}$, so direct flux and Green's flux form both yield

$$
\begin{aligned}
\oint_C \mathbf{F} \cdot \mathbf{n}\,ds &= \int_0^{2\pi} 1\,d\theta = 2\pi, \\
\iint_D (P_x + Q_y)\,dA &= \int_0^{2\pi} \int_0^1 (1 + 1)\,r\,dr\,d\theta = 2\pi.
\end{aligned}
$$

Circulation uses the scalar curl $Q_x - P_y$; outward flux uses the divergence $P_x + Q_y$. The integrands and geometric meanings differ.

## Choose the theorem by its boundary

In three dimensions, two fundamental generalizations of Green's theorem apply to different geometric pairings of domain and boundary:

$$
\begin{aligned}
\text{Stokes' theorem (open surface } S \text{ with boundary curve } \partial S\text{):} \qquad
\oint_{\partial S} \mathbf{F} \cdot d\mathbf{r} &= \iint_S (\nabla \times \mathbf{F}) \cdot \mathbf{n}\,dS, \\[6pt]
\text{Divergence theorem (solid } V \text{ with closed surface } \partial V\text{):} \qquad
\iint_{\partial V} \mathbf{F} \cdot \mathbf{n}\,dS &= \iiint_V (\nabla \cdot \mathbf{F})\,dV.
\end{aligned}
$$

Stokes' theorem relates circulation around an oriented boundary curve to the surface integral of curl over a surface spanning that curve. The boundary orientation must agree with the chosen surface normal by the right-hand rule. The divergence theorem instead relates outward flux through an entire closed surface to the volume integral of divergence inside it; it requires a suitable closed boundary and a field with the needed $C^1$ regularity throughout the enclosed region. Green's theorem is the planar special setting for a region and its boundary. None of the theorems removes the need to check holes, singularities or smoothness assumptions.

As a three-dimensional check, take $\mathbf{F}(x, y, z) = (x, y, z)$ on the unit ball $V = \{x^2 + y^2 + z^2 \le 1\}$. Its divergence is $\nabla \cdot \mathbf{F} = 1 + 1 + 1 = 3$, and on the unit sphere $\partial V$ the outward unit normal is $\mathbf{n} = (x, y, z)$ with $\mathbf{F} \cdot \mathbf{n} = x^2 + y^2 + z^2 = 1$, so

$$
\iint_{\partial V} \mathbf{F} \cdot \mathbf{n}\,dS
= \operatorname{Area}(\partial V) = 4\pi, \qquad
\iiint_V (\nabla \cdot \mathbf{F})\,dV
= 3 \cdot \operatorname{Vol}(V) = 3\!\left(\frac{4\pi}{3}\right) = 4\pi.
$$

A direct surface calculation agrees when the normal points outward.

The examples use smooth constructed fields and idealized regions. Measurements on a sampled boundary do not by themselves establish the field between samples, and a numerical balance does not identify a unique physical source or mechanism.
