# Applications of integration: work and accumulation

Integration adds many small contributions. For a one-dimensional force $F(x)$ that varies with position along a path $[a, b]$, partition the interval into $n$ subintervals $[x_{i-1}, x_i]$ of widths $\Delta x_i = x_i - x_{i-1}$. Across the $i$th short displacement, the force is nearly constant and contributes approximately $F(x_i^*)\,\Delta x_i$ of work. Summing across the path and refining the mesh $\|\Delta\| = \max_i \Delta x_i \to 0$ defines the work integral:

$$
W = \lim_{\|\Delta\| \to 0} \sum_{i=1}^n F(x_i^*)\,\Delta x_i = \int_a^b F(x)\,dx.
$$

This model assumes that $F(x)$ is the force component along the displacement and that the path is described by the coordinate $x$. When the force is constant, $F(x) \equiv F_0$, the integral reduces to the familiar algebraic product $W = \int_a^b F_0\,dx = F_0(b - a)$. A changing force requires the integral because equal distances can contribute different amounts of work.

## A linear force model

Take the constructed linear force $F(x) = 4x\,\mathrm{N}$ (where the slope constant carries units of $\mathrm{N/m}$) over the displacement from $x = 0\,\mathrm{m}$ to $x = 3\,\mathrm{m}$. Evaluating the definite integral by the Fundamental Theorem of Calculus gives

$$
\begin{aligned}
W &= \int_0^3 4x\,dx \\
&= \bigl[2x^2\bigr]_0^3 = 2(3^2) - 2(0^2) = 18\,\mathrm{N}\cdot\mathrm{m} = 18\,\mathrm{J}.
\end{aligned}
$$

The units follow directly: newtons multiplied by metres are joules. The value is not the endpoint force multiplied by the whole distance; that shortcut would compute $F(3)\cdot(3 - 0) = 12\,\mathrm{N} \times 3\,\mathrm{m} = 36\,\mathrm{J}$ and overcount by a factor of two because the force starts at zero and increases linearly. Geometrically, the region under $F(x) = 4x$ on $[0, 3]$ is a right triangle with base $3\,\mathrm{m}$ and height $12\,\mathrm{N}$, whose area confirms the integral:

$$
W_{\text{triangle}} = \frac{1}{2}\,(\text{base})(\text{height}) = \frac{1}{2}(3\,\mathrm{m})(12\,\mathrm{N}) = 18\,\mathrm{J}.
$$

On a short step from $x = 1\,\mathrm{m}$ to $x = 1.1\,\mathrm{m}$ ($\Delta x = 0.1\,\mathrm{m}$), the left-endpoint rectangle estimates $W_L = F(1)\,\Delta x = (4\,\mathrm{N})(0.1\,\mathrm{m}) = 0.4\,\mathrm{J}$. The exact integral over that step is

$$
\Delta W = \int_1^{1.1} 4x\,dx = \bigl[2x^2\bigr]_1^{1.1} = 2(1.1^2 - 1^2) = 2(0.21) = 0.42\,\mathrm{J}.
$$

Because $F(x)$ is linear here, the trapezoidal average $\frac{F(1) + F(1.1)}{2}\,\Delta x = \frac{4 + 4.4}{2}(0.1) = 0.42\,\mathrm{J}$ matches the exact step work, whereas the left-endpoint rectangle underestimates by $0.02\,\mathrm{J}$. Reducing the step width improves the rectangle approximation for any smooth force. The full integral is the limit of such sums, while numerical quadrature applies a finite rule to sampled values.

## Direction and bounds determine the sign

Work is signed. If the modeled force points opposite to the positive displacement, then $F(x) < 0$ and the integral is negative. For $F(x) = -4x\,\mathrm{N}$ over the positive displacement from $x = 0$ to $x = 3\,\mathrm{m}$,

$$
W_{\text{opposing}} = \int_0^3 (-4x)\,dx = -\bigl[2x^2\bigr]_0^3 = -18\,\mathrm{J}.
$$

This sign records the direction of the force contribution relative to the path; it is not a negative amount of energy. Reversing the integration bounds reverses the displacement direction and likewise flips the sign:

$$
\int_3^0 4x\,dx = -\int_0^3 4x\,dx = -18\,\mathrm{J}.
$$

Before integrating, define the coordinate direction, state the starting and ending positions, and choose the force component that acts along that coordinate. If the force changes direction on $[a, b]$, its graph crosses the axis and positive and negative portions contribute with their signs. The net work is the signed integral $\int_a^b F(x)\,dx$, whereas integrating the absolute value $\int_a^b |F(x)|\,dx$ answers a different question about total magnitude of work contributions without cancellation.

## Use the same accumulation structure elsewhere

The definite integral pairs a rate or density $r(t)$ with the differential measure $dt$ over which it acts:

$$
\Delta Q = \int_{t_1}^{t_2} r(t)\,dt,
\qquad
\text{units}(\Delta Q) = \text{units}(r)\times\text{units}(t).
$$

A rate per minute integrated over minutes gives a total amount; a force in newtons integrated over metres gives work in joules. In each case, bounds come from the process and units provide a dimensional consistency check. The formula alone does not supply the correct bounds or establish what the modeled quantity means.

For measured force observations $(x_0, F_0), (x_1, F_1), \ldots, (x_n, F_n)$, retain the actual position coordinates and any calibration information. A composite trapezoidal estimate joins adjacent observations by straight segments:

$$
W_T = \sum_{i=0}^{n-1} \frac{F_i + F_{i+1}}{2}\,(x_{i+1} - x_i).
$$

Its accuracy depends on spacing, curvature $F''(x)$, measurement noise and instrument offsets. The later force-work lab separates offset correction from quadrature and compares numerical work with a specified synthetic model. Neither a smooth fit nor a precise integral removes uncertainty in the measurements or the model.

These values are constructed examples for learning integration. They establish no actuator specification, material property or hardware behavior.
