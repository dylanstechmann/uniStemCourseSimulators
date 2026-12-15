# Force-Couple Systems, Wrench Reduction, and Equivalent Distributed Loads

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Couples as Free Vectors and Equivalent Force-Couple Systems

Two parallel forces of equal magnitude $F$, opposite sense, and perpendicular separation $d$ form a **couple**. Their resultant force vanishes ($\mathbf{F} + (-\mathbf{F}) = \mathbf{0}$), yet their net moment $\mathbf{C} = (\mathbf{r}_1 - \mathbf{r}_2) \times \mathbf{F}$ of magnitude $F\,d$ is completely independent of the reference point chosen. Because a pure couple exerts identical turning tendency everywhere, it behaves as a free vector in rigid-body statics.

Any arbitrary collection of external forces and couples can be shifted to a single chosen reference point $O$ as an equivalent **force-couple system** $(\mathbf{R}, \mathbf{M}_O)$:

$$\mathbf{R} = \sum_{i} \mathbf{F}_i, \qquad \mathbf{M}_O = \sum_{i} (\mathbf{r}_i \times \mathbf{F}_i) + \sum_{j} \mathbf{C}_j.$$

Two external loading systems are statically equivalent for rigid-body equilibrium if and only if they share identical $(\mathbf{R}, \mathbf{M}_O)$ at a common point $O$ (which guarantees identical moments about every point in space).

## 2. Reduction to a Single Force or a 3D Wrench

Can the equivalent couple $\mathbf{M}_O$ be eliminated by relocating $\mathbf{R}$ to a shifted line of action $\mathbf{r}_{\text{eq}}$? Shifting $\mathbf{R}$ adds $-\mathbf{r}_{\text{eq}} \times \mathbf{R}$ to the moment, which can cancel only the component $\mathbf{M}_{\perp}$ perpendicular to $\mathbf{R}$. Decomposing $\mathbf{M}_O = \mathbf{M}_{\parallel} + \mathbf{M}_{\perp}$ leaves an unremovable parallel couple:

$$\mathbf{M}_{\parallel} = \left(\frac{\mathbf{R} \cdot \mathbf{M}_O}{|\mathbf{R}|^2}\right)\mathbf{R} = p\,\mathbf{R}, \qquad p = \frac{\mathbf{R} \cdot \mathbf{M}_O}{|\mathbf{R}|^2},$$

where $p$ (in meters) is the **wrench pitch**. When $\mathbf{R} \cdot \mathbf{M}_O = 0$ (always true for coplanar or parallel force systems with $\mathbf{R} \neq \mathbf{0}$), $p = 0$ and the entire system collapses to a single resultant force $\mathbf{R}$ without a couple. When $\mathbf{R} \cdot \mathbf{M}_O \neq 0$, the simplest rigid-body representation is a screw-like **wrench** combining $\mathbf{R}$ and coaxial couple $\mathbf{M}_{\parallel}$.

## 3. Equivalent Resultants of Distributed Loads

Continuous surface pressures or gravity loads along a beam of length $L$ are modeled by a load intensity $w(x)$ ($\text{kN/m}$). Integrating across the span yields the resultant magnitude and centroidal line of action:

$$R = \int_0^L w(x)\,dx, \qquad \bar{x} = \frac{1}{R}\int_0^L x\,w(x)\,dx.$$

A trapezoidal load varying linearly from $w_1$ at $x = 0$ to $w_2$ at $x = L$ splits cleanly into a uniform rectangle ($R_1 = w_1 L$ at $L/2$) and a right triangle ($R_2 = \frac{1}{2}(w_2 - w_1)L$ at $2L/3$ from the shallow end). A symmetric parabolic load $w(x) = w_0 \cdot (4x/L)(1 - x/L)$ yields $R = \frac{2}{3} w_0 L$ centered at $L/2$.

## 4. Worked Example: Trapezoidal Load and 3D Wrench Pitch

Consider a $6.00\text{ m}$ beam carrying a trapezoidal load rising from $w(0) = 4.00\text{ kN/m}$ to $w(6) = 10.0\text{ kN/m}$:
1. **Composite decomposition:** $R_{\text{rect}} = 4.00(6.00) = 24.0\text{ kN}$ acting at $3.00\text{ m}$; $R_{\text{tri}} = \frac{1}{2}(6.00)(6.00) = 18.0\text{ kN}$ acting at $\frac{2}{3}(6.00) = 4.00\text{ m}$.
2. **Resultant and centroid:** $R = 24.0 + 18.0 = 42.0\text{ kN}$, located at $\bar{x} = \frac{24.0(3.00) + 18.0(4.00)}{42.0} = \frac{144.0}{42.0} = 3.429\text{ m}$.
3. **Companion 3D wrench:** For $\mathbf{R} = (400\,\hat{\mathbf{i}} + 300\,\hat{\mathbf{k}})\text{ N}$ and $\mathbf{M}_O = (200\,\hat{\mathbf{i}} + 100\,\hat{\mathbf{j}} + 150\,\hat{\mathbf{k}})\text{ N}\cdot\text{m}$, $|\mathbf{R}|^2 = 250{,}000\text{ N}^2$ and $\mathbf{R}\cdot\mathbf{M}_O = 80{,}000 + 45{,}000 = 125{,}000\text{ N}^2\cdot\text{m}$, yielding wrench pitch $p = 0.500\text{ m}$.

## 5. Model Assumptions and Scope Boundaries

Replacing a distributed load by a point resultant $R$ at $\bar{x}$ preserves external support reactions only; internal shear and bending-moment distributions along the loaded span require keeping the original distributed intensity $w(x)$. All figures are synthetic educational models without PE structural certification.
