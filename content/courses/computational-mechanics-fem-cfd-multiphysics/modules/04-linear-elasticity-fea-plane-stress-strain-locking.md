# Linear Elasticity FEA, Plane Stress/Strain, Stress Recovery & Shear/Volumetric Locking Diagnostics

## Learning aims

Two-dimensional solid mechanics simulations power the vast majority of structural screening studies—from thin sheet-metal brackets and cooling-channel roofs to thick pressurized cylinders and elastomeric O-ring seals. Yet blindly selecting a 2D constitutive reduction (plane stress versus plane strain), plotting color-smoothed nodal von Mises contours without inspecting inter-element stress jumps, or meshing slender bending members and near-incompressible elastomers with full-integration linear quadrilaterals (Q4) can under-predict true deflection by **over $90\%$** or generate wild hydrostatic pressure oscillations! Understanding *why* displacement-based linear finite elements suffer **parasitic shear locking** and **volumetric locking**—and how to diagnose and eliminate both artifacts quantitatively—separates disciplined computational mechanics from misleading rainbow contour plots.

Building directly on mechanics of materials (`mechanics-of-materials`) and Module 3's isoparametric Q4 formulation, this module derives the **plane stress** and **plane strain** elasticity matrices $\mathbf{D}$, assembles element stiffness $\mathbf{k}^{(e)} = t\int \mathbf{B}^T\mathbf{D}\mathbf{B}\,d\Omega$, computes **von Mises equivalent stress** and **Barlow superconvergent Gauss-point stress recovery**, proves the exact **Bathe–Hughes Q4 shear-locking deflection collapse formula**, quantifies **volumetric locking** as Poisson's ratio $\nu \to 0.5$, and establishes practical remedies via **Selective Reduced Integration (SRI)**, quadratic **Q8/Q9** elements, and **mixed $u$–$p$** formulations.

## Plane stress, plane strain, Voigt assembly, and superconvergent stress recovery

In 2D linear isotropic elasticity with Young's modulus $E$, Poisson's ratio $\nu$, and shear modulus $G = E / [2(1 + \nu)]$, organize the three in-plane strains and stresses in Voigt vector notation: $\boldsymbol{\varepsilon} = [\varepsilon_{xx}, \varepsilon_{yy}, \gamma_{xy}]^T$ (using engineering shear strain $\gamma_{xy} = \partial u/\partial y + \partial v/\partial x$) and $\boldsymbol{\sigma} = [\sigma_{xx}, \sigma_{yy}, \tau_{xy}]^T = \mathbf{D}\boldsymbol{\varepsilon}$. Two limiting 3D geometric reductions govern 2D FEA:

1. **Plane stress** ($\sigma_{zz} = \tau_{xz} = \tau_{yz} = 0$, valid for thin plates free to contract through thickness $t$):

$$
\mathbf{D}_{\mathrm{ps}} = \frac{E}{1 - \nu^2}\begin{bmatrix} 1 & \nu & 0 \\ \nu & 1 & 0 \\ 0 & 0 & \dfrac{1 - \nu}{2} \end{bmatrix}, \qquad \varepsilon_{zz} = -\frac{\nu}{1 - \nu}\left(\varepsilon_{xx} + \varepsilon_{yy}\right).
$$

2. **Plane strain** ($\varepsilon_{zz} = \gamma_{xz} = \gamma_{yz} = 0$, valid for long thick prisms, dams, or constrained channel walls prevented from expanding axially):

$$
\mathbf{D}_{\mathrm{pe}} = \frac{E}{(1 + \nu)(1 - 2\nu)}\begin{bmatrix} 1 - \nu & \nu & 0 \\ \nu & 1 - \nu & 0 \\ 0 & 0 & \dfrac{1 - 2\nu}{2} \end{bmatrix}, \qquad \sigma_{zz} = \nu\left(\sigma_{xx} + \sigma_{yy}\right).
$$

Notice immediately that the constrained axial stiffness entry $D_{11} = \dfrac{E(1 - \nu)}{(1 + \nu)(1 - 2\nu)}$ in plane strain is **strictly stiffer** than $E/(1 - \nu^2)$ in plane stress, and diverges to $+\infty$ as $\nu \to 0.5$! Assembling the $3 \times 8$ strain–displacement matrix $\mathbf{B}$ from physical shape-function derivatives gives the $8 \times 8$ element stiffness matrix:

$$
\mathbf{k}^{(e)} = t \int_{\Omega_e} \mathbf{B}^T\,\mathbf{D}\,\mathbf{B}\,d\Omega = t \sum_{a=1}^{n_\xi}\sum_{b=1}^{n_\eta} w_a\,w_b\,\mathbf{B}(\xi_a, \eta_b)^T\,\mathbf{D}\,\mathbf{B}(\xi_a, \eta_b)\,\det\mathbf{J}(\xi_a, \eta_b).
$$

Once global nodal displacements $\mathbf{U}$ are solved, ductile yield screening evaluates the **von Mises equivalent stress** $\sigma_{\mathrm{vM}}$. Under plane stress ($\sigma_{zz} = 0$):

$$
\sigma_{\mathrm{vM}} = \sqrt{\sigma_{xx}^2 - \sigma_{xx}\sigma_{yy} + \sigma_{yy}^2 + 3\,\tau_{xy}^2}.
$$

Under plane strain, remember that out-of-plane stress $\sigma_{zz} = \nu(\sigma_{xx} + \sigma_{yy}) \neq 0$ MUST be included in the full 3D von Mises expression $\sqrt{\frac{1}{2}[(\sigma_{xx}-\sigma_{yy})^2 + (\sigma_{yy}-\sigma_{zz})^2 + (\sigma_{zz}-\sigma_{xx})^2] + 3\tau_{xy}^2}$!

**Stress recovery and Barlow superconvergence:** Because continuous displacement fields $u_h \in C^0(\Omega)$ have discontinuous first derivatives across element boundaries, raw FEA stresses $\boldsymbol{\sigma}_h = \mathbf{D}\mathbf{B}\mathbf{u}^{(e)}$ jump across shared nodes! However, **Barlow's theorem** proves that stresses are **superconvergent** (one full order more accurate!) at specific interior **Gauss points**—the center $(0, 0)$ for Q4 and the $2 \times 2$ Gauss points for Q8! Post-processors extrapolate these Gauss-point stresses to nodes and average across adjacent elements (Zienkiewicz–Zhu patch recovery). Always inspect the **unaveraged element-to-element stress jump** before trusting averaged contour plots: large inter-element stress discontinuities directly flag an under-resolved mesh!

## Derivation: exact Q4 parasitic shear locking and near-incompressible volumetric locking

### 1. Exact Bathe–Hughes Q4 shear-locking deflection ratio in pure bending

Consider a rectangular Q4 element of physical length $2a$ (along $x \in [-a, a]$), height $2b$ (along $y \in [-b, b]$), aspect ratio $r_{\mathrm{AR}} = a / b$, and unit thickness subjected to a pure bending moment $M$ producing constant curvature $\kappa$.

- **Exact Euler–Bernoulli / plane-stress beam solution:** Axial and transverse displacements are $u_{\mathrm{ex}} = -\kappa x y$ and $v_{\mathrm{ex}} = \frac{1}{2}\kappa(x^2 + \nu y^2)$, yielding pure axial bending strain $\varepsilon_{xx} = -\kappa y$, Poisson transverse contraction $\varepsilon_{yy} = \nu\kappa y$, and **identically zero shear strain** $\gamma_{xy} = 0$. Integrating $\frac{1}{2} E \varepsilon_{xx}^2$ over $[-a, a]\times[-b, b]$ gives exact strain energy:

$$
U_{\mathrm{exact}} = \frac{1}{2}\int_{-a}^{a}\int_{-b}^{b} E\,\kappa^2\,y^2\,dx\,dy = \frac{2}{3}\,E\,\kappa^2\,a\,b^3.
$$

- **Full-integration bilinear Q4 element:** Because bilinear shape functions contain only $\{1, x, y, xy\}$ and lack the quadratic $x^2$ and $y^2$ terms needed for pure-bending transverse curvature, opposing end moments force symmetric nodal displacements $u = -\kappa x y$ and $v = 0$ identically! Differentiating yields $\varepsilon_{xx} = -\kappa y$, $\varepsilon_{yy} = 0$ (blocking Poisson contraction!), AND a catastrophic **parasitic shear strain** $\gamma_{xy} = \partial u/\partial y + \partial v/\partial x = -\kappa x \neq 0$! Integrating the plane-stress strain energy $U_{\mathrm{Q4}} = \frac{1}{2}\int\left[\frac{E}{1-\nu^2}\varepsilon_{xx}^2 + \frac{E}{2(1+\nu)}\gamma_{xy}^2\right]dx\,dy$:

$$
U_{\mathrm{Q4}} = \frac{2}{3}\,E\,\kappa^2\,a\,b^3\left[\frac{1}{1 - \nu^2} + \frac{1}{2(1 + \nu)}\left(\frac{a}{b}\right)^2\right] = \frac{U_{\mathrm{exact}}}{1 - \nu^2}\left[1 + \frac{1 - \nu}{2}\left(\frac{a}{b}\right)^2\right].
$$

Because applied end moment $M$ does work proportional to curvature, the ratio of Q4-predicted bending deflection to exact continuum deflection equals the inverse strain-energy ratio $U_{\mathrm{exact}} / U_{\mathrm{Q4}}$:

$$
R_{\mathrm{Q4}} = \frac{w_{\mathrm{Q4}}}{w_{\mathrm{exact}}} = \frac{1 - \nu^2}{1 + \dfrac{1 - \nu}{2}\left(\dfrac{a}{b}\right)^2}.
$$

Pause and absorb the severity of this exact analytical result! Even on a perfectly square Q4 element ($a/b = 1$, $\nu = 0.30$), full-integration Q4 captures only $67.4\%$ of the true bending deflection! Elongating the element to a modest $a/b = 5$ collapses recovery to **$9.33\%$**—a **$10.7\times$ artificial stiffening artifact** that makes a dangerously flexible structure appear rock-solid!

### 2. Volumetric locking in near-incompressible media ($\nu \to 0.5$)

Decompose the 3D/plane-strain isotropic constitutive tensor into its deviatoric (shear, modulus $G$) and volumetric (bulk/dilatational, Lamé parameter $\lambda$) parts:

$$
\frac{\lambda}{G} = \frac{2\nu}{1 - 2\nu}.
$$

As $\nu \to 0.5$ (rubber gaskets, biological soft tissue, or incompressible metal J2 plasticity), $\lambda / G \to \infty$, acting as a massive penalty enforcing pointwise incompressibility $\nabla\cdot\mathbf{u} = 0$ at every Gauss point! On a linear Q4 mesh with full $2 \times 2$ integration (or T3 triangles), the number of pointwise incompressibility constraints quickly exceeds the available free displacement DOFs, **locking the mesh completely** ($u_h \to 0$) while generating violent checkerboard pressure spikes!

| Locking Mode | Physical Trigger | Mathematical Cause | Proven Engineering Remedies |
|---|---|---|---|
| Parasitic shear locking | Thin beams/plates in bending with linear Q4 ($a/b \gg 1$) | Bilinear basis cannot represent $v \propto x^2$, creating spurious $\gamma_{xy} = -\kappa x$ | Quadratic **Q8/Q9**, **Selective Reduced Integration (SRI)** (1-pt shear, 2×2 bending), incompatible modes (QM6) |
| Volumetric locking | Near-incompressible media ($\nu \to 0.5$, $\lambda/G \gg 1$) | Too many pointwise $\nabla\cdot\mathbf{u} = 0$ constraints at $2\times 2$ Gauss points | **Mixed $u$–$p$ elements** (Q2–P1 Taylor–Hood / Q1–P0), B-bar / SRI (1-pt volumetric, 2×2 deviatoric) |

## Fully worked example

Quantify plane-strain modulus inflation, von Mises stress, Q4 shear-locking collapse, and near-incompressible Lamé stiffness ratios.

1. **Plane-strain constrained axial modulus $D_{11}$ for steel versus elastomer:**
   - Structural steel ($E = 200{,}000\ \mathrm{MPa}$, $\nu = 0.30$):

$$
D_{11} = \frac{E(1 - \nu)}{(1 + \nu)(1 - 2\nu)} = \frac{200{,}000\,(0.70)}{(1.30)(0.40)} = \frac{140{,}000}{0.520} = 269{,}231\ \mathrm{MPa}.
$$

   - Near-incompressible elastomer ($E = 100.0\ \mathrm{MPa}$, $\nu = 0.49$):

$$
D_{11} = \frac{100.0\,(0.51)}{(1.49)(0.02)} = \frac{51.0}{0.0298} = 1711.4\ \mathrm{MPa}\ (17.1\times\text{ Young's modulus!}).
$$

2. **2D plane-stress von Mises equivalent stress and plane-strain out-of-plane stress:**
   - At a Gauss point reporting $\sigma_{xx} = 120.0\ \mathrm{MPa}$, $\sigma_{yy} = -40.0\ \mathrm{MPa}$, and $\tau_{xy} = 50.0\ \mathrm{MPa}$ under plane stress:

$$
\sigma_{\mathrm{vM}} = \sqrt{(120.0)^2 - (120.0)(-40.0) + (-40.0)^2 + 3(50.0)^2} = \sqrt{14{,}400 + 4800 + 1600 + 7500} = \sqrt{28{,}300} = 168.23\ \mathrm{MPa}.
$$

   - Under plane strain ($\varepsilon_{zz} = 0$, $\nu = 0.30$) with $\sigma_{xx} = 150.0\ \mathrm{MPa}$ and $\sigma_{yy} = 50.0\ \mathrm{MPa}$, out-of-plane confinement generates $\sigma_{zz} = \nu(\sigma_{xx} + \sigma_{yy}) = 0.30(200.0) = 60.0\ \mathrm{MPa}$.

3. **Q4 pure-bending deflection collapse across aspect ratios ($\nu = 0.30$):**
   Evaluating $R_{\mathrm{Q4}} = 100\,(1 - 0.09) / [1 + 0.35(a/b)^2]$ at $a/b = 1.0, 3.0, 5.0$:
   - At $a/b = 1.0$: $R_{\mathrm{Q4}} = 91.0 / 1.35 = 67.41\%$.
   - At $a/b = 3.0$: $R_{\mathrm{Q4}} = 91.0 / (1 + 3.15) = 91.0 / 4.15 = 21.93\%$.
   - At $a/b = 5.0$: $R_{\mathrm{Q4}} = 91.0 / (1 + 8.75) = 91.0 / 9.75 = 9.33\%$!

4. **Volumetric-to-shear Lamé stiffness ratio at $\nu = 0.495$:**

$$
\frac{\lambda}{G} = \frac{2(0.495)}{1 - 2(0.495)} = \frac{0.990}{0.010} = 99.00.
$$

   The volumetric penalty outweighs shear stiffness nearly $100$-to-$1$, guaranteeing severe volumetric locking in any standard full-integration displacement-only Q4 or T3 mesh (revisited in Virtual Lab row `TE5`, Module 13)!

## Regimes, assumptions, and non-operational scope boundaries

Linear small-strain elasticity breaks down whenever local strains exceed roughly $1$–$2\%$ (requiring finite-deformation Green–Lagrange or logarithmic strain measures and hyperelastic neo-Hookean/Mooney–Rivlin models), when von Mises stress reaches alloy yield (requiring incremental $J_2$ elastoplasticity), or near sharp crack tips (requiring linear elastic fracture mechanics $J$-integrals rather than raw nodal peak stresses). All elasticity benchmarks, locking curves, and worked numbers in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational materials (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) structural stamp, no ASME BPVC pressure-vessel qualification, no FAA/EASA flight certification, no university academic credit, and no HR credentialing**.
