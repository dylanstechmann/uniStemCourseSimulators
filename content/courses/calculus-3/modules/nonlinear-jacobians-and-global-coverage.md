# Nonlinear Jacobians and global coverage

A Jacobian determinant describes local area scaling at a single point. It does not by itself establish that a coordinate map covers the intended physical region exactly once. This original foundation develops a nonlinear one-to-one shear map alongside a polynomial map whose Jacobian determinant is strictly positive everywhere on its domain yet covers the physical image twice. The examples extend regular polar and elliptical calculations while keeping unsigned area measure distinct from surface orientation and vector flux. All coordinates and densities are synthetic normalized quantities.

## Derive a local area factor

For a continuously differentiable planar transformation $T(u, v) = \bigl(x(u, v),\, y(u, v)\bigr)$ sending a parameter domain $S$ to a physical region $R$, the two partial-derivative columns $\mathbf{T}_u = (x_u, y_u)$ and $\mathbf{T}_v = (x_v, y_v)$ map coordinate grid steps into local tangent edges. Their determinant gives the signed local area factor, and unsigned scalar integration uses its absolute value:

$$
J(u, v) = \det\begin{bmatrix} x_u & x_v \\ y_u & y_v \end{bmatrix} = x_u y_v - x_v y_u, \qquad
\iint_R \rho(x, y)\,dx\,dy = \iint_S \rho\bigl(x(u, v), y(u, v)\bigr)\,|J(u, v)|\,du\,dv,
$$

provided $T$ is $C^1$ and **injective (one-to-one)** on the interior of $S$ (apart from negligible boundary sets of area zero) and $T(S) = R$.

A negative determinant ($J < 0$) reverses local orientation without making scalar area negative. Conversely, a strictly positive determinant ($J > 0$) guarantees only *local* invertibility by the Inverse Function Theorem: distant points in $S$ can still collide onto the same physical point in $R$. Increasing numerical quadrature resolution will simply converge more accurately to a multiply counted total if global coverage multiplicity is left unchecked.

## Worked nonlinear shear

Consider the nonlinear shear map $T(u, v) = (u,\, v + u^2)$ defined on the parameter rectangle $S = [0, 1] \times [0, 2]$ ($0 \le u \le 1$, $0 \le v \le 2$). Computing its Jacobian matrix and global inverse gives

$$
\begin{aligned}
DT(u, v) &= \begin{bmatrix} 1 & 0 \\ 2u & 1 \end{bmatrix}, &
J(u, v) &= \det DT(u, v) = 1 \cdot 1 - 0 \cdot (2u) = 1, \\[4pt]
T^{-1}(x, y) &= (x,\, y - x^2), &
R &= T(S) = \bigl\{(x, y) : 0 \le x \le 1,\; x^2 \le y \le x^2 + 2\bigr\}.
\end{aligned}
$$

Because $T^{-1}$ is explicit and single-valued on $R$, $T$ is globally one-to-one on $S$. Integrating the constant $1$ and the physical coordinate $y$ in both parameter coordinates $(u, v)$ and curved physical slices $(x, y)$ verifies the exact match:

$$
\begin{aligned}
\operatorname{Area}(R) &= \int_0^1 \int_0^2 1\,dv\,du = 2
= \int_0^1 \int_{x^2}^{x^2 + 2} 1\,dy\,dx, \\[6pt]
\iint_R y\,dA &= \int_0^1 \int_0^2 (v + u^2)\,dv\,du
= \int_0^1 \left[\frac{v^2}{2} + u^2 v\right]_0^2 du
= \int_0^1 (2 + 2u^2)\,du = 2 + \frac{2}{3} = \frac{8}{3}, \\[6pt]
\int_0^1 \int_{x^2}^{x^2 + 2} y\,dy\,dx
&= \int_0^1 \frac{(x^2 + 2)^2 - x^4}{2}\,dx
= \int_0^1 (2x^2 + 2)\,dx = \frac{8}{3}.
\end{aligned}
$$

The nonlinear shear preserves local area ($|J| = 1$) while deforming the straight horizontal edges into parabolas $y = x^2$ and $y = x^2 + 2$; leaving the old rectangular bounds $[0, 1] \times [0, 2]$ in physical coordinates would integrate over a different region.

## A distinct polynomial rehearsal

Now examine the quadratic polynomial map $T(u, v) = (u^2 - v^2,\, 2uv)$ (corresponding to complex squaring $z \mapsto z^2$) on the parameter annulus $S = \bigl\{(u, v) : 1 \le \sqrt{u^2 + v^2} \le 2\bigr\}$. Its real Jacobian matrix and determinant are

$$
DT(u, v) = \begin{bmatrix} 2u & -2v \\ 2v & 2u \end{bmatrix}, \qquad
J(u, v) = 4u^2 + 4v^2 = 4(u^2 + v^2) > 0 \quad \text{on } S.
$$

At $(u, v) = (1, 1)$, the local Jacobian determinant is $J(1, 1) = 4(1 + 1) = 8$, and the image point $T(1, 1) = (0, 2)$ lies at physical radius $R = \sqrt{0^2 + 2^2} = 2$.

Writing the input in polar form $u = r\cos\theta$, $v = r\sin\theta$ ($1 \le r \le 2$, $0 \le \theta \le 2\pi$) exposes the global geometry immediately via double-angle identities:

$$
\begin{aligned}
x &= r^2\left(\cos^2\theta - \sin^2\theta\right) = r^2\cos(2\theta), \\
y &= 2r^2\sin\theta\cos\theta = r^2\sin(2\theta), \\
R &= \sqrt{x^2 + y^2} = r^2 \in [1, 4], \qquad \phi = 2\theta \in [0, 4\pi].
\end{aligned}
$$

Every distinct antipodal pair $(u, v)$ and $(-u, -v)$ maps to the exact same physical point $(x, y)$. Notice that the origin $(0, 0)$ — the sole point where $J = 0$ — is already excluded from $S$; excluding the critical point does **not** remove the global two-to-one multiplicity.

Compare the distinct physical area of the image annulus $R_{\text{phys}} = \{1 \le R \le 4\}$ against the pullback integral over the full parameter annulus $S$:

$$
\begin{aligned}
\operatorname{Area}(R_{\text{phys}}) &= \pi(4^2 - 1^2) = 15\pi, \\[4pt]
\iint_S |J(u, v)|\,du\,dv
&= \int_0^{2\pi} \int_1^2 \bigl(4r^2\bigr)\,r\,dr\,d\theta
= 2\pi \cdot 4 \left[\frac{r^4}{4}\right]_1^2
= 2\pi(16 - 1) = 30\pi.
\end{aligned}
$$

The pullback integral $30\pi$ equals the *twice-covered* area total ($2 \times 15\pi$), not the distinct physical area $15\pi$. A strictly positive Jacobian determinant and an apparently smooth, exact integral can still violate global injectivity.

## Density totals make the same issue visible

Take the physical surface density $\rho(x, y) = x^2 + y^2 = R^2$ over the image annulus $R_{\text{phys}} = \{1 \le R \le 4\}$. Integrating directly in physical polar coordinates $(R, \phi)$ gives the distinct total amount and area-mean density:

$$
\begin{aligned}
M_{\text{distinct}} &= \int_0^{2\pi} \int_1^4 R^2 \cdot R\,dR\,d\phi
= 2\pi \left[\frac{R^4}{4}\right]_1^4
= 2\pi \left(\frac{256 - 1}{4}\right) = \frac{255\pi}{2}, \\[4pt]
\bar{\rho} &= \frac{M_{\text{distinct}}}{\operatorname{Area}(R_{\text{phys}})}
= \frac{255\pi / 2}{15\pi} = \frac{17}{2} = 8.5 \in [1, 16].
\end{aligned}
$$

The range check $\bar{\rho} = 8.5 \in [\min \rho, \max \rho] = [1, 16]$ is necessary but cannot by itself detect constant multiplicity: multiplying both total amount and area by $2$ leaves their ratio unchanged.

Pulling $\rho(x, y) = R^2$ back to input coordinates gives $\rho(T(u, v)) = (u^2 + v^2)^2 = r^4$. Combining the pulled-back density $r^4$, the map Jacobian $4r^2$, and the input polar measure $r\,dr\,d\theta$ yields the integrand $4r^7\,dr\,d\theta$:

$$
\iint_S \rho\bigl(T(u, v)\bigr)\,|J(u, v)|\,du\,dv
= \int_0^{2\pi} \int_1^2 r^4 \cdot (4r^2) \cdot r\,dr\,d\theta
= 2\pi \cdot 4 \left[\frac{r^8}{8}\right]_1^2
= \pi(256 - 1) = 255\pi = 2\,M_{\text{distinct}}.
$$

Omitting $|J|$ and ignoring global coverage are separate errors that can partially mask one another in an unchecked numerical test; density composition, Jacobian factor and global multiplicity must each be verified independently.

## Choose a once-covering domain

To compute distinct physical integrals via $(u, v)$, restrict the parameter domain to a half-annulus of angular width $\pi$, such as $S_1 = \{1 \le r \le 2,\; 0 \le \theta < \pi\}$. On $S_1$, $\phi = 2\theta$ sweeps $[0, 2\pi)$ exactly once, covering $R_{\text{phys}}$ bijectively apart from the conventional boundary ray $\phi = 0$ of zero area:

$$
\begin{aligned}
\iint_{S_1} |J|\,du\,dv &= \int_0^{\pi} \int_1^2 4r^3\,dr\,d\theta = 15\pi, \\
\iint_{S_1} \rho(T)\,|J|\,du\,dv &= \int_0^{\pi} \int_1^2 4r^7\,dr\,d\theta = \frac{255\pi}{2}.
\end{aligned}
$$

Integrating over the full input annulus $[0, 2\pi]$ is appropriate only when a problem explicitly asks for the twice-covered sweep or incorporates a proven multiplicity factor. Never divide a suspect integral by $2$ without deriving the map's actual preimage count; other maps can have multiplicity $3$ (such as $(u^3 - 3uv^2,\, 3u^2 v - v^3)$), spatially varying multiplicity across folds, or critical sets inside the region.

## Retain the geometric evidence

A complete change-of-variables derivation should record the derivative matrix $DT$, the determinant $J$ and its sign, the exact transformed boundary equations, the preimage count (or an explicit inverse), and at least one direct verification integral in target coordinates. Keep unsigned volume/area measure $|J|\,du\,dv$ strictly separate from oriented surface-vector elements used for flux. Plotting sampled transformed grid points can suggest folding, but finite point samples never constitute a proof of global injectivity or coverage.

[MIT OCW 18.02SC Fall 2010 Unit 3 Part A](https://ocw.mit.edu/courses/18-02sc-multivariable-calculus-fall-2010/pages/3.-double-integrals-and-line-integrals-in-the-plane/part-a-double-integrals/) sessions 49–55 supply link-only integration/change-of-variable scope. The polynomial coverage extension is original and does not claim a complex-analysis or general measure-theory course. No source problem, figure, proof or code is imported. Workload and qualified review remain open; the course stays partial and unreviewed with substantial AI-assisted authoring.
