# Fixed-Point Arithmetic, Q-Format Scaling, Saturation, and Digital Control Loop Timing

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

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

## 4. First-Principles Derivation

### A. Signed $Q_{m.n}$ Representation Range, Resolution, and Dynamic Range

A $W$-bit two's-complement integer $X_{\text{int}}$ with bits $b_{W-1} b_{W-2} \dots b_0 \in \{0, 1\}$ represents $X_{\text{int}} = -b_{W-1} 2^{W-1} + \sum_{k=0}^{W-2} b_k 2^k$. Interpreting the binary point $n$ positions from the LSB (with $m = W - 1 - n$ integer magnitude bits) scales the value by $2^{-n}$:

$$x = 2^{-n}\left(-b_{W-1} 2^{m+n} + \sum_{k=0}^{m+n-1} b_k 2^k\right) = -b_{W-1} 2^m + \sum_{k=0}^{m+n-1} b_k 2^{k - n}.$$

Setting $b_{W-1} = 1$ and all remaining bits to $0$ establishes the exact minimum $x_{\min} = -2^m$. Setting $b_{W-1} = 0$ and all remaining bits to $1$ sums the finite geometric series $\sum_{k=0}^{m+n-1} 2^{k-n} = 2^{-n}(2^{m+n} - 1) = 2^m - 2^{-n}$, proving the asymmetric range $\left[-2^m,\; 2^m - 2^{-n}\right]$ and uniform quantization step $\Delta_Q = 2^{-n}$. Comparing full-scale sinusoidal amplitude $2^m$ against RMS quantization noise $\Delta_Q / \sqrt{12} = 2^{-n} / \sqrt{12}$ yields the fixed-point dynamic range:

$$\mathrm{DR}_Q = 20\log_{10}\!\left(\frac{2^m / \sqrt{2}}{2^{-n} / \sqrt{12}}\right) = 6.0206\,(m + n) + 1.761\text{ dB} = 6.0206\,(W - 1) + 1.761\text{ dB}.$$

Thus moving the binary point ($m \leftrightarrow n$ at fixed $W$) preserves total dynamic range while trading overload headroom ($2^m$) directly against quantization floor ($2^{-n}$).

### B. Multiplication Right-Shift Rounding vs. Truncation DC Bias

When rescaling an exact double-width product $P_{\text{int}}$ back to $Q_{m.n}$ by discarding $s$ trailing fractional bits (arithmetic right shift `>> s`), the discarded fractional residue $u = (P_{\text{int}} \bmod 2^s) \cdot 2^{-s} \in [0, 1)$ determines the quantization error $e = \hat{x} - x$ (in real units of $\Delta_Q = 2^{-n}$). Modeling $u$ as uniformly distributed on $[0, 1)$ compares the two standard rescaling laws:

1. **Two's-Complement Arithmetic Truncation (`P_int >> s`, floor toward $-\infty$):** Every discarded fraction shifts the value *downward*, so $e_{\text{trunc}} = -u\,\Delta_Q \in (-\Delta_Q,\, 0]$. Its mean (DC bias) and mean-square error (MSE) are:
   $$\mu_{\text{trunc}} = \mathbb{E}\!\left[e_{\text{trunc}}\right] = -\frac{\Delta_Q}{2}, \qquad \mathrm{Var}\!\left(e_{\text{trunc}}\right) = \frac{\Delta_Q^2}{12}, \qquad \mathrm{MSE}_{\text{trunc}} = \mathbb{E}\!\left[e_{\text{trunc}}^2\right] = \mu_{\text{trunc}}^2 + \mathrm{Var} = \frac{\Delta_Q^2}{4} + \frac{\Delta_Q^2}{12} = \frac{\Delta_Q^2}{3}.$$
2. **Round-to-Nearest (`(P_int + (1 << (s - 1))) >> s`):** Adding half an output LSB before shifting maps $e_{\text{round}} \in [-\Delta_Q/2,\, +\Delta_Q/2]$ symmetrically around zero:
   $$\mu_{\text{round}} = 0, \qquad \mathrm{MSE}_{\text{round}} = \mathrm{Var}\!\left(e_{\text{round}}\right) = \frac{\Delta_Q^2}{12}.$$

Comparing the two proves two critical control-engineering consequences: (1) arithmetic truncation injects a **negative DC offset** $-\Delta_Q / 2$ on every multiply-rescale operation, which an integral controller (`PID` integrator state) integrates into a steady-state drift or persistent bias; and (2) truncation increases total mean-square error by exactly $4\times$ ($\mathrm{MSE}_{\text{trunc}} / \mathrm{MSE}_{\text{round}} = 4 \implies +6.02\text{ dB}$, equivalent to losing an entire fractional bit!).

### C. IIR Direct-Form Pole Sensitivity, Overflow Headroom, and Limit-Cycle Bounds

Recursive Infinite Impulse Response (IIR) filters and discrete-time controllers amplify fixed-point imperfections through feedback loops. First, consider a Direct-Form II second-order section (biquad) with denominator $D(z) = 1 + a_1 z^{-1} + a_2 z^{-2} = (1 - r e^{j\theta} z^{-1})(1 - r e^{-j\theta} z^{-1})$, where $a_1 = -2r\cos\theta$ and $a_2 = r^2$ locate complex conjugate poles at radius $r < 1$ and digital angle $\theta = 2\pi f_0 / f_s$. Taking total differentials $da_2 = 2r\,dr$ and $da_1 = -2\cos\theta\,dr + 2r\sin\theta\,d\theta$ yields the exact coefficient-to-pole sensitivities:

$$\frac{\partial r}{\partial a_2} = \frac{1}{2r}, \qquad \frac{\partial \theta}{\partial a_1} = \frac{1}{2r\sin\theta}, \qquad \frac{\partial \theta}{\partial a_2} = \frac{\cos\theta}{2r^2\sin\theta}.$$

When a low-frequency control filter is oversampled ($f_0 \ll f_s \implies \theta \ll 1$), $\sin\theta \approx \theta \to 0$ causes $\partial\theta / \partial a_1 \propto 1/\theta$ to blow up! Quantizing $a_1$ and $a_2$ to 16-bit fixed point can push a pole across the unit circle ($r \ge 1$, instability) or distort the cutoff frequency severely—proving why high-order IIR filters must be factored into **cascaded second-order sections (SOS)** (and implemented in 32-bit `Q1.30` coefficients or Direct-Form I / state-space form rather than high-order direct forms).

Second, to guarantee **zero internal state overflow** for bounded inputs $|x[k]| \le X_{\max}$ in a linear filter with impulse response $h[k]$, applying the triangle inequality to the convolution sum $y[k] = \sum_{j=0}^{\infty} h[j]\,x[k - j]$ establishes the exact $L_1$-norm headroom bound:

$$|y[k]| \le X_{\max} \sum_{j=0}^{\infty} |h[j]| = X_{\max}\,\|h\|_1.$$

For a first-order leaky integrator $y[k] = r\,y[k-1] + x[k]$ ($0 < r < 1$), $h[j] = r^j$ sums to $\|h\|_1 = \frac{1}{1 - r}$, demanding $\lceil \log_2(1/(1 - r)) \rceil$ extra integer headroom bits (or input pre-scaling by $1 - r$). Third, even under zero input ($x[k] = 0$), rounding each recursive product $r\,y[k-1]$ injects a bounded error $|e[k]| \le \Delta_Q / 2$ inside the feedback loop. Propagating this worst-case bounded sequence through the same $L_1$ gain bounds the **zero-input granular limit-cycle deadband**:

$$|e_{\text{lc}}|_{\max} \le \frac{\Delta_Q / 2}{1 - r} = \frac{2^{-(n+1)}}{1 - r}.$$

As a pole approaches the unit circle ($r = 0.99$), even a single half-LSB rounding error sustains deadband chatter up to $50\text{ LSBs}$ wide unless internal accumulator states carry extra fractional bits (e.g., `Q1.30` state with error-feedback noise shaping) before truncating to a 16-bit PWM/DAC output.

## 5. Quantitative Scaling & Regime Comparison

| Fixed-Point Design Decision | Governing Formula / Bound | Error or Headroom Scaling | Practical Control-Loop Failure Mode |
| --- | --- | --- | --- |
| Format choice $Q_{m.n}$ ($W$ bits) | $x \in [-2^m, 2^m - 2^{-n}]$, $\Delta_Q = 2^{-n}$ | $\mathrm{DR}_Q = 6.02(W-1) + 1.76\text{ dB}$ | Overflow wrap-around flips actuator sign ($+1 \to -1$) |
| Truncation vs. round-to-nearest | $\mu_{\text{trunc}} = -\Delta_Q/2$, $\mathrm{MSE}_{\text{trunc}} = 4\,\mathrm{MSE}_{\text{round}}$ | $+6.02\text{ dB}$ noise penalty + DC bias | Integrator windup drift & asymmetric deadband |
| $N$-tap FIR MAC accumulator | $B_{\text{acc}} = 2W + \lceil\log_2 N\rceil$ (worst case) | $\lceil\log_2 N\rceil$ integer guard bits | Silent 32-bit intermediate wrap on `int32_t` MAC |
| IIR pole sensitivity & limit cycle | $\partial\theta / \partial a_1 = \frac{1}{2r\sin\theta}$, $|e_{\text{lc}}| \le \frac{\Delta_Q/2}{1-r}$ | Blows up as $r \to 1$ or $\theta \to 0$ | Quantized pole exits unit circle or chatters at steady state |
| Sampled control loop delay | $\Delta\phi = 360^\circ f_c (T_d + T_s / 2)$ | Linear in $f_c$ and effective delay $T_{\text{eff}}$ | Phase margin drops below $30^\circ$, causing overshoot/ringing |

## 6. Worked Example: Synthetic Q3.12 Scaling, MAC Guard Bits, and Phase-Margin Loss

A synthetic digital controller stores sensor error in signed 16-bit `Q3.12` ($m=3, n=12$) and runs a 32-tap FIR filter at $f_s = 10.0\text{ kHz}$ ($T_s = 100\text{ }\mu\text{s}$) with compute-to-PWM delay $T_d = 15.0\text{ }\mu\text{s}$ and crossover $f_c = 400\text{ Hz}$.

1. **Q3.12 Range & Encoding:** Representable range is $[-8.0,\; 8 - 2^{-12}] = [-8.0,\; 7.999756]$ with step $\Delta_Q = 2^{-12} = 2.4414\times 10^{-4}$. Encoding $+2.625$ gives $\text{round}(2.625 \times 4096) = 10{,}752$.
2. **Guard Bits:** Accumulating $N = 32$ full-scale products requires $\log_2(32) = 5$ extra guard bits above the product format (`1 + 6 + 24 = 31` magnitude/sign + 5 guard = `36` bits), exceeding 32 bits and requiring a 64-bit accumulator.
3. **Phase-Margin Erosion:** $T_{\text{eff}} = 15.0 + 50.0 = 65.0\text{ }\mu\text{s}$, yielding $\Delta\phi = 360^\circ \times 400 \times 65.0\times 10^{-6} = 9.36^\circ$.

## 7. Model Breakdown & Hardware/Timing Confounders

1. **Two's-Complement Overflow Limit Cycles (Sign-Inversion Bang-Bang):** If a PID or IIR accumulator lacks hardware saturating instructions (`SSAT`/`QADD`) and wraps modulo $2^W$, a brief positive overload flips instantly to full-scale negative, driving a large-amplitude self-sustaining rail-to-rail oscillation even after the original disturbance vanishes.
2. **C Signed-Shift Undefined Behavior and Miscompiled Saturation:** Right-shifting a negative signed integer in C is implementation-defined, and overflowing a signed `int32_t` is strictly Undefined Behavior—allowing aggressive compilers (`-O3`) to optimize away hand-written post-overflow bounds checks unless widening casts (`int64_t`) or CMSIS-DSP saturating intrinsics are used.
3. **Computational Jitter Breaking Linear $T_d$ Phase-Margin Assumptions:** If the control task executes with variable RTOS preemption latency rather than latching the PWM update deterministically on the *next* timer update event (`UEV` shadow preload), random $T_d$ jitter excites high-frequency actuator noise and degrades phase margin unpredictably.
4. **High-Order Direct-Form Coefficient Collapse Under Oversampling:** Doubling the control sample rate $f_s$ without widening fixed-point IIR state precision halves $\theta = 2\pi f_0 / f_s$ and pushes $r \to 1$, *worsening* fixed-point pole error and limit-cycle amplitude even as ZOH phase lag improves.

Fixed-point scaling, sensitivity, and phase-margin formulas above are synthetic control-engineering models; safety-certified flight control, automotive power-electronics, and medical-device actuator certifications (ISO 26262 / DO-178C / FDA) are explicitly outside course scope.
