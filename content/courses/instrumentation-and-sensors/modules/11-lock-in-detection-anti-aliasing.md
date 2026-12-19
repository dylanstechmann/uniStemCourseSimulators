# Synchronous Lock-In Detection, Anti-Aliasing Filters, and Nyquist Margins

**Course:** Instrumentation and Sensors (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical diagnostic, regulatory clearance, or commercial claims.

## 1. Escaping Low-Frequency Noise and Protecting Digital Sampling

Two classic spectral hazards corrupt precision sensor readouts: at the low-frequency end, DC baseline drift, $1/f$ flicker noise, and $50/60\text{ Hz}$ mains pickup bury sub-microvolt quasi-static signals; at the high-frequency end, any analog noise or interference above half the ADC sampling rate ($f_s / 2$) folds irreversibly back into the digitized baseband through **aliasing**. **Synchronous lock-in detection** conquers the low-frequency floor by modulating the transducer into a quiet carrier band and applying ultra-narrow phase-sensitive filtering, while **analog anti-aliasing filters** paired with deliberate **oversampling** protect the digital passband before quantization.

## First-Principles Derivation

### Lock-In Synchronous Demodulation and Narrowband SNR Gain

Suppose a slowly varying measurand modulates a carrier at angular frequency $\omega_0 = 2\pi f_0$ (far above the amplifier's $1/f$ corner frequency $f_{\text{corner}}$), yielding an amplified input signal plus additive stationary bandpass noise $n(t)$ (one-sided white PSD $S_n$ [$\text{V}^2/\text{Hz}$] pre-filtered to bandwidth $B_{\text{in}}$ centered on $f_0$):

$$v_{\text{in}}(t) = A\cos(\omega_0 t + \phi) + n(t).$$

Prior to demodulation, the signal power is $P_{s,\text{in}} = A^2 / 2$ and input noise power is $P_{n,\text{in}} = S_n B_{\text{in}}$, giving input power SNR $\text{SNR}_{\text{in}} = \frac{A^2}{2 S_n B_{\text{in}}}$.

A **phase-sensitive lock-in multiplier** multiplies $v_{\text{in}}(t)$ by a synchronized unit-amplitude cosine reference $\cos(\omega_0 t)$ (phase offset $\phi = \Delta\phi$ relative to the reference). Expanding the signal product via the product-to-sum identity $\cos\alpha\cos\beta = \frac{1}{2}[\cos(\alpha - \beta) + \cos(\alpha + \beta)]$ yields:

$$v_{\text{mix}}(t) = A\cos(\omega_0 t + \phi)\cos(\omega_0 t) + n(t)\cos(\omega_0 t) = \frac{1}{2} A\cos(\phi) + \frac{1}{2} A\cos(2\omega_0 t + \phi) + n(t)\cos(\omega_0 t).$$

Passing $v_{\text{mix}}(t)$ through a narrow low-pass filter (e.g., 1-pole RC with time constant $\tau_{\text{LPF}}$, cutoff $f_c = \frac{1}{2\pi\tau_{\text{LPF}}} \ll 2 f_0$, and ENBW $B_{\text{LPF}} = \frac{\pi}{2} f_c = \frac{1}{4\tau_{\text{LPF}}}$) rejects the $2\omega_0$ double-frequency ripple completely, isolating the DC in-phase component:

$$X = V_{\text{dc}} = \frac{1}{2} A\cos(\phi).$$

Running a second parallel multiplier driven by the $90^\circ$-shifted quadrature reference $-\sin(\omega_0 t)$ yields $Y = \frac{1}{2} A\sin(\phi)$, allowing a **dual-phase lock-in** to recover both phase-independent amplitude $R = \sqrt{X^2 + Y^2} = \frac{1}{2} A$ and phase $\phi = \operatorname{atan2}(Y, X)$ without manual phase tuning. (Note: using a unit-amplitude $\pm 1$ square-wave reference instead of a sinusoid multiplies the fundamental Fourier term $4/\pi$, yielding $V_{\text{dc}} = \frac{2}{\pi} A\cos\phi$ while also demodulating odd harmonics $3 f_0, 5 f_0, \dots$.)

Now trace the noise power through the mixer and LPF! Multiplying noise $n(t)$ (two-sided PSD $S_{n,2} = S_n / 2$) by $\cos(\omega_0 t)$ shifts both upper and lower sidebands around $\pm f_0$ down to baseband with two-sided PSD $S_{\text{mix},2}(f) = \frac{1}{4}[S_{n,2}(f - f_0) + S_{n,2}(f + f_0)]$. Near $f = 0$, $S_{\text{mix},2}(0) = \frac{1}{4}(S_n / 2 + S_n / 2) = S_n / 4$, corresponding to one-sided baseband PSD $S_{\text{mix},1}(0) = 2 S_{\text{mix},2}(0) = \frac{1}{2} S_n$. Integrating across the output low-pass ENBW $B_{\text{LPF}}$ gives output noise variance $P_{n,\text{out}} = \frac{1}{2} S_n B_{\text{LPF}}$. At optimum phase alignment ($\phi = 0$), output DC signal power is $P_{s,\text{out}} = (A/2)^2 = A^2 / 4$, yielding output power SNR:

$$\text{SNR}_{\text{out}} = \frac{A^2 / 4}{\frac{1}{2} S_n B_{\text{LPF}}} = \frac{A^2}{2 S_n B_{\text{LPF}}}.$$

Taking the ratio against $\text{SNR}_{\text{in}}$ shows that the factors of $1/2$ cancel exactly, producing a pure bandwidth-compression **SNR improvement**:

$$\frac{\text{SNR}_{\text{out}}}{\text{SNR}_{\text{in}}} = \frac{B_{\text{in}}}{B_{\text{LPF}}} \implies \text{SNR}_{\text{amp,gain}} = \sqrt{\frac{B_{\text{in}}}{B_{\text{LPF}}}}.$$

Compressing a $10\text{ kHz}$ front-end bandwidth down to $B_{\text{LPF}} = 0.25\text{ Hz}$ ($\tau_{\text{LPF}} = 1.0\text{ s}$) lifts voltage SNR by $\sqrt{40{,}000} = 200\times$ ($+46.0\text{ dB}$), pulling coherent microvolt signals cleanly out of millivolt broadband noise!

### Nyquist Aliasing Fold-Back, Filter Order $N$, and Oversampling Ratio $M$

Sampling an analog signal at discrete rate $f_s$ replicates its spectrum periodically every $f_s$. Consequently, any spectral component at frequency $f_{\text{in}} > f_s / 2$ folds into the first Nyquist zone $[0, f_s / 2]$ at apparent alias frequency:

$$f_{\text{alias}} = \min_{k \in \mathbb{Z}} |f_{\text{in}} - k\,f_s|.$$

Once an out-of-band interferer aliases inside the desired signal passband $[0, f_{\text{pass}}]$, it is mathematically indistinguishable from true baseband content and **no digital post-filter can remove it**.

To prevent any interferer above the first critical fold-back edge $f_{\text{stop}} = f_s - f_{\text{pass}}$ (the lowest frequency that folds onto $[0, f_{\text{pass}}]$) from exceeding required stopband attenuation $A_{\text{dB}}$ [dB], place an analog $N$-th order Butterworth anti-aliasing low-pass filter with $-3\text{ dB}$ corner $f_c \ge f_{\text{pass}}$ ahead of the ADC:

$$|H(f)| = \frac{1}{\sqrt{1 + (f / f_c)^{2N}}}.$$

Defining the **oversampling ratio** relative to the Nyquist rate as $M \equiv \frac{f_s}{2 f_{\text{pass}}} \ge 1$ gives $f_{\text{stop}} = f_s - f_{\text{pass}} = (2 M - 1)\,f_{\text{pass}}$. Enforcing $|H(f_{\text{stop}})|^{-2} \ge 10^{A_{\text{dB}} / 10}$ yields the exact coupled constraint linking filter order $N$, oversampling ratio $M$, and corner placement $f_c$:

$$1 + \left(\frac{f_{\text{stop}}}{f_c}\right)^{2N} \ge 10^{A_{\text{dB}} / 10} \implies N \ge \frac{\log_{10}\!\left(10^{A_{\text{dB}} / 10} - 1\right)}{2\,\log_{10}\!\left((2 M - 1)\,\dfrac{f_{\text{pass}}}{f_c}\right)},$$

or equivalently, solving for the minimum sampling rate at fixed order $N$:

$$f_s \ge f_{\text{pass}} + f_c\!\left(10^{A_{\text{dB}} / 10} - 1\right)^{1 / (2N)}.$$

Inspecting the denominator $\log_{10}(2M - 1)$ exposes why real DAQ systems almost never sample right at $2 f_{\text{pass}}$ ($M = 1$): as $M \to 1$, $2M - 1 \to 1$ and the required analog filter order $N \to \infty$! Raising oversampling to $M = 8$ ($f_s = 16 f_{\text{pass}}$) widens the stopband ratio to $2M - 1 = 15$, allowing $60\text{ dB}$ rejection with just a 3rd-order filter ($N \ge 6 / (2 \log_{10} 15) = 2.55 \to 3$), followed by sharp linear-phase digital decimation.

## Quantitative Scaling & Regime Comparison

| Signal-Processing Lever | Governing Expression | Trade-Off Axis | Typical Quantitative Example | Design Verdict |
| --- | --- | --- | --- | --- |
| Lock-in bandwidth compression | $\text{SNR}_{\text{amp}} \propto \sqrt{B_{\text{in}} / B_{\text{LPF}}}$ | SNR gain vs. settling time ($\sim 5\tau_{\text{LPF}}$) | $B_{\text{in}} = 4\text{ kHz}, B_{\text{LPF}} = 0.5\text{ Hz} \to 89.4\times$ | Dominant tool for weak quasi-DC signals |
| Square vs. sine demodulator | $\frac{2}{\pi} A\cos\phi$ vs. $\frac{1}{2} A\cos\phi$ | Circuit simplicity vs. odd-harmonic pickup | Square demodulates $3f_0, 5f_0$ at $1/3, 1/5$ | Add bandpass pre-filter before square mixer |
| Near-Nyquist sampling ($M = 1.25$) | $2M - 1 = 1.5$ | Low data rate vs. huge analog $N$ | $60\text{ dB}$ at $f_c = f_{\text{pass}}$ needs $N = 17$ | Impractical analog filter; severe phase distortion |
| Moderate oversampling ($M = 8$) | $2M - 1 = 15$ | Modest ADC rate vs. simple filter | $60\text{ dB}$ at $f_c = f_{\text{pass}}$ needs $N = 3$ | Practical sweet spot for SAR ADC front ends |
| High oversampling ($M = 64$) | $2M - 1 = 127$ | High ADC rate vs. passive RC filter | $60\text{ dB}$ achieved with $N = 2$ ($84\text{ dB}$) | Standard in delta-sigma DAQ architectures |

## 3. Worked Example: Synthetic Lock-In Output and Butterworth Margin

Consider a cosine-referenced lock-in detector receiving $A_{\text{sig}} = 8.00\text{ mV}$ at $f_0 = 4.00\text{ kHz}$ with phase offset $\Delta\phi = 30^\circ$ and 1-pole output time constant $\tau_{\text{LPF}} = 0.250\text{ s}$:

1. **Demodulated DC output and ENBW:** $V_{\text{dc}} = \frac{1}{2}(8.00)\cos(30^\circ) = 3.464\text{ mV}$, while output noise bandwidth narrows to $B_{\text{LPF}} = \frac{1}{4(0.250)} = 1.00\text{ Hz}$. If input white noise arrived through a $2.00\text{ kHz}$ pre-filter, synchronous detection at $\Delta\phi = 0^\circ$ provides voltage SNR gain $\sqrt{2000 / 1.00} = 44.72\times$ ($+33.0\text{ dB}$).
2. **Butterworth anti-aliasing rate:** For a $0\text{–}100\text{ Hz}$ sensor passband ($f_{\text{pass}} = 100\text{ Hz}$) using a 3rd-order ($N = 3$) Butterworth filter at $f_c = 120\text{ Hz}$ requiring $A_{\text{dB}} = 60\text{ dB}$ rejection at $f_{\text{stop}} = f_s - 100\text{ Hz}$:
   $$f_{\text{stop}} = 120\,(10^6 - 1)^{1/6} \approx 120 \times 10.0 = 1200\text{ Hz} \implies f_s \ge 100 + 1200 = 1300\text{ Hz},$$
   corresponding to oversampling ratio $M = 1300 / 200 = 6.5$ (far above the naive $200\text{ Hz}$ Nyquist rate).

## Model Breakdown & Hardware Confounders

Real lock-in and anti-aliasing front ends encounter hardware limitations absent from idealized models:

- **Dynamic reserve and front-end overload:** Although a lock-in's narrow output filter rejects asynchronous noise by $>80\text{ dB}$, large out-of-band interferers ($60\text{ Hz}$ hum, switching spikes) can clip the input preamplifier *before* the multiplier, creating intermodulation products right at $f_0$.
- **Reference harmonic feedthrough and capacitive crosstalk:** Capacitive coupling from the excitation cable into the sensor cable injects an in-phase carrier offset indistinguishable from a genuine signal unless guarded coax and optical/differential excitation are used.
- **Active-filter op-amp GBW feedthrough:** Real Sallen–Key active low-pass filters lose stopband attenuation at megahertz frequencies because op-amp output impedance rises as open-loop gain falls; a simple passive RC pole at the ADC pin is required to block RF feedthrough.
- **Passband phase distortion near $f_c$:** High-order Butterworth filters exhibit strong group-delay peaking near $f_c$, distorting sharp time-domain pulses unless $f_c$ is placed well above $f_{\text{pass}}$ or a Bessel topology is substituted.

All filter and demodulator values above are synthetic instructional models; clinical telemetry receivers and regulatory RF compliance testing lie outside course scope.
