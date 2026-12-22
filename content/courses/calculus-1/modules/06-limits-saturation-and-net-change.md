# Limits of saturating responses and the fundamental theorem as net change

Two ideas from the first calculus course do steady work in biology and quantitative modeling. Limits describe what a model does at its extremes: what a saturating response approaches at high input and how it behaves near zero, which is where linear approximations come from. The fundamental theorem of calculus says that integrating a rate gives net change, which is how a measured flow rate becomes a volume, or a measured growth rate becomes a population change. This lesson applies both to synthetic models and pays attention to what a limit claim needs in order to be justified.

## Learning objectives

By the end of this lesson, you should be able to:

1. Evaluate limits of a saturating function at large and small input, and justify continuity and limit claims algebraically.
2. Use the limit of a difference quotient to find the initial slope of a response and judge the accuracy of the linear approximation near zero.
3. Interpret a definite integral of a rate as net change, distinguish net change from total change, and evaluate both from a rate function.

## Limits at infinity: saturation

The Michaelis–Menten hyperbola models many saturating responses—enzyme reaction rates, receptor occupancy, and transporter flux:

$$
v(S) = \frac{V_{\max} S}{K_m + S}, \qquad S \ge 0,\; V_{\max} > 0,\; K_m > 0.
$$

Evaluating directly at $S \to \infty$ produces the indeterminate form $\infty / \infty$. To compute the limit rigorously, divide numerator and denominator by the dominant term $S > 0$ and apply the quotient limit law:

$$
\lim_{S \to \infty} v(S)
= \lim_{S \to \infty} \frac{V_{\max}}{K_m / S + 1}
= \frac{V_{\max}}{0 + 1}
= V_{\max}.
$$

The horizontal asymptote is $v = V_{\max}$, yet the function remains strictly below $V_{\max}$ for every finite $S \ge 0$ because

$$
V_{\max} - v(S) = V_{\max} - \frac{V_{\max} S}{K_m + S} = \frac{V_{\max} K_m}{K_m + S} > 0.
$$

With synthetic parameters $V_{\max} = 100$ and $K_m = 5$, evaluating at $S = 1000$ gives $v(1000) = \frac{100000}{1005} \approx 99.50$, still below $100$. A claim that "the response has saturated" therefore requires an explicit relative tolerance $\eta \in (0, 1)$. Requiring $v(S) \ge (1 - \eta)V_{\max}$ yields

$$
\frac{S}{K_m + S} \ge 1 - \eta \iff S \ge \frac{1 - \eta}{\eta}\,K_m.
$$

In particular, staying within $1\%$ of $V_{\max}$ ($\eta = 0.01$) requires $S \ge 99\,K_m$.

## Limits at zero and the initial slope

At $S = 0$, we have $v(0) = 0$. Because the numerator $V_{\max}S$ and the denominator $K_m + S$ are continuous polynomials and the denominator satisfies $K_m + 0 = K_m > 0$, the quotient rule for limits proves that $v$ is continuous at $S = 0$:

$$
\lim_{S \to 0^+} v(S) = \frac{V_{\max} \cdot 0}{K_m + 0} = 0 = v(0).
$$

The initial slope is obtained from first principles by taking the limit of the difference quotient as $h \to 0^+$:

$$
v'(0) = \lim_{h \to 0^+} \frac{v(h) - v(0)}{h}
= \lim_{h \to 0^+} \frac{1}{h}\cdot\frac{V_{\max} h}{K_m + h}
= \lim_{h \to 0^+} \frac{V_{\max}}{K_m + h}
= \frac{V_{\max}}{K_m}.
$$

For our synthetic parameters $V_{\max} = 100$ and $K_m = 5$, this initial slope is $v'(0) = 100 / 5 = 20$. The tangent-line approximation near $S = 0$ is therefore

$$
L(S) = v(0) + v'(0)S = \frac{V_{\max}}{K_m}\,S.
$$

How small must $S$ be for this linear regime to stay accurate? For any $S > 0$, we can compute the relative overestimation error of $L(S)$ compared to the exact hyperbola $v(S)$ in closed form:

$$
\frac{L(S) - v(S)}{v(S)}
= \frac{(V_{\max}/K_m)S}{V_{\max}S/(K_m + S)} - 1
= \frac{K_m + S}{K_m} - 1
= \frac{S}{K_m}.
$$

Because $v''(S) = -\frac{2V_{\max} K_m}{(K_m + S)^3} < 0$, the curve is concave down, so the linear approximation always overestimates $v(S)$ by the exact fraction $S / K_m$. At $S = 0.5$ (one tenth of $K_m = 5$), the linear approximation gives $L(0.5) = 10.0$ while the true value is $v(0.5) = \frac{50}{5.5} \approx 9.09$, an overestimate of exactly $0.5 / 5 = 10\%$. This exact error identity yields a crisp design rule: keep $S$ below a few percent of $K_m$ to keep the linear-regime error to a few percent.

## Continuity claims need checking

A function can fail to have a limit, or have a two-sided limit that differs from its assigned value at the point. Consider a synthetic switch-like threshold rate

$$
r_{\text{thresh}}(S) = \begin{cases}
0, & S < S_0, \\
k, & S \ge S_0,
\end{cases}
\qquad k \ne 0.
$$

Its one-sided limits at the threshold $S_0$ disagree:

$$
\lim_{S \to S_0^-} r_{\text{thresh}}(S) = 0 \ne k = \lim_{S \to S_0^+} r_{\text{thresh}}(S).
$$

Because the left- and right-hand limits do not match, $r_{\text{thresh}}$ has a jump discontinuity at $S_0$; numerical root-finders and optimizers that assume smoothness can behave poorly across such junctions. Calling a piecewise model continuous is a mathematical claim that requires two explicit verifications: every branch must be continuous on its subinterval, and the one-sided limits must agree with the assigned function value at every junction.

## The fundamental theorem as net change

If $F$ is any antiderivative of a continuous rate $r(t)$ on $[a, b]$ (so $F'(t) = r(t)$), then Part II of the Fundamental Theorem of Calculus expresses the net change in the accumulated quantity over $[a, b]$ as

$$
\int_a^b r(t)\,dt = F(b) - F(a).
$$

Consider a synthetic net flow rate into a reservoir, $r(t) = 6 - 2t\,\mathrm{mL/min}$ for $0 \le t \le 5\,\mathrm{min}$ (positive values denote filling; negative values denote draining). An antiderivative is $F(t) = 6t - t^2\,\mathrm{mL}$, so the net volume change is

$$
\Delta V_{\text{net}} = \int_0^5 (6 - 2t)\,dt = F(5) - F(0) = \bigl(6(5) - 5^2\bigr) - 0 = 30 - 25 = 5\,\mathrm{mL}.
$$

However, the rate changes sign at $r(t) = 0 \implies t = 3\,\mathrm{min}$: the reservoir fills during $[0, 3]$ and drains during $[3, 5]$. Splitting the integral at $t = 3$ separates the two phases:

$$
\begin{aligned}
\Delta V_{\text{fill}} &= \int_0^3 (6 - 2t)\,dt = F(3) - F(0) = 9 - 0 = 9\,\mathrm{mL}, \\
\Delta V_{\text{drain}} &= \int_3^5 (6 - 2t)\,dt = F(5) - F(3) = 5 - 9 = -4\,\mathrm{mL}.
\end{aligned}
$$

The **net change** is $9 + (-4) = 5\,\mathrm{mL}$, whereas the **total volume moved** through the pump integrates the speed $|r(t)|$:

$$
V_{\text{total}} = \int_0^5 |6 - 2t|\,dt
= \int_0^3 (6 - 2t)\,dt + \int_3^5 (2t - 6)\,dt
= 9 + 4 = 13\,\mathrm{mL}.
$$

The two integrals answer different physical questions: how much net volume remains added to the reservoir at $t = 5\,\mathrm{min}$, versus how much total fluid passed through the pump in either direction.

## Common mistakes

- Claiming a saturating function "reaches" its horizontal asymptote $V_{\max}$ at a finite input $S$.
- Using the initial linear approximation $v(S) \approx (V_{\max}/K_m)S$ when $S$ is comparable to or larger than $K_m$.
- Integrating a sign-changing rate $\int_a^b r(t)\,dt$ and reporting the signed net change as the total amount moved $\int_a^b |r(t)|\,dt$.
- Asserting continuity of a piecewise model without checking that the left- and right-hand limits agree at every junction.

## Worked example

**Problem.** A synthetic receptor occupancy model is $f(L) = \frac{L}{K_d + L}$ for ligand concentration $L \ge 0$ and dissociation constant $K_d > 0$. What ligand concentration gives $90\%$ occupancy, and what is the initial slope $f'(0)$?

**Step 1: $90\%$ occupancy.** Set $f(L) = 0.9$ and solve algebraically for $L$:

$$
\frac{L}{K_d + L} = 0.9 \implies L = 0.9 K_d + 0.9 L \implies 0.1 L = 0.9 K_d \implies L = 9 K_d.
$$

Occupancy rises slowly as it approaches saturation: moving from $50\%$ occupancy at $L = K_d$ to $90\%$ occupancy requires a ninefold increase in concentration to $L = 9 K_d$.

**Step 2: initial slope.** Evaluate the difference quotient at $L = 0$ (where $f(0) = 0$):

$$
f'(0) = \lim_{h \to 0^+} \frac{f(h) - f(0)}{h}
= \lim_{h \to 0^+} \frac{1}{K_d + h}
= \frac{1}{K_d}.
$$

**Step 3: interpretation.** By the exact relative-error identity $\frac{L/K_d - f(L)}{f(L)} = \frac{L}{K_d}$, below about $L = 0.05 K_d$ the occupancy lies within $5\%$ of the linear approximation $L / K_d$. A dose–response curve measured only at very low concentrations therefore looks nearly linear and cannot reveal the high-$L$ saturation that the limit analysis predicts.

## Limits of this lesson

All parameters and curves are synthetic. The hyperbola and linear flow rate are smooth idealizations; measured responses carry experimental noise, background offsets and potential multi-site effects that may not follow a single Michaelis–Menten curve.
