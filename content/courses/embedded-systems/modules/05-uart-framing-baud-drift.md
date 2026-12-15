# Asynchronous Serial Communication: UART Framing, Baud-Rate Tolerance, and Clock Drift

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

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

## 3. Worked Example: Synthetic UART Divider Error and Drift Margin

A synthetic node clocked by an RC oscillator at $f_{\text{pclk}} = 16.00\text{ MHz}$ ($\pm 1.80\%$ thermal drift) uses an integer-only $16\times$ oversampling UART divider to target $115{,}200\text{ bps}$ with `8N1` framing ($N_{\text{last}} = 9.5$) against a crystal-accurate host ($\pm 50\text{ ppm} = 0.005\%$).

1. **Integer Divider Quantization:** Ideal divider $\text{DIV}_{\text{ideal}} = \frac{16{,}000{,}000}{16 \times 115{,}200} = 8.6806$. Rounding to the nearest integer $\text{DIV} = 9$ yields $f_{\text{baud,actual}} = \frac{16{,}000{,}000}{16 \times 9} = 111{,}111.1\text{ bps}$, a systematic divider error of $-3.549\%$.
2. **Worst-Case Combined Mismatch:** Adding the $-1.80\%$ RC slow-corner drift and $+0.005\%$ host tolerance gives $\delta_{\text{tot}} \approx 3.549\% + 1.80\% + 0.005\% = 5.354\%$, exceeding the $4.605\%$ `8N1` ceiling!
3. **Remediation:** Enabling fractional divider `8.6875` (`8 + 11/16`) cuts systematic divider error to $+0.080\%$, dropping worst-case total mismatch to $1.885\% < 4.605\%$ and restoring safe communication.

## 4. Model Assumptions and Scope Boundaries

The half-bit stop-sample bound assumes negligible RS-232/RS-485 transceiver rise/fall duty-cycle distortion and noise-free threshold crossing. Half-duplex RS-485 collision detection and industrial fieldbus safety interlocks are outside this physical-layer framing model.
