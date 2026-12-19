# Subcooled and Saturated Flow Boiling: Onset of Nucleate Boiling, Thom, and Chen Superposition

**Course:** Nuclear Thermal-Hydraulics, Shielding & Fuel Materials (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no reactor licensing, operational startup, or regulatory qualification claims.

## 1. Axial Flow-Boiling Progression in Heated Subchannels

As subcooled pressurized liquid ascends a heated fuel channel, cladding outer temperature $T_w(z)$ and bulk temperature $T_b(z)$ pass through four distinct heat-transfer regimes:

1. **Single-phase forced convection ($T_w < T_{\text{ONB}}$):** Wall heat transfer obeys $q'' = h_{1\phi}(T_w - T_b)$, with $T_w$ rising parallel to $T_b$.
2. **Partial subcooled boiling ($T_w \ge T_{\text{ONB}}$, $T_b < T_{\text{sat}}$):** Wall cavities nucleate vapor bubbles inside the superheated thermal sublayer; bubbles grow and collapse against the subcooled core, enhancing heat transfer dramatically before bulk enthalpy reaches saturation.
3. **Fully developed subcooled boiling and onset of significant void (OSV):** Net bubble departure exceeds bulk condensation, macroscopic void $\alpha > 0$ rises while $x_e < 0$, and $T_w$ pins tightly just above $T_{\text{sat}}$.
4. **Saturated nucleate and convective boiling ($x_e \ge 0$):** Rising vapor quality accelerates the core through bubbly, slug, and annular-film regimes, boosting forced convection while suppressing wall bubble nucleation.

## 2. First-Principles Derivation

### 2.1 Forced-Convection Nusselt Scaling from Reynolds–Colburn Analogy

In turbulent single-phase liquid flow, momentum and heat are carried by the same turbulent eddies across the core while molecular viscosity $\nu$ and thermal diffusivity $\alpha_{\text{th}} = k_f/(\rho_f c_{p,f})$ govern the wall sublayer. Balancing eddy diffusivities leads to the **Chilton–Colburn analogy**, linking Stanton number $St = \frac{Nu}{Re_f Pr_f}$ and Prandtl number $Pr_f = c_{p,f}\mu_f / k_f$ to Darcy wall friction $f_D$:

$$St\,Pr_f^{2/3} = \frac{f_D}{8} \implies Nu = \frac{h_{1\phi} D_h}{k_f} = \frac{f_D}{8}\,Re_f\,Pr_f^{1/3}.$$

Substituting smooth turbulent McAdams friction $f_D = 0.184\,Re_f^{-0.20}$ yields the physical origin of the $Re^{0.8}$ scaling directly:

$$Nu = \frac{0.184}{8}\,Re_f^{0.8}\,Pr_f^{1/3} = 0.023\,Re_f^{0.8}\,Pr_f^{1/3}.$$

Empirical heating calibration ($T_w > T_b$, where lower near-wall viscosity thins the thermal sublayer) adjusts the Prandtl exponent to $0.4$ (and $0.3$ for cooling), recovering **Dittus–Boelter**:

$$h_{1\phi} = 0.023\,\frac{k_f}{D_h}\,Re_f^{0.8}\,Pr_f^{0.4}.$$

### 2.2 Onset of Nucleate Boiling (ONB): Young–Laplace and Thermal-Sublayer Tangency

A hemispherical vapor embryo emerging from a cladding cavity of radius $r_c$ satisfies mechanical capillary equilibrium (**Young–Laplace**):

$$P_g - P_f = \frac{2\sigma}{r_c}.$$

Linearizing the **Clausius–Clapeyron relation** $\left(\frac{dP}{dT}\right)_{\text{sat}} = \frac{h_{fg}}{T_{\text{sat}} v_{fg}}$ (with $v_{fg} = \frac{1}{\rho_g} - \frac{1}{\rho_f}$) translates capillary pressure into the equilibrium vapor superheat needed to sustain a bubble of radius $r_c$:

$$T_{\text{eq}}(r_c) - T_{\text{sat}} = \frac{T_{\text{sat}} v_{fg}}{h_{fg}}\left(P_g - P_f\right) = \frac{2\sigma T_{\text{sat}} v_{fg}}{h_{fg} r_c}.$$

Inside the conduction-dominated thermal sublayer near the wall, liquid temperature declines linearly with wall distance $y$:

$$T_{\text{liq}}(y) = T_w - \frac{q''}{k_f}\,y.$$

Following Hsu (1962) and Davis–Anderson / Bergles–Rohsenow (1964), a cavity of radius $r_c$ activates when surrounding liquid at the bubble crown ($y = r_c$) reaches $T_{\text{eq}}(r_c)$. Assuming all cavity sizes are available on engineered cladding, the **first** cavity activates when the straight line $T_{\text{liq}}(r_c)$ becomes tangent to the hyperbola $T_{\text{eq}}(r_c)$:

$$T_w - \frac{q''}{k_f} r_c^* = T_{\text{sat}} + \frac{2\sigma T_{\text{sat}} v_{fg}}{h_{fg} r_c^*}, \qquad -\frac{q''}{k_f} = -\frac{2\sigma T_{\text{sat}} v_{fg}}{h_{fg} (r_c^*)^2}.$$

Solving the slope equality for the critical cavity radius $r_c^*$ and substituting back proves the exact **ONB tangency superheat criterion**:

$$r_c^* = \sqrt{\frac{2\sigma T_{\text{sat}} v_{fg} k_f}{h_{fg} q''}}, \qquad \Delta T_{\text{sat,ONB}} = T_{w,\text{ONB}} - T_{\text{sat}} = \frac{2 q'' r_c^*}{k_f} = \sqrt{\frac{8\sigma T_{\text{sat}} v_{fg} q''}{h_{fg} k_f}}.$$

Inverting gives $q''_{\text{ONB}} = \frac{h_{fg} k_f}{8\sigma T_{\text{sat}} v_{fg}}\,\Delta T_{\text{sat}}^2$, explaining why $q'' \propto \Delta T_{\text{sat}}^2$ appears at nucleation onset and why high pressure (reducing $\sigma$ and $v_{fg}$) shrinks $\Delta T_{\text{sat,ONB}}$ to $1\text{–}2\text{ K}$. (Over $0.1\text{–}13.8\text{ MPa}$ water, Bergles–Rohsenow also fit $q''_{\text{ONB}} = 1082\,P^{1.156}\,(1.8\,\Delta T_{\text{sat}})^{2.16/P^{0.0234}}$ with $P$ in bar.)

Downstream of ONB, bubbles remain confined to a thin wall layer until bulk subcooling falls below the **onset of significant void (OSV)** threshold. In the Saha–Zuber (1974) criterion, OSV splits across the channel Peclet number $Pe = Re_f Pr_f = G D_h c_{p,f} / k_f$: at low flow ($Pe < 70{,}000$), departure is thermally controlled ($Nu_{\text{OSV}} = \frac{q'' D_h}{k_f (T_{\text{sat}} - T_{b,\text{OSV}})} = 455$), whereas at high reactor flow ($Pe > 70{,}000$), turbulent shear detachment is hydrodynamically controlled ($St_{\text{OSV}} = \frac{q''}{G c_{p,f} (T_{\text{sat}} - T_{b,\text{OSV}})} = 0.0065$).

### 2.3 Thom Subcooled Boiling and Chen Convective–Nucleate Superposition

In high-pressure fully developed nucleate boiling, microlayer evaporation dominates over bulk velocity, pinning wall superheat via the **Thom correlation** ($P$ in $\text{MPa}$, $q''$ in $\text{W/m}^2$):

$$\Delta T_{\text{sat}} = T_w - T_{\text{sat}} = 22.65\left(\frac{q''}{10^6}\right)^{0.5}\exp\!\left(-\frac{P}{8.70}\right) \quad [\text{K}].$$

Note the same $(q'')^{0.5}$ scaling derived from ONB, modulated by $\exp(-P/8.70)$ capturing pressure reduction of surface tension and vapor specific volume. Across broader saturated two-phase qualities, **Chen (1966)** superposed enhanced macroscopic forced convection with suppressed microscopic nucleate boiling:

$$h_{\text{tp}} = F(X_{tt})\,h_{\text{fc}} + S(Re_{\text{tp}})\,h_{\text{nb}}, \qquad q'' = h_{\text{tp}}(T_w - T_{\text{sat}}).$$

Here $h_{\text{fc}} = 0.023\,\frac{k_f}{D_h}\,Re_f^{0.8}\,Pr_f^{0.4}$ uses the liquid-alone Reynolds number $Re_f = G(1-x)D_h/\mu_f$. Connecting the Reynolds–Colburn momentum–heat analogy to the Lockhart–Martinelli wall-shear multiplier $\phi_f^2 = \tau_{w,\text{tp}} / \tau_{w,f}$ shows that effective two-phase momentum transport scales as $Re_{\text{tp}} / Re_f \approx (\phi_f^2)^{1/1.8}$, directly generating the **Reynolds enhancement factor** $F = (Re_{\text{tp}}/Re_f)^{0.8} \approx (\phi_f^2)^{0.445} \ge 1$ (correlated by Chen as $F \approx 2.35\,(1/X_{tt} + 0.213)^{0.736}$ for $1/X_{tt} > 0.1$). Simultaneously, steeper near-wall temperature gradients reduce the effective superheat $\Delta T_{\text{eff}}$ across a growing bubble's thermal boundary layer, lowering the Forster–Zuber nucleate term $h_{\text{nb}}$ by the **suppression factor** $S \in (0, 1]$:

$$S(Re_{\text{tp}}) = \left(\frac{\Delta T_{\text{eff}}}{\Delta T_{\text{sat}}}\right)^{0.99}\left(\frac{\Delta P_{\text{eff}}}{\Delta P_{\text{sat}}}\right)^{0.75} \approx \frac{1}{1 + 2.53 \times 10^{-6}\,Re_{\text{tp}}^{1.17}}, \qquad Re_{\text{tp}} = Re_f\,F^{1.25}.$$

As quality rises from bubbly into annular flow, $1/X_{tt}$ grows, lifting $F$ while driving $Re_{\text{tp}}$ up and $S \to 0$—smoothly shifting heat removal from bubble nucleation to thin-film convective evaporation.

## 3. Quantitative Scaling and Regime Comparison

| Flow-Boiling Regime | Driving Potential | Heat-Flux Scaling $q''(\Delta T)$ | Mass-Flux Sensitivity | Typical $h$ ($\text{kW/(m}^2\cdot\text{K)}$) | Dominant Mechanism |
| --- | --- | --- | --- | --- | --- |
| Single-phase (Dittus–Boelter) | $T_w - T_b$ | Linear ($\propto \Delta T^1$) | Strong ($h \propto G^{0.8}$) | $15\text{–}35$ | Turbulent eddy diffusion |
| Incipient ONB (tangency) | $T_w - T_{\text{sat}}$ | $q''_{\text{ONB}} \propto \Delta T_{\text{sat}}^2$ | Indirect via $T_w = T_b + q''/h_{1\phi}$ | Transition | Capillary activation at $r_c^*$ |
| Subcooled nucleate (Thom) | $T_w - T_{\text{sat}}$ | $q'' \propto \Delta T_{\text{sat}}^2 e^{P/4.35}$ | Very weak | $80\text{–}300$ | Microlayer evaporation |
| Saturated bubbly/slug (Chen) | $T_w - T_{\text{sat}}$ | $F h_{\text{fc}} + S h_{\text{nb}}$ | Moderate ($F \sim 1.2\text{–}2.0$, $S \sim 0.4\text{–}0.8$) | $50\text{–}150$ | Coexisting nucleation & convection |
| Annular vaporization (Chen) | $T_w - T_{\text{sat}}$ | Linear, $F \gg 1$, $S \to 0$ | Strong ($F h_{\text{fc}} \propto G^{0.8} F$) | $60\text{–}180$ | Thin liquid-film evaporation |

## 4. Worked Example: Synthetic Dittus–Boelter, ONB, Thom, and Chen Evaluation

Consider water in a $D_h = 11.8\text{ mm}$ channel at $P = 15.5\text{ MPa}$ ($T_{\text{sat}} = 618.0\text{ K}$), $k_f = 0.480\text{ W/(m}\cdot\text{K)}$, $Re_f = 3.50 \times 10^5$, and $Pr_f = 0.900$:

1. **Single-phase Dittus–Boelter coefficient:**
   $$h_{1\phi} = 0.023\,\frac{0.480}{0.0118}\,(3.50 \times 10^5)^{0.8}\,(0.900)^{0.4} = (0.93559)(2.7248 \times 10^4)(0.95873) = 2.444 \times 10^4\text{ W/(m}^2\cdot\text{K)}.$$
   At $q'' = 1.25\text{ MW/m}^2$ and $T_b = 585.0\text{ K}$, single-phase convection would give $T_w = 636.1\text{ K}$ ($18.1\text{ K}$ above $T_{\text{sat}}$).
2. **ONB tangency check ($\sigma = 5.40 \times 10^{-3}\text{ N/m}$, $v_{fg} = 2.64 \times 10^{-2}\text{ m}^3/\text{kg}$, $h_{fg} = 1.150 \times 10^6\text{ J/kg}$):**
   $$\Delta T_{\text{sat,ONB}} = \sqrt{\frac{8(5.40 \times 10^{-3})(618.0)(2.64 \times 10^{-2})(1.25 \times 10^6)}{(1.150 \times 10^6)(0.480)}} = 1.263\text{ K},$$
   with critical cavity radius $r_c^* = 0.243\,\mu\text{m}$. Because $18.1\text{ K} \gg 1.26\text{ K}$, nucleate boiling is strongly active.
3. **Thom wall superheat at $q'' = 1.25\text{ MW/m}^2$:**
   $$\Delta T_{\text{sat}} = 22.65\,(1.25)^{0.5}\,\exp(-15.5 / 8.70) = (22.65)(1.1180)(0.16836) = 4.263\text{ K},$$
   pinning cladding temperature at $T_w = 622.26\text{ K}$—nearly $14\text{ K}$ below the non-boiling prediction.
4. **Chen superposition:** At annular quality where $F = 2.80$, $h_{\text{fc}} = 2.10 \times 10^4\text{ W/(m}^2\cdot\text{K)}$, $S = 0.280$, and $h_{\text{nb}} = 5.20 \times 10^4\text{ W/(m}^2\cdot\text{K)}$, $h_{\text{tp}} = 2.80(21{,}000) + 0.280(52{,}000) = 7.336 \times 10^4\text{ W/(m}^2\cdot\text{K)}$ ($80.2\%$ convective, $19.8\%$ nucleate).

## 5. Model Breakdown and Engineering Confounders

- **Cavity-size truncation and boiling hysteresis:** Polished surfaces lacking cavities near $r_c^*$ delay ONB well beyond Davis–Anderson, causing superheat overshoot and hysteresis between upward and downward power ramps.
- **Porous crud fouling and wick boiling:** Thin porous oxide deposits can transiently enhance boiling via vapor chimneys, whereas thick low-conductivity crud adds thermal resistance and concentrates corrosive solutes.
- **Near-critical property divergence:** Approaching water's critical pressure ($22.06\text{ MPa}$), $c_{p,f}$ spikes and $h_{fg}, \sigma \to 0$, invalidating constant-property Dittus–Boelter and Thom exponential scaling.
- **Unbounded extrapolation past boiling crisis:** Neither Thom nor Chen detects vapor blanketing or film dryout; applying them past CHF masks severe cladding overheating analyzed in Module 5.

These closures assume clean metallic surfaces, steady flux, and subcritical pressures. All values are synthetic teaching constants without licensing or operational validity.
