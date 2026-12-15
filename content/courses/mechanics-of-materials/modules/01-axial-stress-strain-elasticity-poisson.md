# Axial Stress, Engineering Strain, Poisson's Ratio, and Generalized Hooke's Law

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Internal Force Resultants, Cauchy Stress, and Engineering Strain

When an external force system acts on a deformable body in static equilibrium, cutting the body with an imaginary plane exposes distributed internal traction forces $\mathbf{t}(\mathbf{n}) = \lim_{\Delta A \to 0} \Delta \mathbf{F} / \Delta A$. Resolving traction on a plane whose outward unit normal aligns with the $x$-axis gives one normal stress component $\sigma_{xx}$ perpendicular to the cut and two orthogonal shear stress components $\tau_{xy}, \tau_{xz}$ tangent to the cut. Under uniform uniaxial loading of a prismatic bar of cross-sectional area $A$ by an axial resultant $N$ acting through the area centroid, the average normal stress is $\sigma = N/A$ in pascals ($\text{Pa} = \text{N/m}^2$, commonly $\text{MPa} = 10^6\text{ Pa} = \text{N/mm}^2$). On a bolted clevis pin or lap joint carrying shear resultant $V$ across $m$ shear planes of cross-sectional area $A_{\text{pin}}$, the average direct shear stress is $\tau_{\text{avg}} = V / (m A_{\text{pin}})$, while projected contact bearing stress on thickness $t$ and diameter $d$ is $\sigma_b = V / (t d)$.

Deformation is quantified kinematically using engineering (Cauchy) normal strain $\varepsilon = \Delta L / L_0$, defined as elongation divided by original gauge length, and engineering shear strain $\gamma_{xy}$, defined as the infinitesimal change in right angle (in radians) between two originally perpendicular material fibers. Both $\varepsilon$ and $\gamma$ are dimensionless, frequently reported in microstrain ($1\;\mu\varepsilon = 10^{-6}$). Within the small-strain linear regime ($|\varepsilon| \ll 0.01$), engineering strain agrees closely with logarithmic true strain $\varepsilon_{\text{true}} = \ln(L / L_0) = \ln(1 + \varepsilon)$.

## 2. Uniaxial Elasticity, Poisson's Ratio, and Isotropic Elastic Constants

For an isotropic, homogeneous linear-elastic solid below its proportional limit, uniaxial tension or compression obeys Hooke's law $\sigma_x = E \varepsilon_x$, where Young's modulus $E$ measures intrinsic atomic-bond stiffness. Simultaneously, axial stretching induces uniform transverse contraction governed by Poisson's ratio $\nu = -\varepsilon_{\text{lat}} / \varepsilon_{\text{ax}}$. Thermodynamic stability of positive strain energy density $u_0 = \frac{1}{2}\sigma_{ij}\varepsilon_{ij} > 0$ bounds isotropic Poisson's ratio strictly to $-1 < \nu < 0.5$, with typical metals exhibiting $\nu \approx 0.25\text{–}0.35$ and nearly incompressible elastomers approaching $\nu \to 0.5$.

Because an isotropic linear-elastic solid possesses only two independent elastic constants, shear modulus $G$ and bulk modulus $K$ follow algebraically from $(E, \nu)$:

$$G = \frac{E}{2(1 + \nu)}, \qquad K = \frac{E}{3(1 - 2\nu)}.$$

Notice the physical meaning of the bounds: as $\nu \to 0.5$, $K \to \infty$, signifying zero volume change under hydrostatic pressure (incompressibility).

## 3. Generalized 3D Hooke's Law and Volumetric Dilatation

By linear superposition across three orthogonal normal stresses $(\sigma_x, \sigma_y, \sigma_z)$ and shear components $(\tau_{xy}, \tau_{yz}, \tau_{zx})$, the 3D generalized Hooke's law relates strains to stresses as:

$$\varepsilon_x = \frac{1}{E}\left[\sigma_x - \nu(\sigma_y + \sigma_z)\right], \qquad \varepsilon_y = \frac{1}{E}\left[\sigma_y - \nu(\sigma_x + \sigma_z)\right], \qquad \varepsilon_z = \frac{1}{E}\left[\sigma_z - \nu(\sigma_x + \sigma_y)\right],$$

$$\gamma_{xy} = \frac{\tau_{xy}}{G}, \qquad \gamma_{yz} = \frac{\tau_{yz}}{G}, \qquad \gamma_{zx} = \frac{\tau_{zx}}{G}.$$

Summing the three normal strains defines the small-strain volumetric dilatation $e = \Delta V / V_0$:

$$e = \varepsilon_x + \varepsilon_y + \varepsilon_z = \frac{1 - 2\nu}{E}(\sigma_x + \sigma_y + \sigma_z) = \frac{\sigma_m}{K_{\text{eff}}},$$

where $\sigma_m = (\sigma_x + \sigma_y + \sigma_z)/3$ is the mean hydrostatic stress and $e = 3\sigma_m / (3K) = \sigma_m / K$ directly links hydrostatic stress to bulk volume change without any shear contribution.

## 4. Worked Example: Triaxial Block and Lateral Contraction

Consider a synthetic titanium alloy cube ($E = 110.0\text{ GPa}$, $\nu = 0.34$) subjected to uniform triaxial stresses $\sigma_x = +150.0\text{ MPa}$, $\sigma_y = -80.0\text{ MPa}$, and $\sigma_z = +20.0\text{ MPa}$:

1. **Elastic constants:** $G = \frac{110.0}{2(1 + 0.34)} = 41.04\text{ GPa}$ and $K = \frac{110.0}{3(1 - 0.68)} = 114.58\text{ GPa}$.
2. **Normal strains:**
   $$\varepsilon_x = \frac{150.0 - 0.34(-80.0 + 20.0)}{110{,}000} = \frac{170.4}{110{,}000} = +1549.1\;\mu\varepsilon,$$
   $$\varepsilon_y = \frac{-80.0 - 0.34(150.0 + 20.0)}{110{,}000} = -1252.7\;\mu\varepsilon, \qquad \varepsilon_z = \frac{20.0 - 0.34(150.0 - 80.0)}{110{,}000} = -34.5\;\mu\varepsilon.$$
3. **Volumetric dilatation:** $e = 1549.1 - 1252.7 - 34.5 = +261.8\;\mu\varepsilon$, matching $\frac{1 - 2(0.34)}{110{,}000}(150 - 80 + 20) = \frac{0.32 \times 90}{110{,}000} = +261.8\;\mu\varepsilon$. Notice that $\varepsilon_z$ is negative despite tensile $\sigma_z = +20\text{ MPa}$ because the Poisson contraction from $\sigma_x = +150\text{ MPa}$ outweighs direct $z$-tension.

## 5. Saint-Venant's Principle and Model Boundaries

Uniform stress $\sigma = P/A$ holds only away from concentrated grips, fillets, or pin holes. By Saint-Venant's principle, two statically equivalent force distributions produce nearly identical stress fields at distances $x \gtrsim b$ (one characteristic cross-sectional width) away from the load application zone. Near point loads, rigid clamps, or sharp geometric transitions, local 3D stress gradients dominate and must be treated separately. All numbers above are synthetic teaching parameters and establish no material certification or design qualification.
