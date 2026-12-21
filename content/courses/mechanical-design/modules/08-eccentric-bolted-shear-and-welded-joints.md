# Eccentric Bolted Shear Groups and Welded Joint Throat Sizing

**Course:** Mechanical Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no welding procedure specification (WPS), AWS/AISC structural code certification, or non-destructive weld inspection authorization.

## 1. Elastic Center-of-Gravity Method for Eccentric Bolted Shear

Structural brackets, gear-housing mounts, and actuator clevises frequently transmit an in-plane shear load $\mathbf{V}$ whose line of action misses the fastener group's centroid by perpendicular eccentricity $e$. Statically replacing $\mathbf{V}$ at the group centroid introduces both a direct translational shear $\mathbf{V}$ and an in-plane twisting couple $M = V\,e$. Under the elastic rigid-plate model for $N$ equal-stiffness fasteners of shear areas $A_i$ at centroid-referenced coordinates $\mathbf{r}_i = (x_i, y_i)$:

$$\mathbf{F}_i' = \frac{A_i}{\sum A_j}\,\mathbf{V}, \qquad F_i'' = \frac{M\,r_i}{\sum_j r_j^2} \;\;(\text{equal bolt areas}),$$

where $r_i = \sqrt{x_i^2 + y_i^2}$ and secondary shear $\mathbf{F}_i''$ acts strictly perpendicular to $\mathbf{r}_i$ in the rotational sense of $M$. Superposing Cartesian components $\mathbf{F}_i = \mathbf{F}_i' + \mathbf{F}_i''$ identifies the highest-loaded critical bolt—always located farthest from the centroid on the side where direct and rotational shears add constructively.

## 2. Treating Fillet Welds as Lines: Throat Plane and Unit Section Properties

An equal-leg fillet weld of leg size $h$ has its minimum cross-sectional thickness along the $45^\circ$ **throat plane**, $t = h\cos 45^\circ \approx 0.707\,h$. Standard elastic weld-group design conservatively treats all primary shear, in-plane torsional shear, and out-of-plane bending normal stress as acting as a resultant vector shear stress on this minimum throat plane. Factoring constant throat thickness $t = 0.707\,h$ out of every geometric integral turns any weld outline into a **unit-width line** of total length $L = \sum l_k$, unit bending second moment $I_u$ ($I = 0.707\,h\,I_u$), and unit polar moment $J_u$ ($J = 0.707\,h\,J_u$):

- **Two parallel vertical welds** of length $d$ spaced horizontally by $b$: $L = 2d$, $I_u = \frac{d^3}{6}$, and $J_u = \frac{d(3b^2 + d^2)}{6}$.
- **All-around rectangular weld** ($b \times d$): $L = 2(b + d)$, $I_u = \frac{d^2(3b + d)}{6}$, and $J_u = \frac{(b + d)^3}{6}$.

Computing resultant force per unit weld length $f$ ($\text{N/mm}$) and dividing by allowable throat shear stress $\tau_{\text{allow}}$ sizes leg $h$ directly:

$$t_{\min} = \frac{f}{\tau_{\text{allow}}}, \qquad h_{\min} = \frac{t_{\min}}{0.707}.$$

## 3. First-Principles Derivation

### A. Kinematic Compatibility and Centroidal Equilibrium of Eccentric Bolt Groups

Consider a rigid gusset plate fastened to a rigid column by $N$ linearly elastic bolts of cross-sectional shear areas $A_i$ and uniform shear stiffness per unit area $k_0$ (so individual shear stiffness is $k_i = k_0 A_i$). Under external in-plane load $\mathbf{V} = (V_x, V_y)$ and moment $M_O$ about an arbitrary origin $O$, the rigid plate undergoes small planar translation $\mathbf{u}_0 = (u_{0x}, u_{0y})$ and small counter-clockwise rotation $\theta$. The displacement of bolt $i$ at position $\mathbf{r}_i = (x_i, y_i)$ from $O$ is strictly kinematic:

$$\mathbf{u}_i = \mathbf{u}_0 + \theta\,(\hat{\mathbf{k}} \times \mathbf{r}_i) = (u_{0x} - \theta\,y_i)\,\hat{\mathbf{i}} + (u_{0y} + \theta\,x_i)\,\hat{\mathbf{j}}.$$

Assuming linear-elastic bolt shear response $\mathbf{F}_i = k_0 A_i\,\mathbf{u}_i$, enforcing global force equilibrium $\sum_{i=1}^{N} \mathbf{F}_i = \mathbf{V}$ gives:

$$\mathbf{V} = k_0\left(\sum_{i=1}^{N} A_i\right)\mathbf{u}_0 + k_0\,\theta\,\hat{\mathbf{k}} \times \left(\sum_{i=1}^{N} A_i\,\mathbf{r}_i\right).$$

To decouple translation $\mathbf{u}_0$ cleanly from rotation $\theta$, we place the coordinate origin $O$ uniquely at the **area-weighted centroid** $(\bar{x}, \bar{y})$ where the first area moment vanishes:

$$\sum_{i=1}^{N} A_i\,\mathbf{r}_i = \mathbf{0} \implies \bar{x} = \frac{\sum A_i X_i}{\sum A_i}, \qquad \bar{y} = \frac{\sum A_i Y_i}{\sum A_i}.$$

With origin at the centroid, translation solves immediately to $k_0\,\mathbf{u}_0 = \mathbf{V} / \sum A_j$, proving the **primary direct shear** law $\mathbf{F}_i' = \frac{A_i}{\sum A_j}\mathbf{V}$. Next, enforce moment equilibrium about the centroid:

$$M\,\hat{\mathbf{k}} = \sum_{i=1}^{N} \mathbf{r}_i \times \mathbf{F}_i = k_0\left(\sum_{i=1}^{N} A_i\,\mathbf{r}_i\right) \times \mathbf{u}_0 + k_0\,\theta\sum_{i=1}^{N} A_i\,\left[\mathbf{r}_i \times (\hat{\mathbf{k}} \times \mathbf{r}_i)\right].$$

The first sum vanishes identically by the centroid definition, while the vector triple product simplifies to $\mathbf{r}_i \times (\hat{\mathbf{k}} \times \mathbf{r}_i) = (\mathbf{r}_i \cdot \mathbf{r}_i)\hat{\mathbf{k}} = r_i^2\,\hat{\mathbf{k}}$, solving directly for $k_0\,\theta = \frac{M}{\sum A_j r_j^2}$. Substituting back into $\mathbf{F}_i = k_0 A_i\mathbf{u}_i$ yields the exact **centroidal primary + polar-moment secondary shear superposition**:

$$\mathbf{F}_i = \underbrace{\frac{A_i}{\sum A_j}\,\mathbf{V}}_{\text{Primary }\mathbf{F}_i'} + \underbrace{\frac{M\,A_i}{\sum A_j r_j^2}\,(\hat{\mathbf{k}} \times \mathbf{r}_i)}_{\text{Secondary }\mathbf{F}_i''}, \qquad F_{x,i}'' = \mp \frac{M\,A_i\,y_i}{\sum A_j r_j^2}, \qquad F_{y,i}'' = \pm \frac{M\,A_i\,x_i}{\sum A_j r_j^2}.$$

When all $N$ bolts share identical shank area $A$, $A$ cancels out completely, yielding $F_i' = V / N$ and $F_i'' = M r_i / \sum r_j^2$. Notice the geometric leverage: doubling bolt spacing $(x_i, y_i) \to 2(x_i, y_i)$ increases $\sum r_j^2$ fourfold while increasing $r_i$ only twofold, cutting secondary torsional bolt force $F_i''$ in half.

### B. Fillet-Weld Throat Transformation and Unit Polar Moment $J_u$

Consider a transverse equal-leg fillet weld of leg $h$ and length $L$ carrying force $F$ along the plate face, inspected on an arbitrary internal plane inclined at angle $\theta$ from the horizontal leg. By trigonometric law of sines on the $45^\circ$ right triangle, the inclined plane's thickness is $t(\theta) = \frac{h}{\sin\theta + \cos\theta}$, which attains its minimum at $\theta = 45^\circ$ where $t_{\min} = \frac{h}{\sqrt{2}} \approx 0.7071\,h$.

Resolving $F$ into normal tension $F_n = F\sin\theta$ and parallel shear $F_s = F\cos\theta$ on area $A(\theta) = L\,t(\theta)$ yields von Mises equivalent throat stress $\sigma'(\theta) = \frac{F}{h L}(\sin\theta + \cos\theta)\sqrt{\sin^2\theta + 3\cos^2\theta}$. Maximizing $\sigma'(\theta)$ gives peak stress near $\theta = 62.5^\circ$ at $2.16\,F/(hL)$, whereas evaluating nominal shear $\tau = F / (0.707\,h L) = 1.414\,F/(h L)$ against a conservative allowable throat shear $\tau_{\text{allow}}$ (AWS/AISC convention, $\tau_{\text{allow}} = 0.30\,S_{ut,\text{electrode}}$) wraps the combined normal-plus-shear stress safely into a single vector check.

Passing from discrete bolts of area $A_i$ to a continuous weld line of differential throat area $dA = t\,ds$ replaces sums with line integrals along weld segments $k = 1, \dots, m$ of length $l_k$:

$$A = t\sum_{k} l_k = t\,L, \qquad I_x = t\,I_{ux} = t\sum_{k}\left(I_{ux,k} + l_k\,\bar{y}_k^2\right), \qquad I_y = t\,I_{uy} = t\sum_{k}\left(I_{uy,k} + l_k\,\bar{x}_k^2\right),$$

$$J = t\,J_u = t\,(I_{ux} + I_{uy}).$$

For each straight line segment of length $l_k$ oriented at angle $\beta_k$ from the $x$-axis, its own centroidal unit second moments are $I_{ux,k} = \frac{l_k^3}{12}\sin^2\beta_k$ and $I_{uy,k} = \frac{l_k^3}{12}\cos^2\beta_k$, so $J_{u,k} = \frac{l_k^3}{12}$. For two vertical welds of length $d$ spaced horizontally by $b$ ($\bar{x}_k = \pm b/2, \bar{y}_k = 0$), parallel-axis addition immediately produces:

$$I_{ux} = 2\left(\frac{d^3}{12}\right) = \frac{d^3}{6}, \qquad I_{uy} = 2\left(0 + d\left(\frac{b}{2}\right)^2\right) = \frac{d\,b^2}{2}, \qquad J_u = I_{ux} + I_{uy} = \frac{d(3b^2 + d^2)}{6}.$$

Dividing loads by unit-line properties directly gives **force per unit weld length** ($\text{N/mm}$): primary shear $f' = V / L$, in-plane torsional secondary shear $f''_{\text{tors}} = M r / J_u$, and out-of-plane bending force $f''_{\text{bend}} = M c / I_{ux}$ (directed perpendicular to the weld plane, hence orthogonal to in-plane shear!). Taking the 3D vector resultant $f = \sqrt{(f_x' + f_x'')^2 + (f_y' + f_y'')^2 + (f_z'')^2}$ yields $h_{\min} = \frac{f}{0.707\,\tau_{\text{allow}}}$ without guessing $h$ first.

## 4. Quantitative Scaling & Regime Comparison

| Connection Regime | Load Eccentricity / Geometry | Governing Equation | Key Design Leverage / Limit |
| --- | --- | --- | --- |
| Concentric shear bolt group | $e = 0$, equal bolts | $F_i = V / N$ | Bearing stress $F/(t d)$ and plate tear-out still apply |
| Eccentric bolt group (in-plane) | $M = V e$, centroidal $r_i$ | $\mathbf{F}_i = \frac{\mathbf{V}}{N} + \frac{M(\hat{\mathbf{k}}\times\mathbf{r}_i)}{\sum r_j^2}$ | Doubling group spread cuts secondary $F''$ in half |
| Fillet weld in-plane torsion | $M_z = V e$, unit $J_u$ | $f_x'' = \frac{M y}{J_u}$, $f_y'' = \frac{M x}{J_u}$, $h_{\min} = \frac{f}{0.707\tau_{\text{allow}}}$ | Two wide-spaced welds maximize $J_u \propto d b^2$ |
| Fillet weld out-of-plane bending | Cantilever bracket $M_x = V L$, unit $I_u$ | $f_z'' = \frac{M c}{I_u}$ orthogonal to $f_y' = \frac{V}{L}$ | $f = \sqrt{(f_y')^2 + (f_z'')^2}$; vertical depth $d$ scales $I_u \propto d^3$ |
| Slip-critical vs. bearing bolts | High preload $F_i$, friction $\mu_s$ | Slip capacity $V_s = N\,\mu_s\,F_i$ | Prevents cyclic joint reversal and fretting fatigue |

## 5. Worked Example: 4-Bolt Square Bracket and Cantilever Fillet Weld

**Part A — 4-Bolt Eccentric Group:** Four identical bolts on a $100 \times 100\text{ mm}$ square ($x_i = \pm 50\text{ mm}, y_i = \pm 50\text{ mm}$) carry downward shear $V = 20.0\text{ kN}$ at $e = 150\text{ mm}$ right of centroid ($M = 3000\text{ kN}\cdot\text{mm}$ clockwise):

1. **Direct shear:** $F_y' = 20.0 / 4 = 5.00\text{ kN}$ downward on every bolt.
2. **Polar sum and secondary components:** Each bolt has $r_i^2 = 50^2 + 50^2 = 5000\text{ mm}^2 \implies \sum r_j^2 = 20{,}000\text{ mm}^2$, so $F_x'' = F_y'' = \frac{3000 \times 50}{20{,}000} = 7.50\text{ kN}$.
3. **Critical right-side bolts:** Clockwise $M$ drives right-side bolts downward, adding to $F_y'$: $F_{\max} = \sqrt{7.50^2 + (5.00 + 7.50)^2} = 14.58\text{ kN}$.

**Part B — Out-of-Plane Fillet Weld:** Two vertical welds ($d = 120\text{ mm}$, $L = 240\text{ mm}$, $I_u = d^3/6 = 2.88 \times 10^5\text{ mm}^3$) carry $V = 36.0\text{ kN}$ and bending $M = 4.00\text{ kN}\cdot\text{m}$ ($4.00 \times 10^6\text{ N}\cdot\text{mm}$). Primary shear is $f_y' = 36{,}000 / 240 = 150.0\text{ N/mm}$ and orthogonal top-edge bending force is $f_z'' = \frac{4.00 \times 10^6 \times 60}{2.88 \times 10^5} = 833.3\text{ N/mm}$, yielding $f = \sqrt{150.0^2 + 833.3^2} = 846.7\text{ N/mm}$. At $\tau_{\text{allow}} = 140\text{ MPa}$, $t_{\min} = 6.05\text{ mm}$ and required leg size is $h_{\min} = 6.05 / 0.707 = 8.55\text{ mm}$.

## 6. Model Breakdown & Field/Tribology Confounders

1. **Hole-clearance slop and non-uniform load sharing:** Oversized drilled bolt holes prevent all fasteners from engaging simultaneously under elastic loading; outer bolts carry higher loads until local bearing plastic deformation redistributes forces (captured by ultimate instantaneous-center-of-rotation models).
2. **Gusset-plate flexibility and shear lag:** Thin brackets deform locally near the loaded edge, concentrating shear in the nearest bolts rather than obeying rigid-plate linear rotation.
3. **Weld residual stresses, heat-affected zones (HAZ), and fatigue notches:** Thermal weld shrinkage locks yield-magnitude tensile residual stresses right at the weld toe, while abrupt geometric weld-toe angles ($K_f \approx 2.0\text{–}3.0$) make welded joints far weaker under cyclic fatigue than static throat checks imply.
4. **Incomplete fusion, porosity, and lamellar tearing:** Internal slag inclusions or root lack-of-penetration shrink effective throat thickness well below $0.707\,h$ and create sharp LEFM starter cracks.

All bolt-group geometries and fillet-weld throat calculations are original synthetic instructional examples and exclude AWS/ASME weld procedure qualifications or structural engineering sign-off.
