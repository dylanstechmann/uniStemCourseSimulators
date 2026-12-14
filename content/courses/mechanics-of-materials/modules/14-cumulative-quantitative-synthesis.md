# Cumulative Quantitative Synthesis: Coupled Stiffness, Yield, Buckling, and Fatigue Margins

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Chaining Equilibrium, Kinematics, Constitutive Laws, and Failure Envelopes

Every mechanics of materials model rests on three universal pillars: **equilibrium** (internal force/moment resultants and differential stress balances), **compatibility / kinematics** (plane sections, continuous twist, small-slope beam curvature, or support constraints), and **constitutive response** (isotropic Hooke's law parameterized by $E, \nu$, or thermal $\alpha$). Designing or auditing a realistic mechanical member requires chaining these pillars simultaneously rather than checking one mode in isolation:
- Increasing shaft outer radius $r_o$ at fixed wall thickness reduces torsional shear stress ($\propto r_o^{-2}$ for thin walls) and lowers twist angle ($\propto r_o^{-3}$), while simultaneously elevating Euler buckling resistance ($\propto r_o^3$).
- Increasing length $L$ leaves local cross-sectional stresses from $T$ and $P$ unchanged, yet degrades torsional stiffness ($\phi \propto L$), amplifies beam deflection ($v \propto L^3$ or $L^4$), and drops Euler buckling capacity sharply ($P_{\text{cr}} \propto L^{-2}$).
- Replacing aluminum ($E = 70\text{ GPa}$) with steel ($E = 200\text{ GPa}$) of identical geometry leaves stresses unchanged under statically determinate loads, yet cuts elastic deflections, twist angles, and strains by $2.86\times$ while tripling $P_{\text{cr}}$.

## 2. Asymptotic Limiting Checks and Dimensional Consistency

Before trusting any multi-step calculation, engineers verify four physical limiting behaviors:
1. **Zero-thickness / infinite-slenderness limits:** As $r_i \to r_o$, $A, I, J \to 0$ and $\sigma, \tau, \phi \to \infty$; as $L \to \infty$, $P_{\text{cr}} \to 0$.
2. **Solid-shaft limit ($r_i \to 0$):** Hollow formulas $J = \frac{\pi}{2}(r_o^4 - r_i^4)$ and $I = \frac{\pi}{4}(r_o^4 - r_i^4)$ must recover solid-circle formulas cleanly.
3. **Incompressible and uncoupled limits:** As $\nu \to 0.5$, volumetric dilatation $e \to 0$ and $K \to \infty$; as torque $T \to 0$ or bending $M \to 0$, von Mises stress reduces smoothly to uniaxial $|\sigma_x|$.
4. **Unit dimensional checks:** $\text{N}/\text{mm}^2 \equiv \text{MPa}$, $\text{kN}\cdot\text{m}/\text{m}^3$ scales directly with $\text{Pa}$ when lengths are consistently converted to meters or millimeters before substituting into $I$ and $J$.

## 3. Worked Example: Integrated Solid Drive-Shaft Audit

Consider a synthetic solid circular steel drive shaft ($r = 30.0\text{ mm}$, $L = 1.80\text{ m}$, $E = 200.0\text{ GPa}$, $\nu = 0.30$, $G = 76.923\text{ GPa}$, $\sigma_y = 360.0\text{ MPa}$) transmitting axial tension $P_{\text{ax}} = 90.0\text{ kN}$, torque $T = 2.60\text{ kN}\cdot\text{m}$, and bending moment $M = 1.90\text{ kN}\cdot\text{m}$:

1. **Section properties:** $A = \pi(0.030)^2 = 2827.4\text{ mm}^2$, $I = \frac{\pi}{4}(0.030)^4 = 6.3617 \times 10^{-7}\text{ m}^4$, $J = 1.2723 \times 10^{-6}\text{ m}^4$.
2. **Combined surface stresses at tensile bending extreme fiber:**
   $$\sigma_x = \frac{90{,}000}{2827.4} + \frac{1.90 \times 10^3 \times 0.030}{6.3617 \times 10^{-7}} \times 10^{-6} = 31.83 + 89.60 = 121.43\text{ MPa},$$
   $$\tau_{x\theta} = \frac{2.60 \times 10^3 \times 0.030}{1.2723 \times 10^{-6}} \times 10^{-6} = 61.30\text{ MPa}.$$
3. **Distortion-energy safety factor and total twist:**
   $$\sigma_{\text{vM}} = \sqrt{121.43^2 + 3(61.30)^2} = 161.31\text{ MPa}, \qquad \text{SF}_{\text{yield}} = \frac{360.0}{161.31} = 2.232,$$
   $$\phi = \frac{2600 \times 1.80}{7.6923 \times 10^{10} \times 1.2723 \times 10^{-6}} = 0.04782\text{ rad} \quad (2.740^\circ).$$
4. **Sensitivity check:** Increasing radius by $20\%$ ($30 \to 36\text{ mm}$) reduces $\phi$ by $1.20^4 = 2.074\times$ to $0.02306\text{ rad}$ while cutting bending and torsional stresses by $1.20^3 = 1.728\times$.

## 4. Model Boundaries

Lumped closed-form synthesis omits keyway stress concentrations, dynamic resonance whirl, thermal gradients, and non-proportional cyclic loading paths. All examples remain synthetic educational models with zero code-stamping, clinical, or regulatory authority.
