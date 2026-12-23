# Whole-link clearance between sampled poses

The inverse-branch reading checks link-to-obstacle distance, and the time-scaling reading warns that finite samples can miss a collision. This foundation derives a conditional continuous lower bound on clearance from a joint-rate limit that holds throughout every interval. It also constructs an explicit counterexample whose start and end poses are clear while its interior overlaps an obstacle. The result is a mathematical statement about supplied geometry and bounds, not a validated protective function or permission to operate a machine.

## Bound every modeled link point

Parameterize every centerline material point on link $1$ and link $2$ by fixed material coordinate $s \in [0, 1]$ using unit vectors $\mathbf{e}(\theta) = (\cos\theta, \sin\theta)^\top$ and $\mathbf{e}^\perp(\theta) = (-\sin\theta, \cos\theta)^\top$:

$$
\begin{aligned}
\mathbf{p}_1(t; s) &= s L_1 \mathbf{e}\bigl(q_1(t)\bigr), \\
\mathbf{p}_2(t; s) &= L_1 \mathbf{e}\bigl(q_1(t)\bigr) + s L_2 \mathbf{e}\bigl(q_1(t) + q_2(t)\bigr), \qquad s \in [0, 1].
\end{aligned}
$$

Suppose global joint-rate bounds $|\dot{q}_1(t)| \le w_1$ and $|\dot{q}_2(t)| \le w_2$ hold continuously throughout the interval. Differentiating $\mathbf{p}_2(t; s)$ with respect to time and applying the triangle inequality bounds the speed of every centerline point on both links uniformly:

$$
\begin{aligned}
\dot{\mathbf{p}}_2(t; s) &= L_1 \dot{q}_1\,\mathbf{e}^\perp(q_1) + s L_2(\dot{q}_1 + \dot{q}_2)\,\mathbf{e}^\perp(q_1 + q_2), \\
\|\dot{\mathbf{p}}_2(t; s)\|_2 &\le L_1|\dot{q}_1| + s L_2\bigl(|\dot{q}_1| + |\dot{q}_2|\bigr)
\le L_1 w_1 + L_2(w_1 + w_2) \equiv V.
\end{aligned}
$$

The link-$1$ speed bound $s L_1 w_1 \le L_1 w_1 \le V$ is no larger, so $V = L_1 w_1 + L_2(w_1 + w_2)$ bounds every centerline point of the entire two-link arm simultaneously. For fixed-radius capsule links moving against fixed obstacles, centerline distance inherits this exact speed bound. Any end-effector tool extending beyond $L_2$ requires its own enclosure or additional reach term.

Crucially, the rate bounds $w_1, w_2$ must hold *continuously between samples*. Observing small speeds at discrete timestamps does not certify a global bound, and bounding only the tool tip need not bound interior elbow points in general multi-link chains. Joint limits and angle wrapping must use the same physical coordinates as the trajectory.

## From motion to clearance

Distance $d(\mathbf{x}, \mathcal{B}) = \inf_{\mathbf{b} \in \mathcal{B}} \|\mathbf{x} - \mathbf{b}\|_2$ from a point $\mathbf{x}$ to a fixed closed obstacle $\mathcal{B}$ is $1$-Lipschitz: $|d(\mathbf{x}, \mathcal{B}) - d(\mathbf{y}, \mathcal{B})| \le \|\mathbf{x} - \mathbf{y}\|_2$. Applying this bound at matched material coordinates $s \in [0, 1]$ and taking the minimum over both links shows that the signed capsule clearance $c(t) = \min_{\text{links}} d(\mathbf{p}(t; s), \mathcal{B}) - r_{\mathrm{obs}} - r_{\mathrm{link}}$ is $V$-Lipschitz in time:

$$
\bigl|c(t) - c(t_k)\bigr| \le \sup_{s} \|\mathbf{p}(t; s) - \mathbf{p}(t_k; s)\|_2 \le V\,|t - t_k|.
$$

Let the checked time grid $t_0 < t_1 < \dots < t_M$ include both trajectory endpoints with maximum step $\Delta = \max_k (t_{k+1} - t_k)$. Every time $t \in [t_0, t_M]$ lies within $\Delta/2$ of its nearest checked sample $t_k$. Letting $c_{\min} = \min_k c(t_k)$ and subtracting a deterministic geometric/localization error allowance $\delta \ge 0$ gives the conditional continuous lower bound and strict grid-spacing threshold:

$$
\begin{aligned}
c(t) &\ge c_{\min} - \frac{V\Delta}{2} - \delta \qquad \forall\, t \in [t_0, t_M], \\
c_{\min} - \frac{V\Delta}{2} - \delta > 0 &\quad \Longleftrightarrow \quad \Delta < \frac{2(c_{\min} - \delta)}{V}.
\end{aligned}
$$

A strictly positive right-hand side certifies continuous separation for the declared model under those bounds. A nonpositive lower bound ($\le 0$) is inconclusive—it fails to prove strict separation, without proving that a collision occurred. One standard deviation is not automatically a deterministic allowance $\delta$.

## Worked certificate and distinct rehearsal

For the worked arm, take $L_1 = 0.4\,\mathrm{m}$, $L_2 = 0.3\,\mathrm{m}$, $w_1 = 0.5\,\mathrm{rad/s}$, $w_2 = 0.8\,\mathrm{rad/s}$, maximum grid gap $\Delta = 0.1\,\mathrm{s}$, minimum sampled clearance $c_{\min} = 0.06\,\mathrm{m}$, and deterministic error allowance $\delta = 0.01\,\mathrm{m}$:

$$
\begin{aligned}
V &= L_1 w_1 + L_2(w_1 + w_2) = (0.4)(0.5) + (0.3)(0.5 + 0.8) = 0.20 + 0.39 = 0.59\,\mathrm{m/s}, \\
c_{\mathrm{lower}} &= 0.06 - \frac{(0.59)(0.1)}{2} - 0.01 = 0.06 - 0.0295 - 0.01 = 0.0205\,\mathrm{m} > 0, \\
\Delta_{\mathrm{thresh}} &= \frac{2(0.06 - 0.01)}{0.59} = \frac{0.10}{0.59} \approx 0.16949153\,\mathrm{s}.
\end{aligned}
$$

The maximum time gap must stay strictly below $0.16949153\,\mathrm{s}$ to certify positive continuous separation with those other inputs.

For the distinct rehearsal, set $L_1 = 0.3\,\mathrm{m}$, $L_2 = 0.2\,\mathrm{m}$, $w_1 = 0.4\,\mathrm{rad/s}$, $w_2 = 0.6\,\mathrm{rad/s}$, $\Delta = 0.2\,\mathrm{s}$, $c_{\min} = 0.05\,\mathrm{m}$, and $\delta = 0.005\,\mathrm{m}$:

$$
\begin{aligned}
V &= (0.3)(0.4) + (0.2)(0.4 + 0.6) = 0.12 + 0.20 = 0.32\,\mathrm{m/s}, \\
\frac{V\Delta}{2} &= \frac{(0.32)(0.2)}{2} = 0.032\,\mathrm{m}, \\
c_{\mathrm{lower}} &= 0.05 - 0.032 - 0.005 = 0.013\,\mathrm{m} > 0, \\
\Delta_{\mathrm{thresh}} &= \frac{2(0.05 - 0.005)}{0.32} = \frac{0.09}{0.32} = 0.28125\,\mathrm{s}.
\end{aligned}
$$

## Clear endpoints can conceal overlap

Construct an explicit counterexample with equal links $L_1 = L_2 = 0.25\,\mathrm{m}$ held straight ($q_2 = 0$) as $q_1$ sweeps continuously from $0$ to $\pi/2$. Place a circular obstacle at $\mathbf{c} = (0.25, 0.25)\,\mathrm{m}$ with $r_{\mathrm{obs}} = 0.03\,\mathrm{m}$ and link capsule radius $r_{\mathrm{link}} = 0.01\,\mathrm{m}$ ($r_{\mathrm{obs}} + r_{\mathrm{link}} = 0.04\,\mathrm{m}$):

$$
\begin{aligned}
q_1 = 0\ (\text{along }+x): &\quad d = 0.25\,\mathrm{m} \implies c(0) = 0.25 - 0.03 - 0.01 = +0.21\,\mathrm{m}, \\
q_1 = \frac{\pi}{2}\ (\text{along }+y): &\quad d = 0.25\,\mathrm{m} \implies c\!\left(\frac{\pi}{2}\right) = 0.25 - 0.03 - 0.01 = +0.21\,\mathrm{m}, \\
q_1 = \frac{\pi}{4}\ (\text{through }\mathbf{c}): &\quad \mathbf{p}_2\!\left(\frac{\pi}{4};\, \sqrt{2} - 1\right) = (0.25, 0.25)\,\mathrm{m} \implies d = 0,\; c\!\left(\frac{\pi}{4}\right) = -0.04\,\mathrm{m}.
\end{aligned}
$$

At $q_1 = \pi/4$, the obstacle center lies directly on the second-link segment at radius $\sqrt{0.25^2 + 0.25^2} = 0.25\sqrt{2} \approx 0.3536\,\mathrm{m} \in [0.25, 0.50]\,\mathrm{m}$, giving signed overlap $-0.04\,\mathrm{m}$ even though both whole-link endpoints have $+0.21\,\mathrm{m}$ clearance. Slowing the same geometric sweep cannot remove the overlap, though refining the grid exposes it.

## Convert a stated angular bound carefully

Because the chord length of a unit circle satisfies $\|\mathbf{e}(\theta + \epsilon) - \mathbf{e}(\theta)\|_2 = 2\bigl|\sin(\epsilon/2)\bigr| \le |\epsilon|$ for every real angle error $\epsilon$, deterministic joint-angle bounds $|\delta q_1| \le d_1$ and $|\delta q_2| \le d_2$ (in radians) induce a whole-link position error bound for every $s \in [0, 1]$:

$$
\begin{aligned}
\|\Delta \mathbf{p}_2(s)\|_2
&\le L_1\|\mathbf{e}(q_1 + \delta q_1) - \mathbf{e}(q_1)\|_2
  + s L_2\|\mathbf{e}(q_1 + q_2 + \delta q_1 + \delta q_2) - \mathbf{e}(q_1 + q_2)\|_2 \\
&\le L_1 d_1 + L_2(d_1 + d_2) = (L_1 + L_2)\,d_1 + L_2\,d_2 \equiv \delta_{\mathrm{geom}}.
\end{aligned}
$$

This deterministic bound requires no Gaussian assumption and avoids treating a statistical standard uncertainty as a hard worst-case limit. Substituting the rehearsal angle bounds $d_1 = 0.01\,\mathrm{rad}$ and $d_2 = 0.02\,\mathrm{rad}$ (with $L_1 = 0.3\,\mathrm{m}$, $L_2 = 0.2\,\mathrm{m}$) replaces the earlier $\delta = 0.005\,\mathrm{m}$ allowance:

$$
\begin{aligned}
\delta_{\mathrm{geom}} &= (0.3 + 0.2)(0.01) + (0.2)(0.02) = 0.005 + 0.004 = 0.009\,\mathrm{m}, \\
c_{\mathrm{lower,new}} &= 0.05 - 0.032 - 0.009 = 0.009\,\mathrm{m}.
\end{aligned}
$$

Do not sum both $\delta = 0.005\,\mathrm{m}$ and $\delta_{\mathrm{geom}} = 0.009\,\mathrm{m}$ unless they represent distinct, separately justified error sources. Unbounded calibration uncertainty leaves only a conditional numerical margin, not a deterministic physical proof.

## Retain the proof inputs

A complete clearance report must record the link and obstacle geometry, the clamped segment-distance routine (including zero-length degeneracy), the global rate bounds $w_1, w_2$, the largest grid gap $\Delta$, every sampled clearance, and the provenance of $\delta$. [Modern Robotics 10.2.1 C-Space Obstacles](https://modernrobotics.northwestern.edu/nu-gm-book-resource/10-2-c-space-obstacles/) supplies link-only geometry/planning context; the bound and counterexample here are original and AI-assisted. No source shape, figure, path, or code is imported. General planning, moving obstacles, deformation, and physical safety validation remain open; the package stays partial and unreviewed.
