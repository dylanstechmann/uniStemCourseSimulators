# Cementitious Hydration, Water-to-Cement Porosity Scaling, and Thermal–Shrinkage Cover

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no ready-mix batch recipe, field curing schedule, or structural certification.

## 1. Hydration Stoichiometry, Gel–Space Ratio, and Strength Scaling

Portland cement hardens via exothermic silicate hydration into calcium silicate hydrate ($\text{C-S-H}$) gel and calcium hydroxide. Full hydration needs roughly $0.23\text{–}0.25$ water-to-cement mass ratio ($w/c$) chemically plus $\approx 0.19$ bound inside gel nanopores (total $w/c \approx 0.42$ without external curing water). In T. C. Powers' volumetric model at hydration degree $\alpha \in [0, 1]$, the **gel–space ratio** $X$ relates gel volume to total available hydrated space:

$$X = \frac{0.68\,\alpha}{0.32\,\alpha + (w/c)}.$$

Because capillary porosity $p_{\text{cap}}$ rises monotonically with $w/c$, compressive strength $f'_c$ drops steeply via Ryshkewitch porosity scaling, Abrams' law, or Powers' cubic gel–space scaling:

$$f'_c = f_0 \exp(-b\,p_{\text{cap}}), \qquad f'_c = \frac{A}{B^{w/c}}, \qquad f'_c = K_p X^3.$$

Raising $w/c$ from $0.45$ to $0.60$ cuts 28-day strength by $30\%\text{–}40\%$ while boosting permeability by roughly an order of magnitude.

## 2. Exothermic Temperature Rise, Restrained Stress, and Cover Diffusion

Hydration enthalpy $H_{\text{hyd}}$ ($\approx 350\text{–}450\text{ kJ/kg}$) drives an **adiabatic temperature rise** in thick pours, and restrained cooling ($\Delta T$) plus drying shrinkage ($\varepsilon_{\text{sh}}$) induce early-age tensile stress:

$$\Delta T_{\text{ad}} = \frac{m_c H_{\text{hyd}} \alpha}{\rho_{\text{conc}} c_p}, \qquad \sigma_{\text{res}} = K_R E_{\text{eff}}(\alpha_T \Delta T + \varepsilon_{\text{sh}}),$$

where $m_c$ is cement mass ($\text{kg/m}^3$), $\rho_{\text{conc}} \approx 2400\text{ kg/m}^3$, $c_p \approx 0.90\text{ kJ/(kg}\cdot\text{K)}$, $K_R \in [0, 1]$ is restraint, and $E_{\text{eff}}$ is creep-reduced modulus. Meanwhile, alkaline pore fluid ($\text{pH} \approx 12.5\text{–}13.5$) passivates rebar until carbonation or chloride ingress reaches clear cover $c_{\text{cov}}$ along Fickian square-root scaling $x_d(t) = K_d \sqrt{t} \implies t_{\text{crit}} = (c_{\text{cov}} / K_d)^2$.

## 3. First-Principles Derivation: Powers Volumetric Balance, Fickian Chloride Error-Function Solution, and Thermal-Cracking Threshold

### 3.1 Mass–Volume Conservation Derivation of Gel–Space Ratio and Abrams Scaling

Mix $1.00\text{ g}$ of anhydrous cement (specific volume $v_c = 1/\rho_c \approx 0.32\text{ cm}^3/\text{g}$) with $w/c\text{ g}$ of water ($v_w = 1.00\text{ cm}^3/\text{g}$), giving initial paste volume $V_0 = 0.32 + w/c$ ($\text{cm}^3$). When fraction $\alpha$ hydrates:
- Unhydrated cement occupies $V_{\text{unhyd}} = 0.32(1 - \alpha)$.
- Chemically bound water ($0.23\alpha\text{ g}$) contracts by $\approx 25\%$ into $0.17\alpha\text{ cm}^3$ (chemical shrinkage $0.06\alpha$), while gel pores hold $0.19\alpha\text{ cm}^3$. Summing reacted cement ($0.32\alpha$), bound water ($0.17\alpha$), and gel pores ($0.19\alpha$) yields hydration gel volume $V_{\text{gel}} = 0.68\alpha$.
- Remaining **capillary pore volume** equals initial volume minus unhydrated cement and gel:
  $$V_{\text{cap}} = \left(0.32 + \frac{w}{c}\right) - 0.32(1 - \alpha) - 0.68\alpha = \frac{w}{c} - 0.36\alpha.$$
  Capillary space vanishes ($V_{\text{cap}} \to 0$) near $w/c \approx 0.36\alpha$ ($0.42$ under sealed self-desiccation).
- Dividing $V_{\text{gel}}$ by hydrated space $V_{\text{gel}} + V_{\text{cap}} = 0.32\alpha + w/c$ proves Powers' gel–space ratio and capillary porosity:
  $$X = \frac{0.68\alpha}{0.32\alpha + w/c}, \qquad p_{\text{cap}} = \frac{w/c - 0.36\alpha}{0.32 + w/c}.$$

Taking logarithms of Powers' cubic law $f'_c = K_p X^3$ and expanding $\ln(0.32\alpha + w/c)$ linearly around a reference mix $w_0$ directly yields Abrams' exponential decay $f'_c \approx A B^{-w/c}$ with local base $\ln B \approx \frac{3}{0.32\alpha + w_0}$, explaining why small additions of mixing water erode strength exponentially.

### 3.2 Boltzmann Similarity Solution for Fickian Chloride Ingress

In saturated cover concrete facing constant surface chloride $C(0, t) = C_s$ with $C(x, 0) = 0$ ($x > 0$), 1D diffusion obeys $\frac{\partial C}{\partial t} = D_{\text{eff}} \frac{\partial^2 C}{\partial x^2}$. Defining Boltzmann similarity variable $\eta = \frac{x}{2\sqrt{D_{\text{eff}} t}}$, the chain rule ($\partial\eta/\partial t = -\eta/(2t)$, $\partial\eta/\partial x = 1/(2\sqrt{D_{\text{eff}} t})$) transforms the PDE into:

$$C''(\eta) + 2\eta\, C'(\eta) = 0 \implies C'(\eta) = C_1 e^{-\eta^2}.$$

Integrating from $0$ to $\eta$ and applying $C(0) = C_s$ and $C(\infty) = 0$ (using $\int_0^\infty e^{-s^2}\,ds = \sqrt{\pi}/2$) yields the complementary error-function profile:

$$C(x, t) = C_s\,\text{erfc}\!\left(\frac{x}{2\sqrt{D_{\text{eff}} t}}\right), \qquad \text{erfc}(\eta) = \frac{2}{\sqrt{\pi}}\int_\eta^\infty e^{-s^2}\,ds.$$

Setting $x = c_{\text{cov}}$ and $C = C_{\text{crit}}$ solves exactly for depassivation initiation time:

$$\eta_{\text{crit}} = \text{erfc}^{-1}\!\left(\frac{C_{\text{crit}}}{C_s}\right) \implies t_{\text{init}} = \frac{c_{\text{cov}}^2}{4 D_{\text{eff}}\,\eta_{\text{crit}}^2},$$

proving $x_d(t) = K_d \sqrt{t}$ with $K_d = 2\eta_{\text{crit}}\sqrt{D_{\text{eff}}}$ and explaining the $c_{\text{cov}}^2 / D_{\text{eff}}$ durability scaling.

### 3.3 Coupled Early-Age Thermal Balance, Restraint Compatibility, and Cracking Threshold

During early hydration inside a structural pour of characteristic half-thickness $L_c$ and thermal diffusivity $\kappa_{\text{th}} = k_{\text{conc}} / (\rho_{\text{conc}} c_p)$, core temperature evolves according to the heat equation with volumetric exothermic source $\dot{q}_{\text{hyd}} = m_c H_{\text{hyd}} (d\alpha / dt)$:

$$\rho_{\text{conc}} c_p \frac{\partial T}{\partial t} = k_{\text{conc}} \nabla^2 T + m_c H_{\text{hyd}} \frac{d\alpha}{dt}.$$

Comparing characteristic hydration timescale $\tau_{\text{hyd}}$ against conductive cooling time $\tau_{\text{cool}} = L_c^2 / \kappa_{\text{th}}$ defines the dimensionless Fourier number $\text{Fo} = \kappa_{\text{th}} \tau_{\text{hyd}} / L_c^2$. Thin slabs ($\text{Fo} \gg 1$) shed heat rapidly to ambient air, whereas thick mat foundations and piers ($\text{Fo} \ll 1$) trap heat nearly adiabatically ($\Delta T_{\text{core}} \to \Delta T_{\text{ad}} = m_c H_{\text{hyd}} \alpha / (\rho_{\text{conc}} c_p)$). Subsequently, as core cooling $\Delta T_{\text{drop}} > 0$ and drying shrinkage attempt free contraction $\varepsilon_{\text{free}} = -(\alpha_T \Delta T_{\text{drop}} + \varepsilon_{\text{sh}})$, foundation or reinforcement restraint $K_R$ restricts net shortening to $(1 - K_R)\varepsilon_{\text{free}}$, inducing elastic tensile strain $\varepsilon_{\text{el}} = \varepsilon_{\text{tot}} - \varepsilon_{\text{free}} = -K_R \varepsilon_{\text{free}}$. Incorporating early-age viscoelastic creep through effective modulus $E_{\text{eff}} = E_c / (1 + \varphi_{\text{cr}})$, cracking initiates once $\sigma_{\text{res}}$ exceeds early tensile strength $f_{ct}$:

$$\sigma_{\text{res}} = K_R E_{\text{eff}}(\alpha_T \Delta T_{\text{drop}} + \varepsilon_{\text{sh}}), \qquad \Delta T_{\text{crit}} = \frac{f_{ct}}{K_R E_{\text{eff}} \alpha_T} - \frac{\varepsilon_{\text{sh}}}{\alpha_T}.$$

## 4. Worked Example: Gel–Space Ratio, Adiabatic Rise, and Cover Initiation

Evaluate synthetic mix `SynthMix-6` ($w/c = 0.44$, $m_c = 380\text{ kg/m}^3$, $H_{\text{hyd}} = 400\text{ kJ/kg}$, $\rho_{\text{conc}} = 2400\text{ kg/m}^3$, $c_p = 0.90\text{ kJ/(kg}\cdot\text{K)}$, $A = 95.0\text{ MPa}$, $B = 8.0$, $\alpha = 0.80$).

1. **Powers ratio and strength:** $X = \frac{0.68(0.80)}{0.32(0.80) + 0.44} = 0.7816$, $p_{\text{cap}} = 0.200$, and $f'_c = 95.0 / 8.0^{0.44} = 38.05\text{ MPa}$ (raising $w/c$ to $0.60$ drops $f'_c$ by $28.3\%$ to $27.28\text{ MPa}$).
2. **Thermal rise, restrained stress, and cracking drop:** $\Delta T_{\text{ad}} = \frac{380(400)(0.80)}{2400(0.90)} = 56.30\text{ K}$. With $\alpha_T = 1.0 \times 10^{-5}\text{ K}^{-1}$, $E_{\text{eff}} = 18{,}000\text{ MPa}$, $K_R = 0.50$, and cooling $\Delta T = 25.0\text{ K}$, $\sigma_{\text{res}} = 2.25\text{ MPa}$. If early tensile strength is $f_{ct} = 2.70\text{ MPa}$ and drying shrinkage is $\varepsilon_{\text{sh}} = 0$, the critical cracking cooling drop is $\Delta T_{\text{crit}} = 2.70 / (0.50 \times 18{,}000 \times 1.0 \times 10^{-5}) = 30.0\text{ K}$, leaving only a $5.0\text{ K}$ thermal safety margin.
3. **Cover initiation scaling:** With $K_d = 6.0\text{ mm/yr}^{1/2}$, raising $c_{\text{cov}}$ from $30.0\text{ mm}$ to $45.0\text{ mm}$ extends $t_{\text{crit}}$ from $25.0\text{ yr}$ to $56.25\text{ yr}$. Using exact Fickian $\text{erfc}$ diffusion with $D_{\text{eff}} = 30.0\text{ mm}^2/\text{yr}$, $c_{\text{cov}} = 50.0\text{ mm}$, and $C_{\text{crit}}/C_s = 0.250$ ($\eta_{\text{crit}} = 0.8134$), $t_{\text{init}} = 50.0^2 / [4(30.0)(0.8134^2)] = 31.49\text{ yr}$.

## 5. Quantitative Scaling & Regime Comparison Table

| Cementitious Regime | Controlling Parameter | Scaling Relationship | Dominant Strength / Durability Impact |
| --- | --- | --- | --- |
| Dense low-$w/c$ paste | $w/c \le 0.40$, high $\alpha$ | $V_{\text{cap}} \to 0$, $X \to 0.94$ | Discontinuous pores; high strength, autogenous shrinkage risk |
| High-$w/c$ porous paste | $w/c \ge 0.55$ | $f'_c = A B^{-w/c}$, $D_{\text{eff}}$ jumps | Connected capillary pores erode strength and speed ingress |
| Mass-pour thermal core | Large $m_c H_{\text{hyd}}$, high $K_R$ | $\Delta T_{\text{ad}} \propto m_c \alpha$, $\sigma_{\text{res}} \propto K_R E_{\text{eff}} \alpha_T \Delta T$ | Early-age cracking when $\Delta T_{\text{drop}} > \Delta T_{\text{crit}}$ |
| Uncracked Fickian cover | Intact concrete, $c_{\text{cov}}$ | $t_{\text{init}} = c_{\text{cov}}^2 / (4 D_{\text{eff}} \eta_{\text{crit}}^2)$ | Quadratic cover payoff ($2\times$ cover yields $4\times$ initiation life) |
| Cracked cover bypass | Crack width $w_{\text{cr}} > 0.3\text{ mm}$ | Advective short-circuit along crack | Bypasses $c_{\text{cov}}^2$ diffusion barrier directly at rebar |

## 6. Model Breakdown & Field Confounders

Powers' volumetric model, Abrams' law, and constant-$D_{\text{eff}}$ diffusion break down under four field confounders:
1. **Interfacial transition zone (ITZ) and entrapped air:** Porous halos around coarse aggregates lower composite strength, while poor consolidation voids drop strength $\sim 5\%$ per $1\%$ entrapped air outside Abrams' law.
2. **Aging diffusivity and chloride binding:** Supplementary cementitious materials (slag, fly ash, silica fume) refine pores over time ($D_{\text{eff}}(t) \propto t^{-m}$), while $\text{C}_3\text{A}$ phases bind chlorides chemically into Friedel's salt.
3. **Capillary sorption and shrinkage cracks:** Cyclic wetting–drying draws saline water in by capillary convection far faster than diffusion, and early-age restraint cracks short-circuit cover protection locally.
4. **Non-operational boundaries:** All mix, enthalpy, and diffusivity values (`SynthMix-6`) are synthetic teaching quantities; no ready-mix batch recipe, admixture dosing, or curing schedule is supplied.
