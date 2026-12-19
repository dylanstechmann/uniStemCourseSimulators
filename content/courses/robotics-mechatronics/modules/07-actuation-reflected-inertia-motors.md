# Electromechanical Actuation: DC/BLDC Motors, Reflected Inertia, and Thermal Limits

**Course:** Robotics and Mechatronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Electromechanical Coupling in Servo Actuators

Robotic joints convert electrical bus power into mechanical shaft torque predominantly through permanent-magnet DC or brushless DC (BLDC) servo motors paired with speed-reducing gearheads (planetary, cycloidal, or harmonic drives). Neglecting fast electrical inductance $L_a$ relative to mechanical time constants ($\tau_e = L_a/R_a \ll \tau_m$), the equivalent armature loop obeys Kirchhoff's voltage law and Lorentz electromagnetic torque generation:

$$V_m = I R_a + K_e \omega_m, \qquad \tau_{\text{em}} = K_t I,$$

where $V_m$ is terminal voltage ($\text{V}$), $I$ is winding current ($\text{A}$), $R_a$ is terminal winding resistance ($\Omega$), $\omega_m$ is motor shaft speed ($\text{rad/s}$), $K_e$ is back-EMF constant ($\text{V}\cdot\text{s/rad}$), and $K_t$ is torque constant ($\text{N}\cdot\text{m/A}$). Under a fixed bus voltage $V_s$, the linear torque–speed envelope runs from no-load speed $\omega_{\text{nl}} = V_s / K_e$ (at $\tau_{\text{em}} = 0$) to stall torque $\tau_{\text{stall}} = K_t V_s / R_a$ (at $\omega_m = 0$).

## 2. First-Principles Derivation

### 2.1 Electromechanical Power Balance, Copper Loss, and Motor Constant $K_m$

Multiply Kirchhoff's voltage equation by armature current $I$ to obtain the instantaneous electrical power balance:

$$P_{\text{elec}} = V_m I = I^2 R_a + (K_e \omega_m) I.$$

The first term $P_{\text{loss}} = I^2 R_a$ dissipates irreversibly as Joule heat in the copper windings. By conservation of energy in a lossless air-gap magnetic field, the remaining electrical power converted into mechanical shaft power $P_{\text{mech}} = \tau_{\text{em}}\omega_m = (K_t I)\omega_m$ must equal $(K_e \omega_m) I$ for all operating points, proving the exact SI duality:

$$K_t = K_e \qquad \left[\text{N}\cdot\text{m/A} \equiv \text{V}\cdot\text{s/rad}\right].$$

Eliminating current $I = \tau_{\text{em}} / K_t$ from copper loss defines the **motor constant** $K_m$ (units $\text{N}\cdot\text{m}/\sqrt{\text{W}}$):

$$P_{\text{loss}} = I^2 R_a = \left(\frac{\tau_{\text{em}}}{K_t}\right)^2 R_a = \frac{\tau_{\text{em}}^2}{K_m^2}, \qquad K_m = \frac{K_t}{\sqrt{R_a}}.$$

Why does $K_m$ measure intrinsic electromagnetic efficiency independently of winding choice? Suppose a motor frame has fixed stator slot area and copper fill factor, and you rewind it with $n_w$ times as many turns of thinner wire (cross-sectional area scaled by $1/n_w$). Magnetic flux linkage and torque constant scale linearly ($K_t \propto n_w$), wire length scales as $n_w$, and resistance scales as length divided by area ($R_a \propto n_w^2$). Therefore $K_m = K_t / \sqrt{R_a} \propto n_w / \sqrt{n_w^2} = \text{const}$: rewinding trades higher voltage/lower current against lower voltage/higher current without changing thermal copper loss at a given torque! Combining $P_{\text{loss}}$ with winding-to-ambient thermal resistance $R_{\text{th}}$ ($\text{K/W}$) bounds steady-state continuous torque directly:

$$\Delta T = P_{\text{loss}} R_{\text{th}} \le \Delta T_{\max} \quad \Longrightarrow \quad \tau_{\text{cont}} = K_m \sqrt{\frac{\Delta T_{\max}}{R_{\text{th}}}}.$$

Meanwhile, electrical voltage headroom bounds high-speed torque along the torque–speed line:

$$\tau_{\text{em}}(\omega_m) = \frac{K_t}{R_a}\left(V_s - K_e \omega_m\right) = \tau_{\text{stall}}\left(1 - \frac{\omega_m}{\omega_{\text{nl}}}\right).$$

### 2.2 Reflected Load Inertia $J_{\text{eq}}$ Across a Gearhead

Couple a motor rotor (inertia $J_m$, angle $\theta_m$) to an inertial load ($J_L$, angle $\theta_L$, external load torque $\tau_L$) through a rigid gear reduction of ratio $N = \theta_m / \theta_L = \omega_m / \omega_L > 1$. Express total kinetic energy solely in motor coordinates $\dot{\theta}_m = \omega_m$ using $\omega_L = \omega_m / N$:

$$K = \frac{1}{2} J_m \omega_m^2 + \frac{1}{2} J_L \omega_L^2 = \frac{1}{2}\left(J_m + \frac{J_L}{N^2}\right)\omega_m^2 = \frac{1}{2} J_{\text{eq}} \omega_m^2, \qquad J_{\text{eq}} = J_m + \frac{J_L}{N^2}.$$

Load inertia reflects across the gearhead onto the motor shaft reduced by $1/N^2$ (conversely, rotor inertia reflects onto the joint link multiplied by $N^2$). Including gear-mesh forward efficiency $\eta \in (0, 1]$ (where mechanical power transmitted to the load is $\eta\,\tau_{\text{gear}}\omega_m = (\tau_L + J_L \ddot{\theta}_L)\omega_L$) yields the motor-shaft torque balance:

$$\tau_m = J_m \ddot{\theta}_m + \frac{\tau_L + J_L \ddot{\theta}_L}{N\eta} = J_m (N\ddot{\theta}_L) + \frac{\tau_L + J_L \ddot{\theta}_L}{N\eta}.$$

### 2.3 Impedance-Matching Optimal Gear Ratio $N^*$

Suppose an actuator with peak available motor torque $\tau_m$ accelerates a pure inertial load ($\tau_L = 0$, $\eta = 1$). Solving the torque balance for load angular acceleration $\ddot{\theta}_L$ gives:

$$\ddot{\theta}_L(N) = \frac{\tau_m}{N J_m + J_L / N}.$$

Notice the competing limits: at very small $N$, the gearhead provides weak torque multiplication so load inertia $J_L/N$ dominates; at very large $N$, the motor spends nearly all its torque accelerating its own rotor through $N\ddot{\theta}_L$ ($N J_m$ dominates). Maximizing $\ddot{\theta}_L(N)$ minimizes the denominator $f(N) = N J_m + J_L / N$:

$$\frac{df}{dN} = J_m - \frac{J_L}{N^2} = 0 \quad \Longrightarrow \quad N^* = \sqrt{\frac{J_L}{J_m}}, \qquad \frac{d^2 f}{dN^2} = \frac{2 J_L}{N^3} > 0.$$

At this **impedance-matched gear ratio** $N^*$, the reflected load inertia equals the motor rotor inertia ($J_L/(N^*)^2 = J_m$, mismatch ratio $\gamma_J = \frac{J_L}{N^2 J_m} = 1$, $J_{\text{eq}} = 2 J_m$), and peak load acceleration achieves its exact upper bound:

$$\ddot{\theta}_{L,\max} = \frac{\tau_m}{2\sqrt{J_m J_L}}.$$

When a nonzero static torque $\tau_L > 0$ also acts on the load (with $\eta = 1$), maximizing $\ddot{\theta}_L(N) = (\tau_m - \tau_L/N)/(N J_m + J_L/N)$ shifts the optimal ratio upward to $N^*_{\text{loaded}} = \frac{\tau_L}{\tau_m} + \sqrt{\left(\frac{\tau_L}{\tau_m}\right)^2 + \frac{J_L}{J_m}}$, requiring higher reduction to offload gravity before optimizing inertial transfer.

## 3. Quantitative Scaling & Regime Comparison

| Actuator Architecture | Typical Gear Ratio $N$ | Inertia Ratio $\gamma_J = J_L/(N^2 J_m)$ | Backdrivability & Impact Impedance | Dominant Bottleneck |
| --- | --- | --- | --- | --- |
| Direct-drive (DD) torque motor | $N = 1$ | $\gamma_J \gg 10$ | Zero backlash; fully backdrivable | Continuous copper heat ($\tau^2 / K_m^2$) |
| Quasi-direct-drive (QDD) | $N \approx 5\text{–}10$ | $\gamma_J \approx 1\text{–}5$ | Transparent impact & proprioceptive force | Peak torque density & thermal margin |
| Impedance-matched servo | $N = \sqrt{J_L / J_m}$ | $\gamma_J = 1$ | Peak inertial acceleration $\tau_m / (2\sqrt{J_m J_L})$ | Balanced rotor/load inertia & bus voltage |
| High-ratio harmonic / planetary | $N \approx 50\text{–}120$ | $\gamma_J \ll 1$ | Non-backdrivable; high reflected rotor inertia $N^2 J_m$ | Back-EMF ceiling ($K_e N \omega_L$) & tooth wear |

## 4. Worked Example: Inertia Matching, Copper Loss, and Thermal-Limited Acceleration

1. **Inertia matching, Joule loss, and bus voltage:** A motor ($J_m = 2.00 \times 10^{-4}\text{ kg}\cdot\text{m}^2$, $K_t = K_e = 0.200\text{ N}\cdot\text{m/A}$, $R_a = 0.80\;\Omega$) drives $J_L = 0.180\text{ kg}\cdot\text{m}^2$ against steady load $\tau_L = 18.0\text{ N}\cdot\text{m}$ at $\omega_L = 4.00\text{ rad/s}$ with $\eta = 0.90$:
   - Optimal ratio: $N^* = \sqrt{0.180 / (2.00 \times 10^{-4})} = 30.0$, giving $J_L/N^2 = 2.00 \times 10^{-4}\text{ kg}\cdot\text{m}^2$ and $J_{\text{eq}} = 4.00 \times 10^{-4}\text{ kg}\cdot\text{m}^2$.
   - Winding current and copper heat: $I = 18.0 / (30.0 \times 0.90 \times 0.200) = 3.333\text{ A}$, $P_{\text{loss}} = 3.333^2(0.80) = 8.889\text{ W}$ (matching $\tau_m^2 / K_m^2$ with $K_m = 0.200/\sqrt{0.80} = 0.2236\text{ N}\cdot\text{m}/\sqrt{\text{W}}$).
   - Required bus voltage: $V_{\text{req}} = 3.333(0.80) + 0.200(30.0 \times 4.00) = 26.67\text{ V}$.
2. **Thermal-limited impedance-matched acceleration:** Consider an actuator with $K_m = 0.250\text{ N}\cdot\text{m}/\sqrt{\text{W}}$, $J_m = 2.00 \times 10^{-4}\text{ kg}\cdot\text{m}^2$, $R_{\text{th}} = 3.20\text{ K/W}$, and $\Delta T_{\max} = 80.0\text{ K}$ accelerating $J_L = 0.320\text{ kg}\cdot\text{m}^2$ at $N^* = \sqrt{0.320/(2.00 \times 10^{-4})} = 40.0$ ($\eta = 1$):
   - Thermal ceiling: $P_{\text{cu,max}} = 80.0 / 3.20 = 25.0\text{ W} \implies \tau_{\text{cont}} = 0.250\sqrt{25.0} = 1.250\text{ N}\cdot\text{m}$.
   - Peak continuous load acceleration: $\ddot{\theta}_{L,\max} = 1.250 / \bigl(2\sqrt{2.00 \times 10^{-4} \times 0.320}\bigr) = 1.250 / 0.0160 = 78.125\text{ rad/s}^2$.

## 5. Model Breakdown & Hardware Confounders

- **Temperature-dependent copper resistance:** Copper resistivity rises roughly $+0.39\%/\text{K}$ ($R_a(T) = R_{a,25}[1 + 0.00393(T - 25^\circ\text{C})]$); a $+80\text{ K}$ winding rise increases $R_a$ by $31\%$, creating positive thermal feedback ($P_{\text{loss}} \uparrow \implies T \uparrow \implies R_a \uparrow$) that shrinks continuous torque margin by $13\%$.
- **Core saturation and speed-dependent iron losses:** Above rated current, stator iron saturates so effective $K_t(I)$ droops, while at high $\omega_m$ eddy-current and hysteresis losses scale as $\omega_m^2$ and $\omega_m$, adding heat not captured by $I^2 R_a$.
- **Gearhead compliance, backlash, and non-symmetric backdriving:** Real gearboxes exhibit lower backdriving efficiency than forward efficiency ($\eta_{\text{back}} < \eta_{\text{fwd}}$), torsional windup that lowers control bandwidth when $\gamma_J \gg 4$, and tooth torque limits that can bind before motor thermal limits. No UL/IEC hardware qualification or safety certification is implied.
