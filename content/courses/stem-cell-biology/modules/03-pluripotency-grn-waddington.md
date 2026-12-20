# Pluripotency Gene-Regulatory Networks: Bistable Feedback ODEs and Waddington Landscapes

**Course:** Stem Cell Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Architecture of the Core Pluripotency Circuit

Pluripotent identity is stabilized by a coupled transcriptional core centered on **OCT4** (*POU5F1*), **SOX2**, and **NANOG**. OCT4 and SOX2 heterodimerize on composite enhancers to auto-activate themselves and *NANOG*, while NANOG reinforces the triad and represses early lineage specifiers (*GATA6*, *CDX2*), which in turn antagonize the pluripotency core. This motif—**cooperative positive auto-regulation paired with mutual cross-repression**—creates **multistability**, allowing genetically identical cells in uniform signaling environments to occupy distinct attractors separated by kinetic barriers.

## 2. Cooperative Auto-Activation and Saddle-Node Bistability

Let $x$ denote the dimensionless concentration of the composite OCT4–SOX2–NANOG module (normalized to half-maximal binding constant $K = 1$). With Hill cooperativity $n > 1$, maximal synthesis $\alpha$, basal leakiness $\alpha_0 \ge 0$, and clearance rate $\gamma$:

$$\frac{dx}{dt} = \alpha_0 + \alpha \frac{x^n}{1 + x^n} - \gamma x.$$

Scaling time by $\tau = \gamma t$ with $a = \alpha / \gamma$ and $a_0 = \alpha_0 / \gamma$ gives $\frac{dx}{d\tau} = a_0 + a\frac{x^n}{1 + x^n} - x$. At $a_0 = 0, n = 2$, equilibria satisfy $x^*(1 + x^*{}^2 - a x^*) = 0$: the trivial differentiated state $x_0^* = 0$ always exists, while nonzero equilibria solve $x^*{}^2 - a x^* + 1 = 0$:

$$x_{\pm}^* = \frac{a \pm \sqrt{a^2 - 4}}{2}.$$

Below $a_c = 2$ ($\alpha < 2\gamma$), pluripotency collapses to $x_0^* = 0$; for $a > 2$, stable attractors $x_0^* = 0$ and $x_+^*$ are separated by the unstable **separatrix threshold** $x_-^*$ (since $f'(x) = \gamma[\frac{2 a x}{(1+x^2)^2} - 1]$).

## 3. First-Principles Derivation: General Saddle-Node Bifurcation, Toggle-Switch Jacobian, and Fokker–Planck Quasipotential

### 3.1 General Hill-$n$ Saddle-Node Bifurcation Threshold

For arbitrary cooperativity $n > 1$ (with $a_0 = 0$), let $\tilde{f}(x) = a\frac{x^n}{1 + x^n} - x$. A **saddle-node bifurcation** occurs at the critical pair $(x_c, a_c)$ where the nonzero production curve becomes tangent to the linear degradation line—meaning both the vector field and its derivative vanish simultaneously:

$$\tilde{f}(x_c) = 0 \implies a_c \frac{x_c^{n-1}}{1 + x_c^n} = 1,$$

$$\tilde{f}'(x_c) = 0 \implies a_c \frac{n x_c^{n-1}}{(1 + x_c^n)^2} = 1.$$

Dividing the second equation by the first cancels $a_c x_c^{n-1}$ immediately:

$$\frac{n}{1 + x_c^n} = 1 \implies x_c^n = n - 1 \implies x_c = (n - 1)^{1/n}.$$

Substituting $1 + x_c^n = n$ and $x_c^{n-1} = (n - 1)^{(n-1)/n}$ back into the equilibrium condition gives the exact general saddle-node bifurcation threshold:

$$a_c(n) = \frac{1 + x_c^n}{x_c^{n-1}} = \frac{n}{(n - 1)^{(n-1)/n}}, \qquad \alpha_c = \gamma\,a_c(n).$$

Note two immediate checks: for $n \to 1^+$, $a_c \to \infty$ (monomeric non-cooperative auto-activation cannot generate a nonzero saddle-node pair without a basal shift); for $n = 2$, $x_c = 1$ and $a_c = 2.000$; for $n = 3$, $x_c = 2^{1/3} = 1.260$ and $a_c = 3 / 2^{2/3} = 1.890$, showing that steeper transcriptional cooperativity lowers the minimum synthesis gain required to lock in pluripotency.

### 3.2 Toggle-Switch Jacobian and Pitchfork Symmetry Breaking

Now consider the coupled 2D toggle switch connecting pluripotency factor $P$ (OCT4–SOX2–NANOG module) and differentiation factor $D$ (e.g., GATA6/CDX2) under mutual Hill repression:

$$\frac{dP}{dt} = \frac{\alpha_P}{1 + (D/K_D)^n} - \gamma_P P, \qquad \frac{dD}{dt} = \frac{\alpha_D}{1 + (P/K_P)^n} - \gamma_D D.$$

Linearizing around any fixed point $(P^*, D^*)$ yields the exact $2 \times 2$ Jacobian matrix:

$$\mathbf{J}(P^*, D^*) = \begin{pmatrix} -\gamma_P & -\dfrac{n \alpha_P (D^*/K_D)^{n-1}}{K_D [1 + (D^*/K_D)^n]^2} \\[12pt] -\dfrac{n \alpha_D (P^*/K_P)^{n-1}}{K_P [1 + (P^*/K_P)^n]^2} & -\gamma_D \end{pmatrix}.$$

First, observe that $\operatorname{Tr}(\mathbf{J}) = -(\gamma_P + \gamma_D) < 0$ everywhere in the positive quadrant: by Bendixson's criterion, a two-component mutual-repressor toggle switch **cannot sustain limit-cycle oscillations**; its bifurcations occur strictly via real eigenvalues crossing zero ($\det(\mathbf{J}) = 0$).

In the dimensionless symmetric case ($K_P = K_D = 1$, $\gamma_P = \gamma_D = 1$, $\alpha_P = \alpha_D = \alpha$), the symmetric co-expression steady state $P^* = D^* = s$ satisfies $s(1 + s^n) = \alpha$. Substituting $\alpha = s(1 + s^n)$ into the off-diagonal Jacobian entries simplifies $\mathbf{J}(s, s)$ to:

$$\mathbf{J}(s, s) = \begin{pmatrix} -1 & -g(s) \\ -g(s) & -1 \end{pmatrix}, \qquad g(s) = \frac{n s^n}{1 + s^n}.$$

Its eigenvalues are $\lambda_{\pm} = -1 \pm g(s)$, with eigenvectors $(1, -1)^\top$ (anti-symmetric fate splitting) and $(1, 1)^\top$ (symmetric co-expression). The symmetric progenitor state $(s, s)$ destabilizes via a **supercritical pitchfork bifurcation** precisely when $\lambda_+ > 0$:

$$g(s) = \frac{n s^n}{1 + s^n} > 1 \iff (n - 1) s^n > 1 \iff s > s_c = (n - 1)^{-1/n},$$

corresponding to critical synthesis $\alpha_c = s_c(1 + s_c^n) = \frac{n}{(n-1)^{1+1/n}}$ (for $n = 2$, $s_c = 1.00$ and $\alpha_c = 2.00$). Above $\alpha_c$, the anti-symmetric mode $(1, -1)^\top$ grows, driving the cell into either the pluripotent attractor $(P_{\text{high}}, D_{\text{low}})$ or the committed attractor $(P_{\text{low}}, D_{\text{high}})$.

### 3.3 Fokker–Planck Equation and Kramers–Waddington Barrier Height

Intrinsic transcriptional noise adds stochastic forcing to the deterministic field. In 1D, the Langevin SDE $dx = f(x)\,dt + \sqrt{2 D_{\text{noise}}}\,dW_t$ maps to the **Fokker–Planck equation** for probability density $P(x, t)$:

$$\frac{\partial P}{\partial t} = -\frac{\partial}{\partial x}\!\left[f(x) P - D_{\text{noise}}\frac{\partial P}{\partial x}\right] = -\frac{\partial J_P}{\partial x}.$$

Defining the 1D **Waddington potential** $U(x) = -\int_0^x f(u)\,du$ ($f(x) = -U'(x)$), setting $J_P = 0$ yields the Boltzmann-like stationary density $P_{\text{ss}}(x) = Z^{-1}\exp[-U(x)/D_{\text{noise}}]$. Stable fixed points ($U'' > 0$) form potential valleys while the separatrix $x_-^*$ ($U'' < 0$) forms a ridge of barrier height $\Delta U = U(x_-^*) - U(x_+^*) = \int_{x_-^*}^{x_+^*} f(u)\,du > 0$. Solving the constant-flux Kramers problem across $x_-^*$ gives the **noise-driven escape rate**:

$$k_{\text{escape}} = \frac{\sqrt{|U''(x_+^*)|\,|U''(x_-^*)|}}{2\pi}\,\exp\!\left(-\frac{\Delta U}{D_{\text{noise}}}\right).$$

In 2D+ non-gradient GRNs ($\nabla \times \mathbf{F} \ne \mathbf{0}$), transitions follow a **Freidlin–Wentzell quasipotential** $\Delta U_{\text{eff}}$ along the minimum-action path with the same exponential scaling $\exp(-\Delta U_{\text{eff}} / D_{\text{noise}})$.

## 4. Quantitative Scaling & Regime Comparison Table

| Circuit Dynamical Regime | Parameter Condition | Equilibria & Stability | Waddington Barrier $\Delta U$ | Noise-Induced Switching $k_{\text{escape}}$ | Biological Fate Interpretation |
| --- | --- | --- | --- | --- | --- |
| Monostable collapsed (1D) | $a < a_c(n)$ | Single stable $x_0^* = 0$ | None ($0$) | Immediate deterministic decay | Pluripotency core lost; committed state |
| Critical saddle-node (1D) | $a = a_c(n)$ | $x_0^* = 0$ + half-stable $x_c$ | $\Delta U \to 0^+$ | Critical slowing down ($\tau \to \infty$) | Tipping point of commitment |
| Deep bistable auto-activation | $a > a_c(n)$, $\Delta U \gg D_{\text{noise}}$ | Stable $0, x_+^*$; saddle $x_-^*$ | Scales $\propto \gamma(a - a_c)^{3/2}$ near onset | Exponentially suppressed $e^{-\Delta U/D}$ | Robust self-sustaining pluripotency |
| Sub-pitchfork toggle switch (2D) | $s < (n-1)^{-1/n}$ | Single stable symmetric $(s, s)$ | Single central basin | Fluctuations around co-expression | Primed/bipotent lineage co-expression |
| Super-pitchfork toggle switch (2D) | $s > (n-1)^{-1/n}$ | Saddle $(s,s)$ + 2 asymmetric valleys | Two symmetric/tilted valleys | Bimodal switching across separatrix | Mutually exclusive fate bifurcation |
| High-noise flickering regime | $\Delta U / D_{\text{noise}} \lesssim 1$ | Weakly separated modes | Comparable to noise variance | Rapid bidirectional hopping | Heterogeneous NANOG-high/low mosaic |

## 5. Worked Example: Saddle-Node Thresholds and Exact Waddington Barrier Height

Consider synthetic pluripotency circuit `SynthGRN-3A` governed by the 1D cooperative auto-activation ODE with $n = 2$, $\alpha_0 = 0$, $\gamma = 0.40\text{ h}^{-1}$, and maximal synthesis rate $\alpha = 1.00\text{ h}^{-1}$:

1. **Dimensionless synthesis strength:** $a = \alpha / \gamma = 1.00 / 0.40 = 2.50 > a_c(2) = 2.00$, confirming bistability.
2. **Fixed points:** Solving $x^2 - 2.50 x + 1 = 0$ yields:
   $$x_{\pm}^* = \frac{2.50 \pm \sqrt{6.25 - 4.00}}{2} = \frac{2.50 \pm 1.50}{2} \implies x_-^* = 0.500, \quad x_+^* = 2.000.$$
   Thus $x_0^* = 0$ and $x_+^* = 2.000$ are stable attractors separated by the unstable ridge $x_-^* = 0.500$.
3. **Exact Waddington barrier height:** Because $U'(x) = -f(x) < 0$ on $(x_-^*, x_+^*)$, the pluripotent valley sits lower than the separatrix ridge, so $\Delta U = U(x_-^*) - U(x_+^*) = +\int_{x_-^*}^{x_+^*} f(u)\,du$. Using the elementary antiderivative $\int \frac{u^2}{1 + u^2}\,du = u - \arctan(u)$:
   $$\frac{\Delta U}{\gamma} = \left[a\big(u - \arctan(u)\big) - \frac{u^2}{2}\right]_{0.500}^{2.000} = 2.50\big[(2.000 - 1.10715) - (0.500 - 0.46365)\big] - (2.000 - 0.125)$$
   $$\frac{\Delta U}{\gamma} = 2.50(0.89285 - 0.03635) - 1.875 = 2.14125 - 1.875 = +0.26625.$$
   Multiplying by $\gamma = 0.40\text{ h}^{-1}$ gives $\Delta U = 0.1065\text{ h}^{-1}$. Notice that halving $D_{\text{noise}}$ squares the exponential barrier suppression $\exp(\Delta U / D_{\text{noise}})$, explaining how reducing transcriptional noise sharply stabilizes pluripotent identity.

## 6. Model Breakdown & Experimental Confounders

1. **Multiplicative (state-dependent) transcriptional noise:** Discrete mRNA bursting and finite protein copy numbers generate state-dependent diffusion $D(x) \propto x$; in the Itô/Stratonovich Fokker–Planck equation, $D(x)$ introduces an extra $-\ln D(x)$ term into the effective potential that shifts stationary probability peaks away from deterministic ODE equilibria.
2. **Non-gradient curl flux in multi-gene networks:** Adding a third factor (e.g., OCT4–SOX2–NANOG–GATA6–FGF4) breaks detailed balance ($\nabla \times \mathbf{F} \ne \mathbf{0}$), so forward commitment paths and reverse reprogramming paths follow distinct minimum-action trajectories rather than retracing the same 1D saddle ridge.
3. **Slow chromatin-remodeling kinetics:** Hill functions assume rapid transcription-factor binding/unbinding equilibrium; when enhancer methylation or Polycomb silencing switches slower than protein turnover ($k_{\text{chrom}} \ll \gamma$), promoter memory adds non-Markovian hysteresis (Module 4).
4. **Cell-cycle dilution and asymmetric partitioning:** Periodic volume doubling and binomial protein partitioning at mitosis inject correlated extrinsic noise across daughter cells that differs from continuous white noise $dW_t$.
5. **Non-clinical and non-operational boundary:** All kinetic constants, attractors, and barriers are synthetic mathematical models; this reading provides no reprogramming recipe, genetic engineering protocol, or clinical claim.
