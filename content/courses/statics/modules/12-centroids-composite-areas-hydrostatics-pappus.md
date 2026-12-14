# Centroids, Composite Areas, Hydrostatic Pressure Prisms, and Pappus-Guldinus Theorems

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Center of Gravity, Centroids, and Composite Summation

Distributed body forces such as gravity or uniform surface pressures act through a balance point. For a planar region $A$ of uniform density and thickness under constant gravity, the center of mass coincides with the geometric **centroid** $(\bar{x}, \bar{y})$, defined by first moments of area:

$$\bar{x} = \frac{\int_A x\,dA}{\int_A dA}, \qquad \bar{y} = \frac{\int_A y\,dA}{\int_A dA}.$$

Notice that evaluating $\int_A (y - \bar{y})\,dA$ about any axis passing directly through the centroid gives **zero** identically. For complex engineering cross sections built from rectangles, triangles, circles, and cutouts, integration reduces to signed summation:

$$\bar{x} = \frac{\sum_{i} \tilde{x}_i A_i}{\sum_{i} A_i}, \qquad \bar{y} = \frac{\sum_{i} \tilde{y}_i A_i}{\sum_{i} A_i},$$

where circular holes or notched cutouts enter with **negative** area $A_i < 0$. For a parabolic spandrel bounded by $y = h(x/b)^2$, $y = 0$, and $x = b$ (area $A = bh/3$), direct integration yields $\bar{x} = \frac{3}{4}b$ and $\bar{y} = \frac{3}{10}h$.

## 2. Hydrostatic Pressure Prisms on Submerged Gates

In a static incompressible fluid of density $\rho$ under gravity $g$, gauge pressure grows linearly with vertical depth $h$ below the free surface: $p(h) = \rho g h$. On a vertical rectangular sluice gate of width $b$ and height $H$ whose top edge sits flush with the free surface, pressure forms a triangular prism from $0$ at the top to $\rho g H$ at the bottom:

$$F_R = p_{\text{avg}}\,A = \left(\frac{1}{2}\rho g H\right)(bH), \qquad y_{\text{cp}} = \frac{2}{3}H,$$

where $y_{\text{cp}}$ is the depth of the **center of pressure** (the centroid of the pressure prism), lying strictly below the geometric centroid $H/2$.

## 3. Theorems of Pappus and Guldinus

When a planar generating curve of length $L$ or planar area $A$ revolves through angle $\theta$ (in radians) about a coplanar axis that it **does not intersect**, the surface area and solid volume swept out depend solely on the arc path traveled by the generator's centroid:

$$A_{\text{rev}} = \theta\,\bar{r}\,L, \qquad V_{\text{rev}} = \theta\,\bar{r}\,A,$$

where $\bar{r}$ is the perpendicular distance from the axis of revolution to the centroid of the curve or area. For a full revolution, $\theta = 2\pi$.

## 4. Worked Example: Composite L-Bracket and Submerged Gate

Consider an asymmetric L-bracket composed of a vertical leg ($20.0\text{ mm} \times 80.0\text{ mm}$, $A_1 = 1600\text{ mm}^2$ centered at $(10.0, 40.0)\text{ mm}$) and a horizontal foot ($60.0\text{ mm} \times 20.0\text{ mm}$ from $x = 20$ to $80\text{ mm}$, $A_2 = 1200\text{ mm}^2$ centered at $(50.0, 10.0)\text{ mm}$):
1. **Total area and centroid:** $A = 1600 + 1200 = 2800\text{ mm}^2$. Thus $\bar{x} = \frac{1600(10.0) + 1200(50.0)}{2800} = \frac{76{,}000}{2800} = 27.14\text{ mm}$, and by symmetry $\bar{y} = 27.14\text{ mm}$.
2. **Submerged vertical gate:** A $1.50\text{ m}$ wide by $2.00\text{ m}$ tall vertical freshwater gate ($\rho = 1000\text{ kg/m}^3$, $g = 9.81\text{ m/s}^2$) flush with the surface sustains $F_R = \frac{1}{2}(1000)(9.81)(2.00)(1.50 \times 2.00) = 29.43\text{ kN}$ acting at $y_{\text{cp}} = \frac{2}{3}(2.00) = 1.333\text{ m}$ depth.

## 5. Model Assumptions and Scope Boundaries

Hydrostatic gate calculations assume incompressible static fluid with negligible surface waves, and Pappus–Guldinus requires non-crossing generators. Curved-shell fluid loading belongs to `fluid-mechanics`, and dam/sluice structural certification lies outside this educational statics course.
