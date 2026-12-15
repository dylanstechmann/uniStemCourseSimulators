# Mass Moments of Inertia, Parallel-Axis Theorem, Radius of Gyration, and Composite Bodies

**Course:** Engineering Dynamics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Definition of Mass Moment of Inertia and Radius of Gyration

Rotational inertia resists angular acceleration just as mass resists linear acceleration. For a rigid body of total mass $m$, the **mass moment of inertia** $I_a$ about an axis $a$ is defined by integrating the squared perpendicular distance $r_\perp$ of each mass element $dm$ from axis $a$:

$$I_a = \int_m r_\perp^2\,dm \quad [\text{kg}\cdot\text{m}^2].$$

It is often convenient to summarize $I_a$ via the **radius of gyration** $k_a$, defined as the distance at which all mass $m$ would have to be concentrated to produce the same inertia:

$$I_a = m\,k_a^2 \iff k_a = \sqrt{\frac{I_a}{m}} \quad [\text{m}].$$

Note that $k_a$ is not the distance to the center of mass $G$; because $r^2$ weights distant mass quadratically, $k_a$ always exceeds the linear average distance when mass is distributed outward. Canonical centroidal moments for homogeneous bodies include:
- **Slender uniform rod** (mass $m$, length $L$, transverse axis through center $G$): $I_G = \frac{1}{12}mL^2$ (and about one end: $I_O = \frac{1}{3}mL^2$).
- **Circular disk or solid cylinder** (mass $m$, radius $R$, central symmetry axis): $I_G = \frac{1}{2}mR^2$.
- **Thin-walled circular hoop** (mass $m$, radius $R$): $I_G = mR^2$.
- **Solid sphere** (mass $m$, radius $R$): $I_G = \frac{2}{5}mR^2$.
- **Rectangular plate** (mass $m$, sides $a \times b$, normal axis through center): $I_G = \frac{1}{12}m(a^2 + b^2)$.

## 2. Parallel-Axis Theorem and Perpendicular-Axis Theorem

If $I_G$ is the mass moment of inertia about an axis passing through the body's **center of mass** $G$, then the moment of inertia $I_O$ about any **parallel** axis passing through point $O$ separated by perpendicular distance $d$ is given by the **parallel-axis theorem**:

$$I_O = I_G + m\,d^2.$$

Because $m\,d^2 \ge 0$, the centroidal axis through $G$ strictly minimizes $I$ among all parallel axes. A frequent error is applying $I_B = I_A + m d_{AB}^2$ between two non-centroidal axes $A$ and $B$: you must always shift back to the center of mass $G$ first ($I_G = I_A - m d_{AG}^2$) before shifting to $B$ ($I_B = I_G + m d_{GB}^2$).

For thin flat plates (laminae) lying in the $x$-$y$ plane with thickness $t \ll L$, $r_z^2 = x^2 + y^2$, yielding the **perpendicular-axis theorem** for out-of-plane $I_z = I_x + I_y$.

## 3. Composite Bodies and Signed Cutouts

For an assembly built from $N$ simple subcomponents—or a plate containing holes/cutouts—total inertia about a shared axis $O$ is obtained by signed superposition:

$$I_O = \sum_{i=1}^N \pm\left(I_{G,i} + m_i d_i^2\right),$$

where cutouts subtract both their centroidal inertia and their parallel-axis offset term using the removed mass $m_{\text{hole}} = \rho t A_{\text{hole}}$. To find the composite centroidal moment $I_G$ about the assembly's own center of mass, first locate $\bar{y} = (\sum \pm m_i y_i)/(\sum \pm m_i)$ and then shift each part relative to $\bar{y}$.

## 4. Worked Example: Disk with Off-Center Cutout

Consider a uniform circular steel plate of outer radius $R_o = 0.50\text{ m}$ whose unperforated mass is $M_0 = 12.0\text{ kg}$, containing a circular cutout of radius $r_h = 0.15\text{ m}$ centered at $d = 0.25\text{ m}$ from the plate center $O$:
1. **Removed mass:** $m_h = M_0\left(\frac{r_h}{R_o}\right)^2 = 12.0\left(\frac{0.15}{0.50}\right)^2 = 12.0(0.090) = 1.080\text{ kg}$, leaving net mass $m_{\text{net}} = 10.92\text{ kg}$.
2. **Net inertia about plate center $O$:**
   $$I_O = \frac{1}{2}M_0 R_o^2 - \left(\frac{1}{2}m_h r_h^2 + m_h d^2\right) = 1.500 - \left(0.01215 + 0.06750\right) = 1.42035\text{ kg}\cdot\text{m}^2.$$
3. **Radius of gyration about $O$:** $k_O = \sqrt{1.42035 / 10.92} = 0.3606\text{ m}$.

## 5. Model Assumptions and Scope Boundaries

Analytical inertia tables assume homogeneous mass density, sharp geometric boundaries, and exact axis alignment. Finite-element voxel/tetrahedral inertia integration for complex CAD solids and non-rigid elastic bodies are outside this unit's scope.
