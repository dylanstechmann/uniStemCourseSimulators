# Synchronous Machines and Transient Rotor-Angle Stability

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Synchronous Speed and Steady-State Power-Angle Characteristic

A synchronous generator converts mechanical shaft torque into AC electrical power locked to system frequency $f$ by its magnetic pole count $p$ (an even integer):

$$n_s = \frac{120 f}{p} \quad [\text{rpm}], \qquad \omega_s = 2\pi f \quad [\text{rad/s, electrical}].$$

In a balanced cylindrical-rotor machine (neglecting stator armature resistance $R_a \ll X_s$), internal excitation EMF $\tilde{E}_f = E_f \angle \delta$ drives terminal voltage $\tilde{V} = V \angle 0^\circ$ through synchronous reactance $X_s$ (or transient reactance $X_d'$ on sub-second dynamic timescales). Computing $S = \tilde{V} ((\tilde{E}_f - \tilde{V}) / (jX_s))^*$ yields active and reactive electrical power delivered to the bus:

$$P_e(\delta) = \frac{E_f V}{X_s} \sin\delta = P_{\max} \sin\delta, \qquad Q_e(\delta) = \frac{E_f V \cos\delta - V^2}{X_s}.$$

Steady-state static stability requires $\partial P_e / \partial \delta > 0$, bounding stable rotor angle to $0 < \delta < \pi/2$ ($90^\circ$) on an ideal lossless link. Increasing field excitation $E_f$ raises both the pull-out limit $P_{\max}$ and reactive power output $Q_e$.

## 2. Inertia Constant ($H$) and the Rotor Swing Equation

Because synchronous rotors store kinetic energy $E_{\text{kin}} = \frac{1}{2} J \omega_m^2$ at synchronous mechanical speed $\omega_m = 2\omega_s / p$, any sudden imbalance between mechanical turbine power $P_m$ and electrical load power $P_e$ accelerates or decelerates the rotor. Normalizing stored kinetic energy at synchronous speed by machine MVA rating $S_{\text{rated}}$ defines the **inertia constant** $H$ in seconds:

$$H = \frac{\frac{1}{2} J \omega_{m,s}^2}{S_{\text{rated}}} \quad [\text{s}].$$

Typically $H \approx 2\text{–}6\text{ s}$ for synchronous turbo-generators, meaning stored rotor kinetic energy equals $2\text{–}6$ seconds of rated MVA output. Writing Newton's rotational law in per-unit electrical angle $\delta$ (with damping neglected) gives the classical **swing equation**:

$$\frac{2 H}{\omega_s} \frac{d^2 \delta}{dt^2} = P_m - P_e(\delta) \quad [\text{pu}].$$

Immediately following a fault that drops electrical power from $P_m$ to $P_{e,\text{fault}}$, the rotor experiences initial angular acceleration $\alpha_0 = \frac{\omega_s}{2H}(P_m - P_{e,\text{fault}})$ in $\text{rad/s}^2$. Notice that replacing synchronous generators with inertia-less grid-following inverters lowers aggregate system $H$, increasing the initial rate of change of frequency ($\text{RoCoF} \propto \Delta P / (2H)$) after a disturbance.

## 3. Equal-Area Criterion (EAC) for Transient Stability

For a single machine connected to an infinite bus (SMIB), the swing equation can be integrated once without time-marching by multiplying both sides by $2(d\delta/dt)$:

$$\frac{d}{dt}\left[\left(\frac{d\delta}{dt}\right)^2\right] = \frac{\omega_s}{H}(P_m - P_e(\delta))\frac{d\delta}{dt} \implies \left(\frac{d\delta}{dt}\right)^2 = \frac{\omega_s}{H} \int_{\delta_0}^{\delta} (P_m - P_e(\theta))\,d\theta.$$

For the rotor to return to synchronous speed ($d\delta/dt = 0$) after clearing a fault at clearing angle $\delta_{\text{cl}}$ before swinging past the unstable post-fault equilibrium $\delta_{\max} = \pi - \arcsin(P_m / P_{\max,\text{post}})$, the kinetic energy gained during fault acceleration ($A_{\text{acc}}$) must be completely absorbed by post-fault decelerating area ($A_{\text{dec}}$):

$$A_{\text{acc}} = \int_{\delta_0}^{\delta_{\text{cl}}} (P_m - P_{e,\text{fault}}(\delta))\,d\delta \le A_{\text{dec}} = \int_{\delta_{\text{cl}}}^{\delta_{\max}} (P_{e,\text{post}}(\delta) - P_m)\,d\delta.$$

Setting $A_{\text{acc}} = A_{\text{dec}}$ for a bolted terminal three-phase fault ($P_{e,\text{fault}} = 0$) and post-fault transfer limit $P_{\max,\text{post}}$ yields the exact **critical clearing angle** $\delta_{\text{cr}}$:

$$\cos\delta_{\text{cr}} = \frac{P_m(\delta_{\max} - \delta_0) + P_{\max,\text{post}} \cos\delta_{\max}}{P_{\max,\text{post}}}.$$

Any fault cleared at $\delta_{\text{cl}} < \delta_{\text{cr}}$ remains first-swing stable in this lossless model; clearing beyond $\delta_{\text{cr}}$ causes monotonic pole slipping.

## 4. Worked Example: Swing Acceleration and EAC Margin on `SynthGen-5`

Consider synthetic 4-pole, $60.0\text{ Hz}$ synchronous generator `SynthGen-5` with $H = 3.50\text{ s}$ ($\omega_s = 120\pi = 376.99\text{ rad/s}$) operating at $P_m = 0.700\text{ pu}$ against $P_{\max,\text{pre}} = P_{\max,\text{post}} = 1.400\text{ pu}$.

1. **Synchronous speed and initial angle:** $n_s = 120(60)/4 = 1800\text{ rpm}$, and $\delta_0 = \arcsin(0.700/1.400) = \pi/6 = 0.5236\text{ rad}$ ($30.0^\circ$), so $\delta_{\max} = \pi - \pi/6 = 2.6180\text{ rad}$ ($150.0^\circ$).
2. **Initial acceleration during bolted 3-phase fault ($P_{e,\text{fault}} = 0$):**
   $$\alpha_0 = \frac{376.99}{2 \times 3.50}(0.700 - 0) = 37.70\text{ rad/s}^2.$$
3. **Critical clearing angle:**
   $$\cos\delta_{\text{cr}} = \frac{0.700(2.6180 - 0.5236)}{1.400} + \cos(2.6180) = 1.0472 - 0.8660 = 0.1812 \implies \delta_{\text{cr}} = 1.3886\text{ rad} \quad (79.56^\circ).$$

## 5. Modeling Assumptions and Non-Operational Boundaries

The classical SMIB swing equation holds internal voltage $E'$ constant behind $X_d'$, neglects governor mechanical lag, AVR exciter dynamics, amortisseur damping, and multi-machine inter-area modes, and applies strictly to first-swing stability. All machine constants are synthetic teaching inputs with no protection setting or grid-synchronization instruction.
