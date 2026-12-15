# Case Analysis: Model Discrimination and Parameter Identifiability in Heat and Mass Transfer

**Course:** Heat and Mass Transfer (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no experimental instrumentation certification or regulatory validation claims.

## 1. Why Scalar Matches Fail to Identify Underlying Parameters

Matching a single steady temperature drop, heat rate, or mass flux rarely identifies constituent transport parameters uniquely because multiple physical resistances combine algebraically into an effective parameter. Three recurring non-uniqueness degeneracies arise across heat and mass transfer:
1. **Conduction–convection series degeneracy:** observing a single steady wall temperature $T_{\text{wall}} = T_\infty + q''(L_w/k_w + 1/h)$ constrains only the sum $R''_{\text{tot}} = L_w/k_w + 1/h$. Increasing wall conductivity $k_w$ while decreasing $h$ leaves $T_{\text{wall}}$ completely unchanged!
2. **Mixed convection–radiation degeneracy:** a heated surface in air loses heat via $q'' = (h + h_{\text{rad}})(T_s - T_\infty)$ when $T_s - T_\infty$ is small; a single temperature reading cannot separate convective $h$ from surface emissivity $\varepsilon$.
3. **Heat-exchanger $(UA, C_r)$ and diffusion $(h_m, D_{AB})$ degeneracies:** a single exchanger duty measurement constrains only $\varepsilon(\text{NTU}, C_r)\,C_{\min}$, while a steady two-film mass flux constrains only overall $K_L$.

## 2. Orthogonal Perturbations That Break Parameter Degeneracies

Breaking each degeneracy requires changing an experimental or geometric control variable to which the competing terms scale differently:
- **Varying wall thickness $L_w$ or flow Reynolds number $Re_D$:** in $R''_{\text{tot}} = L_w/k_w + 1/h$, plotting $R''_{\text{tot}}$ versus $L_w$ yields slope $1/k_w$ and intercept $1/h$ (Wilson-plot method: plotting $1/U$ vs. $u_m^{-0.8}$ isolates $h_i^{-1}$ from fixed wall/fouling resistances).
- **Varying surface temperature level or evacuating the chamber:** radiation scales as $\varepsilon \sigma (T_s^4 - T_{\text{sur}}^4)$ ($h_{\text{rad}} \propto T_m^3$) whereas air convection $h$ depends weakly on absolute $T_m$, and vacuum evacuation drives $h \to 0$ leaving pure radiation.
- **Varying fluid velocity or exchanger flow rates:** separates $k_L$ from $k_G$ in two-film mass transfer and isolates $UA$ from $C_r$ in heat exchangers.

## 3. Worked Example: Separating $(L_w/k_w)$ from $(1/h)$ Across Two Thicknesses

Two synthetic insulated walls both exhibit identical total thermal resistance $R''_{\text{tot}} = 0.0250\text{ m}^2\cdot\text{K/W}$ at $L_w = 0.020\text{ m}$:
- Model M1 ($k_w = 2.00\text{ W}/(\text{m}\cdot\text{K})$, $h = 66.67\text{ W}/(\text{m}^2\cdot\text{K})$): $R''_{\text{tot}}(0.020) = 0.0100 + 0.0150 = 0.0250\text{ m}^2\cdot\text{K/W}$.
- Model M2 ($k_w = 4.00\text{ W}/(\text{m}\cdot\text{K})$, $h = 50.00\text{ W}/(\text{m}^2\cdot\text{K})$): $R''_{\text{tot}}(0.020) = 0.0050 + 0.0200 = 0.0250\text{ m}^2\cdot\text{K/W}$.

Testing a second thickness $L_w = 0.060\text{ m}$ at identical flow $h$ splits the two models immediately:
- M1 predicts $R''_{\text{tot}}(0.060) = 0.0300 + 0.0150 = 0.0450\text{ m}^2\cdot\text{K/W}$.
- M2 predicts $R''_{\text{tot}}(0.060) = 0.0150 + 0.0200 = 0.0350\text{ m}^2\cdot\text{K/W}$, resolving $k_w$ and $h$ uniquely.

## 4. Model Assumptions and Scope Boundaries

Wilson plots and thickness-sweep regressions require constant $h$ across thickness changes (constant surface roughness and geometry) and zero unaccounted contact resistance. Synthetic pedagogical models only.
