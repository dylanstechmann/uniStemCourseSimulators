# Exponential Growth/Decay, Continuous Compounding, Logarithmic Laws, and Log-Linearization

**Course:** Precalculus and Quantitative Foundations (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Discrete vs. Continuous Exponential Scaling and Half-Life Invariance

An exponential function $f(t) = A_0 b^t$ ($A_0 > 0$, base $b > 0$, $b \neq 1$) transforms equal additive input increments $\Delta t$ into constant multiplicative output ratios:

$$\frac{f(t + \Delta t)}{f(t)} = \frac{A_0 b^{t + \Delta t}}{A_0 b^t} = b^{\Delta t}.$$

Because this ratio depends solely on the elapsed interval $\Delta t$ and never on the starting time $t$ or initial amplitude $A_0$, exponential processes exhibit **scale-invariant doubling times and half-lives**. Writing continuous exponential scaling in natural base $e$ via $b = e^k$ ($k = \ln b$) gives $y(t) = y_0 e^{kt}$. Solving $y(t + t_d) = 2 y(t)$ for growth ($k > 0$) and $y(t + t_{1/2}) = \frac{1}{2} y(t)$ for decay ($k < 0$) cancels $y_0 e^{kt}$ completely:

$$e^{k t_d} = 2 \implies t_d = \frac{\ln 2}{k} \quad (k > 0), \qquad e^{k t_{1/2}} = \frac{1}{2} \implies t_{1/2} = \frac{\ln 2}{|k|} \quad (k < 0).$$

Doubling or halving the initial amplitude $y_0$ shifts the vertical curve by a constant factor without changing $t_d$ or $t_{1/2}$ by a single second.

## 2. First-Principles Derivations: Compounding Limit, Log Laws, Logistic Inflection, and Linearization

### 2.1 Continuous Compounding Limit $(1 + r/n)^{nt} \to e^{rt}$

Suppose an initial principal $A_0 > 0$ grows at nominal annual rate $r > 0$ compounded $n$ times per year. Each compounding step multiplies the balance by $1 + \frac{r}{n}$; after $nt$ periods over $t$ years,

$$A_n(t) = A_0\left(1 + \frac{r}{n}\right)^{nt}.$$

Introduce the dimensionless substitution $m = \frac{n}{r}$ (so $n = mr$ and $m \to \infty$ as $n \to \infty$):

$$A_n(t) = A_0\left[\left(1 + \frac{1}{m}\right)^m\right]^{rt}.$$

By the Binomial Theorem for positive integer $m$,

$$\left(1 + \frac{1}{m}\right)^m = \sum_{j=0}^m \binom{m}{j}\frac{1}{m^j} = 1 + 1 + \sum_{j=2}^m \frac{1}{j!}\prod_{s=0}^{j-1}\left(1 - \frac{s}{m}\right).$$

Every factor $1 - \frac{s}{m}$ increases strictly with $m$ yet remains bounded above by $1$, and since $j! \ge 2^{j-1}$ for all $j \ge 2$, the partial sum is strictly bounded above by $1 + 1 + \sum_{j=2}^m 2^{-(j-1)} < 3$. Being strictly increasing and bounded above between $2$ and $3$, the sequence converges to Euler's constant $e = \lim_{m \to \infty}(1 + 1/m)^m \approx 2.71828183$. Continuity of the power function $u \mapsto u^{rt}$ then gives

$$\lim_{n \to \infty} A_0\left(1 + \frac{r}{n}\right)^{nt} = A_0 e^{rt}.$$

The **effective annual yield (APY)** $\left(1 + \frac{r}{n}\right)^n - 1$ climbs monotonically from $r$ (annual, $n = 1$) toward the strict upper ceiling $e^r - 1$ (continuous compounding); increasing compounding frequency beyond daily ($n = 365$) changes the balance only slightly because convergence error scales as $O(r^2 / (2n))$.

### 2.2 Logarithmic Identities and Change-of-Base Derivation

Because $x \mapsto b^x$ ($b > 0, b \neq 1$) is strictly monotone from $\mathbb{R}$ onto $(0, \infty)$, its inverse $x = \log_b(y)$ is defined exclusively for $y > 0$ and obeys the defining identities $b^{\log_b u} = u$ ($u > 0$) and $\log_b(b^x) = x$ ($x \in \mathbb{R}$).

To prove the product, quotient, power, and change-of-base laws directly from exponent rules, let $u, v > 0$ and write $u = b^x$ ($x = \log_b u$) and $v = b^y$ ($y = \log_b v$):

1. **Product and quotient laws:** $uv = b^x b^y = b^{x+y} \implies \log_b(uv) = x + y = \log_b u + \log_b v$, and $u/v = b^{x-y} \implies \log_b(u/v) = \log_b u - \log_b v$.
2. **Power law:** $u^p = (b^x)^p = b^{px} \implies \log_b(u^p) = px = p\log_b u$ for any real exponent $p$.
3. **Change-of-base identity:** Let $w = \log_b u$, so $b^w = u$. Taking any other valid logarithm $\log_c$ ($c > 0, c \neq 1$) of both sides and applying the power law gives

$$\log_c(b^w) = \log_c u \implies w\log_c b = \log_c u \implies \log_b u = \frac{\log_c u}{\log_c b} = \frac{\ln u}{\ln b} = \frac{\log_{10} u}{\log_{10} b}.$$

Thus every logarithmic base differs from the natural logarithm $\ln u$ purely by a constant vertical scaling factor $1/\ln b$.

### 2.3 Logistic Carrying-Capacity Model and Inflection Symmetry

Unbounded exponential growth $P_0 e^{rt}$ cannot persist indefinitely in finite environments. The **logistic growth model** caps growth at a carrying capacity $K > 0$:

$$P(t) = \frac{K}{1 + A e^{-rt}} \qquad \left(K > 0,\; r > 0,\; A = \frac{K - P_0}{P_0} > 0\right).$$

Inspecting the denominator $1 + A e^{-rt}$ establishes every qualitative feature purely algebraically:

- As $t \to -\infty$, $A e^{-rt} \to +\infty$, so $P(t) \to 0^+$ (lower horizontal asymptote $y = 0$).
- As $t \to +\infty$, $A e^{-rt} \to 0^+$, so $P(t) \to K^-$ (upper carrying-capacity asymptote $y = K$).
- At $t = 0$, $P(0) = \frac{K}{1 + A} = P_0$, inverting cleanly to $A = \frac{K - P_0}{P_0}$.

To locate the **exact midpoint (inflection) time** $t_{\text{inf}}$ where $P(t)$ crosses half of carrying capacity ($P(t_{\text{inf}}) = K/2$), set the denominator equal to $2$:

$$1 + A e^{-r t_{\text{inf}}} = 2 \implies A e^{-r t_{\text{inf}}} = 1 \implies e^{r t_{\text{inf}}} = A \implies t_{\text{inf}} = \frac{\ln A}{r} = \frac{1}{r}\ln\!\left(\frac{K - P_0}{P_0}\right).$$

Evaluating $P(t_{\text{inf}} + \tau) + P(t_{\text{inf}} - \tau)$ for any time offset $\tau \in \mathbb{R}$ proves exact odd rotational symmetry around the inflection point $(t_{\text{inf}}, K/2)$:

$$P(t_{\text{inf}} + \tau) + P(t_{\text{inf}} - \tau) = \frac{K}{1 + e^{-r\tau}} + \frac{K}{1 + e^{r\tau}} = \frac{K}{1 + e^{-r\tau}} + \frac{K e^{-r\tau}}{e^{-r\tau} + 1} = K.$$

Because the curve transitions from upward-curving exponential takeoff ($t < t_{\text{inf}}$, where $P \approx P_0 e^{rt}$ when $P \ll K$) to downward-curving exponential saturation ($t > t_{\text{inf}}$, where $K - P \approx K A e^{-rt}$), its steepest growth occurs right at the symmetry center $(t_{\text{inf}}, K/2)$.

### 2.4 Semilog vs. Log-Log Linearization

Taking natural logarithms converts nonlinear growth laws into straight lines with immediately readable slopes:

- **Exponential model ($y = A e^{kx}$, $A > 0$):** $\ln y = \ln A + k x$. Plotting $\ln y$ vs. $x$ (**semilog plot**) produces a straight line of slope $k = \frac{\ln(y_2/y_1)}{x_2 - x_1}$ and intercept $\ln A$.
- **Power-law model ($y = C x^p$, $C > 0, x > 0$):** $\ln y = \ln C + p \ln x$. Plotting $\ln y$ vs. $\ln x$ (**log-log plot**) produces a straight line of slope $p = \frac{\ln(y_2/y_1)}{\ln(x_2/x_1)}$ and intercept $\ln C$.
- **Logistic logit linearization:** Solving $P = \frac{K}{1 + A e^{-rt}}$ for $A e^{-rt} = \frac{K - P}{P}$ yields $\ln\!\left(\frac{K - P}{P}\right) = \ln A - rt$, which is linear in $t$ with slope $-r$ once $K$ is known.

## 3. Quantitative Scaling and Regime Comparison

| Growth / Decay Family | Formula | Characteristic Time or Exponent | Semilog Plot ($\ln y$ vs. $x$) | Log-Log Plot ($\ln y$ vs. $\ln x$) | Long-Time Limit ($x \to +\infty$) |
| --- | --- | --- | --- | --- | --- |
| Linear | $y = mx + b$ ($m > 0$) | Constant additive increment $m$ | Concave downward ($\ln(mx+b)$) | Approaches slope $1$ for large $x$ | Diverges linearly ($O(x)$) |
| Power law | $y = C x^p$ ($p > 0$) | Dimensionless scaling exponent $p$ | Concave downward ($p\ln x + \ln C$) | **Straight line**, slope $p$ | Diverges algebraically ($O(x^p)$) |
| Discrete compounding | $A_0(1 + r/n)^{nt}$ | Periodic factor $(1 + r/n)^n < e^r$ | **Straight line**, slope $n\ln(1 + r/n)$ | Curves steeply upward | Diverges exponentially; bounded by $A_0 e^{rt}$ |
| Continuous exponential | $y_0 e^{kt}$ | $t_d = \frac{\ln 2}{k}$ or $t_{1/2} = \frac{\ln 2}{|k|}$ | **Straight line**, slope $k$ | Curves steeply upward ($k > 0$) | $\infty$ ($k > 0$) or $0$ ($k < 0$) |
| Logistic saturation | $\frac{K}{1 + A e^{-rt}}$ | Inflection $t_{\text{inf}} = \frac{\ln A}{r}$ at $K/2$ | Linear early ($P \ll K$), then flattens to $\ln K$ | S-shaped plateau to $\ln K$ | Saturates at horizontal asymptote $K$ |

## 4. Model Breakdown and Edge-Case / Numerical Pitfalls

1. **Extraneous roots from combining logarithms:** Rewriting $\log_b(f(x)) + \log_b(g(x)) = c$ as $\log_b(f(x)g(x)) = c$ expands the algebraic domain to include regions where $f(x) < 0$ and $g(x) < 0$ simultaneously (whose product $f(x)g(x)$ is positive!). Every algebraic candidate must be substituted back into all original inequalities $f(x) > 0$ and $g(x) > 0$.
2. **Additive background offsets distorting semilog slopes:** If a signal obeys $y(t) = y_{\text{bg}} + A e^{-kt}$ with $y_{\text{bg}} > 0$, plotting $\ln y$ versus $t$ bends upward toward the horizontal floor $\ln y_{\text{bg}}$ instead of forming a straight line of slope $-k$. One must subtract $y_{\text{bg}}$ before log-linearizing.
3. **Base-$10$ versus base-$e$ conversion factor error:** Confusing $\log_{10} y$ with $\ln y$ distorts extracted exponential rates by the factor $\ln(10) \approx 2.3026$ (so $\log_{10} 2 / k \approx 0.3010 / k$ instead of $\ln 2 / k \approx 0.6931 / k$).
4. **Floating-point overflow and underflow:** Computing $e^{kt}$ directly for $|kt| > 710$ overflows IEEE 754 double precision to $\infty$ or underflows to $0$. Evaluating ratios in log-space via $\ln(y_2 / y_1) = k(t_2 - t_1)$ avoids overflow completely.
5. **Narrow-window misidentification:** Over a small multiplicative span such as $x \in [1, 1.5]$, a power law $x^p$ and an exponential $e^{kx}$ look nearly identical on linear axes; distinguishing them reliably requires spanning multiple doubling periods or comparing residual curvature on semilog and log-log axes.

## 5. Worked Example: Half-Life, Extraneous Log Roots, Semilog Slope, and Logistic Inflection

Consider $C(t) = 180 e^{-0.040 t}$ ($t$ in hours), the logarithmic equation $\log_3(x - 2) + \log_3(x + 4) = 3$, and two points $(2, 50)$ and $(7, 200)$ lying on an exponential curve.

1. **Half-life:** $t_{1/2} = \frac{\ln 2}{0.040} \approx 17.3287\text{ h}$, independent of the initial amplitude $180$.
2. **Logarithmic equation with domain verification:** Combining logs gives $\log_3\bigl((x - 2)(x + 4)\bigr) = 3 \implies x^2 + 2x - 8 = 3^3 = 27 \implies x^2 + 2x - 35 = 0 \implies (x + 7)(x - 5) = 0$. Testing the original strict domain constraints $x - 2 > 0$ and $x + 4 > 0$ (jointly $x > 2$) rejects the extraneous root $x = -7$ and retains $x = 5$. Check: $\log_3(3) + \log_3(9) = 1 + 2 = 3$.
3. **Semilog growth rate:** $k = \frac{\ln(200/50)}{7 - 2} = \frac{\ln 4}{5} \approx 0.27726$ per unit of $x$.
4. **Logistic inflection check:** If a bounded population follows $P(t) = \frac{600}{1 + 11 e^{-0.20 t}}$, then $P(0) = 600/12 = 50$, $A = 11$, and the exact midpoint $P(t_{\text{inf}}) = 300$ occurs at $t_{\text{inf}} = \frac{\ln 11}{0.20} \approx 11.9895\text{ h}$.

## 6. Model Assumptions and Scope Boundaries

Unbounded exponential growth ignores carrying capacities and resource saturation, while algebraic logistic curves assume constant carrying capacity $K$ and constant intrinsic rate $r$; deriving logistic growth from differential equations $dP/dt = rP(1 - P/K)$ belongs to `calculus-1` and `differential-equations`. Semilog and log-log linearizations assume strictly positive noise-free synthetic values ($y > 0$) without background offsets; statistical regression of noisy log-transformed data belongs to `statistics`.
