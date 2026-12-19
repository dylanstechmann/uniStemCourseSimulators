# Power Electronics II: Three-Phase PWM Inverters, dq0 Decoupling, and Droop Control

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Three-Phase Voltage-Source Inverter (VSI) Architecture

A three-phase two-level Voltage-Source Inverter (VSI) converts a regulated DC link $V_{\text{dc}}$ (fed by solar PV, battery storage, or a rectifier) into controllable three-phase AC voltages using three complementary semiconductor half-bridge legs $(a, b, c)$. High-frequency pulse-width modulation (PWM) shifts switching harmonics to multiples of carrier frequency $f_{\text{sw}}$ (typically $2\text{–}20\text{ kHz}$), where a compact $L$ or $LCL$ output filter attenuates ripple and passes the $50/60\text{ Hz}$ fundamental waveform to the microgrid or utility bus.

## 2. First-Principles Derivation

### 2.1 Sinusoidal PWM Linear Ceiling and SVPWM Third-Harmonic Proof

In carrier-based sinusoidal PWM (SPWM), each phase leg compares a balanced reference sinusoid $v_{\text{ctrl},a}(t) = \hat{V}_{\text{ctrl}}\cos(\omega t)$ against a symmetric triangular carrier of peak $\hat{V}_{\text{tri}}$ at frequency $f_{\text{sw}} \gg f_1$. Defining the **amplitude modulation index** $m_a = \hat{V}_{\text{ctrl}} / \hat{V}_{\text{tri}}$, linear modulation holds strictly for $0 < m_a \le 1$, where the local switch-averaged pole voltage relative to the DC-bus midpoint $0$ equals:

$$\langle v_{a0}(t) \rangle_{T_{\text{sw}}} = \frac{V_{\text{dc}}}{2}\, m_a \cos(\omega t) \implies \hat{V}_{a0,1} = m_a \frac{V_{\text{dc}}}{2}.$$

Line-to-line voltage eliminates common-mode offsets: $v_{ab,1}(t) = v_{a0,1}(t) - v_{b0,1}(t)$ has peak $\hat{V}_{\text{LL},1} = \sqrt{3}\,\hat{V}_{a0,1} = \frac{\sqrt{3}}{2} m_a V_{\text{dc}}$. Dividing by $\sqrt{2}$ yields the fundamental line-to-line RMS output voltage and the **minimum linear DC-link voltage floor**:

$$V_{\text{LL,rms}} = \frac{\sqrt{3}}{2\sqrt{2}}\, m_a V_{\text{dc}} \approx 0.6124\, m_a V_{\text{dc}}, \qquad V_{\text{dc,min}} = \frac{2\sqrt{2}}{\sqrt{3}}\,\frac{V_{\text{LL,rms}}}{m_a}.$$

Why can **Space-Vector PWM (SVPWM)** extract $15.47\%$ more linear AC voltage from the same $V_{\text{dc}}$? Adding any common-mode zero-sequence signal $v_{\text{cm}}(t)$ simultaneously to all three pole references cancels identically in line-to-line differences ($v_{ab} = (v_{a0} + v_{\text{cm}}) - (v_{b0} + v_{\text{cm}})$). Injecting third-harmonic common mode forms $f(\theta) = \sin\theta + k\sin(3\theta)$. To flatten the peak so $|f(\theta)| \le 1$ allows a larger fundamental amplitude, set $f'(\theta) = \cos\theta + 3k\cos(3\theta) = 0$. At the optimum $k = 1/6$:

$$f(\theta) = \sin\theta + \frac{1}{6}\sin(3\theta) = \sin\theta + \frac{1}{6}(3\sin\theta - 4\sin^3\theta) = \frac{3}{2}\sin\theta - \frac{2}{3}\sin^3\theta.$$

Its stationary points occur at $\sin\theta = \pm\sqrt{3}/2$ ($\theta = 60^\circ, 120^\circ$), where $|f|_{\max} = \frac{3}{2}\frac{\sqrt{3}}{2} - \frac{2}{3}\frac{3\sqrt{3}}{8} = \frac{\sqrt{3}}{2}$. Rescaling $f(\theta)$ by $2/\sqrt{3} \approx 1.1547$ keeps the pole waveform within $\pm 1$ while raising the linear fundamental ceiling to $V_{\text{LL,rms,max}} = \frac{2}{\sqrt{3}}\cdot\frac{\sqrt{3}}{2\sqrt{2}} V_{\text{dc}} = \frac{V_{\text{dc}}}{\sqrt{2}} \approx 0.7071\, V_{\text{dc}}$.

### 2.2 Clarke and Park ($dq0$) Synchronous-Frame Power Decoupling

Proportional-integral (PI) regulators exhibit zero steady-state tracking error on DC references but non-zero amplitude/phase error on $50/60\text{ Hz}$ sinusoids. The **Park $dq0$ transformation** rotates balanced three-phase quantities $(x_a, x_b, x_c)$ into a synchronous frame turning at electrical angle $\theta(t) = \omega t$:

$$\begin{bmatrix} x_d \\ x_q \\ x_0 \end{bmatrix} = c \begin{bmatrix} \cos\theta & \cos(\theta - 120^\circ) & \cos(\theta - 240^\circ) \\ -\sin\theta & -\sin(\theta - 120^\circ) & -\sin(\theta - 240^\circ) \\ \kappa & \kappa & \kappa \end{bmatrix} \begin{bmatrix} x_a \\ x_b \\ x_c \end{bmatrix}.$$

Two standard normalizations appear across power-electronics literature:
1. **Amplitude-invariant scaling ($c = 2/3, \kappa = 1/2$):** A balanced set $v_a = \hat{V}_\phi\cos(\omega t)$ maps to $v_d = \hat{V}_\phi$, $v_q = 0$, $v_0 = 0$. Substituting the inverse transform $\mathbf{x}_{abc} = \mathbf{T}^{-1}\mathbf{x}_{dq0}$ into instantaneous power $p(t) = v_a i_a + v_b i_b + v_c i_c$ yields the factor $\frac{3}{2}$:

$$P = \frac{3}{2}(v_d i_d + v_q i_q), \qquad Q = \frac{3}{2}(v_q i_d - v_d i_q).$$

   Aligning the $d$-axis with the terminal voltage vector via a phase-locked loop (PLL) sets $v_q = 0$, decoupling power cleanly:

$$P = \frac{3}{2} v_d i_d, \qquad Q = -\frac{3}{2} v_d i_q \qquad (\text{amplitude-invariant, } v_d = \hat{V}_\phi).$$

2. **Power-invariant (orthogonal) scaling ($c = \sqrt{2/3}, \kappa = 1/\sqrt{2}$):** Here $\mathbf{T}^{-1} = \mathbf{T}^T$, so dot products are preserved identically ($\mathbf{v}_{abc}^T \mathbf{i}_{abc} = \mathbf{v}_{dq0}^T \mathbf{i}_{dq0}$) with $v_d = \sqrt{3/2}\,\hat{V}_\phi = \sqrt{3}\,V_{\phi,\text{rms}} = V_{\text{LL,rms}}$:

$$P = v_d i_d, \qquad Q = -v_d i_q \qquad (\text{power-invariant, } v_d = V_{\text{LL,rms}}).$$

Both conventions represent identical physical currents scaled by $\sqrt{3/2}$; keeping the chosen scaling explicit prevents factor-of-$1.5$ or $\sqrt{3/2}$ errors in controller current references.

### 2.3 Grid-Forming (GFM) $P\text{--}f$ / $Q\text{--}V$ Droop Sharing and Stability

In contrast to **Grid-Following (GFL)** inverters—which track an external grid angle via a PLL and inject controlled current $(i_d^*, i_q^*)$—**Grid-Forming (GFM)** inverters synthesize an autonomous internal voltage vector $E\angle\delta$ behind virtual/filter reactance $X$, enabling black-start and islanded operation. To share power proportionally across $N$ parallel GFM inverters without fast inter-unit communication, each unit $k$ enforces synthetic **droop laws**:

$$f_k = f_0 - m_{p,k}(P_k - P_{0,k}), \qquad V_k = V_0 - n_{q,k}(Q_k - Q_{0,k}),$$

with static slopes $m_{p,k} > 0$ ($\text{Hz/kW}$) and $n_{q,k} > 0$ ($\text{V/kvar}$). In steady state on a synchronized islanded bus, every inverter must run at the exact same electrical frequency $f_1 = f_2 = \cdots = f$. For two parallel units with identical no-load reference $(f_0, P_0 = 0)$ serving total active load $P_{\text{load}} = P_1 + P_2$, equating $f_0 - m_{p,1} P_1 = f_0 - m_{p,2} P_2$ proves inverse-slope proportional sharing:

$$\frac{P_1}{P_2} = \frac{m_{p,2}}{m_{p,1}} \implies P_1 = P_{\text{load}}\frac{m_{p,2}}{m_{p,1} + m_{p,2}}, \qquad f = f_0 - \frac{P_{\text{load}}}{\frac{1}{m_{p,1}} + \frac{1}{m_{p,2}}}.$$

To assess dynamic stability, couple a GFM inverter through inductive reactance $X$ to a bus ($P \approx \frac{EV}{X}\delta = K_s \delta$) with a low-pass active-power measurement filter of cutoff $\omega_c$ ($\dot{P}_m = \omega_c(P - P_m)$) and angular droop $\dot{\delta} = -2\pi m_p P_m$. Eliminating $P_m$ yields a second-order damped oscillator:

$$\ddot{\delta} + \omega_c \dot{\delta} + (2\pi m_p \omega_c K_s)\delta = 0.$$

Its damping ratio is $\zeta = \frac{1}{2}\sqrt{\frac{\omega_c}{2\pi m_p K_s}}$, proving a tight stability trade-off: overly aggressive droop gain $m_p$ or overly slow power filtering (small $\omega_c$) drives $\zeta \to 0$ and excites lightly damped inter-inverter power oscillations.

## 3. Quantitative Scaling & Regime Comparison

| Inverter Mode / Control Regime | Voltage / Frequency Role | Maximum Linear $V_{\text{LL,rms}}/V_{\text{dc}}$ | Short-Circuit Current Ceiling | Dominant Stability Mechanism |
| --- | --- | --- | --- | --- |
| Linear SPWM ($m_a \le 1$) | Hardware modulation stage | $0.6124$ | Semiconductor rating ($1.1\text{–}1.5\text{ pu}$) | DC-link headroom prevents clipping |
| SVPWM / 3rd-harmonic injection | Hardware modulation stage | $0.7071$ ($+15.5\%$) | Same hardware rating | Common-mode $v_{\text{cm}}$ cancels line-to-line |
| Overmodulation ($m_a > 1$) | Saturation toward 6-step | Up to $0.7797$ (6-step) | Same hardware rating | Low-order 5th/7th harmonics surge sharply |
| Grid-Following (GFL, PLL) | Current source $(i_d^*, i_q^*)$ | Uses SPWM/SVPWM | Limited by inner $dq$ saturation | Weak-grid PLL instability at low SCR ($< 2$) |
| Grid-Forming (GFM, Droop) | Autonomous voltage source | Uses SPWM/SVPWM | Virtual impedance / current-limit foldback | Droop–filter damping $\zeta = \frac{1}{2}\sqrt{\omega_c/(2\pi m_p K_s)}$ |

## 4. Worked Example: DC-Bus Sizing and Droop Sharing (`SynthInv-7`)

Consider synthetic $480.0\text{ V}$, $60.0\text{ Hz}$ three-phase inverter `SynthInv-7`:

1. **DC-bus voltage for linear SPWM at $m_a = 0.880$:**
   $$V_{\text{dc}} = \frac{2\sqrt{2}}{\sqrt{3}} \times \frac{480.0}{0.880} = 1.6330 \times 545.45 = 890.72\text{ V}.$$
   Switching to SVPWM lowers the required DC link at the same modulation margin to $890.72 / (2/\sqrt{3}) = 771.39\text{ V}$.
2. **Power-invariant $dq$ currents at $P = 120.0\text{ kW}$, $Q = 45.0\text{ kvar}$, $v_d = 480.0\text{ V}$, $v_q = 0$:**
   $$i_d = \frac{120{,}000}{480.0} = 250.0\text{ A}, \qquad i_q = -\frac{45{,}000}{480.0} = -93.75\text{ A}.$$
   (In amplitude-invariant scaling, $v_d = \sqrt{2/3}(480.0) = 391.92\text{ V}$ and $i_d = 204.12\text{ A}$—smaller by $\sqrt{2/3}$ so $\frac{3}{2} v_d i_d = 120.0\text{ kW}$ identically.)
3. **GFM droop frequency shift ($f_0 = 60.00\text{ Hz}$, $P_0 = 0$, $m_p = 0.0040\text{ Hz/kW}$ at $P = 120.0\text{ kW}$):**
   $$f = 60.00 - 0.0040(120.0) = 59.52\text{ Hz}.$$

## 5. Model Breakdown & Engineering Confounders

- **Low-voltage resistive ($R \gg X$) feeder droop coupling:** Standard $P\text{--}f$ and $Q\text{--}V$ droop assumes inductive tie lines ($X \gg R$). On resistive LV microgrid cables, active power shifts voltage while reactive power shifts phase angle, degrading sharing unless controllers insert inductive virtual output impedance $Z_v = j\omega L_v$.
- **Reactive power sharing error from unequal feeder impedances:** While frequency $f$ is globally uniform in steady state (enforcing exact $P$ sharing), local terminal voltages $V_k$ differ across line drops, causing unequal $Q_k$ sharing under $V\text{--}Q$ droop without secondary supervisory restoration.
- **$LCL$ filter resonance and digital control delay:** Output $LCL$ filters introduce an undamped resonant peak $\omega_{\text{res}} = \sqrt{(L_1 + L_2)/(L_1 L_2 C_f)}$ that interacts with PWM computation/sampling lag ($1.5 T_{\text{sw}}$), requiring passive or active capacitor-current damping.
- **Fault current saturation:** Unlike synchronous machines, VSI semiconductors cannot survive $6\text{–}10\text{ pu}$ fault surges; current-limit foldback clips output to $\sim 1.2\text{ pu}$, altering fault behavior and GFM angle stability during grid short circuits.

All values are synthetic teaching inputs with no IEEE 1547 interconnection compliance, electrical licensing, anti-islanding relay design, or firmware tuning recipe.
