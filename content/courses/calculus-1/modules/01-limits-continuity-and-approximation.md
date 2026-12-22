# Limits, continuity, and approximation

A limit describes nearby function values. It does not, by itself, describe the value assigned at the point. Continuity connects those two claims, and a local linear approximation uses nearby behavior to estimate a value. These ideas are useful for checking models, but a few measured points cannot prove that a real process follows a smooth curve.

## Approaching a point

We write $\lim_{x \to a} f(x) = L$ to assert that $f(x)$ can be forced arbitrarily close to $L$ whenever $x$ stays sufficiently close to $a$ without equaling $a$:

$$
\forall \varepsilon > 0,\quad \exists \delta > 0 \quad \text{such that} \quad 0 < |x - a| < \delta \implies |f(x) - L| < \varepsilon.
$$

Consider the rational quotient

$$
q(x) = \frac{x^2 - 1}{x - 1}, \qquad x \ne 1.
$$

Factoring the numerator cancels the common factor on the punctured domain $x \ne 1$:

$$
q(x) = \frac{(x - 1)(x + 1)}{x - 1} = x + 1 \qquad (x \ne 1).
$$

Values at $x = 0.9, 0.99, 1.01, 1.1$ are respectively $1.9, 1.99, 2.01$, and $2.1$. From either side they approach $2$, so

$$
\lim_{x \to 1} q(x) = \lim_{x \to 1} (x + 1) = 2,
$$

even though $q(1)$ is not defined by the original quotient. If a new function extends $q$ by assigning $q(1) = 2$, it is continuous at $x = 1$. If instead it assigns $q(1) = 4$, the nearby values and limit remain $2$, but the function is discontinuous at $1$ because $\lim_{x \to 1} q(x) = 2 \ne 4 = q(1)$.

This is why a limit is a statement about a punctured neighborhood: inputs approach $1$ while staying different from $1$ ($0 < |x - 1| < \delta$). A graph may draw a hollow point at the missing value, but the algebra makes the domain restriction explicit. Canceling the factor $x - 1$ is valid only for $x \ne 1$; it does not retroactively define the original quotient at the excluded input.

## Limits from both sides

For a two-sided limit at an interior point $a$ to exist, both one-sided limits must exist and match:

$$
\lim_{x \to a} f(x) = L \iff \lim_{x \to a^-} f(x) = L \quad \text{and} \quad \lim_{x \to a^+} f(x) = L.
$$

Suppose a threshold response is modeled by

$$
r(t) = \begin{cases}
3, & t < 2, \\
6, & t > 2.
\end{cases}
$$

Its left limit at 2 is 3 and its right limit is 6:

$$
\lim_{t \to 2^-} r(t) = 3 \ne 6 = \lim_{t \to 2^+} r(t).
$$

No choice for $r(2)$ can make the two-sided limit exist, because assigning a value at one point does not change the behavior on either punctured side.

Continuity at an interior point $a$ requires three simultaneous conditions:

$$
\text{(1) } f(a) \text{ is defined,} \qquad
\text{(2) } \lim_{x \to a} f(x) \text{ exists,} \qquad
\text{(3) } \lim_{x \to a} f(x) = f(a).
$$

At an endpoint of a closed domain $[a, b]$, only the available one-sided limit is required ($\lim_{x \to a^+} f(x) = f(a)$ or $\lim_{x \to b^-} f(x) = f(b)$). A table or graph can help reveal a jump or a missing point; it cannot settle every continuity question when the function between observations is unknown.

## A local line and its range

A derivative gives the slope of a tangent line, which can estimate the function near a reference input. Let $f(u) = \sqrt{100 + u}$ for $u \ge -100$. At $u = 0$, the value is $f(0) = \sqrt{100} = 10$, and rationalizing the difference quotient yields the slope:

$$
f'(0) = \lim_{h \to 0} \frac{\sqrt{100 + h} - 10}{h}
= \lim_{h \to 0} \frac{(100 + h) - 100}{h\left(\sqrt{100 + h} + 10\right)}
= \lim_{h \to 0} \frac{1}{\sqrt{100 + h} + 10}
= \frac{1}{20} = 0.05.
$$

The first-order tangent (linear) approximation centered at $u = 0$ is therefore

$$
L(u) = f(0) + f'(0)u = 10 + 0.05u.
$$

At $u = 4$, the line gives $L(4) = 10.2$ while the exact value is $\sqrt{104} \approx 10.198039$; the absolute error is $|f(4) - L(4)| \approx 0.001961$. At $u = 20$, it gives $L(20) = 11$ while $\sqrt{120} \approx 10.954451$, an absolute error of about $0.045549$. The approximation remains useful here, but the error grows quadratically as we move away from the reference input.

We can make that range claim more precise using Taylor's theorem with Lagrange remainder. Differentiating $f'(u) = \tfrac{1}{2}(100 + u)^{-1/2}$ once more gives the second derivative

$$
f''(u) = -\frac{1}{4(100 + u)^{3/2}}.
$$

Because $100 + u \ge 75$ throughout the symmetric interval $|u|\le25$, the curvature magnitude attains its maximum at the left endpoint $u = -25$:

$$
M_2 = \max_{|u|\le25} |f''(u)| = \frac{1}{4(75)^{3/2}} \approx 3.8490 \times 10^{-4} \le 3.850\times10^{-4}.
$$

Rounding the upper bound conservatively upward to $3.850\times10^{-4}$ preserves rigor. Taylor's remainder bound on $|u|\le25$ therefore gives

$$
|f(u) - L(u)| = \frac{|f''(\xi)|}{2}\,u^2 \le \frac{1}{2}\left(3.850\times10^{-4}\right)u^2
$$

for some intermediate point $\xi$ between $0$ and $u$. At $u = 20$, this rounded-up bound evaluates to

$$
\frac{1}{2}\left(3.850\times10^{-4}\right)(20)^2 = 0.07700,
$$

which is larger than the actual error $0.045549$, as a valid upper bound must be. The bound applies only on the stated interval. At $u = 50$, the tangent estimate is $L(50) = 12.5$ and the exact value is $\sqrt{150} \approx 12.247449$ (an error of about $0.252551$), but the $|u|\le25$ guarantee says nothing about that input. An approximation should always travel with its reference point, error estimate, and declared range.

## Separate mathematical and measurement claims

For the exact function above, factoring and the remainder theorem justify the calculations. For experimental observations, a smooth-looking curve does not establish continuity or a derivative. The sampling interval, instrument resolution, noise, and model assumptions matter. A local line can summarize a chosen mathematical model without proving that the underlying biological, chemical, or mechanical process follows that model outside the observed range.

When evaluating a limit or using a local approximation, state the domain first, compare the left and right behavior, distinguish the limit from the assigned point value, and identify how far the approximation is justified. These checks make a calculation easier to interpret and harder to overstate.
