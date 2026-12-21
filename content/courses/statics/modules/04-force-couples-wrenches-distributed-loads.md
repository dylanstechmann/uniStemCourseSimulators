# Force-Couple Systems, Wrench Reduction, and Equivalent Distributed Loads

**Course:** Engineering Statics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Couples as Free Vectors and Equivalent Force-Couple Systems

Two parallel forces of equal magnitude $F$, opposite sense, and perpendicular separation $d$ form a **couple**. Their vector force sum vanishes identically ($\mathbf{F} + (-\mathbf{F}) = \mathbf{0}$), yet they exert a pure rotational moment $\mathbf{C} = (\mathbf{r}_1 - \mathbf{r}_2) \times \mathbf{F}$ of magnitude $F\,d$ perpendicular to their shared plane. Because a pure couple creates identical turning tendency about every point in space, it acts as a **free vector** in rigid-body statics.

Any arbitrary 3D collection of external point forces $\{\mathbf{F}_i\}$ applied at $\{\mathbf{r}_i\}$ and pure external couples $\{\mathbf{C}_j\}$ can be reduced at an arbitrary reference point $O$ to an equivalent **force-couple system** $(\mathbf{R}, \mathbf{M}_O)$:

$$\mathbf{R} = \sum_{i} \mathbf{F}_i, \qquad \mathbf{M}_O = \sum_{i} (\mathbf{r}_i \times \mathbf{F}_i) + \sum_{j} \mathbf{C}_j.$$

Two external loading systems are **statically equivalent** for rigid-body equilibrium if and only if they yield identical $\mathbf{R}$ and identical $\mathbf{M}_O$ at a common point $O$ (which guarantees identical resultant moments about every other point $Q \in \mathbb{R}^3$).

## 2. Equivalent Resultants of Distributed Loads

Continuous surface pressures, gravity self-weights, or snow/wind line loads along a beam of span $L$ are modeled by a load intensity function $w(x)$ ($\text{kN/m}$). Summing infinitesimal slice forces and moments produces an externally equivalent point resultant $R$ acting at the centroid $\bar{x}$ of the load-intensity area:

$$R = \int_0^L w(x)\,dx, \qquad \bar{x} = \frac{1}{R}\int_0^L x\,w(x)\,dx.$$

A trapezoidal load varying linearly from $w_1$ at $x = 0$ to $w_2$ at $x = L$ decomposes cleanly into a uniform rectangle ($R_1 = w_1 L$ at $L/2$) plus a right triangle ($R_2 = \frac{1}{2}(w_2 - w_1)L$ at $2L/3$ from the shallow end). A symmetric parabolic arch load $w(x) = 4 w_0 (x/L)(1 - x/L)$ yields $R = \frac{2}{3} w_0 L$ centered at $\bar{x} = L/2$.

## 3. First-Principles Derivation: Free-Vector Couple Invariance, Poinsot's Wrench Reduction, and Distributed-Load Integrals

### 3.1 Proof of Free-Vector Couple Invariance and Moment Transfer Law

Let a force $\mathbf{F}$ act at position $\mathbf{r}_1$ and its opposite $-\mathbf{F}$ act at $\mathbf{r}_2$ relative to a fixed origin. Evaluate the net moment of this pair about an arbitrary reference point $P$ located at $\mathbf{r}_P$:

$$\mathbf{M}_P = (\mathbf{r}_1 - \mathbf{r}_P) \times \mathbf{F} + (\mathbf{r}_2 - \mathbf{r}_P) \times (-\mathbf{F}) = (\mathbf{r}_1 - \mathbf{r}_P - \mathbf{r}_2 + \mathbf{r}_P) \times \mathbf{F} = (\mathbf{r}_1 - \mathbf{r}_2) \times \mathbf{F} = \mathbf{r}_{21} \times \mathbf{F}.$$

The reference vector $\mathbf{r}_P$ cancels identically, proving that the couple vector $\mathbf{C} = \mathbf{r}_{21} \times \mathbf{F}$ is independent of reference point—a true free vector. Now evaluate the moment of a general system $(\mathbf{R}, \mathbf{M}_O)$ about a shifted point $Q$ located by $\mathbf{r}_Q = \mathbf{r}_{OQ}$ from $O$. Since $\mathbf{r}_{QP_i} = \mathbf{r}_{OP_i} - \mathbf{r}_Q$,

$$\mathbf{M}_Q = \sum_{i} (\mathbf{r}_{OP_i} - \mathbf{r}_Q) \times \mathbf{F}_i + \sum_{j} \mathbf{C}_j = \mathbf{M}_O - \mathbf{r}_Q \times \mathbf{R} = \mathbf{M}_O + \mathbf{r}_{QO} \times \mathbf{R}.$$

Taking the inner product of both sides with $\mathbf{R}$ reveals a fundamental scalar invariant of any 3D force system:

$$\mathbf{R} \cdot \mathbf{M}_Q = \mathbf{R} \cdot \mathbf{M}_O - \mathbf{R} \cdot (\mathbf{r}_Q \times \mathbf{R}) = \mathbf{R} \cdot \mathbf{M}_O \equiv I_2,$$

because $\mathbf{r}_Q \times \mathbf{R}$ is perpendicular to $\mathbf{R}$. Hence the projection of the moment onto the resultant force direction cannot be changed by shifting the reference point anywhere in $\mathbb{R}^3$.

### 3.2 Poinsot's Central-Axis Wrench Reduction Proof

Given a general 3D system with $\mathbf{R} \neq \mathbf{0}$, decompose $\mathbf{M}_O = \mathbf{M}_{\parallel} + \mathbf{M}_{\perp}$ relative to $\mathbf{R}$, where

$$\mathbf{M}_{\parallel} = \left(\frac{\mathbf{R} \cdot \mathbf{M}_O}{|\mathbf{R}|^2}\right)\mathbf{R} = p\,\mathbf{R}, \qquad p \equiv \frac{\mathbf{R} \cdot \mathbf{M}_O}{|\mathbf{R}|^2}, \qquad \mathbf{M}_{\perp} = \mathbf{M}_O - p\,\mathbf{R}.$$

The scalar $p$ (dimensions of length, meters) is the **wrench pitch**. By **Poinsot's theorem**, there exists a unique line in space—the **central axis**—along which the transverse couple vanishes completely ($\mathbf{M}_Q = \mathbf{M}_{\parallel} = p\,\mathbf{R}$), minimizing $|\mathbf{M}_Q|$ globally because $|\mathbf{M}_Q|^2 = |\mathbf{M}_{\parallel}|^2 + |\mathbf{M}_{Q\perp}|^2 \ge |\mathbf{M}_{\parallel}|^2$.

To locate the central axis, enforce $\mathbf{M}_Q = \mathbf{M}_O - \mathbf{r}_Q \times \mathbf{R} = p\,\mathbf{R}$, i.e.,

$$\mathbf{r}_Q \times \mathbf{R} = \mathbf{M}_O - p\,\mathbf{R} = \mathbf{M}_{\perp}.$$

Take the cross product on the left with $\mathbf{R}$ and apply the vector triple product $\mathbf{R} \times (\mathbf{r}_Q \times \mathbf{R}) = |\mathbf{R}|^2 \mathbf{r}_Q - (\mathbf{R}\cdot\mathbf{r}_Q)\mathbf{R}$:

$$|\mathbf{R}|^2 \mathbf{r}_Q - (\mathbf{R}\cdot\mathbf{r}_Q)\mathbf{R} = \mathbf{R} \times \mathbf{M}_O - p\,(\mathbf{R} \times \mathbf{R}) = \mathbf{R} \times \mathbf{M}_O.$$

Solving for $\mathbf{r}_Q$ gives the exact parametric equation of Poinsot's central axis:

$$\mathbf{r}_Q(\lambda) = \mathbf{r}_c + \lambda\,\mathbf{R}, \qquad \mathbf{r}_c = \frac{\mathbf{R} \times \mathbf{M}_O}{|\mathbf{R}|^2}, \qquad \lambda \in \mathbb{R}.$$

Because $\mathbf{r}_c \cdot \mathbf{R} = 0$, the vector $\mathbf{r}_c$ is the shortest perpendicular offset from origin $O$ to the central axis, with perpendicular distance

$$d_c = |\mathbf{r}_c| = \frac{|\mathbf{R} \times \mathbf{M}_O|}{|\mathbf{R}|^2} = \frac{|\mathbf{M}_{\perp}|}{|\mathbf{R}|}.$$

Three canonical reduction cases follow cleanly: (1) $p = 0, \mathbf{R} \neq \mathbf{0}$ (always true for coplanar or parallel force systems) reduces to a **single resultant force** along the central axis with zero couple; (2) $p \neq 0, \mathbf{R} \neq \mathbf{0}$ reduces to a **screw wrench** $(\mathbf{R}, p\mathbf{R})$ (positive $p$ right-handed, negative $p$ left-handed); (3) $\mathbf{R} = \mathbf{0}, \mathbf{M}_O \neq \mathbf{0}$ reduces to a **pure free couple**.

### 3.3 Integral Equivalence of Distributed Loads $w(x)$

Consider a continuous downward load intensity $w(x) \ge 0$ along $[0, L]$. Each infinitesimal slice $[x, x + dx]$ contributes downward force $dR = w(x)\,dx$ and clockwise moment about $x = 0$ equal to $dM_O = x\,w(x)\,dx$. Requiring a single downward point force $R$ placed at $\bar{x}$ to match both total vertical force and total moment about $x = 0$ gives

$$R = \int_0^L w(x)\,dx, \qquad \bar{x}\,R = \int_0^L x\,w(x)\,dx \implies \bar{x} = \frac{\int_0^L x\,w(x)\,dx}{\int_0^L w(x)\,dx}.$$

Evaluating these integrals in closed form for canonical engineering load shapes:
- **Power-law spandrel** $w(x) = w_0\,(x/L)^n$ ($n \ge 0$):
  $$R = w_0 \int_0^L \left(\frac{x}{L}\right)^n dx = \frac{w_0 L}{n+1}, \qquad \bar{x} = \frac{n+1}{w_0 L}\int_0^L w_0 \frac{x^{n+1}}{L^n}\,dx = \frac{n+1}{n+2}\,L.$$
  Setting $n = 0$ recovers a uniform load ($R = w_0 L, \bar{x} = L/2$); $n = 1$ gives a triangle ($R = \frac{1}{2}w_0 L, \bar{x} = \frac{2}{3}L$); $n = 2$ gives a quadratic spandrel ($R = \frac{1}{3}w_0 L, \bar{x} = \frac{3}{4}L$).
- **Half-sine arch load** $w(x) = w_0 \sin(\pi x / L)$:
  $$R = w_0 \left[-\frac{L}{\pi}\cos\!\left(\frac{\pi x}{L}\right)\right]_0^L = \frac{2}{\pi}w_0 L \approx 0.6366\,w_0 L, \qquad \bar{x} = \frac{L}{2}\ (\text{by symmetry}).$$

## 4. Quantitative Scaling and Regime Comparison

| Loading Profile or 3D System | Analytical Form | Resultant Ratio $R / (w_{\max} L)$ or Pitch $p$ | Line of Action $\bar{x}/L$ or Offset $d_c$ | Equivalent Reduction Class |
| --- | --- | --- | --- | --- |
| Uniform load ($n = 0$) | $w(x) = w_0$ | $1.000$ | $0.500$ | Single force ($p = 0$) |
| Right-triangular load ($n = 1$) | $w(x) = w_0(x/L)$ | $0.500$ | $0.667$ | Single force ($p = 0$) |
| Quadratic spandrel ($n = 2$) | $w(x) = w_0(x/L)^2$ | $0.333$ | $0.750$ | Single force ($p = 0$) |
| Symmetric parabolic arch | $w(x) = 4w_0(x/L)(1 - x/L)$ | $0.667$ | $0.500$ | Single force ($p = 0$) |
| Half-sine arch | $w(x) = w_0\sin(\pi x/L)$ | $0.637$ | $0.500$ | Single force ($p = 0$) |
| General 3D screw wrench | $\mathbf{R}\cdot\mathbf{M}_O \neq 0$ | $p = (\mathbf{R}\cdot\mathbf{M}_O)/|\mathbf{R}|^2$ | $d_c = |\mathbf{R}\times\mathbf{M}_O|/|\mathbf{R}|^2$ | Irreducible wrench $(\mathbf{R}, p\mathbf{R})$ |
| Pure 3D couple | $\mathbf{R} = \mathbf{0}, \mathbf{M}_O \neq \mathbf{0}$ | $p \to \infty$ | Undefined (free vector) | Free couple $\mathbf{M}_O$ |

## 5. Worked Example: Trapezoidal Load and 3D Wrench Pitch

Consider a $6.00\text{ m}$ beam carrying a trapezoidal load rising linearly from $w(0) = 4.00\text{ kN/m}$ to $w(6) = 10.0\text{ kN/m}$:

1. **Composite decomposition:** Split into a rectangle $R_{\text{rect}} = 4.00(6.00) = 24.0\text{ kN}$ acting at $3.00\text{ m}$ and a triangle $R_{\text{tri}} = \frac{1}{2}(6.00)(6.00) = 18.0\text{ kN}$ acting at $\frac{2}{3}(6.00) = 4.00\text{ m}$.
2. **Resultant and centroid:** $R = 24.0 + 18.0 = 42.0\text{ kN}$, located at $\bar{x} = \frac{24.0(3.00) + 18.0(4.00)}{42.0} = \frac{144.0}{42.0} = 3.429\text{ m}$.
3. **Companion 3D wrench and central axis:** For $\mathbf{R} = (400\,\hat{\mathbf{i}} + 300\,\hat{\mathbf{k}})\text{ N}$ and $\mathbf{M}_O = (200\,\hat{\mathbf{i}} + 100\,\hat{\mathbf{j}} + 150\,\hat{\mathbf{k}})\text{ N}\cdot\text{m}$, we compute $|\mathbf{R}|^2 = 250{,}000\text{ N}^2$ and $\mathbf{R}\cdot\mathbf{M}_O = 80{,}000 + 45{,}000 = 125{,}000\text{ N}^2\cdot\text{m}$, yielding wrench pitch $p = 0.500\text{ m}$ and coaxial couple $\mathbf{M}_{\parallel} = (200\,\hat{\mathbf{i}} + 150\,\hat{\mathbf{k}})\text{ N}\cdot\text{m}$. The perpendicular offset to Poinsot's central axis is $\mathbf{r}_c = (\mathbf{R}\times\mathbf{M}_O)/|\mathbf{R}|^2 = (-30{,}000\,\hat{\mathbf{i}} + 0\,\hat{\mathbf{j}} + 40{,}000\,\hat{\mathbf{k}})/250{,}000 = (-0.120\,\hat{\mathbf{i}} + 0.160\,\hat{\mathbf{k}})\text{ m}$, at distance $d_c = 0.200\text{ m}$ from $O$.

## 6. Model Breakdown, Physical Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Physical Confounders

- **External vs. internal equivalence trap:** Replacing a distributed load $w(x)$ by a point resultant $R$ at $\bar{x}$ preserves *only* external rigid-body support reactions. Inside the loaded span, the concentrated replacement distorts internal shear $V(x)$ and exaggerates peak bending moment (for a uniform load on a simply supported span, concentrating $wL$ at midspan doubles $M_{\max}$ from $wL^2/8$ to $wL^2/4$).
- **Follower-load rotation:** Hydrostatic and aerodynamic pressure loads remain perpendicular to the *deformed* surface rather than maintaining fixed global direction, coupling geometry to force vectors beyond rigid statics.
- **Discrete support pads and localized contact:** Converting 2D surface tractions $\mathbf{t}(x, y)$ into a 1D line intensity $w(x)$ ignores transverse twisting moments whenever the transverse centroid of pressure shifts off the beam's shear center.
- **Rigid-body couple localization:** Two equivalent couples ($F_1 d_1 = F_2 d_2$) exert identical external moments on a rigid part, yet produce vastly different local bolt tensions and flange bearing stresses in deformable connections.

### 6.2 Scope Boundaries

All distributed-load integrals and 3D wrench reductions above are synthetic rigid-body teaching models. Internal beam stresses, deflections, and shell surface tractions belong to `mechanics-of-materials`; nothing here constitutes PE structural design, code compliance, or construction approval.
