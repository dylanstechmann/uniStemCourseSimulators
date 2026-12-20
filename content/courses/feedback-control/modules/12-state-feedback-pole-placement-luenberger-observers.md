# Full-State Feedback Pole Placement and Luenberger Observers

**Course:** Feedback Control Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware commissioning, clinical therapeutic dosing, or regulatory safety claims.

## 1. Full-State Feedback Architecture and Reference Precompensation

Given a completely controllable single-input LTI plant $\dot{x} = Ax + Bu$, $y = Cx$ ($x \in \mathbb{R}^n$, $u, y \in \mathbb{R}$), linear full-state feedback $u(t) = -K x(t) + N_r r(t)$ ($K \in \mathbb{R}^{1 \times n}$) closes the loop to:

$$\dot{x}(t) = (A - BK)x(t) + B N_r r(t), \qquad y(t) = C x(t).$$

Whereas classical output feedback shifts poles only along a fixed root-locus path, full-state feedback supplies $n$ independent scalar gains $K = [k_1, \dots, k_n]$ capable of placing all $n$ closed-loop eigenvalues of $A_{\text{cl}} = A - BK$ at *any* desired self-conjugate locations corresponding to monic target polynomial $\alpha_c(s) = s^n + \alpha_{n-1}s^{n-1} + \cdots + \alpha_0$. Notice that state feedback relocates poles while leaving open-loop finite zeros invariant, and does not automatically yield unity DC gain for step references $r(t) = r_0$. Setting $\dot{x}_{ss} = 0$ at steady state gives $x_{ss} = -(A - BK)^{-1} B N_r r_0$ and $y_{ss} = -C(A - BK)^{-1} B N_r r_0$. Enforcing $y_{ss} = r_0$ (whenever $A - BK$ is Hurwitz and the plant has no zero at $s = 0$) determines the exact feedforward precompensator:

$$N_r = \frac{-1}{C(A - BK)^{-1}B}.$$

Because $N_r$ is open-loop feedforward, it fails to reject constant plant-gain drift or load disturbances; robust zero-offset tracking requires augmenting the state with an error integrator $\dot{x}_I = r - y$ and placing $n + 1$ poles via augmented state feedback.

## 2. First-Principles Derivation: Ackermann's Formula, Luenberger Observer Duality, and the Separation Principle

### 2.1 Derivation of Ackermann's Pole-Placement Formula

To prove $K = e_n^T \mathcal{C}^{-1}\alpha_c(A)$ directly without transforming coordinates first, let $A_{\text{cl}} = A - BK$. Expand successive powers $A_{\text{cl}}^k$ by left-multiplying iteratively by $A - BK$:

$$A_{\text{cl}}^0 = I, \qquad A_{\text{cl}}^1 = A - BK, \qquad A_{\text{cl}}^2 = A^2 - ABK - B(KA_{\text{cl}}),$$

and by induction for every integer $k \ge 1$:

$$A_{\text{cl}}^k = A^k - \sum_{j=0}^{k-1} A^{k-1-j} B \bigl(K A_{\text{cl}}^j\bigr).$$

Form the desired characteristic polynomial matrix $\alpha_c(A_{\text{cl}}) = A_{\text{cl}}^n + \alpha_{n-1}A_{\text{cl}}^{n-1} + \cdots + \alpha_0 I$. By the **Cayley–Hamilton theorem**, $A_{\text{cl}}$ satisfies its own characteristic polynomial $\alpha_c(s) = \det(sI - A_{\text{cl}})$, so **$\alpha_c(A_{\text{cl}}) = 0$ identically**! Substituting the expansion of each $A_{\text{cl}}^k$ and grouping all terms by powers $B, AB, \dots, A^{n-1}B$ yields:

$$0 = \alpha_c(A_{\text{cl}}) = \alpha_c(A) - \begin{bmatrix} B & AB & \cdots & A^{n-1}B \end{bmatrix} \begin{bmatrix} \alpha_1 K + \alpha_2 KA_{\text{cl}} + \cdots + KA_{\text{cl}}^{n-1} \\ \alpha_2 K + \cdots + KA_{\text{cl}}^{n-2} \\ \vdots \\ K \end{bmatrix}.$$

Look at the matrix multiplying the stacked gain block: it is *identically* the Kalman controllability matrix $\mathcal{C}$! Because $(A, B)$ is controllable, $\mathcal{C}^{-1}$ exists. Left-multiplying by $\mathcal{C}^{-1}$ isolates the entire stacked vector, and extracting solely its $n$-th (bottom) row by left-multiplying with $e_n^T = \begin{bmatrix} 0 & \cdots & 0 & 1 \end{bmatrix}$ eliminates every higher term $KA_{\text{cl}}^j$ cleanly, proving **Ackermann's Formula**:

$$K = \begin{bmatrix} 0 & \cdots & 0 & 1 \end{bmatrix} \mathcal{C}^{-1}\,\alpha_c(A).$$

This closed-form identity works in *any* state coordinate basis—canonical or non-canonical—without manually transforming to companion form.

### 2.2 Full-Order Luenberger Observer Error Dynamics and Duality

When only $y = Cx$ is measured, a **full-order Luenberger observer** simulates a copy of the plant corrected by output prediction residual $y - C\hat{x}$ through observer gain column $L \in \mathbb{R}^{n \times 1}$:

$$\dot{\hat{x}}(t) = A\hat{x}(t) + Bu(t) + L\bigl(y(t) - C\hat{x}(t)\bigr) = (A - LC)\hat{x}(t) + Bu(t) + Ly(t).$$

Define the state estimation error $e(t) = x(t) - \hat{x}(t)$. Subtracting the observer ODE from $\dot{x} = Ax + Bu$ cancels $Bu(t)$ identically:

$$\dot{e}(t) = \dot{x}(t) - \dot{\hat{x}}(t) = A(x - \hat{x}) - LC(x - \hat{x}) = (A - LC)e(t).$$

Since eigenvalues are invariant under matrix transposition, $\det(sI - (A - LC)) = \det(sI - (A^T - C^T L^T))$. Comparing $(A^T - C^T L^T)$ with $(A - BK)$ establishes exact **controller–observer duality**: if $(A, C)$ is observable, $(A^T, C^T)$ is controllable, and dual Ackermann's formula places $\operatorname{eig}(A - LC)$ at the roots of any desired monic observer polynomial $\alpha_o(s)$:

$$L = \alpha_o(A)\,\mathcal{O}^{-1} \begin{bmatrix} 0 \\ \vdots \\ 0 \\ 1 \end{bmatrix}.$$

Classically, observer poles are placed $3\times$ to $5\times$ faster than controller poles so estimation error $e(t)$ vanishes rapidly without turning $L$ into an excessive high-frequency noise amplifier.

### 2.3 Block-Triangular Proof of the Separation Principle

Now close the loop using the *estimated* state $u(t) = -K\hat{x}(t) + N_r r(t) = -K(x - e) + N_r r = -Kx + Ke + N_r r$. Substituting $u(t)$ into the plant ODE $\dot{x} = Ax + Bu$ and pairing it with $\dot{e} = (A - LC)e$ (which remains completely independent of $r$ and $x$!) produces the exact $2n \times 2n$ composite state system in transformed coordinates $(x, e)^T = \begin{bmatrix} I & 0 \\ I & -I \end{bmatrix} \begin{bmatrix} x \\ \hat{x} \end{bmatrix}$:

$$\begin{bmatrix} \dot{x} \\ \dot{e} \end{bmatrix} = \begin{bmatrix} A - BK & BK \\ 0 & A - LC \end{bmatrix} \begin{bmatrix} x \\ e \end{bmatrix} + \begin{bmatrix} B N_r \\ 0 \end{bmatrix} r.$$

Because the composite dynamics matrix is **block upper-triangular**, its characteristic polynomial factors *exactly* into the product of its diagonal block determinants:

$$\det\!\left(sI_{2n} - \begin{bmatrix} A - BK & BK \\ 0 & A - LC \end{bmatrix}\right) = \det(sI - A + BK)\,\det(sI - A + LC).$$

This proves the **Separation Principle**:
1. The $2n$ closed-loop eigenvalues are the exact disjoint union $\operatorname{eig}(A - BK) \cup \operatorname{eig}(A - LC)$, so stabilizing $K$ and $L$ independently always guarantees nominal closed-loop stability.
2. Moreover, from the lower block $\dot{e} = (A - LC)e$ with zero input from $r$, the observer modes are *uncontrollable from $r$*—so the zero-initial-error command transfer function $Y(s)/R(s) = C(sI - A + BK)^{-1}B N_r$ is **identical** to full-state feedback! However, initial estimation errors $e(0) \neq 0$, plant disturbances, and sensor noise $n_s(t)$ *do* excite $\dot{e} = (A - LC)e - L n_s(t)$, coupling noise directly into the actuator through $BK$.

## 3. Quantitative Scaling & Regime Comparison Table

| Design Knob / Regime | Governing Formula / Ratio | Transient & Tracking Effect | Sensor-Noise & Robustness Trade-Off | Practical Guideline |
| --- | --- | --- | --- | --- |
| Aggressive state feedback $K$ | $\|K\| \propto \omega_{n,\text{cl}}^n / \sigma_{\min}(\mathcal{C})$ | Fast settling ($t_s \approx 4/\sigma_c$) | Large step effort $u(0) = N_r r_0$; actuator saturation | Keep $\omega_{n,\text{cl}}$ commensurate with actuator authority |
| Feedforward precompensator $N_r$ | $N_r = -1/\bigl(C(A - BK)^{-1}B\bigr)$ | Exact nominal step gain $y_{ss} = r_0$ | Zero robustness to plant DC drift or load torque $d_u$ | Replace/augment with integral state $\dot{x}_I = r - y$ |
| Moderate observer speed | $\operatorname{Re}(\lambda_{\text{obs}}) \approx (3\text{–}5)\operatorname{Re}(\lambda_{\text{ctrl}})$ | Fast state convergence; small overshoot bump | Balanced noise transmission $\|L\|$ | Standard starting rule for low-noise sensors |
| Ultra-fast observer | $\operatorname{Re}(\lambda_{\text{obs}}) > 10\operatorname{Re}(\lambda_{\text{ctrl}})$ | Near-instantaneous $e(t) \to 0$ | $\|L\| \propto \omega_{\text{obs}}^n$ amplifies sensor noise strongly | Avoid unless using Kalman optimal noise weighting |
| Observer-based compensator $C_{\text{obs}}(s)$ | $C_{\text{obs}}(s) = K(sI - A + BK + LC)^{-1}L$ | Nominal poles decoupled by Separation Principle | Can erode Nyquist margins vs. full-state feedback | Audit loop margins ($M_s$, GM, PM) explicitly after design |

## 4. Worked Example: Double-Integrator Design and Non-Canonical Ackermann Check

First consider a synthetic double-integrator plant $A = \begin{bmatrix} 0 & 1 \\ 0 & 0 \end{bmatrix}$, $B = \begin{bmatrix} 0 \\ 1 \end{bmatrix}$, $C = \begin{bmatrix} 1 & 0 \end{bmatrix}$.
- **Controller gain $K = [k_1, k_2]$:** Target poles $-3 \pm j4$ ($\omega_n = 5.0$, $\zeta = 0.60$) give $\alpha_c(s) = s^2 + 6s + 25$. Computing $\det(sI - A + BK) = s^2 + k_2 s + k_1$ yields $k_1 = 25.0$ and $k_2 = 6.0$. Since $C(A-BK)^{-1}B = -1/25$, setting $N_r = 25.0$ enforces unity DC step gain.
- **Observer gain $L = [l_1, l_2]^T$:** Placing observer poles $4\times$ faster at $-12, -12$ gives $\alpha_o(s) = s^2 + 24s + 144$; matching $\det(sI - A + LC) = s^2 + l_1 s + l_2$ yields $l_1 = 24.0$ and $l_2 = 144.0$.

Now verify Ackermann's formula on a *non-canonical* unstable plant $A = \begin{bmatrix} 1 & 2 \\ 0 & -3 \end{bmatrix}$, $B = \begin{bmatrix} 1 \\ 1 \end{bmatrix}$ with desired poles $-4, -5$ ($\alpha_c(s) = s^2 + 9s + 20$). Here $AB = \begin{bmatrix} 3 \\ -3 \end{bmatrix}$, $\mathcal{C} = \begin{bmatrix} 1 & 3 \\ 1 & -3 \end{bmatrix}$ ($\det = -6$), so $e_2^T \mathcal{C}^{-1} = \begin{bmatrix} \frac{1}{6} & -\frac{1}{6} \end{bmatrix}$. Computing $\alpha_c(A) = A^2 + 9A + 20I = \begin{bmatrix} 30 & 14 \\ 0 & 2 \end{bmatrix}$ yields $K = \begin{bmatrix} \frac{1}{6} & -\frac{1}{6} \end{bmatrix}\begin{bmatrix} 30 & 14 \\ 0 & 2 \end{bmatrix} = \begin{bmatrix} 5.0 & 2.0 \end{bmatrix}$, giving lower-triangular $A - BK = \begin{bmatrix} -4 & 0 \\ -5 & -5 \end{bmatrix}$ with exact eigenvalues $-4$ and $-5$.

## 5. Model Breakdown & Physical Confounders

1. **Loss of robustness margins (Doyle's counterexample):** Even though the Separation Principle decouples *nominal* eigenvalues, inserting an observer breaks the guaranteed $60^\circ$ phase margin of full-state LQR feedback; observer-based compensators can have arbitrarily narrow stability margins under plant parameter mismatch unless checked via Nyquist/$M_s$ or Loop Transfer Recovery (LTR).
2. **High-frequency sensor noise amplification through $L$:** Pushing observer poles far left scales $L$ polynomially with observer bandwidth ($\propto \omega_{\text{obs}}^n$), feeding amplified measurement noise into $u = -K\hat{x}$ and overheating or saturating actuators.
3. **Plant-model mismatch breaks error decoupling:** If true plant matrices differ from observer model $(A_0, B_0)$ by $(\Delta A, \Delta B)$, the observer error obeys $\dot{e} = (A_0 - LC)e + \Delta A\,x + \Delta B\,u$, destroying the lower-left zero block and re-coupling controller and observer eigenvalues!
4. **Numerical fragility of Ackermann's formula for high order ($n \ge 6$):** Forming powers $A^n$ and inverting $\mathcal{C}$ amplifies floating-point roundoff exponentially in $n$; production numerical software replaces Ackermann with orthogonal Schur-decomposition pole placement (Kautsky–Nichols–Van Dooren).

All state matrices, feedback gains, and observer designs here are original synthetic educational exercises carrying no hardware commissioning, PLC safety certification, or clinical therapeutic dosing claims.
