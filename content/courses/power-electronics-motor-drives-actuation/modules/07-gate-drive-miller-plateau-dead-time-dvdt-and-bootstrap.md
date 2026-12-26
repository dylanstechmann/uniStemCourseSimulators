# Gate-Drive Design: Miller Plateau, Dead-Time Shoot-Through Prevention, $dv/dt$ False Turn-On & Bootstrap Margins

## Learning aims

A low-$R_{DS(\text{on})}$, low-$Q_g$ SiC or GaN power switch can still overheat, ring violently, or blow up in cross-conduction shoot-through within milliseconds if its gate-drive circuit is designed carelessly. Driving a power MOSFET in a half-bridge inverter or synchronous buck leg is fundamentally a high-current pulse-power problem: the driver must inject and sink amperes of peak gate current within tens of nanoseconds through carefully tuned turn-on and turn-off resistances, maintain crisp voltage control across the **Miller plateau**, reject parasitic **$dv/dt$ false turn-on** when the opposite switch slews the switch node at $20\text{–}50\ \mathrm{V/ns}$, enforce non-overlapping **dead time** without excessive body-diode conduction losses, avoid **common-source inductance** slowdown via Kelvin source returns, and keep its floating high-side **bootstrap supply** well above under-voltage lockout (UVLO). This module derives the governing equations for every one of these gate-drive failure boundaries.

## Gate-charge trajectory and common-source inductance feedback

When a gate driver applies a step voltage $V_{\mathrm{drv}}$ through total gate loop resistance $R_{g,\mathrm{tot}} = R_{g,\mathrm{drv}} + R_{g,\mathrm{ext}} + R_{g,\mathrm{int}}$ to an inductive-load MOSFET, gate-to-source voltage $v_{GS}(t)$ does **not** follow a simple single-pole RC exponential. Instead, it traces four distinct physical stages captured by the datasheet **gate-charge curve**:
1. **Turn-on delay ($0 \to V_{th}$, charge $Q_{gs1}$):** Gate current charges input capacitance $C_{iss} = C_{gs} + C_{gd}$ while the switch stays OFF and drain current remains zero.
2. **Current rise ($V_{th} \to V_{\mathrm{plt}}$, charge $Q_{gs2}$):** Drain current ramps rapidly from $0$ to full load current $I_{\mathrm{load}}$ while drain voltage stays clamped at $V_{\mathrm{bus}}$ by the freewheeling diode.
3. **Miller plateau ($v_{GS} \approx V_{\mathrm{plt}}$, charge $Q_{gd}$):** Once full load current transfers into the MOSFET, the diode turns off and $v_{DS}$ slews swiftly downward from $V_{\mathrm{bus}}$ to $I_{\mathrm{load}} R_{DS(\text{on})}$. Because $C_{gd}$ bridges drain to gate, the falling drain draws nearly $100\%$ of the available gate current $I_g = (V_{\mathrm{drv}} - V_{\mathrm{plt}}) / R_{g,\mathrm{tot}}$ to discharge $Q_{gd}$, pinning $v_{GS}$ almost flat at plateau voltage $V_{\mathrm{plt}}$!
4. **Full overdrive ($V_{\mathrm{plt}} \to V_{\mathrm{drv}}$):** Once $v_{DS}$ bottoms out, $v_{GS}$ climbs cleanly to $V_{\mathrm{drv}}$ to minimize channel $R_{DS(\text{on})}$.

Now inspect what happens when the gate-driver ground return shares even $L_{cs} = 5\ \mathrm{nH}$ of source bondwire or PCB trace with the main high-current power path (**common-source inductance**). Applying KVL around the gate loop during turn-on current rise ($di_D / dt > 0$):

$$
v_{GS} = V_{\mathrm{drv}} - i_g R_{g,\mathrm{tot}} - L_{cs}\,\frac{di_D}{dt}.
$$

At $di_D / dt = 1.0\ \mathrm{A/ns}$ ($10^9\ \mathrm{A/s}$), a seemingly tiny $L_{cs} = 5\ \mathrm{nH}$ induces a **$5.0\ \mathrm{V}$ negative feedback drop** directly subtracting from the gate drive! That negative feedback drags out both current rise and current fall transitions, inflating overlap switching loss dramatically. Modern 4-pin TO-247-4, D2PAK-7, and surface-mount GaN packages solve this cleanly by providing a dedicated **Kelvin source pin** wired straight to the silicon source metallization, separating the gate-return current path completely from the main power source leg!

## Derivation: Miller timing, $dv/dt$ false turn-on, dead time, and bootstrap sizing

### 1. Miller-plateau duration $t_{\mathrm{Miller}}$

During the Miller plateau, gate current remains approximately constant at $I_g = (V_{\mathrm{drv}} - V_{\mathrm{plt}}) / R_{g,\mathrm{tot}}$ while delivering total gate-to-drain charge $Q_{gd}$. The voltage-transition duration $t_{\mathrm{Miller}}$ is therefore directly proportional to $R_{g,\mathrm{tot}}$ and $Q_{gd}$:

$$
I_g = \frac{V_{\mathrm{drv}} - V_{\mathrm{plt}}}{R_{g,\mathrm{tot}}}, \qquad t_{\mathrm{Miller}} = \frac{Q_{gd}}{I_g} = \frac{Q_{gd}\,R_{g,\mathrm{tot}}}{V_{\mathrm{drv}} - V_{\mathrm{plt}}}.
$$

Turn-off Miller duration follows symmetrically with $I_{g,\mathrm{off}} = (V_{\mathrm{plt}} - V_{EE}) / R_{g,\mathrm{off}}$. Notice why designers frequently place a fast Schottky diode in series with a lower turn-off resistor $R_{g,\mathrm{off}}$ in parallel with $R_{g,\mathrm{on}}$: a larger $R_{g,\mathrm{on}}$ tames turn-on switch-node $dv/dt$ and EMI ringing, while a much smaller $R_{g,\mathrm{off}}$ holds the off-state gate stiffly clamped against parasitic turn-on!

### 2. Parasitic $dv/dt$ false turn-on (Miller shoot-through)

Consider the held-off low-side MOSFET ($V_{GS,\mathrm{cmd}} = 0\ \mathrm{V}$) in a synchronous half-bridge at the instant the high-side MOSFET snaps ON, slamming the shared switch node upward at slew rate $dv/dt = dV_{DS}/dt > 0$. That rapid drain rise injects Miller displacement current $I_{gd} = C_{gd}(dv/dt)$ straight through $C_{gd}$ into the low-side gate node! Flowing back to source through $R_{g,\mathrm{off}}$ (in the resistance-dominated regime where $t_{\mathrm{rise}} \gg R_{g,\mathrm{off}}(C_{gs} + C_{gd})$), this current induces a parasitic gate voltage spike:

$$
I_{gd} = C_{gd}\,\frac{dv}{dt}, \qquad \Delta V_{gs,\mathrm{ind}} = R_{g,\mathrm{off}}\,C_{gd}\,\frac{dv}{dt}.
$$

(In the ultra-fast zero-time limit, the capacitive divider sets an upper ceiling $V_{gs,\mathrm{cap}} = V_{\mathrm{bus}} C_{gd} / (C_{gs} + C_{gd})$.) Whenever $\Delta V_{gs,\mathrm{ind}} \ge V_{th}(T_J)$—remember hot silicon $V_{th}$ drops at elevated temperature!—the low-side MOSFET spuriously turns back ON right while the high-side MOSFET is ON, creating a violent rail-to-rail **shoot-through short circuit** across $V_{\mathrm{bus}}$! Three standard defenses eliminate false turn-on: (a) minimizing $R_{g,\mathrm{off}}$ (and choosing devices with high $C_{gs} / C_{gd}$ ratio), (b) engaging an **Active Miller Clamp** transistor inside the gate driver that shorts the gate directly to source once $v_{GS} < 2\ \mathrm{V}$, and (c) applying a **negative turn-off gate bias** ($V_{EE} = -3\text{ to }-5\ \mathrm{V}$ in SiC/IGBT drives) to widen headroom below $V_{th}$.

### 3. Safe non-overlap dead time and reverse-conduction loss

Even with zero $dv/dt$ false turn-on, finite driver propagation delays and switch turn-off fall times mean complementary PWM commands must insert a **dead time** $t_{\mathrm{dead}}$ during which both gates are commanded OFF. To prevent overlap shoot-through across worst-case hot turn-off delay $t_{d,\mathrm{off}}$ and current fall time $t_f$ versus minimum complementary turn-on delay $t_{d,\mathrm{on}}$ plus timing skew margin $t_{\mathrm{margin}}$:

$$
t_{d,\min} = t_{d,\mathrm{off}} + t_f - t_{d,\mathrm{on}} + t_{\mathrm{margin}}.
$$

On the other hand, making dead time overly generous penalizes efficiency! During BOTH dead-time intervals each switching period ($2\,t_{\mathrm{dead}}$ per cycle), inductive load current $I_{\mathrm{load}}$ freewheels through the low-side body diode (or GaN reverse-conducting channel) at high forward drop $V_f$, dissipating dead-time conduction loss:

$$
P_{\mathrm{dt}} = 2\,V_f\,I_{\mathrm{load}}\,t_{\mathrm{dead}}\,f_{\mathrm{sw}}.
$$

### 4. Floating high-side bootstrap capacitor droop

Because the high-side MOSFET's source rides up and down with the switch node between $0$ and $V_{\mathrm{bus}}$, its gate driver requires a floating bias supply referenced to the switch node. The lowest-cost solution—a **diode-capacitor bootstrap circuit**—charges bootstrap capacitor $C_{\mathrm{boot}}$ up to $V_{CC} - V_{D,\mathrm{boot}}$ whenever the low-side switch pulls the switch node to ground. During the subsequent high-side on-time pulse $t_{\mathrm{on}}$, $C_{\mathrm{boot}}$ must supply MOSFET gate charge $Q_g$ plus floating level-shifter quiescent current $I_{q,\mathrm{bs}}$, drooping in voltage by:

$$
\Delta V_{\mathrm{boot}} = \frac{Q_g + I_{q,\mathrm{bs}}\,t_{\mathrm{on}}}{C_{\mathrm{boot}}}.
$$

Because $C_{\mathrm{boot}}$ can recharge **only** when the switch node pulls low, a standard bootstrap driver **cannot sustain $100\%$ continuous DC high-side duty cycle**—quiescent leakage eventually drains $C_{\mathrm{boot}}$ below the driver's high-side UVLO threshold! Applications needing true $100\%$ duty require a charge pump or isolated DC–DC bias supply.

## Fully worked example

Size and verify all five gate-drive parameters for a synthetic $48\text{–}400\ \mathrm{V}$ half-bridge driver:

1. **Miller-plateau duration ($Q_{gd} = 40.0\ \mathrm{nC}$, $V_{\mathrm{drv}} = 12.0\ \mathrm{V}$, $V_{\mathrm{plt}} = 4.00\ \mathrm{V}$, $R_{g,\mathrm{tot}} = 10.0\ \Omega$):**
   $$
   I_g = \frac{12.0 - 4.00}{10.0} = 0.800\ \mathrm{A}, \qquad t_{\mathrm{Miller}} = \frac{40.0 \times 10^{-9}}{0.800} = 0.0500\ \mu\mathrm{s}\ (50.0\ \mathrm{ns}).
   $$
   Doubling $R_{g,\mathrm{tot}}$ to $20.0\ \Omega$ halves $I_g$ to $0.400\ \mathrm{A}$ and doubles $t_{\mathrm{Miller}}$ cleanly to $0.1000\ \mu\mathrm{s}$.

2. **Parasitic $dv/dt$ false turn-on spike ($C_{gd} = 50.0\ \mathrm{pF}$, $dv/dt = 20.0\ \mathrm{V/ns} = 2.00 \times 10^{10}\ \mathrm{V/s}$, $R_{g,\mathrm{off}} = 2.50\ \Omega$):**
   $$
   I_{gd} = (50.0 \times 10^{-12})(2.00 \times 10^{10}) = 1.00\ \mathrm{A} \implies \Delta V_{gs,\mathrm{ind}} = (2.50)(1.00) = 2.50\ \mathrm{V}.
   $$
   For a logic-level or hot Si MOSFET with $V_{th} = 2.0\ \mathrm{V}$, this $2.50\ \mathrm{V}$ spike triggers false turn-on shoot-through—requiring an Active Miller Clamp, smaller $R_{g,\mathrm{off}}$, or negative $V_{EE}$!

3. **Dead-time body-diode conduction loss ($V_f = 1.20\ \mathrm{V}$, $I_{\mathrm{load}} = 15.0\ \mathrm{A}$, $t_{\mathrm{dead}} = 0.250\ \mu\mathrm{s}$, $f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$):**
   $$
   P_{\mathrm{dt}} = 2(1.20)(15.0)(0.250 \times 10^{-6})(100{,}000) = 0.900\ \mathrm{W}.
   $$

4. **Minimum safe dead-time margin ($t_{d,\mathrm{off}} = 0.080\ \mu\mathrm{s}$, $t_f = 0.060\ \mu\mathrm{s}$, $t_{d,\mathrm{on}} = 0.020\ \mu\mathrm{s}$, $t_{\mathrm{margin}} = 0.080\ \mu\mathrm{s}$):**
   $$
   t_{d,\min} = 0.080 + 0.060 - 0.020 + 0.080 = 0.200\ \mu\mathrm{s}\ (200\ \mathrm{ns}).
   $$

5. **Bootstrap capacitor droop ($Q_g = 80.0\ \mathrm{nC}$, $I_{q,\mathrm{bs}} = 0.500\ \mathrm{mA}$, $t_{\mathrm{on}} = 40.0\ \mu\mathrm{s}$, $C_{\mathrm{boot}} = 1.00\ \mu\mathrm{F}$):**
   Quiescent charge over $40.0\ \mu\mathrm{s}$ is $(0.500 \times 10^{-3})(40.0 \times 10^{-6}) = 20.0\ \mathrm{nC}$, giving total charge $\Delta Q = 100.0\ \mathrm{nC}$ and droop:
   $$
   \Delta V_{\mathrm{boot}} = \frac{100.0 \times 10^{-9}}{1.00 \times 10^{-6}} = 0.100\ \mathrm{V} = 100.0\ \mathrm{mV}.
   $$

## Regimes and model breakdown

Three hardware pitfalls often invalidate simplified gate-drive spreadsheets:
- **Gate-loop RLC ringing:** Gate trace inductance $L_g$ resonates with $C_{iss}$ at $f_g = 1 / (2\pi \sqrt{L_g C_{iss}})$; choosing $R_{g,\mathrm{tot}} < 2\sqrt{L_g / C_{iss}}$ under-damps the gate waveform and risks exceeding GaN's $6\text{–}7\ \mathrm{V}$ gate-oxide breakdown ceiling!
- **Negative switch-node undershoot on bootstrap drivers:** Fast inductive turn-off with PCB power-loop inductance drives the switch node below ground by $-5\text{ to }-15\ \mathrm{V}$ for nanoseconds, potentially latching up non-rugged half-bridge driver ICs or overcharging $C_{\mathrm{boot}}$ above $V_{CC}$ unless a small bootstrap series resistor ($2\text{–}5\ \Omega$) and tight power layout are used.
- **MLCC DC-bias capacitance derating:** Choosing a tiny 0402 X5R $1.0\ \mu\mathrm{F}$ bootstrap capacitor at $12\ \mathrm{V}$ DC bias can lose $50\%\text{–}70\%$ of its nominal capacitance, doubling or tripling real $\Delta V_{\mathrm{boot}}$ unless a higher-voltage X7R package is selected.

All gate-drive timing, $dv/dt$, dead-time, and bootstrap calculations here are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, providing NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
