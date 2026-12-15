# Composite Beams, Asymmetric Bending, Eccentric Axial Loading, and Stress Concentrations

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Transformed-Section Method for Composite Beams

When a beam comprises two or more linearly elastic materials bonded securely against slip (such as steel plates bolted to timber or aluminum bonded to brass), plane sections remain plane ($\varepsilon_x = -\kappa y$), so normal strain remains continuous across the material interface while normal stress jumps discontinuously because $\sigma_i = -E_i \kappa y$. Enforcing zero net axial force $\sum E_i \int_{A_i} y\,dA = 0$ locates the neutral axis at the **modulus-weighted centroid**, and summing moments yields effective flexural rigidity $(EI)_{\text{eff}} = \sum E_i I_i$. Equivalently, transforming every material $i$ into an equivalent width $b_{\text{tr},i} = n_i b_i$ using modular ratio $n_i = E_i / E_{\text{ref}}$ creates a single fictitious homogeneous cross section of second moment $I_{\text{tr}}$, giving:

$$\sigma_i(y) = -n_i\,\frac{M\,y}{I_{\text{tr}}}, \qquad \kappa = \frac{M}{E_{\text{ref}}\,I_{\text{tr}}}.$$

Notice the essential factor $n_i$ when recovering stress in transformed layers: stiffer layers carry proportionally higher stress at the same fiber distance $y$ from the neutral axis.

## 2. Asymmetric (Skew) Bending About Principal Centroidal Axes

If a bending moment vector $\mathbf{M}$ does not align with a cross-sectional axis of symmetry, the neutral axis is generally **not** perpendicular to $\mathbf{M}$. Resolving $\mathbf{M}$ along the centroidal principal axes $(y, z)$—where the product of inertia $I_{yz} = \int y z\,dA = 0$—and superposing orthogonal Euler-Bernoulli flexures gives:

$$\sigma_x(y, z) = -\frac{M_z\,y}{I_z} + \frac{M_y\,z}{I_y},$$

where $M_z$ follows right-hand positive curvature about $z$ (compressing $+y$) and $M_y$ puts $+z$ in tension (signs verified explicitly by checking tension vs. compression quadrants). Setting $\sigma_x = 0$ yields the neutral axis inclination $\tan\beta = \frac{y}{z} = \frac{M_y I_z}{M_z I_y} = \frac{I_z}{I_y}\tan\theta$: whenever $I_z \neq I_y$, the neutral axis rotates toward the weak axis relative to the load plane.

## 3. Eccentric Axial Loading and the Cross-Section Kern

An axial compressive force $P$ applied at centroidal eccentricities $(e_y, e_z)$ is statically equivalent to a centroidal axial force $-P$ plus bending moments $M_z = P e_y$ and $M_y = -P e_z$. Normal stress across the section is:

$$\sigma_x(y, z) = -\frac{P}{A} - \frac{P e_y\,y}{I_z} - \frac{P e_z\,z}{I_y} = -\frac{P}{A}\left(1 + \frac{e_y\,y}{r_z^2} + \frac{e_z\,z}{r_y^2}\right),$$

where $r_z = \sqrt{I_z/A}$ and $r_y = \sqrt{I_y/A}$ are radii of gyration. For unreinforced masonry or brittle piers unable to carry tension, keeping $\sigma_x \le 0$ everywhere constrains $(e_y, e_z)$ inside the **kern** of the section: for a rectangle ($b \times h$), $|e_y|/h + |e_z|/b \le 1/6$ (a diamond of semi-axes $h/6$ and $b/6$, the middle-third rule); for a solid circle of diameter $D$, radial eccentricity must satisfy $e \le D/8$.

## 4. Geometric Stress Concentrations

Sudden geometric discontinuities (holes, fillets, keyways, U-notches) amplify local elastic stress above the nominal net-section stress $\sigma_{\text{nom}}$ by a dimensionless **elastic stress concentration factor** $K_t = \sigma_{\max} / \sigma_{\text{nom}}$. For a small circular hole in a wide tension plate, Kirsch's solution gives $K_t = 3.0$; for an elliptical hole of semi-axis $a$ perpendicular to load and root radius $\rho$, Inglis's relation gives $K_t = 1 + 2\sqrt{a/\rho}$. Under static monotonic loading of ductile alloys, localized yielding redistributes peak stress and blunts $K_t$, whereas under brittle fracture or high-cycle fatigue, local peaks govern crack initiation directly.

## 5. Worked Example: Bimaterial Composite Beam

Consider a synthetic composite beam ($b = 60.0\text{ mm}$) made of a top copper layer ($h_1 = 30.0\text{ mm}, E_1 = 120.0\text{ GPa}$) bonded perfectly to a bottom steel layer ($h_2 = 50.0\text{ mm}, E_2 = 200.0\text{ GPa}$), carrying positive sagging moment $M = 10.0\text{ kN}\cdot\text{m}$:

1. **Transform copper into equivalent steel ($E_{\text{ref}} = 200\text{ GPa}$):** Modular ratio $n_1 = 120 / 200 = 0.60$, so transformed copper width is $b_{\text{tr},1} = 0.60 \times 60.0 = 36.0\text{ mm}$ ($A_1' = 1080\text{ mm}^2$, $y_1 = 65.0\text{ mm}$ from bottom) and steel layer is $b_2 = 60.0\text{ mm}$ ($A_2 = 3000\text{ mm}^2$, $y_2 = 25.0\text{ mm}$).
2. **Neutral axis height from bottom:** $\bar{y} = \frac{1080(65.0) + 3000(25.0)}{4080} = 35.588\text{ mm}$.
3. **Transformed second moment:**
   $$I_{\text{tr}} = \frac{36(30)^3}{12} + 1080(65 - 35.588)^2 + \frac{60(50)^3}{12} + 3000(25 - 35.588)^2 = 1.9768 \times 10^6\text{ mm}^4.$$
4. **Extreme-fiber stresses:** Bottom steel tension is $\sigma_{\text{bot,steel}} = +\frac{10.0 \times 10^6 \times 35.588}{1.9768 \times 10^6} = +180.03\text{ MPa}$; top copper compression is $\sigma_{\text{top,Cu}} = -0.60 \times \frac{10.0 \times 10^6 \times (80 - 35.588)}{1.9768 \times 10^6} = -134.80\text{ MPa}$.

## 6. Model Boundaries

Transformed-section theory assumes rigid shear-transfer bonding at the interface; adhesive slip or delamination invalidates continuous linear strain. Stress concentration factors $K_t$ apply strictly within the linear-elastic small-strain regime before notch-root plastic yielding.
