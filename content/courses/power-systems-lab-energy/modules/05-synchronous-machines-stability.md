# Synchronous Machines and Transient Rotor-Angle Stability

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Synchronous Speed and Steady-State Electromechanical Coupling

A synchronous generator converts mechanical shaft torque into balanced three-phase AC electrical power locked to system electrical frequency $f$ by its magnetic pole count $p$ (an even integer):

$$n_s = \frac{120 f}{p} \quad [\text{rpm}], \qquad \omega_s = 2\pi f \quad [\text{rad/s, electrical}], \qquad \omega_{m,s} = \frac{2}{p}\omega_s \quad [\text{rad/s, mechanical}].$$

In a balanced cylindrical-rotor machine (neglecting stator armature resistance $R_a \ll X_s$), internal field excitation induces an internal EMF phasor $\tilde{E}_f = E_f \angle \delta$ whose phase angle $\delta$ (the electrical **rotor or torque angle**) leads terminal voltage $\tilde{V} = V \angle 0^\circ$ across synchronous reactance $X_s$ (or transient reactance $X_d'$ on sub-second fault timescales).

## 2. First-Principles Derivation

### 2.1 Air-Gap Electromagnetic Torque and the Power-Angle Curve

Applying KVL to the per-phase cylindrical-rotor synchronous equivalent circuit gives stator armature current $\tilde{I}_a = (\tilde{E}_f - \tilde{V}) / (j X_s)$. Computing three-phase complex electrical power delivered at the terminals (using line-to-line magnitudes $E_f, V$ or per-unit quantities identically):

$$S_e = \tilde{V}\tilde{I}_a^* = V\left(\frac{E_f e^{j\delta} - V}{j X_s}\right)^* = V\left(\frac{E_f e^{-j\delta} - V}{-j X_s}\right) = j\frac{E_f V(\cos\delta - j\sin\delta) - V^2}{X_s}.$$

Separating real and imaginary components yields the exact lossless **power-angle** and reactive-output curves:

$$P_e(\delta) = \frac{E_f V}{X_s}\sin\delta = P_{\max}\sin\delta, \qquad Q_e(\delta) = \frac{E_f V\cos\delta - V^2}{X_s}.$$

Dividing air-gap power $P_e$ by synchronous mechanical angular speed $\omega_{m,s} = (2/p)\omega_s$ gives the electromagnetic opposing shaft torque:

$$T_e(\delta) = \frac{P_e(\delta)}{\omega_{m,s}} = \frac{p}{2\omega_s}\frac{E_f V}{X_s}\sin\delta.$$

Differentiating $P_e(\delta)$ defines the **synchronizing power coefficient** $P_s = \frac{dP_e}{d\delta} = \frac{E_f V}{X_s}\cos\delta$. Static small-signal stability requires a restoring torque whenever $\delta$ increases ($P_s > 0$), confining stable steady-state equilibria to $0 < \delta < \pi/2$ ($90^\circ$). Raising field excitation $E_f$ simultaneously boosts the pull-out ceiling $P_{\max}$ and reactive power export $Q_e$.

### 2.2 Rotor Inertia Constant ($H$) and the Swing Equation

Let total rotor-plus-turbine moment of inertia be $J$ ($\text{kg}\cdot\text{m}^2$) and instantaneous mechanical rotor angle be $\theta_m(t) = \omega_{m,s} t + \delta_m(t)$. Newton's second law for rotational motion states:

$$J \frac{d^2 \theta_m}{dt^2} = J \frac{d^2 \delta_m}{dt^2} = T_m - T_e.$$

Multiplying both sides by $\omega_{m,s}$ converts torques into powers ($P_m = \omega_{m,s} T_m$, $P_e = \omega_{m,s} T_e$ near synchronous speed):

$$J \omega_{m,s} \frac{d^2 \delta_m}{dt^2} = P_m - P_e.$$

Relate mechanical rotor angle deviation $\delta_m$ to electrical torque angle $\delta = (p/2)\delta_m$ via $\omega_{m,s} = (2/p)\omega_s$, so $J\omega_{m,s}\ddot{\delta}_m = (J\omega_{m,s}^2/\omega_s)\ddot{\delta}$. Defining the **inertia constant** $H$ as stored kinetic energy at synchronous speed normalized by machine apparent-power base $S_{\text{rated}}$:

$$H = \frac{\frac{1}{2} J \omega_{m,s}^2}{S_{\text{rated}}} \quad [\text{s}] \implies J \omega_{m,s}^2 = 2 H S_{\text{rated}}.$$

Dividing both sides of the power balance by $S_{\text{rated}}$ yields the classical per-unit **swing equation** (neglecting damper-winding damping $D\dot{\delta}$):

$$\frac{2 H}{\omega_s}\frac{d^2 \delta}{dt^2} = P_{m,\text{pu}} - P_{e,\text{pu}}(\delta) \quad [\text{pu}].$$

Two critical physical consequences follow directly:
1. **Initial fault acceleration and RoCoF:** Immediately after a disturbance drops electrical power from $P_m$ to $P_{e,\text{fault}}$, initial angular acceleration is $\alpha_0 = \frac{\omega_s}{2H}(P_m - P_{e,\text{fault}})$ ($\text{rad/s}^2$), corresponding to frequency rate of change $\text{RoCoF} = \frac{df}{dt} = \frac{f_0}{2H}(P_m - P_e)$. Replacing high-$H$ synchronous machines ($H \approx 2\text{–}6\text{ s}$) with inertia-less grid-following inverters lowers aggregate $H$ and steepens $\text{RoCoF}$ after contingencies.
2. **Electromechanical natural oscillation frequency:** Linearizing around equilibrium $\delta_0$ ($\delta = \delta_0 + \Delta\delta$, $P_e \approx P_m + P_s \Delta\delta$) gives $\ddot{\Delta\delta} + \frac{\omega_s P_s}{2H}\Delta\delta = 0$, proving undamped rotor swing frequency $\omega_n = \sqrt{\frac{\omega_s P_s}{2H}}$ (typically $f_n = \omega_n/(2\pi) \approx 0.7\text{–}2.0\text{ Hz}$).

### 2.3 Equal Area Criterion (EAC) and Critical Clearing Time

For a single machine connected to an infinite bus (SMIB), multiply the swing equation by integrating factor $2\dot{\delta}$:

$$\frac{d}{dt}\!\left[\left(\frac{d\delta}{dt}\right)^2\right] = \frac{\omega_s}{H}\left(P_m - P_e(\delta)\right)\frac{d\delta}{dt} \implies \left(\frac{d\delta}{dt}\right)^2 = \frac{\omega_s}{H}\int_{\delta_0}^{\delta}\left(P_m - P_e(\theta)\right)\,d\theta.$$

Suppose a fault occurs at $\delta = \delta_0 = \arcsin(P_m/P_{\max,\text{pre}})$ and is cleared at $\delta = \delta_{\text{cl}}$, switching the power-angle curve from $P_{e,\text{fault}}(\delta) = P_{\max,\text{fault}}\sin\delta$ to post-fault $P_{e,\text{post}}(\delta) = P_{\max,\text{post}}\sin\delta$. For the rotor to decelerate back to synchronous speed ($\dot{\delta} = 0$) before crossing the unstable post-fault equilibrium $\delta_{\max} = \pi - \arcsin(P_m / P_{\max,\text{post}})$, the net integral of $(P_m - P_e)$ from $\delta_0$ to $\delta_{\max}$ must be non-positive—meaning accelerating area $A_{\text{acc}}$ cannot exceed available decelerating area $A_{\text{dec}}$:

$$A_{\text{acc}} = \int_{\delta_0}^{\delta_{\text{cl}}} \left(P_m - P_{\max,\text{fault}}\sin\delta\right)\,d\delta \le A_{\text{dec}} = \int_{\delta_{\text{cl}}}^{\delta_{\max}} \left(P_{\max,\text{post}}\sin\delta - P_m\right)\,d\delta.$$

Evaluating both definite integrals analytically yields $A_{\text{acc}} = P_m(\delta_{\text{cr}} - \delta_0) + P_{\max,\text{fault}}(\cos\delta_{\text{cr}} - \cos\delta_0)$ and $A_{\text{dec}} = P_{\max,\text{post}}(\cos\delta_{\text{cr}} - \cos\delta_{\max}) - P_m(\delta_{\max} - \delta_{\text{cr}})$. Equating $A_{\text{acc}} = A_{\text{dec}}$ cancels $P_m \delta_{\text{cr}}$ identically and gives the general **critical clearing angle** $\delta_{\text{cr}}$:

$$\cos\delta_{\text{cr}} = \frac{P_m(\delta_{\max} - \delta_0) + P_{\max,\text{post}}\cos\delta_{\max} - P_{\max,\text{fault}}\cos\delta_0}{P_{\max,\text{post}} - P_{\max,\text{fault}}}.$$

In the limiting case of a bolted three-phase terminal fault ($P_{\max,\text{fault}} = 0$), this simplifies immediately to:

$$\cos\delta_{\text{cr}} = \frac{P_m(\delta_{\max} - \delta_0) + P_{\max,\text{post}}\cos\delta_{\max}}{P_{\max,\text{post}}}.$$

Moreover, because acceleration $\alpha_0 = \frac{\omega_s P_m}{2H}$ is strictly constant during a bolted fault ($P_e = 0$), integrating $\delta(t) = \delta_0 + \frac{1}{2}\alpha_0 t^2$ directly yields the exact **critical clearing time** $t_{\text{cr}}$:

$$t_{\text{cr}} = \sqrt{\frac{2(\delta_{\text{cr}} - \delta_0)}{\alpha_0}} = \sqrt{\frac{4 H (\delta_{\text{cr}} - \delta_0)}{\omega_s P_m}}.$$

Any breaker clearing slower than $t_{\text{cr}}$ allows $\delta$ to overshoot $\delta_{\max}$, causing loss of synchronism (pole slipping).

## 3. Quantitative Scaling & Regime Comparison

| Machine / Dynamic Regime | Inertia Constant $H$ (s) | Governing Reactance | Dominant Behavior | Critical Stability Constraint |
| --- | --- | --- | --- | --- |
| 2-pole steam turbo-generator ($3600\text{ rpm}$) | $3.0\text{–}6.0$ | $X_d' \approx 0.20\text{–}0.30\text{ pu}$ | High kinetic reserve; low RoCoF | First-swing $t_{\text{cr}} \sim 120\text{–}250\text{ ms}$ |
| 4-pole combined-cycle / nuclear ($1800\text{ rpm}$) | $4.0\text{–}7.0$ | $X_d' \approx 0.25\text{–}0.35\text{ pu}$ | Largest $H$; slower $f_n \approx 0.8\text{–}1.2\text{ Hz}$ | Post-fault corridor $P_{\max,\text{post}}$ loss |
| Multi-pole hydro salient rotor ($150\text{–}600\text{ rpm}$) | $2.0\text{–}4.0$ | $X_d' \ne X_q'$ (reluctance term) | Extra $\sin(2\delta)$ reluctance torque | Lower $H$; water-hammer governor lag |
| Small industrial diesel / CHP gen | $0.5\text{–}1.8$ | $X_d' \approx 0.15\text{–}0.25\text{ pu}$ | Rapid $\alpha_0$; short $t_{\text{cr}} < 100\text{ ms}$ | Fast breaker clearing & load-step droop |
| Grid-following inverter-dominated bus | $H_{\text{eff}} \to 0$ | Current-limited converter | High RoCoF; PLL loss of lock | Requires synthetic inertia / GFM control |

## 4. Worked Example: Swing Acceleration and EAC Margin on `SynthGen-5`

Consider synthetic 4-pole, $60.0\text{ Hz}$ synchronous generator `SynthGen-5` with $H = 3.50\text{ s}$ ($\omega_s = 120\pi = 376.99\text{ rad/s}$) operating at $P_m = 0.700\text{ pu}$ against $P_{\max,\text{pre}} = P_{\max,\text{post}} = 1.400\text{ pu}$.

1. **Synchronous speed and initial angle:** $n_s = 120(60)/4 = 1800\text{ rpm}$, and $\delta_0 = \arcsin(0.700/1.400) = \pi/6 = 0.5236\text{ rad}$ ($30.0^\circ$), giving $\delta_{\max} = \pi - \pi/6 = 2.6180\text{ rad}$ ($150.0^\circ$).
2. **Initial acceleration during bolted 3-phase fault ($P_{e,\text{fault}} = 0$):**
   $$\alpha_0 = \frac{376.99}{2 \times 3.50}(0.700 - 0) = 37.70\text{ rad/s}^2.$$
3. **Critical clearing angle and time:**
   $$\cos\delta_{\text{cr}} = \frac{0.700(2.6180 - 0.5236)}{1.400} + \cos(2.6180) = 1.0472 - 0.8660 = 0.1812 \implies \delta_{\text{cr}} = 1.3886\text{ rad} \quad (79.56^\circ).$$
   Substituting $\delta_{\text{cr}} - \delta_0 = 0.8650\text{ rad}$ into the constant-acceleration clearing integral gives $t_{\text{cr}} = \sqrt{2(0.8650)/37.70} = 0.2142\text{ s}$ ($12.9$ cycles at $60\text{ Hz}$).
4. **Small-signal synchronizing frequency:** At $\delta_0 = 30.0^\circ$, the synchronizing power coefficient is $P_s = 1.400\cos(30.0^\circ) = 1.2124\text{ pu}$, yielding natural electromechanical oscillation frequency $\omega_n = \sqrt{376.99 \times 1.2124 / (2 \times 3.50)} = 8.081\text{ rad/s}$, or $f_n = \omega_n / (2\pi) = 1.286\text{ Hz}$.

## 5. Model Breakdown & Engineering Confounders

- **Constant-$E'$ classical decay and AVR/PSS action:** Holding transient EMF $E'$ constant behind $X_d'$ ignores flux decay over $0.5\text{–}3\text{ s}$; high-gain automatic voltage regulators (AVRs) boost first-swing $P_{\max}$ but can introduce negative damping on subsequent swings unless stabilized by a Power System Stabilizer (PSS).
- **Salient-pole reluctance torque:** Hydro generators have unequal direct- and quadrature-axis reactances ($X_d > X_q$), adding a $\frac{V^2}{2}\left(\frac{1}{X_q} - \frac{1}{X_d}\right)\sin(2\delta)$ reluctance term that shifts peak power below $90^\circ$.
- **Multi-machine inter-area modes:** Real grids contain dozens of coupled oscillators whose inter-area modes ($0.2\text{–}0.8\text{ Hz}$) cannot be captured by a single SMIB equal-area diagram and require time-domain DAE simulation.
- **Amortisseur damping and stator resistance:** Damper bars dissipate slip energy proportional to $D\dot{\delta}$ during swings, while nonzero transmission resistance $R$ lowers $P_{\max}$ and shifts peak angle slightly below $90^\circ$.

All machine constants are synthetic teaching inputs with no protection setting, electrical licensing, or grid-synchronization instruction.
