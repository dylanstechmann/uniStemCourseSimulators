# Energy-Storage Elements: Capacitors, Inductors, Continuity, and Stored Energy

**Course:** Electrical Circuits I (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Differential and Integral Constitutive Laws

Whereas resistors convert electrical energy irreversibly into Joule heat at every instant, **capacitors** store energy reversibly in electrostatic fields ($q = C v_C$) and **inductors** store energy reversibly in magnetic flux linkages ($\lambda = L i_L$). Under the passive sign convention for linear, time-invariant, lumped elements ($C > 0$, $L > 0$):

- **Capacitor:** $i_C(t) = C\,\frac{dv_C}{dt}$, and integrating from reference instant $t_0$ to $t$ yields
  $$v_C(t) = v_C(t_0) + \frac{1}{C}\int_{t_0}^{t} i_C(\tau)\,d\tau.$$
- **Inductor:** $v_L(t) = L\,\frac{di_L}{dt}$, and integrating from $t_0$ to $t$ yields
  $$i_L(t) = i_L(t_0) + \frac{1}{L}\int_{t_0}^{t} v_L(\tau)\,d\tau.$$

Notice the exact topological duality between $C$ and $L$: swapping $v \leftrightarrow i$ and $C \leftrightarrow L$ transforms every capacitor identity verbatim into its dual inductor identity. Because integrating current or voltage depends on past history up to $t_0$, $v_C$ and $i_L$ are the **memory (state) variables** of dynamic circuits.

## 2. DC Steady State and Equivalent Combinations

In **DC steady state**—after all switching transients have decayed under constant excitations—all time derivatives vanish ($dv_C/dt = 0$ and $di_L/dt = 0$). Consequently:
- An ideal capacitor draws $i_C = C(0) = 0$ while supporting a finite steady voltage, behaving identically to an **open circuit**.
- An ideal inductor develops $v_L = L(0) = 0$ while carrying a finite steady current, behaving identically to a **short circuit**.

For uncoupled linear elements starting from zero or consistent initial states:
- **Capacitors:** Parallel capacitors share identical voltage and sum currents ($i = \sum C_k\,dv/dt$), so $C_{\text{eq,par}} = \sum C_k$. Series capacitors share identical current ($dv/dt = i \sum 1/C_k$), so $1/C_{\text{eq,ser}} = \sum (1/C_k)$ (note: initial voltages must be tracked carefully when unequal).
- **Inductors (zero mutual coupling):** Series inductors share identical current and sum voltages, so $L_{\text{eq,ser}} = \sum L_k$. Parallel inductors share identical voltage, so $1/L_{\text{eq,par}} = \sum (1/L_k)$.

## 3. First-Principles Derivation: Stored Energy, State-Variable Continuity, and the Two-Capacitor Charge-Sharing Paradox

### 3.1 Exact Constitutive Energy-Storage Proofs

Under the passive sign convention, instantaneous power entering an ideal capacitor is $p_C(t) = v_C(t)\,i_C(t) = C\,v_C(t)\,\frac{dv_C}{dt}$. Integrating $p_C(\tau)$ from an uncharged state ($v_C(-\infty) = 0$) up to instant $t$ changes variables directly to $v_C$:

$$w_C(t) = \int_{-\infty}^{t} p_C(\tau)\,d\tau = \int_{-\infty}^{t} C\,v_C(\tau)\,\frac{dv_C}{d\tau}\,d\tau = \int_{0}^{v_C(t)} C\,v\,dv = \frac{1}{2}\,C\,v_C^2(t).$$

By exact duality, integrating $p_L(\tau) = i_L(\tau)\,L\,\frac{di_L}{d\tau}$ from zero current ($i_L(-\infty) = 0$) proves magnetic energy storage:

$$w_L(t) = \int_{-\infty}^{t} L\,i_L(\tau)\,\frac{di_L}{d\tau}\,d\tau = \int_{0}^{i_L(t)} L\,i\,di = \frac{1}{2}\,L\,i_L^2(t).$$

Because $w_C \ge 0$ and $w_L \ge 0$ depend *only* on the instantaneous state values $v_C(t)$ and $i_L(t)$—never on the path taken to reach them—ideal capacitors and inductors are lossless conservative storage elements: every joule absorbed while $|v_C|$ or $|i_L|$ rises is returned identically to the circuit when $|v_C|$ or $|i_L|$ returns to zero.

### 3.2 Rigorous Proof of State-Variable Continuity Across Switching

Why can $i_C$ and $v_L$ jump discontinuously at an instantaneous switching event $t = 0$, whereas $v_C$ and $i_L$ remain continuous? Integrate the capacitor law across a symmetric infinitesimal switching window $[-\epsilon, +\epsilon]$ around $t = 0$:

$$v_C(0^+) - v_C(0^-) = \lim_{\epsilon \to 0^+} \frac{1}{C} \int_{-\epsilon}^{+\epsilon} i_C(\tau)\,d\tau.$$

Whenever the network enforces a bounded branch current $|i_C(\tau)| \le I_{\max} < \infty$ (guaranteed whenever any positive series resistance limits current), the triangle inequality bounds the jump strictly by:

$$\left|v_C(0^+) - v_C(0^-)\right| \le \lim_{\epsilon \to 0^+} \frac{1}{C} \int_{-\epsilon}^{+\epsilon} I_{\max}\,d\tau = \lim_{\epsilon \to 0^+} \frac{2\epsilon\,I_{\max}}{C} = 0 \implies v_C(0^+) = v_C(0^-).$$

By exact duality, whenever branch voltage remains bounded ($|v_L(\tau)| \le V_{\max} < \infty$),

$$\left|i_L(0^+) - i_L(0^-)\right| \le \lim_{\epsilon \to 0^+} \frac{2\epsilon\,V_{\max}}{L} = 0 \implies i_L(0^+) = i_L(0^-).$$

Conversely, forcing a nonzero step jump $\Delta v_C$ in zero time requires a Dirac-delta current impulse $i_C(t) = C\,\Delta v_C\,\delta(t)$ (infinite instantaneous power!), which arises in idealized schematics *only* when a degenerate loop consists solely of capacitors and ideal voltage sources (or dually, a degenerate cutset consists solely of inductors and ideal current sources, forcing a voltage impulse $v_L(t) = L\,\Delta i_L\,\delta(t)$). In all non-degenerate resistive networks, state continuity holds rigorously: $v_C(0^+) = v_C(0^-)$ and $i_L(0^+) = i_L(0^-)$, while the non-state duals $i_C(0^+)$ and $v_L(0^+)$ jump immediately to whatever values KCL and KVL dictate.

### 3.3 Two-Capacitor Charge-Sharing Energy-Loss Proof

Consider a classic apparent paradox: capacitor $C_1$ initially charged to $v_{C_1}(0^-) = V_0$ (storing initial energy $W_i = \frac{1}{2} C_1 V_0^2$ and charge $Q_0 = C_1 V_0$) is connected at $t = 0$ through a switch and small series resistance $R > 0$ in parallel with an initially uncharged capacitor $C_2$ ($v_{C_2}(0^-) = 0$).

1. **Charge conservation fixes final equilibrium voltage:** Because no external path leaves the upper node pair, total charge on the connected top plates is conserved identically:
   $$Q_0 = C_1 V_0 = (C_1 + C_2)\,V_f \implies V_f = \frac{C_1}{C_1 + C_2}\,V_0.$$
2. **Exact energy deficit:** Compare final stored electrostatic energy $W_f$ against initial energy $W_i$:
   $$W_f = \frac{1}{2}(C_1 + C_2)\,V_f^2 = \frac{1}{2}(C_1 + C_2)\left(\frac{C_1}{C_1 + C_2}\right)^2 V_0^2 = \frac{C_1}{C_1 + C_2}\,W_i < W_i.$$
   Subtracting gives the exact lost electrostatic energy:
   $$\Delta W_{\text{loss}} = W_i - W_f = \frac{1}{2} C_1 V_0^2\left(1 - \frac{C_1}{C_1 + C_2}\right) = \frac{1}{2}\,\frac{C_1 C_2}{C_1 + C_2}\,V_0^2 = \frac{C_2}{C_1 + C_2}\,W_i.$$
3. **Direct Joule-dissipation proof (resolution of the $R \to 0$ paradox):** Solving KVL around the loop gives $R i(t) + v_{C_2}(t) - v_{C_1}(t) = 0$; differentiating yields $R \frac{di}{dt} + \left(\frac{1}{C_1} + \frac{1}{C_2}\right) i = 0$, so the loop discharges exponentially as $i(t) = \frac{V_0}{R}\,e^{-t / (R C_{\text{ser}})}$ where $C_{\text{ser}} = \frac{C_1 C_2}{C_1 + C_2}$. Integrating instantaneous resistor heat over all time gives:
   $$W_R = \int_{0}^{\infty} R\,i^2(t)\,dt = \int_{0}^{\infty} \frac{V_0^2}{R}\,e^{-2t / (R C_{\text{ser}})}\,dt = \frac{V_0^2}{R}\left[\frac{R C_{\text{ser}}}{2}\right] = \frac{1}{2}\,C_{\text{ser}}\,V_0^2 = \Delta W_{\text{loss}}!$$
   Remarkably, $R$ cancels *identically*! Halving $R$ doubles the peak surge current $V_0 / R$ (quadrupling peak power $V_0^2 / R$) while halving the decay duration $\tau = R C_{\text{ser}}$, keeping total dissipated heat strictly invariant. When $C_1 = C_2$, exactly $50\%$ of the initial energy is always lost to heat (and in the idealized $R \to 0$ limit, to stray interconnect resistance, capacitor ESR, and electromagnetic radiation from the impulsive loop current).

## 4. Quantitative Scaling and Regime Comparison

| Storage Regime / Configuration | Governing Relation | State Continuity / Energy Split | Asymptotic Behavior | Engineering Consequence |
| --- | --- | --- | --- | --- |
| Ideal capacitor ($C$) | $i_C = C\,dv_C/dt$, $w_C = \frac{1}{2}Cv_C^2$ | $v_C(0^+) = v_C(0^-)$ if $|i_C| < \infty$ | Open at DC; short as $\omega \to \infty$ | Blocks DC; bypasses high-frequency ripple |
| Ideal inductor ($L$) | $v_L = L\,di_L/dt$, $w_L = \frac{1}{2}Li_L^2$ | $i_L(0^+) = i_L(0^-)$ if $|v_L| < \infty$ | Short at DC; open as $\omega \to \infty$ | Passes DC; blocks high-frequency current spikes |
| Equal charge sharing ($C_2 = C_1$) | $V_f = V_0 / 2$ | $\Delta W_{\text{loss}} = 0.50\,W_i$ | Independent of $R > 0$ | Half of initial energy always lost as heat |
| Small load sharing ($C_2 \ll C_1$) | $V_f \approx V_0(1 - C_2/C_1)$ | $\Delta W_{\text{loss}} \approx \frac{1}{2} C_2 V_0^2$ | Bus voltage holds stiff | Decoupling capacitor feeds small switched load |
| Large reservoir sharing ($C_2 \gg C_1$) | $V_f \approx (C_1/C_2) V_0 \to 0$ | $\Delta W_{\text{loss}} \to W_i$ ($100\%$) | Almost all energy dissipated | Discharging $C_1$ into stiff rail or short |
| Degenerate $C$-loop / $L$-cutset | $i_C \propto \delta(t)$ or $v_L \propto \delta(t)$ | Idealized impulse jump | Violates bounded power | Must restore parasitic ESR/ESL or snubber path |

## 5. Worked Example: DC Steady-State Energy and Switched Continuity

In a synthetic circuit, a $12.0\text{ V}$ DC source in series with $R_1 = 4.00\ \Omega$ feeds node $A$. Between node $A$ and ground sit two parallel branches: a resistor $R_2 = 8.00\ \Omega$ in series with an inductor $L = 20.0\text{ mH}$, and a capacitor $C = 50.0\ \mu\text{F}$.

1. **DC steady state ($t = 0^-$):** With $dv_C/dt = 0$ and $di_L/dt = 0$, the inductor acts as a short ($v_L = 0$) and the capacitor acts as an open ($i_C = 0$). Thus $R_1$ and $R_2$ form a simple voltage divider:
   $$v_A(0^-) = v_C(0^-) = 12.0\,\frac{8.00}{4.00 + 8.00} = 8.00\text{ V}, \qquad i_L(0^-) = \frac{8.00}{8.00} = 1.00\text{ A}.$$
2. **Stored electromagnetic energy at $t = 0^-$:**
   $$w_C(0^-) = \frac{1}{2}(50.0 \times 10^{-6})(8.00)^2 = 1.60 \times 10^{-3}\text{ J} = 1.60\text{ mJ},$$
   $$w_L(0^-) = \frac{1}{2}(20.0 \times 10^{-3})(1.00)^2 = 1.00 \times 10^{-2}\text{ J} = 10.0\text{ mJ}.$$
3. **Instantaneous post-switching response when the $12.0\text{ V}$ source steps to $0\text{ V}$ at $t = 0^+$:** Because series resistors bound both $i_C$ and $v_L$, continuity locks $v_C(0^+) = 8.00\text{ V}$ and $i_L(0^+) = 1.00\text{ A}$. Immediately at $t = 0^+$, node $A$ remains at $+8.00\text{ V}$ while the source end of $R_1$ drops to $0\text{ V}$, forcing $i_{R_1}(0^+) = 8.00 / 4.00 = 2.00\text{ A}$ out of node $A$ toward the shorted source. Simultaneously, the inductor insists on pushing $i_L(0^+) = 1.00\text{ A}$ downward through $R_2$ ($v_{R_2}(0^+) = 8.00\text{ V}$, leaving $v_L(0^+) = v_A(0^+) - v_{R_2}(0^+) = 0.00\text{ V}$). KCL at node $A$ forces the capacitor current to jump instantaneously from $0\text{ A}$ to $i_C(0^+) = -(2.00 + 1.00) = -3.00\text{ A}$ (discharging at initial rate $dv_C/dt(0^+) = -3.00 / (50.0 \times 10^{-6}) = -60.0\text{ kV/s}$).

## 6. Model Breakdown, Bench Confounders, and Scope Boundaries

### 6.1 Model Breakdown and Bench Confounders

1. **Capacitor ESR, ESL, and self-resonance:** Every physical capacitor contains equivalent series resistance (ESR) and package/lead inductance (ESL). Above its self-resonant frequency $f_{\text{SRF}} = 1 / (2\pi\sqrt{L_{\text{ESL}} C})$, a capacitor ceases to look capacitive and behaves inductively! Moreover, ceramic MLCC dielectrics (X7R, Y5V) lose $30\%\text{–}70\%$ of nominal capacitance under high DC bias voltage.
2. **Inductor DCR and magnetic core saturation:** Physical coils possess nonzero winding resistance (DCR) and ferromagnetic cores whose permeability drops sharply once flux density $B$ exceeds $B_{\text{sat}}$, causing incremental inductance $L(i) = d\lambda/di$ to collapse during surge currents.
3. **Inductive flyback spikes:** Opening a mechanical switch or transistor in series with an energized inductor forces $di_L/dt \to -\infty$, driving $v_L = L\,di_L/dt$ to hundreds or thousands of volts until air arcs or semiconductor junctions break down—requiring a clamping/freewheeling diode in real hardware.
4. **Dielectric absorption (soakage):** After shorting an electrolytic or film capacitor briefly and reopening it, slow polarization relaxation inside the dielectric causes terminal voltage to rebound spontaneously—a memory effect absent from ideal $q = C v$.

### 6.2 Scope Boundaries

All capacitors and inductors above are idealized linear, lossless, uncoupled lumped teaching elements. Mutual inductance, magnetic hysteresis modeling, switch-mode snubber design, high-voltage energy-discharge safety standards, and UL/IEC component ratings are explicitly excluded.
