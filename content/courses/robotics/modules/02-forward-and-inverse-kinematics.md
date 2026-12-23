# Forward and inverse kinematics

Forward kinematics maps joint angles to the position and orientation of an arm's endpoint. Inverse kinematics asks which joint angles can place the endpoint at a requested target. A target can have no solution, one limiting boundary solution, or multiple valid solutions; geometry and joint limits decide which case applies.

## Forward position of a two-link arm

For a planar arm with link lengths $L_1, L_2 > 0$ and joint angles $\theta_1, \theta_2$, where $\theta_1$ is measured counterclockwise from the positive horizontal $x$-axis and $\theta_2$ is measured counterclockwise relative to link $1$, chaining the planar homogeneous transforms $T_{01}(\theta_1)$ and $T_{12}(\theta_2)$ yields the end-effector pose $T_{0E}$:

$$
\begin{aligned}
T_{0E}(\theta_1, \theta_2)
&=
\begin{bmatrix}
\cos\theta_1 & -\sin\theta_1 & 0 \\
\sin\theta_1 & \cos\theta_1 & 0 \\
0 & 0 & 1
\end{bmatrix}
\begin{bmatrix}
1 & 0 & L_1 \\
0 & 1 & 0 \\
0 & 0 & 1
\end{bmatrix}
\begin{bmatrix}
\cos\theta_2 & -\sin\theta_2 & 0 \\
\sin\theta_2 & \cos\theta_2 & 0 \\
0 & 0 & 1
\end{bmatrix}
\begin{bmatrix}
1 & 0 & L_2 \\
0 & 1 & 0 \\
0 & 0 & 1
\end{bmatrix} \\
&=
\begin{bmatrix}
\cos(\theta_1+\theta_2) & -\sin(\theta_1+\theta_2) & L_1\cos\theta_1 + L_2\cos(\theta_1+\theta_2) \\
\sin(\theta_1+\theta_2) & \cos(\theta_1+\theta_2) & L_1\sin\theta_1 + L_2\sin(\theta_1+\theta_2) \\
0 & 0 & 1
\end{bmatrix}.
\end{aligned}
$$

Reading off the translation column gives the planar forward-kinematics equations:

$$
\begin{aligned}
x(\theta_1, \theta_2) &= L_1\cos\theta_1 + L_2\cos(\theta_1 + \theta_2), \\
y(\theta_1, \theta_2) &= L_1\sin\theta_1 + L_2\sin(\theta_1 + \theta_2), \\
\phi(\theta_1, \theta_2) &= \theta_1 + \theta_2.
\end{aligned}
$$

The second link's absolute orientation is $\phi = \theta_1 + \theta_2$. When both angles are zero, the links lie along the positive $x$-axis and the reach is $L_1 + L_2$. All lengths must use the same unit. If $L_1 = L_2 = 0.5\,\mathrm{m}$ and both joints are at zero, the endpoint is $(x, y) = (0.5 + 0.5,\, 0) = (1, 0)\,\mathrm{m}$.

## Check reachability before solving

Squaring and adding the forward-kinematics equations eliminates $\theta_1$ via the cosine difference identity $\cos\theta_1\cos(\theta_1+\theta_2) + \sin\theta_1\sin(\theta_1+\theta_2) = \cos\theta_2$:

$$
\begin{aligned}
r^2 &= x^2 + y^2 \\
    &= L_1^2(\cos^2\theta_1 + \sin^2\theta_1) + L_2^2\bigl(\cos^2(\theta_1+\theta_2) + \sin^2(\theta_1+\theta_2)\bigr) + 2L_1L_2\cos\theta_2 \\
    &= L_1^2 + L_2^2 + 2L_1L_2\cos\theta_2.
\end{aligned}
$$

Because $-1 \le \cos\theta_2 \le 1$, the squared radius is bounded by $(L_1 - L_2)^2 \le r^2 \le (L_1 + L_2)^2$. Taking square roots yields the triangle-inequality reachability condition:

$$
|L_1 - L_2| \le r \le L_1 + L_2, \qquad r = \sqrt{x^2 + y^2}.
$$

Thus the reachable positions form an annulus, including its boundary when fully extended ($\theta_2 = 0$) or fully folded ($\theta_2 = \pi$) configurations are permitted. With $L_1 = 0.4\,\mathrm{m}$ and $L_2 = 0.3\,\mathrm{m}$, the inner radius is 0.1 m and the outer radius is 0.7 m:

$$
0.1\,\mathrm{m} = |0.4 - 0.3|\,\mathrm{m} \le r \le (0.4 + 0.3)\,\mathrm{m} = 0.7\,\mathrm{m}.
$$

A target at radius $0.5\,\mathrm{m}$ passes this geometric check; a target at the origin ($r = 0\,\mathrm{m} < 0.1\,\mathrm{m}$) does not. Joint stops or obstacles can further reduce the usable set, so this radial check is necessary but not sufficient for an installed mechanism.

## Two inverse branches can share one endpoint

Solving the squared-radius identity for $\cos\theta_2$ gives the elbow-angle candidate:

$$
\begin{aligned}
c_2 \equiv \cos\theta_2 &= \frac{x^2 + y^2 - L_1^2 - L_2^2}{2L_1L_2}, \\
s_2 \equiv \sin\theta_2 &= \pm\sqrt{1 - c_2^2}, \\
\theta_2 &= \operatorname{atan2}\!\left(\pm\sqrt{1 - c_2^2},\, c_2\right).
\end{aligned}
$$

If $c_2 \notin [-1, 1]$, no real elbow angle reaches the target. If $|c_2| < 1$, the two signs of $\sin\theta_2$ produce two distinct elbow branches (elbow-down for $\theta_2 > 0$ and elbow-up for $\theta_2 < 0$). Expanding the forward equations in terms of $k_1 = L_1 + L_2\cos\theta_2$ and $k_2 = L_2\sin\theta_2$ gives

$$
\begin{aligned}
x &= k_1\cos\theta_1 - k_2\sin\theta_1 = r\cos(\theta_1 + \psi), \\
y &= k_1\sin\theta_1 + k_2\cos\theta_1 = r\sin(\theta_1 + \psi), \\
\psi &= \operatorname{atan2}(k_2, k_1) = \operatorname{atan2}(L_2\sin\theta_2,\, L_1 + L_2\cos\theta_2),
\end{aligned}
$$

where $r = \sqrt{k_1^2 + k_2^2} = \sqrt{x^2 + y^2}$. Subtracting $\psi$ from the target polar angle $\operatorname{atan2}(y, x)$ isolates $\theta_1$ uniquely for each branch:

$$
\theta_1 = \operatorname{atan2}(y, x) - \operatorname{atan2}(L_2\sin\theta_2,\, L_1 + L_2\cos\theta_2).
$$

For $L_1 = 0.4\,\mathrm{m}$, $L_2 = 0.3\,\mathrm{m}$, and target $(x, y) = (0.4, 0.3)\,\mathrm{m}$, we compute both branches explicitly and check them against forward kinematics:

$$
\begin{aligned}
r &= \sqrt{0.4^2 + 0.3^2} = 0.5\,\mathrm{m}, \qquad
\cos\theta_2 = \frac{0.5^2 - 0.4^2 - 0.3^2}{2(0.4)(0.3)} = \frac{0}{0.24} = 0 \implies \theta_2 = \pm 90^\circ, \\
\text{Branch 1 } (\theta_2 = +90^\circ): &\quad
\theta_1 = \operatorname{atan2}(0.3, 0.4) - \operatorname{atan2}(0.3, 0.4) = 36.87^\circ - 36.87^\circ = 0^\circ, \\
\text{Branch 2 } (\theta_2 = -90^\circ): &\quad
\theta_1 = \operatorname{atan2}(0.3, 0.4) - \operatorname{atan2}(-0.3, 0.4) = 36.87^\circ - (-36.87^\circ) \approx 73.74^\circ.
\end{aligned}
$$

Substituting either pair back into the forward equations confirms the shared endpoint:

$$
\begin{aligned}
(0^\circ,\, +90^\circ): &\quad
x = 0.4\cos 0^\circ + 0.3\cos 90^\circ = 0.4\,\mathrm{m}, \quad
y = 0.4\sin 0^\circ + 0.3\sin 90^\circ = 0.3\,\mathrm{m}, \\
(73.74^\circ,\, -90^\circ): &\quad
x = 0.4\cos 73.74^\circ + 0.3\cos(-16.26^\circ) = 0.112 + 0.288 = 0.4\,\mathrm{m}, \\
&\quad y = 0.4\sin 73.74^\circ + 0.3\sin(-16.26^\circ) = 0.384 - 0.084 = 0.3\,\mathrm{m}.
\end{aligned}
$$

These are two different arm postures, not two different target points.

## Boundary singularities and joint limits

At $\theta_2 = 0$ the links are fully extended ($r = L_1 + L_2$); at $\theta_2 = \pi$ they are fully folded ($r = |L_1 - L_2|$). Differentiating $(x, y)$ with respect to $(\theta_1, \theta_2)$ gives the planar position Jacobian $J(\theta_1, \theta_2)$ whose determinant is

$$
\det J(\theta_1, \theta_2) = L_1 L_2 \sin\theta_2.
$$

At these collinear boundary cases $\sin\theta_2 = 0$, so $\det J = 0$ and the Jacobian loses rank: small radial endpoint motions cannot be produced by a finite first-order joint-rate solution. The later Jacobian lesson develops the velocity and conditioning consequences. A branch can also be geometrically valid but violate a joint limit, so list all mechanical travel limits and obstacle constraints before choosing a solution.

## Verify every candidate

For an inverse solution, check the arccosine argument $c_2 \in [-1, 1]$, compute each distinct branch, enforce joint limits, and substitute every surviving candidate back into the forward kinematics. Use tolerances appropriate to the units rather than comparing rounded display values. The calculations here use constructed link lengths and coordinates; they establish no particular robot's accuracy, collision clearance, dynamics, or safe operation.
