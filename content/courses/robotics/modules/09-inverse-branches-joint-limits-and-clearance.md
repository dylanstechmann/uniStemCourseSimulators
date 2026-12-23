# Inverse branches, joint limits and clearance

**Status:** original formative instruction with substantial AI assistance. Every arm, target, obstacle and limit is synthetic. This lesson separates an algebraic inverse-kinematics solution from a feasible configuration and a feasible path. It describes a paper model, not a validated motion planner.

## Learning objectives

1. Recover both planar inverse branches and verify their forward positions.
2. Apply stated joint limits and branch-continuity criteria without inventing redundancy.
3. Distinguish endpoint reachability from whole-link and swept-path clearance.

## Begin with geometric reachability

For a planar two-link arm with link lengths $L_1, L_2 > 0$ and target $(x, y)$ at radius $r = \sqrt{x^2 + y^2}$, an ideal unrestricted arm reaches the closed annulus $|L_1 - L_2| \le r \le L_1 + L_2$. The elbow cosine and both inverse branches are given by

$$
\begin{aligned}
c_2 &= \frac{r^2 - L_1^2 - L_2^2}{2L_1L_2}, \qquad c_2 \in [-1, 1], \\
q_2^{(\pm)} &= \operatorname{atan2}\!\left(\pm\sqrt{1 - c_2^2},\, c_2\right), \\
q_1^{(\pm)} &= \operatorname{atan2}(y, x) - \operatorname{atan2}\!\left(L_2\sin q_2^{(\pm)},\, L_1 + L_2\cos q_2^{(\pm)}\right).
\end{aligned}
$$

If $c_2$ lies strictly outside $[-1, 1]$, no real elbow angle reaches the target under the declared geometry. A numerical roundoff policy may clamp a boundary value only within floating-point tolerance (e.g., $1 + 10^{-12}$), never converting a genuinely unreachable target (such as $r = 0.60\,\mathrm{m}$ when $L_1 + L_2 = 0.50\,\mathrm{m}$, where $c_2 > 1$) into a fake solution.

Angles require consistent wrapping and physical travel conventions: a joint restricted by hard stops cannot wrap freely by $\pm 2\pi$ merely because trigonometric functions are periodic. Always verify every candidate branch by substituting back into forward kinematics:

$$
\left\|
\begin{bmatrix} L_1\cos q_1 + L_2\cos(q_1 + q_2) \\ L_1\sin q_1 + L_2\sin(q_1 + q_2) \end{bmatrix}
-
\begin{bmatrix} x \\ y \end{bmatrix}
\right\|_2 \le \varepsilon_{\mathrm{pos}}.
$$

This forward residual check catches sign, branch, and degree/radian errors in the same frame and units, although endpoint accuracy alone never establishes acceptable joint limits, link clearance, or dynamic feasibility.

## A two-joint position task is usually not redundant

By the rank–nullity theorem on the manipulator Jacobian $J(\mathbf{q}) \in \mathbb{R}^{m \times n}$ (where $n$ is the number of joints and $m$ is the task dimension), the local continuous self-motion dimension is

$$
\dim\bigl(\ker J(\mathbf{q})\bigr) = n - \operatorname{rank} J(\mathbf{q}).
$$

For a two-joint arm ($n = 2$) positioning two independent planar coordinates $(x, y)$ ($m = 2$) away from singularities, $\operatorname{rank} J = 2$ and $\dim(\ker J) = 0$. The two discrete elbow branches are **not** continuous kinematic redundancy: there is no continuous self-motion direction that holds the endpoint fixed while reconfiguring the elbow. By contrast, a three-joint planar arm ($n = 3$) controlling only $(x, y)$ ($m = 2$) has $3 - 2 = 1$ continuous nullspace direction wherever $\operatorname{rank} J = 2$; adding a third end-effector orientation task ($m = 3$) removes that redundancy again.

The preserved stall case mentions constrained redundancy as a general strategy. That applies only when extra usable degrees of freedom exist or the task dimension is relaxed. For a two-link position arm, feasible alternatives include changing the discrete branch, relocating the fixture, inserting an intermediate waypoint, slowing the trajectory, or relaxing task constraints—each requiring its own feasibility check.

## Joint limits reduce the geometric workspace

Every candidate branch must satisfy the declared mechanical box limits simultaneously:

$$
q_{1,\min} \le q_1 \le q_{1,\max}, \qquad q_{2,\min} \le q_2 \le q_{2,\max}.
$$

A target inside the geometric annulus can have two, one, or zero allowed branches once joint stops are applied. Along a moving path, choosing the locally closest branch independently at each sample without checking continuity can trigger a discontinuous jump across elbow branches. A branch-continuity score such as

$$
\Delta_{\mathrm{branch}}(\mathbf{q}, \mathbf{q}_{\mathrm{prev}}) = \sqrt{w_1(q_1 - q_{1,\mathrm{prev}})^2 + w_2(q_2 - q_{2,\mathrm{prev}})^2}, \qquad w_1, w_2 > 0,
$$

must be computed over unwrapped physical travel within $[q_{i,\min}, q_{i,\max}]$, never across a forbidden stop, and never in place of explicit collision, energy, or timing checks.

## The endpoint is only one part of the geometry

Represent each link as a capsule of radius $r_{\mathrm{link}} \ge 0$ around the line segment from joint center $\mathbf{a}$ to $\mathbf{b}$, and model a planar circular obstacle by center $\mathbf{c}$ and radius $r_{\mathrm{obs}} > 0$. Projecting $\mathbf{c}$ onto the segment gives the clamped parameter $u^*$, nearest point $\mathbf{p}^*$, and signed clearance $c$:

$$
\begin{aligned}
u^* &=
\begin{cases}
\operatorname{clamp}\!\left(\dfrac{(\mathbf{c} - \mathbf{a})\cdot(\mathbf{b} - \mathbf{a})}{\|\mathbf{b} - \mathbf{a}\|_2^2},\, 0,\, 1\right), & \|\mathbf{b} - \mathbf{a}\|_2 > 0, \\[8pt]
0, & \|\mathbf{b} - \mathbf{a}\|_2 = 0,
\end{cases} \\
\mathbf{p}^* &= \mathbf{a} + u^*(\mathbf{b} - \mathbf{a}), \\
c &= \|\mathbf{c} - \mathbf{p}^*\|_2 - r_{\mathrm{obs}} - r_{\mathrm{link}}.
\end{aligned}
$$

Handling $\|\mathbf{b} - \mathbf{a}\|_2 = 0$ explicitly prevents division by zero on a degenerate segment. Here $c < 0$ indicates geometric overlap, while $c > 0$ indicates separation under the nominal model—not a certified physical safety margin, because unmodeled tool shape, calibration offset, and obstacle uncertainty consume nominal clearance.

Checking only the tool tip misses collisions along the elbow or mid-link. Checking only the start and end poses misses collisions along the swept path. Joint-space interpolation and Cartesian-space interpolation trace different swept envelopes; finite samples can expose a violation, but cannot prove continuous clearance without an intervening motion bound.

## Worked example

Take equal links $L_1 = L_2 = 0.25\,\mathrm{m}$ and target $(x, y) = (0.25, 0.25)\,\mathrm{m}$ under joint limits $-30^\circ \le q_1 \le 60^\circ$ and $-120^\circ \le q_2 \le 120^\circ$:

$$
\begin{aligned}
r^2 &= 0.25^2 + 0.25^2 = 0.125\,\mathrm{m^2}, \qquad
c_2 = \frac{0.125 - 0.0625 - 0.0625}{2(0.25)(0.25)} = 0 \implies q_2 = \pm 90^\circ, \\
\text{Branch 1:} &\quad (q_1, q_2) = (0^\circ,\, +90^\circ) \quad \text{(within limits: allowed)}, \\
\text{Branch 2:} &\quad (q_1, q_2) = (+90^\circ,\, -90^\circ) \quad \text{(violates } q_1 \le 60^\circ\text{: rejected)}.
\end{aligned}
$$

Both branches reproduce $(0.25, 0.25)\,\mathrm{m}$, yet only $1$ branch is allowed—there are not two equivalent control choices. By contrast, a target at radius $r = 0.60\,\mathrm{m}$ gives $c_2 = (0.36 - 0.125)/0.125 = 1.88 > 1$, so neither branch exists.

For an independent clearance calculation, take a link segment from $\mathbf{a} = (0, 0)\,\mathrm{m}$ to $\mathbf{b} = (1, 0)\,\mathrm{m}$ and a circular obstacle at $\mathbf{c} = (0.5, 0.1)\,\mathrm{m}$ with radius $r_{\mathrm{obs}} = 0.05\,\mathrm{m}$:

$$
\begin{aligned}
u^* &= \frac{(0.5 - 0)(1) + (0.1 - 0)(0)}{1^2} = 0.5 \in [0, 1] \implies \mathbf{p}^* = (0.5, 0)\,\mathrm{m}, \\
\|\mathbf{c} - \mathbf{p}^*\|_2 &= 0.10\,\mathrm{m}, \\
r_{\mathrm{link}} = 0\,\mathrm{m}: &\quad c = 0.10 - 0.05 = 0.05\,\mathrm{m}, \\
r_{\mathrm{link}} = 0.02\,\mathrm{m}: &\quad c = 0.10 - 0.05 - 0.02 = 0.03\,\mathrm{m}.
\end{aligned}
$$

Adding finite link thickness removes $40\%$ of the nominal clearance, illustrating why zero-thickness stick figures are insufficient.

Finally, sweep the straight equal-link arm ($L_1 = L_2 = 0.25\,\mathrm{m}$, $q_2 = 0^\circ$) from $q_1 = 0^\circ$ (endpoint $(0.5, 0)\,\mathrm{m}$) to $q_1 = 90^\circ$ (endpoint $(0, 0.5)\,\mathrm{m}$). Comparing midpoints ($s = 0.5$) of joint interpolation versus straight-line Cartesian interpolation shows how markedly the swept curves differ:

$$
\begin{aligned}
\mathbf{p}_{\mathrm{joint}}(0.5) &=
\begin{bmatrix} 0.50\cos 45^\circ \\ 0.50\sin 45^\circ \end{bmatrix}
= \begin{bmatrix} 0.50/\sqrt{2} \\ 0.50/\sqrt{2} \end{bmatrix}
\approx \begin{bmatrix} 0.353553 \\ 0.353553 \end{bmatrix}\,\mathrm{m}, \\
\mathbf{p}_{\mathrm{Cart}}(0.5) &= \frac{1}{2}\begin{bmatrix} 0.5 \\ 0 \end{bmatrix} + \frac{1}{2}\begin{bmatrix} 0 \\ 0.5 \end{bmatrix}
= \begin{bmatrix} 0.25 \\ 0.25 \end{bmatrix}\,\mathrm{m}.
\end{aligned}
$$

Both paths share identical endpoints, yet their swept interiors diverge by more than $0.146\,\mathrm{m}$ at the midpoint.

## Common mistakes

Clamping an invalid cosine $|c_2| > 1$, considering only one elbow branch, assuming endpoint reach guarantees joint-limit feasibility, and checking clearance only at the tool tip all drop critical constraints. Calling two discrete inverse branches "redundancy" is another error. Clearance verified at discrete samples is evidence at those poses only, not a proof over the continuous swept motion.

## Limits of this lesson

The geometry omits three-dimensional shapes, contact mechanics, cable routing, and real motion planning. Numeric and choice items assess selected inverse and clearance checks without grading a planner implementation. Existing robotics links and the [Modern Robotics singularity supplement](https://modernrobotics.northwestern.edu/nu-gm-book-resource/5-3-singularities/) remain link-only context; no problems or figures are copied. Original instruction is CC BY 4.0. Qualified review, workload measurement, and any physical safety validation remain absent.
