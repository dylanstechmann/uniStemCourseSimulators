# Centroids, Composite Areas, Hydrostatic Pressure Prisms, and Pappus-Guldinus Theorems

**Course:** Engineering Statics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Center of Gravity, Geometric Centroids, and Composite Summation

Distributed body forces such as gravity and continuous surface pressures reduce statically to a single resultant acting through a weighted balance point. For a homogeneous planar plate of uniform density $\rho$, uniform thickness $t$, and area $A$ in a constant gravity field $g$, the center of gravity coincides identically with the geometric **centroid** $(\bar{x}, \bar{y})$, defined by first moments of area:

$$\bar{x} = \frac{Q_y}{A} = \frac{\int_A x\,dA}{\int_A dA}, \qquad \bar{y} = \frac{Q_x}{A} = \frac{\int_A y\,dA}{\int_A dA}.$$

About any axis passing directly through the centroid, the first moment vanishes identically: $\int_A (x - \bar{x})\,dA = 0$ and $\int_A (y - \bar{y})\,dA = 0$. Consequently, any axis of geometric reflection symmetry must pass through the centroid. For practical engineering cross sections built from rectangles, triangles, semicircles, and cutouts, integration decomposes into signed algebraic summation:

$$\bar{x} = \frac{\sum_{i} \tilde{x}_i A_i}{\sum_{i} A_i}, \qquad \bar{y} = \frac{\sum_{i} \tilde{y}_i A_i}{\sum_{i} A_i},$$

where circular holes, slots, or notched recesses enter strictly with **negative** area $A_i < 0$.

## 2. Hydrostatic Pressure Prisms and Pappus-Guldinus Theorems

In a static incompressible fluid of density $\rho$ under uniform gravity $g$, gauge pressure increases linearly with vertical depth $h$ below the free surface: $p(h) = \rho g h$. Integrating pressure across a submerged planar gate yields total hydrostatic force $F_R$ and the **center of pressure** $y_{\text{cp}}$—the exact line of action of $F_R$, which always lies strictly deeper than the gate's geometric centroid.

Independently, the two **Theorems of Pappus and Guldinus** link first-moment centroids directly to 3D geometry of revolution: revolving a non-intersecting planar curve of length $L$ or planar area $A$ through angle $\theta$ (in radians) about a coplanar axis sweeps surface area $A_{\text{rev}} = \theta\,\bar{r}\,L$ and solid volume $V_{\text{rev}} = \theta\,\bar{r}\,A$, where $\bar{r}$ is the perpendicular distance from the revolution axis to the generator's centroid.

## 3. First-Principles Derivation: Integral Centroids, Pappus-Guldinus Proofs, and Planar/Curved Hydrostatic Forces

### 3.1 First-Moment Centroid Integrals for Canonical Geometries

Equating the gravitational moment of a flat plate about the $y$-axis ($\bar{x} W = \int x\,dW$ with $dW = \rho g t\,dA$) cancels constant $\rho g t$ to establish $\bar{x} = \frac{1}{A}\int_A x\,dA$. Evaluating elementary strips derives standard reference centroids from scratch:

1. **Power-law spandrel** bounded by $y = h(x/b)^n$, $y = 0$, and $x = b$ ($n > 0$): using vertical strip $dA = y\,dx$ centered at $(x, y/2)$,
   $$A = \int_0^b h\left(\frac{x}{b}\right)^n dx = \frac{bh}{n+1}, \qquad \bar{x} = \frac{1}{A}\int_0^b x\,h\left(\frac{x}{b}\right)^n dx = \frac{n+1}{n+2}\,b,$$
   $$\bar{y} = \frac{1}{A}\int_0^b \frac{y}{2}\,(y\,dx) = \frac{n+1}{2bh}\int_0^b h^2\left(\frac{x}{b}\right)^{2n} dx = \frac{n+1}{2(2n+1)}\,h.$$
   Setting $n = 1$ gives a right triangle ($A = bh/2, \bar{x} = \frac{2}{3}b$ from apex, $\bar{y} = \frac{1}{3}h$); setting $n = 2$ gives a quadratic parabolic spandrel ($A = bh/3, \bar{x} = \frac{3}{4}b, \bar{y} = \frac{3}{10}h$).
2. **Semicircular disk** of radius $R$ occupying $y \ge 0$: in polar coordinates ($dA = r\,dr\,d\theta$, $y = r\sin\theta$, $A = \frac{1}{2}\pi R^2$),
   $$\bar{y} = \frac{2}{\pi R^2}\int_0^{\pi}\int_0^{R} (r\sin\theta)\,r\,dr\,d\theta = \frac{2}{\pi R^2}\left(\frac{R^3}{3}\right)\big[-\cos\theta\big]_0^{\pi} = \frac{4R}{3\pi} \approx 0.4244\,R.$$

### 3.2 Integral Proofs of Pappus-Guldinus Theorems I and II

Let a smooth planar generating curve $\mathcal{C}$ of arc length $L$ (or planar region $\mathcal{A}$ of area $A$) lie entirely on one side of a coplanar revolution axis (say the $z$-axis, so radial coordinate $r \ge 0$ everywhere—strictly non-intersecting).
- **Theorem I (Surface area of revolution):** Revolving an infinitesimal arc element $ds$ at radius $r$ through angle $\theta$ radians traces a circular frustum ribbon of arc length $\theta r$ and width $ds$, contributing differential surface area $dA_{\text{rev}} = (\theta r)\,ds$. Integrating along $\mathcal{C}$ and invoking the curve-centroid definition $\int_{\mathcal{C}} r\,ds = \bar{r}\,L$ proves
  $$A_{\text{rev}} = \int_{\mathcal{C}} \theta r\,ds = \theta \int_{\mathcal{C}} r\,ds = \theta\,\bar{r}\,L.$$
- **Theorem II (Volume of revolution):** Revolving an infinitesimal planar area patch $dA$ at radius $r$ through angle $\theta$ radians sweeps an elemental circular ring of length $\theta r$ and cross section $dA$, contributing differential volume $dV_{\text{rev}} = (\theta r)\,dA$. Integrating over $\mathcal{A}$ and invoking $\int_{\mathcal{A}} r\,dA = \bar{r}\,A$ proves
  $$V_{\text{rev}} = \int_{\mathcal{A}} \theta r\,dA = \theta \int_{\mathcal{A}} r\,dA = \theta\,\bar{r}\,A.$$

As a consistency check, revolving a semicircular disk ($A = \frac{1}{2}\pi R^2$, $\bar{r} = \frac{4R}{3\pi}$) by $\theta = 2\pi$ recovers the exact volume of a sphere: $V = (2\pi)\!\left(\frac{4R}{3\pi}\right)\!\left(\frac{1}{2}\pi R^2\right) = \frac{4}{3}\pi R^3$. Conversely, equating $A_{\text{sphere}} = 4\pi R^2 = (2\pi)\bar{r}_{\text{arc}}(\pi R)$ instantly yields the semicircular **wire** centroid $\bar{r}_{\text{arc}} = \frac{2R}{\pi}$ without integrating!

### 3.3 Submerged Planar and Curved Hydrostatic Force & Center of Pressure

Consider a flat submerged gate of arbitrary shape $A$ inclined at angle $\alpha$ below the horizontal free surface. Measure slant coordinate $y$ down the inclined gate plane from the waterline intersection $O$, so vertical depth is $h = y\sin\alpha$ and local hydrostatic gauge pressure is $p(y) = \rho g y\sin\alpha$.
1. **Total hydrostatic resultant $F_R$:** Integrating pressure normal to the gate gives
   $$F_R = \int_A p(y)\,dA = \rho g \sin\alpha \int_A y\,dA = \rho g (\bar{y}\sin\alpha)\,A = \rho g h_c\,A = p_c\,A,$$
   where $p_c = \rho g h_c$ is the pressure evaluated at the gate's geometric centroid!
2. **Center of pressure $y_{\text{cp}}$:** Equating the moment of resultant $F_R$ about the waterline axis $O$ to the integrated pressure moment gives
   $$y_{\text{cp}}\,F_R = \int_A y\,p(y)\,dA = \rho g \sin\alpha \int_A y^2\,dA = \rho g \sin\alpha\,I_{xO},$$
   where $I_{xO} = \int_A y^2\,dA$ is the second moment of area about the waterline. Substituting the parallel-axis theorem $I_{xO} = \bar{I}_{xx} + A\bar{y}^2$ (Module 14) and dividing by $F_R = \rho g \sin\alpha\,\bar{y}A$ cancels $\rho, g$, and $\sin\alpha$ identically, proving the universal center-of-pressure equation:
   $$y_{\text{cp}} = \bar{y} + \frac{\bar{I}_{xx}}{\bar{y}\,A}.$$

Because $\bar{I}_{xx} > 0$ and $\bar{y}A > 0$, the center of pressure **always lies strictly below the centroid** ($y_{\text{cp}} > \bar{y}$), approaching $\bar{y}$ asymptotically as submergence depth $\bar{y} \to \infty$ (where pressure becomes nearly uniform across the gate). For a vertical flush rectangular gate of height $H$ ($\bar{y} = H/2$, $\bar{I}_{xx} = bH^3/12$), this recovers $y_{\text{cp}} = \frac{H}{2} + \frac{bH^3/12}{(H/2)(bH)} = \frac{2}{3}H$.

3. **Curved submerged surfaces:** Isolate the stationary fluid block bounded by the curved gate, a horizontal plane (or free surface), and a vertical projection plane. Horizontal and vertical equilibrium of this fluid block proves:
   - **Horizontal component:** $F_H = p_{c,\text{proj}}\,A_{\text{proj}}$ equals the hydrostatic force on the vertical projection of the curved surface, acting at that projection's center of pressure.
   - **Vertical component:** $F_V = \rho g V_{\text{fluid}}$ equals the weight of the real (or imaginary displaced) fluid volume vertically above the curved surface up to the free surface, acting through that fluid volume's centroid.
   - **Circular-arc shortcut:** For a circular cylindrical gate of radius $R$, every elemental pressure vector $p\,dA\,\hat{\mathbf{n}}$ points radially through the cylinder center, so the total resultant $\mathbf{F}_R = \sqrt{F_H^2 + F_V^2}$ must pass directly through the center of curvature—producing zero hydrostatic moment about a central radial hinge!

## 4. Quantitative Scaling and Regime Comparison

| Submerged Rectangular Gate ($b \times H$) or Geometry | Depth Parameter $y_1 / H$ (top slant depth) | Centroid $\bar{y} / H$ | Offset $(y_{\text{cp}} - \bar{y}) / H = \frac{1}{12(\bar{y}/H)}$ | Center of Pressure $y_{\text{cp}} / H$ | Physical Pressure-Prism Regime |
| --- | ---: | ---: | ---: | ---: | --- |
| Surface-flush gate ($y_1 = 0$) | $0.00$ | $0.500$ | $0.1667$ | $0.6667$ | Pure triangular prism ($2H/3$ rule) |
| Shallow submerged gate ($y_1 = 0.5H$) | $0.50$ | $1.000$ | $0.0833$ | $1.0833$ | Steep trapezoidal prism |
| Moderate submerged gate ($y_1 = 2.0H$) | $2.00$ | $2.500$ | $0.0333$ | $2.5333$ | Offset drops $5\times$ vs. flush gate |
| Deeply submerged hatch ($y_1 = 10.0H$) | $10.00$ | $10.500$ | $0.0079$ | $10.5079$ | Nearly uniform pressure ($y_{\text{cp}} \approx \bar{y}$) |
| Circular quadrant gate (radius $R$, flush) | $0.00$ | Curved | $F_H = \frac{1}{2}\rho g b R^2$, $F_V = \frac{\pi}{4}\rho g b R^2$ | Line through arc center | Resultant angle $\arctan(\pi/2) = 57.5^\circ$ |

## 5. Worked Example: Composite L-Bracket and Submerged Gate

Consider an asymmetric L-bracket composed of a vertical leg ($20.0\text{ mm} \times 80.0\text{ mm}$, $A_1 = 1600\text{ mm}^2$ centered at $(10.0, 40.0)\text{ mm}$) and a horizontal foot ($60.0\text{ mm} \times 20.0\text{ mm}$ spanning $x = 20$ to $80\text{ mm}$, $A_2 = 1200\text{ mm}^2$ centered at $(50.0, 10.0)\text{ mm}$):

1. **Composite area and centroid:** $A = 1600 + 1200 = 2800\text{ mm}^2$. First-moment summation gives $\bar{x} = \frac{1600(10.0) + 1200(50.0)}{2800} = \frac{76{,}000}{2800} = 27.14\text{ mm}$, and by symmetry across $y = x$, $\bar{y} = 27.14\text{ mm}$—notably lying *outside* the solid L-material in the concave corner!
2. **Submerged vertical gate:** A $1.50\text{ m}$ wide by $2.00\text{ m}$ tall vertical freshwater gate ($\rho = 1000\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$) sitting flush with the free surface sustains $F_R = \frac{1}{2}(1000)(9.81)(2.00)(1.50 \times 2.00) = 29.43\text{ kN}$ acting at $y_{\text{cp}} = \frac{2}{3}(2.00) = 1.333\text{ m}$ depth. If the same gate sits $2.00\text{ m}$ deeper ($y_1 = 2.00\text{ m}, \bar{y} = 3.00\text{ m}$), total force triples to $88.29\text{ kN}$, while the pressure-center offset shrinks to $y_{\text{cp}} - \bar{y} = \frac{2.00^2}{12(3.00)} = 0.111\text{ m}$ ($y_{\text{cp}} = 3.111\text{ m}$).

## 6. Model Breakdown, Physical Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Physical Confounders

- **Non-uniform density and composite materials:** Geometric centroids match centers of gravity *only* for uniform density $\rho$ and uniform thickness $t$; bimetal or reinforced-concrete cross sections require mass-weighted (or modulus-weighted) integration rather than pure area centroids.
- **Self-intersecting Pappus generators:** If a curve or area crosses the revolution axis, negative and positive radii cancel algebraically inside $\int r\,dA$, invalidating $\theta\,\bar{r}\,A$ as total swept volume or surface area.
- **Fluid stratification, waves, and enclosed ullage pressure:** Real reservoirs experience silt density gradients, dynamic wave slosh impact, and seismic hydrodynamic pressure beyond static $p = \rho g h$; pressurized closed tanks add uniform gauge head $p_0$, shifting $\bar{y}$ effectively upward to an equivalent free-surface height $h_{\text{eq}} = p_0/(\rho g)$.
- **Atmospheric pressure cancellation:** Gauge-pressure integration assumes ambient atmospheric pressure $p_{\text{atm}}$ acts on the dry back side of the gate; vacuum-backed chambers require absolute pressure $p_{\text{atm}} + \rho g h$.

### 6.2 Scope Boundaries

All centroids, Pappus–Guldinus solids, and hydrostatic gate forces above are synthetic rigid-body educational models. Buoyancy stability, 3D curved-shell hydrostatics, and open-channel hydrodynamics belong to `fluid-mechanics`, and dam or sluice-gate structural design requires PE qualification outside this formative statics course.
