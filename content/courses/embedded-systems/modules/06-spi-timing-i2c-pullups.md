# Synchronous and Wired-AND Buses: SPI Timing Margins and I2C Open-Drain Pull-Ups

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. SPI Full-Duplex Timing Budget and Round-Trip SCLK Ceiling

The Serial Peripheral Interface (SPI) uses push-pull drivers (`SCLK`, `MOSI`, `MISO`, active-low `CS_n`) with clock polarity `CPOL` and phase `CPHA` selecting which edge launches versus latches data. On the master's receive (`MISO`) path, a round-trip timing hazard limits maximum SCLK frequency: the master launches an `SCLK` edge, the clock traverses trace propagation delay $t_{\text{prop}}$ to the slave, the slave updates `MISO` after its clock-to-output delay $t_{\text{co,slave}}$, and `MISO` returns across $t_{\text{prop}}$ to meet the master's setup time $t_{\text{su,master}}$ before the *latching* clock edge.

In standard opposite-edge SPI (`CPHA = 0`: launch on falling edge, latch on rising edge—or half-period launch/latch), only **half** a clock period $T_{\text{sclk}}/2$ separates launch and sample:

$$\frac{T_{\text{sclk}}}{2} \ge 2\,t_{\text{prop}} + t_{\text{co,slave}} + t_{\text{su,master}} + t_{\text{skew}} \quad \Longrightarrow \quad f_{\text{sclk,max}} = \frac{1}{2\,(2\,t_{\text{prop}} + t_{\text{co,slave}} + t_{\text{su,master}} + t_{\text{skew}})}.$$

Separately, hold timing requires $t_{\text{hold,master}} \le 2\,t_{\text{prop}} + t_{\text{co,min,slave}} - t_{\text{skew}}$, which push-pull short PCB traces almost always satisfy unless large clock skew delays the latching clock relative to `MISO`.

## 2. I2C Open-Drain Pull-Up Sizing: Rise-Time Ceiling vs. Sink-Current Floor

Unlike push-pull SPI, the Inter-Integrated Circuit (I2C) bus uses **open-drain (wired-AND)** drivers on `SDA` and `SCL`: devices only pull the line LOW (`0`), while external pull-up resistors $R_p$ charge total bus capacitance $C_{\text{bus}}$ (sum of pin, trace, and connector capacitances) toward $V_{DD}$ (`1`). This creates a tight two-sided resistor window $[R_{p,\min}, R_{p,\max}]$:

1. **Lower Bound ($R_{p,\min}$, DC Sink-Current Limit):** When a device pulls the bus LOW against $R_p$, its output transistor must sink $I_{OL} = (V_{DD} - V_{OL,\max}) / R_p$ without rising above maximum valid logic-low voltage $V_{OL,\max}$ (typically $0.4\text{ V}$ for $V_{DD} \ge 2\text{ V}$, and $I_{OL,\max} = 3\text{ mA}$ in Fast Mode):
   $$R_{p,\min} = \frac{V_{DD} - V_{OL,\max}}{I_{OL,\max}}.$$
2. **Upper Bound ($R_{p,\max}$, RC Rise-Time Limit):** Charging an RC network from $V_{IL,\max} = 0.3\,V_{DD}$ to $V_{IH,\min} = 0.7\,V_{DD}$ spans $\ln(0.7 / 0.3) = \ln(7/3) \approx 0.84730$ time constants:
   $$t_r = 0.8473\,R_p\,C_{\text{bus}} \le t_{r,\max} \quad \Longrightarrow \quad R_{p,\max} = \frac{t_{r,\max}}{0.8473\,C_{\text{bus}}}.$$

In I2C Standard Mode ($100\text{ kHz}$), $t_{r,\max} = 1000\text{ ns}$; in Fast Mode ($400\text{ kHz}$), $t_{r,\max} = 300\text{ ns}$. If $C_{\text{bus}}$ grows too large (e.g., long cable harnesses), $R_{p,\max}$ can drop below $R_{p,\min}$, rendering passive pull-ups infeasible without an active current-source pull-up or bus repeater. Furthermore, each 7-bit I2C byte requires 9 clock ticks (8 data + 1 ACK/NACK) plus START, address byte, register pointer, repeated-START, and STOP framing, reducing payload throughput well below raw $400\text{ kbps}$.

## 3. First-Principles Derivation

### A. SPI Full-Duplex Setup and Hold Round-Trip Timing Proof

Trace the causal signal paths on an SPI bus with clock period $T_{\text{clk}}$ and symmetric $50\%$ duty cycle (or minimum high/low phase $T_{\text{phase}} = \min(T_{\text{high}}, T_{\text{low}}) \le T_{\text{clk}}/2$). On the **master-transmit (`MOSI`) path**, both `SCLK` and `MOSI` travel co-directionally from master to slave along matched traces of propagation delay $t_{\text{prop}}$. Consequently, trace flight time cancels to first order, leaving only differential trace skew $\Delta t_{\text{trace}}$:

$$\frac{T_{\text{clk}}}{2} \ge t_{\text{co,master}} + t_{\text{su,slave}} + |\Delta t_{\text{trace}}| + t_{\text{skew}}.$$

On the **master-receive (`MISO`) path**, however, `SCLK` travels *outbound* from master to slave ($+t_{\text{prop}}$) and `MISO` returns *inbound* from slave to master ($+t_{\text{prop}}$), so flight times **add rather than cancel**. Suppose the master emits the launch edge of `SCLK` at $t = 0$. The sequence of physical events is:
1. Launch edge arrives at the slave `SCLK` pin at $t_1 = t_{\text{prop}}$.
2. Slave output flip-flop drives valid `MISO` data onto the bus at $t_2 = t_{\text{prop}} + t_{\text{co,slave}}$.
3. Valid `MISO` data reaches the master input flip-flop at $t_3 = 2\,t_{\text{prop}} + t_{\text{co,slave}}$.
4. The master's next opposite-edge sampling strobe fires at $t_{\text{latch}} = T_{\text{clk}}/2 - t_{\text{skew}}$ (accounting for worst-case clock-duty distortion and internal pin-to-register skew $t_{\text{skew}}$).

Enforcing the master flip-flop setup margin $t_{\text{latch}} - t_3 \ge t_{\text{su,master}}$ proves the exact half-cycle round-trip timing budget:

$$\frac{T_{\text{clk}}}{2} \ge t_{\text{co,slave}} + t_{\text{su,master}} + 2\,t_{\text{prop}} + t_{\text{skew}}.$$

Simultaneously, to prevent the *next* launch edge from corrupting data before the master's hold window closes, the earliest possible change on `MISO` ($2\,t_{\text{prop,min}} + t_{\text{co,min,slave}}$) must occur after $t_{\text{hold,master}} + t_{\text{skew}}$:

$$2\,t_{\text{prop,min}} + t_{\text{co,min,slave}} \ge t_{\text{hold,master}} + t_{\text{skew}}.$$

Because `MISO` adds $2\,t_{\text{prop}}$ directly against $T_{\text{clk}}/2$, long ribbon cables or digital isolators ($t_{\text{iso}} \approx 10\text{–}30\text{ ns}$ each way, doubling to $2 t_{\text{iso}}$ in the round-trip budget!) rapidly throttle standard SPI from $40\text{ MHz}$ down to $< 8\text{ MHz}$. High-speed SPI masters overcome the half-cycle barrier by delaying the internal `MISO` capture clock by half a cycle (full-cycle capture, replacing $T_{\text{clk}}/2$ with $T_{\text{clk}}$) or routing a slave-returned strobe (`DQS`) co-directionally with `MISO`.

### B. I2C Open-Drain RC Rise-Time Integral and Capacitance-Collapse Ceiling

Model an open-drain I2C line (`SDA` or `SCL`) immediately after all open-drain N-MOSFET drivers release at $t = 0$ from $v(0) = 0$. Treating the bus as a lumped capacitance $C_{\text{bus}}$ pulled to supply rail $V_{DD}$ through external resistor $R_p$, Kirchhoff's Current Law yields the first-order linear ODE:

$$C_{\text{bus}} \frac{dv}{dt} = \frac{V_{DD} - v(t)}{R_p} \quad \Longrightarrow \quad v(t) = V_{DD}\left(1 - e^{-t / (R_p C_{\text{bus}})}\right).$$

The I2C specification defines rise time $t_r$ between the maximum logic-LOW threshold $V_{IL,\max} = 0.3\,V_{DD}$ (reached at $t_{0.3}$) and the minimum logic-HIGH threshold $V_{IH,\min} = 0.7\,V_{DD}$ (reached at $t_{0.7}$). Solving $1 - e^{-t / (R_p C_{\text{bus}})} = \alpha$ gives $t_\alpha = -R_p C_{\text{bus}} \ln(1 - \alpha)$, so subtracting $t_{0.3}$ from $t_{0.7}$ proves the exact dimensionless constant:

$$t_r = t_{0.7} - t_{0.3} = R_p C_{\text{bus}} \left[\ln\!\left(\frac{1}{1 - 0.7}\right) - \ln\!\left(\frac{1}{1 - 0.3}\right)\right] = R_p C_{\text{bus}} \ln\!\left(\frac{0.7}{0.3}\right) = R_p C_{\text{bus}} \ln\!\left(\frac{7}{3}\right).$$

Evaluating $\ln(7/3) = 0.84729786\dots \approx 0.8473$ immediately gives the rise-time resistance ceiling:

$$R_p \le R_{p,\max} = \frac{t_{r,\max}}{0.8473\,C_{\text{bus}}}.$$

In the opposite static-LOW state, an active pull-down FET holding the line at $v \le V_{OL,\max}$ must sink DC pull-up current $(V_{DD} - V_{OL,\max}) / R_p \le I_{OL,\max}$, giving the static sink-current floor $R_p \ge R_{p,\min} = (V_{DD} - V_{OL,\max}) / I_{OL,\max}$. A valid passive pull-up resistor exists **if and only if** $R_{p,\min} \le R_{p,\max}$, which proves the **passive bus-capacitance collapse ceiling**:

$$\frac{V_{DD} - V_{OL,\max}}{I_{OL,\max}} \le \frac{t_{r,\max}}{0.8473\,C_{\text{bus}}} \quad \Longrightarrow \quad C_{\text{bus,max}} = \frac{t_{r,\max}\,I_{OL,\max}}{0.8473\,(V_{DD} - V_{OL,\max})}.$$

At $V_{DD} = 3.30\text{ V}$, $V_{OL,\max} = 0.40\text{ V}$, $I_{OL,\max} = 3.00\text{ mA}$, and Fast-Mode $t_{r,\max} = 300\text{ ns}$, passive resistors collapse completely at $C_{\text{bus,max}} = 366.3\text{ pF}$ (even below the nominal $400\text{ pF}$ bus spec!). Above $C_{\text{bus,max}}$, no resistor value can satisfy both timing and DC logic-LOW specifications simultaneously—mandating active current-source pull-ups or buffered I2C repeaters.

## 4. Quantitative Scaling & Regime Comparison

| Serial Bus / Signaling Regime | Driver Topology | Dominant Speed / Sizing Equation | Framing Overhead (per byte) | Practical Collapse / Failure Limit |
| --- | --- | --- | --- | --- |
| Standard half-cycle SPI (`CPHA=0/1`) | Push-pull CMOS | $f_{\text{max}} = \frac{1}{2(2t_{\text{prop}} + t_{\text{co}} + t_{\text{su}} + t_{\text{skew}})}$ | $8$ clocks ($0\%$ bit overhead) | Isolators or long cables double $t_{\text{prop}}$ inside $T_{\text{clk}}/2$ |
| Delayed-capture / full-cycle SPI | Push-pull + RX delay | $f_{\text{max}} \approx \frac{1}{2t_{\text{prop}} + t_{\text{co}} + t_{\text{su}}}$ | $8$ clocks (+ turnaround dummy cycles) | Limited by hold margin and trace dispersion/reflections |
| I2C Standard Mode ($100\text{ kHz}$) | Open-drain wired-AND | $t_r = 0.8473\,R_p C_{\text{bus}} \le 1000\text{ ns}$ | $9$ clocks + addr/START/STOP | Tolerates $C_{\text{bus}} \le 400\text{ pF}$ comfortably with passive $R_p$ |
| I2C Fast Mode ($400\text{ kHz}$) | Open-drain wired-AND | $R_p \in \left[\frac{V_{DD}-V_{OL}}{I_{OL}},\, \frac{300\text{ ns}}{0.8473\,C_{\text{bus}}}\right]$ | $9$ clocks + protocol framing | Passive window closes above $C_{\text{bus,max}} = \frac{300\text{ ns}\cdot I_{OL}}{0.8473(V_{DD}-V_{OL})}$ |
| I2C Fast-Mode Plus ($1\text{ MHz}$) | High-sink open-drain ($20\text{ mA}$) | $t_r \le 120\text{ ns}$; $I_{OL,\max} = 20\text{ mA}$ | $9$ clocks + protocol framing | High static power $V_{DD}^2 / R_p$ during LOW states |

## 5. Worked Example: Synthetic SPI Ceiling and I2C Pull-Up Window

First, consider a synthetic SPI slave with $t_{\text{co,slave}} = 14.0\text{ ns}$, master setup $t_{\text{su,master}} = 4.0\text{ ns}$, one-way trace propagation delay $t_{\text{prop}} = 1.5\text{ ns}$, and clock skew $t_{\text{skew}} = 1.0\text{ ns}$ using half-cycle capture:
- Required half-period: $T_{\text{sclk}}/2 \ge 2(1.5) + 14.0 + 4.0 + 1.0 = 22.0\text{ ns}$, so $T_{\text{sclk,min}} = 44.0\text{ ns}$ and $f_{\text{sclk,max}} = \frac{1}{44.0 \times 10^{-9}} = 22.73\text{ MHz}$.

Second, consider a $3.30\text{ V}$ I2C Fast-Mode ($400\text{ kHz}$, $t_{r,\max} = 300\text{ ns}$) bus with $C_{\text{bus}} = 150\text{ pF}$, $V_{OL,\max} = 0.40\text{ V}$, and $I_{OL,\max} = 3.00\text{ mA}$:
1. **Minimum Resistor:** $R_{p,\min} = \frac{3.30 - 0.40}{0.00300} = 966.7\text{ }\Omega$.
2. **Maximum Resistor:** $R_{p,\max} = \frac{300 \times 10^{-9}}{0.8473 \times 150 \times 10^{-12}} = 2360.4\text{ }\Omega$.
3. **Standard Value Check:** Choosing $R_p = 1.80\text{ k}\Omega$ sits inside $[966.7, 2360.4]\text{ }\Omega$, yielding $t_r = 0.8473 \times 1800 \times 150\times 10^{-12} = 228.8\text{ ns} \le 300\text{ ns}$ and $I_{OL} = 2.90 / 1800 = 1.61\text{ mA} \le 3.00\text{ mA}$.

## 6. Model Breakdown & Hardware/Timing Confounders

1. **Duplicate Parallel Pull-Up Resistors Across Breakout Modules:** Connecting three off-the-shelf sensor boards that each solder a local $2.2\text{ k}\Omega$ pull-up drops net resistance to $R_{p,\text{eff}} = 733\text{ }\Omega < R_{p,\min}$, forcing weak sensor drivers above $V_{OL,\max}$ and causing intermittent NACK failures even though rise time looks crisp on an oscilloscope.
2. **SPI `SCLK` Ringing and Double-Clocking on Unterminated Traces:** Fast push-pull GPIO slew edges ($t_{\text{edge}} < 1\text{ ns}$) driving an electrically long trace ($L > v_p t_{\text{edge}} / 6$) reflect at high-impedance CMOS inputs; ringing across the logic threshold triggers phantom extra `SCLK` ticks unless a $22\text{–}47\text{ }\Omega$ source series damping resistor matches trace impedance.
3. **I2C Clock-Stretching Starvation and Stuck-Low Bus Lockup:** If the MCU resets mid-byte while a slave is pulling `SDA` LOW to transmit a `0` bit, the slave waits forever for additional `SCL` clocks and locks the entire bus; firmware recovery requires bit-banging up to `9` manual `SCL` pulses followed by a `STOP` condition before initializing the I2C peripheral.
4. **Oscilloscope Probe Loading During I2C Verification:** Attaching a passive $1\times$ probe ($80\text{–}120\text{ pF}$) instead of a $10\times$ low-capacitance probe ($10\text{–}15\text{ pF}$) artificially adds massive $C_{\text{bus}}$, distorting the measured $t_r$ and sometimes breaking a borderline Fast-Mode link solely while probed.

The $0.8473\,R_p C_{\text{bus}}$ and round-trip SPI formulas are synthetic lumped-element instructional models; transmission-line EMC qualification, hot-swap surge protection, and functional-safety bus certification (ISO 26262 / DO-178C) are outside course scope.
