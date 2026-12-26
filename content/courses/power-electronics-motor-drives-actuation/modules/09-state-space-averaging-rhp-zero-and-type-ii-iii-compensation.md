# State-Space Averaging, Small-Signal Converter Transfer Functions, Boost/Flyback RHP Zero & Type-II/III Compensation

## Learning aims

Open-loop switched-mode converters drift whenever input bus voltage sags, load current steps abruptly, or temperature shifts diode and MOSFET drops. Closing a high-bandwidth negative feedback loop regulates output voltage tightly across line and load transients—yet a switched-mode converter is inherently a **time-varying, nonlinear, discrete-switching system** whose topology toggles back and forth $100{,}000$ times per second! How can classical linear Bode plots, phase margins, and lead-lag compensators apply to a circuit whose switches jump discontinuously every microsecond?

Middlebrook and Ćuk answered that question with **state-space averaging**: by averaging state derivatives over one switching period $T_s$ and linearizing small perturbations around a quiescent DC operating point, a switched converter transforms cleanly into an exact low-frequency linear time-invariant (LTI) transfer function $G_{vd}(s) = \hat{v}_{\mathrm{out}}(s) / \hat{d}(s)$ valid well below the Nyquist switching limit ($f \ll f_{\mathrm{sw}} / 2$). This module derives averaged small-signal control-to-output transfer functions for CCM buck and boost stages, exposes why boost and flyback converters harbor a notorious **right-half-plane (RHP) zero** that imposes an unbreakable closed-loop bandwidth wall, and contrasts **Type-II** versus **Type-III** op-amp compensation networks for stabilizing low-ESR ceramic-capacitor power stages.

## State-space averaging methodology and validity ceiling

Consider a two-interval CCM converter switching between sub-interval 1 (duration $d T_s$, linear state matrices $\mathbf{A}_1, \mathbf{B}_1$) and sub-interval 2 (duration $(1 - d) T_s$, matrices $\mathbf{A}_2, \mathbf{B}_2$) with state vector $\mathbf{x} = [i_L,\; v_C]^\top$ and input $u = v_{\mathrm{in}}$. Whenever the natural filter corner frequencies $f_0$ sit well below the switching frequency ($f_0 \ll f_{\mathrm{sw}}$), state trajectories within one period are nearly linear ramps, and the cycle-averaged state vector $\langle \mathbf{x} \rangle_{T_s}$ obeys the smooth nonlinear averaged differential equation:

$$
\frac{d\langle \mathbf{x} \rangle}{dt} = \bigl[d\,\mathbf{A}_1 + (1 - d)\,\mathbf{A}_2\bigr]\langle \mathbf{x} \rangle + \bigl[d\,\mathbf{B}_1 + (1 - d)\,\mathbf{B}_2\bigr]\langle u \rangle.
$$

Decompose every averaged variable into its steady-state DC operating point plus a small AC perturbation: $d(t) = D + \hat{d}(t)$, $\langle \mathbf{x} \rangle = \mathbf{X} + \hat{\mathbf{x}}(t)$, and $\langle u \rangle = V_{\mathrm{in}} + \hat{v}_{\mathrm{in}}(t)$. Setting steady-state derivatives to zero recovers our Lesson 1 volt-second and charge-balance equations ($\mathbf{A}\mathbf{X} + \mathbf{B} V_{\mathrm{in}} = \mathbf{0}$, where $\mathbf{A} = D\mathbf{A}_1 + (1 - D)\mathbf{A}_2$), while dropping second-order perturbation products ($\hat{d}\,\hat{\mathbf{x}} \approx 0$) yields the exact linearized small-signal state-space model:

$$
\frac{d\hat{\mathbf{x}}}{dt} = \mathbf{A}\hat{\mathbf{x}} + \mathbf{B}\hat{v}_{\mathrm{in}} + \bigl[(\mathbf{A}_1 - \mathbf{A}_2)\mathbf{X} + (\mathbf{B}_1 - \mathbf{B}_2) V_{\mathrm{in}}\bigr]\hat{d}.
$$

Remember the fundamental sampling limit of this model: PWM modulation updates once per switching period $T_s$, creating phase lag and sideband aliasing as modulation frequency approaches $f_{\mathrm{sw}} / 2$. Consequently, averaged transfer functions stay reliable only at frequencies $f \ll f_{\mathrm{sw}} / 2$, and practical voltage-mode closed-loop crossover frequencies $f_c$ are capped near $f_{\mathrm{sw}} / 10$ to $f_{\mathrm{sw}} / 8$.

## Derivation: CCM buck/boost transfer functions, RHP zero, and Type-II/III compensation

### 1. CCM buck control-to-output transfer function (LC double pole + ESR zero)

For a CCM buck converter with inductor $L$, output capacitor $C$, capacitor equivalent series resistance $R_{\mathrm{esr}}$, and resistive load $R_{\mathrm{load}} \gg R_{\mathrm{esr}}$, state-space averaging produces a classic minimum-phase second-order transfer function with one left-half-plane (LHP) ESR zero:

$$
G_{vd,\mathrm{buck}}(s) = \frac{\hat{v}_{\mathrm{out}}(s)}{\hat{d}(s)} = V_{\mathrm{in}}\,\frac{1 + s / \omega_{\mathrm{esr}}}{1 + \dfrac{s}{Q_0 \omega_0} + \dfrac{s^2}{\omega_0^2}},
$$

with undamped LC double-pole corner frequency $f_0$, damping quality factor $Q_0$, and LHP ESR zero frequency $f_{\mathrm{esr}}$:

$$
f_0 = \frac{\omega_0}{2\pi} = \frac{1}{2\pi\sqrt{L C}}, \qquad f_{\mathrm{esr}} = \frac{\omega_{\mathrm{esr}}}{2\pi} = \frac{1}{2\pi R_{\mathrm{esr}} C}, \qquad Q_0 \approx R_{\mathrm{load}}\sqrt{\frac{C}{L}}.
$$

Inspect the Bode phase of $G_{vd,\mathrm{buck}}(j\omega)$: at $f_0$, the underdamped LC double pole drops phase steeply from $0^\circ$ down toward **$-180^\circ$** while rolling gain down at $-40\ \mathrm{dB/dec}$! If an electrolytic capacitor has substantial $R_{\mathrm{esr}}$, its LHP zero $f_{\mathrm{esr}}$ sits near crossover and supplies $+90^\circ$ of free phase lift (reducing slope to $-20\ \mathrm{dB/dec}$). Conversely, modern low-ESR ceramic capacitors push $f_{\mathrm{esr}}$ far out into the hundreds of kilohertz, leaving the full $-180^\circ$ LC phase cliff right across the desired crossover band!

### 2. CCM boost / flyback control-to-output transfer function and RHP zero

Now apply state-space averaging to a CCM boost converter ($V_{\mathrm{out}} = V_{\mathrm{in}} / (1 - D)$, $I_L = V_{\mathrm{out}} / ((1 - D) R_{\mathrm{load}})$, neglecting $R_{\mathrm{esr}}$ for clarity). Because duty ratio $d(t)$ multiplies BOTH the inductor voltage AND the diode current feeding the output capacitor ($(1 - d) i_L$), the linearized transfer function acquires a **right-half-plane (RHP) zero** at $\omega_{\mathrm{rhp}}$ alongside a duty-dependent effective LC double pole $\omega_{0,\mathrm{boost}} = (1 - D) / \sqrt{L C}$:

$$
G_{vd,\mathrm{boost}}(s) = \frac{V_{\mathrm{in}}}{(1 - D)^2}\,\frac{1 - s / \omega_{\mathrm{rhp}}}{1 + \dfrac{s}{Q_b \omega_{0,\mathrm{boost}}} + \dfrac{s^2}{\omega_{0,\mathrm{boost}}^2}}, \qquad f_{\mathrm{rhp}} = \frac{\omega_{\mathrm{rhp}}}{2\pi} = \frac{(1 - D)^2 R_{\mathrm{load}}}{2\pi L}.
$$

Pause and understand BOTH the physical intuition and the control catastrophe of that minus sign in $(1 - s / \omega_{\mathrm{rhp}})$:
- **Physical time-domain origin:** When the controller commands an upward step in duty ratio $D$ to raise $V_{\mathrm{out}}$, keeping the main switch ON longer **immediately shortens** the off-interval $(1 - D) T_s$ during which inductor energy actually feeds the output capacitor! Output voltage therefore **dips downward initially** before the higher inductor current builds up—the hallmark inverse response of a non-minimum-phase system! (A CCM flyback converter suffers the exact same RHP zero because secondary power likewise flows solely during $(1 - D) T_s$.)
- **Bode phase trap:** While an LHP zero $(1 + s/\omega_z)$ adds $+20\ \mathrm{dB/dec}$ magnitude lift AND $+90^\circ$ stabilizing phase lead, an RHP zero $(1 - s/\omega_{\mathrm{rhp}})$ adds $+20\ \mathrm{dB/dec}$ magnitude lift while **subtracting $-90^\circ$ of destabilizing phase lag**! You cannot cancel an RHP zero with an RHP compensator pole (that creates an unstable internal mode!). Worse, $f_{\mathrm{rhp}}$ shrinks rapidly at worst-case **low input line** (highest $D$, smallest $(1 - D)^2$) and **full load** (smallest $R_{\mathrm{load}}$), and enlarging inductor $L$ pushes $f_{\mathrm{rhp}}$ *even lower*! Consequently, practical CCM boost and flyback designs must cap closed-loop crossover conservatively below the worst-case RHP zero:

$$
f_{c,\max} \le \frac{f_{\mathrm{rhp,min}}}{5}\ \text{to}\ \frac{f_{\mathrm{rhp,min}}}{4}.
$$

### 3. Type-II versus Type-III analog voltage-loop compensation

To achieve zero DC steady-state error (via an integrator pole at the origin, contributing $-90^\circ$ phase) plus $45^\circ\text{–}60^\circ$ phase margin at crossover $f_c$ and strong switching-ripple rejection above $f_c$, power engineers deploy two standard op-amp compensation topologies:
- **Type-II compensator** (1 origin pole + 1 lead zero $f_z$ + 1 high-frequency pole $f_p$): supplies up to **$90^\circ$ maximum phase boost** above $-90^\circ$, peaking at geometric mean $f_c = \sqrt{f_z f_p}$. Ideal for electrolytic-cap buck stages (aided by $f_{\mathrm{esr}}$) or current-mode single-pole plants (Lesson 10).
- **Type-III compensator** (1 origin pole + 2 lead zeros at $f_{z1}, f_{z2}$ + 2 high-frequency poles at $f_{p1}, f_{p2}$): supplies up to **$180^\circ$ maximum phase boost** above $-90^\circ$, essential for stabilizing underdamped ceramic-capacitor voltage-mode buck stages across their $-180^\circ$ LC double pole! For a symmetric double-zero ($f_z$) / double-pole ($f_p$) K-factor design with $k = \sqrt{f_p / f_z}$, maximum phase boost peaks precisely at the geometric mean:

$$
f_c = \sqrt{f_z f_p}, \qquad \phi_{\mathrm{boost,max}} = 4\arctan\!\left(\sqrt{\frac{f_p}{f_z}}\right) - 180^\circ.
$$

## Fully worked example

Design and audit the frequency-domain plant poles, zeros, and compensator placement across four quantitative checks:

1. **Buck LC double-pole frequency ($L = 40.0\ \mu\mathrm{H}$, $C = 100.0\ \mu\mathrm{F}$):**
   $$
   f_0 = \frac{1}{2\pi\sqrt{(40.0 \times 10^{-6})(100.0 \times 10^{-6})}} = \frac{1}{2\pi(6.3246 \times 10^{-5})} = 2.516\ \mathrm{kHz}.
   $$
   (Quadrupling $L C$ via $L = 100.0\ \mu\mathrm{H}$, $C = 160.0\ \mu\mathrm{F}$ halves the double pole cleanly to $f_0 = 1.258\ \mathrm{kHz}$.)

2. **Output capacitor ESR zero ($C = 100.0\ \mu\mathrm{F}$, $R_{\mathrm{esr}} = 0.0500\ \Omega$):**
   $$
   f_{\mathrm{esr}} = \frac{1}{2\pi(0.0500)(100.0 \times 10^{-6})} = \frac{1}{2\pi(5.00 \times 10^{-6})} = 31.83\ \mathrm{kHz}.
   $$
   Because $f_{\mathrm{esr}} = 31.83\ \mathrm{kHz}$ sits well above an $8\ \mathrm{kHz}$ target crossover, a Type-III compensator is needed to provide full phase boost across $f_0 = 2.52\ \mathrm{kHz}$.

3. **Type-III peak-boost crossover placement ($f_z = 2.00\ \mathrm{kHz}$, $f_p = 32.0\ \mathrm{kHz}$):**
   $$
   f_c = \sqrt{(2.00)(32.0)} = \sqrt{64.0} = 8.00\ \mathrm{kHz},
   $$
   with $k = \sqrt{32.0 / 2.00} = 4.00$ generating $\phi_{\mathrm{boost,max}} = 4\arctan(4.00) - 180^\circ = 123.9^\circ$ of stabilizing boost right at $8.00\ \mathrm{kHz}$ (holding $> 55^\circ$ phase margin over the $-180^\circ$ LC plant!).

4. **CCM boost RHP zero and worst-case bandwidth ceiling:**
   - Nominal ($D = 0.500$, $R_{\mathrm{load}} = 24.0\ \Omega$, $L = 60.0\ \mu\mathrm{H}$):
     $$
     f_{\mathrm{rhp}} = \frac{(1 - 0.500)^2(24.0)}{2\pi(60.0 \times 10^{-6})} = \frac{6.00}{3.7699 \times 10^{-4}} = 15.92\ \mathrm{kHz}.
     $$
   - Worst-case low line / heavy load ($D = 0.600$, $R_{\mathrm{load}} = 25.0\ \Omega$, $L = 80.0\ \mu\mathrm{H}$):
     $$
     f_{\mathrm{rhp,min}} = \frac{(0.400)^2(25.0)}{2\pi(80.0 \times 10^{-6})} = 7.958\ \mathrm{kHz} \implies f_{c,\max} = \frac{f_{\mathrm{rhp,min}}}{5} = 1.592\ \mathrm{kHz}.
     $$

## Regimes and model breakdown

Three practical effects distort idealized averaged Bode plots on hardware prototypes:
- **Digital PWM transport delay:** Microcontroller-based digital controllers add zero-order-hold (ZOH) plus ADC/computation delay $T_{\mathrm{delay}} \approx 1.0\text{–}1.5\,T_s$, adding phase lag $-\omega T_{\mathrm{delay}}$ ($-36^\circ$ to $-54^\circ$ at $f_c = f_{\mathrm{sw}} / 10$!) that must be budgeted directly inside phase-margin calculations.
- **Ceramic MLCC DC-bias loss and electrolytic cold ESR drift:** Class-II X7R/X5R ceramic capacitors lose $30\%\text{–}60\%$ of their capacitance under DC bias (shifting $f_0$ upward!), while aluminum electrolytic ESR can jump $3\text{–}5\times$ at $-20\ ^\circ\mathrm{C}$ (shifting $f_{\mathrm{esr}}$ downward and raising high-frequency gain).
- **CCM-to-DCM plant shift:** Entering light-load DCM collapses a boost or flyback's RHP zero to very high frequency and drops DC gain dramatically, requiring verification of stability across BOTH full-load CCM and light-load DCM corners.

All state-space averaging models, RHP-zero bounds, and compensator calculations here are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO UL/IEC safety certification, NO grid-tie or utility interconnection sign-off, NO high-voltage bench authorization, and no academic credit.
