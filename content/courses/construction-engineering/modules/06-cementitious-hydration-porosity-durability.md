# Cementitious Hydration, Water-to-Cement Porosity Scaling, and Thermal–Shrinkage Cover

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no ready-mix batch recipe, field curing schedule, or structural certification.

## 1. Hydration Stoichiometry and Powers Gel–Space Ratio

Portland cement hardens through exothermic hydration reactions between calcium silicates and water, producing calcium silicate hydrate ($\text{C-S-H}$) gel and calcium hydroxide. Complete chemical hydration of ordinary cement requires a water-to-cement mass ratio $(w/c)$ of roughly $0.23\text{–}0.25$, plus roughly $0.19$ by mass of gel-pore water physically bound inside $\text{C-S-H}$ nanopores, totaling a minimum stoichiometric plus gel-water ratio near $w/c \approx 0.42$ for full hydration without external water ingress.

In T. C. Powers' classic volumetric model, each unit mass of cement hydrated to degree $\alpha \in [0, 1]$ generates solid hydration product volume $2.06\, v_c \alpha$ (where specific volume of unhydrated cement is $v_c \approx 0.32\text{ cm}^3/\text{g}$ and water is $1.00\text{ cm}^3/\text{g}$). Neglecting entrapped air, the **gel-space ratio** $X$—the ratio of solid hydration gel volume to the sum of gel volume plus capillary pore space—is:

$$X = \frac{0.68\,\alpha}{0.32\,\alpha + (w/c)}.$$

At $\alpha = 1.0$, setting $w/c = 0.40$ gives $X = 0.68 / 0.72 = 0.944$, whereas raising $w/c$ to $0.70$ drops $X$ to $0.68 / 1.02 = 0.667$, leaving large interconnected capillary pores that weaken strength and accelerate fluid permeation.

## 2. Abrams Water-to-Cement Law and Exponential Porosity Scaling

Because capillary porosity $p_{\text{cap}}$ rises monotonically with $w/c$ (at fixed degree of hydration $\alpha$), compressive strength $f'_c$ drops exponentially with porosity—a construction-materials manifestation of Ryshkewitch porosity scaling:

$$f'_c = f_0 \exp(-b\, p_{\text{cap}}), \qquad f'_c = \frac{A}{B^{w/c}}, \qquad \text{or} \qquad f'_c = K_p X^3.$$

Duff Abrams' empirical law $f'_c = A / B^{w/c}$ (for synthetic positive constants $A, B > 1$) captures the steep penalty of adding excess mixing water for workability: increasing $w/c$ from $0.45$ to $0.60$ at fixed cement hydration can reduce 28-day strength by $30\%\text{–}40\%$ while simultaneously raising permeability by an order of magnitude.

## 3. Exothermic Hydration Rise, Thermal Strain, and Drying Shrinkage

Because cement hydration releases exothermic heat $H_{\text{hyd}}$ ($\approx 350\text{–}450\text{ kJ/kg}$ of reacted cement), thick structural pours undergo an **adiabatic temperature rise** bounded by:

$$\Delta T_{\text{ad}} = \frac{m_c\, H_{\text{hyd}}\, \alpha}{\rho_{\text{conc}}\, c_p},$$

where $m_c$ is cement content ($\text{kg/m}^3$), $\rho_{\text{conc}}$ is concrete density ($\approx 2400\text{ kg/m}^3$), and $c_p$ is specific heat capacity ($\approx 0.90\text{ kJ/(kg}\cdot\text{K)}$). As the core cools back toward ambient temperature or dries, restrained thermal contraction ($\varepsilon_{\text{th}} = \alpha_T \Delta T$) and drying shrinkage ($\varepsilon_{\text{sh}}$) induce tensile stress if external foundations or embedded rebar restrain free shortening:

$$\sigma_{\text{res}} = K_R\, E_{\text{eff}}\, (\alpha_T \Delta T + \varepsilon_{\text{sh}}),$$

where $K_R \in [0, 1]$ is the degree of restraint and $E_{\text{eff}}$ is the creep-reduced effective modulus. When $\sigma_{\text{res}}$ exceeds early-age concrete tensile strength $f_{ct}$ ($\approx 0.3\text{–}0.5\sqrt{f'_c}\text{ MPa}$), early-age shrinkage cracking opens pathways to embedded reinforcement.

## 4. Diffusive Ingress Scaling and Concrete Cover Mechanics

Reinforced concrete relies on high alkaline pore solution ($\text{pH} \approx 12.5\text{–}13.5$) to passivate embedded steel against corrosion. Environmental carbonation ($\text{CO}_2$ neutralization) or chloride penetration follows Fickian diffusion scaling, where the critical threshold penetration front advances approximately with the square root of exposure time $t$:

$$x_d(t) = K_d \sqrt{t} \implies t_{\text{crit}} = \left(\frac{c_{\text{cov}}}{K_d}\right)^2,$$

where $c_{\text{cov}}$ is clear concrete cover over the outermost bar and $K_d \propto \sqrt{D_{\text{eff}}}$ scales with capillary pore connectivity. Because $t_{\text{crit}} \propto c_{\text{cov}}^2$, increasing clear cover from $25\text{ mm}$ to $50\text{ mm}$ quadruples idealized diffusion-initiation time—provided cover concrete does not crack from restrained shrinkage or plastic settlement!

## 5. Worked Example: Gel–Space Ratio, Adiabatic Rise, and Cover Scaling

Evaluate a synthetic structural concrete mixture (`SynthMix-6`) with $w/c = 0.44$, cement mass $m_c = 380\text{ kg/m}^3$, hydration enthalpy $H_{\text{hyd}} = 400\text{ kJ/kg}$, $\rho_{\text{conc}} = 2400\text{ kg/m}^3$, $c_p = 0.90\text{ kJ/(kg}\cdot\text{K)}$, Abrams constants $A = 95.0\text{ MPa}$ and $B = 8.0$, and hydration degree $\alpha = 0.80$.

1. **Powers gel–space ratio:**
   $$X = \frac{0.68(0.80)}{0.32(0.80) + 0.44} = \frac{0.544}{0.256 + 0.44} = \frac{0.544}{0.696} = 0.7816.$$
2. **Abrams strength estimate:**
   $$f'_c = \frac{95.0}{8.0^{0.44}} = \frac{95.0}{2.4967} = 38.05\text{ MPa}.$$
   If extra water raises $w/c$ to $0.60$, strength drops to $95.0 / 8.0^{0.60} = 95.0 / 3.4822 = 27.28\text{ MPa}$ (a $28.3\%$ loss).
3. **Adiabatic temperature rise at $\alpha = 0.80$:**
   $$\Delta T_{\text{ad}} = \frac{380 \times 400 \times 0.80}{2400 \times 0.90} = \frac{121{,}600}{2160} = 56.30\text{ K}.$$
4. **Restrained thermal tensile stress:** With $\alpha_T = 1.0 \times 10^{-5}\text{ K}^{-1}$, $E_{\text{eff}} = 18{,}000\text{ MPa}$, restraint $K_R = 0.50$, and core-to-ambient cooling $\Delta T = 25.0\text{ K}$:
   $$\sigma_{\text{res}} = 0.50 \times 18{,}000 \times 1.0 \times 10^{-5} \times 25.0 = 2.25\text{ MPa}.$$
5. **Cover durability scaling:** For synthetic diffusivity coefficient $K_d = 6.0\text{ mm/yr}^{1/2}$, increasing clear cover from $30.0\text{ mm}$ to $45.0\text{ mm}$ expands initiation time from $(30/6)^2 = 25.0\text{ yr}$ to $(45/6)^2 = 56.25\text{ yr}$ ($2.25\times$ longer).

## 6. Model Assumptions and Non-Operational Boundaries

Abrams' law assumes full compaction (no honeycombing air voids) and constant aggregate–paste bond; supplementary cementitious materials (slag, fly ash, silica fume) alter both $H_{\text{hyd}}$ and pore tortuosity $K_d$. Fickian $x_d \propto \sqrt{t}$ fails immediately where cracks bypass cover concrete. All parameters are synthetic teaching quantities; no batch-plant mix design, admixture dosing, or curing-temperature recipe is supplied.
