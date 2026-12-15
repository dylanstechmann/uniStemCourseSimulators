# Synchronous and Wired-AND Buses: SPI Timing Margins and I2C Open-Drain Pull-Ups

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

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

## 3. Worked Example: Synthetic SPI Ceiling and I2C Pull-Up Window

First, consider a synthetic SPI slave with $t_{\text{co,slave}} = 14.0\text{ ns}$, master setup $t_{\text{su,master}} = 4.0\text{ ns}$, one-way trace propagation delay $t_{\text{prop}} = 1.5\text{ ns}$, and clock skew $t_{\text{skew}} = 1.0\text{ ns}$ using half-cycle capture:
- Required half-period: $T_{\text{sclk}}/2 \ge 2(1.5) + 14.0 + 4.0 + 1.0 = 22.0\text{ ns}$, so $T_{\text{sclk,min}} = 44.0\text{ ns}$ and $f_{\text{sclk,max}} = \frac{1}{44.0 \times 10^{-9}} = 22.73\text{ MHz}$.

Second, consider a $3.30\text{ V}$ I2C Fast-Mode ($400\text{ kHz}$, $t_{r,\max} = 300\text{ ns}$) bus with $C_{\text{bus}} = 150\text{ pF}$, $V_{OL,\max} = 0.40\text{ V}$, and $I_{OL,\max} = 3.00\text{ mA}$:
1. **Minimum Resistor:** $R_{p,\min} = \frac{3.30 - 0.40}{0.00300} = 966.7\text{ }\Omega$.
2. **Maximum Resistor:** $R_{p,\max} = \frac{300 \times 10^{-9}}{0.8473 \times 150 \times 10^{-12}} = 2360.4\text{ }\Omega$.
3. **Standard Value Check:** Choosing $R_p = 1.80\text{ k}\Omega$ sits inside $[966.7, 2360.4]\text{ }\Omega$, yielding $t_r = 0.8473 \times 1800 \times 150\times 10^{-12} = 228.8\text{ ns} \le 300\text{ ns}$ and $I_{OL} = 2.90 / 1800 = 1.61\text{ mA} \le 3.00\text{ mA}$.

## 4. Model Assumptions and Scope Boundaries

The $0.8473\,R_p C_{\text{bus}}$ equation models the bus as a lumped single-pole RC node with ideal zero-resistance driver release and symmetric $0.3\,V_{DD}\text{–}0.7\,V_{DD}$ logic thresholds; transmission-line reflections on long un-terminated stubs and ESD/hot-swap surge protection are excluded.
