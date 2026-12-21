# Composite Beams, Asymmetric Bending, Eccentric Axial Loading, and Stress Concentrations

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Transformed-Section Method for Composite Beams

When a beam is constructed from two or more linearly elastic materials rigidly bonded against interfacial slip (such as steel plates bolted to timber or brass bonded to aluminum), Euler–Bernoulli plane-sections kinematics ($\varepsilon_x = -\kappa y$) keeps longitudinal strain continuous across material boundaries while normal stress jumps discontinuously via $\sigma_i = -E_i \kappa y$. Scaling the width of each material $i$ parallel to the neutral axis by the **modular ratio** $n_i = E_i / E_{\text{ref}}$ creates a single fictitious homogeneous cross section of transformed second moment $I_{\text{tr}}$:

$$b_{\text{tr},i} = n_i\,b_i, \qquad \sigma_i(y) = -n_i\,\frac{M\,y}{I_{\text{tr}}}, \qquad \kappa = \frac{M}{E_{\text{ref}}\,I_{\text{tr}}}.$$

Crucially, multiplying by $n_i$ when recovering physical stress in transformed layers is mandatory: stiffer layers sustain proportionally larger stresses at equal distance $y$ from the neutral axis.

## 2. Asymmetric (Skew) Bending About Principal Centroidal Axes

When a bending moment vector $\mathbf{M}$ does not align with a centroidal principal axis of the cross section, the neutral axis is generally **not** orthogonal to the load plane. Decomposing $\mathbf{M}$ onto orthogonal centroidal principal axes $(y, z)$—along which the product of inertia $I_{yz} = \int_A y z\,dA = 0$—and superposing two orthogonal flexures gives:

$$\sigma_x(y, z) = -\frac{M_z\,y}{I_z} + \frac{M_y\,z}{I_y},$$

where $M_z$ induces compression at $+y$ and $M_y$ induces tension at $+z$ (always verify quadrant signs physically from compression vs. tension faces). Setting $\sigma_x = 0$ shows the neutral axis tilts at angle $\beta$ satisfying $\tan\beta = (I_z / I_y)\tan\theta$: whenever $I_z \neq I_y$, the neutral axis rotates away from $\mathbf{M}$ toward the weak axis.

## 3. Eccentric Axial Loading and the Cross-Section Kern

An axial compressive force $P$ acting at centroidal coordinates $(e_y, e_z)$ is statically equivalent to a centroidal axial compression $-P$ combined with biaxial bending moments $M_z = P e_y$ and $M_y = -P e_z$. Linear superposition yields:

$$\sigma_x(y, z) = -\frac{P}{A} - \frac{P e_y\,y}{I_z} - \frac{P e_z\,z}{I_y} = -\frac{P}{A}\left(1 + \frac{e_y\,y}{r_z^2} + \frac{e_z\,z}{r_y^2}\right),$$

where $r_z = \sqrt{I_z / A}$ and $r_y = \sqrt{I_y / A}$ are principal radii of gyration. For compression-only materials such as unreinforced masonry piers, keeping $\sigma_x(y, z) \le 0$ across every cross-sectional point restricts $(e_y, e_z)$ to the **kern** (core) of the section: a central diamond $|e_y|/h + |e_z|/b \le 1/6$ for a rectangle ($b \times h$), or a central circle $e \le D/8$ for a solid circular column of diameter $D$.

## 4. Geometric Stress Concentrations

Abrupt cross-sectional features (circular holes, shoulder fillets, keyways, and U-notches) elevate local elastic peak stress above nominal net-section stress $\sigma_{\text{nom}}$ by the dimensionless **elastic stress concentration factor** $K_t = \sigma_{\max} / \sigma_{\text{nom}}$. For a small circular hole in a wide tension plate, Kirsch's exact solution gives $K_t = 3.0$; for an elliptical cutout of semi-axis $a$ normal to tension and tip radius $\rho$, Inglis's formula gives $K_t = 1 + 2\sqrt{a/\rho}$. In monotonic loading of ductile metals, local plastic yielding blunts peak stress, whereas in brittle solids and high-cycle fatigue, local peaks initiate fracture directly.

## 5. First-Principles Derivation

### A. Modular-Ratio Transformed-Section Equivalence Proof

Consider a composite beam assembled from two perfectly bonded elastic materials with Young's moduli $E_1$ and $E_2$ occupying cross-sectional subdomains $A_1$ and $A_2$. Perfect interfacial bonding enforces continuous linear axial strain across the full depth, $\varepsilon_x(y) = -\kappa y$, where $y$ is measured upward from the yet-unknown neutral axis. By Hooke's law, axial stresses in the two domains are $\sigma_1(y) = -E_1 \kappa y$ and $\sigma_2(y) = -E_2 \kappa y$.

Imposing zero net axial force under pure bending gives:

$$N = \int_{A_1} \left(-E_1 \kappa y\right)dA + \int_{A_2} \left(-E_2 \kappa y\right)dA = -E_1\kappa\left(\int_{A_1} y\,dA + n \int_{A_2} y\,dA\right) = 0,$$

where $n \equiv E_2 / E_1$ is the modular ratio referencing material $1$. Recognizing that scaling elemental horizontal width $dz$ inside $A_2$ to $dz_{\text{tr}} = n\,dz$ while keeping vertical elevation $y$ unchanged transforms $n\,dA \to dA_{\text{tr},2}$, the axial equilibrium condition reduces identically to the geometric centroid equation of the transformed homogeneous section $A_{\text{tr}} = A_1 \cup A_{\text{tr},2}$:

$$\int_{A_{\text{tr}}} y\,dA_{\text{tr}} = 0 \implies \bar{y}_{\text{NA}} = \frac{A_1 \bar{y}_1 + n A_2 \bar{y}_2}{A_1 + n A_2}.$$

Next evaluate internal bending moment about this modulus-weighted neutral axis:

$$M = -\int_{A_1} y\,\sigma_1\,dA - \int_{A_2} y\,\sigma_2\,dA = E_1\kappa\left(\int_{A_1} y^2\,dA + n\int_{A_2} y^2\,dA\right) = E_1\kappa\left(I_1 + n I_2\right) = E_1 I_{\text{tr}}\,\kappa.$$

Thus curvature obeys $\kappa = M / (E_1 I_{\text{tr}}) = M / (E_1 I_1 + E_2 I_2)$. Substituting $\kappa$ back into the physical constitutive laws yields:

$$\sigma_1(y) = -E_1\kappa y = -\frac{M\,y}{I_{\text{tr}}}, \qquad \sigma_2(y) = -E_2\kappa y = -n\,\frac{M\,y}{I_{\text{tr}}}.$$

Scaling heights instead of widths would alter $y$ inside $\varepsilon_x = -\kappa y$ and break the equivalence; transformation must strictly scale widths parallel to the neutral axis.

### B. Unsymmetric Bending Neutral-Axis Rotation Proof

Suppose a moment vector $\mathbf{M}$ of magnitude $M$ lies in the $(y, z)$ cross-sectional plane at counterclockwise angle $\theta$ measured from the positive principal $z$-axis, so $M_z = M\cos\theta$ and $M_y = M\sin\theta$ with principal centroidal second moments $I_z = \int_A y^2\,dA$, $I_y = \int_A z^2\,dA$, and $I_{yz} = 0$. The superposed axial stress is:

$$\sigma_x(y, z) = -\frac{M\cos\theta}{I_z}\,y + \frac{M\sin\theta}{I_y}\,z.$$

The neutral axis is the straight line through the centroid where $\sigma_x(y, z) = 0$. Setting the right-hand side to zero and solving for slope $y/z = \tan\beta$ (where $\beta$ is the counterclockwise angle of the neutral axis from the positive $z$-axis) gives:

$$\frac{M\cos\theta}{I_z}\,y = \frac{M\sin\theta}{I_y}\,z \implies \tan\beta = \frac{y}{z} = \frac{I_z}{I_y}\tan\theta.$$

Consider a slender rectangle with $h = 2b$, where $I_z / I_y = (h/b)^2 = 4$. Even a modest moment inclination $\theta = 20^\circ$ ($\tan 20^\circ = 0.3640$) swings the neutral axis to $\beta = \arctan(4 \times 0.3640) = 55.5^\circ$, tilting $35.5^\circ$ past the moment vector toward the weak $y$-axis! Only when $\theta = 0^\circ$, $\theta = 90^\circ$, or $I_z = I_y$ (as in circles and squares) does the neutral axis align with $\mathbf{M}$. For arbitrary non-principal centroidal axes ($I_{yz} \neq 0$), coupling equilibrium $\int y\sigma_x\,dA = -M_z$ and $\int z\sigma_x\,dA = M_y$ generalizes directly to:

$$\sigma_x(y, z) = -\frac{(M_z I_y + M_y I_{yz})y - (M_y I_z + M_z I_{yz})z}{I_y I_z - I_{yz}^2}.$$

### C. Eccentric Axial Kern Boundary Derivation

For a compressive load $P$ applied at $(e_y, e_z)$ on a symmetric section, zero axial stress occurs along the straight line:

$$1 + \frac{e_y\,y}{r_z^2} + \frac{e_z\,z}{r_y^2} = 0.$$

To guarantee zero tension anywhere in the section ($\sigma_x \le 0$ for every $(y, z) \in A$), the neutral line must lie completely outside—or at most tangent to—the convex hull of the cross section. For a rectangle of width $b$ (along $z \in [-b/2, b/2]$) and depth $h$ (along $y \in [-h/2, h/2]$), the radii of gyration satisfy $r_z^2 = h^2/12$ and $r_y^2 = b^2/12$. Because stress is linear in $(y, z)$, the extreme tensile stress for any $(e_y, e_z)$ in the first quadrant occurs at the opposite corner $(y = -h/2, z = -b/2)$. Requiring $\sigma_x(-h/2, -b/2) \le 0$ gives:

$$1 - \frac{e_y (h/2)}{h^2/12} - \frac{e_z (b/2)}{b^2/12} \ge 0 \implies \frac{6\,|e_y|}{h} + \frac{6\,|e_z|}{b} \le 1.$$

Repeating across all four quadrants proves the exact rhombic **kern boundary** with vertices at $(\pm h/6, 0)$ and $(0, \pm b/6)$—the classical middle-third rule along each principal axis. For an axisymmetric hollow circular ring ($r_o, r_i$), $r^2 = (r_o^2 + r_i^2)/4$ and the extreme opposite point lies at $-r_o$ along the eccentricity diameter, proving the circular kern radius:

$$1 - \frac{e\,r_o}{(r_o^2 + r_i^2)/4} \ge 0 \implies e_{\text{kern}} = \frac{r_o^2 + r_i^2}{4 r_o}.$$

Setting $r_i = 0$ yields $e_{\text{kern}} = r_o / 4 = D / 8$ for a solid circle, whereas letting $r_i \to r_o$ yields $e_{\text{kern}} \to r_o / 2 = D / 4$ for a thin circular tube.

## 6. Quantitative Scaling & Regime Comparison

| Non-Standard Flexure Feature | Controlling Ratio | Exact Governing Relation | Key Design Sensitivity |
| --- | --- | --- | --- |
| Bimaterial composite beam | $n = E_2 / E_1$ | $\sigma_2 = -n M y / I_{\text{tr}}$; $(EI)_{\text{eff}} = E_1 I_1 + E_2 I_2$ | Interfacial shear flow $q = V Q_{\text{tr}} / I_{\text{tr}}$ governs bond delamination |
| Skew bending of rectangular section | $I_z / I_y = (h/b)^2$ | $\tan\beta = (h/b)^2 \tan\theta$ | Slender beams ($h/b \gg 1$) deflect heavily sideways under small load tilt |
| Rectangular pier kern | $e_y / h$, $e_z / b$ | $|e_y|/(h/6) + |e_z|/(b/6) \le 1$ | Biaxial eccentricity cuts allowable offset in half on diagonal |
| Circular ring kern | $\beta = r_i / r_o$ | $e_{\text{kern}} / D = (1 + \beta^2)/8$ | Hollow tubes double the kern radius relative to solid columns |
| Elliptical notch / hole concentration | $a / \rho$ | $K_t = 1 + 2\sqrt{a/\rho}$ ($K_t = 3$ for circle) | Sharp cracks ($\rho \to 0$) require fracture mechanics ($K_I$) instead of $K_t$ |

## 7. Worked Example: Bimaterial Composite Beam

Consider a synthetic composite beam ($b = 60.0\text{ mm}$) formed from a top copper layer ($h_1 = 30.0\text{ mm}$, $E_1 = 120.0\text{ GPa}$) rigidly bonded to a bottom steel layer ($h_2 = 50.0\text{ mm}$, $E_2 = 200.0\text{ GPa}$), sustaining sagging moment $M = 10.0\text{ kN}\cdot\text{m}$:

1. **Transform copper into equivalent steel ($E_{\text{ref}} = 200\text{ GPa}$):** Modular ratio $n_1 = 120 / 200 = 0.60$, giving transformed copper width $b_{\text{tr},1} = 0.60 \times 60.0 = 36.0\text{ mm}$ ($A_1' = 1080\text{ mm}^2$ at $y_1 = 65.0\text{ mm}$ from bottom) and steel strip $b_2 = 60.0\text{ mm}$ ($A_2 = 3000\text{ mm}^2$ at $y_2 = 25.0\text{ mm}$).
2. **Modulus-weighted neutral axis:** $\bar{y} = \frac{1080(65.0) + 3000(25.0)}{4080} = 35.588\text{ mm}$.
3. **Transformed second moment:**
   $$I_{\text{tr}} = \frac{36(30)^3}{12} + 1080(65 - 35.588)^2 + \frac{60(50)^3}{12} + 3000(25 - 35.588)^2 = 1.9768 \times 10^6\text{ mm}^4.$$
4. **Extreme-fiber physical stresses:** Bottom steel tension reaches $\sigma_{\text{bot,steel}} = +\frac{10.0 \times 10^6 \times 35.588}{1.9768 \times 10^6} = +180.03\text{ MPa}$; top copper compression reaches $\sigma_{\text{top,Cu}} = -0.60 \times \frac{10.0 \times 10^6 \times (80 - 35.588)}{1.9768 \times 10^6} = -134.80\text{ MPa}$.

## 8. Model Breakdown & Experimental Confounders

1. **Interfacial adhesive slip and partial composite action:** Finite adhesive compliance or discrete bolt slip breaks the single continuous strain line $\varepsilon_x = -\kappa y$, creating a strain jump across the interface that shifts load toward independent-beam bending ($I_{\text{eff}} \to I_1 + I_2$).
2. **Thermal bimaterial curvature (bimetallic strip effect):** When bonded layers differ in expansion coefficient ($\alpha_1 \neq \alpha_2$), even a modest ambient temperature drift induces self-equilibrating interfacial shear and thermal curvature absent from isothermal transformed-section formulas.
3. **Lateral–torsional coupling in skew bending:** Applying a tilted transverse load through the centroid of an unsymmetric open section (e.g., an L-angle or Z-purlin) triggers simultaneous twisting unless the load passes through the shear center.
4. **Notch-sensitivity vs. elastic $K_t$ in fatigue:** Real polycrystalline alloys rarely experience the full elastic notch penalty $K_t$ in cyclic loading; microstructural grain-averaging gives a reduced fatigue notch factor $K_f = 1 + q(K_t - 1) \le K_t$, whereas static yielding in ductile bars redistributes notch peaks locally.

All composite geometries, modular ratios, and eccentric bounds here are synthetic instructional models and imply no AISC/ACI structural certification or licensed composite-design sign-off.
