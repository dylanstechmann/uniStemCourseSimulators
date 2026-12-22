# Composite functions, implicit curves and related rates

A response may depend on concentration while concentration depends on time. A geometric constraint may connect two moving coordinates without giving either as an explicit function of the other. Derivatives track these dependencies only when the variable with respect to which we differentiate remains clear. This lesson develops the chain rule, implicit differentiation and related rates through synthetic response and geometry models. It separates a total time derivative from a derivative that holds another variable fixed. The numerical models are teaching examples, not operating instructions for a device or biological experiment.

## Learning objectives

1. Differentiate composite and product functions while keeping their dependencies and units explicit.
2. Differentiate an implicit curve and identify where its slope formula is valid.
3. Calculate a related rate when more than one geometric quantity changes.

## Composition and the chain rule

Suppose a synthetic sensor response is $R(c) = \frac{100c}{2 + c}$, where $c$ is a concentration expressed in one chosen unit and $R$ is in signal units, while concentration increases linearly as $c(t) = 1 + 0.5t$ with $t$ in hours. Differentiating the outer response with respect to $c$ via the quotient rule gives

$$
R'(c) = \frac{dR}{dc} = \frac{100(2 + c) - 100c(1)}{(2 + c)^2} = \frac{200}{(2 + c)^2}.
$$

By the chain rule, the total rate of change of the signal with respect to time multiplies the outer sensitivity by the inner concentration rate:

$$
\frac{dR}{dt} = \frac{dR}{dc}\cdot\frac{dc}{dt} = R'(c(t))\,c'(t) = \frac{200}{(2 + c(t))^2}\,c'(t).
$$

At $t = 2\,\mathrm{h}$, we have $c(2) = 2$, $R(2) = 50$, $R'(2) = \frac{200}{16} = 12.5\,\text{signal units per concentration unit}$, and $c'(2) = 0.5\,\text{concentration units per hour}$. Multiplying yields

$$
\left.\frac{dR}{dt}\right|_{t=2} = (12.5)(0.5) = 6.25\,\text{signal units per hour}.
$$

The concentration sensitivity $R'(2) = 12.5$ is not the time rate $6.25$. In Leibniz notation $\frac{dR}{dc}\cdot\frac{dc}{dt}$, the intermediate concentration units cancel cleanly. If concentration paused ($\frac{dc}{dt} = 0$) at that instant, then $\frac{dR}{dt} = 0$ even though $R'(2) = 12.5 \ne 0$. If a sensor's response also depended directly on a varying temperature $T(t)$, an additional partial-derivative term would be required; the single-variable chain rule cannot silently capture an omitted changing input.

## Products describe competing changes

Let $F(t) = t^2 e^{-t}$, where $t$ is a dimensionless model coordinate. Combining the product rule and chain rule yields

$$
F'(t) = \frac{d}{dt}\bigl(t^2\bigr)e^{-t} + t^2\frac{d}{dt}\bigl(e^{-t}\bigr)
= 2t e^{-t} - t^2 e^{-t}
= e^{-t}(2t - t^2)
= t(2 - t)e^{-t}.
$$

At $t = 3$, this evaluates to $F'(3) = -3e^{-3} \approx -0.149361$. The polynomial factor $t^2$ is strictly increasing for all $t > 0$, yet the product $F(t)$ decreases for $t > 2$ because the exponential decay factor $e^{-t}$ dominates the quadratic growth. Differentiating only the increasing factor would produce the wrong sign.

For the nested power $y(x) = (3x + 1)^4$, differentiating the outer fourth power gives $4(3x + 1)^3$ and multiplying by the inner derivative $\frac{d}{dx}(3x + 1) = 3$ gives

$$
y'(x) = 4(3x + 1)^3 \cdot 3 = 12(3x + 1)^3.
$$

The inner chain factor belongs in every composition even when the inner expression is linear. Derivative rules are theorems derived from the difference-quotient definition; they streamline algebra rather than replacing careful dependency tracking.

## An implicit curve

Consider the circle $x^2 + y^2 = 25$. Locally away from the horizontal extremes, treat $y = y(x)$ as a differentiable function of $x$ and differentiate both sides with respect to $x$ using the chain rule on $y(x)^2$:

$$
\frac{d}{dx}\bigl(x^2 + y(x)^2\bigr) = \frac{d}{dx}(25)
\implies 2x + 2y\,\frac{dy}{dx} = 0
\implies \frac{dy}{dx} = -\frac{x}{y} \qquad (y \ne 0).
$$

At $(3, 4)$ on the upper semicircle $y = +\sqrt{25 - x^2}$, the tangent slope is $\frac{dy}{dx} = -\frac{3}{4}$. On the lower semicircle at $(3, -4)$, the slope is $+\frac{3}{4}$. Because a single $x$-coordinate corresponds to two distinct branches with opposite slopes, the full point $(x, y)$ or explicit branch must be specified.

At $(5, 0)$ (and $(-5, 0)$), $y = 0$ so division by $y$ fails: the circle has a vertical tangent there and does not admit a finite derivative $\frac{dy}{dx}$. Locally reversing the roles of the coordinates to treat $x = x(y)$ gives

$$
2x\,\frac{dx}{dy} + 2y = 0 \implies \frac{dx}{dy} = -\frac{y}{x} = 0 \quad \text{at } (5, 0).
$$

Switching coordinates resolves the tangent geometry cleanly without turning the vertical tangent into a finite $\frac{dy}{dx}$ in the original $(x, y)$ orientation.

When both coordinates move in time along the constraint $x(t)^2 + y(t)^2 = 25$, differentiate with respect to $t$:

$$
2x(t)\,x'(t) + 2y(t)\,y'(t) = 0 \implies y'(t) = -\frac{x(t)}{y(t)}\,x'(t) \qquad (y(t) \ne 0).
$$

At $(3, 4)$ with horizontal rate $x' = 2\,\text{length units/s}$, the vertical rate is $y' = -\frac{3}{4}(2) = -1.5\,\text{length units/s}$. Here the implicit geometric slope $-\frac{x}{y}$ multiplies the horizontal velocity $x'$ through the chain rule.

## Geometry rates need a constraint first

For a sphere of radius $r(t)$, the volume is $V(t) = \frac{4}{3}\pi r(t)^3$. Differentiating the constraint with respect to time $t$ before substituting numbers gives

$$
\frac{dV}{dt} = \frac{d}{dr}\!\left(\frac{4}{3}\pi r^3\right)\frac{dr}{dt} = 4\pi r^2\,\frac{dr}{dt}.
$$

When $r = 2\,\mathrm{cm}$ and $r' = 0.1\,\mathrm{cm/min}$, the volume rate is $V' = 4\pi(2)^2(0.1) = 1.6\pi \approx 5.026548\,\mathrm{cm}^3/\mathrm{min}$. Substituting $r = 2$ into $V$ before differentiating would reduce $V$ to a constant $\frac{32}{3}\pi$ and erase the changing radius completely.

For a right circular cylinder of radius $r(t)$ and height $h(t)$, the volume $V(t) = \pi r(t)^2 h(t)$ involves two changing quantities. Applying the product and chain rules yields

$$
\frac{dV}{dt} = \pi\left(2r h\,\frac{dr}{dt} + r^2\,\frac{dh}{dt}\right).
$$

At the instant $r = 2\,\mathrm{cm}$, $h = 3\,\mathrm{cm}$, $r' = 0.1\,\mathrm{cm/min}$, and $h' = -0.2\,\mathrm{cm/min}$, the two terms inside the parentheses are $2(2)(3)(0.1) = 1.2$ and $(2)^2(-0.2) = -0.8$, giving

$$
\frac{dV}{dt} = \pi(1.2 - 0.8) = 0.4\pi \approx 1.256637\,\mathrm{cm}^3/\mathrm{min}.
$$

Ignoring the falling height would overestimate the volume growth as $1.2\pi\,\mathrm{cm}^3/\mathrm{min}$. Holding $h$ fixed computes a partial rate rather than the actual total time rate $\frac{dV}{dt}$.

## Worked example

Use the same synthetic response $R(c) = \frac{100c}{2 + c}$, now driven by an exponentially decaying concentration $c(t) = 4e^{-0.2t}$ with $t$ in hours. Differentiating gives $c'(t) = -0.8e^{-0.2t}$, so at $t = 0$ we have $c(0) = 4$ and $c'(0) = -0.8\,\text{concentration units/h}$. The response sensitivity at $c = 4$ is

$$
R'(4) = \frac{200}{(2 + 4)^2} = \frac{200}{36} = \frac{50}{9}.
$$

Combining both factors via the chain rule yields

$$
\left.\frac{dR}{dt}\right|_{t=0} = R'(4)\,c'(0) = \left(\frac{50}{9}\right)(-0.8) = -\frac{40}{9} \approx -4.444444\,\text{signal units/h},
$$

giving an initial rate of −4.444444 signal units per hour. The negative sign indicates a falling signal rather than a negative concentration or negative response: the derivative describes the local direction of change of a positive quantity.

## Common mistakes

- Omitting the inner derivative $g'(x)$ when differentiating a composition $F(g(x))$.
- Differentiating an implicit term such as $y^2$ with respect to $x$ as if $y$ were independent of $x$.
- Applying an implicit slope formula $-\frac{x}{y}$ at a point where the denominator $y$ vanishes (a vertical tangent).
- Substituting an instantaneous value such as $r = 2$ into a geometric formula before differentiating with respect to time.
- Dropping one changing factor from a product rule in a multi-variable related-rate problem.

## Limits of this lesson

All examples assume differentiable functions and exact stated constraints. Measured rates carry noise, real geometries can deform non-ideally, and unmodeled variables may drift simultaneously. These synthetic calculations teach dependency reasoning and dimensional interpretation; they establish no real response curve, growth law or device setting.
