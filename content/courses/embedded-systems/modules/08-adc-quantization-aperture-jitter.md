# Mixed-Signal Front Ends: SAR ADC Quantization, Aperture Jitter, ENOB, and DAC Reconstruction

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Ideal Quantization SNR and Effective Number of Bits (ENOB)

A Successive Approximation Register (SAR) Analog-to-Digital Converter (ADC) maps a continuous analog input voltage on $[0, V_{\text{ref}}]$ into an $N$-bit integer code with step size (1 LSB) $\Delta = V_{\text{ref}} / 2^N$. Modeling quantization error as uniform on $[-\Delta/2, +\Delta/2]$ gives RMS quantization noise $e_{\text{rms}} = \Delta / \sqrt{12}$. For a full-scale sinusoid of peak-to-peak amplitude $V_{\text{ref}}$ ($V_{\text{rms}} = V_{\text{ref}} / (2\sqrt{2})$), the ideal signal-to-quantization-noise ratio is:

$$\text{SNR}_{\text{ideal}} = 20\log_{10}\!\left(\frac{V_{\text{ref}} / (2\sqrt{2})}{V_{\text{ref}} / (2^N \sqrt{12})}\right) = 6.0206\,N + 1.761\text{ dB}.$$

Real ADCs add thermal noise and harmonic distortion captured by Signal-to-Noise-and-Distortion ($\text{SINAD}$ in dB), defining the **Effective Number of Bits (ENOB)**:

$$\text{ENOB} = \frac{\text{SINAD} - 1.761}{6.0206}.$$

## 2. Sampling Aperture Jitter and Sample-and-Hold RC Settling

Even with a noiseless ADC core, RMS sampling-clock aperture jitter $t_j$ (also denoted $\sigma_j$) converts a sinusoidal input $v(t) = A\sin(2\pi f_{\text{in}} t)$ with maximum slew rate $2\pi f_{\text{in}} A$ into voltage noise $v_{j,\text{rms}} = (2\pi f_{\text{in}} A/\sqrt{2})\,t_j$. Dividing signal RMS by jitter noise yields the **aperture jitter SNR ceiling**:

$$\text{SNR}_{\text{jitter}} = -20\log_{10}(2\pi f_{\text{in}}\,t_j) \quad [\text{dB}].$$

Notice that $\text{SNR}_{\text{jitter}}$ degrades by $20\text{ dB}$ per decade of input frequency $f_{\text{in}}$—completely independent of ADC resolution $N$. When thermal/quantization noise ($\text{SNR}_{\text{q+th}}$) and jitter noise combine incoherently, total SNR sums in power: $\text{SNR}_{\text{tot}} = -10\log_{10}(10^{-\text{SNR}_{\text{q+th}}/10} + 10^{-\text{SNR}_{\text{jitter}}/10})$.

Simultaneously, during the acquisition window $t_{\text{acq}}$, the internal sampling capacitor $C_{\text{sh}}$ charges through external source resistance plus internal multiplexer switch resistance $(R_{\text{src}} + R_{\text{sw}})$ with time constant $\tau = (R_{\text{src}} + R_{\text{sw}})C_{\text{sh}}$. To settle within $\frac{1}{2}\text{ LSB}$ from a worst-case full-scale step $V_{\text{ref}}$, exponential decay $V_{\text{ref}} e^{-t_{\text{acq}}/\tau} \le \frac{1}{2}\frac{V_{\text{ref}}}{2^N}$ requires:

$$t_{\text{acq,min}} = \tau \ln\!\left(2^{N+1}\right) = (N + 1)\ln(2)\,\tau.$$

For a 12-bit ADC, $13\ln(2) = 9.01$ time constants are required; exceeding $R_{\text{src}}$ without extending $t_{\text{acq}}$ or adding an op-amp buffer causes severe channel-to-channel crosstalk.

## 3. Anti-Aliasing and DAC Zero-Order Hold Droop

To keep Nyquist aliases ($f_s - f_{\text{in}}$) below $-60\text{ dB}$ using an $m$-th order Butterworth anti-aliasing filter with $-3\text{ dB}$ corner $f_c$, sampling rate $f_s$ must place the first alias well into the $-20m\text{ dB/decade}$ stopband. On the output side, a DAC updating every $T_s$ acts as a zero-order hold (`ZOH`), attenuating frequency $f$ by $\text{sinc}(f T_s) = \frac{\sin(\pi f T_s)}{\pi f T_s}$ and introducing half-sample group delay $T_s / 2$.

## 4. First-Principles Derivation

### A. Uniform Quantization Noise Variance and Ideal SQNR Proof

Consider an ideal mid-tread $N$-bit uniform quantizer with quantization step $\Delta = V_{\text{ref}} / 2^N$. Under Bennett's high-resolution busy-signal assumptions (signal amplitude spanning many LSBs without clipping, smooth input probability density over each quantization bin), the quantization error $e = Q(v) - v$ is modeled as a continuous random variable uniformly distributed over $[-\Delta/2,\, +\Delta/2]$ with probability density $p_e(e) = 1 / \Delta$. Its mean vanishes by symmetry ($\mathbb{E}[e] = 0$), and its variance (mean-square noise power) integrates directly to:

$$\sigma_q^2 = \mathbb{E}\!\left[e^2\right] = \int_{-\Delta/2}^{+\Delta/2} e^2 \cdot \frac{1}{\Delta}\,de = \frac{1}{\Delta}\left[\frac{e^3}{3}\right]_{-\Delta/2}^{+\Delta/2} = \frac{1}{\Delta}\cdot\frac{2(\Delta/2)^3}{3} = \frac{\Delta^2}{12}.$$

Now apply a full-scale sinusoidal input $v(t) = A\sin(2\pi f_{\text{in}} t)$ centered at $V_{\text{ref}} / 2$, whose peak amplitude is $A = V_{\text{ref}} / 2 = 2^{N-1}\Delta$. The mean-square signal power is:

$$P_{\text{sig}} = \frac{A^2}{2} = \frac{\left(2^{N-1}\Delta\right)^2}{2} = \frac{2^{2N}\Delta^2}{8}.$$

Taking the ratio of signal power to quantization noise variance cancels $\Delta^2$ identically:

$$\frac{P_{\text{sig}}}{\sigma_q^2} = \frac{2^{2N}\Delta^2 / 8}{\Delta^2 / 12} = \frac{3}{2}\cdot 2^{2N}.$$

Converting to decibels establishes the canonical $6.02N + 1.76$ law:

$$\mathrm{SQNR} = 10\log_{10}\!\left(\frac{3}{2}\cdot 2^{2N}\right) = 20\log_{10}(2)\,N + 10\log_{10}(1.5) = 6.0206\,N + 1.761\text{ dB}.$$

Every additional ideal bit halves $\Delta$, reducing $\sigma_q^2$ by $4\times$ and lifting SQNR by exactly $6.0206\text{ dB}$. Conversely, backing the input signal down by $\beta\text{ dB}$ below full scale directly subtracts $\beta\text{ dB}$ from achievable SQNR.

### B. Aperture-Jitter Voltage Variance and SNR Ceiling Proof

Suppose the SAR sample-and-hold switch opens at nominal instant $t_k$ perturbed by a zero-mean, stationary random timing error $\delta t_k$ (aperture jitter) with variance $\mathbb{E}[\delta t_k^2] = \sigma_j^2$, independent of the input signal phase $\phi_k = 2\pi f_{\text{in}} t_k$. Expanding $v(t_k + \delta t_k) = A\sin(2\pi f_{\text{in}}(t_k + \delta t_k))$ to first order in $\delta t_k$ (valid whenever $2\pi f_{\text{in}} \sigma_j \ll 1$) yields the induced voltage error:

$$\delta v_k \approx \left.\frac{dv}{dt}\right|_{t_k} \delta t_k = 2\pi f_{\text{in}} A \cos(\phi_k)\,\delta t_k.$$

Squaring and taking expectation over independent $\phi_k \sim \mathcal{U}[0, 2\pi)$ (where $\mathbb{E}[\cos^2\phi_k] = \tfrac{1}{2}$) and $\delta t_k$ gives the mean-square jitter-induced voltage noise:

$$\sigma_{v,\text{jit}}^2 = \mathbb{E}\!\left[\delta v_k^2\right] = (2\pi f_{\text{in}} A)^2\,\mathbb{E}\!\left[\cos^2\phi_k\right]\,\mathbb{E}\!\left[\delta t_k^2\right] = \frac{1}{2}(2\pi f_{\text{in}} A)^2 \sigma_j^2.$$

Dividing signal power $P_{\text{sig}} = A^2 / 2$ by $\sigma_{v,\text{jit}}^2$ cancels amplitude $A$ completely—proving that aperture jitter degrades full-scale and small-scale sinusoids by the same decibel ceiling:

$$\mathrm{SNR}_j = 10\log_{10}\!\left(\frac{A^2 / 2}{\frac{1}{2}(2\pi f_{\text{in}} A)^2 \sigma_j^2}\right) = -20\log_{10}\!\left(2\pi f_{\text{in}} \sigma_j\right).$$

Equating $\mathrm{SNR}_j$ to $\mathrm{SQNR}$ gives the **critical jitter ceiling** below which jitter stays subordinate to $N$-bit quantization: $\sigma_{j,\max} \approx \frac{1}{2\pi f_{\text{in}}\sqrt{1.5}\cdot 2^N}$. For a 14-bit converter sampling a $100\text{ kHz}$ tone, $\sigma_{j,\max}$ is already just $79\text{ ps}$—ruling out jittery software timer ISRs and mandating hardware timer `TRGO` triggers clocked from a low-jitter crystal!

### C. Sample-and-Hold RC Settling Transient and Source-Impedance Bound

During multiplexer channel switching, the internal sampling capacitor $C_{\text{sh}}$ begins acquisition holding residual voltage from the previous channel (worst case $v_C(0) = 0$ while the newly selected channel sits at full scale $V_{\text{ref}}$). Through total series resistance $R_{\text{tot}} = R_{\text{src}} + R_{\text{sw}}$, the capacitor charges according to the single-pole RC differential equation $R_{\text{tot}} C_{\text{sh}} \frac{dv_C}{dt} + v_C = V_{\text{ref}}$, whose exact solution is:

$$v_C(t) = V_{\text{ref}}\left(1 - e^{-t / \tau}\right), \qquad \tau = (R_{\text{src}} + R_{\text{sw}})\,C_{\text{sh}}.$$

At the end of acquisition time $t_{\text{acq}}$, the remaining un-settled voltage error is $e_{\text{settle}} = V_{\text{ref}} - v_C(t_{\text{acq}}) = V_{\text{ref}}\,e^{-t_{\text{acq}} / \tau}$. Enforcing $e_{\text{settle}} \le \frac{1}{2}\text{ LSB} = \frac{V_{\text{ref}}}{2^{N+1}}$ and taking natural logarithms proves:

$$e^{-t_{\text{acq}} / \tau} \le 2^{-(N+1)} \quad \Longrightarrow \quad t_{\text{acq}} \ge (R_{\text{src}} + R_{\text{sw}})\,C_{\text{sh}}\,\ln\!\left(2^{N+1}\right) = (N + 1)\ln(2)\,(R_{\text{src}} + R_{\text{sw}})\,C_{\text{sh}}.$$

For a fixed MCU acquisition window $t_{\text{acq}}$, solving for $R_{\text{src}}$ yields the maximum allowable unbuffered sensor impedance $R_{\text{src,max}} = \frac{t_{\text{acq}}}{(N+1)\ln(2)\,C_{\text{sh}}} - R_{\text{sw}}$. High-impedance thermistor dividers ($50\text{–}100\text{ k}\Omega$) violate this bound unless buffered by a unity-gain op-amp or bypassed by an external charge-reservoir capacitor $C_{\text{ext}} \ge 2^{N+1} C_{\text{sh}}$ (at the cost of lower analog bandwidth).

## 5. Quantitative Scaling & Regime Comparison

| Mixed-Signal Noise / Error Regime | Governing Equation / Bound | Scaling with $N$ or $f_{\text{in}}$ | Dominant Engineering Fix |
| --- | --- | --- | --- |
| Quantization-limited ADC | $\mathrm{SQNR} = 6.0206 N + 1.761\text{ dB}$ | $+6.02\text{ dB}$ per bit; flat in $f_{\text{in}}$ | Higher-$N$ ADC or oversampling ($+3\text{ dB}$ per $2\times$ OSR) |
| Aperture-jitter-limited ADC | $\mathrm{SNR}_j = -20\log_{10}(2\pi f_{\text{in}}\sigma_j)$ | $-20\text{ dB/decade}$ in $f_{\text{in}}$; independent of $N$ | Hardware timer trigger + low-jitter quartz clock |
| RC settling-limited mux channel | $t_{\text{acq}} \ge (N+1)\ln(2)(R_{\text{src}}+R_{\text{sw}})C_{\text{sh}}$ | Linear in $(N+1)$ and $R_{\text{src}}$ | Extend ADC sampling cycles or insert op-amp buffer |
| Combined incoherent noise floor | $\mathrm{SNR}_{\text{tot}} = -10\log_{10}(10^{-\mathrm{SNR}_1/10} + 10^{-\mathrm{SNR}_2/10})$ | Dominated by worst (lowest dB) source | Sweep $f_{\text{in}}$ to separate flat vs. $-20\text{ dB/dec}$ noise |
| DAC zero-order hold output | $|H_{\text{ZOH}}(f)| = |\mathrm{sinc}(f T_s)|$, $\tau_g = T_s / 2$ | $-3.92\text{ dB}$ droop at Nyquist $f_s / 2$ | Oversample DAC or apply digital inverse-sinc filter |

## 6. Worked Example: Synthetic 12-Bit SAR ADC Jitter and Settling Budget

A synthetic 12-bit SAR ADC samples an $f_{\text{in}} = 25.0\text{ kHz}$ sensor tone with RMS sampling clock jitter $t_j = 5.00\text{ ns}$, $R_{\text{src}} = 4.50\text{ k}\Omega$, $R_{\text{sw}} = 500\text{ }\Omega$, and $C_{\text{sh}} = 12.0\text{ pF}$.

1. **Ideal Quantization SNR:** $\text{SNR}_{\text{ideal}} = 6.0206(12) + 1.761 = 74.01\text{ dB}$.
2. **Aperture Jitter Ceiling:** $2\pi f_{\text{in}} t_j = 2\pi(25{,}000)(5.00\times 10^{-9}) = 7.8540\times 10^{-4}$, giving $\text{SNR}_{\text{jitter}} = -20\log_{10}(7.8540\times 10^{-4}) = 62.10\text{ dB}$. Jitter—not bit width—dominates noise, collapsing effective performance to $\text{ENOB} \approx (62.10 - 1.761)/6.0206 = 10.02\text{ bits}$.
3. **Minimum Acquisition Window:** $\tau = (4500 + 500)(12.0\times 10^{-12}) = 60.0\text{ ns}$, so $t_{\text{acq,min}} = 60.0\text{ ns} \times 13\ln(2) = 540.7\text{ ns}$.

## 7. Model Breakdown & Hardware/Timing Confounders

1. **Software-Triggered Sampling Jitter:** Triggering ADC conversions inside an ISR (`ADC->CR |= START`) rather than via hardware timer `TRGO` couples the full NVIC release jitter $J_{\text{rel}}$ (often $0.5\text{–}10\text{ }\mu\text{s}$) directly into $\sigma_j$, collapsing high-frequency ENOB by $4\text{–}8$ bits regardless of crystal stability.
2. **Analog Reference (`VREF+`) Ripple and Digital Ground Bounce:** Switching currents from PWM outputs or flash writes modulate `VREF+` directly into the SAR capacitive DAC; because `VREF+` multiplies every code ratiometrically, $10\text{ mV}_{\text{rms}}$ reference ripple on a $3.3\text{ V}$ supply caps SNR near $50\text{ dB}$ ($\sim 8\text{ bits}$) regardless of nominal ADC resolution.
3. **Multiplexer Charge-Injection Ghosting:** When scanning alternating low-impedance and high-impedance channels without sufficient $t_{\text{acq}}$, charge left on $C_{\text{sh}}$ from channel $k-1$ bleeds into channel $k$, producing spurious cross-channel correlation that looks like sensor drift.
4. **Harmonic Distortion (`THD`) and Non-White Quantization on Periodic Coherent Tones:** If $f_s / f_{\text{in}}$ is a small rational integer (e.g., $f_s = 4 f_{\text{in}}$), quantization error repeats deterministically as discrete harmonic spurs rather than white uniform noise, breaking Bennett's $\Delta^2 / 12$ spectral floor assumption.

Equations above are synthetic mixed-signal teaching models assuming white quantization noise, Gaussian jitter, and single-pole RC charging; medical patient monitoring, clinical diagnostic instrumentation, and ISO 26262 / DO-178C safety qualification are explicitly outside course scope.
