# Mixed-Signal Front Ends: SAR ADC Quantization, Aperture Jitter, ENOB, and DAC Reconstruction

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Ideal Quantization SNR and Effective Number of Bits (ENOB)

A Successive Approximation Register (SAR) Analog-to-Digital Converter (ADC) maps a continuous analog input voltage on $[0, V_{\text{ref}}]$ into an $N$-bit integer code with step size (1 LSB) $\Delta = V_{\text{ref}} / 2^N$. Modeling quantization error as uniform on $[-\Delta/2, +\Delta/2]$ gives RMS quantization noise $e_{\text{rms}} = \Delta / \sqrt{12}$. For a full-scale sinusoid of peak-to-peak amplitude $V_{\text{ref}}$ ($V_{\text{rms}} = V_{\text{ref}} / (2\sqrt{2})$), the ideal signal-to-quantization-noise ratio is:

$$\text{SNR}_{\text{ideal}} = 20\log_{10}\!\left(\frac{V_{\text{ref}} / (2\sqrt{2})}{V_{\text{ref}} / (2^N \sqrt{12})}\right) = 6.0206\,N + 1.761\text{ dB}.$$

Real ADCs add thermal noise and harmonic distortion captured by Signal-to-Noise-and-Distortion ($\text{SINAD}$ in dB), defining the **Effective Number of Bits (ENOB)**:

$$\text{ENOB} = \frac{\text{SINAD} - 1.761}{6.0206}.$$

## 2. Sampling Aperture Jitter and Sample-and-Hold RC Settling

Even with a noiseless ADC core, RMS sampling-clock aperture jitter $t_j$ converts a sinusoidal input $v(t) = A\sin(2\pi f_{\text{in}} t)$ with maximum slew rate $2\pi f_{\text{in}} A$ into voltage noise $v_{j,\text{rms}} = (2\pi f_{\text{in}} A/\sqrt{2})\,t_j$. Dividing signal RMS by jitter noise yields the **aperture jitter SNR ceiling**:

$$\text{SNR}_{\text{jitter}} = -20\log_{10}(2\pi f_{\text{in}}\,t_j) \quad [\text{dB}].$$

Notice that $\text{SNR}_{\text{jitter}}$ degrades by $20\text{ dB}$ per decade of input frequency $f_{\text{in}}$—completely independent of ADC resolution $N$. When thermal/quantization noise ($\text{SNR}_{\text{q+th}}$) and jitter noise combine incoherently, total SNR sums in power: $\text{SNR}_{\text{tot}} = -10\log_{10}(10^{-\text{SNR}_{\text{q+th}}/10} + 10^{-\text{SNR}_{\text{jitter}}/10})$.

Simultaneously, during the acquisition window $t_{\text{acq}}$, the internal sampling capacitor $C_{\text{sh}}$ charges through external source resistance plus internal multiplexer switch resistance $(R_{\text{src}} + R_{\text{sw}})$ with time constant $\tau = (R_{\text{src}} + R_{\text{sw}})C_{\text{sh}}$. To settle within $\frac{1}{2}\text{ LSB}$ from a worst-case full-scale step $V_{\text{ref}}$, exponential decay $V_{\text{ref}} e^{-t_{\text{acq}}/\tau} \le \frac{1}{2}\frac{V_{\text{ref}}}{2^N}$ requires:

$$t_{\text{acq,min}} = \tau \ln\!\left(2^{N+1}\right) = (N + 1)\ln(2)\,\tau.$$

For a 12-bit ADC, $13\ln(2) = 9.01$ time constants are required; exceeding $R_{\text{src}}$ without extending $t_{\text{acq}}$ or adding an op-amp buffer causes severe channel-to-channel crosstalk.

## 3. Anti-Aliasing and DAC Zero-Order Hold Droop

To keep Nyquist aliases ($f_s - f_{\text{in}}$) below $-60\text{ dB}$ using an $m$-th order Butterworth anti-aliasing filter with $-3\text{ dB}$ corner $f_c$, sampling rate $f_s$ must place the first alias well into the $-20m\text{ dB/decade}$ stopband. On the output side, a DAC updating every $T_s$ acts as a zero-order hold (`ZOH`), attenuating frequency $f$ by $\text{sinc}(f T_s) = \frac{\sin(\pi f T_s)}{\pi f T_s}$ and introducing half-sample group delay $T_s / 2$.

## 4. Worked Example: Synthetic 12-Bit SAR ADC Jitter and Settling Budget

A synthetic 12-bit SAR ADC samples an $f_{\text{in}} = 25.0\text{ kHz}$ sensor tone with RMS sampling clock jitter $t_j = 5.00\text{ ns}$, $R_{\text{src}} = 4.50\text{ k}\Omega$, $R_{\text{sw}} = 500\text{ }\Omega$, and $C_{\text{sh}} = 12.0\text{ pF}$.

1. **Ideal Quantization SNR:** $\text{SNR}_{\text{ideal}} = 6.0206(12) + 1.761 = 74.01\text{ dB}$.
2. **Aperture Jitter Ceiling:** $2\pi f_{\text{in}} t_j = 2\pi(25{,}000)(5.00\times 10^{-9}) = 7.8540\times 10^{-4}$, giving $\text{SNR}_{\text{jitter}} = -20\log_{10}(7.8540\times 10^{-4}) = 62.10\text{ dB}$. Jitter—not bit width—dominates noise, collapsing effective performance to $\text{ENOB} \approx (62.10 - 1.761)/6.0206 = 10.02\text{ bits}$.
3. **Minimum Acquisition Window:** $\tau = (4500 + 500)(12.0\times 10^{-12}) = 60.0\text{ ns}$, so $t_{\text{acq,min}} = 60.0\text{ ns} \times 13\ln(2) = 540.7\text{ ns}$.

## 5. Model Assumptions and Scope Boundaries

Equations assume white uniform quantization error (valid for busy inputs spanning multiple LSBs), Gaussian clock jitter, and single-pole RC sampling without bondwire inductance ringing. Medical patient monitoring and clinical diagnostic instrumentation are outside course scope.
