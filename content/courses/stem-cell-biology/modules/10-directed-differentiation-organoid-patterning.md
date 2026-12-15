# Directed Differentiation and Organoid Self-Organization: Morphogen Scaling and Turing Patterning

**Course:** Stem Cell Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Two Paradigms: Exogenous Directed Differentiation vs. Autonomous Self-Organization

Reconstructing specialized lineages from pluripotent stem cells relies on two complementary physical regimes:
- **Directed differentiation (external boundary forcing):** Exogenous pathway agonists and antagonists (such as **BMP4**, **Activin/Nodal**, and **Wnt/CHIR** modulation) are applied sequentially to steer cells through germ-layer trajectories (primitive streak, definitive endoderm, paraxial mesoderm, neuroectoderm), often mimicking embryonic developmental timing.
- **Organoid self-organization (endogenous symmetry breaking):** Dense multicellular aggregates spontaneously break radial or spherical symmetry via coupled **reaction–diffusion morphogen gradients** (such as BMP4–Noggin or Wnt–Dkk1 activator–inhibitor pairs) and cell-sorting mechanics, generating patterned domains without an external spatial template.

Quantitative analysis of both regimes centers on **reaction–diffusion length scales**, **dimensionless Thiele/Damköhler ratios**, and **Turing wavelength bounds**.

## 2. Reaction–Diffusion Morphogen Decay Length and Organoid Radius Scaling

Consider a secreted morphogen (for example, BMP4 or Wnt) with effective extracellular diffusivity $D$ ($\mu\text{m}^2/\text{h}$) and first-order receptor-mediated uptake/clearance rate $k$ ($\text{h}^{-1}$) diffusing inward or outward across a tissue domain of characteristic size $L$ ($\mu\text{m}$). At steady state in a 1D slab with source boundary concentration $C(0) = C_0$ (semi-infinite approximation $L \gg \lambda$):

$$D \frac{d^2 C}{dx^2} - k C = 0 \implies C(x) = C_0 e^{-x / \lambda}, \qquad \lambda = \sqrt{\frac{D}{k}}.$$

The **dimensionless Thiele modulus** $\Phi_T$ (square root of the diffusive Damköhler number $\text{Da}_{\text{II}}$) compares domain size $L$ against morphogen penetration length $\lambda$:

$$\Phi_T = \frac{L}{\lambda} = L \sqrt{\frac{k}{D}} = \sqrt{\text{Da}_{\text{II}}}.$$

Three patterning regimes follow directly from $\Phi_T$:
1. **Uniform exposure ($\Phi_T \ll 1$, $L \ll \lambda$):** Diffusion outpaces clearance across the entire aggregate, leaving concentration spatially flat ($C(x) \approx C_0$); autonomous spatial patterning cannot emerge from this single morphogen.
2. **Sharp boundary patterning ($\Phi_T \sim 2\text{–}8$, $L \sim \text{few }\lambda$):** Concentration spans orders of magnitude across the aggregate, enabling clean **French-flag threshold boundaries** ($x_{\theta} = \lambda \ln(C_0 / C_{\theta})$) that partition outer vs. inner germ layers.
3. **Boundary-confined depletion ($\Phi_T \gg 10$, $L \gg \lambda$):** Morphogen is consumed within a thin outer rim of thickness $\sim \lambda$, leaving the organoid core unexposed ($C \to 0$).

Notice also the **spatial error amplification** in French-flag boundary positioning: if threshold sensitivity fluctuates by $\Delta C_\theta$, boundary position shifts by $\Delta x_\theta = \lambda \, |\Delta C_\theta / C_\theta|$—so overly flat gradients (large $\lambda$) suffer poor positional precision, whereas overly steep gradients (tiny $\lambda$) confine fates to a single cell layer!

## 3. Activator–Inhibitor Turing Wavelength Bounds

In autonomous organoid patterning, a short-range self-activating morphogen $A$ (diffusivity $D_A$, e.g., Nodal or Wnt) induces a long-range secreted inhibitor $I$ (diffusivity $D_I \gg D_A$, e.g., Lefty or Dkk1). Linear stability analysis around a homogeneous steady state $(A^*, I^*)$ with linearized Jacobian matrix $\begin{pmatrix} f_A & f_I \\ g_A & g_I \end{pmatrix}$ shows that **diffusion-driven (Turing) instability** requires:
1. Stability to spatially uniform perturbations ($f_A + g_I < 0$ and $f_A g_I - f_I g_A > 0$).
2. Self-activation paired with cross-inhibition ($f_A > 0$, $g_I < 0$, $f_I g_A < 0$).
3. **Differential diffusivity exceeding the Turing threshold**:
   $$D_I f_A + D_A g_I > 2\sqrt{D_A D_I (f_A g_I - f_I g_A)}.$$

Near onset, the dominant unstable spatial wavenumber $q_c$ and **characteristic Turing pattern wavelength** $\Lambda_T = 2\pi / q_c$ scale with the geometric mean of activator and inhibitor decay lengths:

$$q_c^2 = \sqrt{\frac{f_A g_I - f_I g_A}{D_A D_I}}, \qquad \Lambda_T = \frac{2\pi}{q_c} = 2\pi \left(\frac{D_A D_I}{f_A g_I - f_I g_A}\right)^{1/4}.$$

An organoid of diameter $2R$ can spontaneously form periodic spots or stripes only if $2R \gtrsim \Lambda_T / 2$; aggregates smaller than half a Turing wavelength remain radially uniform or form at most one polarized pole!

## 4. Worked Example: Morphogen Penetration, Boundary Error, and Turing Wavelength

Consider synthetic organoid patterning model `SynthOrg-10A` of radius $R = 180.0\ \mu\text{m}$ with exogenous BMP4-like morphogen diffusivity $D = 36.0\ \mu\text{m}^2/\text{h}$, uptake rate $k = 0.040\text{ h}^{-1}$, surface concentration $C_0 = 80.0\text{ nM}$, and mesendoderm commitment threshold $C_\theta = 10.0\text{ nM}$:

1. **Decay length and Thiele modulus:**
   $$\lambda = \sqrt{\frac{36.0}{0.040}} = \sqrt{900} = 30.0\ \mu\text{m}, \qquad \Phi_T = \frac{R}{\lambda} = \frac{180.0}{30.0} = 6.00 \quad (\text{Da}_{\text{II}} = 36.0).$$
2. **Threshold depth and boundary precision:**
   $$x_\theta = 30.0 \ln\!\left(\frac{80.0}{10.0}\right) = 30.0 \ln(8) = 62.38\ \mu\text{m}.$$
   A $15\%$ fluctuation in local receptor threshold ($\Delta C_\theta / C_\theta = 0.15$) shifts the fate boundary by $\Delta x_\theta \approx 30.0 \times 0.15 = 4.50\ \mu\text{m}$ (less than one cell diameter).
3. **Turing wavelength check:** For an endogenous activator–inhibitor pair with $D_A = 4.0\ \mu\text{m}^2/\text{h}$, $D_I = 100.0\ \mu\text{m}^2/\text{h}$, and linearized determinant $\det(\mathbf{J}) = f_A g_I - f_I g_A = 0.025\text{ h}^{-2}$:
   $$q_c^2 = \sqrt{\frac{0.025}{4.0 \times 100.0}} = \sqrt{6.25 \times 10^{-5}} = 7.9057 \times 10^{-3}\ \mu\text{m}^{-2} \implies q_c = 0.08891\ \mu\text{m}^{-1},$$
   $$\Lambda_T = \frac{2\pi}{0.08891} = 70.67\ \mu\text{m}.$$
   Since the aggregate diameter $2R = 360.0\ \mu\text{m} \gg \Lambda_T$, multiple patterned domains can emerge across the synthetic organoid.

## 5. Model Assumptions and Non-Operational Boundaries

Reaction–diffusion organoid models approximate 3D spherical/lumen geometries in 1D slab coordinates, treat extracellular matrix tortuosity as a scalar effective diffusivity $D$, and neglect mechanochemical tissue folding and nutrient/oxygen transport limits. All values are synthetic mathematical parameters; no differentiation media schedule or clinical organoid transplantation use is provided.
