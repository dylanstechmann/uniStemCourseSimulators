# Convective Mass Transfer and the Heat–Mass Analogy

**Course:** Heat and Mass Transfer (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no industrial scrubber licensing or atmospheric dispersion regulatory claims.

## 1. Concentration Boundary Layers and Dimensionless Transport Groups

When a fluid flows past a dissolving, subliming, evaporating, or reactive interface, species $A$ diffuses away from the wall into a moving **concentration boundary layer** of thickness $\delta_c(x)$. In the dilute, low-mass-flux limit where interfacial blowing velocity $v_s$ is negligible, defining the **convective mass transfer coefficient** $h_m$ ($\text{m/s}$) via $N''_{A,s} = h_m (c_{A,s} - c_{A,\infty})$ yields an exact dimensionless correspondence with convective heat transfer:

$$Sh = \frac{h_m L}{D_{AB}} \leftrightarrow Nu = \frac{h L}{k_f}, \qquad Sc = \frac{\nu}{D_{AB}} \leftrightarrow Pr = \frac{\nu}{\alpha}, \qquad Le = \frac{\alpha}{D_{AB}} = \frac{Sc}{Pr}.$$

Here the **Sherwood number** $Sh$ equals the dimensionless wall concentration gradient, the **Schmidt number** $Sc$ measures momentum diffusivity relative to molecular mass diffusivity ($Sc \sim 0.6\text{–}2.5$ in gases, $Sc \sim 500\text{–}2000$ in liquids), and the **Lewis number** $Le$ compares thermal diffusivity against mass diffusivity, dictating how quickly temperature and concentration fields equilibrate relative to each other.

## 2. First-Principles Derivation

### 2.1 Concentration Boundary-Layer Isomorphism and $\delta/\delta_c \sim Sc^{1/3}$

For steady, 2D, incompressible, constant-property, dilute boundary-layer flow ($Re_x \gg 1$, $Pe_{m,x} = Re_x Sc \gg 1$) without homogeneous chemical reaction ($\dot{R}_A = 0$) and with negligible wall blowing ($v(x, 0) \approx 0$), species conservation simplifies identically to the thermal boundary-layer PDE:

$$u\frac{\partial c_A}{\partial x} + v\frac{\partial c_A}{\partial y} = D_{AB}\frac{\partial^2 c_A}{\partial y^2}, \qquad N''_{A,s} = -D_{AB}\left.\frac{\partial c_A}{\partial y}\right|_{y=0} = h_m (c_{A,s} - c_{A,\infty}).$$

Normalizing $c_A^* = (c_A - c_{A,s}) / (c_{A,\infty} - c_{A,s})$, $u^* = u / u_\infty$, $x^* = x / L$, and $y^* = y / L$ transforms the momentum, energy, and species PDEs into identical dimensionless operators:

$$u^*\frac{\partial T^*}{\partial x^*} + v^*\frac{\partial T^*}{\partial y^*} = \frac{1}{Re_L Pr}\frac{\partial^2 T^*}{\partial y^{*2}}, \qquad u^*\frac{\partial c_A^*}{\partial x^*} + v^*\frac{\partial c_A^*}{\partial y^*} = \frac{1}{Re_L Sc}\frac{\partial^2 c_A^*}{\partial y^{*2}}.$$

Provided geometry and boundary conditions match (constant $T_s \leftrightarrow$ constant $c_{A,s}$, or constant $q''_s \leftrightarrow$ constant $N''_{A,s}$), every boundary-layer scale relation transfers verbatim under $(Pr, Nu) \mapsto (Sc, Sh)$:
- For laminar boundary layers ($Sc \gtrsim 0.6$), velocity inside the concentration layer scales as $u \sim u_\infty (\delta_c / \delta)$, so advection $u_\infty (\delta_c / \delta)(\Delta c_A / x)$ balances diffusion $D_{AB}\Delta c_A / \delta_c^2$, yielding:
  $$\frac{\delta}{\delta_c} \sim Sc^{1/3}, \qquad \frac{\delta_t}{\delta_c} = \frac{\delta/\delta_c}{\delta/\delta_t} \sim \left(\frac{Sc}{Pr}\right)^{1/3} = Le^{1/3}.$$
- Because aqueous liquids carry $Sc \sim 10^3$, their concentration boundary layers are roughly $10\times$ thinner than their velocity boundary layers, producing sharp wall concentration gradients and high Sherwood numbers even at moderate Reynolds numbers.

### 2.2 Chilton–Colburn Heat–Mass Analogy and Sherwood Limits

Defining the mass-transfer Stanton number $St_M = \frac{h_m}{u_\infty} = \frac{Sh}{Re\,Sc}$ alongside the thermal Stanton number $St_H = \frac{h}{\rho c_p u_\infty} = \frac{Nu}{Re\,Pr}$, Pohlhausen's similarity solution (Module 5) and turbulent eddy-diffusivity correlations (for $0.6 \le Pr \le 60$ and $0.6 \le Sc \le 3000$) equate both **Colburn $j$-factors** to one-half the local skin-friction coefficient:

$$j_H \equiv St_H\,Pr^{2/3} = \frac{C_f}{2} = St_M\,Sc^{2/3} \equiv j_M.$$

Dividing $j_H = j_M$ cancels the unknown hydrodynamic velocity $u_\infty$ and wall friction $C_f$ completely, proving the **Chilton–Colburn heat–mass transfer relation**:

$$\frac{h}{\rho c_p\,u_\infty}\,Pr^{2/3} = \frac{h_m}{u_\infty}\,Sc^{2/3} \implies \frac{h}{h_m} = \rho c_p\left(\frac{Sc}{Pr}\right)^{2/3} = \rho c_p\,Le^{2/3}, \qquad h_m = \frac{h}{\rho c_p\,Le^{2/3}}.$$

Equivalently, replacing $(Nu, Pr)$ with $(Sh, Sc)$ produces canonical **Sherwood number limits**:
- **Laminar flat plate ($Re_L < 5 \times 10^5$, $Sc \ge 0.6$):** $Sh_x = 0.332\,Re_x^{1/2}\,Sc^{1/3}$ and $\overline{Sh}_L = 0.664\,Re_L^{1/2}\,Sc^{1/3}$.
- **Turbulent smooth tube ($Re_D \ge 10^4$, $0.6 \le Sc \le 160$):** $Sh_D = 0.023\,Re_D^{4/5}\,Sc^{0.4}$ (or Gnielinski with $Pr \mapsto Sc$ for high-$Sc$ liquids up to $Sc \approx 2000$).
- **Sphere in cross-flow (Ranz–Marshall):** $\overline{Sh}_D = 2 + 0.6\,Re_D^{1/2}\,Sc^{1/3}$, converging rigorously to exact stagnant spherical diffusion $Sh_D \to 2$ as $Re_D \to 0$.

### 2.3 Two-Film Interfacial Resistance Derivation ($1/K_L = 1/k_L + 1/(H_c k_G)$)

When solute $A$ transfers from a bulk gas stream ($c_{A,G}$) into a bulk liquid stream ($c_{A,L}$) across a phase boundary, concentration jumps discontinuously across the interface due to thermodynamic phase partitioning even though chemical potential is continuous. Under **Whitman's two-film theory**, steady molar flux $N''_A$ with zero interfacial accumulation passes sequentially through a gas-side film of coefficient $k_G$ and a liquid-side film of coefficient $k_L$:

$$N''_A = k_G\,(c_{A,G} - c_{A,Gi}) = k_L\,(c_{A,Li} - c_{A,L}).$$

Interfacial concentrations $(c_{A,Gi}, c_{A,Li})$ are experimentally inaccessible, but local phase equilibrium links them linearly in the dilute limit via the dimensionless **Henry partition constant** $H_c$:

$$c_{A,Gi} = H_c\,c_{A,Li} \qquad \left(H_c = \frac{H_{\text{Henry}}}{R_u T}\right).$$

Define the bulk-gas-equivalent equilibrium liquid concentration $c_{A,L}^* = c_{A,G} / H_c$ (the liquid concentration that would sit in equilibrium with bulk gas $c_{A,G}$). Expressing the overall liquid-basis driving force $c_{A,L}^* - c_{A,L}$ as the sum of gas-side and liquid-side drops eliminates $(c_{A,Gi}, c_{A,Li})$ identically:

$$c_{A,L}^* - c_{A,L} = \left(\frac{c_{A,G} - c_{A,Gi}}{H_c}\right) + \left(c_{A,Li} - c_{A,L}\right) = \frac{N''_A}{H_c k_G} + \frac{N''_A}{k_L} = N''_A\left(\frac{1}{k_L} + \frac{1}{H_c k_G}\right).$$

Defining the overall liquid-side mass transfer coefficient $K_L$ via $N''_A = K_L (c_{A,L}^* - c_{A,L})$ proves the **two-film resistance addition law** (and symmetrically on a gas basis with $c_{A,G}^* = H_c c_{A,L}$):

$$\frac{1}{K_L} = \frac{1}{k_L} + \frac{1}{H_c k_G}, \qquad \frac{1}{K_G} = \frac{1}{k_G} + \frac{H_c}{k_L}, \qquad K_L = H_c\,K_G.$$

This exact resistance decomposition predicts phase-control regimes quantitatively:
- **Sparingly soluble gases ($H_c \gg 1$, e.g., $\text{O}_2, \text{N}_2, \text{CH}_4$ in water):** $1/(H_c k_G) \ll 1/k_L$, so $K_L \approx k_L$ (**liquid-film controlled**; agitating the liquid speeds absorption while boosting gas speed barely helps).
- **Highly soluble gases ($H_c \ll 1$, e.g., $\text{NH}_3, \text{HCl}$ in water):** $H_c / k_L \ll 1/k_G$, so $K_G \approx k_G$ (**gas-film controlled**; boosting gas-phase turbulence governs absorption rate).

## 3. Quantitative Scaling and Regime Comparison

| Mass-Convection Regime | Dimensionless Range | Governing Correlation / Relation | Thickness / Resistance Scaling | Controlling Physics |
| --- | --- | --- | --- | --- |
| Gas laminar plate | $Sc \approx 0.6\text{–}2.5$, $Re_L < 5 \times 10^5$ | $\overline{Sh}_L = 0.664\,Re_L^{1/2}\,Sc^{1/3}$ | $\delta_c \approx \delta_t \approx \delta$ ($Le \sim 1$) | Comparable momentum, heat, mass diffusion |
| Liquid laminar plate | $Sc \approx 500\text{–}2000$ | $\overline{Sh}_L = 0.664\,Re_L^{1/2}\,Sc^{1/3}$ | $\delta_c \approx 0.1\,\delta$, $Le \sim 100$ | Ultra-thin wall concentration sublayer |
| Turbulent internal pipe | $Re_D \ge 10^4$, smooth | $Sh_D = 0.023\,Re_D^{0.8}\,Sc^{0.4}$ (or Gnielinski) | $h_m \propto u_m^{0.8} D^{-0.2} Sc^{-0.6}$ | Viscous sublayer dominates high-$Sc$ liquids |
| Stagnant / slow sphere | $Re_D \to 0$ | $\overline{Sh}_D = 2 + 0.6\,Re_D^{1/2}\,Sc^{1/3}$ | Floor $h_m = 2 D_{AB} / D$ | Pure radial spherical diffusion limit |
| Sparingly soluble absorption | $H_c \gg 1$ ($1/k_L \gg 1/(H_c k_G)$) | $K_L \approx k_L$ | Liquid film holds $> 95\%$ resistance | Increase liquid-side shear or surface renewal |
| Highly soluble absorption | $H_c \ll 1$ ($1/k_G \gg H_c/k_L$) | $K_G \approx k_G$ | Gas film holds $> 95\%$ resistance | Increase gas velocity or interfacial area |

## 4. Worked Example: Tube Mass Convection and Chilton–Colburn Prediction

Suppose dry air ($\rho c_p = 1180\text{ J}/(\text{m}^3\cdot\text{K})$, $k_f = 0.0265\text{ W}/(\text{m}\cdot\text{K})$, $Pr = 0.710$, $Le = 1.12$) flows turbulently at $Re_D = 25{,}000$ inside a tube ($D = 0.0250\text{ m}$) coated with a slightly soluble volatile film ($c_{A,s} = 0.0500\text{ mol/m}^3$, $c_{A,\infty} = 0$):
1. Dittus–Boelter heat transfer: $Nu_D = 0.023(25{,}000)^{0.8}(0.710)^{0.4} = 66.16$, giving $h = \frac{66.16 \times 0.0265}{0.0250} = 70.13\text{ W}/(\text{m}^2\cdot\text{K})$.
2. Chilton–Colburn analogy: $h_m = \frac{h}{\rho c_p\,Le^{2/3}} = \frac{70.13}{1180 \times (1.12)^{2/3}} = \frac{70.13}{1180 \times 1.0785} = 0.05511\text{ m/s}$.
3. Molar evaporation flux: $N''_A = 0.05511(0.0500 - 0) = 2.755 \times 10^{-3}\text{ mol}/(\text{m}^2\cdot\text{s})$. (Checking directly via $Sc = Le \cdot Pr = 0.7952$ confirms $Sh_D = 0.023(25{,}000)^{0.8}(0.7952)^{0.4} = 69.23$—matching Chilton–Colburn within $1\%$.)

## 5. Model Breakdown and Experimental Confounders

- **High mass-transfer blowing / suction (Ackermann correction):** When large vaporization or condensation fluxes induce normal wall velocity $v_s = N''_{A,s} / c$, blowing thickens the boundary layer and lowers both $h$ and $h_m$ below zero-flux Chilton–Colburn predictions by factor $\ln(1 + B_M) / B_M < 1$.
- **High-Schmidt-number turbulent sublayer divergence ($Sc > 1000$):** In liquids, mass resistance sits deep inside the viscous sublayer where eddy diffusivity decays as $y^3$ rather than $y^2$; turbulent liquid $Sh$ shifts toward $Sc^{1/3}$ (or $Sc^{1/4}$ near free gas–liquid interfaces under surface-renewal theory, $k_L \propto D_{AB}^{1/2}$) rather than Dittus–Boelter $Sc^{0.4}$.
- **Homogeneous reaction inside the boundary layer (Hatta enhancement):** Fast chemical reaction of dissolved solute within the liquid film steepens the wall concentration gradient (enhancement factor $E = \mathrm{Ha} / \tanh\mathrm{Ha} > 1$), decoupling $h_m$ completely from inert heat transfer $h$.
- **Interfacial surfactants and Marangoni convection:** Trace amphiphilic impurities immobilize mobile gas–liquid interfaces, dropping $k_L$ by $30\text{–}70\%$, whereas surface-tension gradients driven by local concentration variations can stir interfacial eddies and boost $k_L$ unpredictably.
- **Radiative heating and thermal-vs.-mass boundary mismatch:** If an evaporating test surface also absorbs radiation or has dry inactive patches (unheated/unwetted starting lengths), $T_s$ and $c_{A,s}$ boundary conditions no longer match, breaking $h/h_m = \rho c_p Le^{2/3}$.

All concentrations, partition constants, and flow parameters above are synthetic pedagogical models without industrial scrubber licensing or atmospheric dispersion regulatory claims.
