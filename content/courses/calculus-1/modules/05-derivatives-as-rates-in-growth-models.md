# Derivatives as rates in growth models: exponential and logistic growth, doubling time and the fastest-growth point

A cell culture, a regenerating tissue and a bacterial infection all grow, and how fast they grow is a derivative. This lesson uses differential calculus to read growth models: what the derivative of an exponential says, how to estimate a growth rate from two counts, why logistic growth is fastest at half its capacity, and how long it takes to approach the limit. The same tools describe decay, from radioactive tracers to drug clearance to the loss of a cell population.

## Learning objectives

By the end of this lesson, you should be able to:

1. Relate the specific growth rate $r$ of an exponential model to its derivative and to doubling time, and predict population size at a later time.
2. Estimate $r$ from two measurements using logarithms and explain why a semi-log plot is linear for exponential growth.
3. Use the derivative of the logistic model to find the population of maximum growth rate and solve for the time to reach a fraction of capacity.

## Exponential growth and its derivative

If each cell divides independently at the same constant per-capita rate $r$, the population $N(t)$ grows in direct proportion to its current size:

$$
\frac{dN}{dt} = rN, \qquad N(t) = N_0 e^{rt}.
$$

Differentiating the explicit solution via the chain rule immediately verifies that it satisfies the rate equation:

$$
\frac{d}{dt}\left(N_0 e^{rt}\right) = N_0 \cdot r e^{rt} = r\left(N_0 e^{rt}\right) = rN(t).
$$

The parameter $r$ is the **specific** (per-capita) growth rate, carrying inverse-time units such as $\mathrm{h}^{-1}$, because the exponent $rt$ must be dimensionless. The doubling time $t_d$ is the elapsed interval over which $N(t + t_d) = 2N(t)$, which cancels $N_0 e^{rt}$ and leaves

$$
e^{r t_d} = 2 \iff r t_d = \ln 2 \iff r = \frac{\ln 2}{t_d}.
$$

**Synthetic culture:** Let $N_0 = 10^5\,\text{cells}$ and $t_d = 24\,\mathrm{h}$, so

$$
r = \frac{\ln 2}{24\,\mathrm{h}} \approx 0.02888\,\mathrm{h}^{-1}.
$$

After $t = 72\,\mathrm{h}$ (exactly three doubling intervals), the predicted count is

$$
N(72) = 10^5\,e^{(0.02888\,\mathrm{h}^{-1})(72\,\mathrm{h})} = 10^5 \times 2^3 = 8 \times 10^5\,\text{cells}.
$$

The absolute growth rate $\frac{dN}{dt}$ in cells per hour is not constant even though $r$ is constant: at $N = 4 \times 10^5\,\text{cells}$, the absolute rate is $rN = (0.02888\,\mathrm{h}^{-1})(4 \times 10^5\,\text{cells}) = 11552\,\text{cells/h}$, four times the initial rate of $2888\,\text{cells/h}$ at $N_0 = 10^5\,\text{cells}$.

## Estimating $r$ from data

Taking the natural logarithm of both sides of $N(t) = N_0 e^{rt}$ transforms multiplicative exponential growth into an affine function of time:

$$
\ln N(t) = \ln N_0 + rt.
$$

A plot of $\ln N$ against $t$ is therefore a straight line with slope $r$ and vertical intercept $\ln N_0$, which is why exponential kinetics are inspected on a semi-log axis. Evaluating $\ln N(t)$ at two distinct measurement times $t_1$ and $t_2$ and subtracting eliminates the unknown intercept $\ln N_0$:

$$
\ln N_2 - \ln N_1 = r(t_2 - t_1) \implies r = \frac{\ln(N_2 / N_1)}{t_2 - t_1}.
$$

Notice that the ratio $N_2 / N_1$ inside the logarithm is dimensionless, so $r$ cleanly inherits the units of $(t_2 - t_1)^{-1}$. If base-$10$ logarithms are plotted instead, $\log_{10} N(t) = \log_{10} N_0 + \frac{r}{\ln 10}\,t$, so the base-$10$ slope must be multiplied by $\ln 10 \approx 2.3026$ to recover $r$.

With synthetic counts of $N_1 = 2 \times 10^5\,\text{cells}$ at $t_1 = 10\,\mathrm{h}$ and $N_2 = 5 \times 10^5\,\text{cells}$ at $t_2 = 40\,\mathrm{h}$, we obtain

$$
r = \frac{\ln(5 \times 10^5 / (2 \times 10^5))}{40 - 10} = \frac{\ln 2.5}{30\,\mathrm{h}} \approx 0.03054\,\mathrm{h}^{-1},
\qquad
t_d = \frac{\ln 2}{r} \approx 22.7\,\mathrm{h}.
$$

Two points always determine a line and therefore cannot test whether growth was actually exponential between $t_1$ and $t_2$; additional time points on a semi-log plot are needed to check whether the observations stay collinear.

## Logistic growth: a limit to growth

Real cultures run out of space or nutrients. The logistic model multiplies the exponential rate by a crowding factor $(1 - N/K)$ with carrying capacity $K > 0$:

$$
\frac{dN}{dt} = f(N) = rN\!\left(1 - \frac{N}{K}\right) = rN - \frac{r}{K}N^2.
$$

When $N \ll K$, the factor $1 - N/K \approx 1$ and the curve behaves nearly exponentially; as $N \to K^-$, the rate $\frac{dN}{dt} \to 0$ and growth halts. To find the population at which absolute growth is fastest, optimize the concave parabola $f(N)$ with respect to $N$ on $(0, K)$:

$$
f'(N) = r - \frac{2r}{K}N = 0 \implies N = \frac{K}{2},
\qquad
f''(N) = -\frac{2r}{K} < 0.
$$

The strictly negative second derivative confirms that $N = K/2$ is the unique global maximum of the growth rate, with peak rate

$$
f\!\left(\frac{K}{2}\right) = r\left(\frac{K}{2}\right)\!\left(1 - \frac{1}{2}\right) = \frac{rK}{4}.
$$

Applying the chain rule to $\frac{dN}{dt} = f(N)$ gives the curvature of $N(t)$ with respect to time:

$$
\frac{d^2 N}{dt^2} = f'(N)\,\frac{dN}{dt} = r\!\left(1 - \frac{2N}{K}\right)\frac{dN}{dt}.
$$

For $0 < N < K/2$, we have $\frac{d^2 N}{dt^2} > 0$ (concave up, accelerating growth); for $K/2 < N < K$, $\frac{d^2 N}{dt^2} < 0$ (concave down, decelerating growth). Thus $N = K/2$ is the inflection point of the S-shaped curve $N(t)$. For synthetic carrying capacity $K = 10^6\,\text{cells}$ and $r = 0.02888\,\mathrm{h}^{-1}$, the fastest growth rate is $\frac{rK}{4} = 7220\,\text{cells/h}$, attained at $N = 5 \times 10^5\,\text{cells}$.

## Time to approach the limit

Solving the logistic differential equation with initial population $N(0) = N_0 \in (0, K)$ gives the explicit trajectory

$$
N(t) = \frac{K}{1 + A e^{-rt}}, \qquad A = \frac{K - N_0}{N_0}.
$$

To find the time $t$ required to reach a target fraction $p = N(t)/K \in (N_0/K, 1)$ of carrying capacity, isolate $e^{-rt}$ and take the natural logarithm:

$$
p = \frac{1}{1 + A e^{-rt}}
\implies A e^{-rt} = \frac{1 - p}{p}
\implies e^{rt} = \frac{p}{1 - p}\cdot\frac{K - N_0}{N_0}
\implies t = \frac{1}{r}\ln\!\left(\frac{p}{1 - p}\cdot\frac{K - N_0}{N_0}\right).
$$

For $p = 0.9$, $K = 10^6\,\text{cells}$, $N_0 = 10^5\,\text{cells}$, and $r = 0.02888\,\mathrm{h}^{-1}$, both ratios inside the logarithm equal $9$:

$$
t = \frac{1}{0.02888\,\mathrm{h}^{-1}}\ln\!\left(\frac{0.9}{0.1}\cdot\frac{9 \times 10^5}{10^5}\right)
= \frac{\ln 81}{0.02888\,\mathrm{h}^{-1}} \approx 152\,\mathrm{h}.
$$

Because $\frac{p}{1 - p}$ diverges as $p \to 1^-$, growth slows sharply near $K$: "how long until confluence" depends sensitively on which fraction $p$ is chosen to represent confluence.

## Common mistakes

- Confusing the specific growth rate $r$ (units $\mathrm{h}^{-1}$) with the absolute growth rate $\frac{dN}{dt}$ (units $\text{cells/h}$); they differ by a factor of $N$.
- Using $\log_{10}$ instead of $\ln$ in $r = \frac{\ln 2}{t_d}$: base-$10$ logarithms give a rate smaller by a factor of $\ln 10 \approx 2.3026$.
- Reading an apparent doubling time off a late, crowded stage of growth and treating it as the population's intrinsic rate $r$.
- Assuming the S-curve is symmetric in time around its inflection point for every saturating model; logistic growth is symmetric about $N = K/2$, but asymmetric models (such as Gompertz growth) are not.

## Worked example

**Problem.** In the synthetic logistic model above ($r = 0.02888\,\mathrm{h}^{-1}$, $K = 10^6\,\text{cells}$), what is the growth rate at $N = 4 \times 10^5\,\text{cells}$, and how does it compare with the unconstrained exponential prediction?

**Step 1: logistic rate.** At $N/K = 0.4$, the crowding factor is $1 - N/K = 0.6$, so

$$
\left.\frac{dN}{dt}\right|_{\text{logistic}} = rN\!\left(1 - \frac{N}{K}\right)
= \left(0.02888\,\mathrm{h}^{-1}\right)\left(4 \times 10^5\,\text{cells}\right)(1 - 0.4)
\approx 6931\,\text{cells/h}.
$$

**Step 2: exponential rate.** Removing the carrying-capacity term leaves the unconstrained exponential rate

$$
\left.\frac{dN}{dt}\right|_{\text{exp}} = rN
= \left(0.02888\,\mathrm{h}^{-1}\right)\left(4 \times 10^5\,\text{cells}\right)
= 11552\,\text{cells/h}.
$$

**Step 3: interpretation.** Taking the ratio gives $6931 / 11552 = 0.60$, confirming that crowding already reduces the growth rate by $40\%$ when the population is at $40\%$ of capacity. A doubling time measured late in a culture therefore understates the intrinsic specific rate $r$, which is why specific growth rates are estimated during the early, near-exponential phase where $N \ll K$.

## Limits of this lesson

All parameters and counts are synthetic. Real populations have lag phases, cell death, heterogeneous subpopulations, spatial structure and nutrient depletion that the single-variable exponential and logistic models only summarize.
