# Electrodes, impedance, and measurement

## Learning objectives

By the end of this reading, you should be able to:

1. Calculate voltage-divider loading from a sensor's source resistance and a measurement input resistance in a stated model.
2. Explain how electrode-interface potentials and impedance can alter a recorded trace, and qualify what a trace alone can establish.

## A measurement is a connected system

A voltmeter or amplifier does not read a biological source in isolation. A useful first model is a Thevenin source voltage $V_s$, a series source resistance $R_s$, and an instrument input resistance $R_{\mathrm{in}}$ connected in a single loop. Applying Kirchhoff's voltage law and Ohm's law gives the loop current $I$ and the measured input voltage $V_{\mathrm{in}}$:

$$
\begin{aligned}
I &= \frac{V_s}{R_s + R_{\mathrm{in}}}, \\
V_{\mathrm{in}} &= I R_{\mathrm{in}} = V_s\,\frac{R_{\mathrm{in}}}{R_s + R_{\mathrm{in}}} = \frac{V_s}{1 + R_s / R_{\mathrm{in}}}.
\end{aligned}
$$

This expression assumes a resistance-dominated source and input over the condition being modeled. If $R_{\mathrm{in}} \gg R_s$, then $R_s / R_{\mathrm{in}} \ll 1$ and the input voltage closely tracks the open-circuit source voltage $V_s$. If the two resistances are comparable, the instrument draws enough current to change the quantity it is trying to measure.

Evaluating the voltage-divider loading ratio $V_{\mathrm{in}}/V_s$ across three synthetic ratios illustrates how strongly loading depends on $R_{\mathrm{in}}/R_s$:

$$
\begin{aligned}
R_s = 1\,\mathrm{M}\Omega,\; R_{\mathrm{in}} = 9\,\mathrm{M}\Omega &\implies \frac{V_{\mathrm{in}}}{V_s} = \frac{9}{1 + 9} = 0.90 \quad (0.90\,\mathrm{V} \text{ for } V_s = 1\,\mathrm{V}), \\
R_s = 1\,\mathrm{M}\Omega,\; R_{\mathrm{in}} = 1\,\mathrm{M}\Omega &\implies \frac{V_{\mathrm{in}}}{V_s} = \frac{1}{1 + 1} = 0.50, \\
R_{\mathrm{in}} = 100\,R_s &\implies \frac{V_{\mathrm{in}}}{V_s} = \frac{100}{101} \approx 0.9901 \quad (\approx 1\% \text{ attenuation}).
\end{aligned}
$$

These are model ratios, not universal instrument specifications.

A high input resistance can reduce resistive loading, but it does not make every measurement ideal. Input bias current $I_b$ can create a DC voltage offset $I_b R_s$ across source resistance. Cable and amplifier input capacitance can lower input impedance at higher frequencies. Leakage, noise, finite common-mode rejection, and gain range can also matter. Calibration can correct a known reporting scale, but it cannot restore signal content removed or altered by the electrical connection.

For sinusoidal signals, the source and input are more generally described by complex impedances $Z_s(\omega)$ and $Z_{\mathrm{in}}(\omega)$, yielding the complex transfer ratio

$$
H(\omega) = \frac{V_{\mathrm{in}}(\omega)}{V_s(\omega)} = \frac{Z_{\mathrm{in}}(\omega)}{Z_s(\omega) + Z_{\mathrm{in}}(\omega)}.
$$

The transfer depends on both magnitudes and phases, and input capacitance makes the divider frequency dependent. We use the simple resistance divider here to interpret the preserved item; the following phasor lesson develops complex transfer, phase, and RMS power. Do not apply the $0.90$ result to every frequency or every electrode.

## What an electrode contributes

Biological tissue carries ionic current, while the metal lead and amplifier use electronic current. The electrode–electrolyte boundary is part of that conversion. A simplified measurement model may include a half-cell potential $E_{\mathrm{hc}}$, solution resistance $R_{\mathrm{sol}}$, and an interface with capacitive and charge-transfer behavior. A skin-contact electrode adds the skin and contact region, so a single resistor or capacitor cannot represent every electrode, material, frequency, contact condition, or current density.

The half-cell potential is an interface voltage, not the tissue signal. In a two-electrode measurement, the amplifier responds to the difference between its two input-side potentials. Equal interface offsets ($E_{\mathrm{hc},1} = E_{\mathrm{hc},2}$) would cancel in an ideal matched measurement. Real interfaces are not identical, so differences $\Delta E_{\mathrm{hc}} = E_{\mathrm{hc},1} - E_{\mathrm{hc},2}$ can leave a DC offset or a slowly changing baseline on top of the desired tissue voltage. The instrument can also distort a source when finite input impedance draws current through the electrode and tissue impedances.

In a restricted small-signal Randles-type model, an interface is represented by a double-layer capacitance $C_{\mathrm{dl}}$ in parallel with a charge-transfer resistance $R_{\mathrm{ct}}$, in series with solution and contact resistance $R_{\mathrm{sol}}$. Writing the parallel admittance $Y_{\mathrm{int}} = R_{\mathrm{ct}}^{-1} + j\omega C_{\mathrm{dl}}$ gives the small-signal electrode impedance:

$$
\begin{aligned}
Z_{\mathrm{el}}(\omega) &= R_{\mathrm{sol}} + \frac{R_{\mathrm{ct}}}{1 + j\omega R_{\mathrm{ct}} C_{\mathrm{dl}}}
= R_{\mathrm{sol}} + \frac{R_{\mathrm{ct}}}{1 + (\omega R_{\mathrm{ct}} C_{\mathrm{dl}})^2}
- j\,\frac{\omega R_{\mathrm{ct}}^2 C_{\mathrm{dl}}}{1 + (\omega R_{\mathrm{ct}} C_{\mathrm{dl}})^2}, \\
\lim_{\omega \to 0} Z_{\mathrm{el}}(\omega) &= R_{\mathrm{sol}} + R_{\mathrm{ct}}, \qquad
\lim_{\omega \to \infty} Z_{\mathrm{el}}(\omega) = R_{\mathrm{sol}}.
\end{aligned}
$$

This is a teaching approximation. Some interfaces need distributed or frequency-dependent elements; fitted circuit values depend on the measurement conditions and model choice. Treat the circuit as a way to ask what could affect a trace, not as a unique microscopic description of a particular person or electrode.

The capacitive branch helps explain why impedance depends on frequency. For an ideal capacitor $C$ at frequency $f = \omega/(2\pi)$, the magnitude of capacitive reactance is

$$
X_C = \frac{1}{\omega C} = \frac{1}{2\pi f C}.
$$

For an illustrative $C = 1\,\mu\mathrm{F} = 1.0 \times 10^{-6}\,\mathrm{F}$ capacitor evaluated at two frequencies:

$$
\begin{aligned}
f = 10\,\mathrm{Hz} &\implies X_C = \frac{1}{2\pi(10\,\mathrm{Hz})\left(1.0 \times 10^{-6}\,\mathrm{F}\right)} \approx 15.9\,\mathrm{k}\Omega, \\
f = 100\,\mathrm{Hz} &\implies X_C = \frac{1}{2\pi(100\,\mathrm{Hz})\left(1.0 \times 10^{-6}\,\mathrm{F}\right)} \approx 1.59\,\mathrm{k}\Omega.
\end{aligned}
$$

The magnitude falls inversely with frequency. An actual electrode interface also includes resistance, electrochemical processes, geometry, and the skin; this capacitor calculation illustrates one mechanism and is not a fitted electrode model. The important measurement consequence is that an interface that barely loads one signal band may attenuate or reshape another.

## Differential measurement and mismatch

Many biopotential systems compare two electrodes and amplify their voltage difference. Decomposing the two input voltages $V_1$ and $V_2$ into differential ($V_d$) and common-mode ($V_{\mathrm{cm}}$) parts,

$$
V_d = V_1 - V_2, \qquad V_{\mathrm{cm}} = \frac{V_1 + V_2}{2},
$$

an ideal differential amplifier amplifies only $V_d$ and rejects $V_{\mathrm{cm}}$. Real amplifiers have finite common-mode rejection ratio ($\mathrm{CMRR} = |A_d / A_{\mathrm{cm}}|$), and unequal electrode impedances $Z_{e1} \ne Z_{e2}$ feeding finite input impedances $Z_{\mathrm{in}}$ convert part of a shared interference voltage $V_{\mathrm{cm}}$ into a differential error (the potential-divider effect):

$$
\begin{aligned}
V_{\mathrm{out}} &\approx A_d\!\left(V_d + \Delta E_{\mathrm{hc}} + \frac{V_{\mathrm{cm}}}{\mathrm{CMRR}} + V_{\mathrm{cm}}\,\Delta H_{\mathrm{load}}\right), \\
\Delta H_{\mathrm{load}} &= \frac{Z_{\mathrm{in}}}{Z_{e1} + Z_{\mathrm{in}}} - \frac{Z_{\mathrm{in}}}{Z_{e2} + Z_{\mathrm{in}}} \approx \frac{Z_{e2} - Z_{e1}}{Z_{\mathrm{in}}} \qquad (|Z_{e1}|, |Z_{e2}| \ll |Z_{\mathrm{in}}|).
\end{aligned}
$$

Matching the two signal paths therefore improves interference rejection, while large electrode or contact impedance increases noise and loading sensitivity.

Keep the sources separate in a diagram: tissue potential, each electrode's half-cell contribution, each interface impedance, any shared interference, and the amplifier input. Then identify which components are differential and which are shared. A stable amplifier gain does not guarantee a stable tissue signal, and a changed trace does not by itself reveal which part of this chain changed.

## Interpreting a drifting baseline

The preserved scenario describes a slow baseline shift after an electrode is attached. The shift decays over minutes and does not follow the subject's activity. Within that simplified choice question, electrode half-cell polarization and interface settling are the best-supported explanation. The useful reasoning is the time and context: the trace changes after contact is made, then relaxes without tracking the stated activity.

That pattern is not a diagnostic rule. In an actual recording, movement of the electrode or cable, changing contact pressure or hydration, temperature, amplifier offset or saturation, and signal-processing choices can also alter the baseline. Some real physiological signals are slow, so filtering away low frequencies can remove information as well as drift. Distinguishing these explanations requires controlled observations and knowledge of the instrument; the voltage trace alone does not prove that the tissue is unchanged.

The second preserved question asks for the most likely origin from a deliberately limited set of choices. Its keyed interface explanation is the intended inference for that scenario, not a claim that activity-independent drift always has one cause. A stronger real-world analysis would compare channels and reference measurements, check amplifier range and coupling, examine whether the effect follows contact or motion, and document the measurement conditions. Those are reasoning categories, not a protocol for attaching electrodes or delivering current.

## Common checks

- Use $R_{\mathrm{in}} / (R_s + R_{\mathrm{in}})$ only when the stated model treats source and input as pure resistances.
- Keep electrode half-cell potential $E_{\mathrm{hc}}$ distinct from tissue potential.
- Remember that a differential channel rejects only the common-mode signal that reaches both inputs equally, and only to the extent allowed by the amplifier's finite common-mode rejection.
- Treat a simple interface circuit as an approximation with a declared frequency and operating range.
- Describe slow baseline movement as evidence consistent with an interface effect, not proof of its cause.
- Do not infer a safe stimulation current or electrode procedure from this recording model.

## Further study

For the basic frequency dependence of capacitive reactance, see OpenStax University Physics Volume 2, [15.2 Simple AC Circuits](https://openstax.org/books/university-physics-volume-2/pages/15-2-simple-ac-circuits). Geddes reviews how electrode–electrolyte circuit models developed and why their resistive and capacitive behavior depends on operating conditions: [Historical evolution of circuit models for the electrode-electrolyte interface](https://pubmed.ncbi.nlm.nih.gov/9124725/). These are link-only references. This lesson uses original wording and calculations and imports no source prose, figures, examples, problems, or datasets.
