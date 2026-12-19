# Static Failure Theories: Distortion Energy, Maximum Shear, and Brittle Coulomb-Mohr

**Course:** Mechanical Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE licensure claim or material-qualification guarantee.

## 1. Why Uniaxial Yield Tests Require Multi-Axial Failure Criteria

Standard tensile testing measures a single scalar yield strength $S_y$ under uniaxial tension ($\sigma_1 = \sigma$, $\sigma_2 = \sigma_3 = 0$). Yet machine components routinely experience combined bending, torsion, internal pressure, and contact compression. Hydrostatic pressure alone ($\sigma_1 = \sigma_2 = \sigma_3 = -p$) produces negligible plastic flow in dense crystalline metals because slip occurs along crystallographic planes driven by *deviatoric* shear rather than volumetric dilation.

## 2. Ductile Yielding: Tresca (MSS) and von Mises (Distortion Energy)

Two classic yield criteria govern isotropic ductile metals with symmetric tensile and compressive yield strength ($S_{yt} \approx S_{yc} = S_y$):

1. **Maximum Shear Stress Theory (Tresca):** Yielding begins when the absolute maximum shear stress reaches the maximum shear stress at uniaxial tensile yield ($S_y / 2$). Ordering the three principal stresses $\sigma_1 \ge \sigma_2 \ge \sigma_3$ (including $\sigma_3 = 0$ on free surfaces):
   $$\sigma_1 - \sigma_3 = \frac{S_y}{n_{\text{Tr}}} \implies n_{\text{Tr}} = \frac{S_y}{\sigma_1 - \sigma_3}.$$
   Under pure shear ($\sigma_1 = \tau, \sigma_2 = 0, \sigma_3 = -\tau$), Tresca predicts shear yield at $S_{sy} = 0.500\,S_y$.

2. **Distortion Energy Theory (von Mises):** Yielding begins when the elastic distortional strain energy per unit volume reaches that at uniaxial tensile yield. In terms of principal stresses or planar Cartesian components ($\sigma_z = 0$):
   $$\sigma' = \sqrt{\frac{(\sigma_1 - \sigma_2)^2 + (\sigma_2 - \sigma_3)^2 + (\sigma_3 - \sigma_1)^2}{2}} = \sqrt{\sigma_x^2 - \sigma_x\sigma_y + \sigma_y^2 + 3\tau_{xy}^2}, \qquad n_{\text{vM}} = \frac{S_y}{\sigma'}.$$
   Under pure shear ($\sigma_x = \sigma_y = 0$), $\sigma' = \sqrt{3}\,\tau$, predicting shear yield at $S_{sy} = S_y / \sqrt{3} \approx 0.577\,S_y$—a $15.5\%$ higher capacity than Tresca that aligns closely with experimental ductile metal data. Consequently, Tresca forms an inscribed hexagon inside the smooth von Mises ellipse and is always equal to or more conservative than von Mises ($n_{\text{Tr}} \le n_{\text{vM}}$).

## 3. Brittle Fracture Criteria: Rankine, Coulomb-Mohr, and Modified Mohr

Brittle materials such as gray cast iron, ceramics, and unannealed tool steels exhibit fracture strains below $0.05$, fail by cleavage or shear-crushing without gross plastic redistribution, and possess compressive ultimate strengths $S_{uc}$ substantially larger than tensile ultimate strengths $S_{ut}$. Ordering $\sigma_1 \ge \sigma_2 \ge \sigma_3$:

- **Brittle Coulomb-Mohr (BCM):** Linearly interpolates between pure tensile failure ($\sigma_1 = S_{ut}$) and pure compressive failure ($\sigma_3 = -S_{uc}$). When $\sigma_1 \ge 0 \ge \sigma_3$:
  $$\frac{\sigma_1}{S_{ut}} - \frac{\sigma_3}{S_{uc}} = \frac{1}{n_{\text{CM}}}.$$
  When all principal stresses are tensile ($\sigma_3 \ge 0$), $n_{\text{CM}} = S_{ut}/\sigma_1$; when all are compressive ($\sigma_1 \le 0$), $n_{\text{CM}} = -S_{uc}/\sigma_3$.
- **Modified Mohr (MM):** Improves accuracy in the fourth quadrant ($\sigma_1 > 0 > \sigma_3$) by keeping $n = S_{ut}/\sigma_1$ when $|\sigma_3 / \sigma_1| \le 1$, and transitioning smoothly toward $-S_{uc}$ for larger compressive ratios.

## 4. Worked Example: Comparing von Mises and Tresca on a Ductile Shaft

Suppose a ductile steel shaft ($S_y = 350\text{ MPa}$) experiences $\sigma_x = 140\text{ MPa}$, $\sigma_y = 0$, and $\tau_{xy} = 70.0\text{ MPa}$:

1. **von Mises:** $\sigma' = \sqrt{140^2 + 3(70.0)^2} = \sqrt{19{,}600 + 14{,}700} = 185.20\text{ MPa}$, giving $n_{\text{vM}} = 350 / 185.20 = 1.890$.
2. **Principal stresses:** $\sigma_{1,2} = 70.0 \pm \sqrt{70.0^2 + 70.0^2} = 70.0 \pm 98.995$, so $\sigma_1 = 168.995\text{ MPa}$ and $\sigma_3 = -28.995\text{ MPa}$ (with $\sigma_2 = 0$).
3. **Tresca:** $\sigma_1 - \sigma_3 = 197.99\text{ MPa}$, giving $n_{\text{Tr}} = 350 / 197.99 = 1.768$. Here $n_{\text{vM}} / n_{\text{Tr}} = 1.069$, confirming Tresca's conservative margin.

## 5. Model Assumptions and Scope Boundaries

Static yield theories assume slow monotonic loading at ambient temperature without pre-existing sharp cracks (addressed by LEFM) or cyclic fatigue damage. Brittle asymmetry criteria assume isotropic flaw statistics rather than oriented composite laminates. All parameters are synthetic instructional values and do not certify hardware or substitute for licensed engineering sign-off.
