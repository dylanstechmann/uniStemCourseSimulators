# Quantitative Gene Regulatory Networks: Lac/Lambda Switches, Bistability, and Feed-Forward Dynamics

**Course:** Molecular Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Thermodynamic Operator Logic: The *lac* and $\lambda$ Switches

Gene regulatory networks (GRNs) wire transcription factors into feedback and feed-forward motifs that implement memory, rapid response, noise filtering, and pulse generation. Two canonical bacterial switches anchor thermodynamic operator modeling:
1. **The *lac* operon:** LacI tetramers bridge main ($O_1$) and auxiliary ($O_2, O_3$) operators via DNA looping, while allolactose/IPTG shifts the allosteric MWC balance toward inactive R-state repressor and cAMP–CRP recruits RNAP.
2. **Bacteriophage $\lambda$ lysis–lysogeny switch:** Cro and CI compete across $O_{R1}, O_{R2}, O_{R3}$ with cooperative CI dimer–dimer interactions ($\omega_{12} \approx -2\text{ to }-3\text{ kcal/mol}$) and octameric looping to $O_L$. CI positively autoregulates $P_{\text{RM}}$ at intermediate copy number while negatively autoregulating via $O_{R3}$ at high copy number to clamp lysogenic stability.

## 2. First-Principles Derivation: NAR Speedup, FFL Dynamics, and Toggle-Switch Stability

### A. Negative Autoregulation (NAR) Response-Time Speedup
Compare an unregulated (simple) gene against a negatively autoregulated (NAR) gene designed to reach the exact same steady-state concentration $X_{\text{ss}}$ under identical decay/dilution rate $\gamma$:
1. **Simple regulation:** $\frac{dX}{dt} = \beta_0 - \gamma X$ with $\beta_0 = \gamma X_{\text{ss}}$ and $X(0) = 0$ solves to $X(t) = X_{\text{ss}}(1 - e^{-\gamma t})$, crossing $X_{\text{ss}}/2$ at the decay-limited half-time:
   $$t_{1/2,\text{simple}} = \frac{\ln 2}{\gamma}.$$
2. **Strong step-repressed NAR:** Suppose the promoter transcribes at maximal rate $\beta_{\max} \gg \beta_0$ whenever $X < K$ and shuts off sharply once $X \ge K = X_{\text{ss}}$ ($\frac{dX}{dt} = \beta_{\max}\Theta(K - X) - \gamma X$). Defining unrepressed ceiling $X_{\max} = \beta_{\max}/\gamma > X_{\text{ss}}$, the rising trajectory follows $X(t) = X_{\max}(1 - e^{-\gamma t})$ until hitting $K$. Setting $X(t_{1/2,\text{NAR}}) = X_{\text{ss}}/2$ yields:
   $$t_{1/2,\text{NAR}} = \frac{1}{\gamma}\ln\!\left(\frac{X_{\max}}{X_{\max} - X_{\text{ss}}/2}\right) \xrightarrow{X_{\text{ss}} \ll X_{\max}} \frac{X_{\text{ss}}}{2 \beta_{\max}} = \frac{1}{2\gamma}\frac{X_{\text{ss}}}{X_{\max}} \ll t_{1/2,\text{simple}}.$$
3. **Graded Hill NAR around steady state:** For smooth Hill repression $\frac{dX}{dt} = \frac{\beta_{\max}}{1 + (X/K)^n} - \gamma X \equiv f(X) - \gamma X$, linearizing small perturbations $\delta X = X - X_{\text{ss}}$ gives $\frac{d(\delta X)}{dt} = -(\gamma + |f'(X_{\text{ss}})|)\,\delta X$. Defining logarithmic feedback gain $H = \left|\frac{d\ln f}{d\ln X}\right|_{X_{\text{ss}}} = \frac{n (X_{\text{ss}}/K)^n}{1 + (X_{\text{ss}}/K)^n}$, the local relaxation half-time obeys:
   $$t_{1/2,\text{NAR,local}} = \frac{\ln 2}{\gamma(1 + H)}.$$
   At moderate repression where $H = 1$ (e.g., $n = 2$ at $X_{\text{ss}} = K$), NAR cuts response time **precisely in half** ($t_{1/2,\text{NAR}} = \frac{1}{2} t_{1/2,\text{simple}}$), accelerating adaptation without paying the energetic cost of faster protein degradation.

### B. Feed-Forward Loop (FFL) ODEs: C1-FFL Persistence Detection vs. I1-FFL Pulse Generation
A three-node FFL wires master input $X$ directly to $Z$ and indirectly through intermediate $Y$ ($X \to Y$, $X \to Z$, $Y \to Z$):

1. **Coherent Type-1 FFL (C1-FFL) with AND gate:** Both $X$ and $Y$ activate $Z$. Upon a step ON of $X$ at $t = 0$ ($Y(0) = 0$), intermediate $Y$ obeys $\frac{dY}{dt} = \beta_Y - \gamma_Y Y$, yielding $Y(t) = Y_{\text{ss}}(1 - e^{-\gamma_Y t})$ with $Y_{\text{ss}} = \beta_Y / \gamma_Y$. Target $Z$ turns on only when $Y(t)$ crosses threshold $K_{YZ} < Y_{\text{ss}}$:
   $$Y_{\text{ss}}\left(1 - e^{-\gamma_Y \tau_{\text{delay}}}\right) = K_{YZ} \implies \tau_{\text{delay}} = \frac{1}{\gamma_Y}\ln\!\left(\frac{Y_{\text{ss}}}{Y_{\text{ss}} - K_{YZ}}\right).$$
   Brief input glitches of $X$ shorter than $\tau_{\text{delay}}$ fail to activate $Z$ (**persistence filtering**), whereas removing $X$ immediately violates the AND gate and shuts off $Z$ with zero delay (**sign-sensitive delay**).
2. **Incoherent Type-1 FFL (I1-FFL) pulse generator and fold-change detection:** Here $X$ rapidly activates $Z$ while slowly activating repressor $Y$, which then inhibits $Z$:
   $$\frac{dY}{dt} = \beta_Y X - \gamma_Y Y, \qquad \frac{dZ}{dt} = \frac{\beta_Z X}{1 + Y / K_{YZ}} - \gamma_Z Z.$$
   When $X$ steps up from $X_0$ to $c X_0$, $Z$ initially surges before $Y$ accumulates to repress it back down, producing a **temporal pulse**. Deep in the strong-repression regime ($Y \gg K_{YZ}$), $1 + Y/K_{YZ} \approx Y/K_{YZ}$; rescaling $\tilde{Y} = Y / X$ makes $\frac{d\tilde{Y}}{dt} = \beta_Y - \gamma_Y \tilde{Y}$ and $\frac{dZ}{dt} \approx \frac{\beta_Z K_{YZ}}{\tilde{Y}} - \gamma_Z Z$ completely **invariant to absolute $X$**, proving **exact Weber fold-change detection** (identical pulse height and shape whenever $X$ increases by the same ratio $c$).

### C. Gardner Mutual-Repression Toggle-Switch Stability and Pitchfork Bifurcation
Consider two mutually repressing genes in dimensionless concentration units ($u, v$ scaled by $K$) and scaled time $\tau = \gamma t$:

$$\frac{du}{d\tau} = \frac{\alpha_1}{1 + v^n} - u, \qquad \frac{dv}{d\tau} = \frac{\alpha_2}{1 + u^m} - v.$$

For a symmetric toggle ($\alpha_1 = \alpha_2 = \alpha$, $n = m$), nullclines intersect at a unique symmetric fixed point $u^* = v^*$ solving $u^*(1 + (u^*)^n) = \alpha$. Defining $f(x) = \frac{\alpha}{1 + x^n}$ with derivative $f'(x) = -\frac{n \alpha x^{n-1}}{(1 + x^n)^2} = -\frac{n (u^*)^n}{1 + (u^*)^n}$ at $x = u^*$, the Jacobian at $(u^*, u^*)$ is:

$$J = \begin{pmatrix} -1 & f'(u^*) \\ f'(u^*) & -1 \end{pmatrix}, \qquad \operatorname{Tr}(J) = -2 < 0, \qquad \det(J) = 1 - \left[f'(u^*)\right]^2.$$

Because $\operatorname{Tr}(J) = -2 < 0$ identically, the 2-gene symmetric toggle cannot undergo Hopf oscillations; its eigenvalues $\lambda_{\pm} = -1 \pm |f'(u^*)|$ are purely real. The symmetric state becomes an unstable saddle—bifurcating into two stable asymmetric memory states via a **supercritical pitchfork bifurcation**—precisely when $\det(J) < 0$, i.e., $|f'(u^*)| > 1$:
- For $n = 1$, $|f'(u^*)| = \frac{u^*}{1 + u^*} < 1$ for all $\alpha > 0$: **bistability is mathematically impossible without cooperativity ($n > 1$)**.
- For any $n > 1$, setting $|f'(u_c^*)| = \frac{n (u_c^*)^n}{1 + (u_c^*)^n} = 1$ gives $(u_c^*)^n = \frac{1}{n - 1}$, so $u_c^* = (n - 1)^{-1/n}$. Substituting into $\alpha_c = u_c^*(1 + (u_c^*)^n) = u_c^* \frac{n}{n - 1}$ proves the exact general **bistability threshold**:
  $$\alpha_c(n) = \frac{n}{(n - 1)^{1 - 1/n}}.$$
  For $n = 2$, $\alpha_c(2) = 2$; for $n = 3$, $\alpha_c(3) = 3 / 2^{2/3} = 1.890$.

## 3. Worked Example: Toggle Bifurcation, NAR Speedup, and C1-FFL Delay

Consider synthetic regulatory module `SynthToggle-10A` ($n = m = 2$, $\gamma = 0.050\text{ min}^{-1}$).

1. **Toggle bifurcation check ($\alpha_c(2) = 2$):**
   - **Monostable ($\alpha = 1.80 < 2$):** Solving $u(1 + u^2) = 1.80$ gives $u^* \approx 0.946 < 1$ and $|f'(u^*)| = 2(0.946)^2 / (1 + 0.946^2) = 0.945 < 1$ ($\lambda_+ = -0.055 < 0$, single stable point).
   - **Bistable ($\alpha = 5.00 > 2$):** Solving $u(1 + u^2) = 5.00$ gives $u^* \approx 1.515 > 1$ and $|f'(u^*)| = 1.393 > 1$ (unstable saddle). Asymmetric stable attractors solve $u = 5/(1+v^2)$ and $v = 5/(1+u^2)$, giving $(4.79, 0.209)$ and $(0.209, 4.79)$—a $22.9\times$ memory ratio.
2. **NAR response-time speedup ($\gamma = 0.050\text{ min}^{-1}$):** Simple regulation takes $t_{1/2,\text{simple}} = \ln 2 / 0.050 = 13.86\text{ min}$. Linearized NAR at $H = 1$ halves this to $6.93\text{ min}$, while strong step-repressed NAR ($X_{\max} = 5 X_{\text{ss}}$) reaches $X_{\text{ss}}/2$ in $t_{1/2,\text{NAR}} = \frac{1}{0.050}\ln(5 / 4.5) = 2.107\text{ min}$ ($6.58\times$ speedup).
3. **C1-FFL persistence delay:** With $Y_{\text{ss}} = 100\text{ nM}$, $\gamma_Y = 0.100\text{ min}^{-1}$, and $K_{YZ} = 40.0\text{ nM}$:
   $$\tau_{\text{delay}} = \frac{1}{0.100}\ln\!\left(\frac{100}{100 - 40}\right) = 10.0\ln(1.6667) = 5.108\text{ min},$$
   filtering out transient $X$ pulses shorter than $5.11\text{ min}$ while shutting off immediately when $X$ vanishes.

## 4. Quantitative Scaling & Regime Comparison Table

| Network Motif & Regime | Controlling Parameter / Criterion | Scaling Law | Dynamical & Functional Outcome |
| --- | --- | --- | --- |
| Simple unregulated gene | Decay/dilution rate $\gamma$ | $t_{1/2,\text{simple}} = \ln 2 / \gamma$ | Slow relaxation locked to cell-cycle dilution or degradation |
| Negative autoregulation (NAR) | Gain $H$ or ratio $X_{\text{ss}}/X_{\max}$ | $t_{1/2,\text{NAR}} = \frac{\ln 2}{\gamma(1+H)}$ or $\frac{1}{\gamma}\ln\!\left(\frac{X_{\max}}{X_{\max}-X_{\text{ss}}/2}\right)$ | Faster rise time and reduced steady-state expression variance |
| C1-FFL (AND gate) | Threshold ratio $K_{YZ} / Y_{\text{ss}}$ | $\tau_{\text{delay}} = \gamma_Y^{-1}\ln\!\left(\frac{Y_{\text{ss}}}{Y_{\text{ss}}-K_{YZ}}\right)$ | Sign-sensitive persistence detector; instant shutoff on input loss |
| I1-FFL (strong repression) | $Y \gg K_{YZ}$, step fold $c = X_1/X_0$ | $\tilde{Y} = Y/X$ invariant to $X_0$ | Adaptive temporal pulse and exact Weber fold-change detection |
| Non-cooperative toggle | Hill exponent $n = 1$ | $|f'(u^*)| = u^*/(1 + u^*) < 1$ | Strictly monostable regardless of synthesis strength $\alpha$ |
| Cooperative Gardner toggle | $n > 1$ and $\alpha > \alpha_c(n) = \frac{n}{(n-1)^{1-1/n}}$ | $\lambda_+ = -1 + |f'(u^*)| > 0$ | Pitchfork bifurcation into two heritable asymmetric memory states |

## 5. Model Breakdown & Experimental Confounders

Deterministic 2-variable Hill ODEs break down under four experimental confounders:

1. **Stochastic barrier crossing at low copy numbers:** Finite-molecule transcriptional bursts create random noise flips between toggle-switch attractors, converting deterministic permanent memory into finite mean switching lifetimes.
2. **Transcription–translation delays and transcriptional oscillations:** Inserting explicit mRNA synthesis/folding delays $\tau_d$ into strong NAR loops can destabilize the steady state into damped or sustained oscillations absent from delay-free 1D ODEs.
3. **Host growth-rate feedback and metabolic load:** High repressor overexpression ($\alpha \gg 1$) slows host growth rate $\mu$, coupling cell-division dilution $\gamma$ back into synthesis strength and shifting apparent bifurcation points asymmetrically.
4. **Strict non-operational scope boundaries:** All bifurcation thresholds, Hill parameters, and delay times are original synthetic mathematical models; engineered probiotic circuits, clinical gene-circuit therapeutics, and wet-lab plasmid assembly protocols are strictly excluded.
