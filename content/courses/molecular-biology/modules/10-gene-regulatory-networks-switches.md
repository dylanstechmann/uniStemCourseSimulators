# Quantitative Gene Regulatory Networks: Lac/Lambda Switches, Bistability, and Feed-Forward Dynamics

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Thermodynamic Operator Logic: The *lac* and $\lambda$ Switches

Gene regulatory networks couple transcription factors into feedback and feed-forward motifs capable of memory, noise filtering, and temporal pulse generation. Two foundational bacterial paradigms illustrate exact statistical-mechanical switching:
1. **The *lac* operon:** LacI tetramers repress transcription via main ($O_1$) and auxiliary ($O_2, O_3$) operators through DNA looping. Allolactose (or synthetic IPTG analog) binds LacI with dissociation constant $K_I$, shifting the allosteric MWC equilibrium toward an inactive R-state that cannot bind operator DNA, while cAMP–CRP activates RNAP recruitment at an adjacent site.
2. **Bacteriophage $\lambda$ lysis–lysogeny switch:** Cro and CI (cI repressor) compete over three tandem operators ($O_{R1}, O_{R2}, O_{R3}$) with graded affinities and cooperative CI dimer–dimer interactions ($\omega_{12} \approx -2\text{ to }-3\text{ kcal/mol}$) plus octameric looping to $O_L$. CI activates its own promoter $P_{\text{RM}}$ at moderate copy number while repressing Cro's $P_{\text{R}}$; at high CI, $O_{R3}$ occupancy auto-represses $P_{\text{RM}}$ to stabilize lysogeny against random fluctuations.

## 2. Mutual-Repression Toggle Switch: Nullclines and Bistability Threshold

Consider two mutually repressing genes encoding repressors $u$ and $v$ (scaled in units of their half-maximal repression constant $K$ and scaled time $\tau = \gamma t$):

$$\frac{du}{d\tau} = \frac{\alpha_1}{1 + v^n} - u, \qquad \frac{dv}{d\tau} = \frac{\alpha_2}{1 + u^m} - v,$$

where $\alpha_1, \alpha_2$ are dimensionless maximal synthesis strengths and $n, m$ are Hill cooperativity exponents.

At steady state ($du/d\tau = dv/d\tau = 0$), the two **nullclines** are $u = \alpha_1 / (1 + v^n)$ and $v = \alpha_2 / (1 + u^m)$. For a **symmetric toggle switch** ($\alpha_1 = \alpha_2 = \alpha$, $n = m$), there is always a symmetric fixed point $u^* = v^*$ solving $u^*(1 + (u^*)^n) = \alpha$.

When does this symmetric fixed point become unstable (a saddle point), creating **bistability** (two stable states: high-$u$/low-$v$ and low-$u$/high-$v$)? Linearizing the Jacobian at $u^* = v^*$:

$$J = \begin{pmatrix} -1 & f'(u^*) \\ f'(u^*) & -1 \end{pmatrix}, \qquad f(x) = \frac{\alpha}{1 + x^n}, \qquad f'(x) = -\frac{n \alpha x^{n-1}}{(1 + x^n)^2}.$$

The eigenvalues are $\lambda_{\pm} = -1 \pm |f'(u^*)|$. The symmetric state loses stability—and two asymmetric stable attractors bifurcate (pitchfork bifurcation)—whenever $|f'(u^*)| > 1$:
- If $n = 1$ (no cooperativity), $|f'(u^*)| = \frac{\alpha}{(1 + u^*)^2} = \frac{u^*}{1 + u^*} < 1$ always! **A non-cooperative ($n = 1$) toggle switch can never be bistable.**
- If $n = 2$, $u^* = \alpha / (1 + (u^*)^2) \implies \frac{\alpha}{1 + (u^*)^2} = u^*$, so $|f'(u^*)| = \frac{2 (u^*)^2}{1 + (u^*)^2} > 1$ precisely when $(u^*)^2 > 1$, i.e., $u^* > 1$, which occurs whenever:

$$\alpha > 2.$$

Thus, **both cooperativity ($n > 1$) and sufficient synthesis strength ($\alpha > 2$ for $n = 2$)** are mathematically required for genetic toggle-switch memory!

## 3. Feed-Forward Loops (FFLs): Sign-Sensitive Delay vs. Pulse Generation

A three-node **feed-forward loop** consists of master regulator $X$, intermediate regulator $Y$, and target $Z$ ($X \to Y$, $X \to Z$, and $Y \to Z$). Depending on signs and promoter logic (AND vs. OR), two motifs exhibit sharply distinct dynamics:
1. **Coherent Type-1 FFL (C1-FFL) with AND gate:** $X$ activates $Y$, and *both* $X$ and $Y$ are required to turn on $Z$. When $X$ turns ON, $Z$ must wait until $Y$ accumulates above its activation threshold $K_{YZ}$—creating a **persistence-detector delay** $\tau_{\text{delay}} = \gamma_Y^{-1} \ln\!\left(\frac{Y_{\text{ss}}}{Y_{\text{ss}} - K_{YZ}}\right)$ that filters out brief spurious pulses of $X$. When $X$ turns OFF, $Z$ shuts off immediately (sign-sensitive delay!).
2. **Incoherent Type-1 FFL (I1-FFL):** $X$ rapidly activates $Z$ directly while slowly activating repressor $Y$, which then shuts $Z$ back down after $Y$ accumulates—generating an **exact temporal pulse** and **fold-change detection** in $Z$.

## 4. Worked Example: Toggle-Switch Bifurcation and C1-FFL Delay

Consider a synthetic symmetric toggle switch `SynthToggle-10A` with $n = m = 2$ and degradation rate $\gamma = 0.050\text{ min}^{-1}$.

1. **Bistability threshold check:**
   - Case A ($\alpha = 1.80$): Since $\alpha < 2$, only one symmetric monostable state exists: solving $u(1 + u^2) = 1.80$ gives $u^* \approx 0.946 < 1$, with $|f'(u^*)| = 2(0.946)^2 / (1 + 0.946^2) = 0.945 < 1$ (stable monostable).
   - Case B ($\alpha = 5.00$): Since $\alpha > 2$, the symmetric point solves $u(1 + u^2) = 5.00 \implies u^* \approx 1.515 > 1$, giving $|f'(u^*)| = 2(1.515)^2 / (1 + 1.515^2) = 1.393 > 1$ (unstable saddle!). Asymmetric stable states satisfy $u = 5 / (1 + v^2)$ and $v = 5 / (1 + u^2)$, giving $(u_{\text{high}}, v_{\text{low}}) \approx (4.79, 0.209)$ and $(0.209, 4.79)$—a $22.9\times$ ON/OFF memory ratio!
2. **C1-FFL delay calculation:** Suppose $Y$ starts at $0$ upon $X$ activation, approaches steady state $Y_{\text{ss}} = 100\text{ nM}$ with decay rate $\gamma_Y = 0.100\text{ min}^{-1}$, and $Z$'s AND gate requires $Y \ge K_{YZ} = 40.0\text{ nM}$. Then:
   $$\tau_{\text{delay}} = \frac{1}{0.100}\ln\!\left(\frac{100}{100 - 40}\right) = 10.0 \ln(1.6667) = 5.108\text{ min}.$$
   Any input pulse of $X$ shorter than $5.11\text{ min}$ is rejected before $Z$ turns on.

## 5. Model Assumptions and Non-Operational Boundaries

Deterministic ODE nullclines neglect discrete low-copy-number stochastic switching between attractors (which causes spontaneous state flips in small cells), plasmid copy-number fluctuations, and host metabolic load. All toggle and FFL parameters are synthetic mathematical models; no engineered probiotic circuits, biocontainment claims, or therapeutic genetic-circuit designs are provided.
