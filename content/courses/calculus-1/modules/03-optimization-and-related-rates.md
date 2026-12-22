# Optimization and related rates

Optimization combines a function with a feasible domain. The derivative identifies interior candidates, but the model determines which candidates are allowed and a value comparison determines which one wins. A constraint often reduces a problem with several dimensions to a single decision variable. Before differentiating, name that variable, state its units, and write the domain implied by the geometry or design.

## A rectangle with fixed perimeter

Suppose a rectangular frame uses $20\,\mathrm{cm}$ of material around its boundary. Let one side be $x\,\mathrm{cm}$ and the other be $y\,\mathrm{cm}$. The perimeter constraint eliminates $y$ in favor of $x$:

$$
2x + 2y = 20 \implies y = 10 - x.
$$

Substituting the constraint into the area formula turns the two-variable geometric problem into a single-variable objective:

$$
A(x) = x(10 - x) = 10x - x^2.
$$

Positive side lengths require both $x > 0$ and $y = 10 - x > 0$, giving the open feasible interval $0 < x < 10$. Differentiating $A(x)$ applies Fermat's necessary condition for an interior extremum:

$$
A'(x) = 10 - 2x = 0 \implies x = 5\,\mathrm{cm}, \qquad y = 10 - 5 = 5\,\mathrm{cm},
$$

yielding the area $A(5) = 25\,\mathrm{cm}^2$. Two independent checks certify that $x = 5\,\mathrm{cm}$ is the unique global maximum on $(0, 10)$: the second derivative is strictly negative everywhere ($A''(x) = -2 < 0$), and completing the square shows algebraically that

$$
A(x) = 25 - (x - 5)^2 \le 25,
$$

with equality if and only if $x = 5$. As $x \to 0^+$ or $x \to 10^-$, the area approaches $0$, while $A(5) = 25$.

The distinction between an open and closed domain matters. With strictly positive sides $(0, 10)$, the endpoints are not feasible, so there is no smallest attained area even though the infimum is $\inf_{0 < x < 10} A(x) = 0$. If a collapsed rectangle is allowed as a limiting design, the closed bounded interval $[0, 10]$ includes both zero-area endpoints ($A(0) = A(10) = 0$); the Extreme Value Theorem then guarantees both an attained global maximum and an attained global minimum for this continuous function:

$$
\min_{x \in [0, 10]} A(x) = A(0) = A(10) = 0\,\mathrm{cm}^2, \qquad
\max_{x \in [0, 10]} A(x) = A(5) = 25\,\mathrm{cm}^2.
$$

Either domain model gives the same maximum, but the claim about an attained minimum depends on the design rules.

## A reliable candidate check

For a continuous objective $f$ on a closed, bounded interval $[a, b]$, the Extreme Value Theorem guarantees that global extrema exist, and Fermat's theorem restricts them to the finite candidate set

$$
\mathcal{C} = \{a, b\} \cup \{x \in (a, b) : f'(x) = 0 \text{ or } f'(x) \text{ does not exist}\}.
$$

List every interior point where the derivative is zero or undefined and both endpoints, then evaluate the original objective $f$ at every feasible candidate:

$$
\max_{x \in [a, b]} f(x) = \max_{x \in \mathcal{C}} f(x), \qquad \min_{x \in [a, b]} f(x) = \min_{x \in \mathcal{C}} f(x).
$$

Check units and constraints after solving. A local derivative test ($f''(c) < 0$ or a first-derivative sign change) classifies a local extremum, but it does not replace the global comparison across all feasible candidates. If the domain is open, unbounded, or has excluded points, separately check limiting behavior at the boundaries and at $\pm\infty$: a largest value may fail to be attained, and an unbounded objective has no finite maximum. A stationary point outside the feasible domain is not a candidate, even if the algebra is correct.

This workflow also catches common modeling errors. Do not optimize the area as though $x$ and $y$ could vary independently when the perimeter is fixed. Do not confuse a critical point with the requested quantity: after finding the side lengths, substitute them into the area function. Keep the physical constraints visible so that a mathematically convenient value is not mistaken for a feasible design.

## When dimensions change with time

Optimization compares possible designs at one instant; a related-rate calculation follows a changing design through time. For a rectangle with length $l(t)$ and width $w(t)$, the area is $A(t) = l(t)w(t)$. Differentiating this geometric relation with respect to time $t$ via the product rule links the three instantaneous rates:

$$
\frac{dA}{dt} = l(t)\,\frac{dw}{dt} + w(t)\,\frac{dl}{dt}.
$$

When the length is held constant at $l = 10\,\mathrm{cm}$, we have $\frac{dl}{dt} = 0$, so the relation simplifies to

$$
\frac{dA}{dt} = 10\,\mathrm{cm} \cdot \frac{dw}{dt}.
$$

If the width increases at $\frac{dw}{dt} = 0.2\,\mathrm{cm/s}$, then the area grows at

$$
\frac{dA}{dt} = (10\,\mathrm{cm})(0.2\,\mathrm{cm/s}) = 2.0\,\mathrm{cm}^2/\mathrm{s},
$$

regardless of the current width $w(t)$. The units follow directly from multiplying $\mathrm{cm}$ by $\mathrm{cm/s}$. If both dimensions change, both product-rule terms must be retained and evaluated at the same instant. For more involved linked quantities, first write the constraint, then differentiate it with respect to time while keeping every changing variable's rate before substituting instantaneous numbers. The later related-rates lesson treats implicit constraints and cases in which slope or rate interpretation requires additional checks.

The synthetic geometric examples here are practice models, not engineering specifications. Optimization answers depend on the stated objective and feasible set; changing either can change the result.
