# Superposition, potential and Gauss-law boundaries

## Learning objectives

1. Add signed vector electric fields and scalar potentials from declared point charges.
2. Relate potential gradients, force and energy with consistent reference conventions.
3. Apply spherical symmetry without confusing zero flux with zero local field.

## Describe sources and observation separately

An electric field belongs to an observation location $\mathbf{r}$ and a stated source distribution $\{q_i, \mathbf{r}_i\}$. A test charge $q_{\mathrm{test}}$ placed at $\mathbf{r}$ experiences force $\mathbf{F} = q_{\mathrm{test}}\mathbf{E}(\mathbf{r})$, but $\mathbf{E}(\mathbf{r})$ is defined by the fixed sources before choosing that test charge. Reversing $q_{\mathrm{test}}$ reverses $\mathbf{F}$ without reversing the source field. This separation prevents a common sign error when interpreting electron motion.

By Coulomb's law and linear superposition in vacuum, the net field of discrete point charges is the vector sum

$$
\mathbf{E}(\mathbf{r}) = \sum_i \frac{k q_i}{|\mathbf{r} - \mathbf{r}_i|^2}\,\hat{\mathbf{r}}_i,
\qquad
\hat{\mathbf{r}}_i = \frac{\mathbf{r} - \mathbf{r}_i}{|\mathbf{r} - \mathbf{r}_i|}.
$$

Use a synthetic vacuum model with the stipulated rounded Coulomb constant $k = 9.00 \times 10^9\,\mathrm{N\cdot m^2/C^2}$ and positions in metres. Place $q_1 = +2.0\,\mathrm{nC}$ at $x_1 = -0.10\,\mathrm{m}$ and $q_2 = -2.0\,\mathrm{nC}$ at $x_2 = +0.10\,\mathrm{m}$. At the midpoint $x = 0$, the positive source produces a rightward field away from itself, and the negative source produces a rightward field toward itself:

$$
\begin{aligned}
E_{1,x}(0) &= +\frac{k|q_1|}{(0.10\,\mathrm{m})^2} = +\frac{\left(9.00 \times 10^9\,\mathrm{N\cdot m^2/C^2}\right)\left(2.0 \times 10^{-9}\,\mathrm{C}\right)}{0.010\,\mathrm{m}^2} = +1800\,\mathrm{V/m}, \\
E_{2,x}(0) &= +\frac{k|q_2|}{(0.10\,\mathrm{m})^2} = +1800\,\mathrm{V/m}, \\
E_x(0) &= E_{1,x}(0) + E_{2,x}(0) = +3600\,\mathrm{V/m}.
\end{aligned}
$$

Field contributions are vectors; add their signed components rather than unsigned magnitudes by default. The two contributions add here because their directions match. A different charge sign or observation point can make them oppose. The point-charge model is singular as $\mathbf{r} \to \mathbf{r}_i$, so the expression must not be evaluated at a source location as though a finite material charge cloud had been supplied.

## Potential uses a reference

Choose potential zero at infinity ($V(\infty) = 0$) for these finite point sources. Each source contributes a signed scalar $k q_i / r_i$, so superposition gives

$$
V(\mathbf{r}) = \sum_i \frac{k q_i}{|\mathbf{r} - \mathbf{r}_i|}.
$$

At the midpoint $x = 0$ of the $\pm 2.0\,\mathrm{nC}$ pair, the two equal and opposite scalar contributions cancel identically:

$$
V(0) = \frac{k(+2.0\,\mathrm{nC})}{0.10\,\mathrm{m}} + \frac{k(-2.0\,\mathrm{nC})}{0.10\,\mathrm{m}} = +180\,\mathrm{V} - 180\,\mathrm{V} = 0\,\mathrm{V},
$$

even though $E_x(0) = +3600\,\mathrm{V/m} \ne 0$. A zero potential value describes a chosen reference comparison, whereas the electric field depends on the spatial rate of change of $V$.

Potential difference determines electrostatic work and potential-energy change for a fixed-source model:

$$
W_{\mathrm{field}} = q(V_{\mathrm{initial}} - V_{\mathrm{final}}) = -\Delta U,
\qquad
\Delta U = q(V_{\mathrm{final}} - V_{\mathrm{initial}}).
$$

A positive charge tends toward lower potential under electric force alone, while a negative charge has the opposite potential-energy relation. Neither statement determines an actual trajectory if additional forces or constraints are present.

For a separate $q = +3.0\,\mathrm{nC}$ source at the origin, evaluating both $V$ and $E$ at radius $r = 0.30\,\mathrm{m}$ with the stipulated $k$ gives

$$
\begin{aligned}
V(0.30\,\mathrm{m}) &= \frac{k q}{r} = \frac{\left(9.00 \times 10^9\right)\left(3.0 \times 10^{-9}\right)}{0.30} = 90\,\mathrm{V}, \\
E(0.30\,\mathrm{m}) &= \frac{k q}{r^2} = \frac{\left(9.00 \times 10^9\right)\left(3.0 \times 10^{-9}\right)}{(0.30)^2} = 300\,\mathrm{V/m}.
\end{aligned}
$$

Increasing radius lowers potential as $r^{-1}$ and field magnitude as $r^{-2}$. Their numerical agreement at any particular choice of units would not make them the same physical quantity.

## A gradient is a local statement

In any smooth source-free electrostatic region, the electric field is the negative spatial gradient of potential:

$$
\mathbf{E} = -\nabla V = -\left(\frac{\partial V}{\partial x}\,\hat{\mathbf{x}} + \frac{\partial V}{\partial y}\,\hat{\mathbf{y}} + \frac{\partial V}{\partial z}\,\hat{\mathbf{z}}\right).
$$

In one dimension, $-dV/dx$ yields the component $E_x$, not necessarily the full magnitude $|\mathbf{E}|$. For the two-source pair on the open interval $-0.10\,\mathrm{m} < x < +0.10\,\mathrm{m}$, where $|x + 0.10| = x + 0.10$ and $|x - 0.10| = 0.10 - x$, differentiating $V(x)$ recovers the exact midpoint field:

$$
\begin{aligned}
V(x) &= k q\left(\frac{1}{x + 0.10} - \frac{1}{0.10 - x}\right), \\
E_x(x) &= -\frac{dV}{dx} = k q\left[\frac{1}{(x + 0.10)^2} + \frac{1}{(0.10 - x)^2}\right], \\
E_x(0) &= \frac{2 k q}{(0.10\,\mathrm{m})^2} = +3600\,\mathrm{V/m}.
\end{aligned}
$$

A central finite-difference estimate $-[V(\delta x) - V(-\delta x)]/(2\delta x)$ cross-checks this derivative provided the interval stays clear of both singular source positions.

An equipotential surface ($V = \text{const}$) permits no electrostatic work along its tangent for a fixed test charge ($\mathbf{E} \cdot d\boldsymbol{\ell} = -dV = 0$), yet $\mathbf{E}$ can point normal to that surface. The midpoint's zero potential therefore does not mean a nearby region has zero gradient. Likewise, adding a constant $V_0$ to every potential leaves $\mathbf{E} = -\nabla(V + V_0) = -\nabla V$ and all potential differences unchanged.

At the midpoint $x = 0$, a test charge $q_{\mathrm{test}} = +1.0\,\mathrm{nC}$ experiences

$$
F_x = q_{\mathrm{test}} E_x(0) = \left(1.0 \times 10^{-9}\,\mathrm{C}\right)(+3600\,\mathrm{V/m}) = +3.6 \times 10^{-6}\,\mathrm{N} = +3.6\,\mu\mathrm{N}.
$$

A negative test charge of the same magnitude experiences $-3.6\,\mu\mathrm{N}$. This calculation assumes the test charge is small enough that the prescribed sources do not move; a real movable conductor can redistribute charge and would require solving a different boundary problem.

## Flux and symmetry

Gauss's law relates the total outward electric flux through any closed surface $S$ to the net enclosed charge $Q_{\mathrm{enc}}$:

$$
\Phi_E = \oiint_S \mathbf{E} \cdot d\mathbf{A} = \frac{Q_{\mathrm{enc}}}{\varepsilon_0}.
$$

Flux integrates $\mathbf{E} \cdot d\mathbf{A}$; it is not simply $|\mathbf{E}|A$ for an arbitrary surface. A closed surface surrounding the $\pm 2.0\,\mathrm{nC}$ pair encloses $Q_{\mathrm{enc}} = 0$ and therefore has zero total net flux ($\Phi_E = 0$), even though field lines enter some patches and exit others with nonzero local $\mathbf{E}$. Cancellation of total flux does not establish zero field at every patch.

The [OpenStax Gauss-law section](https://openstax.org/books/university-physics-volume-2/pages/6-3-applying-gausss-law) is a link-only reference for the role of charge-distribution symmetry. A sphere's outline alone is insufficient: unequal charges across hemispheres break spherical symmetry. Only declared spherical symmetry lets a uniform radial component $E_r(r)$ factor outside the spherical integral $\oiint \mathbf{E} \cdot d\mathbf{A} = 4\pi r^2 E_r(r)$.

For a separate uniformly charged insulating sphere of total charge $Q = 3.0\,\mathrm{nC}$ and radius $R = 0.30\,\mathrm{m}$, the constant volume charge density is $\rho = Q / \bigl(\frac{4}{3}\pi R^3\bigr)$. Applying Gauss's law to concentric spheres of radius $r < R$ and $r \ge R$ yields

$$
\begin{aligned}
Q_{\mathrm{enc}}(r) &= \rho\,\frac{4}{3}\pi r^3 = Q\left(\frac{r}{R}\right)^3 \qquad (r < R), \\
4\pi r^2 E_r(r) &= \frac{Q_{\mathrm{enc}}(r)}{\varepsilon_0} \implies E_r(r) = \begin{cases}
\dfrac{k Q r}{R^3}, & r < R, \\[8pt]
\dfrac{k Q}{r^2}, & r \ge R.
\end{cases}
\end{aligned}
$$

Evaluating at $r = 0.15\,\mathrm{m} = R/2$ gives

$$
E_r(0.15\,\mathrm{m}) = \frac{\left(9.00 \times 10^9\right)\left(3.0 \times 10^{-9}\right)(0.15)}{(0.30)^3} = 150\,\mathrm{V/m},
$$

and both branches agree at the surface $r = R = 0.30\,\mathrm{m}$ ($E_r(R) = kQ/R^2 = 300\,\mathrm{V/m}$). A conducting sphere in electrostatic equilibrium carries all excess charge on its surface ($E_r = 0$ for $r < R$) and cannot use the uniform-volume interior formula interchangeably.

## Worked example

Draw a one-dimensional source map and label the observation point before assigning signs. At the midpoint $x = 0$, add the two rightward $1800\,\mathrm{V/m}$ field vectors to obtain $E_x = +3600\,\mathrm{V/m}$, while adding the signed scalar potentials $+180\,\mathrm{V}$ and $-180\,\mathrm{V}$ to obtain $V(0) = 0\,\mathrm{V}$. Multiply the resulting field by the independently chosen test charge ($q_{\mathrm{test}} = +1.0\,\mathrm{nC}$) to obtain $F_x = +3.6\,\mu\mathrm{N}$. For the separate uniform insulating sphere ($Q = 3.0\,\mathrm{nC}$, $R = 0.30\,\mathrm{m}$), calculate enclosed charge $Q_{\mathrm{enc}}(r) = Q(r/R)^3$ first and use the interior formula only for $r < R$, giving $E_r(0.15\,\mathrm{m}) = 150\,\mathrm{V/m}$.

## Common mistakes

Do not infer zero field from zero potential or zero net flux. Do not put the test charge into a source-field expression twice, discard vector component signs, or choose a Gaussian surface based only on an object's outline. Always state the potential reference, source domain, and charge distribution.

## Limits of this lesson

All charges and geometries are synthetic. Vacuum, fixed-source, and electrostatic assumptions do not establish tissue fields or a measurement procedure. The rounded $k$ is a stipulated teaching constant. No source text, problem, or figure is imported. Original instruction has substantial AI assistance; qualified review and measured workload remain absent. The package stays partial, unreviewed and formative-only.
