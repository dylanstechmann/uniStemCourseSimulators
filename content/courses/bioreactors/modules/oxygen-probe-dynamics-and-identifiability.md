# Oxygen-probe dynamics and parameter identifiability

The existing virtual lab fits a first-order oxygen-transfer trace. Its result depends on what the reported signal represents. A probe with its own response time can smooth the liquid's trajectory and make a one-exponential fit misleading. This reading derives a two-state observation model, an exact ambiguity and the evidence needed to resolve it. All inputs and traces are analytic normalized examples; this is a mathematical data exercise, not an experimental procedure or a probe calibration claim.

## Separate the process state from its observation

For a stipulated unit step in normalized equilibrium concentration ($C^* = 1$), couple the first-order liquid mass-transfer equation with a first-order probe relaxation equation, written in both scalar form and homogeneous deficit form ($\tilde{C} = 1 - C$, $\tilde{P} = 1 - P$):

$$
\begin{aligned}
\frac{\mathrm{d}C}{\mathrm{d}t} &= k(1 - C), \qquad
\frac{\mathrm{d}P}{\mathrm{d}t} = a(C - P), \qquad
C(0) = P(0) = 0, \\[6pt]
\frac{\mathrm{d}}{\mathrm{d}t}\begin{pmatrix} 1 - C \\ 1 - P \end{pmatrix}
  &= \begin{pmatrix} -k & 0 \\ a & -a \end{pmatrix}
     \begin{pmatrix} 1 - C \\ 1 - P \end{pmatrix}, \qquad
  \begin{pmatrix} 1 - C(0) \\ 1 - P(0) \end{pmatrix} = \begin{pmatrix} 1 \\ 1 \end{pmatrix},
\end{aligned}
$$

where $C$ is normalized liquid concentration, $P$ is the normalized probe state, $k > 0$ is the process transfer rate, and $a > 0$ is the probe response rate on a common time basis. The probe time constant is $\tau_p = 1/a$ and the process time constant is $\tau_{\mathrm{proc}} = 1/k$. A small ratio $k/a = \tau_p/\tau_{\mathrm{proc}}$ supports a fast-probe approximation at intermediate times, but it does not make that approximation exact at $t = 0$.

This first model has no consumption, constant volume, and a fixed imposed equilibrium boundary. A separate uptake term can be introduced only by changing and verifying the process equation. Normalization to one removes units for this exercise; it does not supply a real saturation concentration or an instrument operating condition.

The liquid equation integrates directly to $C(t) = 1 - e^{-kt}$. Substituting $C(t)$ into $P' + aP = a(1 - e^{-kt})$ and applying the integrating factor $e^{at}$ gives the exact two-exponential response for $a \ne k$, and applying L'Hôpital's rule as $a \to k$ resolves the removable singularity at equal rates:

$$
\begin{aligned}
\frac{\mathrm{d}}{\mathrm{d}t}\!\left(e^{at} P\right) &= a\left(e^{at} - e^{(a-k)t}\right)
  \implies e^{at} P(t) = \left(e^{at} - 1\right) - \frac{a}{a - k}\left(e^{(a-k)t} - 1\right), \\[6pt]
P(t) &= 1 - \frac{a\,e^{-kt} - k\,e^{-at}}{a - k} \qquad (a \ne k), \\[6pt]
\lim_{a \to k} P(t) &= 1 - \lim_{a \to k}\frac{e^{-kt} + k t\,e^{-at}}{1}
                     = 1 - (1 + kt)\,e^{-kt} \qquad (a = k).
\end{aligned}
$$

Use this equal-rate limit or a numerically stable evaluation near coincident rates; subtracting nearly equal exponentials when $|a - k| \ll k$ can lose significant digits. A denominator near zero is a coordinate artifact of the partial-fraction expansion, not evidence that the physical state diverges.

## Initial slopes and a worked comparison

Evaluating derivatives of $C(t)$ and $P(t)$ at $t = 0$ exposes why the probe trace bends upward from a flat tangent while the liquid jumps immediately to slope $k$:

$$
\begin{aligned}
C'(0) &= k(1 - 0) = k > 0, \\[4pt]
P'(0) &= a\bigl(C(0) - P(0)\bigr) = 0, \\[4pt]
P''(0) &= a\bigl(C'(0) - P'(0)\bigr) = a k
  \implies P(t) = \frac{1}{2}\,a k\,t^2 + \mathcal{O}(t^3) \quad (t \to 0^+).
\end{aligned}
$$

Thus the probe trace starts with zero slope and positive curvature $P''(0) = ak$ even though the liquid has a nonzero initial slope. This distinguishes a first-order measurement lag from a delayed physical transfer onset within the stated model.

**Worked case ($k = 2$, $a = 4$, $t = 0.5$):**

$$
\begin{aligned}
C(0.5) &= 1 - e^{-2(0.5)} = 1 - e^{-1} \approx 0.632121, \\[4pt]
P(0.5) &= 1 - \frac{4 e^{-1} - 2 e^{-2}}{4 - 2} = 1 - 2e^{-1} + e^{-2} \approx 0.399576, \\[4pt]
k_{\mathrm{app}} &= -\frac{\ln(1 - P(0.5))}{0.5} \approx 1.02 \ne 2.
\end{aligned}
$$

If one incorrectly treats that single observed probe point as the true liquid state, the misspecified one-exponential estimate $k_{\mathrm{app}} = -\ln(1 - P)/t$ is about $1.02$ rather than $2$. Derive its actual value from the supplied expression rather than using that rounded illustration. A fit to many points may still achieve a small residual while estimating the wrong model parameter.

**Distinct rehearsals ($k = 1, a = 3$ at $t = 1$, and equal-rate $k = a = 2$ at $t = 0.5$):**

$$
\begin{aligned}
(k = 1,\ a = 3,\ t = 1):\quad
  C(1) &= 1 - e^{-1}, \qquad
  P(1) = 1 - \frac{3e^{-1} - e^{-3}}{2}, \qquad
  P''(0) = ak = 3, \\[6pt]
(k = a = 2,\ t = 0.5):\quad
  C(0.5) &= 1 - e^{-1}, \qquad
  P(0.5) = 1 - (1 + 2 \times 0.5)\,e^{-1} = 1 - 2e^{-1} \approx 0.264241.
\end{aligned}
$$

These are different systems; keep their states and initial conditions separate.

## An exact ambiguity, not merely noisy fitting

Exchanging the parameters $k$ and $a$ in the solution for $P(t)$ flips the signs of both numerator and denominator, leaving the observed probe trajectory identically unchanged for every $t \ge 0$. Taking the Laplace transform from the step boundary input $U(s) = 1/s$ to the probe output makes this structural symmetry transparent:

$$
\begin{aligned}
G_C(s) &= \frac{k}{s + k}, \qquad
G_P(s) = \frac{a}{s + a}\,G_C(s) = \frac{ka}{(s + k)(s + a)}, \\[6pt]
P(t;\, k, a) &= 1 - \frac{a\,e^{-kt} - k\,e^{-at}}{a - k}
              = 1 - \frac{k\,e^{-at} - a\,e^{-kt}}{k - a}
              = P(t;\, a, k).
\end{aligned}
$$

Because $G_P(s)$ is symmetric in $(k, a)$, the probe trace can identify at most the unordered pair $\{k, a\}$ under ideal noiseless conditions; it cannot determine which rate belongs to the process and which belongs to the probe without external information.

The unobserved liquid state $C(t)$, however, breaks the symmetry completely: at $t = 0.5$, $(k, a) = (2, 4)$ gives $C(0.5) = 1 - e^{-1} \approx 0.632121$, whereas the swapped pair $(k, a) = (4, 2)$ gives $C(0.5) = 1 - e^{-2} \approx 0.864665$ while producing the exact same probe trace $P(t)$. Consequently, an excellent probe-only fit does not establish the liquid's transient, and collecting more samples of that same ideal output cannot remove an exact structural symmetry. Resolving the label ambiguity requires independent assignment of the probe rate $a$, a second distinct observation, or a controlled perturbation with known equation effects.

The companion analytic table contains only normalized time and $P$, rounded for file delivery. It is generated from the worked model, not measured, and deliberately does not identify the two rates by labeling a hidden liquid column. Rounding creates a finite numerical tolerance; it does not supply sampling uncertainty, instrument noise, or biological replication.

## Consumption and steady-state limits

For a separate constant-uptake model with equilibrium $C^*$ and volumetric uptake rate $u > 0$, retain the same probe equation and solve the steady state ($C' = P' = 0$):

$$
\begin{aligned}
\frac{\mathrm{d}C}{\mathrm{d}t} &= k(C^* - C) - u, \qquad
\frac{\mathrm{d}P}{\mathrm{d}t} = a(C - P), \\[6pt]
C_* = P_* &= C^* - \frac{u}{k}, \qquad
C_* \ge C_{\min} \iff u \le k(C^* - C_{\min}).
\end{aligned}
$$

Probe lag $1/a$ does not alter the open-loop steady value $C_* = P_*$, although it distorts the observed transient and can destabilize a closed-loop controller. A negative formal steady concentration ($u > k C^*$) signals failure of the constant-uptake model assumptions rather than predicting a negative physical concentration. Moreover, a single steady plateau constrains only the ratio $u/k$ when $C^*$ is known; it cannot separately identify uptake $u$ and transfer coefficient $k$. An actuator command, a probe reading, and a true local liquid state must therefore occupy distinct columns in an evidence ledger.

## Verification and scope

Implement the two differential equations numerically and verify agreement against both the unequal-rate and equal-rate analytic formulas. Check zero initial values, initial slope $P'(0) = 0$ and curvature $P''(0) = ak$, the long-time limit $P(t) \to 1$, and exact invariance under swapping $(k, a) \mapsto (a, k)$. Repeat after assigning a known probe rate and state what ambiguity remains. Evaluate residuals, parameter sensitivity, and controlled perturbations separately; a solver or optimizer convergence flag never establishes structural identifiability.

The [MIT OCW 10.442 Spring 2005 calendar](https://ocw.mit.edu/courses/10-442-biochemical-engineering-spring-2005/pages/calendar/) mass-transfer/design strands and the local gassing-out/control readings motivate this original extension. No source data, instrument specification or procedure is imported. General sensor chemistry, measurement noise, nonlinear uptake and validated control design remain outside this selected model. All content is original and AI-assisted; the package remains partial and unreviewed.
