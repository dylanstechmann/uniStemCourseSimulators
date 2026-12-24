# Hill Gene-Regulatory ODE Networks: Toggle Switch & Negative Autoregulation

## Learning aims

Cellular phenotypes emerge from dynamic networks of transcription factors that activate or repress one another's synthesis. Ordinary Differential Equation (ODE) models built from Hill regulatory functions capture how nonlinear binding cooperativity, transcription/degradation kinetics, and feedback topology generate rapid response times, noise buffering, bistable memory switches, and oscillations. In this module we derive the Hill activation and repression laws from quasi-steady-state transcription-factor binding, analyze response-time acceleration under negative autoregulation, and derive nullclines, fixed points, and Jacobian stability for the Gardner-Collins mutual-repression toggle switch.

## Hill kinetics for transcriptional activation and repression

Consider a promoter $P$ that binds $n$ molecules of a transcription factor $X$ cooperatively in a single effective step with dissociation constant $K$ (concentration yielding half-maximal binding, in $\mathrm{nM}$):

$$P + n X \underset{k_{\mathrm{off}}}{\overset{k_{\mathrm{on}}}{\rightleftharpoons}} P X_n, \qquad K^n = \frac{k_{\mathrm{off}}}{k_{\mathrm{on}}}.$$

At quasi-steady state ($k_{\mathrm{on}} [P][X]^n = k_{\mathrm{off}} [P X_n]$) with conserved total promoter concentration $[P]_{\mathrm{tot}} = [P] + [P X_n]$, the **fractional promoter occupancy** $\theta(x)$ (with $x = [X]$) is the activating Hill function:

$$\theta_{\mathrm{act}}(x) = \frac{[P X_n]}{[P]_{\mathrm{tot}}} = \frac{x^n}{K^n + x^n} = \frac{1}{1 + (K / x)^n}.$$

Conversely, if binding of $X$ blocks RNA polymerase recruitment (repression), transcription is proportional to the *unbound* promoter fraction:

$$\theta_{\mathrm{rep}}(x) = \frac{[P]}{[P]_{\mathrm{tot}}} = \frac{K^n}{K^n + x^n} = \frac{1}{1 + (x / K)^n}.$$

Notice three universal features of the Hill function:
1. At $x = K$, $\theta_{\mathrm{act}}(K) = \theta_{\mathrm{rep}}(K) = 0.50$ regardless of the Hill coefficient $n$.
2. As $n$ increases ($n = 1$ hyperbolic Michaelis-Menten, $n = 2$ dimeric cooperativity, $n = 4$ tetrameric cooperativity), the transition around $x = K$ steepens into an ultrasensitive switch. Specifically, the logarithmic sensitivity (steepness) at the midpoint $x = K$ is $\left.\frac{d \ln \theta_{\mathrm{act}}}{d \ln x}\right|_{x=K} = n / 2$, and the ratio of input concentrations spanning $10\%$ to $90\%$ activation shrinks rapidly as $x_{90} / x_{10} = 81^{1/n}$ (falling from $81$-fold at $n = 1$ to $9$-fold at $n = 2$ and $3$-fold at $n = 4$).
3. In real promoters, $n$ is an effective *phenomenological* steepness parameter bounded by (and usually smaller than) the number of physical binding sites unless kinetic proofreading or sequestration mechanisms amplify ultrasensitivity.

## Derivation: Negative autoregulation speedup and toggle-switch bistability

### 1. Simple regulation vs. negative autoregulation response time

For a constitutively expressed protein $y(t)$ synthesized at constant rate $\beta$ and removed by first-order dilution/degradation at rate $\gamma$ ($\mathrm{min}^{-1}$):

$$\begin{aligned}
\frac{dy}{dt} &= \beta - \gamma y, \qquad y(0) = 0, \\
y(t) &= y_{\mathrm{ss}}\big(1 - \exp(-\gamma t)\big), \qquad y_{\mathrm{ss}} = \frac{\beta}{\gamma}.
\end{aligned}$$

The **response time** $t_{1/2}$ required to reach half of steady state ($y(t_{1/2}) = y_{\mathrm{ss}} / 2$) depends *solely* on degradation rate $\gamma$, not on production rate $\beta$:

$$t_{1/2}^{(\mathrm{simple})} = \frac{\ln 2}{\gamma}.$$

Now suppose the protein represses its own promoter strongly (negative autoregulation with steep Hill repression, threshold $K \ll \beta_{\mathrm{NAR}} / \gamma$). While $y(t) < K$, repression is inactive so synthesis runs at full maximum speed $\frac{dy}{dt} \approx \beta_{\mathrm{NAR}} - \gamma y \approx \beta_{\mathrm{NAR}}$, rising linearly until it hits the steady state $y_{\mathrm{ss}} \approx K$ where repression turns off further growth. Matching steady states ($K = y_{\mathrm{ss}}$) by using a stronger promoter $\beta_{\mathrm{NAR}} > \beta$ gives a much faster rise time:

$$t_{1/2}^{(\mathrm{NAR})} \approx \frac{K}{2 \beta_{\mathrm{NAR}}} = \frac{\gamma}{2 \beta_{\mathrm{NAR}} / K} \cdot \frac{1}{\gamma} \ll \frac{\ln 2}{\gamma}.$$

For moderate repression near the steady state $y^*$ of $\frac{dy}{dt} = \frac{\beta K^n}{K^n + y^n} - \gamma y$, linearizing $y(t) = y^* + \delta y$ gives effective relaxation rate

$$\begin{aligned}
\frac{d(\delta y)}{dt} &= -\left(\gamma + \frac{\beta n K^n (y^*)^{n-1}}{(K^n + (y^*)^n)^2}\right) \delta y = -\gamma_{\mathrm{eff}} \, \delta y, \\
\gamma_{\mathrm{eff}} &= \gamma\left(1 + n \frac{(y^*)^n}{K^n + (y^*)^n}\right) > \gamma.
\end{aligned}$$

Negative feedback strictly increases the local decay eigenvalue magnitude $\gamma_{\mathrm{eff}}$, speeding up response and suppressing slow parameter drift!

### 2. Mutual-repression genetic toggle switch and bistability condition

Consider two transcription factors $u(t)$ and $v(t)$ that mutually repress one another symmetrically with maximum synthesis rate $\alpha$, degradation rate $\gamma = 1$ (rescaled dimensionless time), dissociation constant $K = 1$, and Hill cooperativity $n$:

$$\begin{aligned}
\frac{du}{dt} &= \frac{\alpha}{1 + v^n} - u, \\
\frac{dv}{dt} &= \frac{\alpha}{1 + u^n} - v.
\end{aligned}$$

The nullclines ($\frac{du}{dt} = 0$ and $\frac{dv}{dt} = 0$) are $u = \frac{\alpha}{1 + v^n}$ and $v = \frac{\alpha}{1 + u^n}$. A symmetric fixed point $(u^*, u^*)$ always exists where $u^*(1 + (u^*)^n) = \alpha$. To determine when this symmetric state loses stability and bifurcates into **two stable asymmetric states** (High-$u$/Low-$v$ and Low-$u$/High-$v$ cellular memory), compute the $2 \times 2$ Jacobian matrix at $(u^*, u^*)$:

$$J(u^*, u^*) = \begin{pmatrix} -1 & -s \\ -s & -1 \end{pmatrix}, \qquad s = \left|\frac{\partial}{\partial v}\!\left(\frac{\alpha}{1 + v^n}\right)\right|_{v = u^*} = \frac{n (u^*)^n}{1 + (u^*)^n}.$$

The eigenvalues of $J$ are $\lambda_{1,2} = -1 \pm s$. The symmetric fixed point becomes an unstable saddle (creating pitchfork bistability) precisely when $\lambda_1 = -1 + s > 0$, i.e., $s > 1$:

$$\begin{aligned}
\frac{n (u^*)^n}{1 + (u^*)^n} &> 1 \iff (n - 1)(u^*)^n > 1.
\end{aligned}$$

Look at the profound mathematical consequence:
- If $n = 1$ (no cooperativity), $(1 - 1) u^* = 0 < 1$ **for every positive $\alpha$**! A symmetric monomeric mutual-repression circuit **can never be bistable**!
- For $n = 2$, bistability requires $(u^*)^2 > 1 \implies u^* > 1$, which occurs precisely when $\alpha = u^*(1 + (u^*)^2) > 1(1 + 1) = 2$!

## Fully worked example

1. **Cooperative Hill activation ($n = 2$, $K = 20\ \mathrm{nM}$):**
   At activator concentrations $x = 10, 20, 40\ \mathrm{nM}$:

$$\begin{aligned}
\theta(10) &= \frac{10^2}{20^2 + 10^2} = \frac{100}{500} = 0.20, \\
\theta(20) &= \frac{20^2}{20^2 + 20^2} = \frac{400}{800} = 0.50, \\
\theta(40) &= \frac{40^2}{20^2 + 40^2} = \frac{1{,}600}{2{,}000} = 0.80.
\end{aligned}$$

Quadrupling $x$ from $10$ to $40\ \mathrm{nM}$ drives promoter occupancy from $20\%$ to $80\%$.

2. **Toggle switch stability check at $n = 2$, $\alpha = 10$:**
   At the symmetric fixed point, $u^*(1 + (u^*)^2) = 10 \implies u^* = 2.0$ (since $2(1 + 4) = 10$ exactly!). Evaluating the off-diagonal Jacobian slope:

$$s = \frac{2 \times (2.0)^2}{1 + (2.0)^2} = \frac{8}{5} = 1.60 > 1.$$

The eigenvalues are $\lambda_1 = -1 + 1.60 = +0.60 > 0$ and $\lambda_2 = -1 - 1.60 = -2.60 < 0$. Because $\lambda_1 > 0$, $(2.0, 2.0)$ is an unstable saddle point separating two stable memory attractors (High-$u$ near $(9.9, 0.1)$ and High-$v$ near $(0.1, 9.9)$).

3. **Simple gene-expression response time:**
   For a synthetic protein with degradation/dilution rate $\gamma = 0.02\ \mathrm{min}^{-1}$ and synthesis rate $\beta = 4.0\ \mathrm{nM/min}$, the steady-state concentration is $y_{\mathrm{ss}} = 4.0 / 0.02 = 200\ \mathrm{nM}$, and the simple-regulation rise half-time is $t_{1/2} = \ln 2 / 0.02 = 34.66\ \mathrm{min}$. Under linearized negative autoregulation with $n = 2$ operating at $y^* = K$ ($\theta = 0.50$), the local effective rate doubles to $\gamma_{\mathrm{eff}} = 0.02(1 + 2 \times 0.50) = 0.04\ \mathrm{min}^{-1}$, halving the local relaxation time to $17.33\ \mathrm{min}$.

## Regimes, model breakdown and non-clinical scope

Deterministic Hill ODE models accurately capture average population dynamics when molecule copy numbers are large ($N \gg 100$ per cell), transcription-factor binding equilibrates rapidly compared to protein turnover, and spatial diffusion across the cell is fast. They break down when:
- **Copy numbers are small** (e.g., $1$–$20$ mRNA transcripts or a single gene promoter switching slowly), where intrinsic discrete randomness produces bimodal expression or spontaneous toggle-switch flipping (treated in Module 11).
- **Transcription and translation delays** ($\tau_{\mathrm{delay}}$) are comparable to degradation times, turning damped negative autoregulation into sustained delayed oscillations (e.g., Hes1 or p53 oscillators).
- **Resource competition** (shared ribosomes or RNA polymerases) couples nominally independent synthetic circuits.

All regulatory rates, Hill constants, and toggle-switch parameters in this module are synthetic-original teaching models. They are strictly formative and non-clinical and do not represent engineered therapeutic gene circuits, biosafety-reviewed genetic constructs, or wet-lab synthetic biology protocols.
