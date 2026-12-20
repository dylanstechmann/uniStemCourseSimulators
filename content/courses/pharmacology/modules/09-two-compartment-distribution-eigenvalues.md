# Two-Compartment Synthetic Mass-Balance ODEs and Bi-Exponential Eigenvalues

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Multi-Exponential Mixing Beyond Single-Chamber Idealizations

Following an instantaneous impulse mass $M_0$ into a central sampled chamber ($V_c \equiv V_1$), real multi-chamber transport networks rarely decay as a single straight line on a semi-logarithmic plot. Instead, central concentration $C_1(t)$ exhibits a rapid initial drop (**distribution phase**, rate $\alpha$) as solute partitions reversibly into a slower-equilibrating peripheral chamber ($V_2$), followed by a flatter log-linear tail (**terminal elimination phase**, rate $\beta < \alpha$) once central and peripheral chambers establish a pseudo-equilibrium ratio. The mammillary two-compartment ODE model captures these coupled dynamics exactly through three first-order micro-rate constants: irreversible central exit $k_{10} = CL / V_c$, central-to-peripheral transfer $k_{12}$, and peripheral-to-central return $k_{21}$.

## 2. First-Principles Derivation: Matrix Eigenvalues, Bi-Exponential Impulse Response, and Volume Hierarchy

### 2.1 Coupled Linear Matrix ODE and Characteristic Eigenvalues ($\alpha, \beta$)

Denoting central solute mass $A_1(t) = V_c C_1(t)$ and peripheral solute mass $A_2(t)$ with elimination restricted to the central chamber ($k_{20} = 0$), mass conservation yields the coupled linear ODE system:

$$\frac{d}{dt}\begin{pmatrix} A_1 \\ A_2 \end{pmatrix} = \mathbf{K}\begin{pmatrix} A_1 \\ A_2 \end{pmatrix}, \qquad \mathbf{K} = \begin{pmatrix} -(k_{10} + k_{12}) & k_{21} \\ k_{12} & -k_{21} \end{pmatrix}.$$

Seeking exponential eigenmodes $e^{\lambda t}$ solves the characteristic polynomial $\det(\mathbf{K} - \lambda\mathbf{I}) = 0$:

$$\lambda^2 - \text{tr}(\mathbf{K})\,\lambda + \det(\mathbf{K}) = \lambda^2 + (k_{10} + k_{12} + k_{21})\lambda + k_{10} k_{21} = 0.$$

Writing the two negative eigenvalues as $\lambda_1 = -\alpha$ and $\lambda_2 = -\beta$ (with positive hybrid macroconstants $\alpha > \beta > 0$) yields Vieta's exact trace and determinant invariants:

$$\alpha + \beta = k_{10} + k_{12} + k_{21}, \qquad \alpha\beta = k_{10} k_{21},$$

with explicit closed-form roots:

$$\alpha, \beta = \frac{(k_{10} + k_{12} + k_{21}) \pm \sqrt{(k_{10} + k_{12} + k_{21})^2 - 4 k_{10} k_{21}}}{2}.$$

Two strict algebraic inequalities follow directly from the characteristic polynomial $P(\lambda) = \lambda^2 + (k_{10} + k_{12} + k_{21})\lambda + k_{10} k_{21}$:
1. **Strictly real, distinct decay modes:** Rewriting the discriminant as $\Delta = (k_{10} + k_{12} - k_{21})^2 + 4 k_{12} k_{21} > 0$ proves that two-compartment mammillary kinetics never oscillates; both eigenvalues are strictly real and negative whenever $k_{10}, k_{12}, k_{21} > 0$.
2. **Strict interlacing bound ($\beta < k_{21} < \alpha$):** Evaluating $P(\lambda)$ at $\lambda = -k_{21}$ gives $P(-k_{21}) = k_{21}^2 - (k_{10} + k_{12} + k_{21})k_{21} + k_{10} k_{21} = -k_{12} k_{21} < 0$. Because $P(\lambda)$ is an upward-opening parabola with roots $-\alpha$ and $-\beta$, any point where $P < 0$ must lie strictly between its roots: $-\alpha < -k_{21} < -\beta < 0$, hence $0 < \beta < k_{21} < \alpha$. Evaluating $P(-k_{10}) = -k_{10} k_{12} < 0$ likewise proves $0 < \beta < k_{10} < \alpha$.

### 2.2 Bi-Exponential Impulse Response and Micro-Rate Recovery

Apply the Laplace transform $\hat{A}_i(s) = \int_0^\infty A_i(t) e^{-st}\,dt$ to the matrix ODE with impulse initial condition $A_1(0^+) = M_0$, $A_2(0^+) = 0$:

$$(s + k_{10} + k_{12})\hat{A}_1 - k_{21}\hat{A}_2 = M_0, \qquad (s + k_{21})\hat{A}_2 = k_{12}\hat{A}_1.$$

Substituting $\hat{A}_2 = \frac{k_{12}}{s + k_{21}}\hat{A}_1$ into the first equation and recognizing the denominator as $(s + \alpha)(s + \beta)$ yields:

$$\hat{A}_1(s) = M_0\,\frac{s + k_{21}}{(s + \alpha)(s + \beta)}, \qquad \hat{A}_2(s) = M_0\,\frac{k_{12}}{(s + \alpha)(s + \beta)}.$$

Expanding $\hat{A}_1(s)$ into partial fractions and inverting back to the time domain gives the exact **bi-exponential central concentration trajectory** $C_1(t) = A e^{-\alpha t} + B e^{-\beta t}$ and peripheral mass $A_2(t)$:

$$A = \frac{M_0}{V_c}\,\frac{\alpha - k_{21}}{\alpha - \beta}, \qquad B = \frac{M_0}{V_c}\,\frac{k_{21} - \beta}{\alpha - \beta}, \qquad A_2(t) = \frac{M_0 k_{12}}{\alpha - \beta}\left(e^{-\beta t} - e^{-\alpha t}\right).$$

Because $\beta < k_{21} < \alpha$, both intercepts $A$ and $B$ are strictly positive and sum to $A + B = M_0 / V_c = C_1(0^+)$. Integrating $C_1(t)$ verifies total clearance conservation:

$$\text{AUC}_{0\to\infty} = \frac{A}{\alpha} + \frac{B}{\beta} = \frac{M_0}{V_c(\alpha - \beta)}\left(\frac{\alpha - k_{21}}{\alpha} + \frac{k_{21} - \beta}{\beta}\right) = \frac{M_0}{V_c}\,\frac{k_{21}}{\alpha\beta} = \frac{M_0}{V_c k_{10}} = \frac{M_0}{CL}.$$

Conversely, given empirical bi-exponential parameters $(A, B, \alpha, \beta)$ fitted to a central impulse trace, every microscopic rate constant is uniquely recoverable by inverting the partial-fraction identities:

$$V_c = \frac{M_0}{A + B}, \qquad k_{21} = \frac{A\beta + B\alpha}{A + B}, \qquad k_{10} = \frac{\alpha\beta}{k_{21}}, \qquad k_{12} = \alpha + \beta - k_{10} - k_{21}.$$

### 2.3 Exact Volume Definitions ($V_c$, $V_{\text{ss}}$, $V_\beta$) and Proof of Strict Ordering

Unlike a one-compartment chamber with a single distribution volume, a two-compartment system exhibits three distinct, physically meaningful apparent volumes:

1. **Central compartment volume ($V_c \equiv V_1$):** Instantaneous dilution volume immediately upon central impulse injection before peripheral transfer occurs: $V_c = M_0 / C_1(0^+) = M_0 / (A + B)$.
2. **Steady-state volume of distribution ($V_{\text{ss}}$):** Ratio of total system mass $(A_{1,\text{ss}} + A_{2,\text{ss}})$ to central concentration $C_{1,\text{ss}}$ under constant zero-order inflow when net inter-compartmental exchange vanishes ($dA_2/dt = 0 \implies A_{2,\text{ss}} = (k_{12}/k_{21}) A_{1,\text{ss}}$):
   $$V_{\text{ss}} = \frac{A_{1,\text{ss}} + A_{2,\text{ss}}}{C_{1,\text{ss}}} = V_c\left(1 + \frac{k_{12}}{k_{21}}\right) = V_c + V_2,$$
   where $V_2 = V_c(k_{12}/k_{21})$ when peripheral and central unbound concentrations match at equilibrium. Remarkably, evaluating the non-compartmental Mean Residence Time $\text{MRT} = \frac{\text{AUMC}}{\text{AUC}} = \frac{A/\alpha^2 + B/\beta^2}{A/\alpha + B/\beta}$ algebraically yields $\text{MRT} = \frac{k_{21} + k_{12}}{k_{10} k_{21}}$, proving the model-independent identity $V_{\text{ss}} = CL \cdot \text{MRT}$!
3. **Terminal-phase (area) volume ($V_\beta$):** Ratio of total body mass to central concentration during the post-distributive terminal $\beta$-phase ($t \gg 1/\alpha$, where $e^{-\alpha t} \to 0$). Since total loss rate equals $CL\,C_1(t) = \beta\,A_{\text{total}}(t)$ in the terminal phase:
   $$V_\beta = \frac{CL}{\beta} = \frac{M_0}{\beta\,\text{AUC}_{0\to\infty}} = V_c\,\frac{k_{10}}{\beta} = V_c\,\frac{\alpha}{k_{21}}.$$

To prove the strict universal volume inequality $V_c < V_{\text{ss}} < V_\beta$, compute the exact difference $V_\beta - V_{\text{ss}}$:

$$V_\beta - V_{\text{ss}} = V_c\left(\frac{\alpha}{k_{21}} - 1 - \frac{k_{12}}{k_{21}}\right) = \frac{V_c}{k_{21}}(\alpha - k_{21} - k_{12}) = \frac{V_c}{k_{21}}(k_{10} - \beta).$$

From the characteristic root identity $\beta^2 - (k_{10} + k_{12} + k_{21})\beta + k_{10} k_{21} = 0$, factoring gives $(k_{10} - \beta)(k_{21} - \beta) = k_{12}\beta \implies k_{10} - \beta = \frac{k_{12}\beta}{k_{21} - \beta}$. Substituting yields the exact positive gap:

$$V_\beta - V_{\text{ss}} = V_c\,\frac{k_{12}\beta}{k_{21}(k_{21} - \beta)} > 0 \implies V_c < V_{\text{ss}} < V_\beta.$$

Physically, $V_\beta$ always exceeds $V_{\text{ss}}$ because during terminal washout, continuous central clearance drains $A_1$ slightly ahead of peripheral return, elevating the mass ratio $A_2/A_1 = \frac{k_{12}}{k_{21} - \beta}$ strictly above its equilibrium steady-state ratio $k_{12}/k_{21}$. Consequently, $V_\beta$ depends on clearance $k_{10}$ (via $\beta$), whereas $V_{\text{ss}}$ is a pure thermodynamic distribution parameter independent of $k_{10}$!

## 3. Quantitative Scaling & Regime Comparison

| Parameter Regime | Relative Micro-Rate Scaling | Eigenvalue Approximation | Volume Hierarchy Gap | Observable Bi-Exponential Shape |
| --- | --- | --- | --- | --- |
| Rapid equilibration | $k_{12}, k_{21} \gg k_{10}$ | $\alpha \approx k_{12} + k_{21}$, $\beta \approx k_{10}\frac{k_{21}}{k_{12} + k_{21}} = \frac{CL}{V_{\text{ss}}}$ | $V_\beta \approx V_{\text{ss}} > V_c$ (small gap) | Fast initial plunge, then quasi-one-compartment tail |
| Balanced distribution & elimination | $k_{12} \sim k_{21} \sim k_{10}$ | Full quadratic roots needed | $V_c < V_{\text{ss}} < V_\beta$ (substantial gap) | Pronounced two-slope curvature on semi-log plot |
| Deep slow peripheral sink | $k_{21} \ll k_{10}, k_{12}$ | $\alpha \approx k_{10} + k_{12}$, $\beta \approx k_{21}\frac{k_{10}}{k_{10}+k_{12}} < k_{21}$ | $V_\beta \gg V_{\text{ss}} \gg V_c$ | Very long, low-amplitude terminal tail driven by slow return $k_{21}$ |
| Minimal peripheral partitioning | $k_{12} \ll k_{21}$ | $\alpha \approx \max(k_{10}, k_{21})$, $\beta \approx \min(k_{10}, k_{21})$ | $V_c \approx V_{\text{ss}} \approx V_\beta$ | Collapses smoothly onto single-compartment exponential decay |

## 4. Worked Example: Eigenvalues, Bi-Exponential AUC, and Volume Gap Verification

Consider a synthetic two-chamber system with $V_c = 10.0\text{ L}$, $k_{10} = 0.30\text{ h}^{-1}$, $k_{12} = 0.50\text{ h}^{-1}$, and $k_{21} = 0.20\text{ h}^{-1}$.

1. **Eigenvalues:** $\alpha + \beta = 0.30 + 0.50 + 0.20 = 1.00\text{ h}^{-1}$ and $\alpha\beta = (0.30)(0.20) = 0.060\text{ h}^{-2}$:
   $$\alpha = \frac{1.00 + \sqrt{1.00 - 0.24}}{2} = 0.9359\text{ h}^{-1}, \qquad \beta = \frac{1.00 - \sqrt{0.76}}{2} = 0.06411\text{ h}^{-1}.$$
   Verifying the interlacing inequality: $\beta = 0.06411 < k_{21} = 0.20 < k_{10} = 0.30 < \alpha = 0.9359$.
2. **Clearance and all three volumes:** $CL = k_{10} V_c = 3.0\text{ L/h}$, $V_{\text{ss}} = 10.0(1 + 0.50/0.20) = 35.0\text{ L}$, and $V_\beta = 3.0 / 0.06411 = 46.80\text{ L}$. Verifying our gap formula directly:
   $$V_\beta - V_{\text{ss}} = 10.0\,\frac{0.50(0.06411)}{0.20(0.20 - 0.06411)} = 11.79\text{ L} = 46.80 - 35.0\text{ L}.$$
3. **Bi-exponential impulse trace and microconstant inversion:** For an impulse $M_0 = 90.0\text{ mg}$ ($C_1(0^+) = 9.0\text{ mg/L}$), $A = 9.0(0.9359 - 0.20)/0.8718 = 7.598\text{ mg/L}$ and $B = 1.402\text{ mg/L}$, confirming $\text{AUC} = 7.598/0.9359 + 1.402/0.06411 = 8.118 + 21.882 = 30.0\text{ mg}\cdot\text{h/L} = 90.0/3.0$, and inverse recovery $k_{21} = (7.598 \times 0.06411 + 1.402 \times 0.9359)/9.0 = 0.200\text{ h}^{-1}$.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Elimination from peripheral compartment ($k_{20} > 0$):** From central sampling $C_1(t)$ alone, a general two-compartment model with both $k_{10} > 0$ and $k_{20} > 0$ is structurally non-identifiable—four microconstants map onto only three independent trace observables ($A/B, \alpha, \beta$).
- **Truncated assay sensitivity hiding the true $\beta$-phase:** If analytical lower limit of quantification truncates sampling before the slow $\beta$-phase emerges, fitted terminal half-life reflects the fast $\alpha$-phase and severely underestimates $\text{AUC}$ and $V_\beta$.
- **Sparse early sampling distorting $V_c$:** Missing samples during $t < 1/\alpha$ underestimates $A + B = C_1(0^+)$, inflating apparent central volume $V_c$ and misidentifying $k_{12}$.
- **Context-sensitive washout vs. terminal half-life:** After a short inflow, central concentration drops rapidly by peripheral redistribution, whereas after a prolonged inflow that fills $V_2$, washout is controlled by the much slower $\beta$-phase.

All two-compartment systems analyzed here represent abstract linear mass-balance benchmarks with no physiological tissue or clinical extrapolation.
