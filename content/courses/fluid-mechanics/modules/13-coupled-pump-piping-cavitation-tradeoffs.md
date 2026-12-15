# Coupled Pump–Piping–Cavitation and Multi-Constraint Hydraulic Trade-Offs

**Course:** Fluid Mechanics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no industrial pump selection, piping-code, or water-hammer safety certification claims.

## 1. Pump–System Operating Point and Affinity Coupling

Real hydraulic loops couple turbomachinery supply with viscous system demand. Approximating a centrifugal pump's head–discharge curve near design by $H_p(Q) = H_0 - a Q^2$ and matching it against the system demand curve
$$H_{\text{sys}}(Q) = \Delta z + \left(f\frac{L}{D} + \sum K_L\right)\frac{Q^2}{2 g A^2} = \Delta z + K_{\text{sys}} Q^2$$
determines the steady operating point $(Q^*, H^*)$ where $H_p(Q^*) = H_{\text{sys}}(Q^*)$:
$$Q^* = \sqrt{\frac{H_0 - \Delta z}{a + K_{\text{sys}}}}.$$
Fluid hydraulic power delivered to the stream is $\dot{W}_f = \rho g Q^* H^*$, while shaft input power is $P_{\text{shaft}} = \rho g Q^* H^* / \eta_{\text{pump}}$. Because $K_{\text{sys}} \propto D^{-5}$ at fixed friction factor, slightly downsizing pipe diameter drives $K_{\text{sys}}$ sharply upward, throttling $Q^*$ and elevating required pumping head.

## 2. Suction Cavitation ($NPSH_A$) and Joukowsky Water-Hammer Surge

Even when discharge head is ample, low suction pressure at the impeller eye causes vapor-bubble nucleation and violent collapse (**cavitation**). Applying Bernoulli with suction losses $h_{L,s}$ from an open atmospheric reservoir at $p_{\text{atm}}$ down or up a suction lift $z_s$ ($z_s > 0$ when the pump sits above the reservoir surface) gives **Net Positive Suction Head Available**:
$$NPSH_A = \frac{p_{\text{atm}} - p_v}{\rho g} - z_s - h_{L,s}.$$
Cavitation avoidance requires $NPSH_A \ge NPSH_R$ (the pump's required suction margin).

Conversely, rapidly closing a downstream valve converts kinetic energy into elastic fluid and pipe-wall compression. For sudden closure ($t_{\text{close}} < 2L/a_{\text{wave}}$), the **Joukowsky water-hammer surge** peak pressure rise is:
$$\Delta p_{\text{surge}} = \rho a_{\text{wave}} V,$$
where $a_{\text{wave}}$ is the effective acoustic wave speed in the fluid–pipe conduit ($\sim 1000\text{–}1400\text{ m/s}$ in rigid water pipes).

## 3. Coupled vs. Decoupled Engineering Levers

Multi-constraint loop design demands separating tight couplings from orthogonal adjustments:
- **Tightly coupled ($D$ or $Q$):** Changing pipe diameter $D$ alters velocity $V = 4Q/(\pi D^2)$, Reynolds number $Re_D$, system friction head $h_f$, shaft power $P_{\text{shaft}}$, and Joukowsky surge $\Delta p_{\text{surge}}$ simultaneously.
- **Decoupled suction lever ($z_s$):** Lowering pump elevation relative to the supply tank (reducing $z_s$, or flooding suction $z_s < 0$) increases $NPSH_A$ one-for-one without changing loop velocity $V$, head loss $h_{\text{sys}}$, or surge $\Delta p_{\text{surge}}$ (assuming static lift $\Delta z$ between supply and delivery reservoirs stays fixed).
- **Decoupled mechanical lever ($\eta_{\text{pump}}$):** Improving hydraulic efficiency lowers $P_{\text{shaft}}$ without changing $Q^*$, $H^*$, $NPSH_A$, or $\Delta p_{\text{surge}}$.

## 4. Worked Example: Coupled Operating Point, Shaft Power, and Suction Check

Consider synthetic water ($\rho = 998\text{ kg/m}^3$, $p_{\text{atm}} = 101{,}325\text{ Pa}$, $p_v = 2338\text{ Pa}$, $g = 9.81\text{ m/s}^2$, $a_{\text{wave}} = 1200\text{ m/s}$) in a $D = 0.120\text{ m}$ loop with pump curve $H_p(Q) = 38.0 - 12{,}000\,Q^2$ ($\eta = 0.78$) and system curve $H_{\text{sys}}(Q) = 14.0 + 28{,}000\,Q^2$:
1. **Operating flow and head:**
   $$Q^* = \sqrt{\frac{38.0 - 14.0}{12{,}000 + 28{,}000}} = \sqrt{6.00 \times 10^{-4}} = 0.02449\text{ m}^3/\text{s}, \qquad H^* = 38.0 - 12{,}000(6.00 \times 10^{-4}) = 30.80\text{ m}.$$
2. **Velocity and Joukowsky surge:** $V = \frac{4 \times 0.02449}{\pi(0.120)^2} = 2.166\text{ m/s}$, giving $\Delta p_{\text{surge}} = 998 \times 1200 \times 2.166 = 2.594\text{ MPa}$.
3. **Shaft power and suction check:** $P_{\text{shaft}} = \frac{998 \times 9.81 \times 0.02449 \times 30.80}{0.78 \times 1000} = 9.47\text{ kW}$; with $z_s = 2.50\text{ m}$ and $h_{L,s} = 1.20\text{ m}$, $NPSH_A = \frac{101{,}325 - 2338}{998 \times 9.81} - 2.50 - 1.20 = 6.41\text{ m}$.

## 5. Model Assumptions and Scope Boundaries

Quadratic pump curves neglect shutoff instability and off-design efficiency drop; Joukowsky's formula assumes instantaneous valve closure without surge tanks or pipe-wall elastic coupling beyond constant $a_{\text{wave}}$. All figures and thresholds are synthetic instructional bounds.
