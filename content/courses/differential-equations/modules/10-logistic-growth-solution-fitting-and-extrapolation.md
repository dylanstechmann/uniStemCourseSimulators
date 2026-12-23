# Logistic growth: the exact solution, fitting from data and the risk of extrapolating

Cells in a culture dish multiply almost exponentially at first and then slow as they run out of space or medium. The logistic equation is the simplest model with that shape, and unlike most nonlinear equations it can be solved in closed form. The solution yields the time to reach any fraction of carrying capacity, identifies where growth is fastest, and—most usefully—exposes why a growth rate fitted during the early exponential phase can fail dramatically when extrapolated to later times. This lesson solves the equation, derives the quantities that matter, and compares the logistic curve against a naive exponential forecast. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Solve the logistic equation by separation of variables and evaluate the solution at a given time.
2. Compute the half-capacity time, the fraction of capacity reached, the early doubling time and the maximum growth rate.
3. Fit the growth rate from two counts by a logit transformation and quantify the error of an exponential extrapolation.

## The equation and its solution

The logistic equation models density-limited growth with intrinsic growth rate $r > 0$ and carrying capacity $K > 0$:

$$
\frac{dN}{dt} = r N\left(1 - \frac{N}{K}\right), \qquad N(0) = N_0 \in (0, K).
$$

Separating variables and applying the partial-fraction identity $\frac{1}{N(1 - N/K)} = \frac{1}{N} + \frac{1/K}{1 - N/K} = \frac{1}{N} + \frac{1}{K - N}$ yields

$$
\begin{aligned}
\int_{N_0}^{N} \left(\frac{1}{u} + \frac{1}{K - u}\right)du &= \int_0^t r\,ds, \\
\ln\!\left(\frac{N}{K - N}\right) - \ln\!\left(\frac{N_0}{K - N_0}\right) &= r t, \\
\frac{N(t)}{K - N(t)} &= \frac{N_0}{K - N_0}\,e^{rt}.
\end{aligned}
$$

Solving algebraically for $N(t)$ gives the closed-form logistic trajectory:

$$
N(t) = \frac{K}{1 + \left(\dfrac{K - N_0}{N_0}\right)e^{-rt}}.
$$

(Equivalently, setting $w = 1/N$ converts the Bernoulli equation $\frac{dN}{dt} - rN = -\frac{r}{K}N^2$ into the linear equation $\frac{dw}{dt} + rw = \frac{r}{K}$, recovering the exact same solution.) The intermediate logarithmic step also defines the **logit transformation**:

$$
\operatorname{logit}(N) \equiv \ln\!\left(\frac{N}{K - N}\right) = \ln\!\left(\frac{N_0}{K - N_0}\right) + r t,
$$

which maps the S-shaped curve onto a straight line of slope $r$ whenever $K$ is known.

**Synthetic culture:** $K = 8\text{ million cells}$, $N_0 = 0.2\text{ million}$, and $r = 0.05\,\mathrm{h}^{-1}$, so the initial capacity ratio is $\frac{K - N_0}{N_0} = \frac{7.8}{0.2} = 39$. Evaluating at $t = 24\,\mathrm{h}$ and $t = 48\,\mathrm{h}$ gives

$$
\begin{aligned}
N(24\,\mathrm{h}) &= \frac{8}{1 + 39\,e^{-0.05 \times 24}} = \frac{8}{1 + 39\,e^{-1.2}} \approx 0.6276\text{ million}, \\
\frac{N(48\,\mathrm{h})}{K} &= \frac{1}{1 + 39\,e^{-2.4}} \approx 0.2204, \qquad N(48\,\mathrm{h}) \approx 1.763\text{ million}.
\end{aligned}
$$

## Times and rates that matter

From the closed-form solution and the differential equation, four characteristic quantities summarize the trajectory:

- **Half-capacity time ($t_{1/2}$):** $N = K/2$ occurs when the denominator equals $2$, i.e., $\frac{K - N_0}{N_0}e^{-rt_{1/2}} = 1$:

$$
t_{1/2} = \frac{1}{r}\ln\!\left(\frac{K - N_0}{N_0}\right) = \frac{\ln 39}{0.05} \approx 73.3\,\mathrm{h}.
$$

- **Time to $90\%$ of capacity ($t_{90}$):** setting $\frac{N}{K} = 0.9$ requires the denominator to equal $\frac{1}{0.9} = 1 + \frac{1}{9}$, so $\frac{K - N_0}{N_0}e^{-rt_{90}} = \frac{1}{9}$:

$$
t_{90} = \frac{1}{r}\ln\!\left(9\,\frac{K - N_0}{N_0}\right) = \frac{\ln(351)}{0.05} \approx 117.2\,\mathrm{h}.
$$

- **Early doubling time ($t_d$):** while $N \ll K$, $1 - N/K \approx 1$ and growth is nearly exponential ($N \approx N_0 e^{rt}$), giving

$$
t_d = \frac{\ln 2}{r} = \frac{\ln 2}{0.05} \approx 13.86\,\mathrm{h}.
$$

- **Maximum growth rate (inflection point):** differentiating $\frac{dN}{dt} = rN(1 - N/K)$ with respect to $t$ yields $\frac{d^2 N}{dt^2} = r\left(1 - \frac{2N}{K}\right)\frac{dN}{dt}$, which vanishes at $N = K/2$:

$$
\left(\frac{dN}{dt}\right)_{\max} = r\left(\frac{K}{2}\right)\!\left(1 - \frac{1}{2}\right) = \frac{r K}{4} = \frac{0.05 \times 8}{4} = 0.10\text{ million cells per hour}.
$$

The curve is S-shaped with its steepest slope (inflection) at $N = K/2$, reached here at $t_{1/2} = 73.3\,\mathrm{h}$—long after the early phase that most short experiments sample.

## Fitting the rate

When $K$ is known, two counts determine $r$ directly from the logit line. Using $N_0 = 0.2\text{ million}$ at $t = 0$ and $N(24) = 0.6276\text{ million}$ (rounded to $0.628\text{ million}$) at $t = 24\,\mathrm{h}$:

$$
\begin{aligned}
\operatorname{logit}(N_0) &= \ln\!\left(\frac{0.2}{7.8}\right) \approx -3.664, \qquad \operatorname{logit}\bigl(N(24)\bigr) = \ln\!\left(\frac{0.6276}{7.3724}\right) \approx -2.464, \\
\hat{r} &= \frac{\operatorname{logit}\bigl(N(24)\bigr) - \operatorname{logit}(N_0)}{24 - 0} \approx \frac{-2.464 - (-3.664)}{24} = 0.0500\,\mathrm{h}^{-1},
\end{aligned}
$$

recovering the underlying parameter $r$. In real experiments, counts carry noise and $K$ is unknown; regressing $\ln N$ against $t$ over an early window systematically underestimates $r$ because saturation has already begun reducing the per-capita rate $r(1 - N/K)$.

## The risk of extrapolating

Suppose the early phase is matched exactly by the unconstrained exponential $N_{\mathrm{exp}}(t) = 0.2\,e^{0.05t}$ and extrapolated forward:

$$
\begin{aligned}
t = 24\,\mathrm{h}:\quad & N_{\mathrm{exp}}(24) = 0.2\,e^{1.2} \approx 0.664\text{ million} \quad \text{vs.}\quad N(24) \approx 0.628\text{ million} \quad (+5.8\%), \\
t = 72\,\mathrm{h}:\quad & N_{\mathrm{exp}}(72) = 0.2\,e^{3.6} \approx 7.32\text{ million} \quad \text{vs.}\quad N(72) \approx 3.873\text{ million} \quad (+3.45\text{ million},\ \approx 89\%), \\
t = 96\,\mathrm{h}:\quad & N_{\mathrm{exp}}(96) = 0.2\,e^{4.8} \approx 24.3\text{ million} \quad (3.0 \times K).
\end{aligned}
$$

At $24\,\mathrm{h}$ the $5.8\%$ overestimate looks harmless. By $72\,\mathrm{h}$, the exponential forecast overshoots the logistic trajectory by $3.45\text{ million cells}$ (about $89\%$ of the true value), and by $96\,\mathrm{h}$ it predicts $24.3\text{ million cells}$—$3.0$ times the carrying capacity of $8\text{ million}$ that the culture cannot exceed. A tight fit inside the observation window provides no guarantee of accuracy outside that window.

## Common mistakes

- Using the early doubling time to predict counts after the culture has begun to saturate.
- Forgetting that the logistic solution has the ratio $(K - N_0)/N_0$, not $K/N_0$.
- Treating the time to half capacity as half the time to reach capacity; the logistic approaches $K$ only asymptotically, so even the time to $90\%$ ($117\,\mathrm{h}$) is $1.6$ times the time to half capacity.
- Applying the logit transformation with a wrong value of $K$.
- Treating the growth rate $r$ as the observed relative growth rate (it is the limiting rate at $N \ll K$).
- Judging a model only by how well it fits the data it was fitted to.

## Worked example

**Problem.** A synthetic culture has $K = 5\text{ million}$, $N_0 = 0.1\text{ million}$, and $r = 0.08\,\mathrm{h}^{-1}$. Find the half-capacity time, $N$ at $36\,\mathrm{h}$, the early doubling time, and the maximum growth rate, and compare the exponential and logistic forecasts at $72\,\mathrm{h}$.

**Step 1: ratio and half-capacity time.**

$$
\frac{K - N_0}{N_0} = \frac{5 - 0.1}{0.1} = 49,
\qquad
t_{1/2} = \frac{\ln 49}{0.08} \approx 48.6\,\mathrm{h}.
$$

**Step 2: $N$ at $36\,\mathrm{h}$.**

$$
N(36\,\mathrm{h}) = \frac{5}{1 + 49\,e^{-0.08 \times 36}} = \frac{5}{1 + 49\,e^{-2.88}} \approx 1.333\text{ million}.
$$

**Step 3: characteristic rates.**

$$
t_d = \frac{\ln 2}{0.08} \approx 8.66\,\mathrm{h},
\qquad
\left(\frac{dN}{dt}\right)_{\max} = \frac{r K}{4} = \frac{0.08 \times 5}{4} = 0.10\text{ million per hour}.
$$

**Step 4: forecasts at $72\,\mathrm{h}$.**

$$
\begin{aligned}
N_{\mathrm{exp}}(72) &= 0.1\,e^{0.08 \times 72} = 0.1\,e^{5.76} \approx 31.7\text{ million}, \\
N_{\mathrm{log}}(72) &= \frac{5}{1 + 49\,e^{-5.76}} \approx 4.33\text{ million},
\end{aligned}
$$

where the logistic prediction properly stays bounded by the carrying capacity $K = 5\text{ million}$.

## Limits of this lesson

All numbers are synthetic. The logistic equation is a minimal model: it assumes that the growth rate falls linearly with $N$ and that the culture is homogeneous. Real cultures can have a lag phase, a death phase and nutrient depletion that is not logistic, and the counts carry error that the formulas ignore.
