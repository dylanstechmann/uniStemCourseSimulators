# CD4+ T-Helper Lineage Polarization: Toggle Switches and Cytokine Cross-Inhibition

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Lineage Plasticity and Master Transcription-Factor Architecture

Upon antigen activation in secondary lymphoid organs, naive CD4+ T cells differentiate into distinct helper or regulatory phenotypes tailored to pathogen class:
- **Th1 (intracellular bacteria/viruses):** Driven by IL-12 and IFN-$\gamma$ via STAT4/STAT1, inducing master regulator **T-bet** ($X$), which reinforces IFN-$\gamma$ and represses GATA3.
- **Th2 (helminths/barrier repair):** Driven by IL-4 via STAT6, inducing **GATA3** ($Y$), which promotes IL-4/IL-5/IL-13 and represses T-bet and IL-12R$\beta$2.
- **Th17 (extracellular bacteria/fungi at mucosae):** Driven by TGF-$\beta$ plus inflammatory IL-6/IL-23 via STAT3, inducing **ROR$\gamma$t**.
- **Induced Treg (tolerance/suppression):** Driven by TGF-$\beta$ without IL-6 via SMAD and IL-2/STAT5, stabilizing **Foxp3**, which physically binds and antagonizes ROR$\gamma$t.

Across both canonical axes—T-bet vs. GATA3 and Foxp3 vs. ROR$\gamma$t—lineage commitment operates as a cooperative **genetic toggle switch** combining mutual transcriptional repression with autocrine/paracrine cytokine positive feedback.

## 2. Mutual-Inhibition ODE Toggle Switch and Bifurcation Threshold

Consider a symmetric mutual-inhibition ODE for competing master regulators $X$ (T-bet) and $Y$ (GATA3) with maximal synthesis rate $\alpha$, Hill inhibition constant $K$, cooperativity $n$, first-order decay $\gamma$, and external cytokine biases $S_X, S_Y$:

$$\frac{dX}{dt} = \frac{\alpha}{1 + (Y/K)^n} - \gamma X + S_X, \qquad \frac{dY}{dt} = \frac{\alpha}{1 + (X/K)^n} - \gamma Y + S_Y.$$

Normalizing $x = X/K$, $y = Y/K$, dimensionless time $\tau = \gamma t$, feedback strength $\rho = \alpha/(\gamma K)$, and inputs $s_x = S_X/(\gamma K), s_y = S_Y/(\gamma K)$ yields a clean two-parameter system. At zero bias ($s_x = s_y = 0$), symmetric fixed points satisfy $x^*[1 + (x^*)^n] = \rho$, destabilizing into a **saddle point** separating two stable polarized states whenever $n > 1$ and $\rho$ exceeds the supercritical pitchfork threshold:

$$\rho_{\text{crit}} = \frac{n}{(n - 1)^{(n+1)/n}}.$$

For $n = 2$, $\rho_{\text{crit}} = 2.00$; for $n = 3$, $\rho_{\text{crit}} = 3 / 2^{4/3} = 1.191$. Above $\rho_{\text{crit}}$, transient cytokine pulses commit the cell irreversibly to a polarized state (**hysteresis**).

## 3. Cytokine Competition and Plasticity Windows

When an external polarizing signal $S_X > 0$ biases the Th1 branch, the unstable separatrix tilts toward the Th2 basin, lowering the commitment threshold for Th1. Conversely, intermediate hybrid T-bet+ GATA3+ or ROR$\gamma$t+ Foxp3+ phenotypes emerge when $\rho$ lies near $\rho_{\text{crit}}$ or opposing signals ($S_X \approx S_Y$) balance.

## 4. First-Principles Derivation: Nullclines, Pitchfork and Saddle-Node Bifurcations, and Cytokine Hysteresis

### 4.1 Dimensionless Nullclines and Linear Stability Jacobian

Under $x = X/K$, $y = Y/K$, and $\tau = \gamma t$, the mutual-repression ODE becomes:

$$\frac{dx}{d\tau} = \frac{\rho}{1 + y^n} - x + s_x \equiv f(x, y), \qquad \frac{dy}{d\tau} = \frac{\rho}{1 + x^n} - y + s_y \equiv g(x, y).$$

The $x$-nullcline ($dx/d\tau = 0$) is the monotonically decreasing Hill curve $x = \frac{\rho}{1 + y^n} + s_x$, and the $y$-nullcline ($dy/d\tau = 0$) is $y = \frac{\rho}{1 + x^n} + s_y$. Fixed points occur at intersections of these two sigmoidal curves. Linearizing around any steady state $(x_0, y_0)$ produces the dimensionless Jacobian:

$$\tilde{\mathbf{J}} = \begin{pmatrix} -1 & h'(y_0) \\ h'(x_0) & -1 \end{pmatrix}, \qquad h'(u) = -\frac{\rho n u^{n-1}}{(1 + u^n)^2} < 0.$$

Because $\text{Tr}(\tilde{\mathbf{J}}) = -2 < 0$, Hopf oscillations are strictly excluded in this two-variable mutual-repression switch; stability changes *only* when $\det(\tilde{\mathbf{J}}) = 1 - h'(x_0) h'(y_0)$ crosses zero.

### 4.2 Exact Proof of the Supercritical Pitchfork Bifurcation and $n = 2$ Polarized Roots

At the symmetric fixed point $x_0 = y_0 = x^*$ ($s_x = s_y = 0$), the steady-state identity $\rho = x^* (1 + (x^*)^n)$ simplifies the cross-repression slope cleanly:

$$h'(x^*) = -\frac{x^* (1 + (x^*)^n)\,n (x^*)^{n-1}}{(1 + (x^*)^n)^2} = -\frac{n (x^*)^n}{1 + (x^*)^n}.$$

The dimensional Jacobian $\mathbf{J} = \gamma \tilde{\mathbf{J}}$ has symmetric eigenvectors $(1, 1)^T$ and $(1, -1)^T$ with exact eigenvalues:

$$\lambda_- = \gamma \left(-1 - \frac{n (x^*)^n}{1 + (x^*)^n}\right) < 0, \qquad \lambda_+ = \gamma \left(-1 + \frac{n (x^*)^n}{1 + (x^*)^n}\right).$$

The anti-symmetric polarization mode $(1, -1)^T$ destabilizes ($\lambda_+ > 0$) precisely when $\frac{n (x^*)^n}{1 + (x^*)^n} > 1$. Setting $\lambda_+ = 0$ solves directly for the critical fixed point $x_c$ and pitchfork bifurcation threshold $\rho_{\text{crit}}$:

$$(n - 1)(x_c)^n = 1 \implies x_c = (n - 1)^{-1/n}, \qquad \rho_{\text{crit}} = x_c \left[1 + (x_c)^n\right] = (n - 1)^{-1/n} \frac{n}{n - 1} = \frac{n}{(n - 1)^{(n+1)/n}}.$$

Because $(n - 1) > 0$ requires $n > 1$, monomeric non-cooperative repression ($n = 1$) can *never* achieve bistability regardless of synthesis rate $\rho$. Furthermore, for $n = 2$ and $s_x = s_y = 0$, subtracting $x(1 + y^2) = \rho$ and $y(1 + x^2) = \rho$ factors exactly as $(x - y)(1 - xy) = 0$. Therefore every asymmetric polarized branch satisfies the exact algebraic invariant $xy = 1$, yielding closed-form polarized steady states:

$$x + \frac{1}{x} = \rho \implies x_{\text{high}},\, y_{\text{low}} = \frac{\rho \pm \sqrt{\rho^2 - 4}}{2} \quad (\rho > 2).$$

### 4.3 Saddle-Node Bifurcation, ROR$\gamma$t/Foxp3 Asymmetry, and Cytokine Hysteresis

Now introduce a net polarizing cytokine bias $\Delta s = s_x - s_y$ (e.g., exogenous IL-12 pushing T-bet, or IL-6 biasing ROR$\gamma$t over Foxp3 under shared TGF-$\beta$ activation $\alpha(\text{TGF-}\beta)$). Geometrically, increasing $s_x$ shifts the $x$-nullcline rightward until the lower-left (Th2 or Treg) stable intersection collides tangentially with the central saddle point and annihilates in a **saddle-node bifurcation** where $\det(\tilde{\mathbf{J}}) = 1 - h'(x_{\text{SN}}) h'(y_{\text{SN}}) = 0$.

For $|\Delta s| < s_{\text{SN}}$ (the bistable hysteresis zone), two stable fates coexist; once $\Delta s$ crosses $+s_{\text{SN}}$, the cell jumps irreversibly onto the high-$x$ branch. Returning $\Delta s$ back to $0$ leaves the cell locked in the high-$x$ state because reversing fate now requires an opposing cytokine pulse $\Delta s < -s_{\text{SN}}$, defining a total hysteresis window width $\Delta s_{\text{hyst}} = 2 s_{\text{SN}}$. In the ROR$\gamma$t/Foxp3 circuit, low TGF-$\beta$ keeps $\rho < \rho_{\text{crit}}$ (uncommitted/plastic), moderate TGF-$\beta$ raises $\rho > \rho_{\text{crit}}$ into bistability, and IL-6 supplies the directional bias $s_{\text{ROR}\gamma\text{t}} > s_{\text{SN}}$ that collapses the Foxp3 attractor into committed Th17 differentiation.

## 5. Worked Example: Synthetic Toggle Switch `SynthPolar-8`

Consider symmetric T-bet ($X$) / GATA3 ($Y$) toggle switch `SynthPolar-8` with $\alpha = 18.0\text{ nM/h}$, $K = 3.0\text{ nM}$, $\gamma = 1.0\text{ h}^{-1}$, and $n = 2$ at zero bias ($S_X = S_Y = 0$).

1. **Feedback strength and bifurcation check:** $\rho = 18.0 / (1.0 \times 3.0) = 6.00 > \rho_{\text{crit}} = 2.00$, strictly bistable.
2. **Symmetric unstable saddle:** Solving $x^*(1 + (x^*)^2) = 6.00$ yields $x^* = 1.634$ ($X^* = Y^* = 4.90\text{ nM}$). Its unstable polarization eigenvalue is $\lambda_+ = 1.0 \times \left(\frac{2 \times 1.634^2}{1 + 1.634^2} - 1\right) = +0.455\text{ h}^{-1}$.
3. **Asymmetric polarized steady states:** The exact $n = 2$ invariant $x_{\text{high}}, y_{\text{low}} = (6.00 \pm \sqrt{36.0 - 4.0})/2 = 3 \pm 2\sqrt{2}$ gives $x_{\text{high}} = 5.828$ ($X = 17.49\text{ nM}$) and $y_{\text{low}} = 0.1716$ ($Y = 0.515\text{ nM}$), closely matching one-step fixed-point iteration ($5.827$, $0.1717$) and establishing a $33.9$-fold lineage polarization ratio.

## 6. Quantitative Scaling & Regime Comparison Table

| Toggle-Switch Regime | Controlling Criterion | Key Quantitative Result | Lineage Fate & Plasticity |
| --- | --- | --- | --- |
| Non-cooperative repression | $n = 1$, any $\rho > 0$ | $\lambda_+ < 0$ everywhere | Strictly monostable hybrid; no binary commitment |
| Sub-critical cooperative | $n > 1$, $\rho < \rho_{\text{crit}}$ | Single stable root $x^* = y^*$ | Reversible graded co-expression; disappears without cytokine |
| Supercritical symmetric | $n = 2$, $\rho > 2$ | $x_{\text{high}}/y_{\text{low}} = \left(\frac{\rho + \sqrt{\rho^2 - 4}}{2}\right)^2$ | Bistable Th1/Th2 or Th17/Treg basins separated by saddle |
| Biased hysteresis zone | $|\Delta s| < s_{\text{SN}}$ | Two stable + one saddle root | History-dependent memory of prior cytokine exposure |
| Post-saddle-node commitment | $|\Delta s| > s_{\text{SN}}$ | Only one polarized attractor remains | Deterministic switching into dominant helper lineage |

## 7. Model Breakdown & Experimental Confounders

Deterministic two-gene Hill toggle ODEs omit four major layers of biological regulation:
1. **Epigenetic chromatin locking:** Histone H3K4me3/H3K27me3 remodeling and DNA demethylation at *Ifng*, *Il4*, and the *Foxp3* CNS2 enhancer slow state transitions across cell divisions, making committed effector lineages far harder to reprogram than protein-level ODE hysteresis predicts.
2. **Transcriptional bursting and noise-induced switching:** Low mRNA copy numbers in single T cells generate intrinsic noise that can drive stochastic barrier hopping across the separatrix when $\rho$ sits close to $\rho_{\text{crit}}$, producing mixed T-bet+ GATA3+ populations even under uniform culture stimuli.
3. **Paracrine cytokine diffusion and autocrine consumption:** Real lymph-node T cells secrete and consume IL-2, IFN-$\gamma$, and IL-4 in dense clusters; bulk supernatant cytokine concentrations measured by ELISA frequently misrepresent local pericellular $S_X, S_Y$ experienced at T-cell–DC synapses.
4. **Non-operational scope boundaries:** All rates (`SynthPolar-8`) are synthetic teaching values; this reading offers no clinical cytokine therapy, autoimmune treatment guidance, or wet-lab polarization recipes.
