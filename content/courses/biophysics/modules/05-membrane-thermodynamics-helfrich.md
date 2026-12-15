# Membrane Thermodynamics: Hydrophobic Effect, Packing Parameter, Helfrich Bending & Phase Transitions

**Course:** Biophysics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or experimental protocol claims.

## 1. Hydrophobic Self-Assembly and Critical Packing Parameter

Amphiphilic lipids aggregate spontaneously in water above a critical micelle or bilayer concentration because sequestering hydrocarbon tails releases ordered cage-like water shells (primarily an entropic gain at physiological temperature, $\Delta G_{\text{transfer}} \approx -\gamma_{\text{eff}} \Delta A_{\text{hydrophobic}}$). Whether amphiphiles assemble into spherical micelles, cylindrical micelles, planar bilayers, or inverted hexagonal phases is governed to first order by Israelachvili's dimensionless **critical packing parameter**:

$$P = \frac{v}{a_0 \ell_c},$$

where $v$ is the hydrocarbon tail volume, $a_0$ is the optimal equilibrium headgroup area at the hydrophobic–water interface, and $\ell_c$ is the critical maximum extended tail length.
- **$P < 1/3$:** Conical single-chain surfactants with bulky headgroups form spherical micelles.
- **$1/3 < P < 1/2$:** Truncated cones pack into cylindrical micelles.
- **$1/2 \le P \le 1$:** Cylindrical two-tailed phospholipids (e.g., phosphatidylcholine) favor planar bilayers and closed vesicles.
- **$P > 1$:** Small headgroups with bulky polyunsaturated or splayed tails (e.g., phosphatidylethanolamine or cholesterol-enriched mixtures) generate negative spontaneous curvature and inverted ($H_{II}$) phases.

## 2. Helfrich Membrane Bending Energy and Tether Mechanics

On length scales large compared with bilayer thickness ($\sim 4\text{–}5\text{ nm}$), a fluid lipid bilayer resists out-of-plane bending rather than in-plane static shear. Helfrich's curvature free-energy functional integrates over membrane surface area $A$:

$$E_{\text{bend}} = \int_A \left[\frac{\kappa_b}{2}\left(c_1 + c_2 - c_0\right)^2 + \bar{\kappa}\, c_1 c_2\right] dA + \sigma \Delta A,$$

where $c_1, c_2$ are the two principal curvatures ($1/R_1, 1/R_2$), $c_0$ is the spontaneous curvature, $\kappa_b$ is the bending modulus (typically $10\text{–}25\,k_B T$, or $\approx 40\text{–}100\text{ pN}\cdot\text{nm}$), $\bar{\kappa}$ is the Gaussian curvature modulus, and $\sigma$ is the lateral membrane tension (units $\text{pN/nm}$ or $\text{mN/m}$).

Notice a striking scale invariance for a symmetric ($c_0 = 0$) closed spherical vesicle of radius $R$ ($c_1 = c_2 = 1/R$, surface area $4\pi R^2$):

$$E_{\text{sphere}} = \left[\frac{\kappa_b}{2}\left(\frac{2}{R}\right)^2 + \frac{\bar{\kappa}}{R^2}\right] (4\pi R^2) = 4\pi(2\kappa_b + \bar{\kappa}).$$

The radius $R$ cancels completely! Every spherical vesicle of the same symmetric bilayer costs the same total bending energy regardless of size, while the thermal bending persistence scale grows exponentially as $\xi_p \sim a \exp(4\pi \kappa_b / 3 k_B T)$.

When an optical trap or micropipette pulls a thin cylindrical membrane tether of radius $R_t$ and length $L$ at fixed membrane tension $\sigma$ ($c_1 = 1/R_t, c_2 = 0, c_0 = 0$), minimizing total energy $E(R_t, L) = \left(\frac{\kappa_b}{2 R_t^2} + \sigma\right)(2\pi R_t L)$ with respect to $R_t$ at fixed $L$ balances bending expansion against tension contraction:

$$R_t = \sqrt{\frac{\kappa_b}{2\sigma}}, \qquad F_t = \frac{\partial E}{\partial L} = 2\pi \sqrt{2\kappa_b \sigma}.$$

Observing tether force $F_t$ alone yields only the product $\kappa_b \sigma$; resolving $\kappa_b$ and $\sigma$ separately requires an independent measurement of $R_t$ or an independent tension step.

## 3. Bilayer Area Expansion and Cooperative Gel–Fluid Melting

In-plane stretching of a lipid bilayer is much stiffer than bending, governed by the area compressibility modulus $K_A$ (typically $180\text{–}250\text{ mN/m} = \text{pN/nm}$): $\sigma = K_A (\Delta A / A_0)$. Because membrane thickness $h$ and $K_A$ couple via thin-plate elasticity, $\kappa_b \propto K_A h^2$ (specifically $\kappa_b = K_A h^2 / 24$ for uncoupled leaflets or $K_A h^2 / 12$ for coupled elastic plates). Across the main acyl-chain melting transition temperature $T_m$, cooperative domain clusters of size $N_{\text{coop}}$ switch between ordered gel ($L_\beta$) and fluid ($L_\alpha$) states with apparent van 't Hoff enthalpy $\Delta H_{\text{vH}} = N_{\text{coop}} \Delta H_{\text{monomer}}$.

## 4. Worked Example: Synthetic Packing Parameter and Membrane Tether Inversion

Consider a synthetic amphiphile `SynthLipid-5` with tail volume $v = 0.92\text{ nm}^3$, headgroup area $a_0 = 0.64\text{ nm}^2$, and critical tail length $\ell_c = 1.85\text{ nm}$, forming a bilayer vesicle with bending modulus $\kappa_b = 80.0\text{ pN}\cdot\text{nm}$ ($\approx 19.4\,k_B T$ at $298\text{ K}$) under membrane tension $\sigma = 0.040\text{ pN/nm}$.

1. **Packing parameter:** $P = \frac{0.92}{0.64 \times 1.85} = \frac{0.92}{1.184} = 0.777$, lying squarely in the planar bilayer regime ($1/2 \le P \le 1$).
2. **Equilibrium tether radius:** $R_t = \sqrt{\frac{80.0}{2 \times 0.040}} = \sqrt{1000} = 31.62\text{ nm}$.
3. **Tether holding force:** $F_t = 2\pi \sqrt{2(80.0)(0.040)} = 2\pi \sqrt{6.40} = 2\pi (2.5298) = 15.90\text{ pN}$.
4. **Identifiability check:** A second synthetic bilayer with $\kappa_b' = 160.0\text{ pN}\cdot\text{nm}$ and $\sigma' = 0.020\text{ pN/nm}$ yields the exact same product $\kappa_b' \sigma' = 3.20$ and hence identical $F_t = 15.90\text{ pN}$, while doubling $R_t$ to $63.25\text{ nm}$.

## 5. Model Assumptions and Boundaries

Helfrich theory assumes small curvature relative to inverse bilayer thickness ($R_t \gg h$), zero inter-leaflet slip friction at equilibrium, and no embedded cytoskeleton or cortical pressure. Packing parameters use geometric averages that neglect headgroup hydration dynamics and counterion bridging. All parameters are synthetic instructional values with no wet-lab or clinical applicability.
