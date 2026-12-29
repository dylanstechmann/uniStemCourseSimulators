# Thermal Noise (k_B T B), Noise Figure, Friis Cascaded Receiver Noise & Dynamic Range (IIP3 / SFDR)

## Learning aims

Suppose your Module 9 Friis link budget delivers $4.55\ \mathrm{pW}$ ($4.55 \times 10^{-12}\ \mathrm{W}$, or $-83.4\ \mathrm{dBm}$) into an S-band instrumentation receiver antenna—can you reliably detect that weak telemetry carrier? The answer is set by two fundamental boundaries defining the receiver's usable **dynamic range**. At the **bottom** sits inescapable **Johnson–Nyquist thermal noise** ($k_B T B$) emitted by warm resistors, lossy coaxial feedlines, and noisy amplifier transistors, quantified via **equivalent noise temperature ($T_e$)** and **Friis's cascaded noise factor ($F_{\mathrm{cas}}$)**. At the **top** sits transistor nonlinearity: two strong adjacent-channel interferers at $f_1$ and $f_2$ generate cubic **third-order intermodulation products (IM3)** at $2f_1 - f_2$ and $2f_2 - f_1$ that fall straight into your desired channel, quantified via **input-referred third-order intercept ($\mathrm{IIP3}$)** and **Spurious-Free Dynamic Range ($\mathrm{SFDR}$)**! Crucially, raising low-noise amplifier (LNA) gain $G_1$ pushes the noise floor *down* while pushing the mixer intermodulation ceiling *down* too—creating the central sensitivity-versus-linearity trade-off of every RF front-end. This module derives thermal noise power, Friis multi-stage noise cascades, pre-LNA passive loss multiplication, cascaded $\mathrm{IIP3}$, and voltage/power $\mathrm{SFDR}$.

## Johnson–Nyquist thermal noise, noise factor, and equivalent noise temperature

Thermal agitation of conduction electrons inside any resistor $R$ at physical Kelvin temperature $T$ creates a white Gaussian open-circuit RMS noise voltage across noise bandwidth $B$ ($\mathrm{Hz}$, valid for $h f \ll k_B T$, holding cleanly up through hundreds of GHz at room temperature, with Boltzmann constant $k_B = 1.380649 \times 10^{-23}\ \mathrm{J/K}$):

$$
v_{n,\mathrm{rms}} = \sqrt{4\,k_B\,T\,R\,B}.
$$

Connect that noisy resistor to a noiseless conjugate-matched load $R_L = R$: half the open-circuit voltage drops across $R_L$, yielding **maximum available thermal noise power** $P_n = (v_{n,\mathrm{rms}}/2)^2 / R$:

$$
P_n = k_B\,T\,B \qquad (\text{strictly independent of } R!).
$$

At IEEE standard reference temperature $T_0 = 290.0\ \mathrm{K}$, thermal noise power spectral density is $k_B T_0 = 4.0039 \times 10^{-21}\ \mathrm{W/Hz}$ ($-173.98\ \mathrm{dBm/Hz}$)—a universal RF benchmark! Across a $1.00\ \mathrm{MHz}$ ($1000\ \mathrm{kHz}$) channel, standard thermal floor is $4.004 \times 10^{-15}\ \mathrm{W}$ ($-114.0\ \mathrm{dBm}$).

A real linear RF two-port stage of available power gain $G$ adds internal noise power $N_{\mathrm{added}}$ referred to its output. **Linear noise factor $F \ge 1$**, decibel **Noise Figure $\mathrm{NF}$**, and **equivalent input noise temperature $T_e$** (the hypothetical extra Kelvin temperature on a matched input source producing the same output noise) are exact algebraic equivalents:

$$
F \equiv \frac{\mathrm{SNR}_{\mathrm{in}}}{\mathrm{SNR}_{\mathrm{out}}}\Bigg|_{T_{\mathrm{src}}=T_0} = 1 + \frac{N_{\mathrm{added}}}{G\,k_B\,T_0\,B}, \qquad \mathrm{NF} = 10\log_{10}(F), \qquad T_e = T_0\,(F - 1).
$$

When a receiver connects to an antenna viewing a sky or chamber background of brightness temperature $T_A$ (for instance, $T_A = 150\ \mathrm{K}$ for an upward-tilted telemetry dish or $T_A = 290\ \mathrm{K}$ for a horizon-pointing terrestrial antenna), total input-referred **system noise temperature** is $T_{\mathrm{sys}} = T_A + T_e$, and input-referred system thermal noise power is $N_{\mathrm{sys}} = k_B T_{\mathrm{sys}} B$.

## Derivation: Friis cascaded noise factor, pre-LNA loss penalty, cascaded $\mathrm{IIP3}$, and $\mathrm{SFDR}$

### 1. Three-stage Friis noise cascade and pre-LNA passive loss multiplication

Cascade three linear stages having linear available power gains $(G_1, G_2, G_3)$ and linear noise factors $(F_1, F_2, F_3)$ (internal input-referred temperatures $T_{e,k} = T_0(F_k - 1)$). Referring Stage 2's added noise back to Stage 1's input divides by $G_1$; referring Stage 3's added noise back to Stage 1's input divides by $G_1 G_2$:

$$
T_{e,\mathrm{cas}} = T_{e,1} + \frac{T_{e,2}}{G_1} + \frac{T_{e,3}}{G_1\,G_2} \quad \implies \quad F_{\mathrm{cas}} = F_1 + \frac{F_2 - 1}{G_1} + \frac{F_3 - 1}{G_1\,G_2}.
$$

Watch out for the classic examination bug: NEVER forget the **$-1$** in $(F_k - 1)$! Stage 1 already accounts for the source's $k_B T_0 B$ input noise, so downstream stages contribute ONLY their *excess* noise $(F_k - 1)$.

Now consider a passive lossy component (coax cable, bandpass filter, switch, or connector mismatch) at room temperature $T_0 = 290\ \mathrm{K}$ having linear power loss factor $L_0 = 1 / G_0 \ge 1$. Because a passive network in thermal equilibrium at $T_0$ terminated in a $T_0$ source MUST output exactly $k_B T_0 B$ of total thermal noise ($G_0 k_B T_0 B + N_{\mathrm{added}} = k_B T_0 B$), its noise factor equals its loss factor identically: **$F_0 = L_0$** ($T_{e,0} = T_0(L_0 - 1)$)! Placing that lossy cable **ahead** of an LNA/mixer chain $(F_1, G_1, F_2)$ yields:

$$
F_{\mathrm{tot}} = L_0 + \frac{F_1 - 1}{1 / L_0} + \frac{F_2 - 1}{(1/L_0)\,G_1} = L_0\left(F_1 + \frac{F_2 - 1}{G_1}\right)!
$$

Look at the brutal asymmetry: **passive loss $L_0$ BEFORE the LNA multiplies the ENTIRE receiver's noise factor directly** (adding $L_0\ \mathrm{dB}$ straight onto system Noise Figure!), whereas the exact same cable placed *after* a $G_1 = 20$ LNA is suppressed by $20\times$! That single equation explains why sensitive RF systems mount LNAs right at the antenna feedhorn or MRI coil preamplifier board!

### 2. Third-order intermodulation ($\mathrm{IM3}$), cascaded $\mathrm{IIP3}$, and $\mathrm{SFDR}$

Expand a weakly nonlinear amplifier output as a memoryless Taylor series $v_{\mathrm{out}} = \alpha_1 v_{\mathrm{in}} + \alpha_2 v_{\mathrm{in}}^2 + \alpha_3 v_{\mathrm{in}}^3$ driven by two equal-amplitude tones $v_{\mathrm{in}} = A(\cos\omega_1 t + \cos\omega_2 t)$ closely spaced near the desired channel. Even-order $\alpha_2$ products fall near DC and $2\omega$ (easily filtered out in a narrowband superheterodyne), whereas cubic $\alpha_3$ expansion produces in-band **third-order intermodulation (IM3)** tones at **$2\omega_1 - \omega_2$** and **$2\omega_2 - \omega_1$** with amplitude $\frac{3}{4}|\alpha_3| A^3$! Because fundamental output power scales as $P_{\mathrm{out}} \propto A^2 \propto P_{\mathrm{in}}$ (1:1 slope in dB) while IM3 output power scales as $P_{\mathrm{IM3}} \propto A^6 \propto P_{\mathrm{in}}^3$ (**3:1 slope in dB**: $+3\ \mathrm{dB}$ input jump causes $+9\ \mathrm{dB}$, or $8\times$, IM3 jump!), extrapolating both small-signal lines defines the hypothetical **Input Third-Order Intercept Point ($\mathrm{IIP3}$)** where $P_{\mathrm{IM3}} = P_{\mathrm{out}}$:

$$
P_{\mathrm{IM3,in}} = \frac{P_{\mathrm{in}}^3}{\mathrm{IIP3}^2} \quad \text{(linear power units)}.
$$

When Stage 1 (gain $G_1$, intercept $\mathrm{IIP3}_1$) drives Stage 2 (intercept $\mathrm{IIP3}_2$), worst-case coherent distortion voltages add directly, yielding the classic **cascaded input-referred $\mathrm{IIP3}$** formula:

$$
\frac{1}{\mathrm{IIP3}_{\mathrm{cas}}} = \frac{1}{\mathrm{IIP3}_1} + \frac{G_1}{\mathrm{IIP3}_2}.
$$

Notice the exact opposite scaling of $G_1$ compared to Friis noise! Raising LNA gain $G_1$ improves noise figure by crushing $(F_2 - 1)/G_1$, yet simultaneously *degrades* $\mathrm{IIP3}_{\mathrm{cas}}$ by multiplying interferers into Stage 2! (Conversely, placing passive attenuation $L_{\mathrm{pre}}$ ahead of the LNA *raises* antenna-referred $\mathrm{IIP3}_{\mathrm{ant}} = L_{\mathrm{pre}}\,\mathrm{IIP3}_{\mathrm{cas}}$ while degrading noise!)

Finally, setting input-referred IM3 distortion power equal to the thermal noise floor ($P_{\mathrm{in}}^3 / \mathrm{IIP3}^2 = N_{\mathrm{sys}}$) solves for the maximum distortion-free two-tone input power $P_{\mathrm{max}} = (\mathrm{IIP3}^2 N_{\mathrm{sys}})^{1/3}$. Dividing $P_{\mathrm{max}}$ by $N_{\mathrm{sys}}$ defines **Spurious-Free Dynamic Range** in linear power ratio ($\mathrm{SFDR}_{\mathrm{lin}}$), linear voltage ratio ($\mathrm{SFDR}_V = \sqrt{\mathrm{SFDR}_{\mathrm{lin}}}$), and decibels:

$$
\mathrm{SFDR}_{\mathrm{lin}} = \left(\frac{\mathrm{IIP3}}{N_{\mathrm{sys}}}\right)^{2/3}, \qquad \mathrm{SFDR}_V = \left(\frac{\mathrm{IIP3}}{N_{\mathrm{sys}}}\right)^{1/3}, \qquad \mathrm{SFDR}_{\mathrm{dB}} = 20\log_{10}(\mathrm{SFDR}_V) = \frac{2}{3}\left(\mathrm{IIP3}_{\mathrm{dBm}} - N_{\mathrm{sys,dBm}}\right).
$$

## Fully worked example

Evaluate thermal resistor noise voltage, equivalent noise temperature, two-stage Friis noise, pre-LNA loss penalty, and cascaded $\mathrm{IIP3}$ ($k_B = 1.380649 \times 10^{-23}\ \mathrm{J/K}$, $T_0 = 290.0\ \mathrm{K}$).

1. **Johnson–Nyquist open-circuit RMS voltage ($R = 100{,}000\ \Omega$, $T = 300.0\ \mathrm{K}$, $B = 25{,}000\ \mathrm{kHz}$):**

$$
v_{n,\mathrm{rms}} = \sqrt{4\,(1.38065 \times 10^{-23})\,(300.0)\,(1.00 \times 10^5)\,(2.50 \times 10^7)} = \sqrt{4.1419 \times 10^{-8}} = 2.035 \times 10^{-4}\ \mathrm{V} = 0.2035\ \mathrm{mV}.
$$

2. **Equivalent input noise temperature for $F = 1.80$ ($\mathrm{NF} = 2.55\ \mathrm{dB}$):**

$$
T_e = 290.0\,(1.80 - 1.0) = 232.0\ \mathrm{K}.
$$

3. **Two-stage LNA + mixer Friis noise factor ($F_1 = 1.40$, $G_1 = 20.0$, $F_2 = 6.00$) and pre-LNA loss ($L_0 = 1.50$):**
   - Without pre-LNA loss:

$$
F_{\mathrm{cas}} = 1.40 + \frac{6.00 - 1.0}{20.0} = 1.40 + 0.250 = 1.650 \qquad (\mathrm{NF} = 2.17\ \mathrm{dB}).
$$

   - *(Dropping LNA gain to $G_1 = 10.0$ raises $F_{\mathrm{cas}} = 1.40 + 5.00/10.0 = 1.900$.)*
   - Inserting $L_0 = 1.50$ ($1.76\ \mathrm{dB}$) loss ahead of the LNA multiplies $F_{\mathrm{cas}}$ straight up:

$$
F_{\mathrm{tot}} = 1.50 \times 1.650 = 2.475 \qquad (\mathrm{NF} = 3.94\ \mathrm{dB} = 2.17 + 1.76\ \mathrm{dB}!).
$$

4. **Cascaded input-referred $\mathrm{IIP3}$ ($\mathrm{IIP3}_1 = 10{,}000\ \mu\mathrm{J/s}$, $G_1 = 20.0$, $\mathrm{IIP3}_2 = 80{,}000\ \mu\mathrm{J/s}$):**

$$
\frac{1}{\mathrm{IIP3}_{\mathrm{cas}}} = \frac{1}{10{,}000} + \frac{20.0}{80{,}000} = 1.00 \times 10^{-4} + 2.50 \times 10^{-4} = 3.50 \times 10^{-4}\ (\mu\mathrm{J/s})^{-1},
$$

$$
\mathrm{IIP3}_{\mathrm{cas}} = 2857\ \mu\mathrm{J/s}\ (2.857\ \mathrm{mW} = +4.56\ \mathrm{dBm}).
$$

   Even though the mixer's standalone $\mathrm{IIP3}_2$ is $8\times$ larger than the LNA's, LNA gain $G_1 = 20$ makes the mixer supply $71\%$ of total front-end nonlinearity!

## Regimes, assumptions, and non-regulatory scope boundaries

Friis's formula assumes matched linear impedance noise sources (neglecting source-reflection noise-parameter optimization $\Gamma_{\mathrm{opt}}$ and $R_n$) and breaks down when strong out-of-band blockers push the LNA into $1\ \mathrm{dB}$ gain compression ($P_{1\mathrm{dB}} \approx \mathrm{IIP3} - 9.6\ \mathrm{dB}$ for cubic memoryless nonlinearity) or when local-oscillator phase noise causes reciprocal mixing (Module 11 and Virtual Lab `NF5`). All noise-figure and linearity examples in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational models (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no FCC/ITU RF authorization, medical-MRI SAR safety clearance, CISPR/MIL-STD EMC certification, PE design stamp, university academic credit, or HR credentialing**.
