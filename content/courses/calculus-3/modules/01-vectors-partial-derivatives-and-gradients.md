# Vectors, partial derivatives, and gradients

A scalar field assigns one number to each point, such as concentration over a surface. A vector field assigns a vector to each point, such as a local transport direction and magnitude. A point's coordinates need a declared frame and scale: changing from centimetres to millimetres changes derivative units, even when it describes the same physical field.

## Partial change and a local linear model

For a scalar field $f(x,y)$, the partial derivatives measure the instantaneous rate of change along each coordinate axis while holding the remaining coordinate fixed:

$$
\begin{aligned}
f_x(x,y) &= \frac{\partial f}{\partial x}(x,y) = \lim_{h \to 0} \frac{f(x+h, y) - f(x,y)}{h}, \\
f_y(x,y) &= \frac{\partial f}{\partial y}(x,y) = \lim_{h \to 0} \frac{f(x, y+h) - f(x,y)}{h}.
\end{aligned}
$$

These coordinate-wise rates assemble into the gradient vector

$$
\nabla f(x,y) = \begin{pmatrix} f_x(x,y) \\ f_y(x,y) \end{pmatrix} = \left(f_x(x,y),\, f_y(x,y)\right).
$$

For a small displacement $\Delta\mathbf{r} = (\Delta x, \Delta y)$ near a differentiable point $(x_0, y_0)$, the first-order local linear approximation (tangent plane) gives the change $\Delta f = f(x_0 + \Delta x, y_0 + \Delta y) - f(x_0, y_0)$ as

$$
\begin{aligned}
\Delta f &= f_x(x_0, y_0)\,\Delta x + f_y(x_0, y_0)\,\Delta y + o\!\left(\|\Delta\mathbf{r}\|\right) \\
&\approx \nabla f(x_0, y_0) \cdot (\Delta x, \Delta y),
\end{aligned}
$$

where the remainder satisfies $o(\|\Delta\mathbf{r}\|) / \|\Delta\mathbf{r}\| \to 0$ as $\|\Delta\mathbf{r}\| = \sqrt{(\Delta x)^2 + (\Delta y)^2} \to 0$.

This linearization is local. Its error depends on curvature and on the displacement size; it is not an exact finite-change rule. If coordinates carry length units and $f$ is concentration, each partial derivative has concentration-per-length units. Uncertainty in the coordinates can therefore create value uncertainty through the same first-order model, but a numerical uncertainty estimate also needs an uncertainty model.

## Directional change and level curves

If $\mathbf{v} = (v_x, v_y)$ is a unit direction ($\|\mathbf{v}\| = \sqrt{v_x^2 + v_y^2} = 1$), the directional derivative measures the rate of change of $f$ per unit distance along $\mathbf{v}$:

$$
\begin{aligned}
D_{\mathbf{v}} f(x_0, y_0)
&= \lim_{t \to 0} \frac{f(x_0 + t v_x,\, y_0 + t v_y) - f(x_0, y_0)}{t} \\
&= \nabla f(x_0, y_0) \cdot \mathbf{v}
= \|\nabla f(x_0, y_0)\|\,\cos\theta,
\end{aligned}
$$

where $\theta$ is the angle between $\nabla f(x_0, y_0)$ and $\mathbf{v}$. A non-unit vector scales the rate by its length, so normalize a direction before interpreting it as change per unit distance: given a nonzero vector $\mathbf{w}$, use $\mathbf{v} = \mathbf{w}/\|\mathbf{w}\|$.

Where $\nabla f \ne \mathbf{0}$, maximizing $\cos\theta$ at $\theta = 0$ shows that the gradient points toward the steepest local increase (with maximum slope $+\|\nabla f\|$), and $\theta = \pi$ shows that $-\nabla f$ points toward the steepest decrease (with slope $-\|\nabla f\|$). Along any smooth level curve $\mathbf{r}(t) = (x(t), y(t))$ where $f(\mathbf{r}(t)) = c$ is constant, differentiating by the chain rule yields

$$
\frac{d}{dt}\,f(\mathbf{r}(t)) = \nabla f(\mathbf{r}(t)) \cdot \mathbf{r}'(t) = 0,
$$

so a tangent vector $\mathbf{r}'(t)$ to a smooth level curve $f(x,y) = c$ is perpendicular to the gradient because moving along the curve produces no first-order change in $f$.

For a field measured in a rotated coordinate frame, both the components and direction must use a consistent frame. A frame error can change the reported directional derivative even when the underlying physical field is unchanged. At a critical point where $\nabla f = \mathbf{0}$, the first-order directional change is zero in every direction; that fact alone does not classify the point as a maximum, minimum or saddle.

## Keep the gradient and direction in the same frame

Consider a point where the gradient is $\nabla f = (3, 4)$ concentration units per centimetre, and a unit direction is $\mathbf{v} = (3/5, 4/5)$. Their dot product gives a directional derivative of

$$
D_{\mathbf{v}} f = \nabla f \cdot \mathbf{v} = 3\!\left(\frac{3}{5}\right) + 4\!\left(\frac{4}{5}\right) = \frac{9 + 16}{5} = 5\;\text{concentration units/cm}.
$$

Now rotate the coordinate axes counterclockwise by $90^\circ$ so the new positive axes point along the old unit vectors $\mathbf{e}_1' = (0, 1)$ and $\mathbf{e}_2' = (-1, 0)$. The orthogonal coordinate-change matrix $Q$ maps old coordinates to new coordinates via

$$
Q = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}, \qquad Q^\top Q = I_2.
$$

Transforming both the gradient and the direction consistently into the rotated frame gives

$$
\begin{aligned}
(\nabla f)' &= Q\,\nabla f = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}\begin{bmatrix} 3 \\ 4 \end{bmatrix} = \begin{bmatrix} 4 \\ -3 \end{bmatrix}, \\
\mathbf{v}' &= Q\,\mathbf{v} = \begin{bmatrix} 0 & 1 \\ -1 & 0 \end{bmatrix}\begin{bmatrix} 3/5 \\ 4/5 \end{bmatrix} = \begin{bmatrix} 4/5 \\ -3/5 \end{bmatrix}.
\end{aligned}
$$

The dot product is still invariant because $Q^\top Q = I_2$:

$$
(\nabla f)' \cdot \mathbf{v}' = (Q\,\nabla f)^\top (Q\,\mathbf{v}) = (\nabla f)^\top (Q^\top Q)\,\mathbf{v} = 4\!\left(\frac{4}{5}\right) + (-3)\!\left(-\frac{3}{5}\right) = \frac{16 + 9}{5} = 5.
$$

Mixing the old gradient components $(3, 4)$ with the new direction components $(4/5, -3/5)$ instead gives $3(4/5) + 4(-3/5) = 0$, an answer produced by inconsistent coordinates rather than by the field. This invariance applies to an orthonormal rotation; changing coordinate scales also changes derivative units and requires the corresponding scale conversion.

## Worked directional derivative

Use dimensionless coordinates and the constructed field $f(x,y) = x^2 y + \sin y$. Differentiating with respect to each coordinate while holding the other fixed gives

$$
\begin{aligned}
f_x(x,y) &= 2xy, \\
f_y(x,y) &= x^2 + \cos y, \\
\nabla f(1,0) &= \left(2(1)(0),\, 1^2 + \cos 0\right) = (0, 2).
\end{aligned}
$$

For the unit direction $\mathbf{v} = (3/5, 4/5)$ (verified unit length: $\sqrt{(3/5)^2 + (4/5)^2} = 1$), the directional derivative at $(1,0)$ is

$$
D_{\mathbf{v}} f(1,0) = \nabla f(1,0) \cdot \mathbf{v} = 0\!\left(\frac{3}{5}\right) + 2\!\left(\frac{4}{5}\right) = \frac{8}{5} = 1.6.
$$

For a small displacement $\Delta\mathbf{r} = (0.02, 0.03)$ from $(1,0)$ to $(1.02, 0.03)$, compare the first-order tangent-plane prediction with the exact change:

$$
\begin{aligned}
\Delta f_{\text{lin}} &= \nabla f(1,0) \cdot (0.02, 0.03) = 0(0.02) + 2(0.03) = 0.06, \\
\Delta f_{\text{exact}} &= f(1.02, 0.03) - f(1, 0) = (1.02)^2(0.03) + \sin(0.03) - 0 \\
&= 0.031212 + 0.0299955\ldots \approx 0.06121.
\end{aligned}
$$

The exact change is about $0.06121$, close to $0.06$ but not equal; the residual $0.001207$ is a second-order curvature effect (dominated by $f_{xy}(1,0)\,\Delta x\,\Delta y = 2(0.02)(0.03) = 0.0012$). Reversing the displacement direction to $(-0.02, -0.03)$ would reverse the first-order term to $-0.06$.

These computations describe a smooth mathematical field with normalized coordinates. They do not identify what a biological sensor detects, establish a unique transport mechanism, or replace measurements in a specified frame. The following concentration-field lesson adds a synthetic spatial example and examines when a gradient can be resolved across a finite cell.
