# Phasors, loading and measurement inference

## Learning objectives

1. Calculate impedance and voltage transfer with an explicit phasor convention.
2. Distinguish peak, RMS and time-averaged power in resistive and reactive elements.
3. Separate circuit loading, reporting calibration and unsupported biological inference.

## State the convention

For a sinusoidal steady state at angular frequency $\omega$, represent any real sinusoid as the real part of a complex peak phasor multiplying $e^{j\omega t}$, with $j^2 = -1$:

$$
\begin{aligned}
v(t) &= \operatorname{Re}\!\left[\tilde{V}\,e^{j\omega t}\right] = |\tilde{V}|\cos(\omega t + \angle\tilde{V}), \\
Z_R &= R, \qquad Z_C = \frac{1}{j\omega C}, \qquad Z_L = j\omega L.
\end{aligned}
$$

Here complex amplitudes $\tilde{V}$ and $\tilde{I}$ are peak amplitudes. Changing the time convention (for instance using $e^{-i\omega t}$) flips algebraic signs of reactive impedances and phases, so every phase statement must retain its declared convention.

A phasor describes a steady single-frequency sinusoidal component rather than a switch-on transient. It cannot by itself supply an initial capacitor voltage or predict every response to a discontinuous step. The preceding RC and RL time-domain lessons describe those state-dependent transitions; steady phasors provide a complementary frequency-domain calculation under steady sinusoidal drive.

## A parallel input and a series source

Stipulate a synthetic source resistance $R_s = 100\,\mathrm{k}\Omega$ driving an instrument input modeled as resistance $R_{\mathrm{in}} = 1.0\,\mathrm{M}\Omega$ in parallel with capacitance $C_{\mathrm{in}} = 1.0\,\mu\mathrm{F}$. Let the open-circuit source sinusoid have peak amplitude $V_s = 1.0\,\mathrm{V}$ at angular frequency $\omega = 10\,\mathrm{rad/s}$. Combining the parallel input branches via total input admittance $Y_{\mathrm{in}} = Z_{\mathrm{in}}^{-1} = R_{\mathrm{in}}^{-1} + j\omega C_{\mathrm{in}}$ gives the source-to-input voltage transfer function:

$$
\begin{aligned}
Y_{\mathrm{in}} &= \frac{1}{R_{\mathrm{in}}} + j\omega C_{\mathrm{in}}, \qquad Z_{\mathrm{in}} = \frac{1}{Y_{\mathrm{in}}}, \\
H(j\omega) &= \frac{\tilde{V}_{\mathrm{in}}}{\tilde{V}_s}
= \frac{Z_{\mathrm{in}}}{R_s + Z_{\mathrm{in}}}
= \frac{1}{1 + R_s Y_{\mathrm{in}}}
= \frac{1}{1 + \dfrac{R_s}{R_{\mathrm{in}}} + j\omega R_s C_{\mathrm{in}}}.
\end{aligned}
$$

The series drop across $R_s$ depends on the complete current entering both $R_{\mathrm{in}}$ and $C_{\mathrm{in}}$, not on $R_{\mathrm{in}}$ alone. Substituting the stipulated values at $\omega = 10\,\mathrm{rad/s}$ (where $R_s/R_{\mathrm{in}} = 0.10$ and $\omega R_s C_{\mathrm{in}} = 10(10^5)(10^{-6}) = 1.0$) yields

$$
\begin{aligned}
H(j10) &= \frac{1}{1.1 + j\,1.0}, \\
|H(j10)| &= \frac{1}{\sqrt{1.1^2 + 1.0^2}} = \frac{1}{\sqrt{2.21}} \approx 0.672673, \\
\angle H(j10) &= -\arctan\!\left(\frac{1.0}{1.1}\right) \approx -42.273689^\circ.
\end{aligned}
$$

Thus the input peak amplitude is $|\tilde{V}_{\mathrm{in}}| \approx 0.672673\,\mathrm{V}$, lagging the source by $42.273689^\circ$ under the $e^{j\omega t}$ convention.

At DC ($\omega \to 0$), the transfer tends to the resistive divider gain $H_0 = R_{\mathrm{in}}/(R_s + R_{\mathrm{in}}) = 10/11 \approx 0.909091$. At high frequency ($\omega \to \infty$), the shunting reactance $1/(\omega C_{\mathrm{in}})$ drops toward zero and attenuation increases without bound. A large DC input resistance therefore does not establish negligible loading at all frequencies; input capacitance imposes a physical low-pass filter even when reporting gain is perfectly calibrated.

## A pole and a steady-state loss

Factoring the DC loading gain $H_0$ out of the denominator casts $H(j\omega)$ into standard single-pole form:

$$
\begin{aligned}
H(j\omega) &= \frac{H_0}{1 + j\omega\tau}, \\
H_0 &= \frac{R_{\mathrm{in}}}{R_s + R_{\mathrm{in}}} = \frac{10}{11} \approx 0.909091, \\
\tau &= (R_s \parallel R_{\mathrm{in}})\,C_{\mathrm{in}} = \frac{R_s R_{\mathrm{in}}}{R_s + R_{\mathrm{in}}}\,C_{\mathrm{in}} = \frac{1}{11}\,\mathrm{s} \approx 0.090909\,\mathrm{s}, \\
f_p &= \frac{1}{2\pi\tau} = \frac{11}{2\pi}\,\mathrm{Hz} \approx 1.750704\,\mathrm{Hz}.
\end{aligned}
$$

At the pole frequency $f = f_p$ ($\omega\tau = 1$), the magnitude falls to $|H| = H_0/\sqrt{2}$—a $3\,\mathrm{dB}$ drop relative to the already loaded DC gain $H_0$, not necessarily relative to unity.

The lab changes *only* $R_{\mathrm{in}}$ from $1.0\,\mathrm{M}\Omega$ to $100\,\mathrm{k}\Omega$ while holding $R_s = 100\,\mathrm{k}\Omega$ and $C_{\mathrm{in}} = 1.0\,\mu\mathrm{F}$ constant:

$$
R_{\mathrm{in}} = 100\,\mathrm{k}\Omega \implies H_0 = \frac{100}{100 + 100} = 0.50,
\qquad
\tau = (50\,\mathrm{k}\Omega)(1.0\,\mu\mathrm{F}) = 0.050\,\mathrm{s}.
$$

Both observed steady amplitude and time constant shift substantially without any change in the underlying source generator, giving a controlled counterexample to reading every smaller or faster trace as a biological change.

## RMS and energy

For any zero-mean sinusoid $v(t) = V_{\mathrm{peak}}\cos(\omega t + \theta)$, the root-mean-square amplitude is $V_{\mathrm{rms}} = V_{\mathrm{peak}}/\sqrt{2}$. Integrating instantaneous power over one full period $T = 2\pi/\omega$ shows that the resistor dissipates positive real power while the ideal capacitor exchanges energy reversibly with zero cycle-average power:

$$
\begin{aligned}
V_{\mathrm{in,rms}} &= \frac{|\tilde{V}_{\mathrm{in}}|}{\sqrt{2}} = \frac{1}{\sqrt{4.42}}\,\mathrm{V} \approx 0.475651\,\mathrm{V}, \\
P_R &= \frac{1}{T}\int_0^T \frac{v_{\mathrm{in}}(t)^2}{R_{\mathrm{in}}}\,dt = \frac{V_{\mathrm{in,rms}}^2}{R_{\mathrm{in}}} \approx 0.226244\,\mu\mathrm{W}, \\
P_C &= \frac{1}{T}\int_0^T v_{\mathrm{in}}(t)\,C_{\mathrm{in}}\,\frac{dv_{\mathrm{in}}}{dt}\,dt = \left.\frac{C_{\mathrm{in}}\,v_{\mathrm{in}}(t)^2}{2T}\right|_0^T = 0.
\end{aligned}
$$

The [OpenStax AC-power section](https://openstax.org/books/university-physics-volume-2/pages/15-4-power-in-an-ac-circuit) is a link-only reference for RMS and cycle-average distinctions. The circuit values and transfer example are independently constructed; no source problem, graph, or figure is copied.

For a general linear sinusoidal load with phase difference $\phi$ between voltage and current under a compatible passive sign convention,

$$
P_{\mathrm{avg}} = V_{\mathrm{rms}}\,I_{\mathrm{rms}}\cos\phi = \frac{1}{2}\,V_{\mathrm{peak}}\,I_{\mathrm{peak}}\cos\phi.
$$

Apparent power $V_{\mathrm{rms}}I_{\mathrm{rms}}$ alone does not identify resistive heating. A nonideal dielectric capacitor can exhibit loss, but that requires an explicit loss element rather than following merely from a complex impedance.

## Reporting is another transformation

Suppose a separate voltage-reporting channel obeys the affine relation $y = b + g V_{\mathrm{node}}$. A zero-voltage reference determines the additive offset $b$, and an independently known nonzero reference determines the gain $g$ after subtracting $b$:

$$
V_{\mathrm{node}} = \frac{y - b}{g},
\qquad
\tilde{V}_s = \frac{\tilde{V}_{\mathrm{node}}}{H(j\omega)}.
$$

Inverting $y \mapsto V_{\mathrm{node}}$ corrects instrument reporting scale and offset, whereas recovering the open-circuit source $\tilde{V}_s$ additionally requires knowing $H(j\omega)$ (or the corresponding time-domain loading model). Those two corrections answer distinct questions.

A frequency sweep can constrain an effective transfer function, yet multiple internal circuit topologies can share the same transfer over a finite band. One measured amplitude or phase cannot uniquely identify every electrode, source, and input parameter. Independent reference standards and controlled load variations supply the additional constraints needed for the preserved high-impedance recording case.

## Worked example

Form the parallel input admittance $Y_{\mathrm{in}} = R_{\mathrm{in}}^{-1} + j\omega C_{\mathrm{in}}$, add the series drop across $R_s$, and evaluate $H(j10) = 1/(1.1 + j1.0)$ to obtain $|H| \approx 0.672673$ and phase $-42.273689^\circ$ under the $e^{j\omega t}$ convention. Convert peak input voltage to $V_{\mathrm{in,rms}} \approx 0.475651\,\mathrm{V}$ before computing resistor real power $0.226244\,\mu\mathrm{W}$ (with zero average power in $C_{\mathrm{in}}$). Factor $H$ into $H_0 = 10/11$ and $\tau \approx 0.090909\,\mathrm{s}$ ($f_p \approx 1.750704\,\mathrm{Hz}$), predict the shift to $H_0 = 0.50$ and $\tau = 0.050\,\mathrm{s}$ when $R_{\mathrm{in}}$ drops to $100\,\mathrm{k}\Omega$, and keep affine reporting calibration separate from physical circuit transfer.

## Common mistakes

Do not treat impedance magnitudes as signed real resistances when combining parallel or series branches. Do not confuse angular frequency $\omega$ ($\mathrm{rad/s}$) with cyclic frequency $f$ ($\mathrm{Hz}$), peak with RMS amplitudes, or reactive power exchange with net dissipation. A calibrated loaded signal is still loaded, and a fitted pole alone does not establish a unique biological mechanism.

## Next: driven resonance

The [driven series-RLC steady-state lesson](26-driven-series-rlc-steady-state.md) applies this phasor convention to a series loop and develops resonance, the quality factor, the exact half-power bandwidth, reactive voltages and RMS average power. It also separates the long-time driven response from the decaying natural response.

## Limits of this lesson

All source, input, and reporting values are synthetic. Linear steady-state and lumped-element models supply no real digitizer specification, patient connection, or validated electrode transfer. Written inference and phasor drawings are not automatically graded. Original instruction has substantial AI assistance. Qualified review and measured workload remain absent; the package stays partial, unreviewed and formative-only.
