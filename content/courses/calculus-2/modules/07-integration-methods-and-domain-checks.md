# Integration methods and domain checks

## Learning objectives

1. Select substitution, integration by parts or partial fractions from an integrand's structure.
2. Evaluate definite integrals while carrying bounds and domain conditions.
3. Check an antiderivative by differentiation and diagnose missing factors or singularities.

## Structure before calculation

An integration method is a way to expose a derivative relationship. Before choosing one, inspect products, compositions, rational denominators and the interval. Substitution reverses the chain rule, integration by parts reverses the product rule, and partial fractions separates rational expressions into simpler terms after any necessary polynomial division:

$$
\begin{aligned}
\text{Substitution:}\quad & \int_a^b f\bigl(g(t)\bigr)\,g'(t)\,dt = \int_{g(a)}^{g(b)} f(u)\,du, \\
\text{Integration by parts:}\quad & \int_a^b u\,dv = \bigl[uv\bigr]_a^b - \int_a^b v\,du.
\end{aligned}
$$

Trigonometric identities can expose useful substitutions, but there is no guarantee that every elementary-looking integrand has an elementary antiderivative. Numerical integration remains a valid option whenever its assumptions and error bound are stated.

For a synthetic rate $f(t) = \frac{2t}{1 + t^2}$, the derivative of the denominator appears directly in the numerator. Set $u = 1 + t^2$, so $du = 2t\,dt$; as $t$ runs from $0$ to $2$, the transformed bounds are $u(0) = 1$ and $u(2) = 5$:

$$
\begin{aligned}
\int_0^2 \frac{2t}{1 + t^2}\,dt
&= \int_1^5 \frac{1}{u}\,du \\
&= \bigl[\ln u\bigr]_1^5 = \ln 5 - \ln 1 = \ln 5 \approx 1.609438.
\end{aligned}
$$

The logarithm is dimensionless when the original denominator is dimensionless. If $t$ carries physical time units, a characteristic time scale must first normalize it so that $1 + (t/\tau)^2$ is dimensionally consistent. Here $t$ is explicitly a dimensionless coordinate, so adding $1$ and $t^2$ is meaningful.

Substitution can also simplify a trigonometric product. For $\int_0^{\pi/2} \sin^3\theta \cos\theta\,d\theta$, choose $u = \sin\theta$, giving $du = \cos\theta\,d\theta$ and bounds $u(0) = 0$, $u(\pi/2) = 1$:

$$
\int_0^{\pi/2} \sin^3\theta \cos\theta\,d\theta
= \int_0^1 u^3\,du
= \left[\frac{u^4}{4}\right]_0^1 = \frac{1}{4}.
$$

The radians convention underpins $\frac{d}{d\theta}\sin\theta = \cos\theta$. This substitution works because $\cos\theta\,d\theta$ supplies $du$; it does not treat $\sin^3\theta$ as an isolated factor without its accompanying cosine.

## Products and integration by parts

From the product differential $d(uv) = u\,dv + v\,du$, rearranging gives $\int u\,dv = uv - \int v\,du$. The minus sign is essential. For $\int_0^1 x e^x\,dx$, choose $u = x$ and $dv = e^x\,dx$, so $du = dx$ and $v = e^x$:

$$
\begin{aligned}
\int_0^1 x e^x\,dx
&= \bigl[x e^x\bigr]_0^1 - \int_0^1 e^x\,dx \\
&= e - \bigl[e^x\bigr]_0^1 = e - (e - 1) = 1.
\end{aligned}
$$

Differentiating the primitive $(x - 1)e^x$ verifies both the product term and the subtraction sign:

$$
\frac{d}{dx}\Bigl[(x - 1)e^x\Bigr] = 1\cdot e^x + (x - 1)e^x = x e^x.
$$

For $\int_1^e \ln x\,dx$, take $u = \ln x$ and $dv = dx$, so $du = \frac{dx}{x}$ and $v = x$:

$$
\begin{aligned}
\int_1^e \ln x\,dx
&= \bigl[x\ln x\bigr]_1^e - \int_1^e x\cdot\frac{1}{x}\,dx \\
&= \bigl[x\ln x - x\bigr]_1^e = (e\cdot 1 - e) - (1\cdot 0 - 1) = 1.
\end{aligned}
$$

Real logarithms require $x > 0$ on $[1, e]$. A formula containing $\ln|x|$ can apply on separate negative and positive intervals, but it cannot authorize integrating through a singularity at $x = 0$ without an improper-integral limit analysis.

A poor choice of parts can make the remaining integral harder. That is a reason to reconsider the choice of $u$ and $dv$, not evidence that the original integral has no value. Repeated integration by parts terminates for a polynomial multiplied by an exponential because each polynomial derivative lowers its degree. For other products, such as $e^x \sin x$, applying parts twice generates an algebraic equation containing the original integral, which is then solved linearly.

## Rational functions

Consider $\int_0^1 \frac{1}{(x+1)(x+2)}\,dx$. Both denominator factors remain strictly positive throughout $[0, 1]$, avoiding the poles at $x = -1$ and $x = -2$. Seek constants $A$ and $B$ such that

$$
\frac{1}{(x+1)(x+2)} = \frac{A}{x+1} + \frac{B}{x+2}
\implies 1 = A(x+2) + B(x+1).
$$

Evaluating at $x = -1$ gives $A = 1$, and evaluating at $x = -2$ gives $B = -1$. Integrating term by term over $[0, 1]$ yields

$$
\begin{aligned}
\int_0^1 \frac{dx}{(x+1)(x+2)}
&= \int_0^1 \left(\frac{1}{x+1} - \frac{1}{x+2}\right)dx \\
&= \bigl[\ln(x+1) - \ln(x+2)\bigr]_0^1
= \left[\ln\frac{x+1}{x+2}\right]_0^1 \\
&= \ln\frac{2}{3} - \ln\frac{1}{2} = \ln\!\left(\frac{4}{3}\right) \approx 0.287682.
\end{aligned}
$$

Both numerator and denominator inside the final ratio $\frac{4}{3}$ are positive.

Repeated linear factors require a separate term for every power up to the multiplicity, and an irreducible quadratic factor requires a linear numerator:

$$
\frac{P(x)}{(x+1)^2(x^2 + bx + c)}
= \frac{A}{x+1} + \frac{B}{(x+1)^2} + \frac{Cx + D}{x^2 + bx + c}
\qquad (\deg P < 4,\; b^2 - 4c < 0).
$$

A denominator $(x+1)^2$ does not permit only $\frac{A}{x+1}$; it generally needs the additional $\frac{B}{(x+1)^2}$ term. If the numerator degree is at least the denominator degree ($\deg P \ge \deg Q$), perform polynomial long division first to separate a polynomial quotient from a strictly proper remainder. These rules come from algebraic decomposition, not a memorized guess that all denominators produce logarithms.

The standard integral of $(1 + x^2)^{-1}$ yields an inverse tangent rather than a logarithm:

$$
\int_0^1 \frac{dx}{1 + x^2} = \bigl[\arctan x\bigr]_0^1 = \arctan(1) - \arctan(0) = \frac{\pi}{4}.
$$

Its derivative check $\frac{d}{dx}\arctan x = \frac{1}{1+x^2}$ is especially useful because attempting $u = 1 + x^2$ would require an $x\,dx$ factor in the numerator that is absent. Recognizing that mismatch prevents a spurious logarithm answer.

## Worked example

Compare the three structures $\frac{2t}{1+t^2}$, $x e^x$ and $\frac{1}{(x+1)(x+2)}$ side by side:

$$
\begin{aligned}
\text{Chain-rule quotient:}\quad & \int_0^2 \frac{2t}{1 + t^2}\,dt = \ln 5 \approx 1.609438, \\
\text{Polynomial}\times\text{exponential:}\quad & \int_0^1 x e^x\,dx = 1, \\
\text{Factorable rational:}\quad & \int_0^1 \frac{dx}{(x+1)(x+2)} = \ln\!\left(\frac{4}{3}\right) \approx 0.287682.
\end{aligned}
$$

The first matches a derivative divided by its inner function; the second pairs a polynomial whose derivative simplifies with an easily integrated exponential; the third splits into reciprocal linear poles lying outside $[0, 1]$. Different numerical results are expected because these are three distinct integrands. For each, differentiate the proposed primitive, verify that every denominator stays nonzero on the interval, and only then evaluate the endpoints. A calculator value alone would not reveal a missing chain factor or an interval crossing a pole.

## Common mistakes and checks

Do not change the integration variable while retaining incompatible endpoint values: either transform both bounds to the new variable or substitute back to the original variable before evaluating. Do not multiply separate integrals to integrate a product ($\int f g\,dx \ne \int f\,dx \cdot \int g\,dx$). Do not cancel a common denominator factor and forget that the original rational expression remains undefined at its zero. A removable discontinuity can have a continuous extension, but that extension must be stated explicitly when interpreting the original function.

For a dimensional rate, the definite integral carries rate times time units. A negative definite integral represents signed change even when geometric area would be nonnegative. Checking scale and sign is part of method selection: a strictly positive integrand on a positive-width interval $[a, b]$ ($a < b$) cannot have a negative integral. A numerical quadrature check provides an independent arithmetic route, though agreement between two calculations never establishes the validity of a physical model.

## Limits of this lesson

All rate and coordinate examples are synthetic mathematical constructions. The lesson does not present a universal algorithm for elementary antiderivatives, a complete catalog of trigonometric substitutions or a symbolic grader for logarithmic and exponential expressions. Practice checks selected numbers and method choices. It does not automatically assess a written derivation or certify integration mastery. Original explanation and examples were developed with substantial AI assistance, using existing calculus scope references without reproducing third-party text. The course remains partial, unreviewed and formative-only.
