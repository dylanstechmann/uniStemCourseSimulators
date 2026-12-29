# 2D Triangular & Bilinear Quadrilateral Isoparametric Elements, Jacobians & Gauss Quadrature

## Learning aims

Real mechanical components—curved cooling passages, bolted brackets, turbine disks, and heat-exchanger headers—cannot be decomposed into axis-aligned rectangles or uniform 1D rods. To mesh arbitrary two- and three-dimensional domains accurately while keeping element integration uniform inside a single computer routine, modern finite element solvers rely on the **isoparametric formulation**: map a fixed, clean **parent (reference) element**—such as the unit triangle or the square $[-1, 1]^2$ in natural coordinates $(\xi, \eta)$—onto every distorted physical element in $(x, y)$ using the **exact same shape functions** $N_i(\xi, \eta)$ that interpolate the unknown displacement or temperature field!

This module develops the complete 2D finite element machinery required for general unstructured meshes: deriving area-coordinate shape functions for the 3-node **Constant Strain Triangle (CST / T3)**, formulating the 4-node **bilinear quadrilateral (Q4)** isoparametric mapping, computing the **Jacobian matrix** $\mathbf{J}(\xi, \eta)$ and enforcing positive-determinant invertibility ($\det\mathbf{J} > 0$) to reject inverted meshes, applying **Gauss–Legendre numerical quadrature** to evaluate stiffness integrals efficiently, and diagnosing **hourglass zero-energy modes** triggered by under-integration.

## Constant Strain Triangle (T3) and bilinear quadrilateral (Q4) reference mappings

### 1. 3-node Constant Strain Triangle (CST / T3)

For a straight-sided triangle with counterclockwise vertices $(x_1, y_1)$, $(x_2, y_2)$, and $(x_3, y_3)$, the signed physical area $A$ is given by half the vertex determinant:

$$
2A = \det\begin{bmatrix} 1 & x_1 & y_1 \\ 1 & x_2 & y_2 \\ 1 & x_3 & y_3 \end{bmatrix} = (x_2 - x_1)(y_3 - y_1) - (x_3 - x_1)(y_2 - y_1) > 0.
$$

Reversing node ordering into clockwise sequence yields $2A < 0$, which flips the sign of the stiffness matrix and immediately produces a non-physical negative-definite (inverted) element! The three linear nodal shape functions (barycentric area coordinates) take the closed algebraic form:

$$
N_i(x, y) = \frac{a_i + b_i x + c_i y}{2A}, \qquad b_i = y_j - y_k, \qquad c_i = x_k - x_j \qquad (i, j, k\ \text{cyclic}).
$$

Because each $N_i(x, y)$ is strictly linear in $x$ and $y$, its spatial derivatives $\partial N_i/\partial x = b_i/(2A)$ and $\partial N_i/\partial y = c_i/(2A)$ are **spatially constant** across the entire triangle! Consequently, the strain matrix $\mathbf{B}$ and stress tensor are constant inside each CST element—making T3 meshes straightforward to integrate analytically yet sluggish to capture steep bending gradients unless refined heavily or upgraded to 6-node quadratic triangles (T6).

### 2. 4-node bilinear quadrilateral (Q4) isoparametric element

Define the parent square $[-1, 1] \times [-1, 1]$ in natural coordinates $(\xi, \eta)$ with corner nodes numbered counterclockwise at $(\xi_1, \eta_1) = (-1, -1)$, $(\xi_2, \eta_2) = (+1, -1)$, $(\xi_3, \eta_3) = (+1, +1)$, and $(\xi_4, \eta_4) = (-1, +1)$. The four bilinear tensor-product shape functions are:

$$
N_i(\xi, \eta) = \frac{1}{4}\,(1 + \xi_i\,\xi)(1 + \eta_i\,\eta), \qquad i = 1, 2, 3, 4.
$$

In an **isoparametric** element, both physical geometry and physical field variables use these identical four shape functions:

$$
x(\xi, \eta) = \sum_{i=1}^{4} N_i(\xi, \eta)\,x_i, \qquad y(\xi, \eta) = \sum_{i=1}^{4} N_i(\xi, \eta)\,y_i, \qquad u(\xi, \eta) = \sum_{i=1}^{4} N_i(\xi, \eta)\,u_i.
$$

Notice a vital geometric guarantee: because $\sum_i N_i = 1$ and the mapping is linear in $\xi$ and $\eta$ separately, an isoparametric Q4 element automatically passes the **patch test**—any constant-strain or rigid-body motion state is reproduced exactly on arbitrarily distorted convex quadrilaterals!

## Derivation: Jacobian chain rule, Gauss–Legendre quadrature, and hourglass modes

### 1. The isoparametric Jacobian matrix and invertibility condition

Evaluating physical strains requires spatial derivatives $(\partial N_i/\partial x, \partial N_i/\partial y)$, yet $N_i$ is defined in parent coordinates $(\xi, \eta)$. Applying the multivariable chain rule gives:

$$
\begin{bmatrix} \dfrac{\partial N_i}{\partial \xi} \\[8pt] \dfrac{\partial N_i}{\partial \eta} \end{bmatrix} = \underbrace{\begin{bmatrix} \dfrac{\partial x}{\partial \xi} & \dfrac{\partial y}{\partial \xi} \\[8pt] \dfrac{\partial x}{\partial \eta} & \dfrac{\partial y}{\partial \eta} \end{bmatrix}}_{\mathbf{J}(\xi, \eta)} \begin{bmatrix} \dfrac{\partial N_i}{\partial x} \\[8pt] \dfrac{\partial N_i}{\partial y} \end{bmatrix}, \qquad \mathbf{J}(\xi, \eta) = \sum_{i=1}^{4} \begin{bmatrix} \dfrac{\partial N_i}{\partial \xi}\,x_i & \dfrac{\partial N_i}{\partial \xi}\,y_i \\[8pt] \dfrac{\partial N_i}{\partial \eta}\,x_i & \dfrac{\partial N_i}{\partial \eta}\,y_i \end{bmatrix}.
$$

Inverting $\mathbf{J}$ recovers physical gradients, while the scalar **Jacobian determinant** $\det\mathbf{J}(\xi, \eta)$ transforms the differential area element from physical space to the parent square:

$$
\begin{bmatrix} \dfrac{\partial N_i}{\partial x} \\[8pt] \dfrac{\partial N_i}{\partial y} \end{bmatrix} = \mathbf{J}(\xi, \eta)^{-1} \begin{bmatrix} \dfrac{\partial N_i}{\partial \xi} \\[8pt] \dfrac{\partial N_i}{\partial \eta} \end{bmatrix}, \qquad dx\,dy = \det\mathbf{J}(\xi, \eta)\,d\xi\,d\eta.
$$

For an axis-aligned rectangle of width $L_x$ and height $L_y$, $\mathbf{J} = \operatorname{diag}(L_x/2, L_y/2)$ is constant everywhere with $\det\mathbf{J} = L_x L_y / 4$ (so $\int_{-1}^1\int_{-1}^1 \det\mathbf{J}\,d\xi\,d\eta = 4 \det\mathbf{J} = L_x L_y$). On a distorted quadrilateral, $\det\mathbf{J}(\xi, \eta)$ varies linearly in $\xi$ and $\eta$; **a valid convex Q4 element requires $\det\mathbf{J}(\xi, \eta) > 0$ at every corner and Gauss integration point!** Whenever an interior vertex angle reaches or exceeds $180^\circ$ (a concave "boomerang" or self-intersecting bowtie quad), $\det\mathbf{J}$ drops to zero or turns negative, rendering $\mathbf{J}^{-1}$ singular and injecting negative stiffness eigenvalues into the global matrix!

### 2. Gauss–Legendre numerical quadrature and exactness order

For a distorted Q4 element, $\mathbf{J}^{-1}$ introduces rational functions of $(\xi, \eta)$ inside $\mathbf{B}^T\mathbf{D}\mathbf{B}\det\mathbf{J}$, making analytical antiderivatives impractical. Instead, FEA replaces the parent-square integral with a weighted tensor-product **Gauss–Legendre quadrature sum**:

$$
\int_{-1}^{1}\int_{-1}^{1} \Phi(\xi, \eta)\,d\xi\,d\eta \approx \sum_{a=1}^{n_\xi}\sum_{b=1}^{n_\eta} w_a\,w_b\,\Phi(\xi_a, \eta_b).
$$

Because $n$ Gauss points allow $2n$ free parameters ($n$ abscissas $\xi_a$ plus $n$ weights $w_a$), **$n$-point 1D Gauss–Legendre quadrature integrates every polynomial up to degree $2n - 1$ identically!**

| 1D Gauss Points $n$ | Exact Polynomial Degree $2n - 1$ | Abscissas $\xi_a$ | Weights $w_a$ | Standard 2D Q4/Q8 Usage |
|---:|---:|---|---|---|
| $1$ | $1$ (linear) | $0$ | $2$ | $1\times 1$ reduced Q4 (risks hourglassing!) |
| $2$ | $3$ (cubic) | $\pm 1/\sqrt{3} \approx \pm 0.57735$ | $1,\ 1$ | $2\times 2$ full Q4; reduced Q8 |
| $3$ | $5$ (quintic) | $-\sqrt{3/5},\ 0,\ +\sqrt{3/5}$ | $5/9,\ 8/9,\ 5/9$ | $3\times 3$ full quadratic Q8/Q9 |

### 3. Under-integration and spurious hourglass zero-energy modes

On a rectangular Q4 element, $\mathbf{B}(\xi, \eta)$ is linear in $\xi$ and $\eta$, so $\mathbf{B}^T\mathbf{D}\mathbf{B}$ is quadratic (degree $2$). Full **$2 \times 2$ Gauss quadrature** integrates cubics exactly (degree $3 \ge 2$) and produces the exact matrix rank ($8 - 3 = 5$ nonzero elastic eigenvalues after accounting for 3 rigid-body modes in 2D). If an analyst tries to save runtime—or cure locking—by dropping to **$1 \times 1$ single-point reduced integration** at the center $(\xi, \eta) = (0, 0)$, the resulting stiffness matrix has rank at most $3$ (the 3 stress components evaluated at one point), leaving $5 - 3 = 2$ non-rigid **hourglass (keystone) deformation modes** with identically zero strain at $(0, 0)$! Under point loads, an unstabilized $1 \times 1$ Q4 mesh explodes into wild alternating checkerboard zigzags unless artificial hourglass stabilization stiffness is added (or $2 \times 2$ / selective reduced integration is used instead).

## Fully worked example

Execute exact CST area, rectangular and trapezoidal Q4 Jacobian, and Gauss–Legendre quadrature calculations.

1. **Constant Strain Triangle (CST) area calculation:**
   Given counterclockwise vertices $(0, 0)$, $(40.0, 0)$, and $(10.0, 30.0)\ \mathrm{mm}$:

$$
A = \frac{1}{2}\left[(40.0 - 0)(30.0 - 0) - (10.0 - 0)(0 - 0)\right] = \frac{1200.0}{2} = 600.0\ \mathrm{mm^2}.
$$

   *(Check variant: a larger triangle with vertices $(0, 0)$, $(50.0, 0)$, and $(15.0, 40.0)\ \mathrm{mm}$ encloses $A = \frac{1}{2}(50.0 \times 40.0) = 1000.0\ \mathrm{mm^2}$.)*

2. **Rectangular Q4 constant Jacobian determinant:**
   For a rectangular Q4 element of physical width $L_x = 12.0\ \mathrm{mm}$ and height $L_y = 8.0\ \mathrm{mm}$ mapped from $[-1, 1]^2$:

$$
\frac{\partial x}{\partial \xi} = \frac{L_x}{2} = 6.00\ \mathrm{mm}, \qquad \frac{\partial y}{\partial \eta} = \frac{L_y}{2} = 4.00\ \mathrm{mm}, \qquad \det\mathbf{J} = (6.00)(4.00) = 24.00\ \mathrm{mm^2}.
$$

   Check area conservation: $\int_{-1}^1\int_{-1}^1 24.00\,d\xi\,d\eta = 4(24.00) = 96.00\ \mathrm{mm^2} = L_x L_y$.

3. **Distorted trapezoidal Q4 Jacobian determinant at element center and corner:**
   Consider a trapezoidal Q4 element with counterclockwise vertices $(0, 0)$, $(10.0, 0)$, $(8.0, 6.0)$, and $(0, 6.0)\ \mathrm{mm}$. Summing $x(\xi, \eta) = \sum N_i x_i$ and $y(\xi, \eta) = \sum N_i y_i$:

$$
x(\xi, \eta) = \frac{1}{4}\left[10.0(1+\xi)(1-\eta) + 8.0(1+\xi)(1+\eta)\right] = (1 + \xi)(4.50 - 0.50\,\eta), \qquad y(\xi, \eta) = 3.00(1 + \eta).
$$

   Differentiating gives $\partial x/\partial \xi = 4.50 - 0.50\eta$, $\partial x/\partial \eta = -0.50(1 + \xi)$, $\partial y/\partial \xi = 0$, and $\partial y/\partial \eta = 3.00$. At element center $(\xi, \eta) = (0, 0)$:

$$
\det\mathbf{J}(0, 0) = (4.50)(3.00) - (0)(-0.50) = 13.50\ \mathrm{mm^2},
$$

   and integrating over $[-1, 1]^2$ recovers exact trapezoid area $4 \times 13.50 = 54.0\ \mathrm{mm^2} = \frac{10 + 8}{2}\times 6$! Now inspect a more strongly tapered trapezoid with vertices $(0, 0)$, $(10.0, 0)$, $(4.0, 6.0)$, and $(0, 6.0)\ \mathrm{mm}$: here $x(\xi, \eta) = (1 + \xi)(3.50 - 1.50\eta)$, so at top-right corner $(\xi, \eta) = (+1, +1)$, $\partial x/\partial \xi = 3.50 - 1.50 = 2.00\ \mathrm{mm}$ and $\det\mathbf{J}(+1, +1) = (2.00)(3.00) = 6.00\ \mathrm{mm^2} > 0$ (still strictly positive and valid; shrinking the top edge past zero to negative $x_3$ drives $\det\mathbf{J} \le 0$ and invalidates the element!).

4. **2-point Gauss–Legendre quadrature error on a quartic integrand:**
   Evaluate $I = \int_{-1}^{1} (9\xi^4 + 3\xi^2 + 2)\,d\xi$ using 2-point Gauss–Legendre quadrature ($\xi_{1,2} = \pm 1/\sqrt{3}$, $w_1 = w_2 = 1$). Since $\xi^2 = 1/3$ and $\xi^4 = 1/9$ at both Gauss points:

$$
g\!\left(\pm\frac{1}{\sqrt{3}}\right) = 9\left(\frac{1}{9}\right) + 3\left(\frac{1}{3}\right) + 2 = 1 + 1 + 2 = 4.000 \implies I_{\mathrm{G2}} = (1)(4.000) + (1)(4.000) = 8.000.
$$

   Compare the exact analytical integral $I_{\mathrm{exact}} = 2\left(\frac{9}{5} + 1 + 2\right) = 9.600$: because degree $4$ exceeds the 2-point exactness ceiling $2(2) - 1 = 3$, 2-point quadrature under-estimates the quartic by $16.67\%$, whereas 3-point quadrature ($2(3) - 1 = 5 \ge 4$) recovers $9.600$ identically!

## Regimes, assumptions, and non-operational scope boundaries

Standard isoparametric Q4 elements with straight edges approximate curved boundaries as piecewise polygons ($O(h^2)$ geometric error); curved fillets and circular pressure vessels require quadratic curved-edge elements (Q8/Q9 or T6) with midside nodes placed smoothly without exceeding the quarter-point singularity threshold (moving a midside node past $25\%$ of edge length drives $\det\mathbf{J} \le 0$!). Likewise, reduced $1 \times 1$ integration must never be deployed without verified hourglass stabilization control. All meshes, derivations, and numerical examples in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) structural stamp, no ASME BPVC or nuclear qualification, no FAA/EASA flight certification, no university academic credit, and no HR credentialing**.
