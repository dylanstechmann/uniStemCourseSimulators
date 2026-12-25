# Genetic Toggle-Switch Nullclines, Separatrices & Bistability Boundaries

## Learning aims

The two-repressor mutual-inhibition genetic toggle switch—originally conceived as a synthetic cellular memory element—forms a cornerstone of quantitative synthetic biology. Unlike a single positive autoregulator, a mutual-repression toggle switch achieves bistability using purely negative interactions (double negation produces net positive feedback) and offers two symmetrically addressable chemical or optical reset inputs to toggle between State 1 (High $u$, Low $v$) and State 2 (Low $u$, High $v$). In this module we construct symmetric and asymmetric toggle-switch phase-plane nullclines, derive exact Jacobian eigenvalues at the symmetric saddle point, prove the cooperativity and synthesis-strength bistability boundary, solve the closed-form asymmetric attractors for $n = 2$, and calculate the minimum transient switching pulse duration required to cross the separatrix.

## Mutual-repression architecture and dimensionless equations

Consider two synthetic transcriptional repressors $U$ and $V$ expressed from mutually inhibited promoters: protein $V$ represses synthesis of $U$ with maximal rate $\beta_u$, dissociation constant $K_v$, and Hill cooperativity $n_v$, while protein $U$ represses synthesis of $V$ with maximal rate $\beta_v$, dissociation constant $K_u$, and Hill cooperativity $n_u$. Assuming first-order removal rates $\gamma_u$ and $\gamma_v$:

$$\begin{aligned}
\frac{dU}{dt} &= \frac{\beta_u}{1 + (V / K_v)^{n_v}} - \gamma_u U, \\
\frac{dV}{dt} &= \frac{\beta_v}{1 + (U / K_u)^{n_u}} - \gamma_v V.
\end{aligned}$$

Introducing dimensionless concentrations $u = U / K_u$, $v = V / K_v$, dimensionless time $\tilde{t} = \gamma_u t$, timescale ratio $\kappa = \gamma_v / \gamma_u$, and effective dimensionless promoter strengths $\alpha_1 = \beta_u / (\gamma_u K_u)$ and $\alpha_2 = \beta_v / (\gamma_v K_v)$ reduces the system to:

$$\begin{aligned}
\frac{du}{d\tilde{t}} &= \frac{\alpha_1}{1 + v^{n_v}} - u, \\
\frac{dv}{d\tilde{t}} &= \kappa\left(\frac{\alpha_2}{1 + u^{n_u}} - v\right).
\end{aligned}$$

Notice the elegance of nondimensionalization: steady-state nullclines depend *only* on the four dimensionless parameters $(\alpha_1, \alpha_2, n_u, n_v)$, while $\kappa$ sets the relative speed of $v$ versus $u$ without moving any fixed point!

## Derivation: Nullclines, Jacobian bistability boundary, and exact $n = 2$ attractors

### 1. Nullcline geometry and the symmetric saddle bifurcation

Setting $\frac{du}{d\tilde{t}} = 0$ and $\frac{dv}{d\tilde{t}} = 0$ yields the two monotonically decreasing nullclines in the $(u, v)$ phase plane:

$$u = \frac{\alpha_1}{1 + v^{n_v}}, \qquad v = \frac{\alpha_2}{1 + u^{n_u}}.$$

Fixed points occur wherever the two curves intersect. Because both curves decrease monotonically, an odd number of intersections generically occurs: either **1 intersection** (globally stable monostable state) or **3 intersections** (two stable corner attractors separated by one unstable saddle point whose stable manifold forms the **separatrix** dividing the two basins of attraction!).

Analyze the symmetric toggle switch ($\alpha_1 = \alpha_2 = \alpha$, $n_u = n_v = n$, $\kappa = 1$). By symmetry, a unique diagonal fixed point $(u^*, u^*)$ always exists where:

$$u^*\big(1 + (u^*)^n\big) = \alpha.$$

Evaluating the $2 \times 2$ Jacobian matrix $J$ at $(u^*, u^*)$ gives:

$$\begin{aligned}
J(u^*, u^*) &= \begin{pmatrix} -1 & -s \\ -s & -1 \end{pmatrix}, \\
s &= \left|\frac{\partial}{\partial v}\!\left(\frac{\alpha}{1 + v^n}\right)\right|_{v = u^*}
   = \frac{\alpha\,n (u^*)^{n-1}}{\big(1 + (u^*)^n\big)^2}
   = \frac{n (u^*)^n}{1 + (u^*)^n},
\end{aligned}$$

where we substituted $\alpha = u^*(1 + (u^*)^n)$ in the final equality! The eigenvalues and eigenvectors of this symmetric matrix are immediate:

$$\begin{aligned}
\lambda_1 &= -1 + s \quad \text{along antisymmetric mode } (1, -1)^\top, \\
\lambda_2 &= -1 - s \quad \text{along symmetric diagonal } (1, 1)^\top.
\end{aligned}$$

Because $s > 0$, $\lambda_2 = -1 - s < -1$ is always strictly stable (trajectories collapse onto the invariant anti-diagonal). Bistability appears via a supercritical pitchfork bifurcation precisely when the antisymmetric eigenvalue crosses zero ($\lambda_1 > 0 \iff s > 1$):

$$\frac{n (u^*)^n}{1 + (u^*)^n} > 1 \iff (n - 1)(u^*)^n > 1.$$

This exact algebraic criterion reveals two strict engineering design laws:
1. **No cooperativity, no toggle switch:** If $n = 1$, then $(1 - 1)(u^*)^1 = 0 < 1$ for *every* promoter strength $\alpha > 0$. Monomeric mutual repression without cooperativity can **never** achieve bistability!
2. **Minimum synthesis-strength threshold:** For any $n > 1$, bistability requires $u^* > (n - 1)^{-1/n}$, which corresponds to minimum dimensionless promoter strength:

$$\alpha_{\mathrm{crit}}(n) = (n - 1)^{-1/n}\!\left(1 + \frac{1}{n - 1}\right) = \frac{n}{(n - 1)^{1 + 1/n}}.$$

Specifically, for dimeric cooperativity ($n = 2$), $u^*_{\mathrm{crit}} = 1$ and $\alpha_{\mathrm{crit}}(2) = 2.0$, with exact eigenvalue formula:

$$\lambda_1(n = 2) = -1 + \frac{2 (u^*)^2}{1 + (u^*)^2} = \frac{(u^*)^2 - 1}{(u^*)^2 + 1}.$$

### 2. Closed-form asymmetric attractors for $n = 2$

For $n = 2$ and $\alpha > 2$, we can solve the two nonlinear nullcline equations $u(1 + v^2) = \alpha$ and $v(1 + u^2) = \alpha$ **analytically**! Subtracting the second equation from the first yields:

$$(u - v) + u v(v - u) = 0 \implies (u - v)(1 - u v) = 0.$$

Every asymmetric fixed point ($u \neq v$) therefore obeys the exact hyperbolic invariant $u v = 1$! Substituting $v = 1 / u$ into $u + u v^2 = \alpha$ produces the quadratic equation $u^2 - \alpha u + 1 = 0$, giving the exact High-$u$/Low-$v$ and Low-$u$/High-$v$ attractors:

$$u_{\pm} = \frac{\alpha \pm \sqrt{\alpha^2 - 4}}{2}, \qquad v_{\pm} = \frac{1}{u_{\pm}} = \frac{\alpha \mp \sqrt{\alpha^2 - 4}}{2}.$$

As $\alpha$ grows above $2$, the High state approaches $\alpha - 1/\alpha$ while the Low state shrinks toward $1/\alpha$, widening memory separation quadratically as $u_+ / u_- \approx \alpha^2$!

### 3. Asymmetric promoter balance and transient switching pulse duration

What happens when the two promoters are **imbalanced** ($\alpha_1 \neq \alpha_2$)? Visually, increasing $\alpha_1$ stretches the $u$-nullcline outward while holding the $v$-nullcline fixed; once $\alpha_1 / \alpha_2$ exceeds a critical asymmetry ratio (for $n = 2$ at large $\alpha_2$, roughly $\alpha_1 \gtrsim \alpha_2^2 / 4$ in the opposite-loss direction), two intersections merge in a saddle-node bifurcation and vanish, leaving only the single monostable High-$u$/Low-$v$ state! Designing balanced promoter/RBS pairs is therefore essential to preserve a wide bistable operating window.

To switch a balanced toggle from State 2 (Low $u \approx 0$, High $v \approx \alpha$) to State 1 (High $u$, Low $v$), apply a transient chemical inducer that sequesters repressor $V$ (effectively driving $v_{\mathrm{active}} \to 0$) so $\frac{du}{d\tilde{t}} \approx \alpha - u$ starting from $u(0) \approx 0$. The trajectory rises as $u(\tilde{t}) = \alpha(1 - e^{-\tilde{t}})$ and must cross the diagonal separatrix $u = u^*$ (or conservative margin $u_{\mathrm{cross}}$) before the pulse ends:

$$\tilde{t}_{\mathrm{sw}} = -\ln\!\left(1 - \frac{u^*}{\alpha}\right), \qquad t_{\mathrm{sw}} = \frac{\tilde{t}_{\mathrm{sw}}}{\gamma}.$$

## Fully worked example

Evaluate a symmetric dimeric synthetic toggle switch ($n = 2$, $\gamma = 0.020\ \mathrm{min}^{-1}$) with dimensionless promoter strength $\alpha = 10.0$.

1. **Locate the symmetric saddle point and verify bistability:**
   Solve $u^*(1 + (u^*)^2) = 10.0$: testing $u^* = 2.0$ gives $2.0(1 + 4.0) = 10.0$ exactly! Evaluate the Jacobian slope and eigenvalues:

$$\begin{aligned}
s &= \frac{2 (2.0)^2}{1 + (2.0)^2} = \frac{8}{5} = 1.600, \\
\lambda_1 &= \frac{(2.0)^2 - 1}{(2.0)^2 + 1} = \frac{3}{5} = +0.600 > 0, \\
\lambda_2 &= -1 - 1.600 = -2.600 < 0.
\end{aligned}$$

   Because $\lambda_1 = +0.600 > 0$, $(2.0, 2.0)$ is an unstable saddle point and the circuit is robustly bistable (matching candidate `R_SYN_1` and `P_SYN_3` in our capstone!).

2. **Compute the exact asymmetric stable memory states:**

$$\begin{aligned}
u_+ &= \frac{10.0 + \sqrt{100 - 4}}{2} = 5.0 + \sqrt{24} = 9.8990, \\
v_+ &= \frac{10.0 - \sqrt{96}}{2} = 5.0 - \sqrt{24} = 0.1010.
\end{aligned}$$

   The two stable memory states are $(9.8990, 0.1010)$ and $(0.1010, 9.8990)$, delivering a $98.0$-fold state contrast ratio ($u_+ / v_+ = 9.8990 / 0.1010 = 97.99$)!

3. **Compute the minimal switching pulse duration to reach $u = u^* = 2.0$ from $u(0) = 0$:**

$$\begin{aligned}
\tilde{t}_{\mathrm{sw}} &= -\ln\!\left(1 - \frac{2.0}{10.0}\right) = -\ln(0.800) = 0.2231, \\
t_{\mathrm{sw}} &= \frac{0.2231}{0.020\ \mathrm{min}^{-1}} = 11.16\ \mathrm{min}.
\end{aligned}$$

   In practice, engineers add a $2\times$–$3\times$ duration guard band so trajectories travel well beyond the separatrix before inducer washout.

4. **Check a sub-threshold design ($\alpha = 1.312$, $u^* = 0.800$, matching `P_SYN_2`):**
   Check $0.800(1 + 0.640) = 1.312$. Its antisymmetric eigenvalue is $\lambda_1 = (0.640 - 1)/(0.640 + 1) = -0.360 / 1.640 = -0.2195 < 0$, proving the symmetric point is a globally stable monostable attractor with zero memory!

## Regimes, model breakdown and biosafety/non-clinical scope

The two-ODE toggle-switch model assumes equal or fixed host growth rates in both states, negligible basal leakiness, and high repressor copy numbers. Four realistic bioengineering effects narrow or destroy the theoretical bistable region:

- **Basal promoter leakiness:** Adding $y_{\min} > 0$ raises the lower asymptote of both nullclines, shifting the bifurcation boundary to strictly higher $\alpha_{\mathrm{crit}}$ and compressing the High/Low contrast ratio.
- **Growth-rate asymmetry:** If repressor $U$ imposes heavier ribosomal or metabolic burden than $V$, cells in the High-$u$ state grow more slowly ($\gamma_u < \gamma_v$) and get outcompeted at the population level by High-$v$ cells, biasing memory toward the lower-burden state!
- **Stochastic noise-induced flipping:** Near $\alpha \approx 2$ or at low protein copy number, transcriptional bursts randomly drive trajectories across the separatrix, causing memory decay over finite residence times.
- **Shared protease or ribosome coupling:** Competition for a shared degradation tag (such as a single protease pool) introduces positive coupling between $u$ and $v$ that shrinks the bistable parameter wedge.

All toggle-switch parameters, nullclines, and switching calculations in this module are strictly benign `synthetic-original` computational teaching models. This content is unreviewed, formative-only, non-clinical, and non-GMP, with zero wet-lab instructions or biosafety authorization.
