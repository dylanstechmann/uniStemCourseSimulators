# Fixed-Point Q-Format Arithmetic, ADC Quantization SNR, and Timer PWM Resolution

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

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

## 4. First-Principles Derivation

### A. First-Principles Proof of Ideal Quantization SQNR ($6.02 N + 1.76\text{ dB}$)

For a uniform mid-tread $N$-bit quantizer with LSB step $q = V_{\mathrm{FS}} / 2^N$ excited by a busy non-clipping full-scale sinusoid $v(t) = (V_{\mathrm{FS}}/2)\sin(2\pi f_{\mathrm{in}} t)$, the rounding error $e = Q(v) - v$ is modeled as uniformly distributed on $[-q/2, +q/2]$ with probability density $p(e) = 1/q$. Its mean is zero and its mean-square error (quantization noise power) is obtained by direct integration:

$$\sigma_q^2 = \int_{-q/2}^{+q/2} e^2 \cdot \frac{1}{q}\,de = \frac{1}{q} \left[\frac{e^3}{3}\right]_{-q/2}^{+q/2} = \frac{1}{3q}\left(\frac{q^3}{8} + \frac{q^3}{8}\right) = \frac{q^2}{12}.$$

The full-scale sinusoid has mean-square signal power $P_{\mathrm{sig}} = V_{\mathrm{sig,rms}}^2 = (V_{\mathrm{FS}}/2)^2 / 2 = (2^N q)^2 / 8$. Taking the power ratio in decibels yields the classic Bennett–Widrow quantization law:

$$\mathrm{SQNR}_{\mathrm{dB}} = 10 \log_{10}\!\left(\frac{P_{\mathrm{sig}}}{\sigma_q^2}\right) = 10 \log_{10}\!\left(\frac{2^{2N} q^2 / 8}{q^2 / 12}\right) = 20 N \log_{10}(2) + 10 \log_{10}(1.5) \approx 6.0206 N + 1.7609\text{ dB}.$$

Every additional ideal ADC bit improves dynamic range by $6.02\text{ dB}$ ($4\times$ noise-power reduction).

### B. Aperture-Jitter Noise Floor and Combined ENOB Ceiling

Suppose the ADC sample-and-hold switch closes with random timing jitter $\delta t$ of zero mean and RMS standard deviation $\sigma_j$. For input sinusoid $v(t) = A\sin(2\pi f_{\mathrm{in}} t)$, a small timing error induces voltage error $\delta v \approx (dv/dt)\,\delta t = 2\pi f_{\mathrm{in}} A \cos(2\pi f_{\mathrm{in}} t)\,\delta t$. Taking the time-and-ensemble mean square (using $\langle \cos^2 \rangle = 1/2$ and independence of $\delta t$) gives jitter noise variance $\sigma_{\mathrm{jit}}^2 = \frac{1}{2}(2\pi f_{\mathrm{in}} A \sigma_j)^2$. Dividing signal power $A^2 / 2$ by $\sigma_{\mathrm{jit}}^2$ yields the aperture-jitter SNR ceiling:

$$\mathrm{SNR}_{\mathrm{jit}} = 10 \log_{10}\!\left(\frac{A^2 / 2}{\frac{1}{2}(2\pi f_{\mathrm{in}} A \sigma_j)^2}\right) = -20 \log_{10}\!\left(2\pi f_{\mathrm{in}} \sigma_j\right).$$

Notice that $\mathrm{SNR}_{\mathrm{jit}}$ is independent of bit depth $N$ and falls at $-20\text{ dB/decade}$ with input frequency $f_{\mathrm{in}}$! Combining uncorrelated quantization noise power and aperture-jitter noise power in linear ratios gives total effective SNR and the combined ENOB ceiling:

$$\mathrm{SNR}_{\mathrm{tot}} = -10 \log_{10}\!\left(10^{-\mathrm{SQNR}_{\mathrm{dB}}/10} + 10^{-\mathrm{SNR}_{\mathrm{jit}}/10}\right), \qquad \mathrm{ENOB}_{\mathrm{ceil}} = \frac{\mathrm{SNR}_{\mathrm{tot}} - 1.76}{6.02}.$$

### C. Fixed-Point $Q_{m.n}$ Multiply-Accumulate (MAC) Overflow Guard-Bit Formula

Consider an $L$-tap FIR filter or dot product $y = \sum_{k=0}^{L-1} h_k x_k$ accumulating $L$ signed products, each formed by multiplying a $Q_{m_1.n_1}$ coefficient by a $Q_{m_2.n_2}$ sample. Because each product satisfies $|h_k x_k| \le 2^{m_1} \cdot 2^{m_2} = 2^{m_1 + m_2}$, the triangle inequality bounds the worst-case accumulated magnitude across all $L$ taps by:

$$|y| = \left|\sum_{k=0}^{L-1} h_k x_k\right| \le \sum_{k=0}^{L-1} |h_k x_k| \le L \cdot 2^{m_1 + m_2}.$$

To guarantee **zero intermediate accumulator overflow** regardless of input sign patterns, the accumulator must reserve extra headroom bits $g$ (guard bits) above the single-product integer width ($m_1 + m_2 + 1$ bits, including the $(-2^{m_1})(-2^{m_2}) = +2^{m_1+m_2}$ corner) satisfying $2^g \ge L$:

$$g = \left\lceil \log_2 L \right\rceil \quad \text{guard bits}, \qquad W_{\mathrm{acc,min}} = 1 + (m_1 + m_2 + 1) + \lceil \log_2 L \rceil + (n_1 + n_2).$$

For a 64-tap `Q15 × Q15` filter ($L = 64$, single product in `Q1.30`, 32 bits), $g = \lceil \log_2 64 \rceil = 6$ guard bits are required, explaining why embedded DSP cores provide 40-bit hardware MAC accumulators (`8` guard bits protecting up to $2^8 = 256$ full-scale taps).

### D. Hardware Timer PWM Resolution–Bandwidth Trade-Off

For an edge-aligned up-counter of period $K = \mathrm{ARR} + 1$ ticks clocked at $f_{\mathrm{tim}}$, eliminating $K$ between $f_{\mathrm{PWM}} = f_{\mathrm{tim}} / K$ and $B_{\mathrm{PWM}} = \log_2 K$ gives the exact **resolution–bandwidth invariant**:

$$f_{\mathrm{PWM}} \cdot 2^{B_{\mathrm{PWM}}} = f_{\mathrm{tim}} \implies B_{\mathrm{PWM}} = \log_2\!\left(\frac{f_{\mathrm{tim}}}{f_{\mathrm{PWM}}}\right).$$

Switching from edge-aligned to **center-aligned (up-down) symmetric PWM** (favored in motor drives to cancel odd switching harmonics) takes $2\,\mathrm{ARR}$ ticks per carrier period at the same $f_{\mathrm{PWM}}$, cutting distinct duty steps in half and costing exactly **1.0 bit** of duty resolution: $B_{\mathrm{center}} = B_{\mathrm{edge}} - 1$.

### E. Quantitative Scaling & Regime Comparison

| Signal-Chain Subsystem | Governing Conservation / Noise Law | Scaling Sensitivity | Primary Engineering Lever |
| --- | --- | --- | --- |
| Ideal ADC quantization | $\mathrm{SQNR} = 6.02 N + 1.76\text{ dB}$ | $+6.02\text{ dB}$ per extra bit | Oversampling ($+3.01\text{ dB}$ per $2\times$ OSR) |
| Aperture clock jitter | $\mathrm{SNR}_{\mathrm{jit}} = -20\log_{10}(2\pi f_{\mathrm{in}} \sigma_j)$ | $-20\text{ dB/dec}$ in $f_{\mathrm{in}}$ or $\sigma_j$ | Low-phase-noise dedicated crystal clock |
| Fixed-point $L$-tap MAC | $g = \lceil \log_2 L \rceil$ guard bits | $+1$ guard bit per $2\times$ taps | 40/64-bit accumulator + saturating rounding |
| Timer PWM generation | $f_{\mathrm{PWM}} \cdot 2^{B_{\mathrm{PWM}}} = f_{\mathrm{tim}}$ | $-1\text{ bit}$ per $2\times f_{\mathrm{PWM}}$ or center-mode | Higher timer PLL clock or dithering |

## 5. Worked Example: Synthetic Mixed-Signal Interface `SigNode-Q11`

Consider `SigNode-Q11` pairing a `12-bit` unipolar ADC ($V_{\text{ref}} = 3.30\text{ V}$) with a `Q3.12` fixed-point scaling path and a hardware PWM timer driven at $f_{\text{tim}} = 72.0\text{ MHz}$ with $\text{ARR} = 1799$.

1. **Q3.12 step size and range:** With $n = 12$ fractional bits, $\Delta = 2^{-12} = 1 / 4096 = 0.00024414$, and representable range is $[-8.0,\; 8.0 - 2^{-12}]$.
2. **ADC LSB and ideal SNR:**
   $$q = \frac{3.30\text{ V}}{4096} = 8.0566 \times 10^{-4}\text{ V} = 0.8057\text{ mV}, \qquad V_{q,\text{rms}} = \frac{0.8057}{\sqrt{12}} = 0.2326\text{ mV},$$
   $$\text{SNR}_{\text{ideal}} = 6.02(12) + 1.76 = 74.00\text{ dB}.$$
   If bench characterization (simulated) measures $\text{SINAD} = 64.97\text{ dB}$, then $\text{ENOB} = (64.97 - 1.76) / 6.02 = 10.50\text{ bits}$.
3. **PWM carrier frequency and resolution:** With $\text{ARR} + 1 = 1800$ counts:
   $$f_{\text{PWM}} = \frac{72.0\text{ MHz}}{1800} = 40.0\text{ kHz}, \qquad B_{\text{PWM}} = \log_2(1800) = 10.814\text{ bits}.$$

## 6. Model Breakdown & Microarchitectural Confounders

The white-noise quantization assumption ($\sigma_q^2 = q^2 / 12$) breaks down sharply for low-amplitude DC or coherent sub-harmonic inputs where quantization error concentrates into **periodic spurious tones** rather than white noise (producing IIR **limit-cycle oscillations** when fixed-point truncation biases feedback integrators by $-q/2$ per sample). Real SAR ADCs also lose ENOB from incomplete sample-and-hold RC settling when source impedance is high, integral/differential nonlinearity (`INL`/`DNL`), and power-supply switching noise coupled from adjacent PWM drivers; meanwhile, PWM power-stage dead-time insertion truncates narrow duty pulses and introduces nonlinear output distortion near $0\%$ and $100\%$. Analog anti-aliasing filter component values, MOSFET gate drivers, power-stage PCB schematics, and functional-safety certification claims (no ISO 26262, DO-178C, IEC 61508, or clinical claim) are excluded.
