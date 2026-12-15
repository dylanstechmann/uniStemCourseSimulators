# Axial Deformation, Stepped Bars, Thermal Strain, and Statically Indeterminate Assemblies

**Course:** Mechanics of Materials (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no structural code-stamping, clinical, or regulatory claims.

## 1. Axial Elongation of Uniform, Stepped, and Tapered Members

Integrating uniaxial strain $\varepsilon_x = du/dx = N(x)/[E(x)A(x)]$ along an axially loaded bar of length $L$ yields total axial displacement:

$$\delta = \int_0^L \frac{N(x)}{E(x)\,A(x)}\,dx.$$

For a stepped assembly of $m$ piecewise-uniform segments carrying constant internal axial force $N_i$ (tension positive, compression negative), the integral simplifies to an algebraic sum $\delta = \sum_{i=1}^m \frac{N_i L_i}{E_i A_i}$. Each segment acts as an axial spring of stiffness $k_i = E_i A_i / L_i$ or flexibility $f_i = L_i / (E_i A_i)$. For a linearly tapered solid circular or rectangular bar whose area varies smoothly as $A(x)$, integrating $1/A(x)$ explicitly prevents the common error of using the arithmetic mean area $\frac{1}{2}(A_1 + A_2)$, which underpredicts true elongation because smaller sections contribute disproportionately to $1/A(x)$. Specifically, a solid frustum tapering linearly in diameter from $d_1$ to $d_2$ over length $L$ under uniform force $P$ elongates by $\delta = \frac{4 P L}{\pi E d_1 d_2}$, the geometric mean of the end areas.

## 2. Thermal Expansion and Total Linearized Strain

When a homogeneous isotropic solid undergoes a uniform temperature rise $\Delta T$, unconstrained thermal expansion produces isotropic normal strain $\varepsilon_T = \alpha \Delta T$ with zero shear strain, where $\alpha$ is the linear coefficient of thermal expansion ($\text{K}^{-1}$ or ${}^\circ\text{C}^{-1}$). Under simultaneous mechanical axial stress $\sigma$ and temperature shift $\Delta T$, total axial strain adds linearly:

$$\varepsilon_{\text{tot}} = \frac{\sigma}{E} + \alpha\,\Delta T, \qquad \delta = \sum_i \left(\frac{N_i L_i}{E_i A_i} + \alpha_i\,\Delta T_i\,L_i\right).$$

Free thermal expansion induces zero stress; thermal stress arises strictly when rigid boundaries, dissimilar attached materials, or non-uniform temperature fields constrain free expansion.

## 3. Compatibility and Statically Indeterminate Axial Systems

When an axial bar is clamped between two rigid walls or when concentric tubes share a rigid end plate, static equilibrium provides fewer equations than unknown reactions or internal forces. Resolving a statically indeterminate axial system of redundancy degree one requires three explicit steps:
1. **Equilibrium:** Write $\sum F_x = 0$ relating all internal member forces $N_i$ and support reactions to applied loads.
2. **Compatibility (kinematic constraint):** Relate member elongations $\delta_i$ geometrically—for example, $\delta_1 + \delta_2 = \Delta_{\text{gap}}$ for end-to-end constrained segments, or $\delta_{\text{core}} = \delta_{\text{sleeve}}$ for parallel members bonded to rigid end plates.
3. **Constitutive relation:** Substitute $\delta_i = \frac{N_i L_i}{E_i A_i} + \alpha_i \Delta T_i L_i$ into the compatibility equation and solve simultaneously with equilibrium.

Alternatively, using the flexibility (superposition) method, release one redundant support reaction $R_B$, compute the unconstrained displacement $\delta_{B,\text{load}}$ from mechanical and thermal loads, compute the unit-reaction flexibility $f_{BB}$, and enforce $\delta_{B,\text{load}} + R_B f_{BB} = \Delta_{\text{allowable}}$.

## 4. Worked Example: Fixed-Fixed Bimetallic Thermal Bar with Clearance

Consider a synthetic bimetallic assembly anchored between rigid walls: Segment 1 is aluminum ($L_1 = 0.50\text{ m}$, $A_1 = 900\text{ mm}^2$, $E_1 = 70.0\text{ GPa}$, $\alpha_1 = 23.0 \times 10^{-6}\text{ K}^{-1}$) in series with Segment 2 of titanium ($L_2 = 0.50\text{ m}$, $A_2 = 600\text{ mm}^2$, $E_2 = 110.0\text{ GPa}$, $\alpha_2 = 8.60 \times 10^{-6}\text{ K}^{-1}$), separated from the right rigid wall by an initial gap $\Delta_{\text{gap}} = 0.25\text{ mm}$ before heating by $\Delta T = +80.0\text{ K}$:

1. **Unconstrained thermal expansion:**
   $$\delta_T = (\alpha_1 L_1 + \alpha_2 L_2)\,\Delta T = (23.0 \times 0.50 + 8.60 \times 0.50) \times 10^{-6} \times 80.0 = 1.264\text{ mm}.$$
   Because $\delta_T = 1.264\text{ mm} > \Delta_{\text{gap}} = 0.250\text{ mm}$, the bar contacts the right wall and develops uniform compressive internal force $P_c > 0$.
2. **Compatibility after contact ($\delta_{\text{net}} = \Delta_{\text{gap}}$):**
   $$\delta_T - P_c\left(\frac{L_1}{E_1 A_1} + \frac{L_2}{E_2 A_2}\right) = \Delta_{\text{gap}}.$$
   With $f_1 = \frac{0.50}{7.0 \times 10^{10} \times 9.0 \times 10^{-4}} = 7.9365 \times 10^{-9}\text{ m/N}$ and $f_2 = \frac{0.50}{1.1 \times 10^{11} \times 6.0 \times 10^{-4}} = 7.5758 \times 10^{-9}\text{ m/N}$, total compliance is $1.5512 \times 10^{-8}\text{ m/N}$.
3. **Compressive force and stresses:**
   $$P_c = \frac{(1.264 - 0.250) \times 10^{-3}}{1.5512 \times 10^{-8}} = 65.37\text{ kN},$$
   yielding $\sigma_1 = -65{,}370 / 900 = -72.63\text{ MPa}$ and $\sigma_2 = -65{,}370 / 600 = -108.95\text{ MPa}$.

## 5. Elastoplastic Unloading and Model Limits

If an indeterminate assembly yields in an elastic–perfectly-plastic segment at yield stress $\sigma_Y$, elastic unloading follows the initial slope $E$ and locks in self-equilibrating residual stresses when external loads return to zero. All calculations above assume zero local buckling under compression, temperature-independent $(E, \alpha)$, and perfectly rigid supports; real foundations possess finite compliance that reduces thermal compression.
