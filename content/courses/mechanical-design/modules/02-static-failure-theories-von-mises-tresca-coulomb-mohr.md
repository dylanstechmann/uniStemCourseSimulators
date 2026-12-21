# Static Failure Theories: Distortion Energy, Maximum Shear, and Brittle Coulomb-Mohr

**Course:** Mechanical Design (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE licensure claim or material-qualification guarantee.

## 1. Why Uniaxial Yield Tests Require Multi-Axial Failure Criteria

Standard laboratory tensile testing measures a single scalar yield strength $S_y$ (or brittle ultimate strengths $S_{ut}$ and $S_{uc}$) under simple uniaxial loading ($\sigma_1 = \sigma$, $\sigma_2 = \sigma_3 = 0$). Real machine components—rotating shafts, pressurized cylinders, shrink-fit hubs, and cast housings—experience combined bending, torsion, biaxial tension, and triaxial contact compression. Experimental studies on dense crystalline metals show that pure hydrostatic pressure ($\sigma_1 = \sigma_2 = \sigma_3 = -p$) produces negligible plastic flow even at gigapascal pressures, because crystallographic slip is driven by deviatoric shear rather than volumetric dilation.

## 2. Ductile Yielding: Tresca (MSS) and von Mises (Distortion Energy)

Two foundational yield criteria govern isotropic ductile metals with nearly equal tensile and compressive yield strengths ($S_{yt} \approx S_{yc} = S_y$ and fracture elongation $\varepsilon_f \ge 0.05$):

1. **Maximum Shear Stress Theory (Tresca):** Yielding initiates when the 3D absolute maximum shear stress reaches the maximum shear stress at uniaxial yield ($S_y / 2$). Ordering all three principal stresses $\sigma_1 \ge \sigma_2 \ge \sigma_3$ (including $\sigma_3 = 0$ on free surfaces):
   $$\sigma_1 - \sigma_3 = \frac{S_y}{n_{\text{Tr}}} \implies n_{\text{Tr}} = \frac{S_y}{\sigma_1 - \sigma_3}.$$
   Under pure shear ($\sigma_1 = \tau, \sigma_2 = 0, \sigma_3 = -\tau$), Tresca predicts shear yield at $S_{sy} = 0.500\,S_y$.
2. **Distortion Energy Theory (von Mises):** Yielding begins when the elastic distortional strain energy density reaches that at uniaxial tensile yield:
   $$\sigma' = \sqrt{\frac{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2}} = \sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2}, \qquad n_{\text{vM}} = \frac{S_y}{\sigma'}.$$
   Under pure shear, $\sigma' = \sqrt{3}\,\tau$, giving $S_{sy} = S_y / \sqrt{3} \approx 0.5774\,S_y$, which matches experimental ductile metal torsion data closely.

## 3. Brittle Fracture Criteria: Rankine, Coulomb-Mohr, and Modified Mohr

Brittle solids—gray cast iron, technical ceramics, glass, and unannealed tool steels ($\varepsilon_f < 0.05$)—cleave abruptly along tension-opened flaws without bulk plastic redistribution and resist compression far more strongly than tension ($S_{uc} \gg S_{ut}$, typically $S_{uc} / S_{ut} \approx 2.5\text{–}4.5$ for cast iron). Ordering $\sigma_1 \ge \sigma_2 \ge \sigma_3$:

- **Maximum Normal Stress (Rankine):** Predicts failure at $\sigma_1 = S_{ut}$ or $\sigma_3 = -S_{uc}$, ignoring shear interaction in the tension–compression fourth quadrant and thus often proving non-conservative for combined tension–torsion.
- **Brittle Coulomb-Mohr (BCM):** Connects uniaxial tension $(\sigma_1 = S_{ut})$ and compression $(\sigma_3 = -S_{uc})$ linearly across the fourth quadrant ($\sigma_1 \ge 0 \ge \sigma_3$):
  $$\frac{\sigma_1}{S_{ut}} - \frac{\sigma_3}{S_{uc}} = \frac{1}{n_{\text{CM}}}.$$
- **Modified Mohr (MM):** Refines BCM in the fourth quadrant to match cast-iron biaxial test data by keeping $n_{\text{MM}} = S_{ut} / \sigma_1$ whenever $|\sigma_3 / \sigma_1| \le 1$, and sloping linearly toward $-S_{uc}$ once $\sigma_3 / \sigma_1 < -1$.

## 4. First-Principles Derivation

### A. Elastic Strain-Energy Split and von Mises Yield Surface ($\sigma' = \sqrt{3J_2}$)

For a linear-elastic isotropic solid with Young's modulus $E$ and Poisson's ratio $\nu$, total strain energy density $u = \frac{1}{2}(\sigma_1\varepsilon_1 + \sigma_2\varepsilon_2 + \sigma_3\varepsilon_3)$ is obtained by substituting generalized Hooke's law $\varepsilon_1 = \frac{1}{E}\left[\sigma_1 - \nu(\sigma_2 + \sigma_3)\right]$ (and cyclic permutations):

$$u = \frac{1}{2E}\left[\sigma_1^2 + \sigma_2^2 + \sigma_3^2 - 2\nu(\sigma_1\sigma_2 + \sigma_2\sigma_3 + \sigma_3\sigma_1)\right].$$

Now decompose stress into hydrostatic $\sigma_m = \frac{1}{3}(\sigma_1 + \sigma_2 + \sigma_3)$ and deviatoric parts $s_k = \sigma_k - \sigma_m$. Volumetric dilatation $\varepsilon_v = \varepsilon_1 + \varepsilon_2 + \varepsilon_3 = \frac{1 - 2\nu}{E}(\sigma_1 + \sigma_2 + \sigma_3) = \frac{3(1 - 2\nu)}{E}\sigma_m$ stores purely **volumetric strain energy** $u_v$:

$$u_v = \frac{1}{2}\,\sigma_m\,\varepsilon_v = \frac{1 - 2\nu}{6E}(\sigma_1 + \sigma_2 + \sigma_3)^2 = \frac{1 - 2\nu}{6E}\left(\sigma_1^2 + \sigma_2^2 + \sigma_3^2 + 2\sigma_1\sigma_2 + 2\sigma_2\sigma_3 + 2\sigma_3\sigma_1\right).$$

Subtracting $u_v$ from $u$ eliminates all hydrostatic coupling and isolates the **distortional strain energy density** $u_d = u - u_v$:

$$u_d = \frac{1 + \nu}{3E}\left(\sigma_1^2 + \sigma_2^2 + \sigma_3^2 - \sigma_1\sigma_2 - \sigma_2\sigma_3 - \sigma_3\sigma_1\right) = \frac{1 + \nu}{6E}\left\{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\right\}.$$

Recognizing $J_2 = \frac{1}{6}\{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2\}$ from Module 1 reveals the compact invariant relation:

$$u_d = \frac{1 + \nu}{E}\,J_2 = \frac{1}{2G}\,J_2,$$

where $G = \frac{E}{2(1+\nu)}$ is the shear modulus. At uniaxial tensile yield ($\sigma_1 = S_y, \sigma_2 = \sigma_3 = 0$), $J_{2,y} = \frac{1}{3}S_y^2$ and $u_{d,y} = \frac{1+\nu}{3E}S_y^2$. Equating $u_d = u_{d,y}$ gives $3J_2 = S_y^2$, defining the **von Mises equivalent stress**:

$$\sigma' = \sqrt{3\,J_2} = \frac{3}{\sqrt{2}}\,\tau_{\text{oct}} = S_y.$$

In 3D principal stress space, $\sigma' = S_y$ forms an infinite circular cylinder of radius $\sqrt{2/3}\,S_y$ aligned along the hydrostatic axis $\sigma_1 = \sigma_2 = \sigma_3$; intersecting this cylinder with the plane-stress slice $\sigma_3 = 0$ produces the classic inclined ellipse $\sigma_1^2 - \sigma_1\sigma_2 + \sigma_2^2 = S_y^2$.

### B. Exact Proof of the Maximum $15.5\%$ Divergence Between von Mises and Tresca

To bound the ratio $n_{\text{vM}} / n_{\text{Tr}} = (\sigma_1 - \sigma_3) / \sigma'$ over every possible 3D stress state, order $\sigma_1 \ge \sigma_2 \ge \sigma_3$ and introduce the dimensionless **Lode parameter** $\alpha = \frac{\sigma_2 - \sigma_3}{\sigma_1 - \sigma_3} \in [0, 1]$ (provided $\sigma_1 > \sigma_3$). Then $\sigma_1 - \sigma_2 = (1 - \alpha)(\sigma_1 - \sigma_3)$ and $\sigma_2 - \sigma_3 = \alpha(\sigma_1 - \sigma_3)$. Substituting directly into $\sigma'$ gives:

$$\sigma' = (\sigma_1 - \sigma_3)\sqrt{\frac{(1 - \alpha)^2 + \alpha^2 + 1}{2}} = (\sigma_1 - \sigma_3)\sqrt{1 - \alpha + \alpha^2}.$$

Therefore, the exact safety-factor ratio across all 3D stress states is purely a function of $\alpha$:

$$\frac{n_{\text{vM}}}{n_{\text{Tr}}} = \frac{\sigma_1 - \sigma_3}{\sigma'} = \frac{1}{\sqrt{1 - \alpha + \alpha^2}}.$$

Completing the square yields $1 - \alpha + \alpha^2 = \left(\alpha - \frac{1}{2}\right)^2 + \frac{3}{4}$. On $\alpha \in [0, 1]$:
- The **maximum** of $1 - \alpha + \alpha^2$ is $1$, attained at the endpoints $\alpha = 0$ (uniaxial tension $\sigma_2 = \sigma_3$) and $\alpha = 1$ (uniaxial compression or equal-biaxial tension $\sigma_1 = \sigma_2$), where $n_{\text{vM}} / n_{\text{Tr}} = 1.000$—proving the Tresca hexagon vertices touch the von Mises ellipse exactly at all six uniaxial and equal-biaxial states.
- The **minimum** of $1 - \alpha + \alpha^2$ is $3/4$, attained uniquely at $\alpha = \frac{1}{2}$ (pure shear plus any hydrostatic shift, $\sigma_2 = \frac{\sigma_1 + \sigma_3}{2}$), where:
  $$\max\!\left(\frac{n_{\text{vM}}}{n_{\text{Tr}}}\right) = \frac{1}{\sqrt{3/4}} = \frac{2}{\sqrt{3}} \approx 1.1547.$$

This proves rigorously that Tresca is always conservative relative to von Mises ($1 \le n_{\text{vM}} / n_{\text{Tr}} \le 1.1547$) and can never diverge from von Mises by more than $15.47\%$.

### C. Brittle Coulomb-Mohr and Modified-Mohr Asymmetric Envelopes

Mohr's internal-friction fracture hypothesis states that brittle failure occurs whenever the largest principal Mohr circle touches an outer failure envelope constructed as the common linear tangent to the uniaxial tension circle (center $S_{ut}/2$, radius $S_{ut}/2$) and the uniaxial compression circle (center $-S_{uc}/2$, radius $S_{uc}/2$). Let a tangent line inclined at internal-friction angle $\phi$ intersect the $\sigma$-axis at $\sigma_0 > 0$. By right-triangle similarity for the tension circle, compression circle, and any critical general circle of center $C = (\sigma_1 + \sigma_3)/2$ and radius $R = (\sigma_1 - \sigma_3)/2$:

$$\sin\phi = \frac{S_{ut}/2}{\sigma_0 - S_{ut}/2} = \frac{S_{uc}/2}{\sigma_0 + S_{uc}/2} = \frac{(\sigma_1 - \sigma_3)/2}{\sigma_0 - (\sigma_1 + \sigma_3)/2}.$$

Equating the first two fractions solves for the intercept $\sigma_0 = \frac{S_{ut} S_{uc}}{S_{uc} - S_{ut}}$ and internal-friction angle $\sin\phi = \frac{S_{uc} - S_{ut}}{S_{uc} + S_{ut}}$. Substituting $\sigma_0$ and $\sin\phi$ into the third equality and simplifying eliminates both $\phi$ and $\sigma_0$:

$$\frac{\sigma_1 - \sigma_3}{2}\,\frac{S_{uc} + S_{ut}}{S_{uc} - S_{ut}} = \frac{S_{ut} S_{uc}}{S_{uc} - S_{ut}} - \frac{\sigma_1 + \sigma_3}{2} \implies S_{uc}\sigma_1 - S_{ut}\sigma_3 = S_{ut} S_{uc} \implies \frac{\sigma_1}{S_{ut}} - \frac{\sigma_3}{S_{uc}} = 1.$$

Introducing safety factor $n_{\text{CM}}$ yields $\frac{\sigma_1}{S_{ut}} - \frac{\sigma_3}{S_{uc}} = \frac{1}{n_{\text{CM}}}$ for $\sigma_1 \ge 0 \ge \sigma_3$. Because real gray cast-iron torsion tests ($\sigma_3 = -\sigma_1$) fracture near $\sigma_1 \approx S_{ut}$ rather than the lower BCM intercept $\frac{S_{ut} S_{uc}}{S_{ut} + S_{uc}}$, the **Modified Mohr (MM)** criterion shifts the corner point horizontally from $(S_{ut}, 0)$ to $(S_{ut}, -S_{ut})$ and draws a straight line from $(S_{ut}, -S_{ut})$ to $(0, -S_{uc})$:

$$\frac{S_{uc} - S_{ut}}{S_{uc}\,S_{ut}}\,\sigma_1 - \frac{\sigma_3}{S_{uc}} = \frac{1}{n_{\text{MM}}} \qquad \left(\text{for } \sigma_1 > 0 > \sigma_3 \text{ and } \left|\frac{\sigma_3}{\sigma_1}\right| > 1\right),$$

while retaining $n_{\text{MM}} = S_{ut} / \sigma_1$ whenever $|\sigma_3 / \sigma_1| \le 1$.

## 5. Quantitative Scaling & Regime Comparison

| Failure Criterion | Material Class | Governing Yield / Fracture Surface | Pure Torsion Capacity ($\sigma_1 = -\sigma_3 = \tau$) | Conservatism vs. Test Data |
| --- | --- | --- | --- | --- |
| Distortion Energy (von Mises) | Isotropic ductile ($\varepsilon_f \ge 0.05$) | $\sqrt{3J_2} = S_y / n_{\text{vM}}$ | $S_{sy} = S_y / \sqrt{3} \approx 0.577\,S_y$ | Best mean fit to ductile metals |
| Maximum Shear (Tresca) | Isotropic ductile | $\sigma_1 - \sigma_3 = S_y / n_{\text{Tr}}$ | $S_{sy} = 0.500\,S_y$ | Always conservative ($0\text{–}15.5\%$ below vM) |
| Rankine (Max Normal) | Ideal cleavage brittle | $\max(\sigma_1/S_{ut}, -\sigma_3/S_{uc}) = 1/n$ | $\tau_f = S_{ut}$ | Non-conservative in 4th quadrant |
| Brittle Coulomb-Mohr (BCM) | Asymmetric brittle ($S_{uc} > S_{ut}$) | $\frac{\sigma_1}{S_{ut}} - \frac{\sigma_3}{S_{uc}} = \frac{1}{n_{\text{CM}}}$ | $\tau_f = \frac{S_{ut} S_{uc}}{S_{ut} + S_{uc}}$ | Conservative lower bound for cast iron |
| Modified Mohr (MM) | Asymmetric brittle (cast iron) | $\frac{S_{uc} - S_{ut}}{S_{uc}S_{ut}}\sigma_1 - \frac{\sigma_3}{S_{uc}} = \frac{1}{n_{\text{MM}}}$ ($|\sigma_3/\sigma_1| > 1$) | $\tau_f = S_{ut}$ | Closest match to brittle biaxial data |

## 6. Worked Example: Comparing von Mises, Tresca, and Modified Mohr

Suppose a ductile steel shaft ($S_y = 350\text{ MPa}$) experiences $\sigma_x = 140\text{ MPa}$, $\sigma_y = 0$, and $\tau_{xy} = 70.0\text{ MPa}$:

1. **von Mises:** $\sigma' = \sqrt{140^2 + 3(70.0)^2} = \sqrt{19{,}600 + 14{,}700} = 185.20\text{ MPa}$, yielding $n_{\text{vM}} = 350 / 185.20 = 1.890$.
2. **Principal stresses and Lode parameter:** $\sigma_{1,3} = 70.0 \pm \sqrt{70.0^2 + 70.0^2} = 70.0 \pm 98.995$, so $\sigma_1 = 169.00\text{ MPa}$, $\sigma_2 = 0$, $\sigma_3 = -29.00\text{ MPa}$, giving $\alpha = (0 - (-29.00))/197.99 = 0.1464$.
3. **Tresca and exact ratio check:** $\sigma_1 - \sigma_3 = 197.99\text{ MPa}$, giving $n_{\text{Tr}} = 350 / 197.99 = 1.768$. Note $n_{\text{vM}} / n_{\text{Tr}} = 1.069 = (1 - 0.1464 + 0.1464^2)^{-1/2}$, matching our closed-form Lode proof.

Separately, for a brittle gray iron block ($S_{ut} = 220\text{ MPa}, S_{uc} = 770\text{ MPa}$) under $\sigma_1 = 80.0\text{ MPa}, \sigma_2 = 0, \sigma_3 = -280\text{ MPa}$ ($|\sigma_3/\sigma_1| = 3.5 > 1$), BCM gives $n_{\text{CM}} = (80/220 + 280/770)^{-1} = 1.375$, whereas Modified Mohr gives $n_{\text{MM}} = \left[\frac{550}{770\times 220}(80) + \frac{280}{770}\right]^{-1} = 1.604$.

## 7. Model Breakdown & Field/Tribology Confounders

1. **Ductile-to-brittle transition temperature (DBTT) and high strain rate:** Body-centered cubic ferritic steels can transition from ductile von Mises yielding to brittle cleavage below transition temperatures or under impact shock rates, invalidating static ductile criteria.
2. **Anisotropy and texture from rolling or additive manufacturing:** Cold-rolled sheet, forged shafts, and laser-sintered parts display directional yield strengths (Hill quadratic anisotropy) and tension–compression asymmetry (strength-differential effect) not captured by isotropic $J_2$ theory.
3. **High hydrostatic tension (triaxiality) void coalescence:** While hydrostatic *compression* suppresses slip failure, severe triaxial *tension* ahead of deep blunt notches accelerates microvoid growth (Gurson–Tvergaard–Needleman damage) at lower equivalent stresses than von Mises predicts.
4. **Pre-existing sharp flaws and cyclic loading:** Static yield criteria ignore atomically sharp cracks (governed by LEFM in Module 3) and cyclic microcrack nucleation far below $S_y$ (Modules 4–5).

All material strengths and stress states are original synthetic instructional values and do not certify hardware or substitute for licensed engineering sign-off.
