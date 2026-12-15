# Shear-Moment Diagrams, Pure Bending Kinematics, and Elastic Flexure Stress

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Differential Load-Shear-Moment Equilibrium

Consider a straight beam aligned along $x$ carrying downward distributed transverse load $q(x)$ (force per unit length). Isolating a differential slice $dx$ with positive internal shear $V$ (upward on left face, downward on right face) and positive sagging bending moment $M$ (compressing top fibers, stretching bottom fibers) yields the coupled differential equilibrium equations:

$$\frac{dV}{dx} = -q(x), \qquad \frac{dM}{dx} = V(x).$$

Integrating between stations $x_1$ and $x_2$ without point discontinuities shows that $\Delta V$ equals minus the area under $q(x)$, and $\Delta M$ equals the area under $V(x)$. At a downward concentrated force $P$, $V(x)$ jumps downward by $-P$ while $M(x)$ stays continuous with a slope kink. At a clockwise external couple $M_0$, $V(x)$ remains continuous while $M(x)$ jumps upward by $+M_0$. Candidate extreme bending moments occur wherever $V(x)$ crosses zero, at point-load slope kinks, at couple jumps, or at clamped supports.

## 2. Euler-Bernoulli Kinematics and the Elastic Flexure Formula

Under pure bending ($V = 0$, constant $M$), Euler-Bernoulli beam kinematics assumes that cross sections originally plane and perpendicular to the centroidal axis remain plane, unwarped, and normal to the deformed elastic curve. For a beam bent to radius of curvature $\rho = 1/\kappa$, axial strain varies linearly with vertical distance $y$ measured upward from the yet-unknown neutral surface ($y = 0$):

$$\varepsilon_x(y) = -\kappa\,y, \qquad \sigma_x(y) = -E\,\kappa\,y.$$

Enforcing zero net axial force $\int_A \sigma_x\,dA = -E\kappa \int_A y\,dA = 0$ proves that for a homogeneous linear-elastic section, the neutral axis passes strictly through the **area centroid** ($\bar{y}$). Enforcing moment equilibrium $M = -\int_A y\,\sigma_x\,dA = E\kappa \int_A y^2\,dA = E I \kappa$ relates curvature $\kappa = M/(EI)$ to the area second moment $I = \int_A y^2\,dA$ and produces the elastic flexure formula:

$$\sigma_x(y) = -\frac{M\,y}{I}, \qquad \sigma_{\max} = \frac{|M|\,c}{I} = \frac{|M|}{S},$$

where $c$ is the extreme fiber distance from the centroidal neutral axis and $S = I/c$ is the elastic section modulus.

## 3. Composite Section Centroids and the Parallel-Axis Theorem

Built-up sections (T-beams, I-beams, channels) are decomposed into $n$ simple rectangles or circles of area $A_i$, local centroidal height $y_i$, and local centroidal second moment $\bar{I}_i$. The composite centroid and total second moment about the neutral axis are:

$$\bar{y} = \frac{\sum_{i=1}^n A_i y_i}{\sum_{i=1}^n A_i}, \qquad I = \sum_{i=1}^n \left(\bar{I}_i + A_i (y_i - \bar{y})^2\right).$$

Notice that the Steiner parallel-axis term $A_i d_i^2$ grows quadratically with flange separation $d_i = |y_i - \bar{y}|$, explaining why wide-flange I-beams concentrate area far from the neutral axis to maximize flexural stiffness and strength per unit mass.

## 4. Worked Example: Asymmetric C-Channel Flexure

Consider a synthetic inverted U-channel beam formed from one top horizontal flange ($140\text{ mm} \times 20\text{ mm}$) and two vertical side webs (each $20\text{ mm} \times 100\text{ mm}$ below the flange, total depth $120\text{ mm}$), carrying positive sagging moment $M = +16.0\text{ kN}\cdot\text{m}$:

1. **Centroid height from bottom edge:**
   Webs: $A_w = 2(20 \times 100) = 4000\text{ mm}^2$ at $y_w = 50\text{ mm}$. Flange: $A_f = 140 \times 20 = 2800\text{ mm}^2$ at $y_f = 110\text{ mm}$.
   $$\bar{y} = \frac{4000(50) + 2800(110)}{6800} = \frac{508{,}000}{6800} = 74.706\text{ mm}.$$
2. **Second moment of area about the neutral axis:**
   $$I = 2\left[\frac{20(100)^3}{12} + 2000(50 - 74.706)^2\right] + \left[\frac{140(20)^3}{12} + 2800(110 - 74.706)^2\right] = 9.3490 \times 10^6\text{ mm}^4.$$
3. **Extreme-fiber stresses:** Bottom fiber ($y_{\text{bot}} = -74.706\text{ mm}$, tension): $\sigma_{\text{bot}} = +\frac{16.0 \times 10^6 \times 74.706}{9.3490 \times 10^6} = +127.85\text{ MPa}$. Top fiber ($y_{\text{top}} = 120 - 74.706 = +45.294\text{ mm}$, compression): $\sigma_{\text{top}} = -\frac{16.0 \times 10^6 \times 45.294}{9.3490 \times 10^6} = -77.52\text{ MPa}$.

## 5. Model Boundaries

Euler-Bernoulli flexure assumes slender beams ($L/h \gtrsim 10$), small deflections, symmetric bending in a principal plane, no flange local buckling, and stresses below the proportional limit. Deep beams and curved hooks require Timoshenko shear or Winkler-Bach curved-beam theory.
