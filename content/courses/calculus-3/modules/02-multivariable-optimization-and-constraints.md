# Multivariable optimization and constraints

Optimization starts by stating the objective, the variables and the feasible set. A critical point can solve the derivative equations while still being a saddle, a boundary point, or infeasible for the intended problem. The type of conclusion depends on the curvature and on whether the feasible set is open, closed, bounded or otherwise constrained.

## Unconstrained critical points

For a differentiable function $f(x,y)$, an interior local maximum or minimum at $\mathbf{a} = (a, b)$ must satisfy the first-order necessary (stationarity) condition

$$
\nabla f(a, b) = \bigl(f_x(a, b),\, f_y(a, b)\bigr) = (0, 0).
$$

When $f$ has continuous second partial derivatives near $\mathbf{a}$, Clairaut's theorem gives $f_{xy} = f_{yx}$, and the second-order Taylor expansion about a stationary point ($\nabla f(\mathbf{a}) = \mathbf{0}$) expresses local shape through the symmetric Hessian matrix $H_f(\mathbf{a})$:

$$
\begin{aligned}
f(\mathbf{a} + \mathbf{h}) &= f(\mathbf{a}) + \frac{1}{2}\,\mathbf{h}^\top H_f(\mathbf{a})\,\mathbf{h} + o\!\left(\|\mathbf{h}\|^2\right), \\
H_f &= \begin{bmatrix} f_{xx} & f_{xy} \\ f_{yx} & f_{yy} \end{bmatrix}, \qquad
D = \det H_f = f_{xx} f_{yy} - f_{xy}^2.
\end{aligned}
$$

By Sylvester's criterion for a $2 \times 2$ symmetric matrix, the leading entry $f_{xx}$ and determinant $D = \det H_f$ classify the quadratic form $\mathbf{h}^\top H_f \mathbf{h}$:

$$
\begin{cases}
D > 0 \text{ and } f_{xx} > 0 &\implies H_f \text{ is positive definite (strict local minimum)}, \\
D > 0 \text{ and } f_{xx} < 0 &\implies H_f \text{ is negative definite (strict local maximum)}, \\
D < 0 &\implies H_f \text{ is indefinite (saddle point)}, \\
D = 0 &\implies \text{second-derivative test is inconclusive}.
\end{cases}
$$

A positive-definite Hessian gives a strict local minimum; a negative-definite Hessian gives a strict local maximum; an indefinite Hessian gives a saddle where curvatures have opposite signs. A zero determinant makes this second-derivative test inconclusive, so higher-order terms or another argument are needed.

For example, consider $F(x,y) = 4 - (x - 1)^2 - 2(y + 2)^2$. Solving for the gradient and Hessian yields

$$
\begin{aligned}
\nabla F(x, y) &= \bigl(-2(x - 1),\, -4(y + 2)\bigr) = (0, 0) \implies (x, y) = (1, -2), \\
H_F(x, y) &= \begin{bmatrix} -2 & 0 \\ 0 & -4 \end{bmatrix} = \operatorname{diag}(-2, -4), \qquad \det H_F = (-2)(-4) - 0^2 = 8 > 0.
\end{aligned}
$$

Because $\det H_F = 8 > 0$ and $F_{xx} = -2 < 0$, the Hessian is negative definite and $(1, -2)$ is a strict local maximum with value $F(1, -2) = 4$. Furthermore, because both squared terms are nonnegative everywhere on $\mathbb{R}^2$,

$$
F(x, y) = 4 - (x - 1)^2 - 2(y + 2)^2 \le 4 \qquad \forall (x, y) \in \mathbb{R}^2,
$$

so $(1, -2)$ is also the unique global maximum. The Hessian gives local classification; the global inequality supplies the stronger global claim.

## A smooth equality constraint

To optimize $f(x, y)$ subject to a smooth equality constraint $g(x, y) = c$, let $\mathbf{r}(t)$ be any smooth curve lying in the feasible level set $g(\mathbf{r}(t)) = c$ and passing through a local constrained extremum $\mathbf{a} = \mathbf{r}(t_0)$. Then both $f(\mathbf{r}(t))$ and $g(\mathbf{r}(t))$ have zero derivative at $t_0$:

$$
\nabla f(\mathbf{a}) \cdot \mathbf{r}'(t_0) = 0 \quad \text{and} \quad \nabla g(\mathbf{a}) \cdot \mathbf{r}'(t_0) = 0.
$$

Under the regularity (constraint qualification) condition $\nabla g(\mathbf{a}) \ne \mathbf{0}$, the feasible tangent line is orthogonal to $\nabla g(\mathbf{a})$, so $\nabla f(\mathbf{a})$ must be parallel to $\nabla g(\mathbf{a})$:

$$
\nabla f(x, y) = \lambda\,\nabla g(x, y), \qquad g(x, y) = c,
$$

for some scalar Lagrange multiplier $\lambda \in \mathbb{R}$. The gradients are parallel because the objective has no first-order change in any feasible tangent direction. This condition assumes $\nabla g \ne \mathbf{0}$ at the candidate. It is necessary under that regularity condition, but it does not classify the candidate or guarantee a global optimum. Check feasible boundaries and compare objective values whenever the domain permits them.

For $f(x, y) = xy$ subject to $g(x, y) = x + y = 10$, the gradients are $\nabla f = (y, x)$ and $\nabla g = (1, 1) \ne \mathbf{0}$ everywhere. Setting up the Lagrange system gives

$$
\begin{aligned}
y &= \lambda \cdot 1, \\
x &= \lambda \cdot 1, \\
x + y &= 10 \implies 2\lambda = 10 \implies \lambda = 5,\quad (x, y) = (5, 5), \quad f(5, 5) = 25.
\end{aligned}
$$

To establish the global maximum on the entire feasible line, substitute $y = 10 - x$ directly and complete the square:

$$
\begin{aligned}
f(x, 10 - x) &= x(10 - x) = 10x - x^2 \\
&= 25 - (x - 5)^2 \le 25 \qquad \forall x \in \mathbb{R}.
\end{aligned}
$$

Thus the stationary candidate $(5, 5)$ is a global maximum even though the feasible line is unbounded. If the model also imposed a restricted interval, each allowed endpoint would need checking. Additional inequality constraints can introduce active boundaries and corner candidates that the equality multiplier equation alone misses.

## Interpret the model before its answer

An objective represents what is being optimized; each constraint encodes a separate feasibility statement. A numerically optimal point outside a stated manufacturing or biological range is not an acceptable design. With several variables or constraints, units, coordinate scales and the meaning of each multiplier also matter. Under regularity and a smoothly varying optimum $(x^*(c), y^*(c))$ with optimal value $f^*(c) = f(x^*(c), y^*(c))$, the envelope theorem links the Lagrange multiplier to the constraint sensitivity:

$$
\frac{d f^*}{d c} = \nabla f \cdot \frac{d\mathbf{r}^*}{dc} = \lambda\,\nabla g \cdot \frac{d\mathbf{r}^*}{dc} = \lambda\,\frac{d}{dc}\,g(\mathbf{r}^*(c)) = \lambda.
$$

Thus $\lambda$ describes a local rate of change in the optimal value as the constraint level $c$ shifts (here, changing $x + y = c$ around $c = 10$ changes $f^* = c^2/4$ at rate $c/2 = 5 = \lambda$), under regularity and a stable optimum; it is not automatically a causal effect.

The examples are mathematical constructions. Later lessons examine Hessians, degenerate critical points, active boundaries and constrained regions in more detail; the conditions stated there still govern whether a candidate is local, global or inconclusive.
