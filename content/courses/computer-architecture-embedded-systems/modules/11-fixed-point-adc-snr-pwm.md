# Fixed-Point Q-Format Arithmetic, ADC Quantization SNR, and Timer PWM Resolution

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Signed Two's-Complement $Q_{m.n}$ Fixed-Point Representation

Low-power microcontrollers without hardware double-precision FPUs execute fast, deterministic signal processing using integer ALUs via **fixed-point $Q_{m.n}$ arithmetic**. A signed $W$-bit two's-complement integer stores $1$ sign bit, $m$ integer magnitude bits, and $n$ fractional bits ($W = 1 + m + n$). Any stored raw integer $k \in [-2^{W-1}, 2^{W-1}-1]$ represents the real value:

$$x = k \cdot 2^{-n}, \qquad \Delta = 2^{-n}, \qquad x \in \left[-2^m,\; 2^m - 2^{-n}\right].$$

For classic `16-bit` **$Q_{1.14}$** (1 sign, 1 integer, 14 fractional bits), $\Delta = 2^{-14} \approx 6.1035 \times 10^{-5}$ and range is $[-2.0, +1.999939]$. For **$Q_{0.15}$** (often written `Q15`, 1 sign + 15 fractional bits), $\Delta = 2^{-15} \approx 3.0518 \times 10^{-5}$ and range is $[-1.0, +1.0 - 2^{-15}]$.

**Arithmetic rules and hazards:**
- **Addition/subtraction:** Operands must share the same $n$ (fractional scaling). Two's-complement addition can overflow $[-2^m, 2^m - 2^{-n}]$; **wraparound** flips a large positive value to negative (catastrophic in feedback loops), whereas **saturating arithmetic** clamps to the nearest bound.
- **Multiplication:** Multiplying $Q_{m_1.n_1} \times Q_{m_2.n_2}$ produces a $(W_1+W_2)$-bit intermediate with $n_1 + n_2$ fractional bits. Re-aligning back to $Q_{m.n}$ requires an arithmetic right shift by $n_1 + n_2 - n$ bits (adding a half-LSB constant $2^{s-1}$ before shifting avoids negative truncation bias!). Note the classic `Q15 * Q15` corner case: $(-1.0) \times (-1.0) = +1.0$, which exceeds $+1.0 - 2^{-15}$ and requires saturation!

## 2. Ideal ADC Quantization Noise and Effective Number of Bits (ENOB)

An ideal $N$-bit Analog-to-Digital Converter (ADC) spanning full-scale voltage range $V_{\text{FS}}$ (or unipolar $[0, V_{\text{ref}}]$) divides voltage into $2^N$ discrete codes of Least-Significant Bit step size:

$$q = \frac{V_{\text{FS}}}{2^N}.$$

Assuming uniform quantization error $e \in [-q/2, +q/2]$ uncorrelated with the input signal, the quantization noise variance is $\sigma_q^2 = q^2 / 12$, giving RMS quantization noise voltage:

$$V_{q,\text{rms}} = \frac{q}{\sqrt{12}}.$$

For a full-scale sine wave of peak-to-peak amplitude $V_{\text{FS}} = 2 A$ ($V_{\text{sig,rms}} = V_{\text{FS}} / (2\sqrt{2})$), the ideal Signal-to-Quantization-Noise Ratio (SQNR) in decibels is:

$$\text{SNR}_{\text{ideal}} = 20 \log_{10}\!\left(\frac{V_{\text{FS}}/(2\sqrt{2})}{q/\sqrt{12}}\right) = 20 \log_{10}\!\left(2^N \sqrt{\frac{3}{2}}\right) \approx 6.02 N + 1.76\text{ dB}.$$

Real ADCs suffer thermal noise, clock jitter, and harmonic distortion, quantified by measured Signal-to-Noise-and-Distortion ($\text{SINAD}_{\text{dB}}$). Inverting the ideal formula gives the **Effective Number of Bits (ENOB)**:

$$\text{ENOB} = \frac{\text{SINAD}_{\text{dB}} - 1.76}{6.02}.$$

## 3. Hardware Timer PWM Frequency vs. Duty-Cycle Resolution

Microcontrollers synthesize analog-like control effort via **Pulse-Width Modulation (PWM)** using an integer up-counter clocked at timer frequency $f_{\text{tim}}$. The counter wraps from `0` through Auto-Reload Register $\text{ARR}$ ($\text{ARR} + 1$ counts per period), setting PWM carrier frequency $f_{\text{PWM}}$ and duty-cycle bit resolution $B_{\text{PWM}}$:

$$f_{\text{PWM}} = \frac{f_{\text{tim}}}{\text{ARR} + 1}, \qquad B_{\text{PWM}} = \log_2(\text{ARR} + 1)\text{ bits}.$$

Notice the strict conservation trade-off: for a fixed timer clock $f_{\text{tim}}$, raising $f_{\text{PWM}}$ forces smaller $\text{ARR} + 1$, which **reduces** duty-cycle resolution $B_{\text{PWM}}$! For instance, at $f_{\text{tim}} = 64.0\text{ MHz}$, demanding a $250.0\text{ kHz}$ PWM carrier limits $\text{ARR} + 1 = 256$ counts ($8.0\text{ bits}$ of duty resolution, $0.391\%$ step).

## 4. Worked Example: Synthetic Mixed-Signal Interface `SigNode-Q11`

Consider `SigNode-Q11` pairing a `12-bit` unipolar ADC ($V_{\text{ref}} = 3.30\text{ V}$) with a `Q3.12` fixed-point scaling path and a hardware PWM timer driven at $f_{\text{tim}} = 72.0\text{ MHz}$ with $\text{ARR} = 1799$.

1. **Q3.12 step size and range:** With $n = 12$ fractional bits, $\Delta = 2^{-12} = 1 / 4096 = 0.00024414$, and representable range is $[-8.0,\; 8.0 - 2^{-12}]$.
2. **ADC LSB and ideal SNR:**
   $$q = \frac{3.30\text{ V}}{4096} = 8.0566 \times 10^{-4}\text{ V} = 0.8057\text{ mV}, \qquad V_{q,\text{rms}} = \frac{0.8057}{\sqrt{12}} = 0.2326\text{ mV},$$
   $$\text{SNR}_{\text{ideal}} = 6.02(12) + 1.76 = 74.00\text{ dB}.$$
   If bench characterization (simulated) measures $\text{SINAD} = 64.97\text{ dB}$, then $\text{ENOB} = (64.97 - 1.76) / 6.02 = 10.50\text{ bits}$.
3. **PWM carrier frequency and resolution:** With $\text{ARR} + 1 = 1800$ counts:
   $$f_{\text{PWM}} = \frac{72.0\text{ MHz}}{1800} = 40.0\text{ kHz}, \qquad B_{\text{PWM}} = \log_2(1800) = 10.814\text{ bits}.$$

## 5. Model Assumptions and Non-Operational Boundaries

Quantization SNR assumes a full-scale coherent sine input spanning all $2^N$ codes without clipping, zero DNL/INL missing codes, and white quantization noise. Fixed-point models assume deterministic rounding/saturation modes. Analog anti-aliasing filter component values, MOSFET gate drivers, and power-stage PCB schematics are excluded.
