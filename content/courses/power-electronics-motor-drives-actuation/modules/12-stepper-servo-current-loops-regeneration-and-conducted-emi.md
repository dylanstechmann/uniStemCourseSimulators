# Stepper & Servo Drive Current Loops, Bus-Voltage Regeneration Clamping, Common-Mode EMI & Conducted Filtering

## Learning aims

Executing Clarke–Park FOC or microstepping motion profiles cleanly on hardware requires closing fast, noise-immune inner current loops, surviving violent mechanical braking energy reversals without blowing the DC-link capacitors or MOSFETs, and preventing steep $10\text{–}30\ \mathrm{V/ns}$ inverter switch-node edges from flooding power lines and sensor encoders with conducted electromagnetic interference (EMI). Even a superbly tuned torque controller fails immediately on a real robotic arm if rapid downward deceleration pumps a $48\ \mathrm{V}$ DC link past its $60\ \mathrm{V}$ MOSFET breakdown rating, or if $1.8\ \mathrm{A}$ common-mode displacement current spikes crash the adjacent SPI encoder bus!

This module completes the core technical curriculum by uniting four essential drive-engineering subsystems: pole-zero-cancelled **PI inner current-loop tuning** for servo and PMSM actuators (alongside PWM chopper microstepping for hybrid stepper motors), **regenerative braking bus-voltage rise** and dynamic **braking-chopper resistor sizing**, **common-mode displacement current** $C_{\mathrm{cm}} (dv/dt)$, and **differential-mode versus common-mode conducted EMI filtering**—including the critical earth-leakage safety ceiling on line-to-chassis Y-capacitors.

## Stepper chopper microstepping versus servo PI current regulation

Why do modern $3\text{D}$-printer and laboratory-automation **hybrid stepper drives** power a $3\ \mathrm{V}$ rated stepper coil from a $24\text{–}48\ \mathrm{V}$ bus? Because stepper windings possess relatively large phase inductance $L_s$ ($2\text{–}10\ \mathrm{mH}$), so at high step rates the inductive reactance $\omega_e L_s$ and back-EMF starve phase current unless high bus headroom drives fast $di/dt = (V_{\mathrm{dc}} - e) / L_s$. A **microstepping PWM chopper** regulates the two quadrature phase currents to sinusoidal setpoints $I_A = I_{\mathrm{pk}} \cos\theta_e$ and $I_B = I_{\mathrm{pk}} \sin\theta_e$ using fast mixed-decay (fast + slow decay) switching, subdividing full $1.8^\circ$ steps into $16\text{–}256$ smooth microsteps while damping mid-band mechanical resonance.

In a **PMSM or brushed DC servo drive**, inner current control runs directly on $d$- and $q$-axis voltages using decoupled PI regulators (cancelling back-EMF $\omega_e \psi_f$ and cross-coupling $\pm \omega_e L i$ via feed-forward so each axis reduces cleanly to a simple first-order $R_s$–$L_s$ plant $G_i(s) = 1 / (L_s s + R_s)$!).

## Derivation: PI current-loop bandwidth, regenerative bus clamping, and conducted EMI

### 1. Pole-zero-cancelled PI current-loop tuning

Consider the decoupled servo/PMSM stator electrical plant $G_i(s) = 1 / (L_s s + R_s)$ controlled by a series/parallel PI controller $C_i(s) = K_p + K_i / s = K_p (s + K_i / K_p) / s$. Setting the controller's zero ratio identically equal to the stator electrical pole cancels the slow $L_s / R_s$ time constant completely:

$$
\frac{K_i}{K_p} = \frac{R_s}{L_s} \implies L_{\mathrm{ol}}(s) = C_i(s)\,G_i(s) = \frac{K_p}{L_s s}.
$$

The resulting closed-loop current transfer function $T_i(s) = L_{\mathrm{ol}}(s) / (1 + L_{\mathrm{ol}}(s)) = \omega_{\mathrm{bw}} / (s + \omega_{\mathrm{bw}})$ is a clean, overshoot-free first-order low-pass response with bandwidth $\omega_{\mathrm{bw}} = 2\pi f_{\mathrm{bw}} = K_p / L_s$! Solving directly for proportional and integral gains gives the workhorse drive-tuning law:

$$
K_p = 2\pi f_{\mathrm{bw}}\,L_s, \qquad K_i = 2\pi f_{\mathrm{bw}}\,R_s.
$$

Notice the units of $K_p$: $\mathrm{rad/s} \times \mathrm{H} = \Omega = \mathrm{V/A}$! Because digital PWM sampling and computation introduce roughly $1.5\,T_s$ transport lag, practical current-loop bandwidth $f_{\mathrm{bw}}$ is capped near $f_{\mathrm{sw}} / 15$ to $f_{\mathrm{sw}} / 10$ to preserve $> 45^\circ\text{–}60^\circ$ phase margin.

### 2. Regenerative braking bus surge and dynamic braking chopper

When a robotic arm or flywheel of inertia $J$ decelerates rapidly from $\omega_1$ to $\omega_2$, its mechanical kinetic energy $\Delta E_{\mathrm{mech}} = \frac{1}{2} J (\omega_1^2 - \omega_2^2)$ flows backward through the motor (acting as a generator) and inverter into the DC bus! Unlike a battery pack capable of absorbing recharge current, an ordinary benchtop AC–DC power supply contains output rectifier diodes that **block reverse current**. Without a braking path, the net regenerated energy $E_{\mathrm{reg}}$ (mechanical energy minus stator/inverter losses) dumps straight into the DC-link bulk capacitor $C_{\mathrm{bus}}$, pumping bus voltage from nominal $V_0$ up to $V_{\mathrm{final}}$ by conservation of capacitive energy:

$$
\frac{1}{2}\,C_{\mathrm{bus}}\left(V_{\mathrm{final}}^2 - V_0^2\right) = E_{\mathrm{reg}} \implies V_{\mathrm{final}} = \sqrt{V_0^2 + \frac{2 E_{\mathrm{reg}}}{C_{\mathrm{bus}}}}.
$$

To prevent overvoltage avalanche destruction of the DC-link electrolytic capacitors and inverter MOSFETs, industrial and robotics drives install a **dynamic braking chopper**: a dedicated shunt MOSFET switches a power dump resistor $R_{\mathrm{brk}}$ across the bus whenever $V_{\mathrm{bus}}$ crosses clamp threshold $V_{\mathrm{clamp}}$ (say $56.0\ \mathrm{V}$ on a $48\ \mathrm{V}$ bus), dissipating instantaneous peak braking power:

$$
P_{\mathrm{brk}} = \frac{V_{\mathrm{clamp}}^2}{R_{\mathrm{brk}}}.
$$

Sizing $R_{\mathrm{brk}}$ requires both verifying peak current $V_{\mathrm{clamp}} / R_{\mathrm{brk}}$ stays inside the chopper MOSFET's SOA AND verifying the resistor's pulse-energy and average-wattage ratings survive repetitive braking cycles!

### 3. Conducted EMI: differential-mode vs. common-mode noise and LC filtering

High-speed inverter switching generates conducted electrical noise (measured across $150\ \mathrm{kHz}\text{–}30\ \mathrm{MHz}$ on a standard $50\ \Omega$ Line Impedance Stabilization Network, LISN) that decomposes into two orthogonal propagation modes:
- **Differential-mode (DM) noise:** Pulses of discontinuous converter input current flowing out on the positive rail and returning on the negative rail—suppressed by low-ESR line-to-line **X-capacitors** and series differential inductance (such as leakage inductance of a CM choke or a dedicated powdered-iron DM choke).
- **Common-mode (CM) noise:** High-frequency current flowing in the **same direction** on both positive and negative supply lines and returning via protective earth / metallic chassis! What drives CM current? Every rapidly switching inverter phase node ($dv/dt = 10\text{–}30\ \mathrm{V/ns}$) couples electrostatically through MOSFET heatsink insulating pads, motor winding-to-frame capacitance, and shielded motor cables ($C_{\mathrm{cm}}$) straight into chassis ground, injecting peak common-mode displacement current:
  $$
  I_{\mathrm{cm}} = C_{\mathrm{cm}}\,\frac{dv}{dt}.
  $$

Suppression deploys a **bifilar common-mode choke** ($L_{\mathrm{cm}}$) paired with line-to-chassis **Y-capacitors** ($C_y = 2 C_{y1}$ across both rails to chassis). Because equal-and-opposite DC/differential load currents wind in opposing directions through the high-permeability CM choke core, their differential ampere-turns **cancel identically** ($N I - N I = 0$), allowing a tiny high-$\mu_r$ nanocrystalline or MnZn-ferrite toroid to present millihenries of CM inductance without saturating under $30\ \mathrm{A}$ load currents! Pairing $L_{\mathrm{cm}}$ with total Y-capacitance $C_y$ establishes a second-order $-40\ \mathrm{dB/dec}$ common-mode low-pass filter above corner frequency:

$$
f_{c,\mathrm{cm}} = \frac{1}{2\pi\sqrt{L_{\mathrm{cm}}\,C_y}}.
$$

Critically, you **cannot** make $C_y$ arbitrarily large in AC-mains-powered drives! Line-to-chassis Y-capacitors conduct continuous $50/60\ \mathrm{Hz}$ capacitive earth-leakage current $I_{\mathrm{leak}} = 2\pi f_{\mathrm{line}} V_{\mathrm{ac}} C_{y1}$; if protective earth ever opens, excessive $C_y$ delivers hazardous touch shock current to an operator, so electrical safety standards strictly cap $C_{y1}$ (typically $2.2\text{–}4.7\ \mathrm{nF}$ per line).

## Fully worked example

Execute five quantitative drive-loop, regeneration, and conducted-EMI calculations matching Module 12:

1. **Pole-zero-cancelled PI current-loop proportional gain ($L_s = 0.250\ \mathrm{mH}$, target $f_{\mathrm{bw}} = 1.50\ \mathrm{kHz}$):**
   $$
   K_p = 2\pi(1500)(0.250 \times 10^{-3}) = 2.356\ \Omega\ (\mathrm{V/A}).
   $$
   (For a larger actuator with $L_s = 0.400\ \mathrm{mH}$ tuned to $f_{\mathrm{bw}} = 2.00\ \mathrm{kHz}$, $K_p = 2\pi(2000)(0.400 \times 10^{-3}) = 5.027\ \Omega$.)

2. **Un-clamped regenerative braking bus-voltage surge ($V_0 = 48.0\ \mathrm{V}$, $C_{\mathrm{bus}} = 2000\ \mu\mathrm{F}$, $E_{\mathrm{reg}} = 1.80\ \mathrm{J}$):**
   $$
   V_{\mathrm{final}} = \sqrt{48.0^2 + \frac{2(1.80)}{2000 \times 10^{-6}}} = \sqrt{2304 + 1800} = \sqrt{4104} = 64.06\ \mathrm{V},
   $$
   exceeding a standard $60\ \mathrm{V}$ MOSFET rating in a single braking event unless a clamp chopper intervenes!

3. **Dynamic braking-chopper peak resistor power ($V_{\mathrm{clamp}} = 56.0\ \mathrm{V}$, $R_{\mathrm{brk}} = 4.00\ \Omega$):**
   $$
   P_{\mathrm{brk}} = \frac{56.0^2}{4.00} = \frac{3136}{4.00} = 784.0\ \mathrm{W}.
   $$

4. **Peak common-mode heatsink displacement current ($C_{\mathrm{cm}} = 120.0\ \mathrm{pF}$, $dv/dt = 15.0\ \mathrm{V/ns} = 1.50 \times 10^{10}\ \mathrm{V/s}$):**
   $$
   I_{\mathrm{cm}} = (120.0 \times 10^{-12})(1.50 \times 10^{10}) = 1.80\ \mathrm{A}.
   $$

5. **Common-mode conducted EMI LC filter corner frequency ($L_{\mathrm{cm}} = 2.50\ \mathrm{mH}$, total $C_y = 10.0\ \mathrm{nF}$):**
   $$
   f_{c,\mathrm{cm}} = \frac{1}{2\pi\sqrt{(2.50 \times 10^{-3})(10.0 \times 10^{-9})}} = \frac{1}{2\pi(5.00 \times 10^{-6})} = 31.83\ \mathrm{kHz}.
   $$

## Regimes and model breakdown

Three hardware realities constrain real motor-drive EMI and current loops:
- **CM choke parasitic interwinding capacitance and self-resonance:** Above $5\text{–}15\ \mathrm{MHz}$, turn-to-turn capacitance across a multi-layer common-mode choke shorts out $L_{\mathrm{cm}}$, collapsing attenuation unless single-layer winding geometry and split bobbins are used.
- **High-frequency bearing currents and motor-cable reflection:** Long unshielded or unmatched motor cables fed by steep SiC/GaN $dv/dt$ pulses suffer transmission-line voltage doubling at the motor terminals (stressing winding insulation) and capacitive shaft voltages that pit motor bearings unless $dv/dt$ output filters or sinusoidal chokes are added.
- **Current-sense amplifier common-mode rejection (CMRR) under PWM:** Inline phase-current shunts ride directly on full $48\ \mathrm{V}$ switch-node PWM swings; finite amplifier CMRR injects switching transients into ADC samples unless sampling is synchronized strictly to the midpoint of the zero-vector PWM interval (`000` or `111`).

All servo current-loop, regeneration, and EMI filter models here are `synthetic-original` teaching constructions from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, NO CISPR/FCC EMC certification, and no academic credit.
