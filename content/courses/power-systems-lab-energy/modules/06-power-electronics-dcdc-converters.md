# Power Electronics I: Non-Isolated DC–DC Converters

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Switched-Mode Conversion Principles

Switching DC–DC converters interface photovoltaic strings, electrochemical battery racks, and regulated DC microgrid buses at efficiencies exceeding $92\text{–}98\%$ by modulating power semiconductors at switching frequency $f_s = 1/T_s$ with duty ratio $D \in (0, 1)$. Unlike linear pass regulators—whose efficiency is bounded by $V_{\text{out}}/V_{\text{in}}$—ideal switches, inductors, and capacitors store and transfer energy with zero theoretical dissipation, leaving only parasitic conduction, core, and switching losses.

## 2. First-Principles Derivation

### 2.1 Volt-Second Balance, Charge Balance, and Ideal CCM Gain $M(D)$

In periodic steady state over one switching period $T_s$, energy-storage states must repeat identically: $i_L(T_s) = i_L(0)$ and $v_C(T_s) = v_C(0)$. Integrating the exact element constitutive laws $L\,di_L/dt = v_L(t)$ and $C\,dv_C/dt = i_C(t)$ over $[0, T_s]$ yields the two foundational steady-state conservation laws:

$$\langle v_L \rangle = \frac{1}{T_s}\int_0^{T_s} v_L(t)\,dt = \frac{L}{T_s}\left[i_L(T_s) - i_L(0)\right] = 0 \quad (\text{inductor volt-second balance}),$$

$$\langle i_C \rangle = \frac{1}{T_s}\int_0^{T_s} i_C(t)\,dt = \frac{C}{T_s}\left[v_C(T_s) - v_C(0)\right] = 0 \quad (\text{capacitor charge balance}).$$

Under the **small-ripple approximation** ($\Delta v_C \ll V_{\text{out}}$), node voltages stay approximately piecewise constant across the switch-on interval $t \in [0, D T_s]$ and switch-off interval $t \in [D T_s, T_s]$ in Continuous Conduction Mode (CCM, where $i_L(t) > 0$ throughout $T_s$):

- **Buck (step-down):** $v_L = V_{\text{in}} - V_{\text{out}}$ during $D T_s$ and $v_L = -V_{\text{out}}$ during $(1 - D)T_s$. Setting $D(V_{\text{in}} - V_{\text{out}}) + (1 - D)(-V_{\text{out}}) = 0$ proves $M(D) = V_{\text{out}}/V_{\text{in}} = D$. Because the inductor feeds the output node continuously, charge balance gives $I_L = I_{\text{out}} = V_{\text{out}}/R$.
- **Boost (step-up):** $v_L = V_{\text{in}}$ during $D T_s$ and $v_L = V_{\text{in}} - V_{\text{out}}$ during $(1 - D)T_s$. Setting $D V_{\text{in}} + (1 - D)(V_{\text{in}} - V_{\text{out}}) = 0$ proves $M(D) = \frac{1}{1 - D}$. During $D T_s$ the diode is reverse-biased ($i_C = -I_{\text{out}}$), and during $(1 - D)T_s$ the inductor delivers $i_C = I_L - I_{\text{out}}$. Enforcing $\langle i_C \rangle = D(-I_{\text{out}}) + (1 - D)(I_L - I_{\text{out}}) = 0$ proves:

$$I_L = \frac{I_{\text{out}}}{1 - D} = \frac{V_{\text{out}}}{(1 - D)R} = \frac{V_{\text{in}}}{(1 - D)^2 R}.$$

- **Buck–boost (inverting):** $v_L = V_{\text{in}}$ during $D T_s$ and $v_L = V_{\text{out}}$ (for negative output polarity) during $(1 - D)T_s$, yielding $M(D) = -\frac{D}{1 - D}$ and $I_L = I_{\text{out}} / (1 - D)$.

### 2.2 Inductor Current Ripple, Capacitor Voltage Ripple, and CCM/DCM Boundary

Integrating $di_L/dt = v_L/L$ across the switch-on interval $D T_s$ yields exact peak-to-peak inductor ripple $\Delta i_L$:

$$\Delta i_{L,\text{buck}} = \frac{(V_{\text{in}} - V_{\text{out}}) D}{f_s L} = \frac{V_{\text{out}}(1 - D)}{f_s L}, \qquad \Delta i_{L,\text{boost}} = \frac{V_{\text{in}} D}{f_s L}.$$

For capacitor ripple $\Delta v_C$ in CCM:
- In a **buck** stage, $i_C(t) = i_L(t) - I_{\text{out}}$ is a zero-mean triangle wave of amplitude $\pm \Delta i_L/2$. Positive charge deposited during the positive half-cycle (base $T_s/2$, height $\Delta i_L/2$) is $\Delta Q = \frac{1}{2}(T_s/2)(\Delta i_L/2) = \Delta i_L / (8 f_s)$, proving $\Delta v_{C,\text{buck}} = \frac{\Delta i_L}{8 f_s C}$.
- In a **boost** stage, the capacitor supplies the entire load current $I_{\text{out}}$ alone throughout $D T_s$, discharging by $\Delta Q = I_{\text{out}} D T_s$ and proving $\Delta v_{C,\text{boost}} = \frac{I_{\text{out}} D}{f_s C}$.

When a diode blocks negative inductor current, the converter enters **Discontinuous Conduction Mode (DCM)** whenever minimum inductor current hits zero—equivalently $I_L < \Delta i_L / 2$. Setting $I_L = \Delta i_L / 2$ with resistive load $R = V_{\text{out}}/I_{\text{out}}$ derives the critical boundary inductance $L_{\text{crit}}$:

$$\text{Buck: }\frac{V_{\text{out}}}{R} = \frac{V_{\text{out}}(1 - D)}{2 f_s L_{\text{crit}}} \implies L_{\text{crit,buck}} = \frac{(1 - D)R}{2 f_s},$$

$$\text{Boost: }\frac{V_{\text{in}}}{(1 - D)^2 R} = \frac{V_{\text{in}} D}{2 f_s L_{\text{crit}}} \implies L_{\text{crit,boost}} = \frac{D(1 - D)^2 R}{2 f_s}.$$

Defining dimensionless conduction parameter $K = 2 L f_s / R$, CCM holds whenever $K > K_{\text{crit}}(D)$ (with $K_{\text{crit,buck}} = 1 - D$ and $K_{\text{crit,boost}} = D(1 - D)^2$, whose maximum over $D \in (0, 1)$ is $4/27 \approx 0.1481$ at $D = 1/3$). In DCM, conversion gain becomes load-dependent—for a boost converter, $M_{\text{DCM}} = \frac{1 + \sqrt{1 + 4 D^2 / K}}{2}$—complicating light-load regulation.

### 2.3 Non-Ideal Parasitic Boost Gain Ceiling and Loss Scaling

Include finite inductor winding resistance $R_L$ in series with the boost inductor (representing total ohmic path drop). Average inductor voltage drops by $I_L R_L$ during both intervals, modifying volt-second balance to:

$$V_{\text{in}} - I_L R_L - (1 - D) V_{\text{out}} = 0.$$

Substituting charge balance $I_L = V_{\text{out}} / [(1 - D) R]$ and factoring $V_{\text{out}}$ yields the exact non-ideal boost conversion ratio and conduction efficiency:

$$V_{\text{in}} = V_{\text{out}}\left[(1 - D) + \frac{R_L}{(1 - D)R}\right] \implies M_{\text{real}}(D) = \frac{V_{\text{out}}}{V_{\text{in}}} = \frac{1}{1 - D}\,\frac{1}{1 + \dfrac{R_L}{(1 - D)^2 R}},$$

$$\eta_{\text{boost}}(D) = \frac{V_{\text{out}} I_{\text{out}}}{V_{\text{in}} I_L} = (1 - D) M_{\text{real}}(D) = \frac{1}{1 + \dfrac{R_L}{(1 - D)^2 R}}.$$

Differentiating $M_{\text{real}}(D)$ with respect to $D$ proves that rather than diverging to $\infty$ as $D \to 1$, practical boost gain peaks at $D_{\text{peak}} = 1 - \sqrt{R_L/R}$ with ceiling $M_{\max} = \frac{1}{2}\sqrt{R/R_L}$ (at $\eta = 50\%$) before collapsing to zero at $D = 1$.

Finally, semiconductor power loss decomposes into **conduction loss** (independent of $f_s$) and **hard-switching overlap loss** (linear in $f_s$). Assuming linear voltage/current crossover ramps of rise time $t_r$ and fall time $t_f$ at switching voltage $V_{\text{sw}}$ and current $I_{\text{sw}}$:

$$P_{\text{cond}} = I_{\text{sw,rms}}^2 R_{\text{DS(on)}} + I_{D,\text{avg}} V_F + I_{L,\text{rms}}^2 R_L, \qquad P_{\text{sw}} = \frac{1}{2} V_{\text{sw}} I_{\text{sw}} (t_r + t_f) f_s + \frac{1}{2} C_{\text{oss}} V_{\text{sw}}^2 f_s.$$

Raising $f_s$ shrinks $L$ and $C$ inversely ($L, C \propto 1/f_s$) at the penalty of linearly growing switching loss $P_{\text{sw}} \propto f_s$, creating the central magnetic-volume versus efficiency optimization in power electronics.

## 3. Quantitative Scaling & Regime Comparison

| Topology / Mode | Ideal Gain $M(D)$ | Average Inductor Current $I_L$ | CCM Boundary $K_{\text{crit}}(D)$ | Output Ripple $\Delta v_C$ | Dominant Design Trade-Off |
| --- | --- | --- | --- | --- | --- |
| Buck (CCM) | $D$ | $I_{\text{out}}$ | $1 - D$ | $\Delta i_L / (8 f_s C)$ | Continuous output current; pulsating input current |
| Boost (CCM) | $1 / (1 - D)$ | $I_{\text{out}} / (1 - D)$ | $D(1 - D)^2$ (max $4/27$) | $I_{\text{out}} D / (f_s C)$ | RHP zero in control loop; parasitic ceiling $\frac{1}{2}\sqrt{R/R_L}$ |
| Buck–Boost (CCM) | $-D / (1 - D)$ | $I_{\text{out}} / (1 - D)$ | $(1 - D)^2$ | $I_{\text{out}} D / (f_s C)$ | Pulsating input & output currents; high switch stress $V_{\text{in}} + |V_{\text{out}}|$ |
| Boost (DCM, $K < K_{\text{crit}}$) | $\frac{1 + \sqrt{1 + 4D^2/K}}{2}$ | Higher peak/RMS ratio | $K < D(1 - D)^2$ | Higher peak current | Zero diode reverse-recovery; load-dependent gain |
| High-$f_s$ GaN/SiC vs. Si | Same $M(D)$ | Same $I_L$ | $L_{\text{crit}} \propto 1/f_s$ | Smaller $C$ needed | Faster $(t_r + t_f)$ shifts optimal $f_s$ higher |

## 4. Worked Example: Buck Ripple and Boost Boundary (`SynthDC-6`)

Consider synthetic DC bus converter `SynthDC-6` operating at $f_s = 100.0\text{ kHz}$:

1. **Buck stage ($V_{\text{in}} = 48.0\text{ V} \to V_{\text{out}} = 12.0\text{ V}$, $L = 36.0\ \mu\text{H}$, $C = 50.0\ \mu\text{F}$):**
   Duty ratio is $D = 12.0 / 48.0 = 0.250$. Peak-to-peak inductor ripple is:
   $$\Delta i_L = \frac{(48.0 - 12.0) \times 0.250}{100 \times 10^3 \times 36.0 \times 10^{-6}} = 2.500\text{ A}.$$
   Capacitor voltage ripple (ideal zero ESR) is $\Delta v_C = \frac{2.500}{8 \times 100 \times 10^3 \times 50.0 \times 10^{-6}} = 0.0625\text{ V}$ ($62.5\text{ mV}$).
2. **Boost boundary check ($V_{\text{in}} = 24.0\text{ V} \to V_{\text{out}} = 72.0\text{ V}$, $R = 36.0\ \Omega$, $f_s = 60.0\text{ kHz}$):**
   Duty ratio satisfies $1 - D = 24.0/72.0 = 1/3$, so $D = 2/3$. Critical inductance is:
   $$L_{\text{crit}} = \frac{(2/3)(1/3)^2(36.0)}{2 \times 60{,}000} = 22.22\ \mu\text{H}.$$
   Adding $R_L = 0.40\ \Omega$ lowers actual gain from $3.00$ to $3.00 / [1 + 0.40/(36.0/9)] = 2.727$ ($\eta = 90.9\%$).

## 5. Model Breakdown & Engineering Confounders

- **Capacitor ESR ripple dominance:** Real electrolytic or ceramic capacitors have equivalent series resistance $R_{\text{ESR}}$ adding an ohmic ripple $\Delta v_{\text{ESR}} = \Delta i_L R_{\text{ESR}}$ (buck) or $I_{L,\text{pk}} R_{\text{ESR}}$ (boost) that often exceeds capacitive ripple $\Delta v_C$ by $3\text{–}10\times$.
- **Inductor core saturation and Steinmetz core loss:** Exceeding saturation flux density collapses incremental inductance $L(I)$ abruptly, causing runaway current spikes, while AC ripple flux drives hysteresis and eddy-current heating scaling as $P_{\text{core}} \propto f_s^\alpha (\Delta B)^\beta$.
- **Right-half-plane (RHP) zero in boost/buck–boost dynamics:** Increasing $D$ momentarily cuts diode conduction $(1 - D)T_s$, causing output voltage to dip before inductor current ramps up; this non-minimum-phase zero at $\omega_{\text{RHP}} = (1 - D)^2 R / L$ caps closed-loop bandwidth.
- **Parasitic ringing and dead-time distortion:** PCB loop inductance resonates with MOSFET $C_{\text{oss}}$ during switching transitions, producing overshoot voltage spikes and EMI neglected by ideal piecewise-linear models.

All converter parameters are synthetic teaching values with no PCB layout, gate-drive recipe, electrical licensing, or thermal qualification claim.
