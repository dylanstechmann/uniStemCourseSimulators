# Plane-Strain Transformation, Mohr's Circle of Strain, and Strain Rosettes

**Course:** Mechanics of Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Kinematics of Plane-Strain Transformation

In structural testing, internal stress cannot be measured directly; instead, bonded foil strain gauges sense surface normal strain $\varepsilon(\theta)$ along known angular directions. Under small-strain kinematics in the $(x, y)$ plane, rotating the coordinate frame counterclockwise by angle $\theta$ transforms normal strain $\varepsilon_{x'}$ and engineering shear strain $\gamma_{x'y'}$ via:

$$\varepsilon_{x'}(\theta) = \frac{\varepsilon_x + \varepsilon_y}{2} + \frac{\varepsilon_x - \varepsilon_y}{2}\cos 2\theta + \frac{\gamma_{xy}}{2}\sin 2\theta,$$

$$\frac{\gamma_{x'y'}}{2} = -\frac{\varepsilon_x - \varepsilon_y}{2}\sin 2\theta + \frac{\gamma_{xy}}{2}\cos 2\theta.$$

Structurally identical to plane-stress transformation, Mohr's circle of strain strictly plots **tensor shear strain** $\varepsilon_{xy} = \gamma_{xy} / 2$—never full engineering shear $\gamma_{xy}$—on the vertical axis against normal strain $\varepsilon$ horizontally. Its center is $\varepsilon_{\text{avg}} = (\varepsilon_x + \varepsilon_y)/2$ and its radius is $R_\varepsilon = \sqrt{[(\varepsilon_x - \varepsilon_y)/2]^2 + (\gamma_{xy}/2)^2}$, giving principal in-plane strains $\varepsilon_{1,2} = \varepsilon_{\text{avg}} \pm R_\varepsilon$ and maximum in-plane engineering shear strain $\gamma_{\max,\text{in-plane}} = 2 R_\varepsilon = \varepsilon_1 - \varepsilon_2$.

## 2. Rectangular ($0^\circ/45^\circ/90^\circ$) and Equiangular Delta ($0^\circ/60^\circ/120^\circ$) Rosettes

Because three independent scalar strains $(\varepsilon_x, \varepsilon_y, \gamma_{xy})$ specify the complete 2D surface strain tensor, three non-collinear gauges bonded at one point recover the entire state:
- **Rectangular ($0^\circ, 45^\circ, 90^\circ$) rosette** recording $(\varepsilon_a, \varepsilon_b, \varepsilon_c)$:
  $$\varepsilon_x = \varepsilon_a, \qquad \varepsilon_y = \varepsilon_c, \qquad \gamma_{xy} = 2\varepsilon_b - (\varepsilon_a + \varepsilon_c).$$
- **Equiangular delta ($0^\circ, 60^\circ, 120^\circ$) rosette** recording $(\varepsilon_0, \varepsilon_{60}, \varepsilon_{120})$:
  $$\varepsilon_x = \varepsilon_0, \qquad \varepsilon_y = \frac{2(\varepsilon_{60} + \varepsilon_{120}) - \varepsilon_0}{3}, \qquad \gamma_{xy} = \frac{2}{\sqrt{3}}(\varepsilon_{60} - \varepsilon_{120}),$$
  with circle invariants $\varepsilon_{\text{avg}} = (\varepsilon_0 + \varepsilon_{60} + \varepsilon_{120})/3$ and $R_\varepsilon = \frac{\sqrt{2}}{3}\sqrt{(\varepsilon_0 - \varepsilon_{60})^2 + (\varepsilon_{60} - \varepsilon_{120})^2 + (\varepsilon_{120} - \varepsilon_0)^2}$.

## 3. Recovering Principal Stresses: Plane Stress vs. Plane Strain

On a traction-free exterior surface ($\sigma_z = 0$), **plane-stress** isotropic Hooke's law maps surface principal strains $(\varepsilon_1, \varepsilon_2)$ directly to principal stresses:

$$\sigma_1 = \frac{E}{1 - \nu^2}\left(\varepsilon_1 + \nu\varepsilon_2\right), \qquad \sigma_2 = \frac{E}{1 - \nu^2}\left(\varepsilon_2 + \nu\varepsilon_1\right),$$

while out-of-plane thickness strain remains strictly non-zero: $\varepsilon_z = -\frac{\nu}{1 - \nu}(\varepsilon_1 + \varepsilon_2)$. Conversely, deep inside a thick constrained solid where $\varepsilon_z = 0$ (**plane strain**), out-of-plane normal stress $\sigma_z = \nu(\sigma_x + \sigma_y)$ develops to restrain Poisson contraction.

## 4. First-Principles Derivation

### A. Small-Strain Kinematic Tensor Transformation and the $\gamma_{xy} / 2$ Factor

Let a planar continuum undergo infinitesimal smooth displacement field $(u(x, y), v(x, y))$ with displacement gradients $\left|\partial u / \partial x\right|, \dots \ll 1$. Consider an infinitesimal material fiber $PQ$ initially of length $ds$ oriented at angle $\theta$ from $+x$, so its initial coordinate projections are $dx = ds\cos\theta$ and $dy = ds\sin\theta$. After deformation, the relative displacement vector $(du, dv)$ between endpoints $P$ and $Q$ follows from the first-order Taylor expansion:

$$du = \frac{\partial u}{\partial x}dx + \frac{\partial u}{\partial y}dy, \qquad dv = \frac{\partial v}{\partial x}dx + \frac{\partial v}{\partial y}dy.$$

The deformed fiber length $ds' = ds(1 + \varepsilon_{x'})$ satisfies $(ds')^2 = (dx + du)^2 + (dy + dv)^2$. Expanding and retaining only linear terms in the small gradients gives:

$$2\,\varepsilon_{x'}\,ds^2 \approx 2(dx\,du + dy\,dv) = 2\left[\frac{\partial u}{\partial x}dx^2 + \frac{\partial v}{\partial y}dy^2 + \left(\frac{\partial u}{\partial y} + \frac{\partial v}{\partial x}\right)dx\,dy\right].$$

Dividing by $2\,ds^2$ and identifying $\varepsilon_x = \partial u/\partial x$, $\varepsilon_y = \partial v/\partial y$, and engineering shear strain $\gamma_{xy} = \partial u/\partial y + \partial v/\partial x$ proves the exact normal-strain transformation law:

$$\varepsilon_{x'}(\theta) = \varepsilon_x\cos^2\theta + \varepsilon_y\sin^2\theta + \gamma_{xy}\sin\theta\cos\theta = \frac{\varepsilon_x + \varepsilon_y}{2} + \frac{\varepsilon_x - \varepsilon_y}{2}\cos 2\theta + \frac{\gamma_{xy}}{2}\sin 2\theta.$$

Why does $\gamma_{xy} / 2$ appear instead of $\gamma_{xy}$? Decompose the $2 \times 2$ displacement-gradient matrix $\nabla \mathbf{u}$ into its symmetric and skew-symmetric parts:

$$\nabla\mathbf{u} = \begin{pmatrix} u_x & u_y \\ v_x & v_y \end{pmatrix} = \underbrace{\begin{pmatrix} \varepsilon_x & \frac{1}{2}\gamma_{xy} \\ \frac{1}{2}\gamma_{xy} & \varepsilon_y \end{pmatrix}}_{\boldsymbol{\varepsilon}\;\text{(symmetric strain tensor)}} + \underbrace{\begin{pmatrix} 0 & -\omega_z \\ +\omega_z & 0 \end{pmatrix}}_{\boldsymbol{\omega}\;\text{(rigid rotation)}},$$

where $\omega_z = \frac{1}{2}(v_x - u_y)$ is infinitesimal rigid-body spin. Pure rigid rotation leaves fiber lengths and inter-fiber angles invariant, so only the symmetric second-order tensor $\boldsymbol{\varepsilon}$—whose off-diagonal component is $\varepsilon_{xy} = \gamma_{xy}/2$—obeys the orthogonal tensor rotation rule $\boldsymbol{\varepsilon}' = \mathbf{Q}\boldsymbol{\varepsilon}\mathbf{Q}^T$ identically to Cauchy stress $\boldsymbol{\sigma}' = \mathbf{Q}\boldsymbol{\sigma}\mathbf{Q}^T$. Consequently, Mohr's strain circle must use ordinate $\gamma_{x'y'}/2$ to remain a true circle of invariant radius $R_\varepsilon$.

### B. Exact Matrix Inversion of Rectangular and Equiangular Delta Rosettes

Evaluating $\varepsilon(\theta_k) = \varepsilon_x\cos^2\theta_k + \varepsilon_y\sin^2\theta_k + \gamma_{xy}\sin\theta_k\cos\theta_k$ along three distinct gauge angles $(\theta_1, \theta_2, \theta_3)$ generates the $3 \times 3$ linear calibration system $\mathbf{A}\,\mathbf{e} = \mathbf{m}$, where $\mathbf{e} = [\varepsilon_x, \varepsilon_y, \gamma_{xy}]^T$ and $\mathbf{m} = [\varepsilon(\theta_1), \varepsilon(\theta_2), \varepsilon(\theta_3)]^T$.

1. **Rectangular rosette ($\theta = 0^\circ, 45^\circ, 90^\circ$):** Since $\cos^2 45^\circ = \sin^2 45^\circ = \sin 45^\circ\cos 45^\circ = \frac{1}{2}$,
   $$\begin{pmatrix} 1 & 0 & 0 \\ \frac{1}{2} & \frac{1}{2} & \frac{1}{2} \\ 0 & 1 & 0 \end{pmatrix}\begin{pmatrix} \varepsilon_x \\ \varepsilon_y \\ \gamma_{xy} \end{pmatrix} = \begin{pmatrix} \varepsilon_0 \\ \varepsilon_{45} \\ \varepsilon_{90} \end{pmatrix} \implies \begin{pmatrix} \varepsilon_x \\ \varepsilon_y \\ \gamma_{xy} \end{pmatrix} = \begin{pmatrix} 1 & 0 & 0 \\ 0 & 0 & 1 \\ -1 & 2 & -1 \end{pmatrix}\begin{pmatrix} \varepsilon_0 \\ \varepsilon_{45} \\ \varepsilon_{90} \end{pmatrix}.$$
   Notice that independent gauge noise $\sigma_m$ propagates into shear strain with standard deviation $\sigma_{\gamma} = \sqrt{1^2 + 2^2 + 1^2}\,\sigma_m = \sqrt{6}\,\sigma_m \approx 2.45\,\sigma_m$.
2. **Equiangular delta rosette ($\theta = 0^\circ, 60^\circ, 120^\circ$):** With $\cos 60^\circ = \frac{1}{2}$, $\sin 60^\circ = \frac{\sqrt{3}}{2}$, $\cos 120^\circ = -\frac{1}{2}$, and $\sin 120^\circ = \frac{\sqrt{3}}{2}$,
   $$\begin{pmatrix} 1 & 0 & 0 \\ \frac{1}{4} & \frac{3}{4} & \frac{\sqrt{3}}{4} \\ \frac{1}{4} & \frac{3}{4} & -\frac{\sqrt{3}}{4} \end{pmatrix}\begin{pmatrix} \varepsilon_x \\ \varepsilon_y \\ \gamma_{xy} \end{pmatrix} = \begin{pmatrix} \varepsilon_0 \\ \varepsilon_{60} \\ \varepsilon_{120} \end{pmatrix}.$$
   Adding rows 2 and 3 eliminates $\gamma_{xy}$ directly: $\frac{1}{2}\varepsilon_0 + \frac{3}{2}\varepsilon_y = \varepsilon_{60} + \varepsilon_{120} \implies \varepsilon_y = \frac{2(\varepsilon_{60} + \varepsilon_{120}) - \varepsilon_0}{3}$. Subtracting row 3 from row 2 isolates shear: $\frac{\sqrt{3}}{2}\gamma_{xy} = \varepsilon_{60} - \varepsilon_{120} \implies \gamma_{xy} = \frac{2}{\sqrt{3}}(\varepsilon_{60} - \varepsilon_{120})$. Noise propagation into shear drops to $\sigma_\gamma = \sqrt{8/3}\,\sigma_m \approx 1.63\,\sigma_m$—a $33\%$ tighter variance than the rectangular layout!

### C. Plane-Stress Out-of-Plane Poisson Strain and Thermal-Drift Invariance Proof

At a free exterior surface ($\sigma_z = 0$), 3D isotropic Hooke's law reads $\varepsilon_x = \frac{1}{E}(\sigma_x - \nu\sigma_y)$, $\varepsilon_y = \frac{1}{E}(\sigma_y - \nu\sigma_x)$, and $\varepsilon_z = -\frac{\nu}{E}(\sigma_x + \sigma_y)$. Adding the first two equations eliminates the difference terms immediately:

$$\varepsilon_x + \varepsilon_y = \frac{1 - \nu}{E}\left(\sigma_x + \sigma_y\right) \implies \frac{\sigma_x + \sigma_y}{E} = \frac{\varepsilon_x + \varepsilon_y}{1 - \nu}.$$

Substituting this sum directly into the third equation proves the exact plane-stress out-of-plane thickness strain in terms of measured surface strains alone (no Young's modulus $E$ needed!):

$$\varepsilon_z = -\frac{\nu}{1 - \nu}\left(\varepsilon_x + \varepsilon_y\right) = -\frac{\nu}{1 - \nu}\left(\varepsilon_1 + \varepsilon_2\right).$$

Solving the $2 \times 2$ in-plane system for $(\sigma_x, \sigma_y)$ yields $\sigma_x = \frac{E}{1 - \nu^2}(\varepsilon_x + \nu\varepsilon_y)$ and $\sigma_y = \frac{E}{1 - \nu^2}(\varepsilon_y + \nu\varepsilon_x)$. Contrast this with **plane strain** ($\varepsilon_z = 0$), where $\sigma_z = \nu(\sigma_x + \sigma_y)$ replaces $1 - \nu^2$ with the stiffer denominator $(1 + \nu)(1 - 2\nu)$ via $\sigma_x = \frac{E}{(1+\nu)(1-2\nu)}[(1 - \nu)\varepsilon_x + \nu\varepsilon_y]$. At $\nu = 0.30$ under equal biaxial strain ($\varepsilon_1 = \varepsilon_2$), plane strain produces $\frac{1}{1 - 2\nu} / \frac{1}{1 - \nu} = \frac{0.70}{0.40} = 1.75$ times larger in-plane stress than plane stress!

Finally, examine uniform temperature drift $\Delta T$ adding isotropic apparent thermal strain $\varepsilon_{\text{th}} = \alpha_{\text{eff}}\Delta T$ identically to every gauge: $\varepsilon_k^{\text{meas}} = \varepsilon_k^{\text{mech}} + \varepsilon_{\text{th}}$. Substituting into the rectangular or delta formulas shows:

$$\varepsilon_{\text{avg}}^{\text{meas}} = \varepsilon_{\text{avg}}^{\text{mech}} + \varepsilon_{\text{th}}, \qquad \gamma_{xy}^{\text{meas}} = \gamma_{xy}^{\text{mech}}, \qquad R_\varepsilon^{\text{meas}} = R_\varepsilon^{\text{mech}}.$$

Thermal drift translates Mohr's strain circle rigidly along the horizontal axis without distorting its radius or principal orientation, biasing inferred hydrostatic stress by $\Delta\sigma = \frac{E}{1 - \nu}\varepsilon_{\text{th}}$ unless removed by an unstressed dummy compensation gauge!

## 5. Quantitative Scaling & Regime Comparison

| Rosette / Constitutive Setting | Calibration / Stiffness Formula | Noise or Error Amplification | Diagnostic Check |
| --- | --- | --- | --- |
| Rectangular $0^\circ/45^\circ/90^\circ$ | $\gamma_{xy} = 2\varepsilon_{45} - (\varepsilon_0 + \varepsilon_{90})$ | $\sigma_\gamma = \sqrt{6}\,\sigma_m \approx 2.45\,\sigma_m$ | Add $135^\circ$ gauge: $\varepsilon_0 + \varepsilon_{90} = \varepsilon_{45} + \varepsilon_{135}$ |
| Equiangular delta $0^\circ/60^\circ/120^\circ$ | $\gamma_{xy} = \frac{2}{\sqrt{3}}(\varepsilon_{60} - \varepsilon_{120})$ | $\sigma_\gamma = \sqrt{8/3}\,\sigma_m \approx 1.63\,\sigma_m$ (isotropic noise) | Best conditioning when principal angle is unknown |
| Plane stress ($\sigma_z = 0$) | $\sigma_1 = \frac{E}{1-\nu^2}(\varepsilon_1 + \nu\varepsilon_2)$ | $\varepsilon_z = -\frac{\nu}{1-\nu}(\varepsilon_1 + \varepsilon_2) \neq 0$ | Applies on all traction-free exterior gauge surfaces |
| Plane strain ($\varepsilon_z = 0$) | $\sigma_1 = \frac{E[(1-\nu)\varepsilon_1 + \nu\varepsilon_2]}{(1+\nu)(1-2\nu)}$ | Stiffer by $16\text{–}75\%$ vs. plane stress at $\nu = 0.30$ | Applies inside constrained thick bodies / crack fronts |
| Uncompensated thermal shift $\Delta T$ | $\Delta\sigma_1 = \Delta\sigma_2 = \frac{E}{1-\nu}\alpha\Delta T$ | $+1\text{ K}$ drift in steel fakes $+3.4\text{ MPa}$ stress! | Half-bridge unstressed dummy gauge cancels $\varepsilon_{\text{th}}$ |

## 6. Worked Example: Equiangular Delta Rosette Stress Recovery

An equiangular $0^\circ/60^\circ/120^\circ$ rosette bonded to a traction-free steel surface ($E = 200.0\text{ GPa}$, $\nu = 0.30$) registers $\varepsilon_0 = +480\;\mu\varepsilon$, $\varepsilon_{60} = +150\;\mu\varepsilon$, and $\varepsilon_{120} = -210\;\mu\varepsilon$:

1. **Cartesian strain tensor:**
   $$\varepsilon_x = 480\;\mu\varepsilon, \qquad \varepsilon_y = \frac{2(150 - 210) - 480}{3} = -200\;\mu\varepsilon, \qquad \gamma_{xy} = \frac{2}{\sqrt{3}}(150 + 210) = +415.69\;\mu\varepsilon.$$
2. **Principal in-plane strains:** $\varepsilon_{\text{avg}} = \frac{480 - 200}{2} = +140\;\mu\varepsilon$ (matching $\frac{480 + 150 - 210}{3} = 140\;\mu\varepsilon$) and $R_\varepsilon = \sqrt{340^2 + 207.85^2} = 398.50\;\mu\varepsilon$, giving $\varepsilon_1 = +538.50\;\mu\varepsilon$ and $\varepsilon_2 = -258.50\;\mu\varepsilon$.
3. **Principal stresses and out-of-plane contraction (plane stress, $\sigma_z = 0$):**
   $$\sigma_1 = \frac{200{,}000}{1 - 0.09}\left(538.50 + 0.30(-258.50)\right) \times 10^{-6} = +101.31\text{ MPa},$$
   $$\sigma_2 = \frac{200{,}000}{0.91}\left(-258.50 + 0.30(538.50)\right) \times 10^{-6} = -21.31\text{ MPa}, \qquad \varepsilon_z = -\frac{0.30}{0.70}(280) = -120.0\;\mu\varepsilon.$$

## 7. Model Breakdown & Experimental Confounders

1. **Thermal apparent strain and Wheatstone bridge drift:** Resistance gauges exhibit thermal output from both substrate thermal expansion ($\alpha_{\text{sub}}$) and wire resistivity temperature coefficient; uncompensated $5\text{ K}$ drift introduces $\sim 17\text{ MPa}$ of spurious hydrostatic stress in steel while leaving $\gamma_{xy}$ completely unchanged.
2. **Transverse sensitivity ($K_t$) of foil end-loops:** The U-shaped turnarounds at the ends of a meandering metal-foil grid pick up a small fraction ($K_t \approx 0.5\text{–}3\%$) of strain perpendicular to the nominal gauge axis, requiring matrix cross-axis correction whenever $|\varepsilon_\perp / \varepsilon_\parallel| \gg 1$.
3. **Finite gauge-grid averaging across steep gradients:** Bonded rosettes span $2\text{–}6\text{ mm}$ and average strain spatially; placed near sharp fillets, holes, or weld toes where stress varies sharply over $< 2\text{ mm}$, they systematically underreport true peak notch strain.
4. **Angular misalignment and missing-channel fabrication:** Even a $2^\circ$ rosette bonding misalignment rotates shear into normal channels near steep principal gradients, and zero-filling a dead $45^\circ$ gauge channel fabricates non-physical shear strain $\gamma_{xy} = -(\varepsilon_0 + \varepsilon_{90})$—missing channels must always remain blank.

All rosette readings, moduli, and stress conversions here are synthetic instructional models and imply no ASTM test qualification, sensor calibration certificate, or structural sign-off.
