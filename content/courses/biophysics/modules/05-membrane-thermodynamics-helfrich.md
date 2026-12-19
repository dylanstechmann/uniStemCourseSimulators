# Membrane Thermodynamics: Hydrophobic Effect, Packing Parameter, Helfrich Bending & Phase Transitions

**Course:** Biophysics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Hydrophobic Self-Assembly and Critical Packing Parameter

Amphiphilic lipids self-assemble spontaneously in water above a critical micelle or bilayer concentration because sequestering hydrocarbon tails releases ordered hydration shells ($\Delta G_{\text{transfer}} \approx -\gamma_{\text{eff}}\Delta A_{\text{hydrophobic}}$, largely entropic near $298\text{ K}$). Equilibrium aggregate morphology is classified to first order by Israelachvili's dimensionless **critical packing parameter**:

$$P = \frac{v}{a_0 \ell_c},$$

where $v$ is hydrocarbon tail volume, $a_0$ is optimal interfacial headgroup area, and $\ell_c$ is maximum extended tail length:
- **$P < 1/3$:** Conical single-chain surfactants form spherical micelles.
- **$1/3 < P < 1/2$:** Truncated cones pack into cylindrical micelles.
- **$1/2 \le P \le 1$:** Cylindrical two-tailed phospholipids favor planar bilayers and closed vesicles.
- **$P > 1$:** Small headgroups with splayed tails favor negative spontaneous curvature and inverted hexagonal ($H_{II}$) phases.

## 2. First-Principles Derivation: Helfrich Curvature Elasticity & Cylindrical Tether Mechanics

### 2.1 Helfrich Free Energy per Unit Area and Gauss–Bonnet Topology
On length scales large compared with bilayer thickness ($h \approx 4\text{–}5\text{ nm}$), a fluid lipid bilayer flows freely in-plane (zero static shear modulus) and resists out-of-plane bending. Parameterizing a smooth membrane surface locally by its two principal curvatures $c_1 = 1/R_1$ and $c_2 = 1/R_2$, define the **total curvature** $J = c_1 + c_2$ (twice the mean curvature $H = J/2$) and the **Gaussian curvature** $K = c_1 c_2$. Expanding the curvature elastic free energy per unit area $g_{\text{bend}}$ to quadratic order in the rotationally invariant curvature scalars $J$ and $K$ yields the **Helfrich energy density**:

$$g_{\text{bend}} = \frac{\kappa_b}{2}\left(J - J_0\right)^2 + \bar{\kappa}\, K, \qquad E_{\text{mem}} = \int_A g_{\text{bend}}\, dA + \sigma \Delta A,$$

where $\kappa_b$ is the bending modulus (typically $10\text{–}25\,k_B T \approx 40\text{–}100\text{ pN}\cdot\text{nm}$), $J_0$ is the spontaneous curvature arising from leaflet asymmetry, $\bar{\kappa}$ is the Gaussian curvature modulus (typically $\bar{\kappa} \approx -0.8\,\kappa_b < 0$ for stable closed vesicles), and $\sigma$ is the lateral membrane tension ($\text{pN/nm} = \text{mN/m}$).

For a symmetric ($J_0 = 0$) closed spherical vesicle of radius $R$, $c_1 = c_2 = 1/R$, $J = 2/R$, $K = 1/R^2$, and area $A = 4\pi R^2$, giving a strictly **scale-invariant** bending energy:

$$E_{\text{sphere}} = \left[\frac{\kappa_b}{2}\left(\frac{2}{R}\right)^2 + \frac{\bar{\kappa}}{R^2}\right]\,(4\pi R^2) = 4\pi\left(2\kappa_b + \bar{\kappa}\right).$$

More generally, by the **Gauss–Bonnet theorem**, the surface integral of Gaussian curvature over any smooth closed membrane of genus $g$ depends solely on topology:

$$\oint_A K\,dA = 4\pi(1 - g).$$

Thus $\bar{\kappa}$ drops out of shape-energy variations at fixed topology (e.g., deforming a sphere into an oblate discocyte, $g = 0$), entering only when topology changes during vesicle fission, fusion, or pore nucleation.

### 2.2 Variational Minimization of a Cylindrical Membrane Tether
Suppose an optical trap extracts a uniform cylindrical membrane tube of radius $R_t$ and length $L$ from a symmetric bilayer reservoir ($J_0 = 0$) held at fixed tension $\sigma$. Along the cylinder, the two principal curvatures are $c_1 = 1/R_t$ (circumferential) and $c_2 = 0$ (axial), so $J = 1/R_t$, $K = 0$, and surface area is $A = 2\pi R_t L$. The total free energy of the tether (neglecting the short catenoid neck region) is:

$$F_{\text{tot}}(R_t, L) = \left(\frac{\kappa_b}{2 R_t^2} + \sigma\right)(2\pi R_t L) = \left(\frac{\pi \kappa_b}{R_t} + 2\pi \sigma R_t\right) L.$$

Bending energy ($\propto 1/R_t$) favors widening the cylinder to reduce curvature, whereas tension energy ($\propto R_t$) favors narrowing it to shrink surface area. Minimizing $F_{\text{tot}}$ with respect to $R_t$ at fixed length $L$ balances these two competing tendencies:

$$\frac{\partial F_{\text{tot}}}{\partial R_t} = \left(-\frac{\pi \kappa_b}{R_t^2} + 2\pi \sigma\right) L = 0 \implies R_t = \sqrt{\frac{\kappa_b}{2\sigma}}.$$

Checking the second derivative verifies a strict global minimum for all $R_t > 0$: $\frac{\partial^2 F_{\text{tot}}}{\partial R_t^2} = \frac{2\pi \kappa_b L}{R_t^3} > 0$. Substituting $R_t = \sqrt{\kappa_b/(2\sigma)}$ back into $F_{\text{tot}}$ shows that bending and tension contribute *equally* at equilibrium:

$$F_{\text{tot}}^*(L) = \left(\pi \sqrt{2\kappa_b \sigma} + \pi \sqrt{2\kappa_b \sigma}\right) L = 2\pi \sqrt{2\kappa_b \sigma}\, L.$$

Differentiating with respect to tether length $L$ yields the constant equilibrium holding force $f_t$:

$$f_t = \frac{\partial F_{\text{tot}}^*}{\partial L} = 2\pi \sqrt{2\kappa_b \sigma}.$$

Combining the expressions for $R_t$ and $f_t$ reveals two exact inversion identities that resolve the force-only degeneracy:

$$\kappa_b = \frac{f_t R_t}{2\pi}, \qquad \sigma = \frac{f_t}{4\pi R_t}.$$

Measuring $f_t$ alone constrains only the product $\kappa_b \sigma = f_t^2 / (8\pi^2)$; pairing $f_t$ with tether radius $R_t$ (or varying tension $\sigma$ independently) uniquely separates $\kappa_b$ and $\sigma$. (When spontaneous curvature $J_0 \neq 0$, the same minimization yields $R_t = \sqrt{\kappa_b / (2\sigma + \kappa_b J_0^2)}$ and shifts $f_t$ by $-2\pi \kappa_b J_0$.)

## 3. Bilayer Area Expansion and Cooperative Gel–Fluid Melting

In-plane stretching is far stiffer than bending, governed by the area stretch modulus $K_A \approx 180\text{–}250\text{ pN/nm}$ via $\sigma = K_A (\Delta A / A_0)$. Thin-plate elasticity links bending and stretch moduli through bilayer hydrophobic thickness $h$: $\kappa_b = K_A h^2 / 24$ for freely sliding leaflets versus $K_A h^2 / 12$ for coupled elastic sheets. Across the main acyl-chain melting transition $T_m$, cooperative domains of size $N_{\text{coop}}$ switch between ordered gel ($L_\beta$) and fluid ($L_\alpha$) phases with $\Delta H_{\text{vH}} = N_{\text{coop}} \Delta H_{\text{monomer}}$.

## 4. Quantitative Scaling & Regime Comparison

| Membrane Regime / Mode | Governing Dimensionless Ratio or Scale | Mechanical / Energetic Scaling | Typical Bilayer Scale ($298\text{ K}$) |
| --- | --- | --- | --- |
| Micellar vs. lamellar assembly | $P = v / (a_0 \ell_c)$ | $< 1/3$ spheres; $1/2\text{–}1$ bilayers; $> 1$ inverted $H_{II}$ | Phosphatidylcholine: $P \approx 0.7\text{–}0.9$ |
| Thermal undulation regime | $\sigma \lesssim \kappa_b / A$ | Tensionless thermal ripples; $\Delta A / A_0 \propto \frac{k_B T}{8\pi\kappa_b}\ln(\sigma)$ | $\sigma \sim 10^{-5}\text{–}10^{-3}\text{ pN/nm}$ |
| Direct area stretching | $\sigma \gg \kappa_b / A$, $\Delta A / A_0 \lesssim 0.03$ | Linear Hookean $\sigma = K_A (\Delta A / A_0)$ | $K_A \approx 200\text{ pN/nm}$; lysis near $5\text{–}10\text{ pN/nm}$ |
| Equilibrium tether extraction | $R_t \gg h$, $J_0 = 0$ | $R_t = \sqrt{\kappa_b/(2\sigma)}$, $f_t = 2\pi\sqrt{2\kappa_b\sigma}$ | $R_t \approx 15\text{–}60\text{ nm}$, $f_t \approx 5\text{–}30\text{ pN}$ |
| Spherical vesicle curvature | $g = 0$, $J_0 = 0$ | $E_{\text{sphere}} = 4\pi(2\kappa_b + \bar{\kappa})$ (radius-independent) | $\sim 500\text{–}1200\text{ pN}\cdot\text{nm}$ ($\sim 120\text{–}300\,k_B T$) |
| Thin-plate thickness scaling | $\kappa_b / (K_A h^2)$ | $1/24$ (uncoupled leaflets) to $1/12$ (coupled) | $h \approx 3.5\text{–}4.0\text{ nm}$, $\kappa_b \approx 40\text{–}100\text{ pN}\cdot\text{nm}$ |

## 5. Worked Example: Synthetic Packing Parameter and Membrane Tether Inversion

Consider a synthetic amphiphile `SynthLipid-5` with $v = 0.92\text{ nm}^3$, $a_0 = 0.64\text{ nm}^2$, and $\ell_c = 1.85\text{ nm}$, forming a bilayer vesicle with $\kappa_b = 80.0\text{ pN}\cdot\text{nm}$ ($\approx 19.4\,k_B T$ at $298\text{ K}$) under membrane tension $\sigma = 0.040\text{ pN/nm}$.

1. **Packing parameter:** $P = \frac{0.92}{0.64 \times 1.85} = 0.777$, squarely in the planar bilayer regime ($1/2 \le P \le 1$).
2. **Equilibrium tether radius:** $R_t = \sqrt{\frac{80.0}{2 \times 0.040}} = \sqrt{1000} = 31.62\text{ nm}$.
3. **Tether holding force:** $f_t = 2\pi \sqrt{2(80.0)(0.040)} = 2\pi\sqrt{6.40} = 15.90\text{ pN}$.
4. **Inversion & identifiability check:** Verifying $f_t R_t / (2\pi) = (15.90 \times 31.62)/(2\pi) = 80.0\text{ pN}\cdot\text{nm}$ recovers $\kappa_b$, and $f_t / (4\pi R_t) = 0.040\text{ pN/nm}$ recovers $\sigma$. By contrast, a second synthetic bilayer with $\kappa_b' = 160.0\text{ pN}\cdot\text{nm}$ and $\sigma' = 0.020\text{ pN/nm}$ gives identical $f_t = 15.90\text{ pN}$ while doubling $R_t$ to $63.25\text{ nm}$.

## 6. Model Breakdown, Experimental Confounders, and Boundaries

### Model Breakdown & Experimental Confounders
- **High-curvature finite-thickness breakdown:** When $R_t \lesssim 10\text{ nm}$ (approaching $2h$), higher-order curvature terms ($J^4$), lipid tilt, and inter-leaflet area-difference elasticity invalidate simple quadratic Helfrich theory.
- **Cytoskeleton adhesion and membrane–cortex coupling:** In living cells, measured tether forces reflect effective tension $\sigma_{\text{eff}} = \sigma_{\text{bilayer}} + W_{\text{adh}}$ combining bilayer tension with cortical adhesion energy density; mistaking $\sigma_{\text{eff}}$ for bare lipid tension biases inferred $\kappa_b$.
- **Dynamic inter-leaflet slip friction:** Pulling a tether rapidly at speed $v_t$ creates relative sliding between outer and inner monolayers plus transmembrane protein drag, adding a viscous force excess $\Delta f \propto \eta_{\text{slip}} v_t$ above equilibrium $f_t$.
- **Curvature-driven lipid sorting:** In multi-component bilayers, cone-shaped lipids or curvature-sensing BAR domains partition preferentially into high-curvature tethers, lowering effective $J_0$-shifted tether force compared with homogeneous-composition predictions.

All parameters are synthetic instructional values with no wet-lab or clinical applicability.
