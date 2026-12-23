# State feedback, observation and hidden modes

A transfer function describes zero-initial-state input/output behavior. A state-space realization also describes internal motion and nonzero initial conditions. This original foundation checks controllability and observability before designing a selected feedback/observer pair, proves eigenvalue separation, and exhibits a stable transfer function hiding an unstable internal mode. All matrices and signals are normalized synthetic models.

## Write the realization and its information tests

Consider a two-state continuous-time linear time-invariant realization with no direct feedthrough ($D = 0$):

$$
\begin{aligned}
\dot{x}(t) &= A\,x(t) + B\,u(t), \qquad y(t) = C\,x(t), \\
\mathcal{C} &= \begin{bmatrix} B & AB \end{bmatrix}, \qquad \mathcal{O} = \begin{bmatrix} C \\ CA \end{bmatrix}, \qquad G(s) = C(sI - A)^{-1}B.
\end{aligned}
$$

Here $\mathcal{C}$ is the **controllability matrix** and $\mathcal{O}$ is the **observability matrix**. Having $\operatorname{rank}(\mathcal{C}) = 2$ means every internal state direction can be steered by the input $u$; having $\operatorname{rank}(\mathcal{O}) = 2$ means the full initial state can be inferred from output $y$ and known input $u$. A rank test evaluates the supplied mathematical matrices $(A, B, C)$—it does not prove that physical sensors or actuators remain linear, noiseless, or unsaturated.

**Worked canonical plant:** Take $A = \begin{pmatrix} 0 & 1 \\ -2 & -3 \end{pmatrix}$, $B = \begin{pmatrix} 0 \\ 1 \end{pmatrix}$, and $C = \begin{pmatrix} 1 & 0 \end{pmatrix}$, whose zero-state transfer function is $G(s) = \frac{1}{s^2 + 3s + 2}$ and whose rank tests both give $2$. Full-state feedback $u = -Kx + Nr$ with $K = \begin{pmatrix} 14 & 5 \end{pmatrix}$ and $N = 16$ places both closed-loop poles at the repeated value $s = -4$ and yields unit constant-reference steady gain. An observer with $L = \begin{pmatrix} 8 \\ 4 \end{pmatrix}$ places the observer error poles at $s = -5$ and $s = -6$.

These gains come from direct coefficient matching for this declared model; they are not an optimal noise filter or a real-device prescription. Note also that a repeated negative pole at $-4$ introduces a $t e^{-4t}$ transient mode, so transient shape depends on Jordan structure as well as pole locations.

## A distinct fully specified rehearsal

Take the rehearsal realization with the same $B$ and $C$ and open-loop poles at $-2, -3$:

$$
\begin{aligned}
A &= \begin{pmatrix} 0 & 1 \\ -6 & -5 \end{pmatrix}, \qquad B = \begin{pmatrix} 0 \\ 1 \end{pmatrix}, \qquad C = \begin{pmatrix} 1 & 0 \end{pmatrix}, \\
\mathcal{C} &= \begin{pmatrix} 0 & 1 \\ 1 & -5 \end{pmatrix} \quad (\operatorname{rank}\mathcal{C} = 2), \qquad \mathcal{O} = \begin{pmatrix} 1 & 0 \\ 0 & 1 \end{pmatrix} = I_2 \quad (\operatorname{rank}\mathcal{O} = 2), \\
G(s) &= C(sI - A)^{-1}B = \frac{1}{s^2 + 5s + 6}, \qquad G(0) = -C A^{-1} B = \frac{1}{6}.
\end{aligned}
$$

Applying full-state feedback $u = -Kx + Nr$ with $K = \begin{pmatrix} k_1 & k_2 \end{pmatrix}$ shifts the state matrix to $A - BK$ and determines the closed-loop characteristic polynomial:

$$
\begin{aligned}
A - BK &= \begin{pmatrix} 0 & 1 \\ -(6 + k_1) & -(5 + k_2) \end{pmatrix}, \\
\det\!\bigl(sI - (A - BK)\bigr) &= s^2 + (5 + k_2)s + (6 + k_1).
\end{aligned}
$$

Matching the target polynomial $(s + 5)(s + 6) = s^2 + 11s + 30$ yields $5 + k_2 = 11 \implies k_2 = 6$ and $6 + k_1 = 30 \implies k_1 = 24$, so $K = \begin{pmatrix} 24 & 6 \end{pmatrix}$.

Stabilizing feedback alone does not ensure unit steady-state tracking of a constant reference $r$. Setting $\dot{x} = (A - BK)x^* + BNr = 0$ solves for the exact equilibrium reference multiplier $N$:

$$
x^* = -(A - BK)^{-1} B N r, \qquad y^* = C x^* = r \implies N = \frac{-1}{C(A - BK)^{-1}B} = 30.
$$

Always derive $N$ from the closed-loop equilibrium (or DC transfer gain) rather than guessing it from the open-loop plant.

Full-state feedback requires access to the full state vector $x = (x_1, x_2)^\top$. Measuring only $y = x_1$ does not directly supply $x_2$; that is why observability and an observer model are essential.

## Derive an observer rather than asserting a hidden measurement

Construct a Luenberger state observer $\hat{x}$ driven by the known command $u$ and output innovation $y - C\hat{x}$ with observer gain $L = \begin{pmatrix} l_1 \\ l_2 \end{pmatrix}$. Under exact model matrices $(A, B, C)$ and exact shared input $u$, the estimation error $e = x - \hat{x}$ obeys an autonomous linear ODE:

$$
\begin{aligned}
\dot{\hat{x}} &= A\,\hat{x} + B\,u + L(y - C\,\hat{x}), \\
\dot{e} &= \dot{x} - \dot{\hat{x}} = (A - LC)\,e, \\
A - LC &= \begin{pmatrix} -l_1 & 1 \\ -(6 + l_2) & -5 \end{pmatrix}, \qquad \det\!\bigl(sI - (A - LC)\bigr) = s^2 + (5 + l_1)s + (5l_1 + 6 + l_2).
\end{aligned}
$$

Matching the target observer polynomial $(s + 8)(s + 9) = s^2 + 17s + 72$ gives

$$
5 + l_1 = 17 \implies l_1 = 12, \qquad 5(12) + 6 + l_2 = 72 \implies l_2 = 6 \implies L = \begin{pmatrix} 12 \\ 6 \end{pmatrix},
$$

with slow observer pole $s = -8$. These error modes describe the stipulated noise-free, exact-model estimator; they do not guarantee accurate estimation under unmodeled disturbances or arbitrary sensor noise.

Closing the loop with the estimated state $u = -K\hat{x} + Nr = -K(x - e) + Nr$ and rewriting the $4$-state dynamics in coordinates $(x, e)$ exposes the **separation principle** via a block upper-triangular state matrix:

$$
\begin{aligned}
\begin{pmatrix} \dot{x} \\ \dot{e} \end{pmatrix} &= \begin{pmatrix} A - BK & BK \\ 0 & A - LC \end{pmatrix} \begin{pmatrix} x \\ e \end{pmatrix} + \begin{pmatrix} BN \\ 0 \end{pmatrix} r, \\
\det(sI - A_{\mathrm{cl}}) &= \det\!\bigl(sI - (A - BK)\bigr)\,\det\!\bigl(sI - (A - LC)\bigr).
\end{aligned}
$$

Hence the four combined eigenvalues are exactly the union $\{-5, -6\} \cup \{-8, -9\}$. This separation relies strictly on exact linearity and matched matrices: saturation or model/input mismatch breaks the block triangularity and requires fresh analysis. Remember also that strictly negative eigenvalues do not guarantee that $\|x(t)\|$ decreases monotonically at every instant (non-normal transient growth can still occur).

## Stable transfer behavior can hide internal growth

Choose a separate diagonal realization to see why a reduced transfer function can conceal internal instability:

$$
\begin{aligned}
A &= \operatorname{diag}(-1,\,2) = \begin{pmatrix} -1 & 0 \\ 0 & 2 \end{pmatrix}, \qquad B = \begin{pmatrix} 1 \\ 0 \end{pmatrix}, \qquad C = \begin{pmatrix} 1 & 1 \end{pmatrix}, \\
G(s) &= C(sI - A)^{-1}B = \begin{pmatrix} 1 & 1 \end{pmatrix}\begin{pmatrix} \dfrac{1}{s + 1} & 0 \\ 0 & \dfrac{1}{s - 2} \end{pmatrix}\begin{pmatrix} 1 \\ 0 \end{pmatrix} = \frac{1}{s + 1}.
\end{aligned}
$$

The zero-initial-state transfer function collapses to the stable first-order lag $\frac{1}{s + 1}$, completely omitting the unstable eigenvalue $\lambda_2 = +2$. Yet the unforced second state evolves independently of $u(t)$ as

$$
x_2(t) = x_2(0)\,e^{2t}, \qquad y(t) = x_1(t) + x_2(0)\,e^{2t},
$$

so any nonzero initial value $x_2(0) \ne 0$ grows exponentially and enters the measured output! Computing the rank tests diagnoses the exact defect:

$$
\mathcal{C} = \begin{pmatrix} 1 & -1 \\ 0 & 0 \end{pmatrix} \implies \operatorname{rank}(\mathcal{C}) = 1, \qquad \mathcal{O} = \begin{pmatrix} 1 & 1 \\ -1 & 2 \end{pmatrix} \implies \operatorname{rank}(\mathcal{O}) = 2.
$$

The unstable mode at $+2$ is observable but **uncontrollable** through $B$. Setting $x_2(0) = 0$ hides it in an idealized zero-state simulation without stabilizing the underlying realization.

Swapping to $B = \begin{pmatrix} 1 \\ 1 \end{pmatrix}$ and $C = \begin{pmatrix} 1 & 0 \end{pmatrix}$ produces the dual pathology: $\operatorname{rank}(\mathcal{C}) = 2$, $\operatorname{rank}(\mathcal{O}) = 1$, an **unobservable** unstable second state with the exact same reduced transfer function $G(s) = \frac{1}{s + 1}$. These two counterexamples establish why pole–zero cancellations prevent transfer poles from proving internal stability unless the realization is verified to be minimal (both controllable and observable).

Finally, placing observer poles arbitrarily far left is not automatically superior: because the innovation correction multiplies measurement noise by $L$, faster observer gains amplify sensor noise directly into $\hat{x}$ and then into $u = -K\hat{x} + Nr$. Pole placement assigns modal decay rates under the stated linear model; it does not optimize noise, actuator range, or robustness under uncertainty.

## Verification and boundary

Retain $A, B, C$, the rank calculations, characteristic polynomials, equilibrium reference gain $N$, observer error dynamics and combined $4 \times 4$ matrix. Compare analytic modes against direct numerical integration for both zero and nonzero initial states. [MIT OCW 16.30 Fall 2010 lecture topics](https://ocw.mit.edu/courses/16-30-feedback-control-systems-fall-2010/pages/lecture-notes/) 5–16 provide link-only selected state/feedback/observer scope. This bounded two-state extension does not deliver that entire course or its classical-design/software prerequisites. All examples and derivations are original and AI-assisted; no source exercise, code, figure or data is imported. General state-space synthesis, robust/noisy estimation, physical implementation and qualified review remain open; the package stays partial and unreviewed.
