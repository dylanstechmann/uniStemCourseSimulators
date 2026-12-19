# Geotechnical Foundations I: Effective Stress, Terzaghi Bearing Capacity, and Eccentricity

**Course:** Construction Engineering, Structural Systems & Site Infrastructure (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamp, geotechnical site clearance, or permit authority.

## 1. Total Stress, Pore Water Pressure, and Effective Vertical Stress

Soil is a three-phase porous skeleton of mineral grains, pore water, and air. External loads applied at the ground surface are shared between intergranular contact forces and fluid pore pressure. Terzaghi's effective stress principle states that deformation and shear strength of saturated soil depend on the **effective vertical stress** $\sigma'_v$:

$$\sigma'_v = \sigma_v - u,$$

where $\sigma_v = \sum \gamma_i z_i$ is total overburden stress (using total unit weight $\gamma$ above the water table and saturated unit weight $\gamma_{\text{sat}}$ below it) and $u = \gamma_w h_w$ is hydrostatic pore water pressure ($\gamma_w = 9.81\text{ kN/m}^3$). Defining buoyant unit weight $\gamma' = \gamma_{\text{sat}} - \gamma_w$ simplifies submerged layer integrals because $\sigma'_v$ below a static water table increases at rate $\gamma' z$ rather than $\gamma_{\text{sat}} z$. Rising groundwater reduces $\sigma'_v$ without changing total overburden, directly lowering frictional shear resistance and shallow bearing capacity.

## 2. Terzaghi Shallow-Footing Bearing Capacity

When a rigid square footing of width $B$ and embedment depth $D_f$ bears on soil with effective cohesion $c'$, friction angle $\phi'$, and bearing-capacity factors $N_c, N_q, N_\gamma$, Terzaghi's general shear failure equation gives the ultimate gross bearing pressure $q_{\text{ult}}$:

$$q_{\text{ult}} = c' N_c s_c + \bar{q} N_q + \frac{1}{2} \gamma' B N_\gamma s_\gamma,$$

where $\bar{q} = \sigma'_{v}(D_f)$ is the effective overburden pressure at footing base level, and $(s_c, s_\gamma)$ are dimensionless shape factors (for a continuous strip footing $s_c = 1.0, s_\gamma = 1.0$; for a square footing in Terzaghi's classic formulation $s_c = 1.3$ and $s_\gamma = 0.8$). The three additive terms represent distinct physical resistance mechanisms: cohesive resistance along the failure slip surface ($c' N_c s_c$), overburden surcharge confinement above base level ($\bar{q} N_q$), and self-weight friction of the soil wedge beneath the footing ($\frac{1}{2}\gamma' B N_\gamma s_\gamma$).

In undrained saturated clay ($\phi_u = 0$, $c_u > 0$), $N_q = 1.0$, $N_\gamma = 0$, and $N_c = 5.7$ (Terzaghi) or $5.14$ (Prandtl smooth strip; $s_c = 1.2\text{–}1.3$ for square pads), making capacity almost insensitive to footing width $B$. Conversely, in dry cohesionless sand ($c' = 0$), capacity grows linearly with both embedment $\bar{q}$ and width $B$, and drops sharply if the water table rises into the $B$-deep influence zone beneath the base (replacing $\gamma$ by $\gamma'$ in the third term). Dividing gross ultimate capacity by a synthetic safety factor $\text{FS}$ yields allowable gross pressure $q_{\text{allow}} = q_{\text{ult}} / \text{FS}$.

## 3. Footing Eccentricity, Kern Limits, and Overturning Stability

When a column transfers both vertical concentric load $P$ and bending moment $M$ to a rectangular footing of width $B$ (along the moment plane) and length $L$, the resultant vertical force acts at eccentricity:

$$e = \frac{M}{P}.$$

Assuming a rigid footing and linear elastic Winkler soil pressure distribution with full ground contact, the extreme edge pressures are:

$$q_{\max,\min} = \frac{P}{B L}\left(1 \pm \frac{6 e}{B}\right) \qquad \left(\text{valid for } e \le \frac{B}{6}\right).$$

The boundary $e = B/6$ defines the **middle-third kern**: for $e \le B/6$, $q_{\min} \ge 0$ everywhere and the entire base remains in compression. If $e > B/6$, soil cannot sustain tension, so part of the footing lifts off and the compressed contact zone shrinks to length $B_{\text{eff}} = 3(B/2 - e)$, amplifying peak edge pressure to:

$$q_{\max} = \frac{2 P}{3 L (B/2 - e)} \qquad \left(\text{valid for } \frac{B}{6} < e < \frac{B}{2}\right).$$

Separately, **overturning stability** about the toe of a footing or retaining wall compares stabilizing gravity resisting moments $M_R$ against destabilizing lateral overturning moments $M_O$:

$$\text{FS}_{\text{OT}} = \frac{M_R}{M_O}.$$

Both checks must pass independently: a footing can satisfy $\text{FS}_{\text{OT}} \ge 2.0$ yet still crush the soil edge if $q_{\max} > q_{\text{allow}}$, or lift off into nonlinear soil redistribution if $e > B/6$.

## 4. Worked Example: Square Footing Under Groundwater Rise and Moment

Consider a synthetic square footing (`SynthPad-2`, $B = L = 2.50\text{ m}$) founded at depth $D_f = 1.20\text{ m}$ in cohesive-frictional soil with $c' = 12.0\text{ kPa}$, unit weight $\gamma = 18.5\text{ kN/m}^3$ above the water table, $\gamma_{\text{sat}} = 20.0\text{ kN/m}^3$ below it, and Terzaghi factors $N_c = 25.1$, $N_q = 12.7$, $N_\gamma = 9.7$ ($s_c = 1.3$, $s_\gamma = 0.8$).

1. **Dry baseline ($D_w > D_f + B$):**
   - Overburden at base: $\bar{q} = 18.5 \times 1.20 = 22.20\text{ kPa}$.
   - $q_{\text{ult}} = 12.0(25.1)(1.3) + 22.20(12.7) + 0.5(18.5)(2.50)(9.7)(0.8) = 391.56 + 281.94 + 179.45 = 852.95\text{ kPa}$.
   - With $\text{FS} = 3.00$, $q_{\text{allow}} = 852.95 / 3.00 = 284.3\text{ kPa}$.
2. **Flooded case (water table rises to ground surface, $D_w = 0$):**
   - Buoyant unit weight: $\gamma' = 20.0 - 9.81 = 10.19\text{ kN/m}^3$.
   - Overburden drops to $\bar{q} = 10.19 \times 1.20 = 12.228\text{ kPa}$.
   - $q_{\text{ult,wet}} = 391.56 + 12.228(12.7) + 0.5(10.19)(2.50)(9.7)(0.8) = 391.56 + 155.30 + 98.84 = 645.70\text{ kPa}$, reducing allowable bearing by $24.3\%$ solely from pore-pressure buoyancy.
3. **Eccentric contact pressure check:** Under service load $P = 600.0\text{ kN}$ and moment $M = 180.0\text{ kN}\cdot\text{m}$, eccentricity is $e = 180.0 / 600.0 = 0.300\text{ m}$. Because $B/6 = 2.50 / 6 = 0.4167\text{ m}$, $e \le B/6$ holds, giving full compression with:
   $$q_{\max} = \frac{600.0}{2.50^2}\left(1 + \frac{6(0.300)}{2.50}\right) = 96.0(1.72) = 165.1\text{ kPa}, \qquad q_{\min} = 96.0(0.28) = 26.88\text{ kPa}.$$
   Even in the flooded state ($q_{\text{allow,wet}} = 645.70 / 3.00 = 215.2\text{ kPa}$), $q_{\max} = 165.1\text{ kPa} \le 215.2\text{ kPa}$ satisfies the bearing limit.

## 5. Model Assumptions and Non-Operational Boundaries

Terzaghi's bearing equation assumes homogeneous isotropic soil, general shear failure (punching or local shear in loose sands reduces $N_c, N_q, N_\gamma$ drastically), level ground, and rigid footing contact. Real foundation engineering requires site borings, laboratory triaxial/oedometer testing, and local geotechnical review. All soil parameters here are synthetic instructional values and provide no site clearance, PE sign-off, or excavation guidance.
