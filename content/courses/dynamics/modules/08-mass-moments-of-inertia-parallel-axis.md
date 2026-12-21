# Mass Moments of Inertia, Parallel-Axis Theorem, Radius of Gyration, and Composite Bodies

**Course:** Engineering Dynamics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Rotational Inertia and Canonical Centroidal Moments

Rotational inertia quantifies a rigid body's resistance to angular acceleration about a specified axis, weighting distant mass elements quadratically by their perpendicular lever arm $r_\perp$ from that axis:

$$I_a = \int_m r_\perp^2\,dm \quad [\text{kg}\cdot\text{m}^2].$$

For homogeneous bodies of mass $m$, direct volume integration yields five foundational centroidal moments of inertia that serve as building blocks for composite engineering assemblies:
- **Slender uniform rod** (length $L$, transverse axis through center $G$): $I_G = \frac{1}{12}mL^2$ (and about one end: $I_O = \frac{1}{3}mL^2$).
- **Solid circular disk or cylinder** (radius $R$, symmetry axis): $I_G = \frac{1}{2}mR^2$.
- **Thin-walled circular hoop or cylindrical shell** (radius $R$, symmetry axis): $I_G = mR^2$.
- **Solid uniform sphere** (radius $R$, any diametral axis): $I_G = \frac{2}{5}mR^2$ (hollow thin spherical shell: $\frac{2}{3}mR^2$).
- **Uniform rectangular plate** (sides $a \times b$, out-of-plane axis through $G$): $I_G = \frac{1}{12}m(a^2 + b^2)$.

## 2. First-Principles Derivation: Inertia Tensor, Steiner Parallel-Axis Theorem, Gyration Radius, and Principal-Axis Rotation

### 2.1 Rigid-Body Inertia Tensor $I_{ij}$

For a three-dimensional rigid body referred to orthogonal Cartesian axes $(x_1, x_2, x_3) = (x, y, z)$ passing through an origin $O$, the kinetic energy of rotation $T_{\text{rot}} = \frac{1}{2}\int_m |\boldsymbol{\omega}\times\mathbf{r}|^2\,dm$ expands via Lagrange's identity $|\boldsymbol{\omega}\times\mathbf{r}|^2 = |\boldsymbol{\omega}|^2|\mathbf{r}|^2 - (\boldsymbol{\omega}\cdot\mathbf{r})^2$ into the quadratic form $T_{\text{rot}} = \frac{1}{2}\sum_{i,j=1}^3 \omega_i I_{ij} \omega_j$, defining the symmetric $3 \times 3$ **inertia tensor** $\mathbf{I}$:

$$I_{ij} = \int_m \left(|\mathbf{r}|^2 \delta_{ij} - x_i x_j\right) dm,$$

where $\delta_{ij}$ is the Kronecker delta ($1$ for $i=j$, $0$ for $i\neq j$). Writing out the components explicitly yields positive diagonal **moments of inertia** and off-diagonal **products of inertia**:

$$I_{xx} = \int_m (y^2 + z^2)\,dm, \qquad I_{yy} = \int_m (x^2 + z^2)\,dm, \qquad I_{zz} = \int_m (x^2 + y^2)\,dm,$$

$$I_{xy} = I_{yx} = -\int_m x y\,dm, \qquad I_{xz} = I_{zx} = -\int_m x z\,dm, \qquad I_{yz} = I_{zy} = -\int_m y z\,dm.$$

(Many engineering texts define the scalar product integral with a positive sign $P_{xy} = +\int xy\,dm$ and place explicit minus signs off-diagonal in the matrix $\mathbf{I}$; both notations represent the exact same symmetric tensor provided the sign convention is kept consistent.) Because $r_z^2 = x^2 + y^2$ for a thin planar lamina ($z \equiv 0$), adding $I_{xx} = \int y^2\,dm$ and $I_{yy} = \int x^2\,dm$ immediately proves the **perpendicular-axis theorem** $I_{zz} = I_{xx} + I_{yy}$ for flat plates.

### 2.2 Proof of the Parallel-Axis (Steiner) Theorem ($I = I_G + m d^2$)

Let $(x', y', z')$ be centroidal axes with origin at the body's **center of mass** $G$, and let $(x, y, z)$ be a set of *parallel* axes with origin at arbitrary point $O$ displaced by constant vector $\mathbf{d} = (d_x, d_y, d_z)$ from $G$ to $O$ (so a mass element's position relative to $O$ is $\mathbf{r} = \mathbf{r}' - \mathbf{d}$, or equivalently $\mathbf{r} = \mathbf{r}' + \mathbf{r}_{G/O}$ where $\mathbf{r}_{G/O} = (a_x, a_y, a_z)$). For the $z$-axis moment of inertia about $O$:

$$I_{zz}^O = \int_m \left\{(x' + a_x)^2 + (y' + a_y)^2\right\} dm.$$

Expand both binomial squares and separate the integrals:

$$I_{zz}^O = \int_m \left\{(x')^2 + (y')^2\right\} dm + \left(a_x^2 + a_y^2\right)\int_m dm + 2 a_x \int_m x'\,dm + 2 a_y \int_m y'\,dm.$$

By the very definition of the center of mass $G$, the first mass moments about $G$ vanish identically:

$$\int_m x'\,dm = 0, \qquad \int_m y'\,dm = 0.$$

Setting $d^2 = a_x^2 + a_y^2$ (the squared perpendicular distance between the two parallel $z$-axes) leaves **Steiner's parallel-axis theorem**:

$$I_O = I_G + m\,d^2.$$

Extending the exact same expansion to all components of $I_{ij}$ yields the full tensor parallel-axis theorem:

$$I_{ij}^O = I_{ij}^G + m\left(|\mathbf{a}|^2 \delta_{ij} - a_i a_j\right).$$

Two vital corollaries follow directly from this proof:
1. **Strict centroidal minimum:** Because $m d^2 > 0$ for every $d > 0$, the centroidal axis through $G$ strictly minimizes mass moment of inertia among all parallel axes.
2. **Mandatory routing through $G$:** The cross-terms vanish *only* when the starting axis passes through $G$. To transfer inertia between two non-centroidal parallel axes $A$ and $B$, you must subtract back to $G$ first and then add to $B$: $I_B = I_A - m d_{AG}^2 + m d_{GB}^2$.

### 2.3 Radius of Gyration $k_G$ and Dimensionless Shape Factor $\beta$

Define the **radius of gyration** $k_a$ about axis $a$ as the distance at which concentrating the entire mass $m$ into a point or thin ring yields the exact same rotational inertia:

$$I_a = m\,k_a^2 \iff k_a = \sqrt{\frac{I_a}{m}} \quad [\text{m}].$$

Dividing the parallel-axis theorem by total mass $m$ gives the Pythagorean gyration shift $k_O^2 = k_G^2 + d^2$. Because $r_\perp^2$ weights outer material quadratically, $k_G$ is the root-mean-square radius of the mass distribution and always exceeds the linear mean radius whenever mass varies radially. For rolling and rotating bodies of outer radius $R$, the dimensionless **inertia shape factor** $\beta \equiv k_G^2 / R^2 = I_G / (m R^2) \in (0, 1]$ governs rolling acceleration and kinetic-energy partitioning (Modules 9–10).

### 2.4 Planar Principal-Axis Rotation Transformation

Suppose a planar rigid body in the $x$-$y$ plane has known centroidal moments $I_{xx} = \int y^2\,dm$, $I_{yy} = \int x^2\,dm$, and scalar product integral $P_{xy} = \int xy\,dm$ (so tensor entry $I_{xy} = -P_{xy}$). Rotate the coordinate axes counterclockwise by angle $\phi$ to $(x', y')$:

$$x' = x\cos\phi + y\sin\phi, \qquad y' = -x\sin\phi + y\cos\phi.$$

Substituting $x'$ and $y'$ into $I_{x'x'} = \int (y')^2\,dm$, $I_{y'y'} = \int (x')^2\,dm$, and $P_{x'y'} = \int x' y'\,dm$ and applying double-angle trigonometric identities yields the **inertia rotation transformation** (identical algebraically to Mohr's circle for stress):

$$I_{x'x'} = \frac{I_{xx} + I_{yy}}{2} + \frac{I_{xx} - I_{yy}}{2}\cos 2\phi - P_{xy}\sin 2\phi,$$

$$I_{y'y'} = \frac{I_{xx} + I_{yy}}{2} - \frac{I_{xx} - I_{yy}}{2}\cos 2\phi + P_{xy}\sin 2\phi,$$

$$P_{x'y'} = \frac{I_{xx} - I_{yy}}{2}\sin 2\phi + P_{xy}\cos 2\phi.$$

Setting $dI_{x'x'}/d\phi = 0$ simultaneously makes the product of inertia vanish ($P_{x'y'} = 0$), locating the orthogonal **principal axes** at orientation $\phi_p$ and the extremal **principal moments of inertia** $(I_{\max}, I_{\min})$:

$$\tan 2\phi_p = -\frac{2 P_{xy}}{I_{xx} - I_{yy}}, \qquad I_{\max,\min} = \frac{I_{xx} + I_{yy}}{2} \pm \sqrt{\left(\frac{I_{xx} - I_{yy}}{2}\right)^2 + P_{xy}^2}.$$

Two rotational invariants provide instant algebraic verification: the trace $I_{x'x'} + I_{y'y'} = I_{xx} + I_{yy} = I_{\max} + I_{\min}$ and the determinant $I_{x'x'}I_{y'y'} - P_{x'y'}^2 = I_{xx}I_{yy} - P_{xy}^2 = I_{\max}I_{\min}$ remain completely unchanged under any axis rotation $\phi$.

For composite assemblies containing $N$ simple subcomponents or circular/rectangular cutouts, signed superposition sums every component shifted to a common axis $O$: $I_O = \sum_{i=1}^N \pm(I_{G,i} + m_i d_i^2)$, subtracting both the cutout's centroidal inertia and its parallel-axis offset $m_h d^2$.

## 3. Quantitative Scaling and Regime Comparison

| Homogeneous Geometry | Centroidal $I_G$ | Radius of Gyration $k_G$ | Shape Factor $\beta = k_G^2/R^2$ | Mass-Distribution Physics |
| --- | --- | --- | --- | --- |
| Solid uniform sphere ($R$) | $\frac{2}{5}mR^2$ | $0.6325\,R$ | $0.400$ | Mass concentrated near core; fastest solid roller |
| Solid circular cylinder / disk ($R$) | $\frac{1}{2}mR^2$ | $0.7071\,R$ | $0.500$ | Uniform radial area weighting ($\int r^3 dr$) |
| Thin spherical shell ($R$) | $\frac{2}{3}mR^2$ | $0.8165\,R$ | $0.667$ | Surface mass averaged over latitude $\sin^2\phi$ |
| Thin-walled circular hoop ($R$) | $mR^2$ | $1.000\,R$ | $1.000$ | All mass at outer radius; maximum flywheel $I/m$ |
| Slender rod ($L$, transverse at $G$ / end) | $\frac{1}{12}mL^2$ / $\frac{1}{3}mL^2$ | $0.2887\,L$ / $0.5774\,L$ | — | Shifting pivot to end quadruples inertia ($4\times$) |

## 4. Worked Example: Disk with Off-Center Cutout and Principal-Axis Eigenvalues

First, consider a uniform circular steel plate of outer radius $R_o = 0.50\text{ m}$ whose unperforated mass is $M_0 = 12.0\text{ kg}$, containing a circular cutout of radius $r_h = 0.15\text{ m}$ centered at $d = 0.25\text{ m}$ from the plate center $O$:
1. **Removed mass:** $m_h = M_0\left(\frac{r_h}{R_o}\right)^2 = 12.0\left(\frac{0.15}{0.50}\right)^2 = 12.0(0.090) = 1.080\text{ kg}$, leaving net mass $m_{\text{net}} = 10.92\text{ kg}$.
2. **Net inertia about plate center $O$:**
   $$I_O = \frac{1}{2}M_0 R_o^2 - \left(\frac{1}{2}m_h r_h^2 + m_h d^2\right) = 1.500 - \left(0.01215 + 0.06750\right) = 1.42035\text{ kg}\cdot\text{m}^2.$$
3. **Radius of gyration about $O$:** $k_O = \sqrt{1.42035 / 10.92} = 0.3606\text{ m}$. Notice that removing mass at $d = 0.25\text{ m} < k_{O,\text{solid}} = 0.3536\text{ m}$ actually *increases* the radius of gyration from $0.3536\text{ m}$ to $0.3606\text{ m}$ because the remaining mass sits farther outward on average!

Second, suppose an asymmetric bracket has planar centroidal inertias $I_{xx} = 0.500\text{ kg}\cdot\text{m}^2$, $I_{yy} = 0.260\text{ kg}\cdot\text{m}^2$, and $P_{xy} = 0.0900\text{ kg}\cdot\text{m}^2$. Average inertia is $0.380$, half-difference is $0.120$, and Mohr radius is $\sqrt{0.120^2 + 0.0900^2} = 0.150\text{ kg}\cdot\text{m}^2$, yielding $I_{\max} = 0.530\text{ kg}\cdot\text{m}^2$, $I_{\min} = 0.230\text{ kg}\cdot\text{m}^2$, and $\phi_p = \frac{1}{2}\arctan(-0.180/0.240) = -18.43^\circ$.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### 5.1 Model Breakdown and Experimental Confounders

1. **Slender-rod thickness error:** Using $I_G = \frac{1}{12}mL^2$ for a stubby circular shaft of radius $R$ neglects the transverse thickness term $+\frac{1}{4}mR^2$; at aspect ratio $L/R = 4$, omitting thickness underestimates the exact transverse inertia by $15.8\%$ ($3/19$ of total $I_G$).
2. **Non-uniform density, welds, and fasteners:** Castings, composite laminates, and bolted flanges rarely have uniform $\rho$; steel bolts mounted at large rim radii $R$ contribute disproportionately to $I_O$ via $m_{\text{bolt}} R^2$ even when representing $< 2\%$ of total mass.
3. **Trifilar/compound-pendulum measurement confounders:** Experimental inertia extraction via pendulum period $T = 2\pi\sqrt{I_O/(mgd)}$ suffers from air added-mass drag, knife-edge rolling radius bias, and finite-amplitude period lengthening ($1 + \theta_0^2/16$).
4. **Non-centroidal parallel-axis misuse:** Directly applying $I_B = I_A + m d_{AB}^2$ without passing through $G$ is the most frequent analytical bug in composite linkage calculations.

### 5.2 Scope Boundaries

Analytical inertia tensors and Steiner shifts above assume homogeneous density, exact rigid geometry, and ideal axis alignment. CAD tetrahedral mesh integration, deformable structural mass matrices, and rotor-balancing hardware certification are explicitly excluded.
