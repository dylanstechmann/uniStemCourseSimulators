# Sterilization Physics, Polymer Thermal-Hydrolytic Margins, and Shelf-Life Scaling

**Course:** Biomedical Engineering Design (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative design instruction; excludes clinical trials, regulatory submissions, and human dosing.

## 1. Thermal Lethality ($F_0$) and Glass-Transition Constraints

Sterilizing reusable or disposable biomedical hardware exposes polymers, adhesives, and sensor housings to elevated heat, moisture, chemical vapor, or ionizing radiation. In moist-heat sterilization cycles, cumulative thermal lethality equivalent to minutes at reference temperature $T_{\text{ref}} = 121.1^\circ\text{C}$ is quantified by $F_0$:

$$F_0 = \int_0^{t_{\text{cycle}}} 10^{(T(t) - 121.1)/z}\,dt,$$

where the kinetic $z$-value ($\approx 10.0^\circ\text{C}$ for standard reference spores) represents the temperature increase required to accelerate decimal reduction rate tenfold (cutting $D$-value by $10\times$). Simultaneously, structural thermoplastics must preserve a positive thermal margin below their glass-transition temperature $T_g$ (or heat-deflection temperature):

$$\Delta T_{\text{margin}} = T_g - T_{\text{proc}} > 0.$$

Exceeding $T_g$ triggers rubbery softening, stress relaxation, and dimensional warpage that breaks precision fluidic or optical tolerances.

## 2. Radiation Chain Scission and Molecular Weight Degradation

Gamma or electron-beam sterilization avoids high temperatures ($T_{\text{proc}} \approx 25\text{–}40^\circ\text{C}$) but deposits ionizing dose $D_{\text{rad}}$ (in kGy) that cleaves polymer backbones or induces crosslinking. In scission-dominated polymers, the reciprocal number-average molecular weight $M_n$ increases linearly with absorbed dose:

$$\frac{1}{M_n(D_{\text{rad}})} = \frac{1}{M_{n,0}} + k_s\,D_{\text{rad}} \implies M_n(D_{\text{rad}}) = \left(\frac{1}{M_{n,0}} + k_s\,D_{\text{rad}}\right)^{-1},$$

where $k_s$ is the scission susceptibility constant (in $\text{mol}\cdot\text{g}^{-1}\cdot\text{kGy}^{-1}$ or $\text{kDa}^{-1}\cdot\text{kGy}^{-1}$). Because tensile elongation and fracture toughness drop sharply once $M_n$ falls below entanglement thresholds, designers must bound $D_{\text{rad}}$ below critical embrittlement limits.

## 3. Arrhenius $Q_{10}$ Accelerated Aging and Shelf-Life Bounds

To evaluate long-term hydrolytic or oxidative property drift on benchtop timescales, accelerated aging elevates storage temperature from ambient $T_{\text{amb}}$ to $T_{\text{accel}}$. Under the empirical $Q_{10}$ Arrhenius approximation:

$$\text{AAF} = Q_{10}^{(T_{\text{accel}} - T_{\text{amb}})/10}, \qquad t_{\text{test}} = \frac{t_{\text{target}}}{\text{AAF}},$$

where $Q_{10} = 2.0$ is a common conservative reaction-rate doubling factor per $10^\circ\text{C}$. Crucially, $T_{\text{accel}}$ must stay safely below $T_g$ (typically $T_{\text{accel}} \le T_g - 15^\circ\text{C}$) so diffusion and degradation follow the same physical mechanism as at ambient storage.

## 4. Worked Example: Sterilization Lethality, Aging, and Scission Checks

Consider a synthetic polycarbonate housing ($T_g = 148^\circ\text{C}$, $M_{n,0} = 60.0\text{ kDa}$, scission constant $k_s = 1.20 \times 10^{-4}\text{ kDa}^{-1}\cdot\text{kGy}^{-1}$):

1. **Autoclave thermal lethality and margin:** Holding $124.1^\circ\text{C}$ for $10.0\text{ min}$ ($z = 10.0^\circ\text{C}$) yields:
   $$F_0 = 10.0 \times 10^{(124.1 - 121.1)/10.0} = 10.0 \times 10^{0.30} = 19.95\text{ min}, \qquad \Delta T_{\text{margin}} = 148 - 124.1 = 23.9^\circ\text{C}.$$
2. **Accelerated aging duration:** Targeting $t_{\text{target}} = 730\text{ d}$ at $T_{\text{amb}} = 25^\circ\text{C}$ using $T_{\text{accel}} = 55^\circ\text{C}$ and $Q_{10} = 2.0$:
   $$\text{AAF} = 2.0^{(55 - 25)/10} = 8.00, \qquad t_{\text{test}} = \frac{730}{8.00} = 91.25\text{ d}.$$
3. **Post-gamma molecular weight at $D_{\text{rad}} = 40.0\text{ kGy}$:**
   $$M_n = \left(\frac{1}{60.0} + 1.20 \times 10^{-4} \times 40.0\right)^{-1} = (0.01667 + 0.00480)^{-1} = 46.58\text{ kDa}.$$

## 5. Model Assumptions and Scope Boundaries

The $Q_{10}$ rule assumes a single constant activation energy across $[T_{\text{amb}}, T_{\text{accel}}]$ without phase transitions or moisture-plasticization shifts in $T_g$. Chain-scission linearity neglects competing free-radical crosslinking in semicrystalline polymers. These models represent conceptual material-compatibility engineering bounds only and do not establish regulatory sterility assurance levels or clinical shelf-life clearance.
