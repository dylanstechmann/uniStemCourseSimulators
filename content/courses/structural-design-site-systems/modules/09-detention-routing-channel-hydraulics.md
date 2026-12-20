# Stormwater Detention Routing and Open-Channel / Culvert Hydraulics

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no FEMA floodplain or municipal drainage permit authority.

## 1. Modified Puls Storage-Indication Detention Routing

Post-development impervious cover increases both runoff volume and peak discharge, requiring detention basins to attenuate storm peaks down to pre-development allowable outflow rates. Treating a level-pool basin as a lumped control volume where outflow $O(S)$ is a strictly monotonic function of storage $S$, discrete continuity over time step $\Delta t$ rearranges into the Modified Puls storage-indication equation:

$$\frac{2 S_2}{\Delta t} + O_2 = \left(I_1 + I_2\right) + \left(\frac{2 S_1}{\Delta t} - O_1\right),$$

or equivalently in half-rate form:

$$\frac{S_{t+\Delta t}}{\Delta t} + \frac{O_{t+\Delta t}}{2} = \bar{I} + \frac{S_t}{\Delta t} - \frac{O_t}{2}, \qquad \bar{I} = \frac{I_t + I_{t+\Delta t}}{2}.$$

At each time step, known quantities on the right-hand side determine the storage-indication target, from which $O_{t+\Delta t}$ and $S_{t+\Delta t}$ are interpolated along the pre-tabulated stage–storage–discharge curve. Because $dS/dt = I - O$ switches sign from positive (basin filling) to negative (basin draining) at $O(t) = I(t)$, peak storage $S_{\max}$ and peak outflow $O_{\max}$ occur precisely where the routed outflow hydrograph intersects the falling limb of the inflow hydrograph.

## 2. Outlet Structures and Culvert Flow Control

Detention risers commonly stage low-flow submerged orifices beneath high-stage broad-crested emergency overflow weirs:

$$Q_{\text{orf}} = C_d\,A_o\,\sqrt{2 g h}, \qquad Q_{\text{weir}} = C_w\,L_w\,H^{3/2}.$$

Because orifice discharge scales as $h^{1/2}$ while weir discharge scales as $H^{3/2}$, emergency spillways shed extreme storm surcharge rapidly once stage overtops the weir crest. Downstream conveyance culverts operate under whichever hydraulic regime—inlet control (governed strictly by entrance geometry, headwater depth, and barrel cross section) or outlet control (governed by barrel Manning friction, length, entrance/exit losses, and tailwater elevation)—demands the higher upstream headwater.

## 3. Manning Open-Channel Flow and Froude Regime

Steady uniform open-channel discharge in a trapezoidal drainage channel of bottom width $b$, side slope $z$ ($z\text{H}:1\text{V}$), depth $y$, Manning roughness $n$, and bed slope $S_0$ obeys:

$$A = (b + z y) y, \qquad P = b + 2 y\sqrt{1 + z^2}, \qquad R_h = \frac{A}{P}, \qquad Q = \frac{1}{n}\,A\,R_h^{2/3}\,S_0^{1/2}.$$

Froude number $Fr = V / \sqrt{g D_h}$ ($V = Q/A$, hydraulic depth $D_h = A/T$, top width $T = b + 2 z y$) separates tranquil subcritical flow ($Fr < 1$, controlled from downstream backwater) from rapid supercritical flow ($Fr > 1$, controlled from upstream).

## 4. First-Principles Derivation: Modified Puls Continuity, Weir/Orifice Hydraulics, and Gradually Varied Flow

### 4.1 Level-Pool Reservoir Continuity, Peak-Outflow Proof, and Step-Size Monotonicity

Integrating global mass conservation $\frac{dS}{dt} = I(t) - O(S(t))$ over discrete interval $[t,\, t+\Delta t]$ by the second-order trapezoidal (Crank–Nicolson) rule yields:

$$S_{t+\Delta t} - S_t = \frac{I_t + I_{t+\Delta t}}{2}\,\Delta t - \frac{O_t + O_{t+\Delta t}}{2}\,\Delta t.$$

Dividing through by $\Delta t$ and isolating unknown quantities at $t + \Delta t$ on the left proves the canonical Modified Puls update:

$$\frac{S_{t+\Delta t}}{\Delta t} + \frac{O_{t+\Delta t}}{2} = \bar{I} + \frac{S_t}{\Delta t} - \frac{O_t}{2}, \qquad \bar{I} = \frac{I_t + I_{t+\Delta t}}{2}.$$

Multiplying both sides by $2$ recovers the classical storage-indication sum $\frac{2 S_2}{\Delta t} + O_2$. Now differentiate outflow with respect to time using the chain rule:

$$\frac{dO}{dt} = \frac{dO}{dS}\,\frac{dS}{dt} = \frac{dO}{dS}\left[I(t) - O(t)\right].$$

Because every gravity spillway or orifice satisfies $dO/dS > 0$, $\frac{dO}{dt} = 0$ if and only if $O(t^*) = I(t^*)$ while $I(t)$ is falling ($dI/dt < 0$, confirming $\frac{d^2 O}{dt^2}\big|_{t^*} = \frac{dO}{dS}\frac{dI}{dt}\big|_{t^*} < 0$). Moreover, to prevent spurious numerical oscillation in the explicit right-hand side term $\frac{S_t}{\Delta t} - \frac{O_t}{2}$, its derivative with respect to storage must stay nonnegative:

$$\frac{d}{dS}\left(\frac{S}{\Delta t} - \frac{O}{2}\right) \ge 0 \implies \Delta t \le \frac{2}{dO/dS} = 2\tau_{\text{res}},$$

where $\tau_{\text{res}} = dS/dO$ is the instantaneous hydraulic detention time constant of the pond. Choosing $\Delta t \le \min(t_p/5,\, 2\tau_{\text{res}})$ guarantees both hydrograph resolution and monotone numerical stability.

### 4.2 Broad-Crested Weir Critical-Flow Proof and Submerged Orifice Hydraulics

Consider inviscid steady free-surface flow over a horizontal broad-crested weir of crest length $L_w$ with upstream total energy head $H = y_0 + V_0^2/(2g)$ above the crest. Along the flat crest, streamlines become parallel and hydrostatic with specific energy $H = y + \frac{q^2}{2 g y^2}$, where unit discharge is $q = Q / L_w$. Rearranging gives $q(y) = y\sqrt{2 g (H - y)}$. Maximizing discharge over the crest (the Belanger–Bakhmeteff critical-flow control condition $\frac{dq}{dy} = 0$) yields:

$$\frac{d}{dy}\left[y^2 (H - y)\right] = 2 y H - 3 y^2 = 0 \implies y_c = \frac{2}{3}\,H, \qquad V_c = \sqrt{2 g \left(H - \frac{2}{3} H\right)} = \sqrt{g y_c}.$$

Substituting $y_c = \frac{2}{3} H$ back into $Q_{\text{ideal}} = L_w y_c V_c$ and introducing empirical boundary-layer loss coefficient $C_d$ proves the broad-crested weir equation:

$$Q_{\text{weir}} = C_d \left(\frac{2}{3}\right)^{3/2} \sqrt{g}\,L_w H^{3/2} = C_w\,L_w H^{3/2}.$$

In SI units ($g = 9.81\text{ m/s}^2$), the theoretical frictionless coefficient is $(2/3)^{3/2}\sqrt{9.81} = 1.705\text{ m}^{1/2}/\text{s}$, matching practical weir coefficients $C_w \approx 1.55$–$1.70\text{ m}^{1/2}/\text{s}$ when energy losses are slight.

For a small submerged orifice of area $A_o$ centered at head $h$ below the free surface, Bernoulli's equation between the quiescent reservoir surface ($p = 0, V \approx 0, z = h$) and the contracted jet vena contracta ($p = 0, z = 0$) gives ideal Torricelli velocity $V_j = C_v\sqrt{2 g h}$ (velocity coefficient $C_v \approx 0.98$). Streamline curvature contracts the jet area to $A_j = C_c A_o$ ($C_c \approx 0.62$ for a sharp-edged circular plate), proving $Q_{\text{orf}} = (C_c C_v) A_o \sqrt{2 g h} = C_d A_o \sqrt{2 g h}$ with $C_d \approx 0.61$–$0.62$.

### 4.3 Gradually Varied Open-Channel Flow (GVF) Energy-Slope Derivation

When a culvert, bridge pier, or free overfall disturbs uniform depth $y_n$, steady open-channel flow becomes **gradually varied** ($y = y(x)$). Total mechanical head above a horizontal datum is $H_e(x) = z_b(x) + y(x) + \frac{Q^2}{2 g A(y)^2}$, where bed elevation slopes downward at $S_0 = -dz_b/dx$ and head dissipates by friction at energy grade slope $S_f = -dH_e/dx$. Differentiating $H_e(x)$ with respect to longitudinal coordinate $x$ and noting $\frac{dA}{dy} = T(y)$ (top width):

$$\frac{dH_e}{dx} = \frac{dz_b}{dx} + \frac{dy}{dx}\left(1 - \frac{Q^2 T}{g A^3}\right) \implies -S_f = -S_0 + \left(1 - Fr^2\right)\frac{dy}{dx}.$$

Solving for longitudinal water-surface depth gradient yields the **gradually varied flow (GVF) equation**:

$$\frac{dy}{dx} = \frac{S_0 - S_f}{1 - Fr^2}, \qquad S_f = \frac{n^2 Q^2}{A^2 R_h^{4/3}}, \qquad Fr^2 = \frac{Q^2 T}{g A^3}.$$

On a mild slope ($S_0 < S_c$, so $y_n > y_c$), downstream backwater above normal depth ($y > y_n > y_c$) yields $S_f < S_0$ and $Fr < 1$, proving $dy/dx > 0$ (an **M1** rising backwater curve approaching horizontal $dy/dx \to S_0$ asymptotically); conversely, drawdown toward a free overfall ($y_c < y < y_n$) yields $S_f > S_0$ and $Fr < 1$, producing $dy/dx < 0$ (an **M2** accelerating drawdown curve plunging steeply as $Fr \to 1$).

## 5. Worked Example: Modified Puls Routing, Outlets, Manning Flow, and GVF Backwater

1. **Modified Puls step:** Over $\Delta t = 600\text{ s}$, inflow rises from $I_1 = 0.40$ to $I_2 = 0.85\text{ m}^3/\text{s}$ starting from $S_1 = 420\text{ m}^3$ and $O_1 = 0.30\text{ m}^3/\text{s}$. Then $2 S_1/\Delta t = 1.40\text{ m}^3/\text{s}$, giving target $2 S_2/\Delta t + O_2 = (0.40 + 0.85) + (1.40 - 0.30) = 2.35\text{ m}^3/\text{s}$.
2. **Outlets and uniform trapezoidal channel:** An orifice ($C_d = 0.62$, $A_o = 0.120\text{ m}^2$, $h = 1.40\text{ m}$) discharges $Q_{\text{orf}} = 0.390\text{ m}^3/\text{s}$; a broad-crested weir ($C_w = 1.70$, $L_w = 2.50\text{ m}$, $H = 0.35\text{ m}$) discharges $Q_{\text{weir}} = 0.880\text{ m}^3/\text{s}$. A trapezoidal channel ($b = 1.80\text{ m}$, $z = 2.0$, $y = 0.90\text{ m}$, $n = 0.025$, $S_0 = 0.0040$) has $A = 3.240\text{ m}^2$, $P = 5.825\text{ m}$, $R_h = 0.5562\text{ m}$, $Q = 5.544\text{ m}^3/\text{s}$, and subcritical $Fr = 0.705$.
3. **GVF M1 backwater rise:** In a rectangular concrete channel ($b = 2.50\text{ m}$, $n = 0.018$, $S_0 = 0.0040$) carrying $Q = 4.20\text{ m}^3/\text{s}$ at backwater depth $y = 1.40\text{ m}$, $A = 3.50\text{ m}^2$, $V = 1.20\text{ m/s}$, $Fr^2 = 1.20^2/(9.81 \times 1.40) = 0.1049$, $P = 5.30\text{ m}$, $R_h = 0.6604\text{ m}$, and $S_f = (0.018^2)(1.20^2)/0.6604^{4/3} = 0.0008113$. Hence $dy/dx = (0.0040 - 0.0008113)/(1 - 0.1049) = 0.003562$, producing a linear downstream depth rise $\Delta y \approx (dy/dx)\Delta x = 178.1\text{ mm}$ across a short $\Delta x = 50.0\text{ m}$ reach.

## 6. Quantitative Scaling & Regime Comparison Table

| Hydraulic / Routing Regime | Controlling Parameter | Governing Scaling Law | Drainage Design Behavior |
| --- | --- | --- | --- |
| Level-pool detention routing | Detention time $\tau_{\text{res}} = dS/dO$ | Peak $O_{\max} = I(t^*)$ on falling limb; $\Delta t \le 2\tau_{\text{res}}$ | Larger storage-to-inflow volume shifts peak later and cuts peak outflow |
| Low-stage orifice control | Orifice area $A_o$, head $h$ | $Q_{\text{orf}} = C_d A_o \sqrt{2gh} \propto h^{1/2}$ | Weak head exponent throttles small/medium storms effectively |
| High-stage weir spillway | Crest length $L_w$, head $H$ | $Q_{\text{weir}} = C_d (2/3)^{3/2}\sqrt{g}\,L_w H^{3/2} \propto H^{3/2}$ | Steep $H^{3/2}$ exponent protects embankment freeboard during extreme storms |
| Uniform Manning channel | Roughness $n$, hydraulic radius $R_h$ | $Q = \frac{1}{n} A R_h^{2/3} S_0^{1/2}$ | Riprap or vegetation ($n \uparrow$) raises normal depth $y_n$ and cuts scour velocity |
| Subcritical M1/M2 GVF | $Fr < 1$, $S_0 < S_c$ | $dy/dx = (S_0 - S_f)/(1 - Fr^2)$ | Backwater propagates upstream from culverts/weirs; integrate upstream |
| Supercritical S2/S3 GVF | $Fr > 1$, $S_0 > S_c$ | Hydraulic jump transitions $Fr > 1 \to Fr < 1$ | High-velocity steep chutes require energy dissipators before erodible outfalls |

## 7. Model Breakdown & Field Confounders

Lumped level-pool routing, ideal orifice/weir formulas, and 1D steady GVF break down under four field confounders:
1. **Tailwater submergence and debris blockage:** When downstream receiving streams rise above the detention orifice invert or weir crest, submerged outflow drops sharply via Villemonte submergence knockdown $(1 - (H_2/H_1)^{3/2})^{0.385}$, while trash-rack clogging can halve effective $A_o$ during leaf-fall storms.
2. **Long narrow ponds and dynamic flood-wave routing:** In elongated linear basins or floodplains where water surface tilts dynamically during inflow surges, storage is no longer a single-valued function of outflow (creating looped stage–discharge hysteresis) and 1D/2D dynamic Saint-Venant equations are required.
3. **Compound floodplains, rapid transitions, and sediment deposition:** Overbank flow onto vegetated floodplains introduces sharp momentum exchange between main channel and floodplain (invalidating single-section $R_h$), while culvert bends and bridge contractions cause localized 3D eddy losses and hydraulic jumps where GVF's hydrostatic pressure assumption fails.
4. **Non-operational scope boundaries:** All detention basins, outlet risers, and channel profiles above are synthetic instructional models; municipal drainage permits, dam-safety certification, PE hydraulic stamping, and FEMA floodplain determinations are strictly excluded.
