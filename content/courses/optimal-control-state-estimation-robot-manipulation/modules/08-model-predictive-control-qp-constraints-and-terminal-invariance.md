# Model Predictive Control (MPC): Receding-Horizon QP Formulation, Box/Rate Constraints & Terminal Invariance Stability

## Learning aims

Full-state LQR delivers closed-loop elegance at microsecond runtime yet blindly commands illegal torques above $|u| > u_{\max}$ and ignores joint limits, workspace walls, and contact friction cones. Offline nonlinear trajectory optimization respects every constraint yet cannot react instantaneously to unexpected external bumps or payload shifts. **Model Predictive Control (MPC)** bridges both worlds: at every discrete control tick $k$, the controller measures live state $x_k$, solves a finite-horizon constrained optimization over the next $N$ steps, executes **only the first optimal control action** $u_0^*$, shifts the horizon forward one tick, and re-solves at $k + 1$ (**receding-horizon feedback**).

Designing industrial-grade robotic MPC goes well beyond feeding matrices to a Quadratic Programming (QP) library. Engineers must choose between **condensed (dense)** $O(N^3 m^3)$ and **sparse banded** $O(N (n + m)^3)$ formulations to beat millisecond RTOS deadlines, pair **hard actuator box and slew-rate constraints** with **soft slack-penalized state constraints** so external collisions never crash the QP with infeasibility, and—most critically—prevent short-horizon myopic instability by appending the infinite-horizon DARE **terminal cost** $x_N^\top P_f x_N$ and a **positively invariant terminal set** $\mathcal{X}_f$ that rigorously prove **recursive feasibility** and **Lyapunov closed-loop stability**.

## Linear-quadratic receding-horizon MPC formulation

Given discrete linear dynamics $x_{j+1|k} = A x_{j|k} + B u_{j|k}$ initialized at live state $x_{0|k} = x_k$, linear-quadratic MPC solves the finite-horizon constrained convex QP at every step $k$:

$$
V_N^*(x_k) = \min_{u_{0|k},\dots,u_{N-1|k}} \left[ x_{N|k}^\top P_f x_{N|k} + \sum_{j=0}^{N-1} \bigl(x_{j|k}^\top Q x_{j|k} + u_{j|k}^\top R u_{j|k}\bigr) \right],
$$

subject to dynamics $x_{j+1|k} = A x_{j|k} + B u_{j|k}$, hard actuator box and slew-rate bounds, soft state bounds, and terminal membership:

$$
u_{\min} \le u_{j|k} \le u_{\max}, \qquad |u_{j|k} - u_{j-1|k}| \le \Delta u_{\max}, \qquad x_{j|k} \in \mathcal{X}_{\mathrm{soft}}, \qquad x_{N|k} \in \mathcal{X}_f.
$$

When $Q \succeq 0$, $P_f \succeq 0$, $R \succ 0$, and all constraint sets are convex polyhedra, the Hessian of the QP is strictly positive definite, guaranteeing a **unique global minimum** solvable deterministically via active-set or ADMM/OSQP splitting!

## Derivation: one-step QP solution, condensed vs. sparse scaling, and terminal-invariance Lyapunov proof

### 1. Closed-form one-step scalar MPC QP and slew-rate clamping

Consider a one-step scalar regulator ($N = 1$, $P_f = q$) minimizing $J(u) = q(a x_0 + b u)^2 + r u^2$ subject to box bound $|u| \le u_{\max}$ and slew-rate bound $|u - u_{-1}| \le \Delta u_{\max}$. Setting $dJ / du = 0$ yields the unconstrained minimizer:

$$
2 q b (a x_0 + b u) + 2 r u = 0 \implies u_{\mathrm{unc}} = -\frac{q\,a\,b}{q\,b^2 + r}\,x_0.
$$

Because $J(u)$ is strictly convex quadratic in scalar $u$, the exact constrained QP optimum is simply the Euclidean projection of $u_{\mathrm{unc}}$ onto the intersection of box and slew-rate intervals:

$$
u_0^* = \mathrm{clip}\!\Bigl(u_{\mathrm{unc}},\; \max\bigl(-u_{\max},\, u_{-1} - \Delta u_{\max}\bigr),\; \min\bigl(+u_{\max},\, u_{-1} + \Delta u_{\max}\bigr)\Bigr).
$$

Notice that when $|u_{k} - u_{k-1}| \le \Delta u_{\max}$ is active, rate limiting protects gearbox teeth and power electronics from sudden step shocks, while hard actuator bounds are always physically enforceable. In contrast, state constraints (joint angles, workspace walls) must be **softened** via nonnegative slack variables $\epsilon_j \ge 0$ (e.g., $x_{j|k} \le x_{\max} + \epsilon_j$, adding heavy exact penalty $\rho_1 \epsilon_j + \rho_2 \epsilon_j^2$ to $J$): if an unexpected disturbance bumps $x_k$ $1\ \mathrm{mm}$ past $x_{\max}$, a hard state-constrained QP returns `INFEASIBLE` and halts the robot, whereas a soft-constrained QP smoothly pulls $x_k$ back inside!

### 2. Condensed (dense) versus sparse banded QP complexity

Substituting $x_{j|k} = A^j x_k + \sum_{i=0}^{j-1} A^{j-1-i} B u_{i|k}$ eliminates all state variables, leaving a **condensed dense QP** in $N m$ control variables whose Cholesky factorization scales **cubically** in horizon $N$: $O(N^3 m^3)$! Doubling horizon $N$ from $10$ to $20$ multiplies dense factorization work by $(20 / 10)^3 = 8\times$. Retaining both states and controls as variables preserves the stagewise Markov block-tridiagonal structure; solving its KKT system via **sparse banded Riccati recursion** scales strictly **linearly** in horizon: $O(N (n + m)^3)$—so doubling $N$ only doubles solve time (verified empirically in Lesson 13 Lab 2)!

### 3. Recursive feasibility and Lyapunov stability via terminal invariance

Why can short-horizon MPC go unstable even when the open-loop QP succeeds at $t = 0$? Without terminal guidance, a myopic controller accelerates aggressively toward a target and discovers too late that braking within $|u| \le u_{\max}$ is impossible (**loss of recursive feasibility**, demonstrated in Lesson 13 row `H6`!). **Dual-mode terminal-invariant MPC** solves this rigorously with three design ingredients:
1. Choose terminal feedback gain $K_f$ as the infinite-horizon DARE LQR gain and terminal weight $P_f$ as the DARE solution satisfying $P_f = Q + K_f^\top R K_f + (A - B K_f)^\top P_f (A - B K_f)$;
2. Construct a **positively invariant terminal set** $\mathcal{X}_f$ around the origin such that whenever $x \in \mathcal{X}_f$, the terminal LQR law stays strictly feasible ($-K_f x \in \mathcal{U}$) AND keeps the next state inside ($ (A - B K_f) x \in \mathcal{X}_f$). For a contracting scalar loop ($|a_{\mathrm{cl}}| < 1$) with $|u| \le u_{\max}$, this invariant radius is simply $x_{f,\max} = u_{\max} / K_f$;
3. Enforce $x_{N|k} \in \mathcal{X}_f$.

**Proof of recursive feasibility and Lyapunov stability:** Suppose $U_k^* = (u_{0|k}^*, \dots, u_{N-1|k}^*)$ is optimal at step $k$ with optimal cost $V_N^*(x_k)$. At step $k + 1$ ($x_{k+1} = A x_k + B u_{0|k}^*$), construct the candidate **shifted tail** $\tilde{U}_{k+1} = (u_{1|k}^*, \dots, u_{N-1|k}^*,\, -K_f x_{N|k}^*)$. Because $x_{N|k}^* \in \mathcal{X}_f$, the appended control $-K_f x_{N|k}^*$ satisfies all input bounds and maps $x_{N+1|k+1} \in \mathcal{X}_f$, proving **recursive feasibility** for all $k \ge 0$! Evaluating the candidate cost and applying the DARE identity immediately proves strict **Lyapunov descent**:

$$
V_N^*(x_{k+1}) \le J(x_{k+1}, \tilde{U}_{k+1}) = V_N^*(x_k) - \ell\bigl(x_k, u_{0|k}^*\bigr) \implies V_N^*(x_k) - V_N^*(x_{k+1}) \ge x_k^\top Q x_k + (u_{0|k}^*)^\top R u_{0|k}^*.
$$

Hence $V_N^*(x_k)$ decreases monotonically to zero and $x_k \to 0$ asymptotically!

## Fully worked example

Verify five MPC calculations matching our Module 8 practice bank:

1. **One-step scalar MPC QP ($a = 1.00$, $b = 1.00$, $q = 4.00$, $r = 1.00$, $x_0 = 2.00\ \mathrm{rad}$, $|u| \le 3.00\ \mathrm{N\cdot m}$):**
   $$
   u_{\mathrm{unc}} = -\frac{(4.00)(1.00)(1.00)(2.00)}{4.00(1.00)^2 + 1.00} = -\frac{8.00}{5.00} = -1.60\ \mathrm{N\cdot m} \implies |u_0^*| = 1.60\ \mathrm{N\cdot m}.
   $$
   (For $b = 2.00$, $q = 3.00$, $r = 4.00$, $|u_0^*| = (3 \times 2 \times 2) / (12 + 4) = 0.750\ \mathrm{N\cdot m}$.)

2. **Active slew-rate clamping ($u_{k-1} = 2.50\ \mathrm{N\cdot m}$, $\Delta u_{\max} = 1.20\ \mathrm{N\cdot m}$, $|u| \le 8.00\ \mathrm{N\cdot m}$, $u_{\mathrm{unc}} = 5.40\ \mathrm{N\cdot m}$):**
   The rate interval $[2.50 - 1.20,\; 2.50 + 1.20] = [1.30,\; 3.70]\ \mathrm{N\cdot m}$ is tighter than $\pm 8.00\ \mathrm{N\cdot m}$, clamping $u_k^* = 3.70\ \mathrm{N\cdot m}$.

3. **Terminal invariant set radius ($K = 12.0\ \mathrm{N\cdot m/rad}$, $u_{\max} = 6.00\ \mathrm{N\cdot m}$):**
   $$
   x_{f,\max} = \frac{6.00}{12.0} = 0.500\ \mathrm{rad}.
   $$

4. **Dense QP cubic horizon scaling ($N: 10 \to 20$):**
   $$
   \left(\frac{20}{10}\right)^3 = 8.00\times\ \text{linear-solve work}.
   $$

5. **Guaranteed one-step Lyapunov cost decrease ($q = 5.00$, $r = 2.00$, $x_k = 0.400$, $u_k^* = 0.500$):**
   $$
   V^*(x_k) - V^*(x_{k+1}) \ge \ell(x_k, u_k^*) = 5.00(0.400)^2 + 2.00(0.500)^2 = 0.800 + 0.500 = 1.30.
   $$

## Regimes and model breakdown

Three engineering traps limit linear MPC on real manipulators:
- **Real-time QP solve latency:** Every millisecond spent iterating the QP adds straight into closed-loop transport delay $\tau_{\mathrm{comp}}$, eroding phase margin $\Delta\phi = \omega_c (T_s / 2 + \tau_{\mathrm{comp}})$ (Lessons 12 and 16); warm-starting active sets from the shifted previous solution is essential.
- **Persistent model-plant mismatch:** Nominal recursive feasibility assumes $x_{k+1} = A x_k + B u_k$ exactly; bounded disturbances require **Tube MPC** (tightening constraints by a disturbance invariant set) or integral disturbance observers.
- **Nonlinear manipulator kinematics:** Large joint slews bend $M(q)$ and $J(q)$ nonlinearly, requiring **Real-Time Iteration (RTI) SQP / nonlinear MPC** linearized along the shifted trajectory each tick.

All state-space models, numerical parameters, and worked examples in this lesson are `synthetic-original` teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, and strictly non-operational, conferring NO ISO 10218 or ISO/TS 15066 collaborative-robot (cobot) safety certification, NO functional-safety STO/SLS sign-off, NO physical robot actuation authorization, and no academic credit.
