# Exponential Growth/Decay, Continuous Compounding, Logarithmic Laws, and Log-Linearization

**Course:** Precalculus and Quantitative Foundations (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no university credit or placement claims.

## 1. Discrete vs. Continuous Exponential Scaling

An exponential function $f(t) = A_0 b^t$ ($A_0 > 0, b > 0, b \neq 1$) scales multiplicatively by factor $b$ over every unit step $\Delta t = 1$. In periodic compounding at nominal annual rate $r$ over $n$ periods per year, $A(t) = A_0\left(1 + \frac{r}{n}\right)^{nt}$. Letting $n \to \infty$ produces continuous exponential scaling $A(t) = A_0 e^{rt}$, where $e = \lim_{m \to \infty}(1 + 1/m)^m \approx 2.718281828$.

For continuous growth ($k > 0$) or decay ($k < 0$) written $y(t) = y_0 e^{kt}$, solving $y(t) = 2y_0$ yields doubling time $t_d = \frac{\ln 2}{k}$ ($k > 0$), while solving $y(t) = \frac{1}{2}y_0$ yields half-life $t_{1/2} = \frac{\ln 2}{|k|}$ ($k < 0$). Notice that neither $t_d$ nor $t_{1/2}$ depends on the initial amplitude $y_0$.

## 2. Logarithmic Identities and Domain Enforcement

Because $y = b^x$ ($b > 0, b \neq 1$) is strictly monotone, its inverse $x = \log_b(y)$ is defined exclusively for positive arguments $y > 0$. Three algebraic identities convert multiplicative relationships into additive ones for $u, v > 0$:
$$\log_b(uv) = \log_b u + \log_b v, \qquad \log_b\!\left(\frac{u}{v}\right) = \log_b u - \log_b v, \qquad \log_b(u^p) = p\log_b u.$$
Converting between arbitrary bases $b$ and natural or common logarithms uses the **change-of-base identity** $\log_b(u) = \frac{\ln u}{\ln b} = \frac{\log_{10} u}{\log_{10} b}$. When solving logarithmic equations such as $\log_b(f(x)) + \log_b(g(x)) = c$, combining terms into $\log_b(f(x)g(x)) = c$ can introduce extraneous algebraic roots that make $f(x) \le 0$ or $g(x) \le 0$ individually; every candidate root must satisfy all original domain inequalities simultaneously.

## 3. Semilog and Log-Log Linearization

Taking natural logarithms converts nonlinear scaling laws into straight lines:
- **Exponential model ($y = A e^{kx}$):** $\ln y = \ln A + kx$. Plotting $\ln y$ against $x$ yields slope $k = \frac{\ln(y_2/y_1)}{x_2 - x_1}$ and intercept $\ln A$.
- **Power-law model ($y = C x^p$, $x > 0$):** $\ln y = \ln C + p\ln x$. Plotting $\ln y$ against $\ln x$ yields slope $p = \frac{\ln(y_2/y_1)}{\ln(x_2/x_1)}$.

## 4. Worked Example: Half-Life, Extraneous Log Roots, and Semilog Slope

Consider $C(t) = 180 e^{-0.040 t}$ ($t$ in hours), the equation $\log_3(x - 2) + \log_3(x + 4) = 3$, and two points $(2, 50)$ and $(7, 200)$ on an exponential curve.

1. **Half-life:** $t_{1/2} = \frac{\ln 2}{0.040} = 17.3287\text{ h}$.
2. **Logarithmic equation:** Combining logs gives $\log_3((x - 2)(x + 4)) = 3 \implies x^2 + 2x - 8 = 27 \implies x^2 + 2x - 35 = 0 \implies (x + 7)(x - 5) = 0$. Checking original domains $x - 2 > 0$ and $x + 4 > 0$ rejects $x = -7$ and retains $x = 5$.
3. **Semilog growth rate:** $k = \frac{\ln(200/50)}{7 - 2} = \frac{\ln 4}{5} \approx 0.27726$ per unit of $x$.

## 5. Model Assumptions and Scope Boundaries

Unbounded exponential growth ignores carrying capacities and resource saturation; logistic differential models are studied in `calculus-1` and `differential-equations`. Semilog linearization assumes strictly positive measurements ($y > 0$) without additive background offsets.
