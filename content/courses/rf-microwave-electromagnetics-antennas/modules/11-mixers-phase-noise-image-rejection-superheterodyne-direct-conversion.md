# Mixers, Phase Noise, Image Rejection & Superheterodyne / Direct-Conversion Front-End Architecture

## Learning aims

Directly digitizing a weak $100\ \mathrm{kHz}$-wide telemetry channel riding on a $3.00\ \mathrm{GHz}$ carrier requires impractically fast high-resolution analog-to-digital converters (ADCs) and ultra-high-$Q$ tunable GHz bandpass filters ($Q = 30{,}000$!). Instead, virtually every practical RF receiver—from benchtop spectrum analyzers and MRI spectrometers to software-defined radios (SDRs)—uses a **frequency mixer** driven by a tunable **Local Oscillator (LO)** to translate the desired RF band downward to a fixed **Intermediate Frequency ($f_{\mathrm{IF}}$)** or directly to baseband ($f_{\mathrm{IF}} = 0$). Yet frequency translation introduces three insidious RF impairments that never exist in linear time-invariant filters: **image-frequency aliasing** (including a $+3\ \mathrm{dB}$ broadband LNA image-noise fold!), **quadrature I/Q amplitude/phase imbalance** limiting image rejection, and **reciprocal mixing** of local-oscillator phase noise onto strong adjacent-channel blockers! This module derives **ideal switching mixer conversion efficiency** ($(2/\pi)^2 = 40.53\%$), high- and low-side **superheterodyne image frequencies**, small-error **I/Q image-rejection ratio ($\mathrm{IRR}$)**, **reciprocal-mixing SNR limits**, and architectural trade-offs between **superheterodyne** and **direct-conversion (zero-IF)** receivers.

## Frequency translation, double-balanced switching mixers, and image folding

Multiplying an incoming RF signal $v_{\mathrm{RF}}(t) = A_{\mathrm{RF}}\cos(\omega_{\mathrm{RF}} t)$ by a local-oscillator signal at $\omega_{\mathrm{LO}}$ produces sum and difference frequencies $|\omega_{\mathrm{RF}} \pm \omega_{\mathrm{LO}}|$. In practical RF hardware, passive diode-ring or active CMOS Gilbert **double-balanced switching mixers** approximate multiplication by a unit-amplitude square wave $s(t) \in \{+1, -1\}$ at $f_{\mathrm{LO}}$ (suppressing direct LO-to-IF and RF-to-IF feedthrough via differential symmetry!). Expanding $s(t)$ into its Fourier series gives:

$$
s(t) = \frac{4}{\pi}\left(\cos(\omega_{\mathrm{LO}} t) - \frac{1}{3}\cos(3\omega_{\mathrm{LO}} t) + \frac{1}{5}\cos(5\omega_{\mathrm{LO}} t) - \cdots\right).
$$

Multiplying $\cos(\omega_{\mathrm{RF}} t)$ by the fundamental term $\frac{4}{\pi}\cos(\omega_{\mathrm{LO}} t)$ splits amplitude equally between upper ($\omega_{\mathrm{RF}} + \omega_{\mathrm{LO}}$) and lower ($|\omega_{\mathrm{RF}} - \omega_{\mathrm{LO}}|$) sidebands:

$$
v_{\mathrm{IF}}(t) = \frac{2}{\pi}\,A_{\mathrm{RF}}\,\cos\!\left((\omega_{\mathrm{RF}} - \omega_{\mathrm{LO}})\,t\right) + \frac{2}{\pi}\,A_{\mathrm{RF}}\,\cos\!\left((\omega_{\mathrm{RF}} + \omega_{\mathrm{LO}})\,t\right) + \text{odd LO harmonics}.
$$

Retaining ONLY the desired difference IF sideband yields a fundamental voltage conversion ratio of $2 / \pi = 0.6366$, capping the **ideal lossless passive switching mixer RF-to-IF power conversion efficiency** at:

$$
\eta_{\mathrm{mix,ideal}} = \left(\frac{2}{\pi}\right)^2 = 0.4053 \quad (40.53\%,\text{ or }-3.92\ \mathrm{dB}\text{ minimum conversion loss!}).
$$

Real diode-ring mixers add diode ohmic/junction losses, typically exhibiting $5.5$–$7.5\ \mathrm{dB}$ conversion loss (and comparable noise figure $F_{\mathrm{mix}} \approx 4$–$6$, explaining why an LNA MUST precede a passive mixer!).

Now examine the **image frequency problem**! Because $|\omega_{\mathrm{RF}} - \omega_{\mathrm{LO}}| = \omega_{\mathrm{IF}}$ is symmetric around $\omega_{\mathrm{LO}}$, TWO distinct RF bands—equidistant above and below $f_{\mathrm{LO}}$—down-convert simultaneously onto the EXACT same intermediate frequency $f_{\mathrm{IF}}$:
- **High-side LO injection ($f_{\mathrm{LO}} = f_{\mathrm{RF}} + f_{\mathrm{IF}}$):** the unwanted image sits above the LO at **$f_{\mathrm{im}} = f_{\mathrm{LO}} + f_{\mathrm{IF}} = f_{\mathrm{RF}} + 2\,f_{\mathrm{IF}}$**.
- **Low-side LO injection ($f_{\mathrm{LO}} = f_{\mathrm{RF}} - f_{\mathrm{IF}}$):** the unwanted image sits below the LO at **$f_{\mathrm{im}} = f_{\mathrm{LO}} - f_{\mathrm{IF}} = f_{\mathrm{RF}} - 2\,f_{\mathrm{IF}}$**.

Even if NO external transmitter is broadcasting at $f_{\mathrm{im}}$, omitting an **RF image-reject filter** between a broadband LNA and a single mixer causes the LNA's own broadband thermal noise at $f_{\mathrm{im}}$ to fold straight on top of $f_{\mathrm{IF}}$, **doubling IF thermal noise power ($+3.01\ \mathrm{dB}$ noise figure penalty!)**.

## Derivation: quadrature I/Q image rejection, LO phase-noise reciprocal mixing, and superhet vs. zero-IF

### 1. Quadrature I/Q image-rejection ratio ($\mathrm{IRR}$)

Hartley, Weaver, and digital-IF quadrature receivers suppress the image without bulky external RF filters by mixing the RF signal simultaneously with sine and cosine LO phases ($I$ and $Q$ branches) and combining them after a $90^\circ$ Hilbert shift so desired sidebands add constructively while image sidebands cancel! Suppose real circuit mismatch introduces a small fractional branch amplitude imbalance $\epsilon = \Delta A / A$ and small quadrature phase error $\Delta\phi$ (in radians, $|\epsilon|, |\Delta\phi| \ll 1$). Evaluating complex cancellation of $e^{j\omega t} + (1 + \epsilon)e^{j(\omega t + \Delta\phi)}$ versus $e^{-j\omega t} - (1 + \epsilon)e^{-j(\omega t - \Delta\phi)}$ yields the classic **linear image-rejection power ratio**:

$$
\mathrm{IRR}_{\mathrm{lin}} = \frac{1 + (1 + \epsilon)^2 + 2(1 + \epsilon)\cos\Delta\phi}{1 + (1 + \epsilon)^2 - 2(1 + \epsilon)\cos\Delta\phi} \approx \frac{4}{\epsilon^2 + (\Delta\phi)^2}, \qquad \mathrm{IRR}_{\mathrm{dB}} = 10\log_{10}(\mathrm{IRR}_{\mathrm{lin}}).
$$

Look how unforgiving analog quadrature matching is: achieving just $40\ \mathrm{dB}$ image rejection ($\mathrm{IRR}_{\mathrm{lin}} = 10{,}000$) requires holding combined $\sqrt{\epsilon^2 + \Delta\phi^2} \le 0.020$ ($< 1.4\%$ gain mismatch AND $< 0.8^\circ$ phase error!) across the entire RF band!

### 2. Local-oscillator phase noise and reciprocal mixing

Real oscillators (PLL synthesizers, VCOs, quartz clocks) do not emit infinitely thin spectral delta functions—thermal and flicker phase jitter broaden the LO into sideband **phase noise skirts** quantified by single-sideband spectral density $\mathcal{L}(\Delta f)$ (power in a $1\ \mathrm{Hz}$ bandwidth at offset $\Delta f$ divided by carrier power, in $\mathrm{Hz^{-1}}$ or $\mathrm{dBc/Hz}$). Now let a strong adjacent-channel interferer (blocker) of power $P_{\mathrm{blk}}$ arrive at frequency $f_{\mathrm{RF}} + \Delta f$ alongside a weak desired signal $P_{\mathrm{sig}}$ at $f_{\mathrm{RF}}$. When the mixer multiplies the input spectrum by the noisy LO spectrum (convolution in frequency!), the LO phase-noise skirt at offset $\Delta f$ mixes the blocker directly into the desired IF channel bandwidth $B$:

$$
P_{\mathrm{rm}} = P_{\mathrm{blk}}\,\mathcal{L}(\Delta f)\,B, \qquad \mathrm{SNR}_{\mathrm{rm}} = \frac{P_{\mathrm{sig}}}{P_{\mathrm{rm}}} = \frac{P_{\mathrm{sig}} / P_{\mathrm{blk}}}{\mathcal{L}(\Delta f)\,B}.
$$

This mechanism—**reciprocal mixing**—destroys weak-signal sensitivity even inside a perfectly linear mixer with infinite $\mathrm{IIP3}$, and explains the $+120\%$ noise-floor blow-up in Module 13 virtual-lab row `NF5`!

### 3. Superheterodyne versus direct-conversion (zero-IF) front-end architectures

| Architecture | Frequency plan | Key strength | Primary RF/analog impairment |
|---|---|---|---|
| **Single Superheterodyne** | High $f_{\mathrm{IF}}$ ($f_{\mathrm{im}} = f_{\mathrm{RF}} \pm 2 f_{\mathrm{IF}}$) | Zero DC offset, avoids $1/f$ noise, high selectivity | Requires RF image-reject filter; trade-off between high $f_{\mathrm{IF}}$ (easy image reject) and low $f_{\mathrm{IF}}$ (easy channel select) |
| **Dual Superheterodyne** | High 1st IF + low 2nd IF | Combines wide image spacing with razor-sharp narrow channel filtering | Higher BOM count, two LOs, extra spurious intermodulation products |
| **Direct-Conversion (Zero-IF)** | $f_{\mathrm{LO}} = f_{\mathrm{RF}}$, $f_{\mathrm{IF}} = 0$ (I/Q) | No external RF image filter; single-chip SDR integration | LO self-mixing DC offsets, even-order $\mathrm{IIP2}$ envelope leakage, baseband CMOS $1/f$ flicker noise, I/Q mismatch |

## Fully worked example

Calculate superheterodyne image/LO frequencies, passive switching efficiency, quadrature $\mathrm{IRR}$, and reciprocal-mixing SNR.

1. **Superheterodyne high-side image frequency ($f_{\mathrm{RF}} = 100{,}000\ \mathrm{kHz}$, $f_{\mathrm{IF}} = 10{,}700\ \mathrm{kHz}$ vs. $21{,}400\ \mathrm{kHz}$):**
   - At $f_{\mathrm{IF}} = 10{,}700\ \mathrm{kHz}$ ($10.7\ \mathrm{MHz}$), high-side LO sits at $f_{\mathrm{LO}} = 110{,}700\ \mathrm{kHz}$ and the image lies at:

$$
f_{\mathrm{im}} = f_{\mathrm{RF}} + 2\,f_{\mathrm{IF}} = 100{,}000 + 2(10{,}700) = 121{,}400\ \mathrm{kHz}\ (121.4\ \mathrm{MHz}).
$$

   - *(Doubling $f_{\mathrm{IF}}$ to $21{,}400\ \mathrm{kHz}$ pushes $f_{\mathrm{im}}$ twice as far away to $142{,}800\ \mathrm{kHz}$, relaxing RF preselector filter steepness.)*
   - For a low-side UHF ISM receiver ($f_{\mathrm{RF}} = 433{,}000\ \mathrm{kHz}$, $f_{\mathrm{IF}} = 45{,}000\ \mathrm{kHz}$), $f_{\mathrm{LO}} = 433{,}000 - 45{,}000 = 388{,}000\ \mathrm{kHz}$ ($388.0\ \mathrm{MHz}$, with image at $343.0\ \mathrm{MHz}$).

2. **Ideal lossless passive switching mixer conversion efficiency:**

$$
\eta_{\mathrm{mix,ideal}} = 100\left(\frac{2}{\pi}\right)^2 = 40.53\% \qquad (-3.92\ \mathrm{dB}).
$$

3. **Quadrature I/Q image-rejection ratio ($\Delta A / A = 0.040$, $\Delta\phi = 0.030\ \mathrm{rad}$):**

$$
\mathrm{IRR}_{\mathrm{lin}} \approx \frac{4}{(0.040)^2 + (0.030)^2} = \frac{4}{0.0016 + 0.0009} = \frac{4}{0.0025} = 1600 \qquad (32.04\ \mathrm{dB}).
$$

4. **Reciprocal-mixing SNR ($P_{\mathrm{sig}}/P_{\mathrm{blk}} = 1.00 \times 10^{-4}$, $\mathcal{L}(\Delta f) = 1.00 \times 10^{-12}\ \mathrm{Hz^{-1}}$, $B = 200\ \mathrm{kHz}$):**

$$
\mathrm{SNR}_{\mathrm{rm}} = \frac{1.00 \times 10^{-4}}{(1.00 \times 10^{-12})\,(2.00 \times 10^5)} = \frac{1.00 \times 10^{-4}}{2.00 \times 10^{-7}} = 500.0 \qquad (27.0\ \mathrm{dB}).
$$

   Even with a quiet $-120\ \mathrm{dBc/Hz}$ synthesizer, a strong $+40\ \mathrm{dB}$ adjacent blocker caps achievable SNR at $27\ \mathrm{dB}$!

## Regimes, assumptions, and non-regulatory scope boundaries

Real receiver frequency planning must also map higher-order **spurious mixing products** ($|m f_{\mathrm{RF}} \pm n f_{\mathrm{LO}}| = f_{\mathrm{IF}}$) and **LO leakage** radiating backward through the LNA out the receive antenna (which can violate unintentional-radiator EMC limits if reverse isolation $|S_{12}|$ is weak!). All mixer, LO, and receiver examples in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational exercises (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no FCC/ITU RF transmitter/receiver authorization, medical-MRI SAR safety clearance, CISPR/MIL-STD regulatory EMC certification, PE design stamp, university academic credit, or HR credentialing**.
