# Reading a sensor without fooling yourself: voltage dividers, loading error and ADC resolution

Laboratory instruments, from a culture-incubator thermistor to an electrode measuring a cell's potential, turn a physical quantity into a voltage, and an analog-to-digital converter (ADC) turns that voltage into a number. Two errors creep in at the interface: the measuring circuit draws current and changes the voltage it is trying to read (loading), and the ADC can only resolve steps of a certain size. This lesson quantifies both with a voltage-divider sensor, an electrode with a high source resistance, and a 12-bit converter.

## Learning objectives

By the end of this lesson, you should be able to:

1. Analyze a voltage divider and a source with internal resistance using a Thevenin equivalent.
2. Calculate the loading error when a measuring input of finite resistance is connected, and choose an input resistance that keeps the error below a target.
3. Compute ADC resolution and convert it into the smallest change in the measured physical quantity, and evaluate which error dominates.

## The voltage divider

Two resistors $R_1$ and $R_2$ in series across a supply $V_s$ carry the same unloaded current $I = V_s/(R_1 + R_2)$, producing the junction voltage

$$
I = \frac{V_s}{R_1 + R_2}, \qquad V_{\mathrm{out}} = I R_2 = V_s\,\frac{R_2}{R_1 + R_2}.
$$

Many sensors are resistors whose value changes with the measured quantity (thermistors with temperature, strain gauges with strain), so placing one in a divider turns resistance into voltage.

**Synthetic thermistor circuit:** With $V_s = 3.3\,\mathrm{V}$, fixed resistor $R_1 = 10\,\mathrm{k\Omega}$, and thermistor resistance $R_2 = 12.5\,\mathrm{k\Omega}$ at the current temperature, the unloaded divider voltage is

$$
V_{\mathrm{out}} = 3.3\,\mathrm{V} \cdot \frac{12.5\,\mathrm{k\Omega}}{10\,\mathrm{k\Omega} + 12.5\,\mathrm{k\Omega}} = 3.3\,\mathrm{V} \cdot \frac{12.5}{22.5} = \frac{11}{6}\,\mathrm{V} \approx 1.833\,\mathrm{V}.
$$

## Thevenin equivalents and loading

Any linear network seen from two terminals behaves like an ideal voltage source $V_{\mathrm{th}}$ in series with a resistance $R_{\mathrm{th}}$. For the voltage divider, $V_{\mathrm{th}}$ is the open-circuit $V_{\mathrm{out}}$, and shorting the ideal supply $V_s$ places $R_1$ and $R_2$ in parallel:

$$
V_{\mathrm{th}} = V_s\,\frac{R_2}{R_1 + R_2}, \qquad R_{\mathrm{th}} = R_1 \parallel R_2 = \frac{R_1 R_2}{R_1 + R_2}.
$$

When a meter or amplifier with finite input resistance $R_{\mathrm{in}}$ is connected across the port, it forms a second voltage divider with $R_{\mathrm{th}}$:

$$
\begin{aligned}
V_{\mathrm{measured}} &= V_{\mathrm{th}}\,\frac{R_{\mathrm{in}}}{R_{\mathrm{th}} + R_{\mathrm{in}}}, \\
\varepsilon_{\mathrm{load}} &= \frac{V_{\mathrm{th}} - V_{\mathrm{measured}}}{V_{\mathrm{th}}} = \frac{R_{\mathrm{th}}}{R_{\mathrm{th}} + R_{\mathrm{in}}} = \frac{1}{1 + R_{\mathrm{in}}/R_{\mathrm{th}}}.
\end{aligned}
$$

The relative loading error $\varepsilon_{\mathrm{load}} = R_{\mathrm{th}}/(R_{\mathrm{th}} + R_{\mathrm{in}})$ is small only when $R_{\mathrm{in}} \gg R_{\mathrm{th}}$.

For the thermistor divider, connecting a $100\,\mathrm{k\Omega}$ input (equivalently placing $R_{\mathrm{in}} = 100\,\mathrm{k\Omega}$ in parallel with $R_2$) reduces the reading substantially:

$$
\begin{aligned}
R_{\mathrm{th}} &= \frac{(10\,\mathrm{k\Omega})(12.5\,\mathrm{k\Omega})}{10\,\mathrm{k\Omega} + 12.5\,\mathrm{k\Omega}} = \frac{125}{22.5}\,\mathrm{k\Omega} \approx 5.56\,\mathrm{k\Omega}, \\
V_{\mathrm{measured}} &= 1.833\,\mathrm{V} \cdot \frac{100\,\mathrm{k\Omega}}{5.56\,\mathrm{k\Omega} + 100\,\mathrm{k\Omega}} \approx 1.737\,\mathrm{V}, \\
\varepsilon_{\mathrm{load}} &= \frac{5.56\,\mathrm{k\Omega}}{5.56\,\mathrm{k\Omega} + 100\,\mathrm{k\Omega}} \approx 0.0526 \approx 5.3\%.
\end{aligned}
$$

A $5.3\%$ loading error changes the reading from $1.833\,\mathrm{V}$ to $1.737\,\mathrm{V}$, which a temperature calibration would silently absorb or misattribute.

**Electrodes are worse.** A glass microelectrode or a pH electrode can have a source resistance of megaohms to gigaohms. With a synthetic source resistance $R_s = 1\,\mathrm{M\Omega}$, comparing a $10\,\mathrm{M\Omega}$ general-purpose input against a $1\,\mathrm{G\Omega}$ electrometer input gives

$$
\begin{aligned}
R_{\mathrm{in}} = 10\,\mathrm{M\Omega}: &\qquad \frac{V_{\mathrm{measured}}}{V_{\mathrm{th}}} = \frac{10\,\mathrm{M\Omega}}{1\,\mathrm{M\Omega} + 10\,\mathrm{M\Omega}} = \frac{10}{11} \approx 90.9\%, \qquad \varepsilon_{\mathrm{load}} = \frac{1}{11} \approx 9.1\%, \\
R_{\mathrm{in}} = 1\,\mathrm{G\Omega}: &\qquad \frac{V_{\mathrm{measured}}}{V_{\mathrm{th}}} = \frac{1000\,\mathrm{M\Omega}}{1\,\mathrm{M\Omega} + 1000\,\mathrm{M\Omega}} = \frac{1000}{1001} \approx 99.90\%, \qquad \varepsilon_{\mathrm{load}} = \frac{1}{1001} \approx 0.10\%.
\end{aligned}
$$

This is why electrophysiology and pH meters use amplifiers with very high input impedance (buffers or electrometer inputs).

## ADC resolution

An $N$-bit ADC divides its reference range $V_{\mathrm{ref}}$ into $2^N$ discrete steps. One least significant bit ($\mathrm{LSB}$) and the corresponding minimum resolvable step in a physical measurand with local sensitivity $S_x = |dV/dx|$ are

$$
\Delta V_{\mathrm{LSB}} = \frac{V_{\mathrm{ref}}}{2^N}, \qquad \Delta x_{\min} = \frac{\Delta V_{\mathrm{LSB}}}{S_x}.
$$

For a 12-bit converter ($N = 12$, $2^{12} = 4096$) with $V_{\mathrm{ref}} = 3.3\,\mathrm{V}$ and a sensor circuit producing $S_T = 40\,\mathrm{mV/^\circ C}$ near the operating point,

$$
\begin{aligned}
\Delta V_{\mathrm{LSB}} &= \frac{3.3\,\mathrm{V}}{4096} \approx 0.806\,\mathrm{mV}, \\
\Delta T_{\min} &= \frac{0.806\,\mathrm{mV}}{40\,\mathrm{mV/^\circ C}} \approx 0.020\,^\circ\mathrm{C}.
\end{aligned}
$$

Resolution is not accuracy. A reading can be resolved to $0.02\,^\circ\mathrm{C}$ and still be wrong by $0.5\,^\circ\mathrm{C}$ because of loading, calibration error, self-heating of the thermistor, or reference-voltage drift. Noise also matters: if electrical noise at the input is larger than one $\mathrm{LSB}$, the last bits are noise, and averaging several samples is needed to use them.

## Which error dominates?

Convert every error source into the same physical units (for example, $\Delta T_k = \Delta V_k / S_T$) and compare their magnitudes side by side:

$$
\Delta T_{\mathrm{res}} = 0.020\,^\circ\mathrm{C} \quad \text{vs.} \quad \Delta T_{\mathrm{load}} = \frac{\varepsilon_{\mathrm{load}}\,V_{\mathrm{th}}}{S_T}, \quad \Delta T_{\mathrm{cal}}, \quad \Delta T_{\mathrm{noise}}, \quad \Delta T_{\mathrm{drift}}.
$$

Here, resolution is $0.020\,^\circ\mathrm{C}$, while loading introduces a percent-level gain error unless $R_{\mathrm{in}}$ is high (for the $100\,\mathrm{k\Omega}$ load above, the $96\,\mathrm{mV}$ drop equals $2.4\,^\circ\mathrm{C}$, over a hundred times the ADC resolution), alongside reference calibration uncertainty, noise and drift. The largest one sets the useful precision; improving the others changes little. This is the same logic as error propagation in solution preparation.

## Common mistakes

- Ignoring the source resistance $R_{\mathrm{th}}$ of the sensor when choosing a meter or ADC input.
- Quoting ADC resolution ($\Delta x_{\min}$) as measurement accuracy.
- Forgetting that the reference voltage $V_{\mathrm{ref}}$ sets the scale, so its drift appears directly in every reading.
- Using a divider whose output range covers only a small part of the ADC range, which wastes resolution.

## Worked example

**Problem.** You must read an electrode with source resistance $R_s = 1\,\mathrm{M\Omega}$ with a loading error below $0.1\%$ ($\varepsilon_{\max} = 0.001$). What minimum input resistance $R_{\mathrm{in}}$ is needed?

**Step 1.** Write the loading-error bound:

$$
\varepsilon_{\mathrm{load}} = \frac{R_s}{R_s + R_{\mathrm{in}}} < 0.001.
$$

**Step 2.** Invert the inequality for $R_{\mathrm{in}}$:

$$
\begin{aligned}
R_s &< 0.001\,(R_s + R_{\mathrm{in}}) \implies (1 - 0.001)\,R_s < 0.001\,R_{\mathrm{in}}, \\
R_{\mathrm{in}} &> R_s\,\frac{1 - 0.001}{0.001} = 999\,R_s = 999\,\mathrm{M\Omega} \approx 1\,\mathrm{G\Omega}.
\end{aligned}
$$

**Step 3.** A general-purpose $10\,\mathrm{M\Omega}$ input is a hundred times too low. An electrometer-grade buffer amplifier is needed, and its input bias current $I_b$ must also be small so that the offset drop $\Delta V_{\mathrm{bias}} = I_b R_s$ across $R_s$ remains negligible.

## Limits of this lesson

Component values are synthetic. The analysis is for DC; at higher frequencies, cable and input capacitance $C_{\mathrm{in}}$ introduce frequency-dependent reactive loading $Z_{\mathrm{in}}(j\omega) = R_{\mathrm{in}} \parallel (1/(j\omega C_{\mathrm{in}}))$.
