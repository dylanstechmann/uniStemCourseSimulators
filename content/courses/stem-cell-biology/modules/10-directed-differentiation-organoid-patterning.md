# Directed Differentiation and Organoid Self-Organization: Morphogen Scaling and Turing Patterning

**Course:** Stem Cell Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Two Paradigms: Exogenous Directed Differentiation vs. Autonomous Self-Organization

Reconstructing specialized lineages from pluripotent stem cells relies on two complementary physical regimes:
- **Directed differentiation (external boundary forcing):** Exogenous pathway agonists and antagonists (such as **BMP4**, **Activin/Nodal**, and **Wnt** modulation) are applied sequentially to steer cells along germ-layer trajectories (primitive streak, definitive endoderm, paraxial mesoderm, neuroectoderm), approximating embryonic developmental timing.
- **Organoid self-organization (endogenous symmetry breaking):** Dense multicellular aggregates spontaneously break radial or spherical symmetry via coupled **reaction–diffusion morphogen gradients** (such as BMP4–Noggin or Wnt–Dkk1 activator–inhibitor circuits) and cell-sorting mechanics, forming spatially patterned domains without an external template.

Quantitative analysis of both regimes rests on **reaction–diffusion morphogen length scales**, **spherical Thiele depletion bounds**, and **linearized Turing instability criteria**.

## 2. First-Principles Derivation: Morphogen Gradient Scaling and Activator–Inhibitor Turing Instability

### 2.1 Reaction–Diffusion Length Scale ($L = \sqrt{D/k}$) in Slab and Spherical Organoids

Consider a secreted morphogen with effective extracellular diffusivity $D$ ($\mu\text{m}^2/\text{h}$) and first-order receptor-mediated uptake/clearance rate $k$ ($\text{h}^{-1}$) diffusing across a tissue aggregate. At steady state ($\partial_t C = 0$), conservation of mass yields the screened Helmholtz equation $D\nabla^2 C - k C = 0$, immediately defining the **characteristic morphogen decay length**:

$$\lambda = L_{\text{rd}} = \sqrt{\frac{D}{k}}.$$

1. **1D semi-infinite slab ($x \ge 0$, $C(0) = C_0$, $C(\infty) = 0$):** Solving $D \frac{d^2 C}{dx^2} - k C = 0$ yields exponential decay and the **French-flag threshold boundary** $x_\theta$ where $C(x_\theta) = C_\theta$:
   $$C(x) = C_0 e^{-x / \lambda}, \qquad x_\theta = \lambda \ln\!\left(\frac{C_0}{C_\theta}\right).$$
   Differentiating $x_\theta$ with respect to threshold concentration $C_\theta$ yields the **positional precision trade-off**:
   $$\Delta x_\theta = \left|\frac{\partial x_\theta}{\partial C_\theta}\right|\Delta C_\theta = \lambda\,\frac{\Delta C_\theta}{C_\theta}.$$
   Overly flat gradients (large $\lambda$) amplify receptor noise into large boundary jitter $\Delta x_\theta$, whereas overly steep gradients (tiny $\lambda$) confine fate zones to a single cell diameter.

2. **Exact spherical organoid profile (radius $R$, $C(R) = C_0$):** In spherical symmetry, $\frac{D}{r^2}\frac{d}{dr}\!\left(r^2\frac{dC}{dr}\right) - k C = 0$. Substituting $u(r) = r\,C(r)$ transforms the radial Laplacian into the 1D constant-coefficient ODE:
   $$\frac{d^2 u}{dr^2} - \frac{1}{\lambda^2} u = 0 \implies u(r) = A\sinh\!\left(\frac{r}{\lambda}\right) + B\cosh\!\left(\frac{r}{\lambda}\right).$$
   Regularity at the organoid center ($C(0)$ finite $\implies u(0) = 0$) enforces $B = 0$. Applying the surface condition $u(R) = R\,C_0$ fixes $A = R C_0 / \sinh(R/\lambda)$, giving the exact spherical concentration profile and **core-to-surface attenuation ratio** in terms of the **Thiele modulus** $\Phi_T = R / \lambda = R\sqrt{k/D} = \sqrt{\text{Da}_{\text{II}}}$:
   $$C(r) = C_0\,\frac{R}{r}\,\frac{\sinh(r/\lambda)}{\sinh(R/\lambda)}, \qquad \frac{C(0)}{C_0} = \lim_{r\to 0}\frac{R}{r}\frac{\sinh(r/\lambda)}{\sinh(R/\lambda)} = \frac{\Phi_T}{\sinh(\Phi_T)}.$$
   When $\Phi_T \ll 1$, $\sinh(\Phi_T) \approx \Phi_T$ so $C(0)/C_0 \to 1$ (uniform morphogen exposure); when $\Phi_T \gg 1$, $\sinh(\Phi_T) \approx \frac{1}{2}e^{\Phi_T}$ so $C(0)/C_0 \approx 2\Phi_T e^{-\Phi_T} \to 0$ (boundary-confined rim of thickness $\sim \lambda$ surrounding an unexposed core), and near the rim ($x = R - r \ll R$) the spherical profile reduces cleanly to the 1D exponential $C_0 e^{-x/\lambda}$.

### 2.2 Activator–Inhibitor Turing Instability Condition and Critical Wavelength

In autonomous organoid patterning, a short-range self-activating morphogen $A$ (diffusivity $D_A$, e.g., Nodal or Wnt) induces a faster-diffusing secreted inhibitor $I$ (diffusivity $D_I > D_A$, e.g., Lefty or Dkk1):

$$\frac{\partial A}{\partial t} = f(A, I) + D_A \nabla^2 A, \qquad \frac{\partial I}{\partial t} = g(A, I) + D_I \nabla^2 I.$$

Linearizing small spatial perturbations $(\delta A, \delta I)^\top \propto e^{\sigma t + i q x}$ around a homogeneous steady state $(A^*, I^*)$ with reaction Jacobian $\mathbf{J} = \begin{pmatrix} f_A & f_I \\ g_A & g_I \end{pmatrix}$ yields the wavenumber-dependent growth matrix $\mathbf{M}(q^2) = \mathbf{J} - q^2\mathbf{D}$:

$$\mathbf{M}(q^2) = \begin{pmatrix} f_A - D_A q^2 & f_I \\ g_A & g_I - D_I q^2 \end{pmatrix}.$$

Stability of the spatially uniform mode ($q = 0$) requires two standard reaction conditions:
1. $\operatorname{Tr}(\mathbf{J}) = f_A + g_I < 0$, and
2. $\det(\mathbf{J}) = f_A g_I - f_I g_A > 0$.

For any nonzero spatial wavenumber $q > 0$, $\operatorname{Tr}(\mathbf{M}(q^2)) = (f_A + g_I) - q^2(D_A + D_I)$ remains strictly negative! Consequently, **diffusion-driven (Turing) instability** ($\operatorname{Re}(\sigma(q)) > 0$) can occur if and only if the determinant $h(q^2) = \det(\mathbf{M}(q^2))$ dips below zero for some band of $q^2 > 0$:

$$h(q^2) = D_A D_I q^4 - (D_I f_A + D_A g_I) q^2 + \det(\mathbf{J}) < 0.$$

Since $D_A D_I > 0$ and $\det(\mathbf{J}) > 0$, $h(q^2)$ is an upward-opening parabola in $q^2$. A positive minimum requires $D_I f_A + D_A g_I > 0$ (which forces one self-activator $f_A > 0$, one self-inhibitor $g_I < 0$, and cross-coupling $f_I g_A < 0$ so $\det(\mathbf{J}) > 0$). Setting $h'(q_c^2) = 0$ locates the most unstable wavenumber $q_c$ and minimum value $h_{\min}$:

$$q_c^2 = \frac{D_I f_A + D_A g_I}{2 D_A D_I}, \qquad h_{\min} = \det(\mathbf{J}) - \frac{(D_I f_A + D_A g_I)^2}{4 D_A D_I} < 0.$$

Rearranging $h_{\min} < 0$ proves the **Turing differential-diffusivity inequality**:

$$D_I f_A + D_A g_I > 2\sqrt{D_A D_I\,\det(\mathbf{J})}.$$

Dividing by $D_A$ and writing the diffusivity ratio $d = D_I / D_A$ turns the onset equality into a quadratic in $\sqrt{d}$: $f_A d - 2\sqrt{\det(\mathbf{J})}\sqrt{d} + g_I = 0$. Applying the quadratic formula (using $\det(\mathbf{J}) - f_A g_I = -f_I g_A > 0$) yields the exact **critical diffusivity ratio** $d_c$:

$$\sqrt{d_c} = \frac{\sqrt{\det(\mathbf{J})} + \sqrt{-f_I g_A}}{f_A} \implies d_c = \left(\frac{\sqrt{\det(\mathbf{J})} + \sqrt{-f_I g_A}}{f_A}\right)^2.$$

At onset ($d = d_c$), substituting $D_I f_A + D_A g_I = 2\sqrt{D_A D_I \det(\mathbf{J})}$ back into $q_c^2$ yields the exact **characteristic Turing wavelength** $\Lambda_T = 2\pi / q_c$:

$$q_c^2 = \sqrt{\frac{\det(\mathbf{J})}{D_A D_I}}, \qquad \Lambda_T = \frac{2\pi}{q_c} = 2\pi\left(\frac{D_A D_I}{f_A g_I - f_I g_A}\right)^{1/4}.$$

Finally, geometric confinement imposes a **minimum organoid size**: an aggregate of diameter $2R$ can support spontaneous periodic domains only when $2R \gtrsim \Lambda_T / 2$; smaller aggregates remain radially uniform or form at most a single polarized pole.

## 3. Quantitative Scaling & Regime Comparison Table

| Organoid Patterning Regime | Dimensionless Control Criterion | Core Ratio $C(0)/C_0$ | Characteristic Spatial Scale | Positional Error / Pattern Outcome |
| --- | :---: | :---: | :---: | --- |
| Uniform exogenous forcing | $\Phi_T = R/\lambda \ll 1$ | $\to 1.00$ | None ($\lambda \gg R$) | Spatially homogeneous lineage induction |
| Sharp French-flag rim patterning | $\Phi_T \sim 2\text{–}8$ | $0.55$ ($\Phi_T=2$) to $0.005$ ($\Phi_T=8$) | $x_\theta = \lambda \ln(C_0/C_\theta)$ | Concentric rings; jitter $\Delta x_\theta = \lambda \Delta C_\theta/C_\theta$ |
| Boundary-depleted organoid | $\Phi_T \gg 10$ | $\approx 2\Phi_T e^{-\Phi_T} \ll 10^{-3}$ | Thin rim $\sim \lambda \ll R$ | Unpatterned / signaling-starved core |
| Sub-Turing homogeneous aggregate | $D_I/D_A < d_c$ or $2R < \Lambda_T/2$ | Uniform $(A^*, I^*)$ | Damped modes ($\operatorname{Re}\,\sigma < 0$) | Fails to break symmetry autonomously |
| Multi-domain Turing organoid | $D_I/D_A > d_c$ and $2R \gg \Lambda_T$ | Periodic peaks & troughs | $\Lambda_T = 2\pi(D_A D_I / \det \mathbf{J})^{1/4}$ | Spontaneous spots, stripes, or crypt buds |

## 4. Worked Example: Morphogen Scaling, Core Attenuation, and Turing Wavelength

Consider synthetic organoid patterning model `SynthOrg-10A` of radius $R = 180.0\ \mu\text{m}$ with exogenous BMP4-like diffusivity $D = 36.0\ \mu\text{m}^2/\text{h}$, uptake rate $k = 0.040\text{ h}^{-1}$, surface concentration $C_0 = 80.0\text{ nM}$, and commitment threshold $C_\theta = 10.0\text{ nM}$:

1. **Decay length, Thiele modulus, and spherical core depletion:**
   $$\lambda = \sqrt{\frac{36.0}{0.040}} = 30.0\ \mu\text{m}, \qquad \Phi_T = \frac{R}{\lambda} = \frac{180.0}{30.0} = 6.00 \quad (\text{Da}_{\text{II}} = 36.0).$$
   In spherical coordinates, the center receives only $C(0)/C_0 = 6.00 / \sinh(6.00) = 6.00 / 201.71 = 0.02975$ ($2.98\%$ of surface concentration, $2.38\text{ nM}$).
2. **French-flag depth and positional precision (slab rim limit):**
   $$x_\theta = 30.0\ln\!\left(\frac{80.0}{10.0}\right) = 30.0\ln(8) = 62.38\ \mu\text{m}.$$
   A $15\%$ fluctuation in local receptor sensitivity ($\Delta C_\theta / C_\theta = 0.15$) shifts the boundary by $\Delta x_\theta \approx 30.0 \times 0.15 = 4.50\ \mu\text{m}$ (less than one cell diameter).
3. **Turing wavelength and critical diffusivity ratio:** For an endogenous activator–inhibitor circuit with $D_A = 4.0\ \mu\text{m}^2/\text{h}$, $D_I = 100.0\ \mu\text{m}^2/\text{h}$, and linearized determinant $\det(\mathbf{J}) = 0.025\text{ h}^{-2}$:
   $$q_c^2 = \sqrt{\frac{0.025}{4.0 \times 100.0}} = 7.9057 \times 10^{-3}\ \mu\text{m}^{-2} \implies q_c = 0.08891\ \mu\text{m}^{-1}, \qquad \Lambda_T = \frac{2\pi}{0.08891} = 70.67\ \mu\text{m}.$$
   Since aggregate diameter $2R = 360.0\ \mu\text{m} \approx 5.1\,\Lambda_T$, multiple patterned domains can self-organize across the synthetic organoid.

## 5. Model Breakdown & Experimental Confounders

1. **Concurrent oxygen/nutrient Thiele necrosis:** Large aggregates ($\Phi_T \gg 6$) frequently cross oxygen-diffusion ceilings simultaneously; central hypoxia or cell death can mimic morphogen-exclusion patterning unless viability and signaling are measured orthogonally.
2. **Receptor-binding hindrance and nonlinear uptake:** Extracellular heparan-sulfate proteoglycans (HSPGs) retard morphogen mobility via reversible binding ($D_{\text{eff}} = D_{\text{free}} / (1 + B_{\text{tot}}/K_d)$), while saturable receptor endocytosis turns linear decay $k C$ into Michaelis–Menten uptake $k_{\max} C / (K_m + C)$, producing power-law rather than exponential tails.
3. **Mechanochemical buckling and differential cell sorting:** Cadherin-driven cell sorting, lumen osmotic pressure, and epithelial buckling generate spatial domains even when $D_I \approx D_A$, confounding pure chemical Turing interpretations.
4. **Aggregate seeding-size variability:** Because mode number scales with $2R / \Lambda_T$, modest well-to-well variation in initial cell seeding count pushes sister organoids across discrete pattern-mode bifurcations (e.g., bipolar vs. multipolar symmetry).
5. **Non-clinical and non-operational boundary:** All diffusivities, Jacobian entries, and aggregate dimensions are synthetic mathematical abstractions; no differentiation media schedule, bioreactor protocol, or clinical organoid application is supplied.
