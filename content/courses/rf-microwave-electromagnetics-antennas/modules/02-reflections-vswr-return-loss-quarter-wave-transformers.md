# Reflections, Standing-Wave Ratio (VSWR), Return Loss & Quarter-Wave Transformers

## Learning aims

Sending an electromagnetic wave down a lossless $50\ \Omega$ coaxial cable is only half the story: what happens the instant that traveling wave strikes a load impedance $Z_L \neq Z_0$—such as a mismatched resonant dipole antenna, a detuned NMR/MRI RF probe, or a broken solder joint? Because the load enforces its own voltage-to-current ratio $V(0)/I(0) = Z_L$ that disagrees with the cable's forward-wave ratio $Z_0$, Maxwell's boundary conditions force part of the incident energy to bounce backward as a reflected wave $V_0^- e^{+j\beta z}$. Superposing forward and reflected waves creates stationary **voltage standing waves** whose peaks can arc across connector dielectrics while reflected RF power flows straight back into a transmitter power amplifier—or wastes precious microvolts of signal on a receive link! This module derives the **complex reflection coefficient** ($\Gamma_L$), **Voltage Standing-Wave Ratio** ($\mathrm{VSWR}$), **Return Loss** ($\mathrm{RL}$), exact **reflected and transmitted power fractions** ($|\Gamma_L|^2$ and $1 - |\Gamma_L|^2$), the **lossless input impedance transformation equation** ($Z_{\mathrm{in}}(\ell)$), and the design and fractional bandwidth roll-off of **single-section quarter-wave transformers**.

## Standing waves, return loss, and power transfer at mismatched ports

Place the load termination $Z_L = R_L + j X_L$ at coordinate $z = 0$ and measure distance $d = -z \ge 0$ backward from the load toward the RF generator along a lossless transmission line of real characteristic impedance $Z_0$ and phase constant $\beta = 2\pi / \lambda_g$. Evaluating the forward and backward wave phasors at $z = 0$ yields $V(0) = V_0^+ + V_0^-$ and $I(0) = (V_0^+ - V_0^-) / Z_0$. Enforcing Ohm's law $Z_L = V(0) / I(0)$ solves uniquely for the **load voltage reflection coefficient** $\Gamma_L$:

$$
\Gamma_L \equiv \frac{V_0^-}{V_0^+} = \frac{Z_L - Z_0}{Z_L + Z_0} = |\Gamma_L|\,e^{j\theta_\Gamma}.
$$

Inspect four canonical limiting loads immediately:
- **Matched load ($Z_L = Z_0$):** $\Gamma_L = 0$—zero reflected wave, flat voltage amplitude along the entire line, $100\%$ incident power absorbed.
- **Ideal short circuit ($Z_L = 0$):** $\Gamma_L = -1$ ($|\Gamma_L| = 1$, $\theta_\Gamma = \pi$)—total phase-inverted voltage reflection, forcing $V(0) = 0$ (a voltage null right at the short) and doubling current at the load.
- **Ideal open circuit ($Z_L \to \infty$):** $\Gamma_L = +1$ ($|\Gamma_L| = 1$, $\theta_\Gamma = 0$)—total in-phase voltage reflection, doubling voltage at the open end while forcing $I(0) = 0$.
- **Purely reactive load ($Z_L = j X_L$):** $|\Gamma_L| = |jX_L - Z_0| / |jX_L + Z_0| = 1$—since a lossless capacitor or inductor cannot dissipate average real power, $100\%$ of incident RF power reflects back with a reactance-dependent phase shift!

In practical RF instrumentation, mismatch quality is reported in three equivalent scalar ways: reflection magnitude $|\Gamma_L|$, **Voltage Standing-Wave Ratio** ($\mathrm{VSWR} \in [1, \infty)$), and positive decibel **Return Loss** ($\mathrm{RL}$):

| Load match quality | $|\Gamma_L|$ | $\mathrm{VSWR}$ | Return Loss $\mathrm{RL}$ ($\mathrm{dB}$) | Reflected power $|\Gamma_L|^2$ ($\%$) | Transmitted power $1 - |\Gamma_L|^2$ ($\%$) |
|---|---:|---:|---:|---:|---:|
| Perfect match ($50\ \Omega$) | $0.000$ | $1.000$ | $\infty$ | $0.0\%$ | $100.0\%$ |
| Tight RF bench match | $0.100$ | $1.222$ | $20.0\ \mathrm{dB}$ | $1.0\%$ | $99.0\%$ |
| Standard antenna spec | $0.200$ | $1.500$ | $14.0\ \mathrm{dB}$ | $4.0\%$ | $96.0\%$ |
| Moderate mismatch ($100\ \Omega$) | $0.333$ | $2.000$ | $9.54\ \mathrm{dB}$ | $11.1\%$ | $88.9\%$ |
| Complex $50 + j50\ \Omega$ | $0.447$ | $2.618$ | $6.99\ \mathrm{dB}$ | $20.0\%$ | $80.0\%$ |
| Severe mismatch ($150\ \Omega$) | $0.500$ | $3.000$ | $6.02\ \mathrm{dB}$ | $25.0\%$ | $75.0\%$ |

Notice the sign convention for Return Loss carefully: $\mathrm{RL} = -20\log_{10}(|\Gamma_L|) \ge 0$ for passive loads! A **larger** positive Return Loss ($20\ \mathrm{dB}$ vs. $10\ \mathrm{dB}$) means a **smaller** reflected wave ($1\%$ vs. $10\%$ reflected power) and a far better match. (On VNA displays plotting $20\log_{10}|S_{11}| = -\mathrm{RL}$, better matches appear as deeper negative dips such as $-20\ \mathrm{dB}$.)

## Derivation: standing-wave envelope, net power conservation, input impedance, and quarter-wave transformers

### 1. Standing-wave amplitude pattern and VSWR

At distance $d = -z$ back from the load on a lossless line, the voltage phasor is

$$
V(-d) = V_0^+\,e^{+j\beta d}\left(1 + \Gamma_L\,e^{-j 2\beta d}\right) = V_0^+\,e^{+j\beta d}\left(1 + |\Gamma_L|\,e^{j(\theta_\Gamma - 2\beta d)}\right).
$$

Its magnitude $|V(-d)|$ oscillates constructively and destructively as the phase angle $\psi(d) = \theta_\Gamma - 2\beta d$ sweeps with position $d$:
- Maximum voltage $|V|_{\max} = |V_0^+|(1 + |\Gamma_L|)$ occurs wherever $\theta_\Gamma - 2\beta d = 2n\pi$.
- Minimum voltage $|V|_{\min} = |V_0^+|(1 - |\Gamma_L|)$ occurs wherever $\theta_\Gamma - 2\beta d = (2n + 1)\pi$.

Adjacent maxima (or adjacent minima) satisfy $2\beta\,\Delta d = 2\pi$, spacing them by exactly **half a guided wavelength** ($\Delta d = \lambda_g / 2$), while a maximum and the neighboring minimum are separated by $\lambda_g / 4$. Taking the ratio of peak to trough voltage defines **VSWR**:

$$
\mathrm{VSWR} = \frac{|V|_{\max}}{|V|_{\min}} = \frac{1 + |\Gamma_L|}{1 - |\Gamma_L|} \quad \iff \quad |\Gamma_L| = \frac{\mathrm{VSWR} - 1}{\mathrm{VSWR} + 1}.
$$

### 2. Time-averaged power flow and transmitted power fraction

Evaluating time-averaged real RF power $P_{\mathrm{avg}} = \frac{1}{2}\operatorname{Re}\{V(-d)\,I^*(-d)\}$ along the lossless line gives cross-terms proportional to $\operatorname{Re}\{\Gamma_L e^{-j2\beta d} - \Gamma_L^* e^{+j2\beta d}\} = 0$, proving that forward and backward waves carry **strictly additive orthogonal real power**:

$$
P_{\mathrm{avg}} = \frac{|V_0^+|^2}{2 Z_0}\left(1 - |\Gamma_L|^2\right) = P_{\mathrm{inc}} - P_{\mathrm{ref}}, \qquad \frac{P_{\mathrm{ref}}}{P_{\mathrm{inc}}} = |\Gamma_L|^2, \qquad T_P \equiv \frac{P_{\mathrm{avg}}}{P_{\mathrm{inc}}} = 1 - |\Gamma_L|^2.
$$

For a purely real resistive load $Z_L > 0$ on a real lossless line $Z_0 > 0$, substituting $\Gamma_L = (Z_L - Z_0)/(Z_L + Z_0)$ simplifies the transmitted power fraction algebraically into a classic symmetric rational identity:

$$
T_P = 1 - \left(\frac{Z_L - Z_0}{Z_L + Z_0}\right)^2 = \frac{(Z_L + Z_0)^2 - (Z_L - Z_0)^2}{(Z_L + Z_0)^2} = \frac{4\,Z_L\,Z_0}{(Z_L + Z_0)^2}.
$$

Verify its limits immediately: $T_P = 1$ at $Z_L = Z_0$, $T_P \to 0$ as $Z_L \to 0$ or $Z_L \to \infty$, and $T_P$ is invariant under reciprocal impedance inversion $Z_L/Z_0 \leftrightarrow Z_0/Z_L$ (so $100\ \Omega$ and $25\ \Omega$ on a $50\ \Omega$ line transmit identical $88.9\%$ power!).

### 3. Lossless input impedance transformation and quarter-wave transformer

Dividing $V(-d)$ by $I(-d)$ at distance $\ell$ from the load produces the fundamental **lossless transmission-line impedance equation**:

$$
Z_{\mathrm{in}}(\ell) = \frac{V(-\ell)}{I(-\ell)} = Z_0\,\frac{Z_L + j Z_0 \tan(\beta\ell)}{Z_0 + j Z_L \tan(\beta\ell)}.
$$

Inspect two extraordinary special electrical lengths:
- **Half-wave repeater ($\ell = \lambda_g / 2$, $\beta\ell = \pi$, $\tan\pi = 0$):** $Z_{\mathrm{in}}(\lambda_g/2) = Z_L$! Adding a lossless half-wavelength cable of ANY impedance reproduces $Z_L$ identically at the input—it never removes a load mismatch!
- **Quarter-wave impedance inverter ($\ell = \lambda_g / 4$, $\beta\ell = \pi/2$, $\tan(\beta\ell) \to \infty$):** Dividing numerator and denominator by $\tan(\beta\ell)$ gives exact **impedance inversion**:

$$
Z_{\mathrm{in}}\!\left(\frac{\lambda_g}{4}\right) = \frac{Z_0^2}{Z_L}.
$$

A quarter-wave line turns a short circuit into an open circuit (forming narrowband RF choke stubs), turns an open into a short, and turns a low resistance into a high resistance! Now insert a dedicated quarter-wave matching section of characteristic impedance $Z_Q$ and length $\ell = \lambda_g / 4$ between a real feedline $Z_0$ and a real load resistance $R_L$. Setting $Z_{\mathrm{in}} = Z_Q^2 / R_L = Z_0$ solves uniquely for the **geometric-mean quarter-wave transformer**:

$$
Z_Q = \sqrt{Z_0\,R_L}, \qquad \ell = \frac{\lambda_g}{4} = \frac{c}{4\,f_0\,\sqrt{\varepsilon_{\mathrm{eff}}}}.
$$

What happens off center frequency ($f \neq f_0$)? Because electrical length shifts linearly with frequency as $\theta = \beta\ell = \frac{\pi}{2}\frac{f}{f_0}$, $\tan\theta$ becomes finite and introduces reactive mismatch! Near $f_0$, the input reflection magnitude obeys $|\Gamma(\theta)| \approx \frac{|R_L - Z_0|}{2\sqrt{Z_0 R_L}}|\cos\theta|$. Defining fractional bandwidth $\Delta f / f_0$ for maximum tolerable reflection $\Gamma_m$ yields:

$$
\frac{\Delta f}{f_0} = 2 - \frac{4}{\pi}\arccos\!\left[\frac{\Gamma_m}{\sqrt{1 - \Gamma_m^2}}\,\frac{2\sqrt{Z_0 R_L}}{|R_L - Z_0|}\right].
$$

Thus larger impedance step ratios $R_L / Z_0$ shrink usable quarter-wave bandwidth sharply—motivating multi-section binomial (maximally flat) and Chebyshev (equal-ripple) stepped transformers or Klopfenstein tapers in broadband microwave systems!

## Fully worked example

Evaluate mismatch metrics, complex reflected power, quarter-wave transformer sizing, and quarter-wave impedance inversion on a $Z_0 = 50.0\ \Omega$ bench system ($c = 2.99792458 \times 10^8\ \mathrm{m/s}$).

1. **Resistive load reflection and VSWR ($Z_L = 150.0\ \Omega$ vs. $100.0\ \Omega$):**
   - At $Z_L = 150.0\ \Omega$:

$$
\Gamma_L = \frac{150.0 - 50.0}{150.0 + 50.0} = +0.500, \qquad \mathrm{VSWR} = \frac{1 + 0.500}{1 - 0.500} = 3.00, \qquad \mathrm{RL} = -20\log_{10}(0.500) = 6.02\ \mathrm{dB}.
$$

   - Reflected power is $|\Gamma_L|^2 = 25.0\%$, and transmitted power is $T_P = 4(150)(50)/(200)^2 = 30{,}000/40{,}000 = 75.0\%$.
   - *(Compare $Z_L = 100.0\ \Omega$: $\Gamma_L = 50/150 = 1/3$, yielding $\mathrm{VSWR} = (4/3)/(2/3) = 2.00$ and $88.9\%$ power delivery.)*

2. **Complex load reflected power fraction ($Z_L = 50.0 + j50.0\ \Omega$ on $50.0\ \Omega$ line):**
   - Complex reflection coefficient:

$$
\Gamma_L = \frac{(50.0 + j50.0) - 50.0}{(50.0 + j50.0) + 50.0} = \frac{j50.0}{100.0 + j50.0}, \qquad |\Gamma_L|^2 = \frac{50.0^2}{100.0^2 + 50.0^2} = \frac{2500}{12{,}500} = 0.200.
$$

   - Exactly **$20.0\%$** of incident RF power reflects back toward the source ($|\Gamma_L| = 0.4472$, $\mathrm{VSWR} = 2.618$, $\mathrm{RL} = 6.99\ \mathrm{dB}$), even though the load's real resistance equals $50\ \Omega$! Uncanceled reactive impedance ($+j50\ \Omega$) alone wastes one-fifth of transmitter power.

3. **Single-section quarter-wave transformer ($Z_0 = 50.0\ \Omega \to R_L = 125.0\ \Omega$ at $f_0 = 1{,}000{,}000\ \mathrm{kHz}$, $\varepsilon_{\mathrm{eff}} = 4.00$):**
   - Required characteristic impedance:

$$
Z_Q = \sqrt{50.0 \times 125.0} = \sqrt{6250} = 79.06\ \Omega.
$$

   - Guided wavelength and physical quarter-wave length:

$$
\lambda_g = \frac{2.99792458 \times 10^8}{(1.00 \times 10^9)\sqrt{4.00}} = 0.14990\ \mathrm{m} = 149.90\ \mathrm{mm}, \qquad \ell = \frac{\lambda_g}{4} = 37.47\ \mathrm{mm}.
$$

4. **Quarter-wave impedance inverter check ($Z_0 = 50.0\ \Omega$, $Z_L = 25.0\ \Omega$, $\ell = \lambda_g / 4$):**
   - Looking into the generator end of a quarter-wave $50\ \Omega$ section terminated in $25.0\ \Omega$ yields $Z_{\mathrm{in}} = 50.0^2 / 25.0 = 2500 / 25.0 = 100.0\ \Omega$.

## Regimes, assumptions, and non-regulatory scope boundaries

A quarter-wave transformer matches **purely real** loads directly; if $Z_L = R_L + j X_L$ is complex, you must either shift along a feedline to a voltage maximum/minimum where $Z_{\mathrm{in}}$ becomes purely real first, or cancel $X_L$ with a reactive stub (Module 3). Furthermore, real quarter-wave microstrip steps experience junction fringing capacitance and finite ohmic attenuation $\alpha\ell$ that slightly shorten the physical optimal length and cap peak return loss. All reflection, VSWR, and transformer examples in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational models (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no FCC/ITU RF transmitter authorization, medical-MRI SAR safety clearance, CISPR/MIL-STD regulatory EMC certification, PE design stamp, university academic credit, or HR credentialing**.
