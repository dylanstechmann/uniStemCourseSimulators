# Asynchronous Serial Communication: UART Framing, Baud-Rate Tolerance, and Clock Drift

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Asynchronous Start-Stop Framing and Payload Goodput

Unlike synchronous buses that transmit a dedicated clock wire, a Universal Asynchronous Receiver/Transmitter (UART) exchanges bit streams over a single data wire per direction (`TX`, `RX`) using mutually agreed bit duration $T_b = 1 / f_{\text{baud}}$. An idle line sits logic HIGH (`1`). A frame begins with a `1`-bit LOW (`0`) **start bit**, followed by $D \in \{7, 8\}$ data bits (LSB first), $P \in \{0, 1\}$ optional parity bit, and $S \in \{1, 1.5, 2\}$ HIGH (`1`) **stop bits**. Total bit slots per frame are $N_{\text{frame}} = 1 + D + P + S$, giving payload **goodput efficiency** and maximum byte rate:

$$\eta_{\text{uart}} = \frac{D}{1 + D + P + S}, \qquad R_{\text{byte}} = \frac{f_{\text{baud}}}{N_{\text{frame}}}.$$

In standard `8N1` framing ($D=8, P=0, S=1$), each byte requires $10$ bit times ($\eta = 80\%$), so a $115{,}200\text{ bps}$ link delivers at most $11{,}520\text{ B/s}$ continuously; `8E1` ($11$ bits) delivers $72.73\%$ goodput.

## 2. Fractional Baud-Rate Generation and Clock-Error Accumulation

Microcontroller UART peripherals synthesize $f_{\text{baud}}$ from an integer or fractional divider on peripheral clock $f_{\text{pclk}}$ with oversampling factor $M_{\text{os}} \in \{8, 16\}$:

$$f_{\text{baud,actual}} = \frac{f_{\text{pclk}}}{M_{\text{os}} \cdot \text{DIV}}, \qquad \delta_{\text{gen}} = \frac{f_{\text{baud,actual}} - f_{\text{baud,nom}}}{f_{\text{baud,nom}}}.$$

Suppose the transmitter clock runs fast by $+\delta_T$ and the receiver clock runs slow by $-\delta_R$, creating worst-case combined relative baud mismatch $\delta_{\text{tot}} = |\delta_T| + |\delta_R|$. The receiver detects the falling edge of the start bit and schedules its sample strobes at nominal half-bit offsets $(k + 0.5)\,T_b$ for $k = 0, 1, \dots, N_{\text{last}}$, where $N_{\text{last}} = D + P + 0.5$ is the nominal center of the **first stop bit** (e.g., bit index `9.5` for `8N1`, `10.5` for `8E1`). Because the receiver never re-synchronizes mid-frame unless intermediate transitions occur (and worst-case `0x00` or `0xFF` bytes have none), phase error accumulates linearly across the frame:

$$\Delta t_{\text{drift}} = N_{\text{last}} \cdot T_b \cdot \delta_{\text{tot}}.$$

To sample reliably inside the stop bit (even with a small start-edge quantization offset of $\pm 1 / M_{\text{os}}$ bit times), the accumulated drift must remain strictly less than half a bit period minus edge quantization:

$$N_{\text{last}} \cdot \delta_{\text{tot}} + \frac{1}{M_{\text{os}}} < 0.5 \quad \Longrightarrow \quad \delta_{\text{tot,max}} = \frac{0.5 - 1/M_{\text{os}}}{N_{\text{last}}}.$$

For `8N1` ($N_{\text{last}} = 9.5$) with $16\times$ oversampling ($1/16 = 0.0625$), theoretical maximum total mismatch is $(0.5 - 0.0625)/9.5 = 4.605\%$, meaning each side is typically budgeted to $\le \pm 2.0\%$ (or $\le \pm 1.5\%$ when allowing transceiver slew asymmetry). This immediately explains why uncalibrated internal RC oscillators ($\pm 2\%\text{ to }\pm 3\%$ over temperature) occasionally corrupt `115200` baud UART frames while quartz crystals ($\pm 50\text{ ppm} = 0.005\%$) stay well inside margin.

## 3. First-Principles Derivation

### A. Asynchronous Bit-Sampling Center-Margin and Cumulative Clock-Drift Bound

Consider a UART frame of $N_{\text{bits}} = 1 + D + P + 1$ bit intervals extending from the start-bit falling edge ($t = 0$) through the end of the **first stop bit** (for `8N1`, $N_{\text{bits}} = 10$; for `8E1`, $N_{\text{bits}} = 11$). Let the transmitter emit bits of exact period $T_{\text{tx}} = 1 / f_{\text{tx}}$ while the receiver's local oversampling clock ticks at period $T_{\text{os}} = T_{\text{rx}} / M_{\text{os}}$ (with nominal bit period $T_{\text{rx}} = 1 / f_{\text{rx}}$). Define the signed fractional frequency mismatch $\frac{\Delta f}{f} = \frac{f_{\text{rx}} - f_{\text{tx}}}{f_{\text{tx}}}$, so $T_{\text{rx}} = T_{\text{tx}} / (1 + \Delta f / f) \approx T_{\text{tx}}(1 - \Delta f / f)$.

Because the receiver samples the `RX` pin only on rising edges of its asynchronous oversampling clock (period $T_{\text{rx}} / M_{\text{os}}$), a start-bit falling edge arriving at $t = 0$ is first observed at $t_{\text{det}} \in [0,\; \delta_{\text{edge}} T_{\text{rx}}]$, where the start-edge quantization uncertainty is $\delta_{\text{edge}} = 1 / M_{\text{os}}$ bit times (and if 3-sample majority voting around the bit center shifts the effective strobe aperture by $\pm 1$ oversample tick, $\delta_{\text{edge}}$ increases to $3 / (2 M_{\text{os}})$ or $2 / M_{\text{os}}$ depending on hardware voter layout). From $t_{\text{det}}$, the receiver counts $M_{\text{os}} / 2$ ticks to verify the start bit and then steps by $M_{\text{os}}$ ticks per bit, placing its $k$-th sample ($k = 0$ for start, $k = 1,\dots,D+P$ for payload/parity, $k = N_{\text{bits}} - 1$ for the first stop bit) at elapsed wall-clock time:

$$t_{\text{samp}}(k) = t_{\text{det}} + \left(k + \frac{1}{2}\right) T_{\text{rx}}.$$

Meanwhile, the true transmitter stop bit occupies the half-open time interval $\left[(N_{\text{bits}} - 1) T_{\text{tx}},\; N_{\text{bits}} T_{\text{tx}}\right)$ centered at $(N_{\text{bits}} - 0.5) T_{\text{tx}}$. Correct reception of the final stop bit (and every preceding data bit, since error grows monotonically with $k$) requires the receiver's stop-bit strobe $t_{\text{samp}}(N_{\text{bits}} - 1)$ to stay strictly inside that interval for **both** extreme detection delays $t_{\text{det}} \in [0,\, \delta_{\text{edge}} T_{\text{rx}}]$:

1. **Fast-Receiver Corner ($T_{\text{rx}} < T_{\text{tx}}$, worst case $t_{\text{det}} = 0$):** Strobe must not cross early into the final data/parity bit:
   $$\left(N_{\text{bits}} - 0.5\right) T_{\text{rx}} > (N_{\text{bits}} - 1) T_{\text{tx}} \implies \frac{T_{\text{tx}} - T_{\text{rx}}}{T_{\text{tx}}} < \frac{0.5}{N_{\text{bits}} - 0.5}.$$
2. **Slow-Receiver Corner ($T_{\text{rx}} > T_{\text{tx}}$, worst case $t_{\text{det}} = \delta_{\text{edge}} T_{\text{rx}}$):** Strobe must not drift past the trailing edge of the stop bit (into the next frame's start bit in back-to-back streaming):
   $$\left(N_{\text{bits}} - 0.5 + \delta_{\text{edge}}\right) T_{\text{rx}} < N_{\text{bits}} T_{\text{tx}} \implies \frac{T_{\text{rx}} - T_{\text{tx}}}{T_{\text{tx}}} < \frac{0.5 - \delta_{\text{edge}}}{N_{\text{bits}} - 0.5 + \delta_{\text{edge}}}.$$

In the symmetric linearized worst-case form (counting worst-case start-edge quantization $\delta_{\text{edge}}$ against the $\pm 0.5$-bit half-window at the stop-bit center $N_{\text{last}} = N_{\text{bits}} - 0.5$), both fast and slow corners unify into the fundamental cumulative clock-drift tolerance bound:

$$\left|\frac{\Delta f}{f}\right| < \frac{0.5 - \delta_{\text{edge}}}{N_{\text{bits}} - 0.5}.$$

Notice how $N_{\text{bits}}$ directly trades framing metadata for clock robustness: adding a parity bit (`8N1` $\to$ `8E1`) increases $N_{\text{bits}} - 0.5$ from $9.5$ to $10.5$, tightening maximum drift from $4.605\%$ to $4.167\%$ at $16\times$ oversampling, while dropping oversampling from $16\times$ ($\delta_{\text{edge}} = 0.0625$) to $8\times$ ($\delta_{\text{edge}} = 0.125$) to reach higher baud rates shrinks the `8E1` tolerance further to $0.375 / 10.5 = 3.571\%$.

### B. Baud-Divisor Quantization Error vs. Framing-Error Mechanism

A UART baud-rate register (`BRR`) stores a fixed-point divisor $\text{DIV} = I + F / M_{\text{frac}}$, where $M_{\text{frac}} = 1$ for an integer-only divider and $M_{\text{frac}} = 16$ for a 4-bit fractional mantissa/fraction generator (or $M_{\text{frac}} = 8$ in $8\times$ oversampling mode). Given ideal real divisor $\text{DIV}_{\text{ideal}} = f_{\text{pclk}} / (M_{\text{os}} f_{\text{baud,nom}})$, rounding to the nearest representable grid point introduces divisor rounding error $|\Delta \text{DIV}| \le \frac{1}{2 M_{\text{frac}}}$. Differentiating $f_{\text{baud}} = f_{\text{pclk}} / (M_{\text{os}} \text{DIV})$ yields the systematic baud-divisor quantization bound:

$$\left|\delta_{\text{div}}\right| = \left|\frac{f_{\text{baud,actual}} - f_{\text{baud,nom}}}{f_{\text{baud,nom}}}\right| = \frac{|\Delta \text{DIV}|}{\text{DIV}} \le \frac{1}{2\,M_{\text{frac}}\,\text{DIV}}.$$

Because systematic divider error $\delta_{\text{div}}$ consumes the exact same phase budget as physical crystal/RC oscillator drift $\delta_{\text{osc}}$, the remaining allowable oscillator mismatch shrinks linearly to:

$$\left|\delta_{\text{osc,T}}\right| + \left|\delta_{\text{osc,R}}\right| < \frac{0.5 - \delta_{\text{edge}}}{N_{\text{bits}} - 0.5} - \left|\delta_{\text{div,T}}\right| - \left|\delta_{\text{div,R}}\right|.$$

When this inequality is violated, the failure signature depends on the sign of clock skew and the payload pattern:
- **Framing Error (`FE` flag set):** If the receiver samples the stop-bit slot while the line is still LOW—either because the RX clock ran too fast on payload `0x00` (pulling the stop-bit sample backward into the `0` MSB) or because the RX clock ran too slow during continuous back-to-back transmission (pushing the stop-bit sample forward into the next byte's `0` start bit)—hardware asserts `FE`.
- **Silent Data Corruption (No `FE` Flag):** On payload `0xFF` (all `1` bits) with a fast receiver, the stop-bit strobe falls backward into a `1` data bit, so hardware sees a valid HIGH stop bit and raises *no* framing error even when earlier bit slots were misaligned! Adding a second stop bit (`8N2`, $S = 2$) does not change $N_{\text{bits}} - 0.5$ for the first stop bit, but gives a slow receiver a full extra bit period of idle HIGH recovery time before the next start edge, eliminating cumulative inter-frame phase walk.

## 4. Quantitative Scaling & Regime Comparison

| UART Configuration / Clock Regime | Oversampling $\delta_{\text{edge}}$ | Stop Center $N_{\text{bits}} - 0.5$ | Max Total Drift $\delta_{\text{tot,max}}$ | Practical Engineering Consequence |
| --- | --- | --- | --- | --- |
| `8N1`, $16\times$ oversampling, fractional `BRR` | $1/16 = 0.0625$ | $9.5$ bits | $4.605\%$ | Tolerates $\pm 2\%$ RC on one side if peer uses crystal |
| `8E1`, $16\times$ oversampling, fractional `BRR` | $1/16 = 0.0625$ | $10.5$ bits | $4.167\%$ | Parity adds error detection at cost of $-0.44\%$ drift margin |
| `8N1`, $8\times$ oversampling (high-speed mode) | $1/8 = 0.1250$ | $9.5$ bits | $3.947\%$ | Doubles max baud from same $f_{\text{pclk}}$; lowers noise immunity |
| `8E1`, $8\times$ oversampling, integer `DIV` | $1/8 = 0.1250$ | $10.5$ bits | $3.571\% - |\delta_{\text{div}}|$ | Small integer `DIV` can consume $>1\text{–}3\%$ of the entire budget |
| `8N2` back-to-back streaming ($S = 2$) | $1/M_{\text{os}}$ | $9.5$ bits (1st stop) | Same per frame; $+1\text{ bit}$ inter-frame guard | Prevents slow-RX phase walk from sliding into next start bit |

## 5. Worked Example: Synthetic UART Divider Error and Drift Margin

A synthetic node clocked by an RC oscillator at $f_{\text{pclk}} = 16.00\text{ MHz}$ ($\pm 1.80\%$ thermal drift) uses an integer-only $16\times$ oversampling UART divider to target $115{,}200\text{ bps}$ with `8N1` framing ($N_{\text{last}} = 9.5$) against a crystal-accurate host ($\pm 50\text{ ppm} = 0.005\%$).

1. **Integer Divider Quantization:** Ideal divider $\text{DIV}_{\text{ideal}} = \frac{16{,}000{,}000}{16 \times 115{,}200} = 8.6806$. Rounding to the nearest integer $\text{DIV} = 9$ yields $f_{\text{baud,actual}} = \frac{16{,}000{,}000}{16 \times 9} = 111{,}111.1\text{ bps}$, a systematic divider error of $-3.549\%$.
2. **Worst-Case Combined Mismatch:** Adding the $-1.80\%$ RC slow-corner drift and $+0.005\%$ host tolerance gives $\delta_{\text{tot}} \approx 3.549\% + 1.80\% + 0.005\% = 5.354\%$, exceeding the $4.605\%$ `8N1` ceiling!
3. **Remediation:** Enabling fractional divider `8.6875` (`8 + 11/16`) cuts systematic divider error to $+0.080\%$, dropping worst-case total mismatch to $1.885\% < 4.605\%$ and restoring safe communication.

## 6. Model Breakdown & Hardware/Timing Confounders

1. **Transceiver Slew-Rate Asymmetry and Pulse-Width Distortion:** Optocouplers, level shifters, and RS-232/RS-485 transceivers often exhibit unequal rise versus fall propagation delays ($t_{pLH} \ne t_{pHL}$). That asymmetry shrinks every LOW pulse relative to HIGH pulses (duty-cycle distortion $\delta_{\text{skew}}$), directly subtracting from the $0.5 - \delta_{\text{edge}}$ sampling window before any clock drift occurs.
2. **Continuous Back-to-Back Streaming Without Inter-Byte Idle Gaps:** If a slow transmitter sends frames continuously with zero idle time and a slightly slower receiver finishes sampling the stop bit slightly *after* the next start bit's falling edge, the receiver misses the next start edge completely and locks onto a subsequent `1 -> 0` payload transition, corrupting an entire burst of frames until an idle gap restores alignment.
3. **3-Sample Majority Voter Aperture Shrinkage:** Many MCU UARTs sample at ticks `7, 8, 9` out of `16` and take a majority vote to reject single-tick EMI spikes; while improving noise immunity, this widens the required clean-eye interval by $\pm 1/16$ bit time, reducing effective drift tolerance compared to an ideal point strobe.
4. **RX Overrun (`ORE`) Masked as Framing Corruption:** Without DMA or hardware FIFO flow control (`RTS`/`CTS`), a single delayed ISR exceeding one byte time ($86.8\text{ }\mu\text{s}$ at `115200` `8N1`) drops incoming bytes and can stall the entire UART peripheral on MCUs whose `ORE` flag blocks subsequent RX interrupts until explicitly cleared.

The half-bit stop-sample bound assumes negligible transceiver duty-cycle distortion and noise-free threshold crossings; half-duplex RS-485 bus arbitration and industrial functional-safety fieldbus certifications (ISO 26262 / DO-178C) are outside this synthetic physical-layer model.
