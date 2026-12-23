# AC power, RMS and energy in dynamic elements

An instrument is more than a signal path: it moves energy from a supply into resistive heat and into magnetic or electric storage, and its protective ratings are written in those terms. This original reading adds alternating-current power, root-mean-square bookkeeping and cycle-by-cycle energy accounting to the existing frequency-response, noise and acquisition material. Every voltage, current and component value here is an invented teaching parameter, not a mains recommendation, a safety rating or a measured instrument characterization.

## RMS is a mean-square budget

The root-mean-square (RMS) value of a periodic signal $v(t)$ of period $T$ is defined by the square root of its time-averaged square. For a sinusoid $v(t) = V_p \sin(\omega t)$ with $\omega = 2\pi/T$, applying the half-angle identity $\sin^2(\omega t) = \frac{1}{2}\bigl(1 - \cos(2\omega t)\bigr)$ shows that the cosine integrates to zero over a full period:

$$
\begin{aligned}
V_{\mathrm{rms}} &= \sqrt{\frac{1}{T}\int_0^T v^2(t)\,dt}
= \sqrt{\frac{V_p^2}{T}\int_0^T \frac{1 - \cos(2\omega t)}{2}\,dt}
= \frac{V_p}{\sqrt{2}}, \\
\mathrm{CF} &= \frac{V_p}{V_{\mathrm{rms}}} = \sqrt{2} \approx 1.41.
\end{aligned}
$$

Stipulate $V_p = 5.00\sqrt{2} \approx 7.07\,\mathrm{V}$, so $V_{\mathrm{rms}} = 5.00\,\mathrm{V}$ with crest factor $\mathrm{CF} = \sqrt{2} \approx 1.41$. Because instantaneous resistor heating is $p_R(t) = v^2(t)/R$, time-averaged dissipation obeys the exact same algebraic form as DC when expressed in RMS quantities. Driving a $R = 50.0\,\Omega$ resistor gives

$$
\begin{aligned}
P &= \frac{1}{T}\int_0^T \frac{v^2(t)}{R}\,dt = \frac{V_{\mathrm{rms}}^2}{R} = \frac{(5.00\,\mathrm{V})^2}{50.0\,\Omega} = \frac{25.0}{50.0}\,\mathrm{W} = 0.500\,\mathrm{W}, \\
I_{\mathrm{rms}} &= \frac{V_{\mathrm{rms}}}{R} = \frac{5.00\,\mathrm{V}}{50.0\,\Omega} = 0.100\,\mathrm{A}, \qquad
I_p = \sqrt{2}\,I_{\mathrm{rms}} \approx 0.141\,\mathrm{A}.
\end{aligned}
$$

The peak current $0.141\,\mathrm{A}$ matters to amplifier headroom and saturation, never to average heating: a fuse or winding carrying this current is sized by its RMS value, not its instantaneous peaks.

## Real power and the power factor

Drive instead a series load with $R = 30.0\,\Omega$ and $L = 40.0\,\mathrm{mH} = 0.040\,\mathrm{H}$ at $\omega = 1000\,\mathrm{rad/s}$ from the same $V_{\mathrm{rms}} = 5.00\,\mathrm{V}$ source. The complex impedance, RMS current, and lagging phase angle $\theta$ are

$$
\begin{aligned}
X_L &= \omega L = (1000\,\mathrm{rad/s})(0.040\,\mathrm{H}) = 40.0\,\Omega, \\
Z &= R + j X_L = (30.0 + j\,40.0)\,\Omega, \qquad
|Z| = \sqrt{30.0^2 + 40.0^2}\,\Omega = 50.0\,\Omega, \\
I_{\mathrm{rms}} &= \frac{V_{\mathrm{rms}}}{|Z|} = \frac{5.00\,\mathrm{V}}{50.0\,\Omega} = 0.100\,\mathrm{A}, \qquad
\theta = \arctan\!\left(\frac{40.0}{30.0}\right) \approx 53.1^\circ.
\end{aligned}
$$

With $v(t) = \sqrt{2}\,V_{\mathrm{rms}}\cos(\omega t)$ and lagging current $i(t) = \sqrt{2}\,I_{\mathrm{rms}}\cos(\omega t - \theta)$, the instantaneous power decomposes into a pulsating real term of average $P$ and a zero-average oscillatory reactive exchange of amplitude $Q$:

$$
p(t) = v(t)\,i(t) = P\bigl(1 + \cos(2\omega t)\bigr) + Q\sin(2\omega t), \qquad
S = \tilde{V}_{\mathrm{rms}}\,\tilde{I}_{\mathrm{rms}}^* = P + j Q.
$$

Only the in-phase current component ($I_{\mathrm{rms}}\cos\theta$) transfers average energy, whereas the quadrature component ($I_{\mathrm{rms}}\sin\theta$) supports reactive cycling:

$$
\begin{aligned}
P &= V_{\mathrm{rms}} I_{\mathrm{rms}} \cos\theta = (5.00\,\mathrm{V})(0.100\,\mathrm{A})(0.600) = 0.300\,\mathrm{W} = I_{\mathrm{rms}}^2 R = (0.0100)(30.0) = 0.300\,\mathrm{W}, \\
Q &= V_{\mathrm{rms}} I_{\mathrm{rms}} \sin\theta = (5.00\,\mathrm{V})(0.100\,\mathrm{A})(0.800) = 0.400\,\mathrm{var} = I_{\mathrm{rms}}^2 X_L = (0.0100)(40.0) = 0.400\,\mathrm{var}, \\
|S| &= V_{\mathrm{rms}} I_{\mathrm{rms}} = \sqrt{P^2 + Q^2} = 0.500\,\mathrm{VA}, \qquad
\mathrm{PF} = \frac{P}{|S|} = \cos\theta = 0.600 \;\;(\text{lagging}).
\end{aligned}
$$

The factor $\cos\theta = 0.600$ is the power factor of this stipulated load; it is a property of the load impedance angle, not a thermal efficiency.

## Energy cycles through the dynamic elements

The inductor stores magnetic energy $w_L(t) = \frac{1}{2} L i^2(t)$, reaching its maximum at the current peak $I_p = \sqrt{2}\,I_{\mathrm{rms}} = \sqrt{2}(0.100\,\mathrm{A}) \approx 0.1414\,\mathrm{A}$:

$$
\begin{aligned}
W &= \frac{1}{2}\,L I_p^2 = L I_{\mathrm{rms}}^2 = \frac{1}{2}\,(0.0400\,\mathrm{H})(0.1414\,\mathrm{A})^2 = 4.00 \times 10^{-4}\,\mathrm{J} = 0.400\,\mathrm{mJ}, \\
Q &= I_{\mathrm{rms}}^2 (\omega L) = \omega W = (1000\,\mathrm{rad/s})(4.00 \times 10^{-4}\,\mathrm{J}) = 0.400\,\mathrm{var}.
\end{aligned}
$$

Reactive power $Q$ and peak stored energy $W$ are thus one unified bookkeeping identity ($Q = \omega W$). Over one full period $T = 2\pi/\omega \approx 6.28\,\mathrm{ms}$, the resistor dissipates an energy budget that exceeds the peak stored magnetic energy several times over:

$$
E_{\mathrm{cycle}} = P T = (0.300\,\mathrm{W})(6.283\,\mathrm{ms}) \approx 1.89\,\mathrm{mJ}, \qquad
\frac{E_{\mathrm{cycle}}}{W} = \frac{P T}{Q/\omega} = \frac{2\pi P}{Q} = 2\pi\cdot\frac{30}{40} = \frac{3\pi}{2} \approx 4.71.
$$

The capacitor behaves dually: its current leads voltage by $90^\circ$, its reactive power is negative under the passive load sign convention, and $\omega C V_{\mathrm{rms}}^2$ replaces $\omega L I_{\mathrm{rms}}^2$.

An instrument measures this through the acquisition strand rather than trusting a nominal label: sample $v(t)$ and $i(t)$ simultaneously and recover the load phase angle from their zero-crossing time lag $\Delta t$:

$$
\theta = \omega\,\Delta t = (1000\,\mathrm{rad/s})(0.928 \times 10^{-3}\,\mathrm{s}) = 0.928\,\mathrm{rad} \approx 53.1^\circ,
$$

matching the impedance algebra directly.

## Correcting the power factor

Place a capacitor $C$ in parallel with the RL load across the same $V_{\mathrm{rms}} = 5.00\,\mathrm{V}$ terminals. The capacitor draws leading reactive power $Q_C = \omega C V_{\mathrm{rms}}^2$ (signed $-Q_C$ in total load reactive power). Cancelling the $0.400\,\mathrm{var}$ inductive demand to reach unity power factor ($Q_{\mathrm{net}} = Q - Q_C = 0$) requires

$$
\omega C V_{\mathrm{rms}}^2 = Q \implies
C = \frac{Q}{\omega V_{\mathrm{rms}}^2} = \frac{0.400\,\mathrm{var}}{(1000\,\mathrm{rad/s})(25.0\,\mathrm{V}^2)} = 1.60 \times 10^{-5}\,\mathrm{F} = 16.0\,\mu\mathrm{F}.
$$

Because the terminal voltage across the RL branch is unchanged, the load still dissipates exactly $P = 0.300\,\mathrm{W}$, while the source now supplies purely in-phase current. Across a stipulated $R_{\mathrm{line}} = 5.00\,\Omega$ delivery resistance, the source current and line-heating loss drop markedly:

$$
\begin{aligned}
I_{\mathrm{after}} &= \frac{P}{V_{\mathrm{rms}}} = \frac{0.300\,\mathrm{W}}{5.00\,\mathrm{V}} = 0.0600\,\mathrm{A}\;\;(\text{down from } 0.100\,\mathrm{A}), \\
P_{\mathrm{line,before}} &= (0.100\,\mathrm{A})^2(5.00\,\Omega) = 50.0\,\mathrm{mW}, \\
P_{\mathrm{line,after}} &= (0.0600\,\mathrm{A})^2(5.00\,\Omega) = 18.0\,\mathrm{mW}.
\end{aligned}
$$

Nothing was gained inside the load; only the cycling reactive current in the upstream delivery line shrank (cutting line dissipation by $64\%$). The same bookkeeping, at enormously larger scale, is why grid and converter engineers track power factor; that is context for the arithmetic, not a claim about any real instrument here.

## Instrument connection and boundaries

Fuse ratings, supply budgets and amplifier thermal limits are RMS quantities, and crest factor ($\mathrm{CF} = V_p/V_{\mathrm{rms}}$) separates the peak that clips from the heat that accumulates. The comparator for this unit is [MIT OCW 6.002 Circuits and Electronics, Spring 2007 calendar](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/calendar/) session L24 "Energy and power" with recitation R24, whose assigned readings are Agarwal and Lang, *Foundations of Analog and Digital Electronic Circuits* (Morgan Kaufmann, 2005) chapters 11.1–11.3 and 11.5, per the public [readings page](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/readings/); both are link-only scope comparators. The CMOS switching-power portion of R24 is deliberately not developed here and is recorded as an optional beyond-scope strand in the syllabus.

## Common mistakes

Do not size a fuse or thermal budget from a peak value, quote a power factor without its load angle (leading vs. lagging), or call reactive power a loss: the $0.400\,\mathrm{var}$ cycles through the inductor and back. Do not treat a corrected power factor as a change inside the load; the load's $0.300\,\mathrm{W}$ is untouched, and only the line current improved.

## Limits of this lesson

All sources, loads and lines are stipulated synthetic parameters at a teaching frequency of $1000\,\mathrm{rad/s}$, far from mains frequencies. No insulation, grounding, mains or safety guidance is provided or implied, and no real component, instrument or supply is characterized.
