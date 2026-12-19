# Resistive Transducers, Strain Gauges, and Wheatstone Bridges

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Piezoresistive Strain Gauges and Bridge Readout Motivation

Metallic foil and doped-semiconductor strain gauges convert axial mechanical strain $\varepsilon = \Delta L / L$ into a fractional electrical resistance change $\delta \equiv \Delta R / R = G_F\,\varepsilon$. Because typical elastic structural strains span only $\varepsilon \sim 100\text{–}2000\ \mu\varepsilon$ ($10^{-4}$ to $2 \times 10^{-3}$), metallic foil gauges ($G_F \approx 2.0\text{–}2.1$) experience resistance shifts of merely $0.02\%\text{–}0.4\%$. Direct two-terminal ohmmeter readout is overwhelmed by baseline tolerance ($\pm 0.5\%$), temperature coefficients of resistance, and excitation voltage drift.

Configuring gauges in a four-arm **Wheatstone bridge** driven by excitation $V_{\text{ex}}$ transforms tiny differential resistance perturbations into a zero-centered voltage:

$$V_{\text{out}} = V_{\text{ex}}\!\left(\frac{R_3}{R_3 + R_4} - \frac{R_2}{R_1 + R_2}\right).$$

At balance ($R_1 R_3 = R_2 R_4$, typically $R_1 = R_2 = R_3 = R_4 = R$), $V_{\text{out}} = 0$ regardless of small $V_{\text{ex}}$ fluctuations, allowing high-gain differential amplification of microvolt strain signals without rail saturation.

## First-Principles Derivation

### Metallic and Semiconductor Gauge Factor from Geometry and Piezoresistivity

Consider a uniform resistive filament of length $L$, cross-sectional area $A$, and bulk resistivity $\rho$, whose DC resistance is $R = \rho L / A$. Taking the natural logarithm gives $\ln R = \ln \rho + \ln L - \ln A$. Differentiating yields the exact differential fractional change:

$$\frac{dR}{R} = \frac{d\rho}{\rho} + \frac{dL}{L} - \frac{dA}{A}.$$

For a circular or rectangular filament of transverse width $w$ stretched axially by strain $\varepsilon = dL / L$, isotropic linear elasticity dictates transverse Poisson contraction $dw / w = -\nu\,\varepsilon$, where $\nu$ is Poisson's ratio ($\nu \approx 0.28\text{–}0.33$ for common metals). Since cross-sectional area scales as $A \propto w^2$, its fractional change is:

$$\frac{dA}{A} = 2\,\frac{dw}{w} = -2\nu\,\varepsilon.$$

Substituting $dL / L = \varepsilon$ and $dA / A = -2\nu\,\varepsilon$ and dividing through by $\varepsilon$ yields the fundamental **gauge factor equation**:

$$G_F \equiv \frac{dR / R}{\varepsilon} = (1 + 2\nu) + \frac{d\rho / \rho}{\varepsilon}.$$

This decomposition separates two distinct physical mechanisms:
- **Geometric term ($1 + 2\nu$):** For constantan ($\text{Cu–Ni}$ alloy, $\nu \approx 0.30$), $1 + 2\nu \approx 1.60$ and weak metallic piezoresistivity adds $\sim 0.4\text{–}0.5$, yielding stable $G_F \approx 2.0\text{–}2.1$ with low temperature sensitivity.
- **Piezoresistive term ($\frac{d\rho/\rho}{\varepsilon}$):** In monocrystalline doped silicon, lattice strain splits degenerate valence/conduction subbands and shifts carrier effective mass and mobility, yielding $G_F \sim 50\text{–}150$ ($50\times$ higher sensitivity) at the cost of strong temperature drift and nonlinearity.

### Exact vs. Linearized Wheatstone Bridge Output and Second-Order Nonlinearity

Start from a symmetric bridge with nominal resistance $R$ in all four arms, where $R_3$ and $R_1$ are opposite arms and $R_4$ and $R_2$ are the complementary opposite arms, and let $\delta = \Delta R / R = G_F \varepsilon$:

1. **Quarter-bridge ($n = 1$ active gauge: $R_3 = R(1 + \delta)$, $R_1 = R_2 = R_4 = R$):**
   $$\frac{V_{\text{out}}}{V_{\text{ex}}} = \frac{R(1 + \delta)}{R(1 + \delta) + R} - \frac{R}{2R} = \frac{1 + \delta}{2 + \delta} - \frac{1}{2} = \frac{\delta}{4 + 2\delta}.$$
   Expanding $(1 + \delta/2)^{-1} = 1 - \frac{\delta}{2} + \frac{\delta^2}{4} - \dots$ around $\delta = 0$ reveals the linear sensitivity plus the exact **second-order nonlinearity error**:
   $$\frac{V_{\text{out}}}{V_{\text{ex}}} = \frac{\delta}{4}\!\left(1 - \frac{\delta}{2} + \frac{\delta^2}{4} - \dots\right) = \frac{1}{4}\delta - \frac{1}{8}\delta^2 + \mathcal{O}(\delta^3).$$
   Comparing the exact output against the linear approximation $V_{\text{lin}} = \frac{1}{4} V_{\text{ex}} \delta$ gives the exact relative nonlinearity error:
   $$\epsilon_{\text{NL}} = \frac{V_{\text{lin}} - V_{\text{exact}}}{V_{\text{lin}}} = 1 - \frac{4}{4 + 2\delta} = \frac{\delta}{2 + \delta} \approx \frac{\delta}{2}\quad (\delta \ll 1).$$
   For foil gauges ($\delta \le 0.005$), $\epsilon_{\text{NL}} \le 0.25\%$, whereas a high-$G_F$ silicon gauge at $\delta = 0.10$ suffers a substantial $4.76\%$ nonlinearity error that breaks compression-versus-tension symmetry.

2. **Push-pull half-bridge ($n = 2$ active gauges: $R_3 = R(1 + \delta)$ on tensile face, $R_4 = R(1 - \delta)$ on compressive face, $R_1 = R_2 = R$):**
   $$\frac{V_{\text{out}}}{V_{\text{ex}}} = \frac{R(1 + \delta)}{R(1 + \delta) + R(1 - \delta)} - \frac{1}{2} = \frac{1 + \delta}{2} - \frac{1}{2} = \frac{1}{2}\delta.$$
   Because the denominator sum $(1 + \delta) + (1 - \delta) = 2$ cancels $\delta$ identically, the push-pull half-bridge is **strictly linear** for arbitrarily large $\delta$.

3. **Full bridge ($n = 4$ active gauges: $R_3 = R_1 = R(1 + \delta)$, $R_4 = R_2 = R(1 - \delta)$):**
   $$\frac{V_{\text{out}}}{V_{\text{ex}}} = \frac{1 + \delta}{2} - \frac{1 - \delta}{2} = \delta = G_F \varepsilon.$$
   Unifying all three configurations for small strains gives the classic linear bridge scaling $V_{\text{out}} / V_{\text{ex}} \approx \frac{n}{4}\frac{\Delta R}{R} = \frac{n}{4} G_F \varepsilon$ ($n \in \{1, 2, 4\}$).

### Temperature Self-Compensation and Three-Wire Lead Cancellation Proof

Suppose uniform ambient temperature rise $\Delta T$ changes every matched gauge resistance by fractional thermal shift $\delta_T = \alpha_{\text{eff}}\,\Delta T$ (combining alloy TCR and differential thermal expansion against the substrate). Placing an unstrained **dummy gauge** $R_4 = R(1 + \delta_T)$ in the adjacent arm of the same half-bridge leg as the active gauge $R_3 = R(1 + \delta + \delta_T)$ yields:

$$\frac{V_{\text{out}}}{V_{\text{ex}}} = \frac{1 + \delta + \delta_T}{2 + \delta + 2\delta_T} - \frac{1}{2} = \frac{\delta}{4 + 2\delta + 4\delta_T}.$$

The additive thermal zero offset cancels **identically** ($\delta = 0 \implies V_{\text{out}} = 0$ for any $\delta_T$), leaving only a negligible second-order scale-factor perturbation $-\delta\,\delta_T / 4$. In push-pull half- and full-bridge topologies, $R_3 = R(1 + \delta + \delta_T)$ and $R_4 = R(1 - \delta + \delta_T)$ likewise eliminate thermal zero offset completely.

For remote quarter-bridge wiring, two-wire hookup puts $2 R_{\text{lead}}$ inside the active arm, causing both a zero offset and a sensitivity attenuation factor $R_g / (R_g + 2 R_{\text{lead}})$. A **three-wire quarter-bridge** routes the high-impedance sense wire to the bridge node while putting one $R_{\text{lead}}$ in series with $R_3$ and an equal $R_{\text{lead}}$ in series with adjacent arm $R_4$, preserving exact zero balance ($R_3 + R_{\text{lead}} = R_4 + R_{\text{lead}}$) and canceling uniform cable-temperature drift.

### Excitation Self-Heating Trade-Off

Raising $V_{\text{ex}}$ boosts differential output linearly ($V_{\text{out}} \propto V_{\text{ex}}$), yet each balanced arm drops $V_{\text{ex}}/2$ and dissipates Joule power quadratically:

$$P_g = \frac{(V_{\text{ex}}/2)^2}{R_g} = \frac{V_{\text{ex}}^2}{4 R_g}, \qquad \Delta T_{\text{sh}} = \frac{P_g}{G_{\text{th}}} = \frac{V_{\text{ex}}^2}{4 R_g G_{\text{th}}},$$

where $G_{\text{th}}$ [W/K] is the gauge-to-substrate thermal conductance. Unequal local cooling turns $\Delta T_{\text{sh}}$ into an apparent thermal strain drift that scales cubically ($V_{\text{out,sh}} \propto V_{\text{ex}}\Delta T_{\text{sh}} \propto V_{\text{ex}}^3$).

## Quantitative Scaling & Regime Comparison

| Bridge Topology / Gauge Class | Small-Strain Output $V_{\text{out}} / V_{\text{ex}}$ | Exact Nonlinearity Error | First-Order Temp. Zero Cancellation | Typical Hardware Use Case |
| --- | --- | --- | --- | --- |
| Quarter-bridge ($n = 1$, 2-wire) | $\frac{1}{4} G_F \varepsilon$ | $\frac{\delta}{2 + \delta}$ | None (cable & gauge drift) | Short-lead bench testing only |
| Quarter-bridge ($n = 1$, 3-wire + dummy) | $\frac{1}{4} G_F \varepsilon$ | $\frac{\delta}{2 + \delta}$ | Cancels uniform gauge & lead $\Delta T$ | Remote uniaxial structural monitoring |
| Push-pull half-bridge ($n = 2$) | $\frac{1}{2} G_F \varepsilon$ | Zero (exact linear) | Yes (cancels axial + thermal modes) | Bending cantilevers ($+\varepsilon, -\varepsilon$) |
| Full Wheatstone bridge ($n = 4$) | $G_F \varepsilon$ | Zero (exact linear) | Yes (cancels common-mode $\Delta T$) | Load cells, pressure diaphragms, torque shafts |
| Constantan foil gauge | $G_F \approx 2.0\text{–}2.1$ | $< 0.25\%$ at $2500\ \mu\varepsilon$ | Self-temp.-compensated alloys | Wide-span linear precision metrology |
| Doped silicon piezoresistive | $G_F \approx 50\text{–}150$ | $2\%\text{–}7\%$ in quarter-bridge | Poor without full-bridge + calibration | High-sensitivity MEMS pressure/force dies |

## 3. Worked Example: Synthetic Quarter-Bridge vs. Full-Bridge Comparison

Suppose an $R_g = 350\ \Omega$ foil gauge ($G_F = 2.00$) experiences $\varepsilon = 2500\ \mu\varepsilon$ ($\delta = 2.00 \times 0.00250 = 0.00500$) under $V_{\text{ex}} = 6.00\text{ V}$ with substrate thermal conductance $G_{\text{th}} = 0.040\text{ W/K}$:

1. **Exact vs. linearized quarter-bridge output:**
   $$V_{\text{out,1/4}} = 6.00 \times \frac{0.00500}{4 + 2(0.00500)} = 6.00 \times \frac{0.00500}{4.010} = 7.4813\text{ mV},$$
   lying below the linear prediction $V_{\text{lin}} = 7.500\text{ mV}$ by relative nonlinearity $\epsilon_{\text{NL}} = \frac{0.00500}{2.00500} = 0.2494\%$ (closely matching $\delta/2 = 0.25\%$).
2. **Full-bridge output:** With two tensile and two compressive arms, $V_{\text{out,full}} = 6.00 \times 0.00500 = 30.00\text{ mV}$—$4\times$ higher signal with zero bridge nonlinearity.
3. **Self-heating temperature rise:** Each arm dissipates $P_g = (3.00)^2 / 350 = 0.02571\text{ W}$, raising gauge temperature by $\Delta T_{\text{sh}} = 0.02571 / 0.040 = 0.6429\text{ K}$. Switching to $R_g = 1000\ \Omega$ or halving $V_{\text{ex}}$ cuts $\Delta T_{\text{sh}}$ sharply.

## Model Breakdown & Hardware Confounders

Real strain bridges deviate from the idealized algebraic equations under several physical effects:

- **Transverse sensitivity and adhesive creep:** Foil end-loops sense $0.5\%\text{–}3\%$ of perpendicular strain, introducing error in biaxial stress fields, while thick or poorly cured epoxy layers relax viscoelastically under sustained loads (creep and zero-return hysteresis).
- **Thermoelectric (Seebeck) parasitic voltages:** Dissimilar copper-to-constantan solder junctions sitting across a thermal gradient inject microvolt DC offsets into DC-excited bridges; AC carrier excitation with synchronous demodulation rejects DC thermal EMFs completely.
- **Finite instrumentation-amplifier loading:** If readout input impedance $R_{\text{in}}$ is not vastly larger than bridge Thevenin resistance $R_g$, divider loading attenuates $V_{\text{out}}$ by $R_{\text{in}} / (R_{\text{in}} + R_g)$.
- **Low-conductivity polymer substrates:** Mounting $120\ \Omega$ gauges onto plastics ($G_{\text{th}} \ll 0.01\text{ W/K}$) traps Joule heat, causing severe self-heating drift unless excitation voltage is reduced or pulsed.

All parameters above are synthetic instructional models; structural safety certification and multi-axial rosette fatigue qualification lie outside course scope.
