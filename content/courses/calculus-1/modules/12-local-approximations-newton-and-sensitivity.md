# Local approximations, Newton steps and sensitivity

A derivative describes local behavior. It can turn a nonlinear function into a useful nearby line, convert a small input error into an approximate output error or generate an iterative root-finding step. Each use needs a point, a scale and a statement about how far the local approximation is being extended. This lesson derives linearization and a curvature bound, works through Newton iteration and compares absolute with relative sensitivity. All numerical models are synthetic. A local calculation is not a global guarantee or evidence about a real sensor's calibration.

## Learning objectives

1. Construct a local linear approximation and bound its error using curvature.
2. Calculate Newton steps and identify conditions that can make iteration fail.
3. Interpret dimensionless relative sensitivity and distinguish approximation from certainty.

## A tangent line with a stated center

Near a chosen reference point $x = a$, replacing a differentiable curve $f$ by its tangent line defines the first-order linearization $L_a$:

$$
L_a(a + h) = f(a) + f'(a)\,h, \qquad f(a + h) \approx f(a) + f'(a)\,h.
$$

The increment $h = x - a$ is always measured from the stated center $a$, not from zero unless $a = 0$. For $f(x) = \sqrt{x}$ centered at $a = 9$, we have $f(9) = 3$ and $f'(9) = \frac{1}{2\sqrt{9}} = \frac{1}{6}$, so

$$
L_9(9 + h) = 3 + \frac{h}{6}.
$$

At $x = 9.3$ ($h = 0.3$), this gives $L_9(9.3) = 3 + \frac{0.3}{6} = 3.05$, while the exact value is $\sqrt{9.3} \approx 3.049590$, so the tangent overestimates by about $0.000410$. Because $f''(x) = -\frac{1}{4x^{3/2}} < 0$, the square-root graph is strictly concave down and every tangent line lies above the curve on $(0, \infty)$.

For $f(x) = \ln x$ centered at $a = 1$, we have $f(1) = 0$ and $f'(1) = 1$, yielding

$$
\ln(1 + h) \approx h.
$$

At $h = 0.1$, this gives $0.1$ compared with $\ln 1.1 \approx 0.095310$ (an error of $0.004690$). Both the sign and magnitude of the error depend on curvature and distance $|h|$ from the center. Saying "use the derivative" without specifying the center $a$ and displacement $h$ leaves the approximation undefined.

## Curvature gives an error bound

Assume $f''$ is continuous on the closed interval $I$ joining $a$ and $a + h$, and satisfies the uniform curvature bound $|f''(t)| \le M$ for every $t \in I$. By the Fundamental Theorem of Calculus, we express the linearization remainder $R_1(h) = f(a + h) - f(a) - f'(a)\,h$ as an integral of the slope change:

$$
R_1(h) = \int_0^h \bigl[f'(a + s) - f'(a)\bigr]\,ds
= \int_0^h \left(\int_0^s f''(a + u)\,du\right)ds.
$$

Because $|f'(a + s) - f'(a)| \le M|s|$ for every $s$ between $0$ and $h$, taking absolute values gives the first-order Taylor remainder bound:

$$
\bigl|f(a + h) - f(a) - f'(a)\,h\bigr| \le \int_0^{|h|} M s\,ds = \frac{M h^2}{2}.
$$

Crucially, $M$ must bound $|f''|$ across the entire connecting interval between $a$ and $a + h$, not merely at the center $a$.

- For $f(x) = \ln x$ on $[1, 1.1]$, $|f''(x)| = \frac{1}{x^2} \le 1$, so the error bound is $\frac{1 \cdot (0.1)^2}{2} = 0.005$, which safely bounds the actual error $0.004690$.
- For $f(x) = \sqrt{x}$ on $[9, 9.3]$, $|f''(x)| = \frac{1}{4x^{3/2}}$ decreases with $x$, attaining its maximum at $x = 9$: $M = \frac{1}{4 \cdot 9^{3/2}} = \frac{1}{108}$. Thus

$$
\bigl|\sqrt{9.3} - 3.05\bigr| \le \frac{1}{2}\left(\frac{1}{108}\right)(0.3)^2 = \frac{0.09}{216} \approx 0.000417,
$$

consistent with the observed error $0.000410$.

Crossing a domain boundary invalidates the argument completely. Although the tangent line $L_1(x) = x - 1$ to $\ln x$ at $a = 1$ evaluates algebraically at $x = -1$ to $-2$, $\ln(-1)$ does not exist as a real number. A tangent line is defined on all of $\mathbb{R}$, so never confuse its domain with the domain of $f$.

## Newton iteration comes from a tangent

To solve $f(x) = 0$ iteratively from a current estimate $x_n$, replace $f$ near $x_n$ by its tangent line $L_{x_n}(x) = f(x_n) + f'(x_n)(x - x_n)$ and solve $L_{x_n}(x_{n+1}) = 0$:

$$
f(x_n) + f'(x_n)(x_{n+1} - x_n) = 0
\implies x_{n+1} = x_n - \frac{f(x_n)}{f'(x_n)}, \qquad f'(x_n) \ne 0.
$$

For $f(x) = x^2 - 2$ ($f'(x) = 2x$) starting from $x_0 = 1.5$, the first two iterates are

$$
x_1 = 1.5 - \frac{1.5^2 - 2}{2(1.5)} = 1.5 - \frac{0.25}{3} = \frac{17}{12} \approx 1.416667,
$$

$$
x_2 = \frac{17}{12} - \frac{(17/12)^2 - 2}{2(17/12)} = \frac{577}{408} \approx 1.414216,
$$

already matching $\sqrt{2} \approx 1.414214$ to five decimal places. Near a simple root $x^*$ ($f(x^*) = 0$, $f'(x^*) \ne 0$) of a $C^2$ function, subtracting $x^*$ and expanding $f(x_n)$ about $x^*$ gives the local quadratic convergence relation for $e_n = x_n - x^*$:

$$
e_{n+1} = e_n - \frac{f'(x^*)e_n + \frac{1}{2}f''(\xi_n)e_n^2}{f'(x_n)} \approx \frac{f''(x^*)}{2f'(x^*)}\,e_n^2.
$$

This quadratic convergence is strictly local and never guarantees global success from every starting guess. If $f'(x_n) = 0$ (as at $x_0 = 0$ for $x^2 - 2$), the step divides by zero; a tiny $|f'(x_n)|$ can launch $x_{n+1}$ outside the domain; poorly chosen starting points can cycle or diverge. Moreover, a small residual $|f(x_n)|$ and a small step $|x_{n+1} - x_n|$ measure different quantities, and neither by itself certifies the true error $|x_n - x^*|$ without a derivative lower bound. When a sign-change bracket $[a, b]$ with $f(a)f(b) < 0$ is available for a continuous function, a bracketed fallback (such as bisection) protects against wild Newton jumps.

## Absolute versus relative sensitivity

Consider the synthetic saturating response $R(c) = \frac{100c}{2 + c}$. Its absolute sensitivity is the derivative $R'(c) = \frac{200}{(2 + c)^2}$, carrying signal units per concentration unit. For positive $c$ and $R(c)$, normalizing both changes by their reference levels defines the dimensionless relative sensitivity (elasticity):

$$
E(c) = \frac{c}{R(c)}\,\frac{dR}{dc} = \frac{d(\ln R)}{d(\ln c)}
= \frac{c}{100c/(2 + c)}\cdot\frac{200}{(2 + c)^2}
= \frac{2}{2 + c}.
$$

For small fractional input changes $\frac{\delta c}{c}$, linearization predicts the fractional output change

$$
\frac{\delta R}{R} \approx E(c)\,\frac{\delta c}{c}.
$$

At $c = 2$, $R(2) = 50$ and $E(2) = \frac{2}{4} = 0.5$, so a $2\%$ input increase ($\frac{\delta c}{c} = 0.02$) locally predicts a $1\%$ signal increase ($\frac{\delta R}{R} \approx 0.01$). Testing the finite perturbation directly with $c = 2.04$ gives

$$
R(2.04) = \frac{100(2.04)}{4.04} \approx 50.495050,
\qquad
\frac{R(2.04) - R(2)}{R(2)} = \frac{0.495050}{50} \approx 0.009901.
$$

The exact relative change $0.009901$ lies slightly below the linear prediction $0.01$ because $R$ is concave down, and approaches $0.01$ as the perturbation shrinks. Relative sensitivity becomes undefined whenever the reference output $R(c) = 0$; report absolute sensitivity on an appropriate scale there instead of dividing by zero.

## Worked example

Take $f(x) = x^2$ centered at $a = 3$, where $f(3) = 9$, $f'(3) = 6$, and $f''(x) \equiv 2$. Linearization gives $L_3(3 + h) = 9 + 6h$, while exact binomial expansion gives

$$
f(3 + h) = (3 + h)^2 = 9 + 6h + h^2 \implies R_1(h) = f(3 + h) - L_3(3 + h) = h^2.
$$

Because $f''(x) = 2$ everywhere, the curvature bound $M = 2$ gives $\frac{M h^2}{2} = \frac{2 h^2}{2} = h^2$, matching the exact remainder identically. At $h = -0.2$ ($x = 2.8$), the tangent estimate is $L_3(2.8) = 9 + 6(-0.2) = 7.8$ and the exact value is $2.8^2 = 7.84$ (error $0.04 = (-0.2)^2$). Because $f''(x) = 2 > 0$, the curve is convex and the tangent underestimates on both sides of $a = 3$.

## Common mistakes

- Measuring the increment $h$ from $0$ rather than from the stated expansion center $a$.
- Bounding $|f''|$ only at the center $a$ instead of over the entire interval between $a$ and $a + h$.
- Evaluating a local tangent line outside the original function's domain of definition.
- Treating Newton's local quadratic convergence rate as a global guarantee from arbitrary initial guesses.
- Confusing a dimensionless relative sensitivity $E = \frac{c}{R}R'$ with a dimensional absolute slope $R'$.

## Limits of this lesson

These calculations apply to exact smooth synthetic functions on stated intervals. They do not account for parameter uncertainty, measurement noise, or omitted variables. A sensitivity estimate is valid only locally, and every iterative root-finder requires a justified stopping criterion and domain check. None of these examples supplies a real device specification or experimental recommendation.
