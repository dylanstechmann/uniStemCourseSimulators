# Op-amp signal operations: summing, integrating, differentiating and active filtering

The feedback lesson treated the op amp as a gain block whose feedback network sets the closed-loop gain. The same idea goes further. If the feedback network contains capacitors, or several inputs share one feedback resistor, the stage can add signals, integrate them, differentiate them or filter them, and the op amp's low output impedance keeps the next stage from changing the result. This lesson builds those four operations from one rule and then states the limits that decide whether a real stage behaves as the ideal equations predict. All circuits and values are synthetic teaching models.

The undergraduate [MIT OCW 6.002 Circuits and Electronics (Spring 2007) calendar](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/calendar/) follows the op-amp abstraction (L21) with multiple inputs and superposition, integrators and differentiators (L22), then feedback stability and oscillators (L23); its recitation R22 covers first- and second-order op-amp filters. This lesson selects the summing, integrating, differentiating and filtering operations for an instrumentation context and leaves oscillators outside. It uses 6.002 as a scope comparator only and reproduces no MIT material.

## Learning objectives

By the end of this lesson, you should be able to:

1. Analyze an inverting summing amplifier by superposition at the virtual ground and calculate its weighted output.
2. Calculate integrator and differentiator outputs in time and frequency, and explain offset drift, saturation and high-frequency noise gain and the resistor additions that bound them.
3. Design first-order active low-pass and band-pass stages and a unity-gain Sallen–Key low-pass from gain, corner frequency and $Q$, and check the design against the op amp's gain-bandwidth product.

## One rule for every inverting stage

In an inverting stage the non-inverting input is held at reference ($v_+ = 0$), and negative feedback holds the inverting input at nearly the same voltage ($v_- \approx 0$), a **virtual ground**. Because no current enters the ideal input ($i_- = 0$), KCL at the virtual-ground node forces all current arriving through the input impedance $Z_{\mathrm{in}}(s)$ to leave through the feedback impedance $Z_f(s)$:

$$
\frac{V_{\mathrm{in}}(s) - 0}{Z_{\mathrm{in}}(s)} + \frac{V_{\mathrm{out}}(s) - 0}{Z_f(s)} = 0
\implies H(s) = \frac{V_{\mathrm{out}}(s)}{V_{\mathrm{in}}(s)} = -\frac{Z_f(s)}{Z_{\mathrm{in}}(s)}.
$$

With two resistors this reduces to the familiar $-R_f/R_{\mathrm{in}}$. With capacitors, $Z_C(j\omega) = 1/(j\omega C)$, and the exact same nodal rule produces an integrator, a differentiator or an active filter. The rule holds only while the output stays inside its linear swing and the feedback loop remains stable; the feedback lesson's checks still apply.

## Summing amplifier

Connect $N$ inputs $V_1, V_2, \dots, V_N$, each through its own resistor $R_k$, to the virtual-ground node ($v_- = 0$). Each input current is $I_k = V_k/R_k$, determined solely by its own voltage and resistor because the summing junction is held at reference. Summing the currents by KCL through $R_f$ yields

$$
\sum_{k=1}^{N} \frac{V_k}{R_k} + \frac{V_{\mathrm{out}}}{R_f} = 0
\implies V_{\mathrm{out}} = -R_f\left(\frac{V_1}{R_1} + \frac{V_2}{R_2} + \cdots + \frac{V_N}{R_N}\right) = -\sum_{k=1}^{N} \frac{R_f}{R_k}\,V_k.
$$

**Synthetic example.** With $R_f = 20\,\mathrm{k\Omega}$, $R_1 = 10\,\mathrm{k\Omega}$, $R_2 = 40\,\mathrm{k\Omega}$, $V_1 = +0.20\,\mathrm{V}$ and $V_2 = -0.40\,\mathrm{V}$, the branch currents and weighted output are

$$
\begin{aligned}
I_1 &= \frac{+0.20\,\mathrm{V}}{10\,\mathrm{k\Omega}} = +20\,\mu\mathrm{A}, \qquad
I_2 = \frac{-0.40\,\mathrm{V}}{40\,\mathrm{k\Omega}} = -10\,\mu\mathrm{A}, \\
I_f &= I_1 + I_2 = +10\,\mu\mathrm{A}, \qquad
V_{\mathrm{out}} = -R_f I_f = -(20\,\mathrm{k\Omega})(10\,\mu\mathrm{A}) = -0.20\,\mathrm{V},
\end{aligned}
$$

giving **−0.20 V**. Equivalently, by superposition, each input contributes $-(R_f/R_k)V_k$ independently with weights $-2$ and $-0.5$, yielding $(-2)(0.20\,\mathrm{V}) + (-0.5)(-0.40\,\mathrm{V}) = -0.40 + 0.20 = -0.20\,\mathrm{V}$. Because the virtual ground isolates the inputs, changing $V_1$ does not change the current drawn from the $V_2$ source. That isolation is what makes the summer useful for adding a calibrated offset to a sensor signal or mixing channels with chosen weights. A following inverting stage can restore the sign if needed.

## Integrator

Replace $R_f$ with a capacitor $C$. The input current $i_{\mathrm{in}}(t) = V_{\mathrm{in}}(t)/R$ charges the capacitor via $i_C = C\,\frac{d}{dt}(0 - V_{\mathrm{out}}) = -C\,\frac{dV_{\mathrm{out}}}{dt}$. Integrating over $[0, t]$ and transforming to the frequency domain ($Z_f = 1/(j\omega C)$, $Z_{\mathrm{in}} = R$) gives

$$
\begin{aligned}
V_{\mathrm{out}}(t) &= V_{\mathrm{out}}(0) - \frac{1}{R C}\int_0^t V_{\mathrm{in}}(\tau)\,d\tau, \\
H(j\omega) &= -\frac{1}{j\omega R C} = \frac{j}{2\pi f R C}, \qquad |H(f)| = \frac{1}{2\pi f R C}, \qquad \angle H = +90^\circ.
\end{aligned}
$$

```text
input -- R -- inverting input (virtual ground) -- C -- output
non-inverting input -- reference
```

Description: the input voltage drives a resistor into the inverting input. A capacitor connects that input to the output. The non-inverting input is tied to reference. The text map shows connections, not wiring or pin numbers.

**Synthetic example.** With $R = 100\,\mathrm{k\Omega}$ and $C = 1\,\mu\mathrm{F}$, the time constant is $R C = 0.1\,\mathrm{s}$. A constant $+0.5\,\mathrm{V}$ input produces a constant ramp slope and finite saturation time against a $-10\,\mathrm{V}$ rail, while its sinusoidal gain falls inversely with frequency:

$$
\begin{aligned}
\frac{dV_{\mathrm{out}}}{dt} &= -\frac{0.5\,\mathrm{V}}{0.1\,\mathrm{s}} = -5\,\mathrm{V/s}, \qquad
t_{\mathrm{sat}} = \frac{-10\,\mathrm{V}}{-5\,\mathrm{V/s}} = 2.0\,\mathrm{s}, \\
|H(10\,\mathrm{Hz})| &= \frac{1}{2\pi(10\,\mathrm{Hz})(0.1\,\mathrm{s})} \approx 0.159, \qquad
f_{0\,\mathrm{dB}} = \frac{1}{2\pi R C} \approx 1.59\,\mathrm{Hz}.
\end{aligned}
$$

Thus the ramp is **−5 V/s** and saturates at $-10\,\mathrm{V}$ after **2.0 s** (after which the integrator equation no longer applies), while the sinusoidal magnitude is **0.159** at $10\,\mathrm{Hz}$ and unity at **1.59 Hz**, with $+90^\circ$ phase from combining inversion ($180^\circ$) and integration ($-90^\circ$).

**Offset drift.** An ideal integrator has unlimited gain at DC ($\lim_{f \to 0}|H(f)| = \infty$). A tiny constant error, such as a $1\,\mathrm{mV}$ input offset $V_{\mathrm{os}}$, is integrated like a signal: it ramps the output at $1\,\mathrm{mV}/0.1\,\mathrm{s} = 10\,\mathrm{mV/s}$ and saturates a $10\,\mathrm{V}$ rail after about $1000\,\mathrm{s}$ even with zero signal input. Two common bounds are a reset switch across $C$ and a large feedback resistor $R_f$ in parallel with $C$ (a **lossy integrator**), whose feedback impedance is $Z_f(j\omega) = R_f \parallel \frac{1}{j\omega C} = \frac{R_f}{1 + j\omega R_f C}$:

$$
\begin{aligned}
H_{\mathrm{lossy}}(j\omega) &= -\frac{R_f/R}{1 + j\omega R_f C}, \qquad
f_{\mathrm{corner}} = \frac{1}{2\pi R_f C}, \\
V_{\mathrm{out,os}} &= \left(1 + \frac{R_f}{R}\right) V_{\mathrm{os}}.
\end{aligned}
$$

With $R_f = 10\,\mathrm{M\Omega}$, $R = 100\,\mathrm{k\Omega}$, and $C = 1\,\mu\mathrm{F}$, the DC signal gain is bounded at $-R_f/R = -100$, the integration corner is $f_{\mathrm{corner}} = 1/(2\pi \cdot 10^7\,\Omega \cdot 10^{-6}\,\mathrm{F}) \approx$ **0.0159 Hz**, and a $1\,\mathrm{mV}$ offset modeled at the non-inverting input produces a steady output $(1 + 100)(1\,\mathrm{mV}) = 101\,\mathrm{mV}$ rather than ramping indefinitely. A lossy integrator trades low-frequency integration accuracy for bounded DC drift.

## Differentiator

Swap the elements: place $C$ at the input and $R$ in feedback. The input current is $i_{\mathrm{in}}(t) = C\,\frac{dV_{\mathrm{in}}}{dt}$, yielding the ideal time-domain and frequency-domain responses

$$
\begin{aligned}
V_{\mathrm{out}}(t) &= -R C\,\frac{dV_{\mathrm{in}}}{dt}, \\
H(j\omega) &= -j\omega R C, \qquad |H(f)| = 2\pi f R C.
\end{aligned}
$$

**Synthetic example.** With $R = 10\,\mathrm{k\Omega}$ and $C = 0.1\,\mu\mathrm{F}$, $R C = 1\,\mathrm{ms}$. A $1\,\mathrm{V}$ peak-to-peak triangle wave at $100\,\mathrm{Hz}$ (half-period $5\,\mathrm{ms}$) has constant slopes $\pm 1\,\mathrm{V}/5\,\mathrm{ms} = \pm 200\,\mathrm{V/s}$, so the output is a square wave of $\mp (1\,\mathrm{ms})(200\,\mathrm{V/s}) = \mp$**0.20 V**. In frequency terms, $|H(f)| = 2\pi f R C$ rises without bound: at $f = 10\,\mathrm{kHz}$, $|H(10\,\mathrm{kHz})| = 2\pi(10^4\,\mathrm{Hz})(10^{-3}\,\mathrm{s}) \approx$ **62.8**. Wideband noise and fast interference are therefore amplified far more than the wanted signal, and the rising loop demand meets the op amp's falling open-loop gain, tending to make the loop ring or oscillate.

A practical stage adds a resistor $R_s$ in series with $C$, capping high-frequency gain above a pole $f_p = 1/(2\pi R_s C)$:

$$
H_{\mathrm{prac}}(j\omega) = -\frac{j\omega R C}{1 + j\omega R_s C}, \qquad
\lim_{f \to \infty} |H_{\mathrm{prac}}(f)| = \frac{R}{R_s}, \qquad
f_p = \frac{1}{2\pi R_s C}.
$$

With $R_s = 1\,\mathrm{k\Omega}$, the high-frequency gain is capped at $R/R_s = 10$ above $f_p = 1/(2\pi \cdot 1\,\mathrm{k\Omega} \cdot 0.1\,\mu\mathrm{F}) \approx$ **1.59 kHz**, and the stage differentiates only below that corner.

## First-order active filters

Place a capacitor $C_f$ in parallel with $R_f$ so $Z_f(j\omega) = R_f/(1 + j\omega R_f C_f)$. Applying the master inverting rule gives an active low-pass stage with DC gain $-R_f/R_{\mathrm{in}}$ and $-3\,\mathrm{dB}$ corner $f_c = 1/(2\pi R_f C_f)$:

$$
H_{\mathrm{LP}}(j\omega) = -\frac{R_f/R_{\mathrm{in}}}{1 + j\omega R_f C_f}, \qquad
|H_{\mathrm{LP}}(f)| = \frac{R_f/R_{\mathrm{in}}}{\sqrt{1 + (f/f_c)^2}}, \qquad
f_c = \frac{1}{2\pi R_f C_f}.
$$

**Synthetic example:** With $R_{\mathrm{in}} = 10\,\mathrm{k\Omega}$, $R_f = 100\,\mathrm{k\Omega}$ and $C_f = 1\,\mathrm{nF}$, the DC gain is $-10$, the corner is $f_c = 1/(2\pi \cdot 10^5\,\Omega \cdot 10^{-9}\,\mathrm{F}) \approx$ **1.59 kHz**, the magnitude at $f_c$ is $10/\sqrt{2} \approx 7.07$ (lagging the inverted input by $45^\circ$), and at $10\,\mathrm{kHz}$ the gain magnitude is

$$
|H_{\mathrm{LP}}(10\,\mathrm{kHz})| = \frac{10}{\sqrt{1 + (10\,\mathrm{kHz}/1.5915\,\mathrm{kHz})^2}} \approx 1.57,
$$

giving **1.57**.

Adding an input coupling capacitor $C_{\mathrm{in}}$ in series with $R_{\mathrm{in}}$ sets $Z_{\mathrm{in}}(j\omega) = R_{\mathrm{in}} + 1/(j\omega C_{\mathrm{in}}) = \frac{1 + j\omega R_{\mathrm{in}} C_{\mathrm{in}}}{j\omega C_{\mathrm{in}}}$, blocking DC and forming an active band-pass filter with lower corner $f_L = 1/(2\pi R_{\mathrm{in}} C_{\mathrm{in}})$ and upper corner $f_H = 1/(2\pi R_f C_f)$:

$$
H_{\mathrm{BP}}(j\omega) = -\frac{R_f}{R_{\mathrm{in}}}\,\frac{j\,(f/f_L)}{\bigl(1 + j\,(f/f_L)\bigr)\bigl(1 + j\,(f/f_H)\bigr)}.
$$

With $C_{\mathrm{in}} = 10\,\mu\mathrm{F}$ and $C_f = 10\,\mathrm{nF}$ in the same stage ($R_{\mathrm{in}} = 10\,\mathrm{k\Omega}$, $R_f = 100\,\mathrm{k\Omega}$), the corners are **1.59 Hz** and **159 Hz**. At the geometric center $f = 15.9\,\mathrm{Hz}$ (one decade from each corner, $f/f_L = 10$ and $f/f_H = 0.1$), the magnitude is

$$
|H_{\mathrm{BP}}(15.9\,\mathrm{Hz})| = \frac{10 \cdot 10}{\sqrt{1 + 10^2}\sqrt{1 + 0.1^2}} = \frac{10}{1.01} = 9.90
$$

($10/1.01 = 9.90$). Such a band-pass removes a slow baseline and fast noise in one stage.

Unlike a passive RC network, the stage's ideal output impedance is near zero. A load drawing current from the output does not change the network that sets $H$, so stages can be cascaded without the loading shifts of the [filter-loading lesson](10-filter-loading-baseline-and-recovery.md), provided the output current and swing stay within range.

## A second-order stage without an inductor

A first-order stage falls at $-20\,\mathrm{dB}$ per decade. The unity-gain **Sallen–Key low-pass** achieves $-40\,\mathrm{dB}$ per decade using two resistors, two capacitors and a voltage follower ($V_{\mathrm{out}} = V_+$). The input passes through $R_1$ and $R_2$ in series to the follower input $V_+$; $C_1$ feeds back from the resistor junction $V_x$ to $V_{\mathrm{out}}$, and $C_2$ runs from $V_+$ to reference. Writing KCL at $V_+$ and $V_x$ eliminates $V_x = (1 + s R_2 C_2) V_{\mathrm{out}}$ and yields the general second-order transfer function (and its equal-resistor simplification for $R_1 = R_2 = R$):

$$
\begin{aligned}
H(s) &= \frac{V_{\mathrm{out}}(s)}{V_{\mathrm{in}}(s)} = \frac{1}{1 + s C_2(R_1 + R_2) + s^2 R_1 R_2 C_1 C_2}
= \frac{\omega_0^2}{s^2 + (\omega_0/Q)\,s + \omega_0^2}, \\
\text{For } R_1 = R_2 = R: &\qquad
f_0 = \frac{\omega_0}{2\pi} = \frac{1}{2\pi R\sqrt{C_1 C_2}}, \qquad
Q = \frac{1}{2}\sqrt{\frac{C_1}{C_2}}.
\end{aligned}
$$

**Synthetic example:** With $R = 10\,\mathrm{k\Omega}$, $C_1 = 20\,\mathrm{nF}$ and $C_2 = 10\,\mathrm{nF}$,

$$
\begin{aligned}
f_0 &= \frac{1}{2\pi (10^4\,\Omega)\sqrt{(20 \times 10^{-9}\,\mathrm{F})(10 \times 10^{-9}\,\mathrm{F})}} \approx 1.125\,\mathrm{kHz} \approx 1.13\,\mathrm{kHz}, \\
Q &= \frac{1}{2}\sqrt{\frac{20\,\mathrm{nF}}{10\,\mathrm{nF}}} = \frac{1}{\sqrt{2}} \approx 0.707,
\end{aligned}
$$

giving $f_0 \approx$ **1.13 kHz** and quality factor $Q = 0.707$, the maximally flat (Butterworth) response. At $f = 10 f_0$, $|H(10 f_0)| \approx (f_0/f)^2 = 1/100 = 0.010$, a hundredfold reduction versus tenfold for a first-order stage. Quality factor $Q$ plays the same role as in the [series RLC lesson](14-second-order-rlc-transients-resonance-and-impedance.md): raising $C_1/C_2$ raises $Q$, which brings peaking near $f_0$ and ringing in the step response. Positive capacitive feedback through $C_1$ synthesizes the resonance that an inductor would otherwise provide.

## Gain-bandwidth limits

A real op amp's open-loop gain rolls off with frequency. Under a dominant single-pole model $A(j f) = A_0/(1 + j f/f_{\mathrm{dom}})$ with constant **gain-bandwidth product** $\mathrm{GBW} = A_0 f_{\mathrm{dom}}$ (for $A_0 \gg 1$), substituting into the closed-loop denominator $1 + \beta A(j f)$ shows that the $-3\,\mathrm{dB}$ closed-loop bandwidth $f_{\mathrm{cl}}$ is set by the **noise gain** $G_n = 1/\beta = 1 + R_f/R_{\mathrm{in}}$, not by the inverting signal gain magnitude $|A_v| = R_f/R_{\mathrm{in}}$:

$$
\begin{aligned}
\beta &= \frac{R_{\mathrm{in}}}{R_{\mathrm{in}} + R_f}, \qquad G_n = \frac{1}{\beta} = 1 + \frac{R_f}{R_{\mathrm{in}}}, \\
f_{\mathrm{cl}} &\approx \beta\,\mathrm{GBW} = \frac{\mathrm{GBW}}{1 + R_f/R_{\mathrm{in}}}.
\end{aligned}
$$

An inverting gain of $-10$ ($R_f/R_{\mathrm{in}} = 10$) has noise gain $G_n = 1 + 10 = 11$, so with $\mathrm{GBW} = 1\,\mathrm{MHz}$ its closed-loop bandwidth is $f_{\mathrm{cl}} \approx 1\,\mathrm{MHz}/11 \approx$ **91 kHz**. A filter designed at $1.59\,\mathrm{kHz}$ sits far below that limit, and the ideal equations hold. A filter or differentiator that demands substantial gain near $\mathrm{GBW}$ does not. Slew rate, output current and the stability margin of capacitive feedback set further limits that this lesson does not quantify.

## Common mistakes

- Forgetting the inversion: summers, integrators, differentiators and inverting filters all carry a minus sign.
- Assuming one input of a summer changes the current from another; the virtual ground isolates them.
- Building a pure integrator with no DC path and expecting it to hold zero with no input; offsets ramp it into saturation.
- Using a pure differentiator on a noisy sensor signal; its gain rises without bound with frequency.
- Computing closed-loop bandwidth from the signal gain $|R_f/R_{\mathrm{in}}|$ rather than the noise gain $1 + R_f/R_{\mathrm{in}}$.
- Applying the ideal transfer function when the output has saturated or the loop is unstable.

## Worked example

**Problem.** A synthetic sensor signal of a few tens of millivolts contains useful content below $20\,\mathrm{Hz}$ and unwanted noise above $1\,\mathrm{kHz}$. Design an inverting active low-pass with DC gain $-20$ and a corner near $100\,\mathrm{Hz}$ using $R_{\mathrm{in}} = 10\,\mathrm{k\Omega}$, and check it against an op amp with $\mathrm{GBW} = 1\,\mathrm{MHz}$.

**Step 1: gain.** Set $R_f = |A_v|\,R_{\mathrm{in}} = 20 \times 10\,\mathrm{k\Omega} = 200\,\mathrm{k\Omega}$.

**Step 2: corner.** Solve for $C_f$, choose the nearest standard value $8.2\,\mathrm{nF}$, and recompute the realized corner frequency:

$$
\begin{aligned}
C_{f,\mathrm{target}} &= \frac{1}{2\pi R_f f_c} = \frac{1}{2\pi (200 \times 10^3\,\Omega)(100\,\mathrm{Hz})} \approx 7.96\,\mathrm{nF}, \\
C_f = 8.2\,\mathrm{nF} &\implies f_c = \frac{1}{2\pi (200 \times 10^3\,\Omega)(8.2 \times 10^{-9}\,\mathrm{F})} \approx 97.0\,\mathrm{Hz},
\end{aligned}
$$

giving $f_c =$ **97.0 Hz**.

**Step 3: attenuation.** Evaluate the transfer magnitude at $f = 1\,\mathrm{kHz}$:

$$
|H(1\,\mathrm{kHz})| = \frac{20}{\sqrt{1 + (1000\,\mathrm{Hz}/97.0\,\mathrm{Hz})^2}} \approx 1.93,
$$

yielding **1.93** compared with $20$ in the passband, about a tenfold relative reduction.

**Step 4: gain-bandwidth check.** Compute the noise gain and closed-loop op-amp bandwidth:

$$
G_n = 1 + \frac{R_f}{R_{\mathrm{in}}} = 1 + \frac{200\,\mathrm{k\Omega}}{10\,\mathrm{k\Omega}} = 21, \qquad
f_{\mathrm{cl}} \approx \frac{\mathrm{GBW}}{G_n} = \frac{1\,\mathrm{MHz}}{21} \approx 47.6\,\mathrm{kHz}.
$$

Because $47.6\,\mathrm{kHz} \gg 97.0\,\mathrm{Hz}$, the ideal filter equations hold well if the output remains within its linear swing (a $50\,\mathrm{mV}$ input produces $-1.0\,\mathrm{V}$ in the passband).

## Limits of this lesson

All values are synthetic. The analysis assumes an ideal op amp in its linear range with a stable loop, ideal components and a single-pole gain-bandwidth model where stated. Component tolerances, capacitor leakage and dielectric absorption, input bias current through large resistors, slew rate, output current limits and layout parasitics are omitted. Differentiator and capacitive-feedback stability are described qualitatively; phase-margin analysis and oscillator design are not developed. Nothing here is a hardware design, component recommendation or patient-connected circuit. The text maps describe connections and have not had assistive-technology review. Original instruction has substantial AI assistance, and the course stays partial, unreviewed and formative-only.
