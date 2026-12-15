# Case Analysis: Error Budget Verification, Solver Conditioning, and Discretization Identifiability

**Course:** Numerical Methods for Scientific Computing (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no software-certification, regulatory, or clinical claims.

## 1. Decomposing Total Numerical Error into Orthogonal Components

When a PDE or ODE simulation produces a scalar error $\|u_h - u_{\text{exact}}\| = \varepsilon_{\text{tot}}$ at a single grid resolution $(h, \Delta t)$ and linear-solver stopping tolerance $\varepsilon_{\text{alg}}$, multiple distinct error sources add simultaneously:

$$\varepsilon_{\text{tot}} \le C_x h^p + C_t \Delta t^q + \kappa(A)\,\varepsilon_{\text{alg}} + \kappa(A)\,u\,\|u\|,$$

representing spatial discretization error ($C_x h^p$), temporal truncation error ($C_t \Delta t^q$), incomplete iterative solver residual ($\kappa(A)\varepsilon_{\text{alg}}$), and floating-point rounding noise ($\kappa(A) u$). Observing a single scalar total error—or even halving $h$ once—cannot identify which term dominates! For instance, if iterative CG stops early at $\varepsilon_{\text{alg}} = 10^{-4}$ while spatial error is $C_x h^2 = 10^{-5}$, refining $h \to h/2$ leaves $\varepsilon_{\text{tot}}$ flat, falsely suggesting order breakdown ($p_{\text{emp}} \approx 0$) when the true culprit is solver residual stagnation.

## 2. Method of Manufactured Solutions (MMS) and Degeneracy Breaking

To verify solver code rigorously without closed-form physical solutions, the **Method of Manufactured Solutions (MMS)** picks an analytic test field $u_{\text{m}}(x, t)$ (e.g., $u_{\text{m}} = \sin(\pi x) e^{-t}$), substitutes it into the differential operator $\mathcal{L}(u_{\text{m}}) = f_{\text{m}}$ to generate an exact synthetic forcing term $f_{\text{m}}$, and measures the discrete error against $u_{\text{m}}$ across structured refinement probes:
1. **Tighten iterative solver tolerance first ($\varepsilon_{\text{alg}} \ll C_x h^p$):** Verify that tightening $\varepsilon_{\text{alg}}$ by $100\times$ leaves $\varepsilon_{\text{tot}}$ unchanged, isolating discretization error from algebraic error.
2. **Spatial-only refinement ($h \to h/2$ with fixed tiny $\Delta t$):** Confirm empirical spatial order $p_{\text{emp}} = \log_2(\|e_h\| / \|e_{h/2}\|) \approx p$.
3. **Temporal-only refinement ($\Delta t \to \Delta t/2$ with fixed fine $h$):** Confirm empirical temporal order $q_{\text{emp}} \approx q$.
4. **Conditioning sensitivity check:** Compare results in `binary32` vs. `binary64` (or check $\kappa(A) u$) to verify rounding noise sits well below truncation error.

## 3. Algebraic Parameter Degeneracy in Error Models

Consider two competing discrete error models matching a single coarse observation $e = 2.50 \times 10^{-3}$ at $h_0 = 0.050$:
- **Model M1 (second-order):** $e(h) = C_1 h^2$ with $C_1 = 1.00$ gives $e(0.050) = 1.00(0.050)^2 = 2.50 \times 10^{-3}$.
- **Model M2 (fourth-order):** $e(h) = C_2 h^4$ with $C_2 = 400.0$ gives $e(0.050) = 400.0(0.050)^4 = 2.50 \times 10^{-3}$.

At $h_0 = 0.050$, M1 and M2 are **strictly non-identifiable** from the single error magnitude. Halving the step to $h_1 = 0.025$ breaks the degeneracy immediately: M1 predicts $e_1(0.025) = 6.25 \times 10^{-4}$ ($4\times$ reduction), whereas M2 predicts $e_2(0.025) = 1.5625 \times 10^{-4}$ ($16\times$ reduction)—a ratio of $4.0\times$ separating the two models!

Similarly, in linear system conditioning, observing $\|Ax - b\|_2 / \|b\|_2 = 10^{-8}$ proves only small *backward* residual; forward error $\|x - x^*\|_2 / \|x^*\|_2$ can still lie anywhere up to $\kappa_2(A) \cdot 10^{-8}$ unless $b$ is perturbed or $\kappa_2(A)$ is estimated independently.

## 4. Worked Example: Breaking Error-Order and Conditioning Degeneracies

Suppose a synthetic 1D advection–diffusion solver produces error $E(h_0) = 1.60 \times 10^{-3}$ at $h_0 = 0.040$ under two candidate hypotheses: Hypothesis H1 ($E = C_1 h^2$, $C_1 = 1.00$) and Hypothesis H2 ($E = C_2 h^3$, $C_2 = 25.0$):

1. **Coarse-grid degeneracy:** At $h_0 = 0.040$, $E_1(0.040) = 1.00(0.0016) = 1.60 \times 10^{-3}$ and $E_2(0.040) = 25.0(6.4 \times 10^{-5}) = 1.60 \times 10^{-3}$ (identical!).
2. **Halved-grid discrimination ($h_1 = 0.020$):**
   - $E_1(0.020) = 1.00(0.020)^2 = 4.00 \times 10^{-4}$.
   - $E_2(0.020) = 25.0(0.020)^3 = 2.00 \times 10^{-4}$.
   The ratio $E_1 / E_2 = 2.00$ uniquely separates second-order from third-order convergence.
3. **Roundoff floor vs. discretization error:** For a 1D Poisson matrix with $N = 10^4$ intervals ($\kappa_2(A) \approx 4 N^2 / \pi^2 \approx 4.05 \times 10^7$) in `binary64` ($u = 1.11 \times 10^{-16}$), the rounding floor is $\kappa_2(A)\,u \approx 4.50 \times 10^{-9}$, whereas in `binary32` ($u_{32} = 5.96 \times 10^{-8}$), $\kappa_2(A)\,u_{32} \approx 2.41 > 1$, guaranteeing total precision loss.

## 5. Model Assumptions and Scope Boundaries

MMS verifies discrete algebraic and truncation accuracy against an authored forcing function; it does not validate whether the underlying physical PDE models real-world phenomena, nor does it constitute software qualification for safety-critical aerospace, nuclear, medical-device, or clinical-dosing systems. All error budgets and solver benchmarks here are strictly synthetic educational models.
