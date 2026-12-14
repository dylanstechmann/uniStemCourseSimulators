# Stormwater Detention Routing and Open-Channel / Culvert Hydraulics

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no FEMA floodplain or municipal drainage permit authority.

## 1. Modified Puls Storage-Indication Detention Routing

Post-development impervious cover increases both runoff volume and peak discharge, requiring detention basins to attenuate storm peaks down to pre-development allowable outflow rates. Treating a level-pool basin as a lumped control volume where outflow $O(S)$ is a monotonic function of storage $S$, discrete continuity over time step $\Delta t$ ($\frac{I_1 + I_2}{2} - \frac{O_1 + O_2}{2} = \frac{S_2 - S_1}{\Delta t}$) rearranges into the Modified Puls storage-indication equation:

$$\frac{2 S_2}{\Delta t} + O_2 = \left(I_1 + I_2\right) + \left(\frac{2 S_1}{\Delta t} - O_1\right).$$

At each step, known values on the right-hand side yield the target storage-indication sum $\left(\frac{2 S_2}{\Delta t} + O_2\right)$, from which $O_2$ and $S_2$ are interpolated along the pre-tabulated stage–storage–discharge curve. Because $dS/dt = I - O$ changes sign from positive (basin filling) to negative (basin draining) when $O(t) = I(t)$, peak storage $S_{\max}$ and peak outflow $O_{\max}$ occur precisely where the outflow curve intersects the falling limb of the inflow hydrograph.

## 2. Outlet Structures and Culvert Flow Control

Detention risers commonly combine low-stage submerged orifices and high-stage broad-crested emergency overflow weirs:

$$Q_{\text{orf}} = C_d\,A_o\,\sqrt{2 g h}, \qquad Q_{\text{weir}} = C_w\,L_w\,H^{3/2}.$$

Because orifice discharge scales as $h^{1/2}$ while weir discharge scales as $H^{3/2}$, emergency spillways shed extreme storm surcharge rapidly once stage overtops the weir crest. Downstream conveyance culverts operate under whichever regime—inlet control (governed solely by entrance geometry and headwater depth) or outlet control (governed by barrel Manning friction, length, exit losses, and tailwater elevation)—demands the higher upstream headwater.

## 3. Manning Open-Channel Flow and Froude Regime

Steady uniform open-channel discharge in a trapezoidal drainage channel of bottom width $b$, side slope $z$ ($z\text{H}:1\text{V}$), depth $y$, Manning roughness $n$, and bed slope $S_0$ obeys:

$$A = (b + z y) y, \qquad P = b + 2 y\sqrt{1 + z^2}, \qquad R_h = \frac{A}{P}, \qquad Q = \frac{1}{n}\,A\,R_h^{2/3}\,S_0^{1/2}.$$

Froude number $Fr = V / \sqrt{g D_h}$ ($V = Q/A$, hydraulic depth $D_h = A/T$, top width $T = b + 2 z y$) distinguishes tranquil subcritical flow ($Fr < 1$, downstream backwater controlled) from rapid supercritical flow ($Fr > 1$, upstream controlled).

## 4. Worked Example: Modified Puls Step and Trapezoidal Channel

1. **Detention step:** Over $\Delta t = 600\text{ s}$, inflow rises from $I_1 = 0.40$ to $I_2 = 0.85\text{ m}^3/\text{s}$ starting from $S_1 = 420\text{ m}^3$ and $O_1 = 0.30\text{ m}^3/\text{s}$. Then $2 S_1/\Delta t = 1.40\text{ m}^3/\text{s}$, giving target $2 S_2/\Delta t + O_2 = (0.40 + 0.85) + (1.40 - 0.30) = 2.35\text{ m}^3/\text{s}$.
2. **Outlets and channel:** An orifice ($C_d = 0.62$, $A_o = 0.120\text{ m}^2$, $h = 1.40\text{ m}$) discharges $Q_{\text{orf}} = 0.390\text{ m}^3/\text{s}$; a weir ($C_w = 1.70$, $L_w = 2.50\text{ m}$, $H = 0.35\text{ m}$) discharges $Q_{\text{weir}} = 0.880\text{ m}^3/\text{s}$. A trapezoidal channel ($b = 1.80\text{ m}$, $z = 2.0$, $y = 0.90\text{ m}$, $n = 0.025$, $S_0 = 0.0040$) has $A = 3.240\text{ m}^2$, $P = 5.825\text{ m}$, $R_h = 0.5562\text{ m}$, $Q = 5.544\text{ m}^3/\text{s}$, and subcritical Froude number $Fr = 0.705$.

## 5. Model Assumptions and Scope Boundaries

Modified Puls assumes a horizontal water surface across the pond (negligible wave travel time) and steady stage–discharge relations. Manning's equation requires uniform prismatic reach flow without backwater drawdown. All examples are synthetic analytical models without regulatory drainage certification.
