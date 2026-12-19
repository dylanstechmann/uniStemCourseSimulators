# Coupled Kinematic, Dynamic, Actuator-Thermal, and Control-Bandwidth Trade-Offs

**Course:** Robotics and Mechatronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no physical robot safety certification or regulatory claims.

## 1. Why Mechatronic Subsystems Cannot Be Sized in Isolation

In early robot design, treating kinematics, link dynamics, electric drives, and feedback bandwidth as decoupled checklists frequently produces infeasible hardware. Lengthening a manipulator arm to expand workspace reach simultaneously increases static gravity lever arms linearly and link rotational inertia quadratically ($\propto m L^2$), demanding higher actuator torque and stiffer structural cross-sections. Conversely, selecting an aggressive cycle time $T$ halves slew duration while quadrupling inertial acceleration torque ($\propto T^{-2}$) and doubling peak back-EMF speed.

## 2. The Gear-Ratio $N$ Coupling Window

Consider a single geared servo axis with rotor inertia $J_m$, load inertia $J_L$, static gravity torque $\tau_{\text{grav}}$, gear efficiency $\eta$, motor constant $K_t = K_e$, and resistance $R_a$, executing peak acceleration $\ddot{\theta}_L$ and peak speed $\dot{\theta}_L$. Four coupled quantities depend directly on gear ratio $N$:

1. **Inertia mismatch ratio:** $\gamma_J(N) = \frac{J_L}{N^2 J_m}$, which must stay bounded (commonly $\gamma_J \le 4.00$) to avoid torsional resonance and disturbance sensitivity.
2. **Peak motor shaft torque:** $\tau_m(N) = J_m N \ddot{\theta}_L + \frac{\tau_{\text{grav}} + J_L \ddot{\theta}_L}{N \eta}$. At low $N$, reflected load torque dominates; at very high $N$, accelerating the motor rotor itself ($J_m N \ddot{\theta}_L$) grows linearly with $N$.
3. **Winding Joule copper loss:** $P_{\text{cu}}(N) = \left(\frac{\tau_{\text{rms}}}{N \eta K_t}\right)^2 R_a$, dropping rapidly as $1/N^2$ when $N$ increases.
4. **Required bus voltage:** $V_{\text{req}}(N) = \frac{\tau_m(N)}{K_t} R_a + K_e N \dot{\theta}_L$, whose back-EMF term grows linearly with $N$.

Because $P_{\text{cu}}$ favors larger $N$ while back-EMF voltage $K_e N \dot{\theta}_L$ and rotor inertia favor smaller $N$, feasible designs occupy a finite intermediate $N$-window rather than a monotonic optimum.

## 3. Kinematic Reach vs. Manipulability Bottlenecks

Even when a motor-gearhead clears thermal and voltage ceilings in mid-workspace, pushing a 2R linkage toward full extension ($q_2 \to 0$) collapses manipulability $|\det J| = L_1 L_2 |\sin q_2| \to 0$, forcing $\dot{q} = J^{-1}\dot{x}$ to spike for radial Cartesian tracking and saturating terminal bus voltage via $K_e N \dot{q}$.

## 4. Worked Example: Gear Ratio $N = 25$ vs. $N = 50$ Trade-Off

Evaluate a geared axis ($J_m = 1.50 \times 10^{-4}\text{ kg}\cdot\text{m}^2$, $J_L = 0.250\text{ kg}\cdot\text{m}^2$, $\eta = 0.90$, $\tau_{\text{grav}} = 30.0\text{ N}\cdot\text{m}$, $\ddot{\theta}_L = 10.0\text{ rad/s}^2$, $\dot{\theta}_L = 4.00\text{ rad/s}$, $K_t = 0.220\text{ N}\cdot\text{m/A}$, $R_a = 0.65\;\Omega$):

1. **At $N = 25.0$:** $\gamma_J = \frac{0.250}{625 \times 1.50 \times 10^{-4}} = 2.667$, $\tau_m = 0.0375 + \frac{32.5}{22.5} = 1.4819\text{ N}\cdot\text{m}$, peak copper loss is $P_{\text{cu,peak}} = (1.4819/0.220)^2(0.65) = 29.50\text{ W}$, and required bus voltage is $V_{\text{req}} = (1.4819/0.220)(0.65) + 0.220(25)(4.00) = 26.38\text{ V}$.
2. **At $N = 50.0$:** Rotor torque doubles to $0.0750\text{ N}\cdot\text{m}$ while reflected torque halves, giving $\tau_m = 0.7972\text{ N}\cdot\text{m}$ and cutting peak copper heating nearly $3.5\times$ to $8.53\text{ W}$, yet back-EMF doubles to $44.00\text{ V}$, pushing $V_{\text{req}} = 2.36 + 44.00 = 46.36\text{ V}$ past a $45\text{ V}$ supply limit.

## 5. Model Boundaries

Algebraic trade-off windows neglect PWM inverter dead-time losses, thermal transient capacitance of stator windings, and gearbox backlash. Satisfying coupled algebraic margins never certifies physical safety under ISO 10218 or ISO/TS 15066.
