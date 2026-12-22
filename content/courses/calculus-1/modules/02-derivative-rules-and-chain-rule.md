# Derivative rules and chain rule

A derivative can be read as a local slope with respect to a named input. Rules for sums, products, quotients and nested functions make the limit calculation practical, but they do not remove the need to track what each variable means. This lesson develops those rules from the difference-quotient definition and follows units through a model whose output depends on a changing concentration. Implicit differentiation and longer related-rate chains are developed later.

## Rules organize the limit calculation

For differentiable functions $f$ and $g$ and a real constant $c$, linearity of limits makes differentiation linear:

$$
(f + g)'(x) = f'(x) + g'(x), \qquad (cf)'(x) = c\,f'(x).
$$

The product rule does not equal the product of the individual derivatives. Inserting and subtracting the mixed term $f(x + h)g(x)$ inside the difference quotient separates the change in $f$ from the change in $g$:

$$
\begin{aligned}
(fg)'(x) &= \lim_{h \to 0} \frac{f(x + h)g(x + h) - f(x)g(x)}{h} \\
&= \lim_{h \to 0} \left[\frac{f(x + h) - f(x)}{h}\,g(x + h) + f(x)\,\frac{g(x + h) - g(x)}{h}\right] \\
&= f'(x)g(x) + f(x)g'(x).
\end{aligned}
$$

In compact operator notation, this is the product rule:

$$
(fg)'=f'g+fg'.
$$

Here continuity of $g$ at $x$ (implied by its differentiability) ensures $\lim_{h \to 0} g(x + h) = g(x)$. For example, if $p(x) = xe^{-x}$, then

$$
p'(x) = (1)e^{-x} + x(-e^{-x}) = e^{-x}(1 - x).
$$

Both factors vary, so each contributes one term. At $x = 1$, the derivative is $p'(1) = 0$; this local flatness does not say the function is zero there, since $p(1) = e^{-1} \approx 0.3679$.

The quotient rule follows from the product rule applied to $f \cdot g^{-1}$ wherever $g(x) \ne 0$. Because $\frac{d}{dx}\bigl(g(x)^{-1}\bigr) = -g'(x)/g(x)^2$, we obtain

$$
\left(\frac{f}{g}\right)' = f'\cdot\frac{1}{g} + f\cdot\left(-\frac{g'}{g^2}\right) = \frac{f'g - fg'}{g^2}, \qquad g \ne 0.
$$

For $q(x) = \frac{x^2 + 1}{x + 1}$ with $x \ne -1$,

$$
q'(x) = \frac{2x(x + 1) - (x^2 + 1)(1)}{(x + 1)^2} = \frac{x^2 + 2x - 1}{(x + 1)^2}.
$$

At $x = 2$, this gives $q'(2) = \frac{4 + 4 - 1}{3^2} = \frac{7}{9}$. The original quotient is undefined at $x = -1$; simplifying the derivative does not make that excluded input valid.

## Nested dependence needs the chain rule

If an output is formed by composing an outer differentiable function $F$ with an inner differentiable function $g$, so that $y = F(u)$ with $u = g(x)$, then a small input increment $\Delta x$ induces an intermediate increment $\Delta u = g(x + \Delta x) - g(x) \approx g'(x)\,\Delta x$ and an output increment $\Delta y \approx F'(u)\,\Delta u$. Taking the limit yields the chain rule in both prime and Leibniz forms:

$$
\frac{d}{dx} F(g(x)) = F'(g(x))\,g'(x), \qquad \frac{dy}{dx} = \frac{dy}{du}\cdot\frac{du}{dx}.
$$

First differentiate the outer function while keeping its inner argument visible, then multiply by the derivative of the inner function. For $z(x) = (3x + 1)^4$, set $u = 3x + 1$ so $F(u) = u^4$:

$$
z'(x) = 4(3x + 1)^3 \cdot \frac{d}{dx}(3x + 1) = 12(3x + 1)^3.
$$

At $x = 1$, this evaluates to $z'(1) = 12(4)^3 = 768$. Omitting the inner factor $3$ would give $256$, a result three times too small. The chain rule applies repeatedly when a model nests several functions.

## Rates carry units

Suppose a synthetic concentration follows $C(t) = 5e^{-0.2t}\,\mathrm{mM}$, where time $t$ is in hours. The argument of the exponential must be dimensionless, so the decay constant $k = 0.2\,\mathrm{h}^{-1}$ carries inverse-time units. Applying the chain rule gives

$$
\frac{dC}{dt} = 5e^{-0.2t}\left(-0.2\,\mathrm{h}^{-1}\right) = -\left(0.2\,\mathrm{h}^{-1}\right)C(t).
$$

At $t = 2\,\mathrm{h}$, we have $C(2) = 5e^{-0.4} \approx 3.3516\,\mathrm{mM}$ and

$$
\left.\frac{dC}{dt}\right|_{t=2} = -\left(0.2\,\mathrm{h}^{-1}\right)\left(5e^{-0.4}\,\mathrm{mM}\right) = -e^{-0.4}\,\mathrm{mM/h} \approx -0.6703\,\mathrm{mM/h}.
$$

The negative sign describes a declining concentration; it does not mean the concentration itself is negative. A rate must state both the changing quantity and the unit of its input.

Now let a synthetic response be $R(c) = \frac{100c}{2\,\mathrm{mM} + c}$, measured on a $0$-to-$100$ percent scale, while concentration decays as $c(t) = 4e^{-(0.1\,\mathrm{h}^{-1})t}\,\mathrm{mM}$. The rate constant makes the exponent dimensionless. Applying the quotient rule with respect to $c$ gives

$$
\frac{dR}{dc} = \frac{100(2\,\mathrm{mM} + c) - 100c(1)}{(2\,\mathrm{mM} + c)^2} = \frac{200\,\mathrm{mM}}{(2\,\mathrm{mM} + c)^2}.
$$

At $t = 0$, we have $c(0) = 4\,\mathrm{mM}$ and $c'(0) = -(0.1\,\mathrm{h}^{-1})(4\,\mathrm{mM}) = -0.4\,\mathrm{mM/h}$. Applying the chain rule tracks both the numerical factor and the units:

$$
\left.\frac{dR}{dt}\right|_{t=0}
= \left.\frac{dR}{dc}\right|_{c=4}\cdot\left.\frac{dc}{dt}\right|_{t=0}
= \left(\frac{200}{36}\,\mathrm{mM}^{-1}\right)\left(-0.4\,\mathrm{mM/h}\right)
= -\frac{20}{9}\,\mathrm{h}^{-1} \approx -2.22\,\text{percentage points per hour}.
$$

The millimolar units cancel cleanly between $\mathrm{mM}^{-1}$ and $\mathrm{mM/h}$, leaving percentage points per hour. This calculation describes the stated model; it does not establish that a real response follows this saturation curve.

## A reliable workflow

Before differentiating, identify the input and output and write their units. Choose the rule that matches the expression, preserve parentheses around inner functions, and check denominators on the domain. After differentiating, inspect units: a derivative of position in meters with respect to time in seconds is in $\mathrm{m/s}$, while a concentration response differentiated with respect to concentration is a response change per concentration unit. If the input itself changes with time, multiply by its time rate $\frac{dc}{dt}$.

Common errors include differentiating a product as a product of derivatives, dropping the inner derivative, losing a negative sign in exponential decay, and reporting a rate without its denominator unit. These rules compute local rates for differentiable models. They do not by themselves justify extrapolation, identify a causal mechanism, or resolve a vertical tangent or discontinuity; those questions require domain and model checks.
