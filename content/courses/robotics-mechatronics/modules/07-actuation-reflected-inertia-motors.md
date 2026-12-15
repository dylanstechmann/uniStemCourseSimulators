# Electromechanical Actuation: DC/BLDC Motors, Reflected Inertia, and Thermal Limits

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Electromechanical Motor Equations and Torque-Speed Envelopes

Most robotic manipulators are actuated by permanent-magnet DC or brushless DC (BLDC) servo motors driven through speed-reducing gearheads. Neglecting fast electrical inductance $L_a$ relative to mechanical timescales, the armature circuit obeys Kirchhoff's voltage balance and Lorentz torque generation:

$$V_m = I R_a + K_e \omega_m, \qquad \tau_{\text{em}} = K_t I,$$

where $V_m$ is terminal voltage ($\text{V}$), $I$ is current ($\text{A}$), $R_a$ is terminal winding resistance ($\Omega$), $\omega_m$ is motor shaft speed ($\text{rad/s}$), $K_e$ is the back-EMF constant ($\text{V}\cdot\text{s/rad}$), and $K_t$ is the torque constant ($\text{N}\cdot\text{m/A}$). By electromechanical energy conservation (electrical power $I(K_e \omega_m)$ converting reversibly to mechanical power $\tau_{\text{em}}\omega_m$), $K_t = K_e$ identically in consistent SI units. Under fixed bus voltage $V_s$, motor speed hits its no-load ceiling $\omega_{\text{nl}} = V_s / K_e$ when $I = 0$, while stall torque reaches $\tau_{\text{stall}} = K_t V_s / R_a$ at $\omega_m = 0$.

## 2. Gearheads, Reflected Inertia, and Optimal Inertia Matching

Connecting a motor to a load inertia $J_L$ and load torque $\tau_L$ through a gear reduction of ratio $N = \omega_m / \omega_L > 1$ and mechanical efficiency $\eta \in (0, 1]$ transforms kinetic energy as $\frac{1}{2} J_L \omega_L^2 = \frac{1}{2} (J_L / N^2) \omega_m^2$. Consequently, load inertia reflects across the gearhead onto the motor shaft scaled by $1/N^2$:

$$J_{\text{eff}} = J_m + \frac{J_L}{N^2}, \qquad \tau_m = J_m (N \ddot{\theta}_L) + \frac{\tau_L + J_L \ddot{\theta}_L}{N \eta}.$$

Notice a classic optimization trade-off when accelerating an inertial load ($\tau_L = 0, \eta = 1$): load acceleration $\ddot{\theta}_L = \frac{\tau_m}{N J_m + J_L / N}$ is maximized when the denominator $N J_m + J_L / N$ is minimized. Differentiating with respect to $N$ yields the inertia-matching ratio:

$$N_{\text{opt}} = \sqrt{\frac{J_L}{J_m}},$$

at which reflected load inertia $J_L/N^2$ equals rotor inertia $J_m$ ($\gamma_J = 1$). Large mismatches ($\gamma_J = J_L/(N^2 J_m) \gg 4$) reduce disturbance rejection and excite compliant drivetrain resonances.

## 3. Copper Heating ($I^2 R_a$) and Motor Constant $K_m$

Continuous actuator capability is governed by steady winding Joule dissipation $P_{\text{cu}} = I_{\text{rms}}^2 R_a$ and thermal resistance $R_{\text{th}}$ to ambient: $\Delta T = P_{\text{cu}} R_{\text{th}}$. To compare motors independently of wire gauge (number of turns), designers evaluate the motor constant $K_m = K_t / \sqrt{R_a}$, because $P_{\text{cu}} = (\tau_{\text{em}} / K_m)^2$. Meanwhile, fast slews must remain inside the supply voltage envelope $V_{\text{req}} = I R_a + K_e N \omega_L \le V_{\text{bus}}$.

## 4. Worked Example: Inertia Matching, Copper Heating, and Bus Voltage

Suppose a motor ($J_m = 2.00 \times 10^{-4}\text{ kg}\cdot\text{m}^2$, $K_t = K_e = 0.200\text{ N}\cdot\text{m/A}$, $R_a = 0.80\;\Omega$) drives a load $J_L = 0.180\text{ kg}\cdot\text{m}^2$ against steady torque $\tau_L = 18.0\text{ N}\cdot\text{m}$ at speed $\omega_L = 4.00\text{ rad/s}$ through a gearhead with $\eta = 0.90$:

1. **Inertia matching:** $N_{\text{opt}} = \sqrt{0.180 / (2.00 \times 10^{-4})} = \sqrt{900} = 30.0$. At $N = 30.0$, reflected inertia equals $0.180 / 900 = 2.00 \times 10^{-4}\text{ kg}\cdot\text{m}^2$, giving $J_{\text{eff}} = 4.00 \times 10^{-4}\text{ kg}\cdot\text{m}^2$.
2. **Current and copper loss:** $I = \frac{18.0}{30.0 \times 0.90 \times 0.200} = 3.333\text{ A}$, producing $P_{\text{cu}} = 3.333^2 \times 0.80 = 8.889\text{ W}$.
3. **Required bus voltage:** $V_{\text{req}} = 3.333(0.80) + 0.200(30.0 \times 4.00) = 2.667 + 24.00 = 26.67\text{ V}$.

## 5. Model Boundaries

Idealized DC models neglect iron eddy-current losses, magnetic core saturation at extreme peak currents, gear tooth backlash, and temperature-induced copper resistance drift ($\approx +0.39\%/\text{K}$). No thermal UL/IEC hardware qualification is implied.
