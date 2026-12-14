# Fixed-Point Arithmetic, Q-Format Scaling, Saturation, and Digital Control Loop Timing

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Signed Q-Format Representation and Quantization Step

Resource-constrained microcontrollers without hardware double-precision FPUs frequently execute filters and feedback controllers in signed **Q$m.n$** two's-complement fixed-point arithmetic, where $1$ sign bit, $m$ integer bits, and $n$ fractional bits occupy $W = 1 + m + n$ bits (typically $16$ or $32$ bits). Scaling integer storage $X_{\text{int}}$ by $2^{-n}$ maps raw integers to real numbers $x = X_{\text{int}} \cdot 2^{-n}$ across:

$$x \in \left[-2^m,\; 2^m - 2^{-n}\right], \qquad \Delta_Q = 2^{-n}.$$

For example, signed `Q15` (`Q0.15` in `int16_t`, $m=0, n=15$) spans $[-1.0,\; 1 - 2^{-15}] \approx [-1.0,\; 0.9999695]$ with resolution $2^{-15} = 3.0518\times 10^{-5}$. Choosing $n$ too small degrades steady-state control resolution (causing limit-cycle chattering), whereas choosing $m$ too small risks numeric overflow.

## 2. Product Scaling, Accumulator Bit Growth, and Saturation vs. Wrap-Around

Multiplying a `Q_a.b` operand by a `Q_c.d` operand produces an exact product in `Q_(a+c+1).(b+d)` using $2W$ bits before rescaling. For two `Q15` numbers ($n=15$), the product $X_{\text{int}} \cdot Y_{\text{int}}$ has $30$ fractional bits (`Q1.30`) inside a 32-bit `int32_t` temporary; shifting right by `15` (`(int32_t)x * y >> 15`, optionally adding $2^{14}$ before shifting for round-to-nearest) returns a `Q15` result. Notice the single asymmetric corner case: $(-1.0) \times (-1.0) = +1.0$, which exceeds $+1 - 2^{-15}$ and wraps to $-1.0$ unless **saturating** arithmetic clamps to `+32767`.

In an $N$-tap FIR or IIR Multiply-Accumulate (`MAC`) sum $\sum_{k=0}^{N-1} h_k x_{n-k}$, intermediate sums can temporarily grow up to $\lceil \log_2 N \rceil$ extra integer **guard bits** before final scaling. A 64-tap `Q15 × Q15` MAC produces a `Q7.30` intermediate sum requiring $1 + 7 + 30 = 38$ bits—overflowing a 32-bit accumulator (`int32_t`) and demanding a 64-bit (`int64_t`) accumulator even when the final normalized output fits in `Q15`.

## 3. Sampled Control Delay, Zero-Order Hold, and Phase-Margin Erosion

In a digital feedback loop running at sample period $T_s$ (sample rate $f_s = 1 / T_s$) with computational latency $T_d$ between ADC trigger and PWM/DAC actuation update, total effective loop delay is $T_{\text{eff}} = T_d + T_s / 2$ (combining compute delay plus zero-order hold half-period). At open-loop crossover frequency $f_c$ ($\omega_c = 2\pi f_c$), this time delay erodes phase margin by:

$$\Delta\phi = \omega_c \, T_{\text{eff}} \cdot \frac{180^\circ}{\pi} = 360^\circ \, f_c \left(T_d + \frac{T_s}{2}\right).$$

Even if a fixed-point PID routine runs in $T_d = 5\text{ }\mu\text{s}$, sampling too slowly ($T_s = 1\text{ ms}$ for a $f_c = 150\text{ Hz}$ plant) costs $\Delta\phi = 360^\circ(150)(0.000505) = 27.3^\circ$ of phase margin!

## 4. Worked Example: Synthetic Q3.12 Scaling, MAC Guard Bits, and Phase-Margin Loss

A synthetic digital controller stores sensor error in signed 16-bit `Q3.12` ($m=3, n=12$) and runs a 32-tap FIR filter at $f_s = 10.0\text{ kHz}$ ($T_s = 100\text{ }\mu\text{s}$) with compute-to-PWM delay $T_d = 15.0\text{ }\mu\text{s}$ and crossover $f_c = 400\text{ Hz}$.

1. **Q3.12 Range & Encoding:** Representable range is $[-8.0,\; 8 - 2^{-12}] = [-8.0,\; 7.999756]$ with step $\Delta_Q = 2^{-12} = 2.4414\times 10^{-4}$. Encoding $+2.625$ gives $\text{round}(2.625 \times 4096) = 10{,}752$.
2. **Guard Bits:** Accumulating $N = 32$ full-scale products requires $\log_2(32) = 5$ extra guard bits above the product format (`1 + 6 + 24 = 31` magnitude/sign + 5 guard = `36` bits), exceeding 32 bits and requiring a 64-bit accumulator.
3. **Phase-Margin Erosion:** $T_{\text{eff}} = 15.0 + 50.0 = 65.0\text{ }\mu\text{s}$, yielding $\Delta\phi = 360^\circ \times 400 \times 65.0\times 10^{-6} = 9.36^\circ$.

## 5. Model Assumptions and Scope Boundaries

Fixed-point error bounds assume uncorrelated uniform rounding noise and ignore limit-cycle oscillations in high-$Q$ IIR poles; safety-critical flight or motor-drive certification is out of scope.
