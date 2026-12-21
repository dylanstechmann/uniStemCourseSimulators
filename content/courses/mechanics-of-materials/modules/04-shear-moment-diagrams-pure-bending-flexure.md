# Shear-Moment Diagrams, Pure Bending Kinematics, and Elastic Flexure Stress

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Differential Load–Shear–Moment Equilibrium

Consider a straight beam aligned along $x$ sustaining a downward distributed transverse load intensity $q(x)$ (force per unit length). Under the standard beam sign convention—positive internal shear $V$ pointing upward on the left cut face and downward on the right cut face, and positive sagging bending moment $M$ compressing upper fibers while stretching lower fibers—static equilibrium of a differential slice $dx$ establishes:

$$\frac{dV}{dx} = -q(x), \qquad \frac{dM}{dx} = V(x).$$

Integrating between stations $x_1$ and $x_2$ across any smooth load zone confirms that $\Delta V$ equals minus the area under $q(x)$, and $\Delta M$ equals the area under $V(x)$. Across a downward concentrated force $P$, $V(x)$ drops discontinuously by $-P$ while $M(x)$ remains continuous with a slope discontinuity. Across a clockwise external point couple $M_0$, $V(x)$ remains continuous while $M(x)$ jumps upward by $+M_0$. Peak bending magnitudes occur where $V(x)$ crosses zero, at concentrated loads or couple discontinuities, or at clamped supports.

## 2. Euler–Bernoulli Kinematics and the Elastic Flexure Formula

In pure bending ($V = 0$, constant $M$), Euler–Bernoulli beam theory idealizes cross sections that are plane and orthogonal to the undeformed axis as remaining strictly plane, unwarped, and perpendicular to the deformed neutral curve. Bending to radius of curvature $\rho = 1/\kappa$ imposes a linear axial strain gradient with vertical coordinate $y$ measured upward from the neutral surface ($y = 0$):

$$\varepsilon_x(y) = -\kappa\,y, \qquad \sigma_x(y) = -E\,\kappa\,y.$$

Zero net axial force places the elastic neutral axis at the area centroid $\bar{y}$, and moment equilibrium relates curvature to the centroidal second moment of area $I = \int_A y^2\,dA$ via $\kappa = M / (EI)$, yielding the elastic flexure formula:

$$\sigma_x(y) = -\frac{M\,y}{I}, \qquad \sigma_{\max} = \frac{|M|\,c}{I} = \frac{|M|}{S},$$

where $c$ is the furthest fiber distance from the neutral axis and $S = I/c$ is the elastic section modulus.

## 3. Composite Section Centroids and the Parallel-Axis Theorem

Flanged and built-up cross sections (T-beams, I-beams, box girders, and channels) are assembled from $n$ elementary shapes of area $A_i$, local centroid height $y_i$, and local centroidal inertia $\bar{I}_i$. The composite centroid height and total neutral-axis second moment are:

$$\bar{y} = \frac{\sum_{i=1}^n A_i y_i}{\sum_{i=1}^n A_i}, \qquad I = \sum_{i=1}^n \left(\bar{I}_i + A_i (y_i - \bar{y})^2\right).$$

Because the parallel-axis contribution $A_i d_i^2$ grows quadratically with distance $d_i = |y_i - \bar{y}|$, separating flanges far from the neutral axis maximizes both flexural stiffness $EI$ and section modulus $S$ per unit structural mass.

## 4. First-Principles Derivation

### A. Euler–Bernoulli Plane-Sections Kinematics and Differential Equilibrium

First verify the differential beam equations on a slice of length $dx$ carrying downward load $q(x)$: vertical equilibrium reads $V - (V + dV) - q(x)\,dx = 0 \implies dV/dx = -q(x)$. Summing moments about the right cut face gives $-M + (M + dM) - V\,dx + q(x)\,dx\,(dx/2) = 0$; dropping the higher-order $O(dx^2)$ term leaves $dM/dx = V(x)$.

Next examine pure bending of a symmetric straight segment of initial length $ds_0 = dx$. By symmetry of uniform moment $M$, every initially planar cross section remains flat and rotates about a transverse neutral axis (where axial strain vanishes) so adjacent section planes intersect at a common center of curvature at radius $\rho$ above the beam, spanning central angle $d\theta = dx / \rho$. A longitudinal fiber located at distance $y$ upward from the neutral surface traces a circular arc of radius $\rho - y$, so its deformed arc length is:

$$ds(y) = (\rho - y)\,d\theta = \left(1 - \frac{y}{\rho}\right)dx.$$

Computing engineering axial strain directly from arc length change proves the linear curvature–strain kinematic law:

$$\varepsilon_x(y) = \frac{ds(y) - dx}{dx} = -\frac{y}{\rho} = -\kappa\,y.$$

Notice that this kinematic law holds for any homogeneous or heterogeneous constitutive law—linear elastic or elastoplastic—as long as plane sections remain plane and transverse shear distortion is negligible.

### B. Neutral-Axis Centroid Proof, Flexure Formula, and Parallel-Axis Proof

In a homogeneous linear-elastic beam ($\sigma_x = E\varepsilon_x = -E\kappa y$), pure bending transmits zero net axial force across the section:

$$N = \int_A \sigma_x(y)\,dA = -E\kappa \int_A y\,dA = 0.$$

Since $E\kappa \neq 0$ under non-zero bending, the first moment of area about the neutral axis must vanish: $\int_A y\,dA = 0$. By definition of the geometric centroid, this proves that the elastic neutral axis coincides strictly with the **centroidal axis** of the cross section.

Integrating internal bending moment about that centroidal neutral axis (remembering that compressive stress $\sigma_x < 0$ at $y > 0$ creates positive sagging moment $+M$ via $-y\,\sigma_x > 0$) gives:

$$M = -\int_A y\,\sigma_x(y)\,dA = E\kappa \int_A y^2\,dA = E I\,\kappa \implies \kappa = \frac{M}{E I}.$$

Substituting $\kappa = M / (EI)$ back into $\sigma_x = -E\kappa y$ recovers $\sigma_x(y) = -My/I$. Moreover, shifting the reference axis by distance $d$ from the centroid ($y = y' + d$, where $\int_A y'\,dA = 0$) expands the area second moment as:

$$I = \int_A (y' + d)^2\,dA = \int_A (y')^2\,dA + 2 d \int_A y'\,dA + d^2 \int_A dA = \bar{I} + A d^2.$$

Because $A d^2 \ge 0$ strictly for $d \neq 0$, this proves Steiner's parallel-axis theorem and shows that the centroidal axis uniquely minimizes $I$ among all parallel axes.

### C. Elastic–Plastic Flexure, Plastic Neutral Axis, and Plastic Hinge Shape Factor ($M_p / M_y$)

When bending moment exceeds the first-yield moment $M_y = \sigma_y S = \sigma_y I / c_{\max}$ in an elastic–perfectly-plastic ductile metal (yield stress $\sigma_y$ equal in tension and compression), outer fibers yield at $\pm \sigma_y$ while an shrinking elastic core remains near the neutral axis. As curvature $\kappa \to \infty$, the elastic core collapses to a line—forming a **plastic hinge** with uniform stress $-\sigma_y$ across the compression area $A_c$ and $+\sigma_y$ across the tension area $A_t$. Enforcing zero net axial force at full plasticity gives:

$$N = \sigma_y A_t - \sigma_y A_c = 0 \implies A_t = A_c = \frac{A}{2}.$$

Thus, the **plastic neutral axis (PNA)** bisects the cross section into two equal areas. For doubly symmetric profiles (rectangles, circles, symmetric I-beams), the PNA coincides with the elastic centroid; for singly symmetric profiles such as T-beams or channels, the PNA shifts substantially away from the elastic centroid toward the flange! Taking moments of the two equal-and-opposite plastic force blocks $F = \sigma_y (A/2)$ acting at their respective half-area centroids ($\bar{y}_c$ above PNA, $\bar{y}_t$ below PNA) defines the **plastic moment** $M_p$ and **plastic section modulus** $Z$:

$$M_p = \sigma_y\,Z, \qquad Z = \frac{A}{2}\left(\bar{y}_c + \bar{y}_t\right), \qquad f \equiv \frac{M_p}{M_y} = \frac{Z}{S}.$$

Evaluating the **shape factor** $f = M_p/M_y$ for a solid rectangle ($b \times h$) gives $S = bh^2/6$, $Z = \frac{bh}{2}\left(\frac{h}{4} + \frac{h}{4}\right) = \frac{bh^2}{4}$, and $f = \frac{3}{2} = 1.50$. For a solid circle of radius $R$, $S = \frac{\pi R^3}{4}$ and $Z = \frac{\pi R^2}{2}\left(\frac{4R}{3\pi} + \frac{4R}{3\pi}\right) = \frac{4 R^3}{3}$, yielding $f = \frac{16}{3\pi} \approx 1.698$. Wide-flange I-beams already concentrate area at the extremes, so their reserve is much leaner ($f \approx 1.10\text{–}1.18$), whereas asymmetric T-beams can reach $f \approx 1.7\text{–}1.9$.

## 5. Quantitative Scaling & Regime Comparison

| Cross-Section Profile | Elastic Modulus $S = I/c$ | Plastic Modulus $Z$ | Shape Factor $f = M_p/M_y$ | Dominant Flexural Trade-Off |
| --- | --- | --- | --- | --- |
| Solid rectangle ($b \times h$) | $\frac{b h^2}{6}$ | $\frac{b h^2}{4}$ | $1.50$ | Simple fabrication; low stiffness-to-weight efficiency |
| Solid circle (diameter $D$) | $\frac{\pi D^3}{32}$ | $\frac{D^3}{6}$ | $\frac{16}{3\pi} \approx 1.70$ | Isotropic bending stiffness; heavy central core |
| Thin-walled circular tube ($r_m \gg t$) | $\pi r_m^2 t$ | $4 r_m^2 t$ | $\frac{4}{\pi} \approx 1.27$ | High stiffness/mass; vulnerable to ovalization (Brazier) buckling |
| Symmetric wide-flange I-beam | $\approx b_f t_f h + \frac{t_w h^2}{6}$ | $\approx b_f t_f h + \frac{t_w h^2}{4}$ | $1.10\text{–}1.18$ | Maximum elastic efficiency; thin flanges risk local buckling |
| Asymmetric T-beam | $I / c_{\text{web}}$ (web tip governs) | $\frac{A}{2}(\bar{y}_c + \bar{y}_t)$ about PNA | $1.70\text{–}1.90$ | Elastic centroid and equal-area PNA diverge sharply |

## 6. Worked Example: Asymmetric Inverted U-Channel Flexure

Consider a synthetic inverted U-channel beam formed from one top horizontal flange ($140\text{ mm} \times 20\text{ mm}$) and two vertical side webs (each $20\text{ mm} \times 100\text{ mm}$ below the flange, total depth $120\text{ mm}$), carrying positive sagging moment $M = +16.0\text{ kN}\cdot\text{m}$:

1. **Centroid height from bottom edge:**
   Webs: $A_w = 2(20 \times 100) = 4000\text{ mm}^2$ at $y_w = 50\text{ mm}$. Flange: $A_f = 140 \times 20 = 2800\text{ mm}^2$ at $y_f = 110\text{ mm}$.
   $$\bar{y} = \frac{4000(50) + 2800(110)}{6800} = \frac{508{,}000}{6800} = 74.706\text{ mm}.$$
2. **Second moment of area about the neutral axis:**
   $$I = 2\left[\frac{20(100)^3}{12} + 2000(50 - 74.706)^2\right] + \left[\frac{140(20)^3}{12} + 2800(110 - 74.706)^2\right] = 9.3490 \times 10^6\text{ mm}^4.$$
3. **Extreme-fiber elastic stresses:** Bottom fiber ($y_{\text{bot}} = -74.706\text{ mm}$, tension): $\sigma_{\text{bot}} = +\frac{16.0 \times 10^6 \times 74.706}{9.3490 \times 10^6} = +127.85\text{ MPa}$. Top fiber ($y_{\text{top}} = 120 - 74.706 = +45.294\text{ mm}$, compression): $\sigma_{\text{top}} = -\frac{16.0 \times 10^6 \times 45.294}{9.3490 \times 10^6} = -77.52\text{ MPa}$. Note also that the equal-area PNA lies higher, at $y_{\text{PNA}} = 3400 / 40 = 85.0\text{ mm}$ above the base ($10.3\text{ mm}$ above the elastic centroid).

## 7. Model Breakdown & Experimental Confounders

1. **Deep-beam shear warping ($L / h < 8$):** In short stocky beams, transverse shear distorts cross sections into S-shaped curves, violating plane-sections kinematics and creating nonlinear normal-stress profiles near supports and point loads.
2. **Curved-beam neutral-axis shift (Winkler–Bach effect):** When initial beam radius of curvature $R$ is comparable to depth $h$ ($R / h < 5$, as in crane hooks or C-clamps), shorter inner fibers experience steeper strain than outer fibers; the neutral axis shifts inward toward the center of curvature and inner-fiber stress climbs dramatically above $-My/I$.
3. **Anticlastic curvature and wide-plate stiffening:** Poisson expansion in the compressed flange and contraction in the tension flange bend a beam transversely into a saddle shape; in very wide plates ($b \gg h$), lateral restraint suppresses anticlastic curvature and boosts effective bending modulus from $E$ to the plate modulus $E / (1 - \nu^2)$.
4. **Local flange buckling and lateral–torsional buckling:** Slender I-beams with unbraced compression flanges buckle laterally or ripple locally well before reaching $M_p$ (or even $M_y$), requiring flange width-to-thickness checks outside elementary flexure.

All cross sections, load diagrams, and plastic moments here are synthetic instructional models and imply no AISC/ACI structural building-code sign-off or PE certification.
