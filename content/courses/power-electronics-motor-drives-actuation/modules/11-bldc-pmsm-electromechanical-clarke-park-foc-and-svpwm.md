# Brushless DC / PMSM Electromechanical Modeling, Clarke–Park Field-Oriented Control & SVPWM Utilization

## Learning aims

Introductory robotics modules treat a brushless actuator as a scalar torque constant $K_t$ driving reflected rotor inertia $J$ through a gearhead. Inside a real high-performance robotic joint actuator—whether a direct-drive quadruped leg, a cobot harmonic-drive arm, or a precision gimbal—smooth zero-cogging torque, high copper efficiency, and wide constant-power speed range depend directly on **three-phase power-stage modulation and synchronous coordinate control**. Exciting two phases at a time with six-step trapezoidal **BLDC commutation** requires only inexpensive Hall sensors, yet produces pronounced sixth-harmonic commutation torque ripple and acoustic whine.

**Field-Oriented Control (FOC)** transforms a three-phase **Permanent-Magnet Synchronous Motor (PMSM)** so it behaves dynamically like a perfectly commutated, separately excited DC machine: the **Clarke** and **Park** coordinate transforms rotate three-phase sinusoidal stator currents $(i_a, i_b, i_c)$ onto a rotor-locked orthogonal $(d, q)$ frame where steady currents become **constant DC quantities** tracked with zero steady-state error by standard PI controllers! Meanwhile, **Space-Vector PWM (SVPWM)** extracts $+15.47\%$ higher fundamental phase voltage from the same DC bus than pure sinusoidal PWM, raising maximum speed without raising battery voltage. This lesson derives the amplitude-invariant Clarke–Park transforms, surface-mounted (SPMSM) and interior (IPMSM) electromagnetic torque including reluctance torque, SVPWM hexagon voltage bounds, no-load base speed, and high-speed negative-$i_d$ field weakening.

## Three-phase PMSM structure: SPMSM versus IPMSM and electrical angle

A balanced three-phase wye-connected PMSM carries stator phase windings spaced $120^\circ$ electrically around a rotor housing $p$ **pole pairs** ($2 p$ magnetic poles). Rotor **electrical angle** $\theta_e$ and electrical angular speed $\omega_e$ advance $p$ times faster than mechanical shaft angle $\theta_m$ and speed $\omega_m$:

$$
\theta_e = p\,\theta_m, \qquad \omega_e = p\,\omega_m.
$$

Accurate FOC requires measuring or estimating $\theta_e$ continuously (via a magnetic/optical encoder, resolver, or high-speed back-EMF/flux observer). Two rotor magnet geometries govern motor control strategy:
- **Surface-mounted PMSM (SPMSM):** Permanent magnets sit on the outer rotor cylinder; because magnet permeability matches air ($\mu_r \approx 1$), the magnetic air gap looks uniform at every rotor angle, giving equal direct- and quadrature-axis inductances ($L_d = L_q$). Maximum Torque Per Ampere (MTPA) occurs identically at **$i_d = 0$**!
- **Interior PMSM (IPMSM):** Magnets are embedded inside laminated iron rotor slots, creating strong magnetic **saliency** with $L_d < L_q$. Injecting **negative $i_d < 0$** generates helpful positive **reluctance torque** on top of permanent-magnet torque, boosting torque density AND enabling deep high-speed flux weakening!

## Derivation: Clarke–Park transforms, synchronous $dq$ voltage/torque laws, and SVPWM

### 1. Amplitude-invariant Clarke ($\text{abc} \to \alpha\beta$) and Park ($\alpha\beta \to dq$) transforms

In a balanced three-phase wye winding with no neutral wire ($i_a + i_b + i_c = 0$), only two currents are linearly independent! Projecting the three $120^\circ$-spaced phase vectors onto stationary orthogonal axes $(\alpha, \beta)$ with **amplitude-invariant** scaling (so a balanced sinusoid of peak amplitude $I_{\mathrm{pk}}$ maps to a rotating vector of radius $I_{\mathrm{pk}}$) gives the **Clarke transformation**:

$$
i_\alpha = i_a, \qquad i_\beta = \frac{i_a + 2 i_b}{\sqrt{3}}.
$$

Next, rotate stationary $(\alpha, \beta)$ forward by rotor electrical angle $\theta_e$ so the $d$-axis aligns strictly with the rotor permanent-magnet flux vector $\psi_f$ and the $q$-axis sits $90^\circ$ electrically ahead (the direction of maximum Lorentz force!):

$$
\begin{bmatrix} i_d \\ i_q \end{bmatrix} = \begin{bmatrix} \cos\theta_e & \sin\theta_e \\ -\sin\theta_e & \cos\theta_e \end{bmatrix} \begin{bmatrix} i_\alpha \\ i_\beta \end{bmatrix}.
$$

Why is this rotation revolutionary for control engineering? In stationary $\alpha\beta$ coordinates, steady-state motor currents oscillate sinusoidally at $\omega_e$, causing a standard PI controller to suffer finite amplitude and phase lag that worsens with speed. In the rotating $dq$ frame, those identical sinusoids freeze into **constant DC values $(I_d, I_q)$**, which simple Type-1 PI loops track with **zero steady-state error** across speed!

### 2. Synchronous $dq$ stator voltage equations and PMSM electromagnetic torque

Transforming the three-phase stator voltage equations $v_{abc} = R_s i_{abc} + d\lambda_{abc} / dt$ into the rotating $dq$ frame introduces speed-dependent cross-coupling terms ($\omega_e L_q i_q$, $\omega_e L_d i_d$) plus the permanent-magnet back-EMF $\omega_e \psi_f$ cleanly along the $q$-axis:

$$
v_d = R_s i_d + L_d \frac{di_d}{dt} - \omega_e L_q i_q, \qquad v_q = R_s i_q + L_q \frac{di_q}{dt} + \omega_e L_d i_d + \omega_e \psi_f.
$$

Computing electrical air-gap power $P_{\mathrm{em}} = \frac{3}{2}\omega_e (\psi_d i_q - \psi_q i_d)$ (where the prefactor $\frac{3}{2}$ enters from amplitude-invariant scaling, with $\psi_d = \psi_f + L_d i_d$ and $\psi_q = L_q i_q$) and dividing by mechanical speed $\omega_m = \omega_e / p$ yields the master **PMSM electromagnetic torque equation**:

$$
T_{\mathrm{em}} = \frac{3}{2}\,p\,\bigl[\psi_f\,i_q + (L_d - L_q)\,i_d\,i_q\bigr].
$$

Look closely at both brackets:
- For an **SPMSM** ($L_d = L_q$), the reluctance term vanishes identically, leaving purely linear torque $T_{\mathrm{em}} = \frac{3}{2} p\,\psi_f\,i_q = K_t\,i_q$!
- For an **IPMSM** ($L_d < L_q \implies L_d - L_q < 0$), commanding **negative $i_d < 0$** makes $(L_d - L_q) i_d i_q > 0$, adding positive reluctance torque without extra magnet material!

### 3. Space-Vector PWM (SVPWM) bus utilization and base-speed voltage ceiling

A three-phase two-level inverter fed by DC bus $V_{\mathrm{dc}}$ switches its three half-bridge legs among eight discrete states: six active voltage vectors of magnitude $\frac{2}{3} V_{\mathrm{dc}}$ spanning a regular hexagon $60^\circ$ apart, plus two zero vectors (`000` and `111`). Under pure **Sinusoidal PWM (SPWM)**, each leg duty stays bounded within $[0, 1]$, capping peak fundamental line-to-neutral phase voltage at $V_{\mathrm{ph,SPWM}} = V_{\mathrm{dc}} / 2$.

**Space-Vector PWM (SVPWM)** splits zero-vector dwell time symmetrically between `000` and `111` (mathematically equivalent to injecting a common-mode min-max zero-sequence offset $v_0 = -\frac{1}{2}(\max(v_a, v_b, v_c) + \min(v_a, v_b, v_c))$ into all three phase legs—an offset that **cancels identically** in balanced line-to-line voltages!). Expanding the usable locus to the full inscribed circle of the SVPWM voltage hexagon lifts maximum linear fundamental phase peak voltage by $2 / \sqrt{3} \approx 1.1547$ (**$+15.47\%$**):

$$
V_{\mathrm{ph,pk}} = \frac{V_{\mathrm{dc}}}{\sqrt{3}} \approx 0.57735\,V_{\mathrm{dc}}.
$$

Neglecting small resistive drops at no load ($i_d = i_q = 0$), back-EMF magnitude reaches $V_{\mathrm{ph,pk}}$ right at the motor's **no-load base mechanical speed** $\omega_{m,\max}$:

$$
\omega_e\,\psi_f = p\,\omega_{m,\max}\,\psi_f = \frac{V_{\mathrm{dc}}}{\sqrt{3}} \implies \omega_{m,\max} = \frac{V_{\mathrm{dc}}}{\sqrt{3}\,p\,\psi_f}.
$$

To spin faster than $\omega_{m,\max}$ without raising $V_{\mathrm{dc}}$, the controller engages **field weakening**: injecting negative $i_d < 0$ creates opposing stator flux $L_d i_d < 0$ that cancels part of $\psi_f$ so $\omega_e(\psi_f + L_d i_d)$ stays inside the $V_{\mathrm{dc}} / \sqrt{3}$ voltage circle—at the cost of extra stator RMS current $\sqrt{i_d^2 + i_q^2}$ and higher copper loss!

## Fully worked example

Evaluate five coupled PMSM Field-Oriented Control and SVPWM calculations for a synthetic $48.0\ \mathrm{V}$ robotic joint actuator:

1. **SPMSM electromagnetic torque ($p = 7$ pole pairs, $\psi_f = 0.0250\ \mathrm{V\cdot s}$, $i_d = 0$, $i_q = 12.0\ \mathrm{A}$):**
   $$
   T_{\mathrm{em}} = \frac{3}{2}(7)(0.0250)(12.0) = (0.2625)(12.0) = 3.150\ \mathrm{N\cdot m}.
   $$
   Commanding $i_q = 16.0\ \mathrm{A}$ raises linear torque proportionally to $T_{\mathrm{em}} = 4.200\ \mathrm{N\cdot m}$.

2. **Amplitude-invariant Clarke transform ($i_a = 10.0\ \mathrm{A}$, $i_b = -2.00\ \mathrm{A}$, $i_c = -8.00\ \mathrm{A}$):**
   Verify balance ($10.0 - 2.00 - 8.00 = 0$) and compute stationary orthogonal currents:
   $$
   i_\alpha = 10.0\ \mathrm{A}, \qquad i_\beta = \frac{10.0 + 2(-2.00)}{\sqrt{3}} = \frac{6.00}{1.73205} = 3.464\ \mathrm{A}.
   $$

3. **SVPWM linear phase voltage ceiling ($V_{\mathrm{dc}} = 48.0\ \mathrm{V}$):**
   $$
   V_{\mathrm{ph,pk}} = \frac{48.0}{\sqrt{3}} = 27.71\ \mathrm{V} \qquad (\text{versus } 24.00\ \mathrm{V\ for\ SPWM, } +15.47\%).
   $$

4. **No-load SVPWM base mechanical speed ($V_{\mathrm{dc}} = 48.0\ \mathrm{V}$, $p = 7$, $\psi_f = 0.0250\ \mathrm{V\cdot s}$):**
   Back-EMF constant is $p\,\psi_f = 7(0.0250) = 0.1750\ \mathrm{V\cdot s/rad}$, giving:
   $$
   \omega_{m,\max} = \frac{27.713}{0.1750} = 158.36\ \mathrm{rad/s}\ (\approx 1512\ \mathrm{RPM}).
   $$

5. **IPMSM combined magnet + reluctance torque ($p = 4$, $\psi_f = 0.0400\ \mathrm{V\cdot s}$, $L_d = 0.200\ \mathrm{mH}$, $L_q = 0.450\ \mathrm{mH}$, $i_d = -10.0\ \mathrm{A}$, $i_q = 20.0\ \mathrm{A}$):**
   $$
   T_{\mathrm{em}} = \frac{3}{2}(4)\bigl[(0.0400)(20.0) + (0.000200 - 0.000450)(-10.0)(20.0)\bigr] = 6.0\,(0.800 + 0.050) = 5.100\ \mathrm{N\cdot m}.
   $$

## Regimes and model breakdown

Four practical imperfections separate ideal FOC equations from bench motor performance:
- **Magnetic stator tooth saturation:** At high overload currents ($2\text{–}3\times$ rated $i_q$), stator iron laminations begin saturating, reducing both $\psi_f$ and $L_q$ and bending actual torque below linear $K_t i_q$ (as diagnosed directly in Lesson 13 row `F6`).
- **Inverter dead-time voltage distortion:** Inserting $200\text{–}500\ \mathrm{ns}$ dead time per leg introduces a current-polarity-dependent voltage error $\Delta V_{\mathrm{dt}} = \pm V_{\mathrm{dc}} t_{\mathrm{dead}} f_{\mathrm{sw}}$ that injects 5th and 7th current harmonics at low speeds unless dead-time compensation is active.
- **Encoder zero-offset error $\Delta\theta_e$:** Misaligning the rotor electrical angle sensor by $\Delta\theta_e$ leaks $q$-axis current into $d$-axis, cutting torque by $\cos(\Delta\theta_e)$ and potentially destabilizing high-speed field weakening.
- **Uncontrolled generation (UCG) fault at high field-weakening speed:** If an inverter trips all gates OFF while spinning deep inside field weakening ($\omega_e \psi_f > V_{\mathrm{dc}} / \sqrt{3}$), the motor's back-EMF rectifies straight through the MOSFET body diodes into the DC bus, surging bus voltage dangerously above $V_{\mathrm{dc}}$!

All PMSM, Clarke–Park FOC, and SVPWM models here are `synthetic-original` teaching constructions from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
