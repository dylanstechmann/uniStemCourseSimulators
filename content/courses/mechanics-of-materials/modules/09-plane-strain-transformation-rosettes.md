# Plane-Strain Transformation, Mohr's Circle of Strain, and Strain Rosettes

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Kinematics of Plane-Strain Transformation

In experimental mechanics, stresses cannot be measured directly; instead, bonded electrical-resistance strain gauges measure normal surface strain $\varepsilon(\theta)$ along discrete gauge axes. Under small-strain kinematics in the $(x, y)$ plane, transforming normal strain $\varepsilon_{x'}$ and engineering shear strain $\gamma_{x'y'}$ to an axis rotated counterclockwise by $\theta$ gives:

$$\varepsilon_{x'}(\theta) = \frac{\varepsilon_x + \varepsilon_y}{2} + \frac{\varepsilon_x - \varepsilon_y}{2}\cos 2\theta + \frac{\gamma_{xy}}{2}\sin 2\theta,$$

$$\frac{\gamma_{x'y'}}{2} = -\frac{\varepsilon_x - \varepsilon_y}{2}\sin 2\theta + \frac{\gamma_{xy}}{2}\cos 2\theta.$$

Comparing with plane stress shows that **tensor shear strain** $\varepsilon_{xy} = \gamma_{xy}/2$—never the full engineering shear $\gamma_{xy}$—plays the role of $\tau_{xy}$ on Mohr's circle of strain. Thus the circle has center $\varepsilon_{\text{avg}} = (\varepsilon_x + \varepsilon_y)/2$ and radius $R_\varepsilon = \sqrt{[(\varepsilon_x - \varepsilon_y)/2]^2 + (\gamma_{xy}/2)^2}$, giving principal strains $\varepsilon_{1,2} = \varepsilon_{\text{avg}} \pm R_\varepsilon$ and maximum in-plane engineering shear strain $\gamma_{\max,\text{in-plane}} = 2 R_\varepsilon = \varepsilon_1 - \varepsilon_2$.

## 2. Rectangular ($0^\circ/45^\circ/90^\circ$) and Delta ($0^\circ/60^\circ/120^\circ$) Strain Rosettes

Because three independent components $(\varepsilon_x, \varepsilon_y, \gamma_{xy})$ characterize a 2D surface strain state, a three-gauge rosette determines the full strain tensor:
- **Rectangular ($0^\circ, 45^\circ, 90^\circ$) rosette** measuring $(\varepsilon_a, \varepsilon_b, \varepsilon_c)$:
  $$\varepsilon_x = \varepsilon_a, \qquad \varepsilon_y = \varepsilon_c, \qquad \gamma_{xy} = 2\varepsilon_b - (\varepsilon_a + \varepsilon_c).$$
- **Equiangular delta ($0^\circ, 60^\circ, 120^\circ$) rosette** measuring $(\varepsilon_0, \varepsilon_{60}, \varepsilon_{120})$:
  $$\varepsilon_x = \varepsilon_0, \qquad \varepsilon_y = \frac{2(\varepsilon_{60} + \varepsilon_{120}) - \varepsilon_0}{3}, \qquad \gamma_{xy} = \frac{2}{\sqrt{3}}(\varepsilon_{60} - \varepsilon_{120}).$$
  Equivalently, $\varepsilon_{\text{avg}} = (\varepsilon_0 + \varepsilon_{60} + \varepsilon_{120})/3$ and $R_\varepsilon = \frac{\sqrt{2}}{3}\sqrt{(\varepsilon_0 - \varepsilon_{60})^2 + (\varepsilon_{60} - \varepsilon_{120})^2 + (\varepsilon_{120} - \varepsilon_0)^2}$.

## 3. Recovering Principal Stresses: Plane Stress vs. Plane Strain

At a free outer surface ($\sigma_z = 0$), **plane-stress** Hooke's law converts $(\varepsilon_1, \varepsilon_2)$ into principal stresses:

$$\sigma_1 = \frac{E}{1 - \nu^2}\left(\varepsilon_1 + \nu\varepsilon_2\right), \qquad \sigma_2 = \frac{E}{1 - \nu^2}\left(\varepsilon_2 + \nu\varepsilon_1\right),$$

while out-of-plane normal strain is strictly non-zero: $\varepsilon_z = -\frac{\nu}{1 - \nu}(\varepsilon_1 + \varepsilon_2)$. Conversely, inside a thick constrained body where $\varepsilon_z = 0$ (**plane strain**), out-of-plane stress $\sigma_z = \nu(\sigma_x + \sigma_y)$ develops to suppress Poisson thickness change. Confusing plane-stress and plane-strain stiffness denominators ($1-\nu^2$ vs. $(1+\nu)(1-2\nu)$) introduces systematic errors exceeding $15\%$ in metals.

## 4. Worked Example: Equiangular Delta Rosette Stress Recovery

An equiangular $0^\circ/60^\circ/120^\circ$ rosette bonded to a free steel plate ($E = 200.0\text{ GPa}$, $\nu = 0.30$) records $\varepsilon_0 = +480\;\mu\varepsilon$, $\varepsilon_{60} = +150\;\mu\varepsilon$, and $\varepsilon_{120} = -210\;\mu\varepsilon$:

1. **Cartesian strain tensor:**
   $$\varepsilon_x = 480\;\mu\varepsilon, \qquad \varepsilon_y = \frac{2(150 - 210) - 480}{3} = -200\;\mu\varepsilon, \qquad \gamma_{xy} = \frac{2}{\sqrt{3}}(150 + 210) = +415.69\;\mu\varepsilon.$$
2. **Principal strains:** $\varepsilon_{\text{avg}} = 140\;\mu\varepsilon$ and $R_\varepsilon = \sqrt{340^2 + 207.85^2} = 398.50\;\mu\varepsilon$, giving $\varepsilon_1 = +538.50\;\mu\varepsilon$ and $\varepsilon_2 = -258.50\;\mu\varepsilon$.
3. **Principal stresses (plane stress, $\sigma_z = 0$):**
   $$\sigma_1 = \frac{200{,}000}{1 - 0.09}(538.50 + 0.30(-258.50)) \times 10^{-6} = +101.31\text{ MPa},$$
   $$\sigma_2 = \frac{200{,}000}{0.91}(-258.50 + 0.30(538.50)) \times 10^{-6} = -21.31\text{ MPa}, \qquad \varepsilon_z = -\frac{0.30}{0.70}(280) = -120.0\;\mu\varepsilon.$$

## 5. Model Boundaries

Rosette reduction assumes uniform strain across the gauge grid area, negligible transverse-sensitivity cross-axis error, and isotropic linear elasticity when converting strains to stresses. Missing gauge channels cannot be zero-filled without fabricating artificial shear distortion.
