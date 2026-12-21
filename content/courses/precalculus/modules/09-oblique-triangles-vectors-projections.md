# Oblique Triangles (Laws of Sines and Cosines), 2D Vectors, Dot Products, and Orthogonal Projections

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. First-Principles Derivations: Laws of Sines and Cosines, SSA Ambiguity, and Heron's Area

Consider an oblique planar triangle with side lengths $a, b, c > 0$ opposite interior angles $A, B, C \in (0, \pi)$ ($A + B + C = \pi$).

### 1.1 Law of Sines and Circumradius Identity

Drop an altitude of length $h_c$ from vertex $C$ perpendicular to the line containing side $c$. Whether $A$ and $B$ are acute or one is obtuse (since $\sin(\pi - \theta) = \sin\theta$), right-triangle trigonometry expresses the same altitude in two ways: $h_c = b\sin A = a\sin B$. Repeating from vertex $A$ yields the **Law of Sines**:

$$\frac{a}{\sin A} = \frac{b}{\sin B} = \frac{c}{\sin C} = 2 R_{\text{circ}},$$

where $R_{\text{circ}}$ is the circumcircle radius (verified by drawing the diameter from $B$ through the circumcenter to $B'$, forming a right triangle with angle $A$ subtending chord $a = 2 R_{\text{circ}}\sin A$). Likewise, triangle area equals $K = \frac{1}{2} c h_c = \frac{1}{2} ab\sin C = \frac{1}{2} bc\sin A = \frac{1}{2} ca\sin B$.

In the **side-side-angle (SSA)** configuration with acute angle $A$ and sides $a, b$ specified, the altitude from $C$ onto the horizontal ray from $A$ is $h = b\sin A$:
- If $a < b\sin A$, side $a$ is too short to reach the opposite ray (**0 triangles**).
- If $a = b\sin A$, side $a$ meets the ray orthogonally (**1 right triangle**, $B = \pi/2$).
- If $b\sin A < a < b$, an arc of radius $a$ centered at $C$ cuts the ray at two distinct points on the same side of $A$ (**2 distinct triangles**: acute $B_1 = \arcsin\!\left(\frac{b\sin A}{a}\right)$ and obtuse $B_2 = \pi - B_1$, the **ambiguous case**).
- If $a \ge b$, only the single intersection ahead of $A$ yields a valid triangle (**1 triangle**).

### 1.2 Coordinate Proof of the Law of Cosines

Place vertex $C$ at the origin $(0, 0)$, side $a$ along the positive $x$-axis to $B = (a, 0)$, and side $b$ at angle $C$ to $A = (b\cos C, b\sin C)$. The squared Euclidean distance between $A$ and $B$ equals $c^2$:

$$c^2 = (b\cos C - a)^2 + (b\sin C - 0)^2 = b^2(\cos^2 C + \sin^2 C) + a^2 - 2ab\cos C = a^2 + b^2 - 2ab\cos C.$$

Unlike the Law of Sines, solving for $\cos C = \frac{a^2 + b^2 - c^2}{2ab}$ suffers **zero quadrant ambiguity** because $\arccos$ maps $[-1, 1]$ bijectively onto $(0, \pi)$: $\cos C > 0$ identifies an acute angle, $\cos C = 0$ a right angle, and $\cos C < 0$ an obtuse angle.

### 1.3 Algebraic Derivation of Heron's Area Formula

Starting from $K = \frac{1}{2} ab\sin C$ ($C \in (0, \pi)$, so $\sin C > 0$) and squaring both sides replaces $\sin^2 C$ with $1 - \cos^2 C = (1 - \cos C)(1 + \cos C)$. Substituting $\cos C = \frac{a^2 + b^2 - c^2}{2ab}$ gives

$$16 K^2 = 4 a^2 b^2 (1 - \cos C)(1 + \cos C) = (2ab - a^2 - b^2 + c^2)(2ab + a^2 + b^2 - c^2) = \bigl[c^2 - (a - b)^2\bigr]\bigl[(a + b)^2 - c^2\bigr].$$

Factoring both differences of squares yields four linear factors:

$$16 K^2 = (c - a + b)(c + a - b)(a + b - c)(a + b + c).$$

Introducing the semiperimeter $s = \frac{a + b + c}{2}$ (so $a + b + c = 2s$, $b + c - a = 2(s - a)$, $a + c - b = 2(s - b)$, and $a + b - c = 2(s - c)$) cancels the factor of $16$ identically, proving **Heron's formula**:

$$K = \sqrt{s(s - a)(s - b)(s - c)}.$$

## 2. First-Principles Derivations: 2D Vectors, Dot Products, Cauchy–Schwarz, and Orthogonal Projections

A 2D Euclidean vector $\mathbf{u} = \langle u_x, u_y \rangle$ carries magnitude $\|\mathbf{u}\| = \sqrt{u_x^2 + u_y^2}$ and direction angle $\theta$ satisfying $u_x = \|\mathbf{u}\|\cos\theta$ and $u_y = \|\mathbf{u}\|\sin\theta$. Dividing any nonzero vector by its norm creates the unit vector $\hat{\mathbf{u}} = \mathbf{u}/\|\mathbf{u}\|$.

### 2.1 Equivalence of Algebraic and Geometric Dot Products

Define the algebraic dot product of $\mathbf{u} = \langle u_x, u_y \rangle$ and $\mathbf{v} = \langle v_x, v_y \rangle$ by $\mathbf{u}\cdot\mathbf{v} = u_x v_x + u_y v_y$. Form the triangle with sides $\mathbf{u}$, $\mathbf{v}$, and $\mathbf{u} - \mathbf{v}$ separated by interior angle $\theta \in [0, \pi]$. Applying the Law of Cosines to $\|\mathbf{u} - \mathbf{v}\|^2$ gives

$$\|\mathbf{u} - \mathbf{v}\|^2 = \|\mathbf{u}\|^2 + \|\mathbf{v}\|^2 - 2\|\mathbf{u}\|\,\|\mathbf{v}\|\cos\theta.$$

Expanding the left side in components gives $(u_x - v_x)^2 + (u_y - v_y)^2 = (u_x^2 + u_y^2) + (v_x^2 + v_y^2) - 2(u_x v_x + u_y v_y)$. Subtracting $\|\mathbf{u}\|^2 + \|\mathbf{v}\|^2$ and dividing by $-2$ proves

$$\mathbf{u}\cdot\mathbf{v} = u_x v_x + u_y v_y = \|\mathbf{u}\|\,\|\mathbf{v}\|\cos\theta.$$

Hence nonzero vectors are orthogonal ($\theta = \pi/2$) if and only if $\mathbf{u}\cdot\mathbf{v} = 0$, and constant mechanical force $\mathbf{F}$ acting over displacement $\mathbf{d}$ performs scalar work $W = \mathbf{F}\cdot\mathbf{d} = \|\mathbf{F}\|\,\|\mathbf{d}\|\cos\theta$.

### 2.2 Proof of Cauchy–Schwarz, Triangle Inequality, and Optimal Orthogonal Projection

**Theorem (Cauchy–Schwarz and Orthogonal Decomposition).** *For all $\mathbf{u}, \mathbf{v} \in \mathbb{R}^2$, $|\mathbf{u}\cdot\mathbf{v}| \le \|\mathbf{u}\|\,\|\mathbf{v}\|$ with equality if and only if $\mathbf{u}$ and $\mathbf{v}$ are collinear. Moreover, for $\mathbf{v} \neq \mathbf{0}$, the unique scalar $t^*$ minimizing $\|\mathbf{u} - t\mathbf{v}\|$ defines the orthogonal projection $\operatorname{proj}_{\mathbf{v}}\mathbf{u} = t^*\mathbf{v}$.*

*Proof.* For $\mathbf{v} = \mathbf{0}$ both sides vanish. For $\mathbf{v} \neq \mathbf{0}$, expand the non-negative quadratic $q(t) = \|\mathbf{u} - t\mathbf{v}\|^2 \ge 0$ in real parameter $t$:

$$q(t) = (\mathbf{u} - t\mathbf{v})\cdot(\mathbf{u} - t\mathbf{v}) = \|\mathbf{v}\|^2\,t^2 - 2(\mathbf{u}\cdot\mathbf{v})\,t + \|\mathbf{u}\|^2 \ge 0.$$

By Module 3, a non-negative parabola with positive leading coefficient $\|\mathbf{v}\|^2 > 0$ has non-positive discriminant $\Delta \le 0$ and attains its global minimum at its vertex $t^*$:

$$\Delta = 4(\mathbf{u}\cdot\mathbf{v})^2 - 4\|\mathbf{v}\|^2\|\mathbf{u}\|^2 \le 0 \implies |\mathbf{u}\cdot\mathbf{v}| \le \|\mathbf{u}\|\,\|\mathbf{v}\|, \qquad t^* = \frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|^2}.$$

Equality holds iff $\Delta = 0$, meaning $q(t^*) = \|\mathbf{u} - t^*\mathbf{v}\|^2 = 0 \iff \mathbf{u} = t^*\mathbf{v}$. Setting $\operatorname{proj}_{\mathbf{v}}\mathbf{u} = t^*\mathbf{v}$ and **orthogonal residual** $\mathbf{u}_\perp = \mathbf{u} - \operatorname{proj}_{\mathbf{v}}\mathbf{u}$ yields the signed **scalar component** and **vector projection**:

$$\operatorname{comp}_{\mathbf{v}}\mathbf{u} = \frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|}, \qquad \operatorname{proj}_{\mathbf{v}}\mathbf{u} = \left(\frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|^2}\right)\mathbf{v} = \bigl(\operatorname{comp}_{\mathbf{v}}\mathbf{u}\bigr)\hat{\mathbf{v}}.$$

Checking $\mathbf{u}_\perp \cdot \mathbf{v} = \mathbf{u}\cdot\mathbf{v} - \frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{v}\|^2}(\mathbf{v}\cdot\mathbf{v}) = 0$ proves orthogonality, which immediately delivers the Pythagorean residual-norm identity and the triangle inequality:

$$\|\mathbf{u}_\perp\|^2 = \|\mathbf{u}\|^2 - \|\operatorname{proj}_{\mathbf{v}}\mathbf{u}\|^2 = \|\mathbf{u}\|^2 - \bigl(\operatorname{comp}_{\mathbf{v}}\mathbf{u}\bigr)^2, \qquad \|\mathbf{u} + \mathbf{v}\|^2 = \|\mathbf{u}\|^2 + 2\mathbf{u}\cdot\mathbf{v} + \|\mathbf{v}\|^2 \le (\|\mathbf{u}\| + \|\mathbf{v}\|)^2.$$

## 3. Quantitative Scaling and Regime Comparison

| Geometric / Vector Configuration | Determining Condition | Solution Count or Sign Behavior | Exact Governing Formula | Scaling Under $\mathbf{v} \mapsto \lambda\mathbf{v}$ ($\lambda > 0$) |
| --- | --- | --- | --- | --- |
| Triangle SSS or SAS | $a + b > c$ (triangle inequality) | Unique triangle (no quadrant ambiguity) | $c^2 = a^2 + b^2 - 2ab\cos C$; Heron $K$ | Lengths scale linearly; area scales quadratically |
| Triangle ASA or AAS | Sum of two angles $< \pi$ | Unique triangle | Third angle $\pi - A - B$; Law of Sines | Scale-invariant shape fixed by angles |
| Triangle SSA (acute $A$) | Compare $a$ to $h = b\sin A$ and $b$ | $0$ ($a < h$), $1$ ($a = h$ or $a \ge b$), $2$ ($h < a < b$) | $\sin B = \frac{b\sin A}{a}$, check $B_2 = \pi - B_1$ | Ambiguity persists across uniform rescaling |
| Acute / parallel vectors | $\mathbf{u}\cdot\mathbf{v} > 0$ ($\theta \in [0, \pi/2)$) | $\operatorname{comp}_{\mathbf{v}}\mathbf{u} > 0$; $W > 0$ | $\cos\theta = \frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{u}\|\|\mathbf{v}\|}$ | $\operatorname{comp}_{\mathbf{v}}\mathbf{u}$ and $\operatorname{proj}_{\mathbf{v}}\mathbf{u}$ are **invariant** to $\lambda > 0$ |
| Orthogonal vectors | $\mathbf{u}\cdot\mathbf{v} = 0$ ($\theta = \pi/2$) | $\operatorname{comp}_{\mathbf{v}}\mathbf{u} = 0$; $\|\mathbf{u}_\perp\| = \|\mathbf{u}\|$ | $\operatorname{proj}_{\mathbf{v}}\mathbf{u} = \mathbf{0}$ | Invariant under all nonzero $\lambda$ |
| Obtuse / antiparallel vectors | $\mathbf{u}\cdot\mathbf{v} < 0$ ($\theta \in (\pi/2, \pi]$) | $\operatorname{comp}_{\mathbf{v}}\mathbf{u} < 0$; $\operatorname{proj}_{\mathbf{v}}\mathbf{u}$ opposes $\mathbf{v}$ | $\operatorname{comp}_{\mathbf{v}}\mathbf{u} = -\|\mathbf{u}\|$ at $\theta = \pi$ | Reversing $\mathbf{v} \mapsto -\mathbf{v}$ flips sign of $\operatorname{comp}$, preserves $\operatorname{proj}$ |

## 4. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Omitting the second obtuse SSA triangle:** Computing $B_1 = \arcsin((b\sin A)/a)$ and stopping misses the valid second triangle $B_2 = \pi - B_1$ whenever $b\sin A < a < b$. Always verify whether $A + (\pi - B_1) < \pi$.
2. **Law of Sines obtuse-angle trap:** In an SSS or SAS problem, finding the *largest* angle first via Law of Sines can return an acute supplement instead of the true obtuse angle. Always resolve the largest angle using the Law of Cosines first, or find smaller angles first because at most one interior angle can exceed $\pi/2$.
3. **Catastrophic cancellation in Heron's formula for needle-thin triangles:** When $c \approx a + b$, the factor $s - c$ loses nearly all digits in floating-point arithmetic. Sorting sides $a \ge b \ge c$ and using Kahan's parenthesized rearrangement $\frac{1}{4}\sqrt{(a+(b+c))(c-(a-b))(c+(a-b))(a+(b-c))}$ preserves full precision.
4. **Confusing $\|\mathbf{v}\|$ and $\|\mathbf{v}\|^2$ in projections:** Dividing $\mathbf{u}\cdot\mathbf{v}$ by $\|\mathbf{v}\|^2$ for $\operatorname{comp}_{\mathbf{v}}\mathbf{u}$ makes the scalar projection scale wrongly with $\|\mathbf{v}\|$; dividing by $\|\mathbf{v}\|$ instead of $\|\mathbf{v}\|^2$ for $\operatorname{proj}_{\mathbf{v}}\mathbf{u}$ inflates the vector projection by factor $\|\mathbf{v}\|$. Check dimensional invariance: scaling $\mathbf{v} \to 2\mathbf{v}$ must leave both $\operatorname{comp}_{\mathbf{v}}\mathbf{u}$ and $\operatorname{proj}_{\mathbf{v}}\mathbf{u}$ completely unchanged!
5. **Floating-point domain overflow in $\arccos$:** When two vectors are nearly parallel, rounding can produce $\frac{\mathbf{u}\cdot\mathbf{v}}{\|\mathbf{u}\|\|\mathbf{v}\|} = 1 + 2\times 10^{-16}$, triggering `NaN` in $\arccos$; clamping the cosine argument strictly to $[-1, 1]$ prevents runtime failure.

## 5. Worked Example: Law of Cosines, Heron Area, and Orthogonal Vector Decomposition

Given triangle sides $a = 10\text{ m}$, $b = 12\text{ m}$ with included angle $C = \frac{\pi}{3}\text{ rad}$, and vectors $\mathbf{u} = \langle 14, -2 \rangle\text{ N}$, $\mathbf{v} = \langle 3, 4 \rangle$:

1. **Law of Cosines:** $c = \sqrt{10^2 + 12^2 - 2(10)(12)\cos(\pi/3)} = \sqrt{100 + 144 - 120} = \sqrt{124} \approx 11.1355\text{ m}$.
2. **Area verification:** $K = \frac{1}{2}ab\sin C = \frac{1}{2}(10)(12)\frac{\sqrt{3}}{2} = 30\sqrt{3} \approx 51.9615\text{ m}^2$. Checking Heron's formula with $s = (22 + \sqrt{124})/2$ yields $\sqrt{s(s - 10)(s - 12)(s - \sqrt{124})} = \sqrt{2700} = 30\sqrt{3}$ identically.
3. **Scalar projection, vector projection, and orthogonal residual:** With $\|\mathbf{v}\| = \sqrt{3^2 + 4^2} = 5$ and $\mathbf{u}\cdot\mathbf{v} = 14(3) + (-2)(4) = 34$, we get $\operatorname{comp}_{\mathbf{v}}\mathbf{u} = \frac{34}{5} = 6.80\text{ N}$ and $\operatorname{proj}_{\mathbf{v}}\mathbf{u} = \frac{34}{25}\langle 3, 4 \rangle = \langle 4.08, 5.44 \rangle\text{ N}$. The orthogonal residual is $\mathbf{u}_\perp = \langle 14 - 4.08, -2 - 5.44 \rangle = \langle 9.92, -7.44 \rangle\text{ N}$, satisfying $\mathbf{u}_\perp \cdot \mathbf{v} = 29.76 - 29.76 = 0$ and $\|\mathbf{u}_\perp\| = \sqrt{200 - 46.24} = \sqrt{153.76} = 12.40\text{ N}$.

## 6. Model Assumptions and Scope Boundaries

Oblique triangle laws assume flat planar Euclidean geometry; triangles on curved spheres require spherical trigonometry where angle sums exceed $\pi$. Two-dimensional dot products and projections generalize to 3D cross products, Gram–Schmidt orthogonalization, and inner-product spaces in `calculus-3` and `linear-algebra`.
