# Convolution and impulse response: why a sensor blurs and delays what it measures

No sensor responds instantly. An oxygen probe, a temperature sensor or a fluorescent reporter integrates its input over some time, so the recorded signal is a smoothed and delayed version of the real one. For linear time-invariant (LTI) systems, one function describes this completely: the **impulse response**. The output is the input convolved with it. This lesson computes a discrete convolution by hand, connects a first-order sensor's impulse response to its step and ramp responses, and shows how to correct, or at least account for, the lag.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the output of a discrete linear time-invariant system by convolving an input sequence with an impulse response.
2. Relate a first-order sensor's impulse response to its step response and time constant, and to its transfer function.
3. Quantify the lag and error a first-order sensor introduces for step and ramp inputs, and evaluate strategies to correct them.

## Linearity, time invariance and the impulse response

A system is **linear** if scaling and adding inputs scales and adds outputs, and **time-invariant** if delaying the input simply delays the output. Decomposing any input into shifted impulses and applying linearity and time invariance yields the **convolution** operation in discrete and continuous time:

$$
\begin{aligned}
\text{Discrete time:} &\quad y[n] = (h * x)[n] = \sum_{k=-\infty}^{\infty} h[k]\,x[n - k], \\
\text{Continuous time:} &\quad y(t) = (h * x)(t) = \int_{-\infty}^{\infty} h(\tau)\,x(t - \tau)\,d\tau.
\end{aligned}
$$

Each output value is a weighted combination of current and past inputs (for causal $h$, where $h[k] = 0$ for $k < 0$ and $h(t) = 0$ for $t < 0$), with $h$ supplying the memory weights.

**Synthetic discrete example.** A causal sampled sensor has finite impulse response $h[0] = 0.5$, $h[1] = 0.3$, $h[2] = 0.2$ (weights for the current sample and the two preceding samples; they satisfy $\sum_{k=0}^{2} h[k] = 1$, so a constant input is reproduced with unit DC gain). Let the input be the three-sample pulse $x = [0, 0, 1, 1, 1, 0, 0]$ of length $N_x = 7$ (nonzero at $n = 2, 3, 4$). Evaluating the causal convolution sum $y[n] = \sum_{k=0}^{2} h[k]\,x[n - k]$ across every output index yields

$$
\begin{aligned}
y[0] &= 0.0, \qquad y[1] = 0.0, \\
y[2] &= 0.5(1) + 0.3(0) + 0.2(0) = 0.5, \\
y[3] &= 0.5(1) + 0.3(1) + 0.2(0) = 0.8, \\
y[4] &= 0.5(1) + 0.3(1) + 0.2(1) = 1.0, \\
y[5] &= 0.5(0) + 0.3(1) + 0.2(1) = 0.5, \\
y[6] &= 0.5(0) + 0.3(0) + 0.2(1) = 0.2, \\
y[7] &= 0.0, \qquad y[8] = 0.0.
\end{aligned}
$$

Thus $y = [0.0, 0.0, 0.5, 0.8, 1.0, 0.5, 0.2, 0.0, 0.0]$. The pulse is spread over five nonzero samples, its rising and falling edges are softened, and its value drops below the plateau wherever the $3$-sample kernel overhangs the pulse edges. For finite sequences of lengths $N_x$ and $N_h$, the full convolved sequence has length

$$
N_y = N_x + N_h - 1 = 7 + 3 - 1 = 9,
$$

which is longer than the input by $N_h - 1$ samples.

## The first-order sensor

Many physical sensors behave like a unity-gain first-order lag with time constant $\tau > 0$:

$$
\begin{aligned}
\tau\,\frac{dy(t)}{dt} + y(t) &= x(t), \qquad H(s) = \frac{Y(s)}{X(s)} = \frac{1}{\tau s + 1} = \frac{1/\tau}{s + 1/\tau}, \\
h(t) &= \mathcal{L}^{-1}\{H(s)\} = \frac{1}{\tau}\,e^{-t/\tau} \quad (t \ge 0), \qquad \int_0^{\infty} h(t)\,dt = 1.
\end{aligned}
$$

Recent inputs receive the largest weight ($h(0) = 1/\tau$) and older inputs decay exponentially with time constant $\tau$. With $\tau = 2\,\mathrm{s}$, the impulse response values are

$$
\begin{aligned}
h(0) &= \frac{1}{2} = 0.5\,\mathrm{s}^{-1}, \qquad h(1\,\mathrm{s}) = \frac{1}{2}\,e^{-0.5} = 0.3033\,\mathrm{s}^{-1}, \\
h(2\,\mathrm{s}) &= \frac{1}{2}\,e^{-1} = 0.1839\,\mathrm{s}^{-1}, \qquad h(3\,\mathrm{s}) = \frac{1}{2}\,e^{-1.5} = 0.1116\,\mathrm{s}^{-1}.
\end{aligned}
$$

The **unit step response** $y_{\mathrm{step}}(t)$ is the convolution of $h(t)$ with the unit step $u_s(t)$, which simplifies to the running integral of the impulse response:

$$
y_{\mathrm{step}}(t) = \int_0^{t} h(\tau')\,d\tau' = \int_0^{t} \frac{1}{\tau}\,e^{-\tau'/\tau}\,d\tau' = 1 - e^{-t/\tau} \qquad (t \ge 0).
$$

After one time constant ($t = \tau$) the sensor shows $1 - e^{-1} \approx 63\%$ ($63.2\%$) of a sudden change; after $2\tau = 4\,\mathrm{s}$ it shows $1 - e^{-2} \approx 86.5\%$; and only after about $5\tau$ ($1 - e^{-5} \approx 99.3\%$) is it within $1\%$ of the new level.

## Lag on a ramp

Suppose the true signal rises steadily at slope $a$ starting at $t = 0$, so $x(t) = a\,t$ for $t \ge 0$. Convolving $x(t)$ with $h(t) = \frac{1}{\tau}e^{-t/\tau}$ and integrating by parts gives the exact ramp response:

$$
\begin{aligned}
y_{\mathrm{ramp}}(t) &= \int_0^{t} \frac{1}{\tau}\,e^{-\tau'/\tau}\,a(t - \tau')\,d\tau' \\
&= a\,t\left(1 - e^{-t/\tau}\right) - a\Bigl[\tau\left(1 - e^{-t/\tau}\right) - t\,e^{-t/\tau}\Bigr] \\
&= a\,(t - \tau) + a\,\tau\,e^{-t/\tau}.
\end{aligned}
$$

Once the transient $a\tau e^{-t/\tau}$ decays ($t \gg \tau$), the sensor follows the same slope $a$ with a constant **time lag of $\tau$ seconds** and a constant **tracking error**:

$$
e_{\mathrm{ramp}}(\infty) = \lim_{t \to \infty}\bigl(x(t) - y_{\mathrm{ramp}}(t)\bigr) = a\,\tau.
$$

For a signal rising at $a = 0.5\,\mathrm{units/s}$ and $\tau = 2\,\mathrm{s}$, the steady error is $0.5 \times 2 = 1.0\,\mathrm{units}$. In a fast-changing experiment (an oxygen drop when cells are added, a temperature transient when a door opens) the sensor can miss the true extreme and report events late.

## Correcting for the sensor

- **Choose a faster sensor**, with $\tau$ well below the time scale of interest.
- **Model-based correction (deconvolution):** inverting the first-order sensor ODE $\tau\frac{dy}{dt} + y = x$ directly gives

$$
\hat{x}(t) = y(t) + \tau\,\frac{dy(t)}{dt}, \qquad \left|H^{-1}(j\omega)\right| = \left|1 + j\omega\tau\right| = \sqrt{1 + (\omega\tau)^2}.
$$

  This recovers the input in principle, but because $|H^{-1}(j\omega)|$ grows linearly with $\omega$ at high frequency, differentiation strongly amplifies measurement noise; practical deconvolution requires pre-smoothing and an accurate $\tau$.
- **Report the response time with the data**, so readers know which features could not have been resolved.
- **Compare like with like:** two sensors with different $\tau$ will report different peak values for the same event.

## Common mistakes

- Treating a sensor's reading during a transient as the true value.
- Forgetting that convolution makes the output longer than the input by $N_h - 1$ samples.
- Deconvolving noisy data without filtering, which amplifies noise.
- Using a step response time from the datasheet that was measured under different conditions (flow, temperature, membrane condition).

## Worked example

**Problem.** A dissolved-oxygen sensor with $\tau = 2\,\mathrm{s}$ reads $60\%$ of saturation $4\,\mathrm{s}$ after a sudden change from $100\%$ to $20\%$. What was the true value, and how should the reading be interpreted?

**Step 1: predicted first-order step response.** Starting from $y(0) = 100\%$ with step target $x_{\mathrm{final}} = 20\%$, the first-order sensor model predicts

$$
\begin{aligned}
y(t) &= 20\% + (100\% - 20\%)\,e^{-t/\tau}, \\
y(4\,\mathrm{s}) &= 20\% + 80\%\,e^{-4/2} = 20\% + 80\%\,e^{-2} = 30.8\%.
\end{aligned}
$$

**Step 2: diagnosis.** The observed $60\%$ is much higher than this $30.8\%$ prediction, which implies either that the effective time constant $\tau$ is longer than the stated $2\,\mathrm{s}$ (for example due to membrane fouling or stagnant flow) or that the medium's oxygen drop was not instantaneous.

**Step 3: interpretation.** Either way, if the change in the medium was sudden, the true level has already reached $20\%$ and the sensor is lagging behind. Waiting $5\tau = 10\,\mathrm{s}$ before taking a steady reading, or fitting the exponential decay to estimate the asymptote, gives a value that reflects the medium rather than the sensor's lag.

## Limits of this lesson

The sensor model is a synthetic first-order system; real sensors can have dead time, nonlinearity and drift. Convolution applies only to linear time-invariant behavior.
