# Axial Stress, Engineering Strain, Poisson's Ratio, and Generalized Hooke's Law

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Internal Force Resultants, Cauchy Stress, and Engineering Strain

When an external force system acts on a deformable body in static equilibrium, passing an imaginary section plane with outward unit normal $\mathbf{n}$ exposes distributed internal surface tractions $\mathbf{t}(\mathbf{n}) = \lim_{\Delta A \to 0} \Delta \mathbf{F} / \Delta A$. Projecting $\mathbf{t}(\mathbf{e}_x)$ onto the coordinate axes defines one normal stress component $\sigma_{xx}$ perpendicular to the cut and two tangential shear components $\tau_{xy}$ and $\tau_{xz}$ lying within the plane. In a prismatic bar of cross-sectional area $A$ loaded strictly along its centroidal axis by internal resultant $N$, the nominal axial stress is $\sigma = N / A$, measured in pascals ($\text{Pa} = \text{N/m}^2$, or more conveniently $\text{MPa} = 10^6\text{ Pa} = \text{N/mm}^2$). In a bolted clevis or pinned lap connection carrying transverse force $V$ across $m$ parallel shear planes of pin area $A_{\text{pin}}$, nominal direct shear stress is $\tau_{\text{avg}} = V / (m A_{\text{pin}})$, while projected bearing contact stress on plate thickness $t$ and pin diameter $d$ is $\sigma_b = V / (t d)$.

Local geometric distortion is recorded by engineering (Cauchy) normal strain $\varepsilon = \Delta L / L_0$ and engineering shear strain $\gamma_{xy}$, the infinitesimal decrease in right angle (measured in radians) between two initially perpendicular material line elements. Both strain measures are dimensionless and are commonly stated in microstrain ($1\;\mu\varepsilon = 10^{-6}$). For small deformations ($|\varepsilon| \ll 0.01$), engineering strain agrees with logarithmic true strain $\varepsilon_{\text{true}} = \ln(1 + \varepsilon)$ to within fractional error $|\varepsilon|/2$.

## 2. Uniaxial Elasticity, Poisson's Ratio, and Isotropic Elastic Constants

Inside the linear-elastic regime of a homogeneous, isotropic solid, uniaxial axial stress scales proportionally with axial strain as $\sigma_x = E \varepsilon_x$, where Young's modulus $E$ reflects interatomic bond stiffness. Stretching along $x$ induces equal contraction along both transverse directions $y$ and $z$, quantified by Poisson's ratio $\nu = -\varepsilon_{\text{lat}} / \varepsilon_{\text{ax}}$. Requiring the elastic strain-energy density $u_0 = \frac{1}{2}\sigma_{ij}\varepsilon_{ij}$ to remain strictly positive for every non-zero deformation confines isotropic Poisson's ratio to $-1 < \nu < 0.5$. Structural metals typically exhibit $\nu \approx 0.25\text{–}0.35$, whereas nearly incompressible rubbers approach $\nu \to 0.5$.

Because an isotropic linear-elastic continuum possesses only two independent elastic moduli, the shear modulus $G$, bulk modulus $K$, and Lamé's first parameter $\lambda$ follow directly from $(E, \nu)$:

$$G = \frac{E}{2(1 + \nu)}, \qquad K = \frac{E}{3(1 - 2\nu)}, \qquad \lambda = \frac{E\nu}{(1 + \nu)(1 - 2\nu)}.$$

As $\nu \to 0.5$, both $K$ and $\lambda$ diverge while $G \to E/3$, signifying incompressible shear deformation at finite stiffness.

## 3. Generalized 3D Hooke's Law and Volumetric Dilatation

Linear superposition across three normal stresses $(\sigma_x, \sigma_y, \sigma_z)$ and three shear stresses $(\tau_{xy}, \tau_{yz}, \tau_{zx})$ gives the isotropic 3D compliance relations:

$$\varepsilon_x = \frac{1}{E}\left[\sigma_x - \nu(\sigma_y + \sigma_z)\right], \qquad \varepsilon_y = \frac{1}{E}\left[\sigma_y - \nu(\sigma_x + \sigma_z)\right], \qquad \varepsilon_z = \frac{1}{E}\left[\sigma_z - \nu(\sigma_x + \sigma_y)\right],$$

$$\gamma_{xy} = \frac{\tau_{xy}}{G}, \qquad \gamma_{yz} = \frac{\tau_{yz}}{G}, \qquad \gamma_{zx} = \frac{\tau_{zx}}{G}.$$

Adding the three normal strains yields the linearized volumetric dilatation $e = \Delta V / V_0$:

$$e = \varepsilon_x + \varepsilon_y + \varepsilon_z = \frac{1 - 2\nu}{E}\left(\sigma_x + \sigma_y + \sigma_z\right) = \frac{\sigma_m}{K},$$

where $\sigma_m = (\sigma_x + \sigma_y + \sigma_z)/3$ is the mean hydrostatic stress. Hydrostatic loading controls volume change exclusively, while shear components distort shape at constant volume.

## 4. First-Principles Derivation

### A. Cauchy Stress Tensor Symmetry from Differential Moment Equilibrium

Isolate an infinitesimal rectangular material brick of side lengths $(dx, dy, dz)$ centered at $(x, y, z)$ in static equilibrium with zero distributed body couples. Across the opposing $x$-faces (area $dy\,dz$), the $y$-directed shear traction grows from $\tau_{xy}$ on the negative face to $\tau_{xy} + \frac{\partial \tau_{xy}}{\partial x}dx$ on the positive face. Across the opposing $y$-faces (area $dx\,dz$), the $x$-directed shear traction grows from $\tau_{yx}$ on the negative face to $\tau_{yx} + \frac{\partial \tau_{yx}}{\partial y}dy$ on the positive face. Taking moments about a $z$-axis passing through the brick center $(x, y, z)$ eliminates the uniform normal stresses and any body force acting through the centroid, leaving:

$$\sum M_z = \left(\tau_{xy} + \frac{1}{2}\frac{\partial \tau_{xy}}{\partial x}dx\right)(dy\,dz)\,\frac{dx}{2} + \left(\tau_{xy} - \frac{1}{2}\frac{\partial \tau_{xy}}{\partial x}dx\right)(dy\,dz)\,\frac{dx}{2} - \left(\tau_{yx} + \frac{1}{2}\frac{\partial \tau_{yx}}{\partial y}dy\right)(dx\,dz)\,\frac{dy}{2} - \left(\tau_{yx} - \frac{1}{2}\frac{\partial \tau_{yx}}{\partial y}dy\right)(dx\,dz)\,\frac{dy}{2} = 0.$$

The gradient terms cancel identically by symmetry around the center, and the remaining leading terms factor cleanly by the element volume $dV = dx\,dy\,dz$:

$$\left(\tau_{xy} - \tau_{yx}\right)dx\,dy\,dz + O(dV \cdot dx) = 0.$$

Dividing by $dx\,dy\,dz$ and passing to the continuum limit $dx, dy, dz \to 0$ proves symmetry of the Cauchy stress tensor:

$$\tau_{xy} = \tau_{yx}, \qquad \tau_{yz} = \tau_{zy}, \qquad \tau_{zx} = \tau_{xz}.$$

Consequently, nine scalar traction projections reduce to six independent stress components at every interior point, and Cauchy's tetrahedron force balance maps any cut normal $\mathbf{n}$ linearly to surface traction via $\mathbf{t}(\mathbf{n}) = \boldsymbol{\sigma}\mathbf{n}$.

### B. Derivation of Isotropic Elastic-Constant Identities ($G$, $K$, $\lambda$) and Thermodynamic Bounds

To prove $G = E / [2(1 + \nu)]$ without invoking tensor representation theory, examine a square planar element of side $a$ subjected to pure shear stress $\tau_{xy} = \tau$ ($\sigma_x = \sigma_y = 0$). Cutting the square along its $45^\circ$ diagonals exposes principal normal stresses of equal magnitude and opposite sign—tension $\sigma_1 = +\tau$ along the diagonal $\mathbf{e}_1$ and compression $\sigma_2 = -\tau$ along the orthogonal diagonal $\mathbf{e}_2$—with zero shear on both diagonal faces. Applying generalized Hooke's law along these principal axes produces:

$$\varepsilon_1 = \frac{\sigma_1 - \nu\sigma_2}{E} = \frac{\tau(1 + \nu)}{E}, \qquad \varepsilon_2 = \frac{\sigma_2 - \nu\sigma_1}{E} = -\frac{\tau(1 + \nu)}{E}.$$

Consider the right triangle formed by the half-diagonals of original length $a/\sqrt{2}$. Under loading, the tensile half-diagonal elongates to $\frac{a}{\sqrt{2}}(1 + \varepsilon_1)$ while the compressive half-diagonal contracts to $\frac{a}{\sqrt{2}}(1 - \varepsilon_1)$. The corner half-angle, originally $\pi/4$, decreases by $\gamma/2$ to $\frac{\pi}{4} - \frac{\gamma}{2}$, giving:

$$\tan\!\left(\frac{\pi}{4} - \frac{\gamma}{2}\right) = \frac{1 - \varepsilon_1}{1 + \varepsilon_1}.$$

Using the tangent subtraction identity $\tan\!\left(\frac{\pi}{4} - \frac{\gamma}{2}\right) = \frac{1 - \tan(\gamma/2)}{1 + \tan(\gamma/2)}$ and linearizing $\tan(\gamma/2) \approx \gamma/2$ for small shear angle yields $\gamma/2 = \varepsilon_1$, or $\gamma = 2\varepsilon_1$. Substituting $\varepsilon_1 = \tau(1 + \nu)/E$ and matching $\gamma = \tau / G$ proves:

$$\frac{\tau}{G} = \frac{2(1 + \nu)}{E}\,\tau \implies G = \frac{E}{2(1 + \nu)}.$$

Next, impose uniform hydrostatic pressure $\sigma_x = \sigma_y = \sigma_z = -p$ ($\sigma_m = -p$). Each normal strain equals $\varepsilon_x = \varepsilon_y = \varepsilon_z = -\frac{p(1 - 2\nu)}{E}$, so the relative volume change is $e = \Delta V / V_0 = (1 + \varepsilon_x)^3 - 1 \approx 3\varepsilon_x = -\frac{3p(1 - 2\nu)}{E}$. By definition of bulk modulus $K = -p / e$:

$$K = \frac{E}{3(1 - 2\nu)}.$$

Inverting the compliance system for stress in terms of strain isolates Lamé's constants directly: noting $\sigma_x + \sigma_y + \sigma_z = 3Ke$ and rearranging $\varepsilon_x = \frac{1+\nu}{E}\sigma_x - \frac{\nu}{E}(\sigma_x + \sigma_y + \sigma_z)$ produces

$$\sigma_x = 2G\,\varepsilon_x + \lambda\,e, \qquad \lambda = K - \frac{2}{3}G = \frac{E\nu}{(1 + \nu)(1 - 2\nu)}.$$

Decomposing strain energy density into distortional (deviatoric) and dilatational (hydrostatic) parts gives $u_0 = G\,\varepsilon'_{ij}\varepsilon'_{ij} + \frac{1}{2}K e^2$. Strict positivity for arbitrary independent pure-shear and hydrostatic states demands $G > 0$ and $K > 0$ (assuming $E > 0$), immediately enforcing $1 + \nu > 0$ and $1 - 2\nu > 0$, i.e., $-1 < \nu < 0.5$.

### C. Saint-Venant's Principle and Exponential Decay Scale

Real grips, bolts, and load pads apply non-uniform end tractions $\mathbf{t}(0, y)$ that share the same static force resultant $N$ as uniform stress $\sigma_0 = N / A$, leaving a self-equilibrating residual traction $\Delta\mathbf{t}(0, y) = \mathbf{t}(0, y) - \sigma_0\mathbf{e}_x$ whose net force and net moment both vanish. In a 2D elastic strip of width $b$ occupying $x \ge 0$, the Airy stress function $\Phi(x, y)$ satisfies the biharmonic equation $\nabla^4 \Phi = 0$ with traction-free side edges at $y = \pm b/2$. Separating variables as $\Phi(x, y) = e^{-\gamma x / b} f(y)$ yields the Fadle–Papkovich eigenvalue problem for the dimensionless decay exponent $\gamma$.

For symmetric self-equilibrating end loads, the smallest positive real part of the complex eigenvalue satisfies $\operatorname{Re}(\gamma_1) \approx 4.212$, whereas for antisymmetric self-equilibrating end loads $\operatorname{Re}(\gamma_1) \approx 7.498$ (and for circular cylinders of diameter $d$, the slowest decay rate is $\operatorname{Re}(\gamma_1) \approx 2.72$). Thus the non-uniform end disturbance amplitude attenuates roughly as $\exp(-\operatorname{Re}(\gamma_1)\,x/b)$: at distance $x = b$ from the grip, symmetric end-effect perturbations drop to $e^{-4.212} \approx 1.5\%$ of their peak boundary amplitude, and by $x = 2b$ they drop below $0.03\%$. Inside the boundary layer $x < b$, elementary $\sigma = N / A$ fails; beyond $x \gtrsim b$, uniform stress governs cleanly.

## 5. Quantitative Scaling & Regime Comparison

| Elasticity Regime / Approximation | Controlling Parameter | Governing Constitutive / Decay Law | Failure / Breakdown Boundary |
| --- | --- | --- | --- |
| Small-strain linear elasticity | $|\varepsilon| < 0.002$ | $\sigma = E\varepsilon$, $\varepsilon_{\text{true}} \approx \varepsilon$ | Yield onset at $\sigma_y$; geometric error $> 1\%$ past $|\varepsilon| \approx 0.02$ |
| Typical isotropic metals | $0.25 \le \nu \le 0.35$ | $G \approx 0.37\text{–}0.40\,E$, $K \approx 0.67\text{–}1.11\,E$ | Crystallographic rolling texture induces $5\text{–}15\%$ anisotropy |
| Near-incompressible elastomers | $\nu \to 0.50$ ($1 - 2\nu \ll 1$) | $K / G = \frac{2(1+\nu)}{3(1-2\nu)} \gg 1$, $e \to 0$ | Finite stretches require Neo-Hookean / Mooney–Rivlin hyperelasticity |
| Auxetic metamaterials | $-1 < \nu < 0$ | Lateral expansion under tension; $G > E/2$ | Cellular rib buckling under moderate compression |
| Saint-Venant far-field zone | $x / b \ge 1.0\text{–}2.0$ | $\Delta\sigma \propto \exp(-\gamma_1 x / b)$ | Open thin-walled sections & highly orthotropic composites decay much slower ($x / b \sim \sqrt{E_L / G_{LT}}$) |

## 6. Worked Example: Triaxial Block and Lamé-Constant Check

Consider a synthetic titanium alloy cube ($E = 110.0\text{ GPa}$, $\nu = 0.34$) subjected to uniform triaxial stresses $\sigma_x = +150.0\text{ MPa}$, $\sigma_y = -80.0\text{ MPa}$, and $\sigma_z = +20.0\text{ MPa}$:

1. **Elastic constants:**
   $$G = \frac{110.0}{2(1 + 0.34)} = 41.04\text{ GPa}, \qquad K = \frac{110.0}{3(1 - 0.68)} = 114.58\text{ GPa}, \qquad \lambda = \frac{110.0(0.34)}{(1.34)(0.32)} = 87.22\text{ GPa}.$$
   Cross-check: $K - \frac{2}{3}G = 114.58 - 27.36 = 87.22\text{ GPa}$.
2. **Normal strains:**
   $$\varepsilon_x = \frac{150.0 - 0.34(-80.0 + 20.0)}{110{,}000} = \frac{170.4}{110{,}000} = +1549.1\;\mu\varepsilon,$$
   $$\varepsilon_y = \frac{-80.0 - 0.34(150.0 + 20.0)}{110{,}000} = -1252.7\;\mu\varepsilon, \qquad \varepsilon_z = \frac{20.0 - 0.34(150.0 - 80.0)}{110{,}000} = -34.5\;\mu\varepsilon.$$
3. **Volumetric dilatation:** $e = 1549.1 - 1252.7 - 34.5 = +261.8\;\mu\varepsilon$, matching $\frac{1 - 2(0.34)}{110{,}000}(150 - 80 + 20) = \frac{0.32 \times 90}{110{,}000} = +261.8\;\mu\varepsilon$. Notice that $\varepsilon_z$ contracts despite tensile $\sigma_z = +20\text{ MPa}$ because Poisson contraction from $\sigma_x = +150\text{ MPa}$ dominates.

## 7. Model Breakdown & Experimental Confounders

1. **Machine-frame compliance in tensile testing:** Measuring crosshead displacement instead of direct specimen gauge-length extensometry includes load-frame and grip-slip compliance, biasing apparent Young's modulus $E$ downward by $10\text{–}40\%$ in stiff metals.
2. **Eccentric gripping and parasitic bending:** Even a $0.5\text{ mm}$ jaw offset on a $10\text{ mm}$ tensile bar superimposes $\pm 30\%$ surface bending strain; single-sided extensometers confound this bending with axial stiffness unless averaged across opposing faces.
3. **Anisotropy and extended Saint-Venant lengths:** Cold-rolled sheets and unidirectional fiber-reinforced laminates violate isotropy ($E_L \gg G_{LT}$); in strongly orthotropic strips, end-grip shear-lag decay lengths stretch by $\sqrt{E_L / G_{LT}}$ (often $5b\text{–}10b$), invalidating short gauge coupons.
4. **Adiabatic vs. isothermal moduli and micro-plasticity:** Rapid dynamic testing measures the slightly stiffer adiabatic modulus ($K_S > K_T$), while residual machining stresses trigger early localized micro-yielding that curves the nominally linear stress–strain slope before macroscopic $\sigma_y$.

All material constants and load states above are synthetic instructional models and imply no certified alloy qualification, ASME/AISC code compliance, or clinical/regulatory claim.
