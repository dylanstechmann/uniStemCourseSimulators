# Area Moments of Inertia, Parallel-Axis Theorem, and Virtual Work Stability

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Second Moments of Area and the Parallel-Axis Theorem

Bending resistance and column buckling stiffness depend on how cross-sectional area $A$ is distributed away from a reference axis. The rectangular **area moments of inertia** (second moments) and **polar moment of inertia** about origin $O$ are defined as:

$$I_x = \int_A y^2\,dA, \qquad I_y = \int_A x^2\,dA, \qquad J_O = \int_A (x^2 + y^2)\,dA = I_x + I_y.$$

For a rectangle of width $b$ and height $h$ centered at its own centroid, $\bar{I}_x = \frac{1}{12}b h^3$ and $\bar{I}_y = \frac{1}{12}h b^3$. To transfer a centroidal second moment $\bar{I}_x$ to any parallel axis displaced by perpendicular distance $d_y$, apply the **parallel-axis theorem**:

$$I_x = \bar{I}_x + A\,d_y^2.$$

Because $A\,d_y^2 \ge 0$, the centroidal axis always yields the **minimum** moment of inertia among all parallel axes. Never transfer directly between two non-centroidal axes with $I_2 = I_1 + A d^2$: always shift back to the centroidal axis first. The **radius of gyration** $r_x = \sqrt{I_x / A}$ expresses the equivalent distance at which the entire area could be concentrated to give the same $I_x$.

## 2. Product of Inertia and Symmetry

The **product of inertia** $I_{xy} = \int_A x y\,dA$ measures cross-sectional asymmetry and can be positive, negative, or zero. Whenever at least one coordinate axis ($x$ or $y$) is an axis of geometric symmetry, symmetric $(+x, y)$ and $(-x, y)$ strips cancel pairwise, forcing $I_{xy} = 0$ and identifying those axes as **principal axes** of inertia.

## 3. Principle of Virtual Work and Potential-Energy Stability

For articulated mechanisms with one degree of freedom $q$, the **principle of virtual work** eliminates all workless ideal constraint forces (frictionless hinge reactions, inextensible links, and smooth normal forces perpendicular to virtual motion):

$$\delta U = \sum \mathbf{F}_i \cdot \delta\mathbf{r}_i + \sum \mathbf{M}_j \cdot \delta\boldsymbol{\theta}_j = 0.$$

When all active forces (gravity and elastic springs) derive from a scalar potential energy $V(q)$, static equilibrium occurs at stationary points $\frac{dV}{dq} = 0$, and local **stability** requires positive curvature:

$$\frac{d^2 V}{dq^2} > 0 \quad (\text{stable}), \qquad \frac{d^2 V}{dq^2} < 0 \quad (\text{unstable}).$$

## 4. Worked Example: Parallel-Axis Transfer and Upright Bar Stability

First, consider a solid rectangular beam ($b = 4.00\text{ cm}$, $h = 12.0\text{ cm}$, $A = 48.0\text{ cm}^2$):
- **Centroidal moment and radius of gyration:** $\bar{I}_x = \frac{4.00(12.0)^3}{12} = 576.0\text{ cm}^4$, and $r_x = \sqrt{576.0 / 48.0} = 3.464\text{ cm}$.
- **Bottom-edge parallel shift ($d_y = 6.00\text{ cm}$):** $I_{\text{bottom}} = 576.0 + 48.0(6.00)^2 = 2304\text{ cm}^4 = \frac{1}{3}b h^3$.

Second, consider a $30.0\text{ N}$, $1.00\text{ m}$ uniform bar hinged vertically upright ($\theta = 0$) at base $O$ and restrained by a horizontal spring ($k$) at height $h = 0.75\text{ m}$ (unstretched at $\theta = 0$). Its potential energy is $V(\theta) = \frac{1}{2}k(h\sin\theta)^2 + W(L/2)\cos\theta$. Differentiating twice at $\theta = 0$ gives $V''(0) = k h^2 - W(L/2) > 0$, requiring minimum stabilizing stiffness $k_{\text{crit}} = \frac{W L}{2 h^2} = \frac{30.0(1.00)}{2(0.75)^2} = 26.67\text{ N/m}$.

## 5. Model Assumptions and Scope Boundaries

Area moments of inertia here are geometric cross-section integrals; flexural stress ($\sigma = My/I$), shear flow, and Euler buckling loads belong to `mechanics-of-materials`. All examples are synthetic educational models without PE structural certification.
