# Infinite-Horizon & Discrete-Time LQR: CARE, DARE, Return Difference Inequality & 60° Phase Margins

## Learning aims

Although solving the general nonlinear HJB PDE across high-dimensional robot state spaces is computationally hopeless, specializing to linear dynamics and quadratic state/control penalties produces one of the crown jewels of modern engineering: the **Linear–Quadratic Regulator (LQR)**. Not only does LQR reduce the infinite-dimensional HJB equation to a compact, reliably solvable matrix algebraic equation—the **Continuous Algebraic Riccati Equation (CARE)** in continuous time and **Discrete Algebraic Riccati Equation (DARE)** in discrete time—it also automatically handles multi-input multi-output (MIMO) coupled axes while delivering extraordinary closed-loop robustness guarantees.

Unlike classical pole placement (where picking aggressive closed-loop eigenvalues can accidentally create razor-thin $5^\circ$ phase margins and catastrophic sensitivity peaks), every continuous-time full-state LQR controller with diagonal positive control penalty $R$ satisfies the **Kalman Return Difference Inequality**, guaranteeing at least **$60^\circ$ of phase margin**, **infinite upward gain margin**, and **downward gain reduction margin down to $0.5$ ($-6.02\ \mathrm{dB}$)** simultaneously across every input channel! Yet that famous guarantee carries two sharp boundary conditions that senior roboticists must respect: it holds only under **continuous-time** full-state feedback, eroding both under **finite sampling periods $T_s$ in discrete DARE** and—far more dramatically—when state feedback is replaced by an **LQG observer** (Lesson 5).

## Continuous and discrete quadratic regulation

For an LTI plant $\dot{x} = A x + B u$ with symmetric positive-semidefinite state penalty $Q = Q^\top \succeq 0$ and symmetric positive-definite control penalty $R = R^\top \succ 0$, infinite-horizon continuous-time LQR minimizes:

$$
J = \int_0^\infty \bigl(x^\top Q x + u^\top R u\bigr)\,dt.
$$

Substituting the quadratic value-function ansatz $V(x) = x^\top P x$ (with $P = P^\top \succeq 0$) into the steady-state HJB equation $0 = \min_u [x^\top Q x + u^\top R u + 2 x^\top P (A x + B u)]$ yields the unique minimizing linear state-feedback law:

$$
u^*(x) = -R^{-1} B^\top P x \equiv -K x,
$$

and substituting $u^* = -K x$ back into HJB yields the **Continuous Algebraic Riccati Equation (CARE)**:

$$
A^\top P + P A + Q - P B R^{-1} B^\top P = 0.
$$

Under the minimal structural assumptions that $(A, B)$ is **stabilizable** and $(A, Q^{1/2})$ is **detectable** (checked via Lesson 1's PBH tests), CARE admits a unique symmetric positive-semidefinite stabilizing solution $P$, guaranteeing that $A_{\mathrm{cl}} = A - B K$ is strictly Hurwitz!

In digital embedded control at sampling period $T_s$, discrete-time dynamics $x_{k+1} = A_d x_k + B_d u_k$ minimizing $J_d = \sum_{k=0}^\infty (x_k^\top Q x_k + u_k^\top R u_k)$ yield the **Discrete Algebraic Riccati Equation (DARE)** and optimal discrete gain $K_d$:

$$
P = Q + A_d^\top P A_d - A_d^\top P B_d\bigl(R + B_d^\top P B_d\bigr)^{-1} B_d^\top P A_d, \qquad K_d = \bigl(R + B_d^\top P B_d\bigr)^{-1} B_d^\top P A_d.
$$

To choose physically meaningful starting weights across heterogeneous state units (radians, meters per second, newton-meters), **Bryson's scaling rule** normalizes diagonal entries by inverse squared maximum acceptable excursions:

$$
Q_{ii} = \frac{1}{x_{i,\max}^2}, \qquad R_{jj} = \frac{1}{u_{j,\max}^2},
$$

rendering every term in $x^\top Q x + u^\top R u$ cleanly dimensionless before fine-tuning bandwidth versus actuator effort.

## Derivation: closed-form Riccati solutions and the Kalman Return Difference Inequality

### 1. Scalar CARE, double-integrator LQR, and scalar DARE

For an unstable scalar mode $\dot{x} = a x + b u$ ($b \ne 0$, $q > 0$, $r > 0$), CARE becomes the quadratic equation $(b^2 / r) P^2 - 2 a P - q = 0$. Taking the unique positive root gives:

$$
P = \frac{r}{b^2}\left(a + \sqrt{a^2 + \frac{b^2 q}{r}}\right), \qquad K = \frac{b P}{r} = \frac{1}{b}\left(a + \sqrt{a^2 + \frac{b^2 q}{r}}\right), \qquad \lambda_{\mathrm{cl}} = a - b K = -\sqrt{a^2 + \frac{b^2 q}{r}}.
$$

Notice that when $a = 0, b = 1$ (a pure velocity integrator), $K = \sqrt{q / r}$ scales cleanly as $r^{-1/2}$! For a unit-mass double-integrator robot axis ($\ddot{p} = u$, $A = [[0, 1], [0, 0]]$, $B = [0, 1]^\top$, $Q = \mathrm{diag}(q_1, q_2)$, scalar $R$), expanding the $2 \times 2$ CARE $A^\top P + P A + Q - P B R^{-1} B^\top P = 0$ componentwise gives $P_{12}^2 / R = q_1$ and $2 P_{12} + q_2 - P_{22}^2 / R = 0$, immediately producing exact optimal position and velocity gains:

$$
k_1 = \frac{P_{12}}{R} = \sqrt{\frac{q_1}{R}}, \qquad k_2 = \frac{P_{22}}{R} = \sqrt{2 k_1 + \frac{q_2}{R}}.
$$

Even with zero velocity penalty ($q_2 = 0$), LQR automatically sets $k_2 = \sqrt{2 k_1}$, achieving an exact Butterworth damping ratio $\zeta = \sqrt{2} / 2 = 0.707$!

In discrete time for a scalar integrator $x_{k+1} = x_k + u_k$ ($a_d = 1, b_d = 1$) with weights $(q, r)$, DARE simplifies to:

$$
P = q + P - \frac{P^2}{r + P} \implies P^2 - q P - q r = 0 \implies P = \frac{q + \sqrt{q^2 + 4 q r}}{2}, \qquad K_d = \frac{P}{r + P}.
$$

### 2. Proof of the Kalman Return Difference Inequality and $60^\circ$ phase margins

Add and subtract $s P$ inside CARE using $s = j\omega$ and $s^* = -j\omega$:

$$
(-j\omega I - A^\top) P + P (j\omega I - A) + P B R^{-1} B^\top P = Q.
$$

Pre-multiply by $B^\top (-j\omega I - A^\top)^{-1}$ and post-multiply by $(j\omega I - A)^{-1} B$, letting $\Phi(s) \equiv (s I - A)^{-1}$ and recognizing the open-loop return ratio $L(s) \equiv K \Phi(s) B = R^{-1} B^\top \Phi(s) B$:

$$
L(-j\omega)^\top R + R L(j\omega) + L(-j\omega)^\top R L(j\omega) = B^\top \Phi(-j\omega)^\top Q \Phi(j\omega) B \succeq 0.
$$

Adding $R$ to both sides factors the left-hand side cleanly into the **Kalman Return Difference Inequality**:

$$
\bigl(I + L(-j\omega)\bigr)^\top R\,\bigl(I + L(j\omega)\bigr) = R + B^\top \Phi(-j\omega)^\top Q \Phi(j\omega) B \succeq R.
$$

For single-input systems (or diagonal $R > 0$), dividing by $R$ yields the iconic frequency-domain exclusion bound:

$$
\bigl|1 + L(j\omega)\bigr| \ge 1 \qquad \forall \omega \in \mathbb{R}.
$$

Geometrically, the Nyquist locus of $L(j\omega)$ can **never enter the open unit disk centered at $(-1, 0)$**! Three remarkable consequences follow immediately:
1. **Peak sensitivity ceiling:** $\|S\|_\infty = \sup_\omega |1 + L(j\omega)|^{-1} \le 1.00$ ($0\ \mathrm{dB}$), banning resonant disturbance amplification.
2. **Guaranteed gain margin $[0.5, \infty)$:** Because the real axis inside the unit disk covers $(-2, 0)$, scaling loop gain upward by any factor $\alpha \ge 1$ never touches $-1$, and scaling downward stays stable all the way down to $\alpha > 0.5$ ($-6.02\ \mathrm{dB}$).
3. **Guaranteed phase margin $\ge 60^\circ$:** The unit gain circle $|L(j\omega)| = 1$ intersects the exclusion circle $|1 + L(j\omega)| = 1$ at angles $\pm 120^\circ$ (equilateral triangle of side $1$), guaranteeing phase margin at least $180^\circ - 120^\circ = 60^\circ$!

## Fully worked example

Reproduce five LQR calculations and one frequency/gain sweep matching our Module 3 practice bank:

1. **Unstable scalar CARE ($a = 3.00\ \mathrm{s^{-1}}$, $b = 1.00$, $q = 16.0$, $r = 1.00$):**
   $$
   P = \frac{1.00}{1.00}\left(3.00 + \sqrt{3.00^2 + 16.0}\right) = 3.00 + 5.00 = 8.00, \qquad K = 8.00\ \mathrm{s^{-1}}, \qquad \lambda_{\mathrm{cl}} = 3.00 - 8.00 = -5.00\ \mathrm{s^{-1}}.
   $$
   (For $a = 4.00$, $b = 2.00$, $q = 9.00$, $r = 4.00$, $b^2 / r = 1.00$ gives $P = 4.00 + \sqrt{16.0 + 9.00} = 9.00$ and $K = 4.50$.)

2. **Double-integrator velocity gain ($q_1 = 16.0$, $q_2 = 1.00$, $R = 1.00$):**
   Position gain is $k_1 = \sqrt{16.0 / 1.00} = 4.00\ \mathrm{s^{-2}}$, giving velocity gain:
   $$
   k_2 = \sqrt{2(4.00) + \frac{1.00}{1.00}} = \sqrt{9.00} = 3.00\ \mathrm{s^{-1}}.
   $$

3. **Scalar discrete DARE ($a_d = 1, b_d = 1, q = 3.00, r = 6.00$):**
   $P^2 - 3 P - 18 = (P - 6)(P + 3) = 0 \implies P = 6.00$, yielding discrete feedback gain:
   $$
   K_d = \frac{6.00}{6.00 + 6.00} = 0.500 \implies z_{\mathrm{cl}} = 1 - 0.500 = 0.500.
   $$

4. **Bryson's scaling ratio ($x_{\max} = 0.200\ \mathrm{rad}$, $u_{\max} = 12.0\ \mathrm{N\cdot m}$):**
   $$
   \frac{q_1}{r} = \left(\frac{u_{\max}}{x_{\max}}\right)^2 = \left(\frac{12.0}{0.200}\right)^2 = 3600.
   $$

5. **Return-difference check and $K(r)$ trade-off curve:**
   For integrator LQR ($a = 0, b = 1, q = 16.0$), varying control penalty across $r \in \{1.0, 4.0, 16.0\}$ traces $K = \sqrt{16.0 / r} = 4.00,\; 2.00,\; 1.00\ \mathrm{s^{-1}}$. At $K = 4.00\ \mathrm{rad/s}$ and crossover $\omega = 4.00\ \mathrm{rad/s}$:
   $$
   \bigl|1 + L(j 4.00)\bigr| = \left|1 + \frac{4.00}{j 4.00}\right| = |1 - j| = \sqrt{2} = 1.414 \ge 1.
   $$

## Regimes and model breakdown

Four boundaries separate idealized CARE LQR from physical robot hardware:
- **Discrete-time DARE margin shrinkage:** In discrete time, the term $B_d^\top P B_d$ alters the unit-circle return-difference disk, eliminating infinite upward gain margin and eroding phase margin whenever crossover approaches $\pi / (5 T_s)$.
- **Loss of margins under state estimation (LQG):** Replacing true full state $x(t)$ with a Kalman filter estimate $\hat{x}(t)$ breaks the Kalman Return Difference Inequality entirely—the focus of Doyle's famous warning in Lesson 5!
- **Actuator torque saturation:** Linear feedback $u = -K x$ ignores hard torque limits $|u| \le u_{\max}$; large initial errors saturate drives and degrade damping unless constrained MPC (Lesson 8) or anti-windup (Lesson 12) is added.
- **Unmodeled high-frequency flexibility:** Driving $R \to 0$ ("cheap control") pushes crossover into unmodeled joint/link elastic resonances, destabilizing real arms despite nominal $60^\circ$ rigid-body margins.

All state-space models, numerical parameters, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
