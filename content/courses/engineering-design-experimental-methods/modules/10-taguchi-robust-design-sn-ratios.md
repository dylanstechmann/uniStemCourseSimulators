# Taguchi Robust Parameter Design: Quality Loss Functions, Orthogonal Arrays, and Signal-to-Noise Ratios

**Course:** Engineering Design and Experimental Methods (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Quadratic Quality Loss Function

Classical "goalpost" specifications treat every manufactured unit inside $[m - \Delta_0,\, m + \Delta_0]$ as incurring zero loss and every unit outside as a total loss. Genichi Taguchi replaced this discontinuous step function with a smooth **quadratic quality loss function** centered at functional target $m$:

$$L(y) = k\,(y - m)^2, \qquad k = \frac{A_0}{\Delta_0^2},$$

where $A_0$ is the customer failure, scrap, or rework cost incurred when a unit deviates to the functional tolerance limit $\Delta_0$. Averaging across a production distribution with mean $\mu$ and variance $\sigma^2$ yields expected unit loss:

$$E[L(y)] = k\left[(\mu - m)^2 + \sigma^2\right].$$

This bias–variance decomposition captures the core philosophy of robust engineering: even a perfectly centered process ($\mu = m$) suffers continuous quality loss $k\sigma^2$ unless dispersion is driven down, whereas a low-variance but off-target design can often be re-centered cheaply via a linear adjustment parameter.

## 2. Inner/Outer Orthogonal Arrays and Signal-to-Noise (S/N) Ratios

Rather than eliminating environmental noise (ambient temperature swings, humidity, supply voltage ripple, component aging) via expensive tight-tolerance shielding, **robust parameter design** selects nominal **control factor** levels (crossed in an **inner orthogonal array** such as $L_4, L_8, L_9$) that make the system inherently insensitive to uncontrollable **noise factors** (varied systematically in an **outer array**). At each inner-array treatment row, the $n$ responses $y_1, \dots, y_n$ across outer noise conditions are condensed into a decibel **Signal-to-Noise ($S/N$) ratio**—always signed so **larger $S/N$ is better**:

- **Smaller-is-Better (target $0$, e.g., shaft runout, deflection, harmonic distortion):**
  $$\eta_{\text{SB}} = -10\log_{10}\!\left(\frac{1}{n}\sum_{i=1}^{n} y_i^2\right) = -10\log_{10}\!\left(\bar{y}^2 + \frac{n-1}{n}s^2\right).$$
- **Larger-is-Better (target $\infty$, e.g., weld pull strength, thermal efficiency):**
  $$\eta_{\text{LB}} = -10\log_{10}\!\left(\frac{1}{n}\sum_{i=1}^{n} \frac{1}{y_i^2}\right).$$
- **Nominal-is-Best (target $m > 0$, dispersion scaling linearly with mean):**
  $$\eta_{\text{NB}} = 10\log_{10}\!\left(\frac{\bar{y}^2}{s^2}\right).$$

Robust parameter design proceeds in a disciplined **two-step optimization**: (1) select control-factor settings maximizing $S/N$ (minimizing sensitivity to noise), and (2) tune an active **adjustment factor** (one that shifts $\bar{y}$ strongly with minimal influence on $S/N$) to center $\mu = m$.

## 3. Orthogonal Array Balance and Confounding Trade-Offs

An $L_9(3^4)$ orthogonal array screens up to 4 three-level control factors in just $9$ inner runs—compared with $3^4 = 81$ full-factorial runs—while maintaining pairwise level balance (every pair of levels between any two columns appears equally often). However, saturated Taguchi arrays intentionally alias two-factor control$\times$control interactions with main effects to maximize main-effect breadth; whenever strong control$\times$control interactions are present, additive main-effect $S/N$ predictions fail verification and require fractional factorial or Response Surface follow-up.

## 4. First-Principles Derivation: Quadratic Loss Tolerance, Scale-Invariant $S/N$, and Control-by-Noise Coupling

### 4.1 Taylor-Series Origin of Quadratic Loss and Economic Factory Tolerance

Let $L(y)$ be any smooth economic loss curve minimized at target $y = m$, so $L(m) = 0$, $L'(m) = 0$, and $L''(m) > 0$. Expanding $L(y)$ in a Taylor series around $m$ yields:

$$L(y) = L(m) + L'(m)(y - m) + \frac{1}{2}L''(m)(y - m)^2 + \mathcal{O}\!\left((y - m)^3\right) \approx k\,(y - m)^2, \qquad k = \frac{1}{2}L''(m).$$

Calibrating $L(m \pm \Delta_0) = A_0$ fixes $k = A_0 / \Delta_0^2$. Writing $y - m = (y - \mu) + (\mu - m)$ and taking expectations gives the exact bias–variance decomposition:

$$E[L(y)] = k\,E\!\left[(y - \mu)^2 + 2(y - \mu)(\mu - m) + (\mu - m)^2\right] = k\left[\sigma^2 + (\mu - m)^2\right],$$

because $E[y - \mu] = 0$. Now suppose catching and reworking an off-target unit in the factory costs $A_{\text{mfg}} < A_0$. Shipping the unit is cheaper than in-house rework only while customer loss $k(y - m)^2 < A_{\text{mfg}}$. Equating the two costs derives Taguchi's **economic manufacturing shipping tolerance** $\Delta_{\text{mfg}}$:

$$\frac{A_0}{\Delta_0^2}\,\Delta_{\text{mfg}}^2 = A_{\text{mfg}} \implies \Delta_{\text{mfg}} = \Delta_0\sqrt{\frac{A_{\text{mfg}}}{A_0}}.$$

For example, if field warranty replacement costs $A_0 = \$160$ at $\Delta_0 = 4.0\text{ mm}$ while factory adjustment costs $A_{\text{mfg}} = \$10$, rational shipping limits tighten by a factor of $\sqrt{10/160} = 1/4$ to $\Delta_{\text{mfg}} = 1.0\text{ mm}$!

### 4.2 Proportional-Scaling Proof of Two-Step Nominal-is-Best Optimization

Suppose a physical output follows a multiplicative adjustment structure $y(\mathbf{x}, \mathbf{z}) = \beta(\mathbf{x}_{\text{adj}}) \cdot g(\mathbf{x}_{\text{rob}}, \mathbf{z})$, where $\mathbf{x}_{\text{adj}}$ is a linear scaling factor (such as gear ratio, amplifier gain, or spring coil count), $\mathbf{x}_{\text{rob}}$ are robustness control factors, and $\mathbf{z}$ are random noise factors. Under this proportional structure, changing $\mathbf{x}_{\text{adj}}$ by a scale factor $c = m / \mu$ shifts mean $\mu \mapsto c\mu = m$ *and* simultaneously scales noise standard deviation $\sigma \mapsto c\sigma = (m/\mu)\sigma$!

Observe that the dimensionless coefficient of variation $\text{CV} = \sigma / \mu$—and therefore $\eta_{\text{NB}} = 10\log_{10}(\mu^2/\sigma^2) = -20\log_{10}(\text{CV})$—is **strictly invariant** to $\mathbf{x}_{\text{adj}}$! Substituting the re-centered standard deviation $\sigma_{\text{adj}} = (m/\mu)\sigma$ and zero bias ($\mu_{\text{adj}} = m$) into expected quality loss yields:

$$E[L_{\text{adj}}] = k\,\sigma_{\text{adj}}^2 = k\,m^2\left(\frac{\sigma}{\mu}\right)^2 = k\,m^2\,10^{-\eta_{\text{NB}}/10}.$$

This exact identity proves mathematically why Taguchi's two-step sequence works: maximizing $\eta_{\text{NB}}$ over $\mathbf{x}_{\text{rob}}$ in Step 1 globally minimizes post-adjustment quality loss $E[L_{\text{adj}}]$, after which Step 2 dials $\mathbf{x}_{\text{adj}}$ to put $\mu = m$ without disturbing $\eta_{\text{NB}}$. By exact analogy, Smaller-is-Better ($m = 0$) gives $E[L_{\text{SB}}] = k\,E[y^2] \propto 10^{-\eta_{\text{SB}}/10}$, and Larger-is-Better ($L = k/y^2$) gives $E[L_{\text{LB}}] = k\,E[1/y^2] \propto 10^{-\eta_{\text{LB}}/10}$: in all three cases, every $+3.01\text{ dB}$ gain in $S/N$ cuts expected quality loss in **half** ($10^{-3.01/10} = 0.50$).

### 4.3 Combined-Array Response Surface Transmission-of-Error Model

Modern engineering statistics often replaces large crossed inner$\times$outer arrays ($N_{\text{inner}} \times N_{\text{outer}}$ runs) with a single **combined array** modeling control factors $\mathbf{x}$ and noise factors $\mathbf{z}$ jointly via a response surface:

$$y(\mathbf{x}, \mathbf{z}) = \beta_0 + \mathbf{x}^T\boldsymbol{\beta} + \mathbf{x}^T\mathbf{B}\mathbf{x} + \mathbf{z}^T\boldsymbol{\gamma} + \mathbf{x}^T\boldsymbol{\Delta}\,\mathbf{z} + \varepsilon,$$

where $\boldsymbol{\Delta}$ is the matrix of **control $\times$ noise interactions**, $E[\mathbf{z}] = \mathbf{0}$, and $\text{Cov}(\mathbf{z}) = \boldsymbol{\Sigma}_z$. Taking conditional mean and variance over noise $\mathbf{z}$ at fixed control setting $\mathbf{x}$ gives the explicit transmitted mean and variance surfaces:

$$E_z[y(\mathbf{x})] = \beta_0 + \mathbf{x}^T\boldsymbol{\beta} + \mathbf{x}^T\mathbf{B}\mathbf{x}, \qquad \text{Var}_z[y(\mathbf{x})] = \left(\boldsymbol{\gamma} + \boldsymbol{\Delta}^T\mathbf{x}\right)^T \boldsymbol{\Sigma}_z \left(\boldsymbol{\gamma} + \boldsymbol{\Delta}^T\mathbf{x}\right) + \sigma_\varepsilon^2.$$

This derivation exposes the exact physics of robust parameter design: if $\boldsymbol{\Delta} = \mathbf{0}$ (no control$\times$noise interactions exist), no choice of control setting $\mathbf{x}$ can ever reduce transmitted noise variance $\boldsymbol{\gamma}^T\boldsymbol{\Sigma}_z\boldsymbol{\gamma}$! Robustness succeeds specifically by moving $\mathbf{x}$ along the zero-slope manifold $\boldsymbol{\gamma} + \boldsymbol{\Delta}^T\mathbf{x} \approx \mathbf{0}$ where control factors cancel noise sensitivity.

## 5. Quantitative Scaling and Regime Comparison

| Robust Design Formulation | Loss Model $L(y)$ | Optimization Metric ($S/N$ or Dual) | Scale-Invariant to Linear Gain? | Adjustment Factor Needed? | Run Economy & Interaction Clarity |
| --- | --- | --- | --- | --- | --- |
| Smaller-is-Better (SB) | $k\,y^2$ ($y \ge 0$) | $\eta_{\text{SB}} = -10\log_{10}\!\left(\frac{1}{n}\sum y_i^2\right)$ | No (minimizes absolute $E[y^2]$) | No (single-step minimize) | Cross-array ($N_{\text{in}} N_{\text{out}}$); aliases $C\times C$ |
| Larger-is-Better (LB) | $k / y^2$ ($y > 0$) | $\eta_{\text{LB}} = -10\log_{10}\!\left(\frac{1}{n}\sum y_i^{-2}\right)$ | No (penalizes near-zero values heavily) | No (single-step maximize) | Cross-array ($N_{\text{in}} N_{\text{out}}$); aliases $C\times C$ |
| Nominal-is-Best (NB, Type II) | $k(y - m)^2$ ($\sigma \propto \mu$) | $\eta_{\text{NB}} = 10\log_{10}(\bar{y}^2 / s^2)$ | **Yes** (invariant to $\text{CV} = \sigma/\mu$) | **Yes** (Step 2 re-centers $\mu \to m$) | Cross-array; relies on $\sigma \propto \mu$ |
| Nominal-is-Best (Type I, additive) | $k(y - m)^2$ ($\sigma$ indep. of $\mu$) | $\eta_{\text{var}} = -10\log_{10}(s^2)$ | No (targets raw variance directly) | **Yes** (additive offset to $m$) | Avoids false preference for large $\bar{y}$ |
| Combined-Array Dual Response | Explicit $E_z[y]$ and $\text{Var}_z[y]$ | Minimize $\text{Var}_z[y]$ s.t. $E_z[y] = m$ | Models exact physics directly | Embedded in constrained optimization | Fewer total runs; estimates $C\times C$ and $C\times N$ cleanly |

## 6. Worked Example: Synthetic Quality Loss and S/N Ratio Comparison

Suppose a precision spring force has target $m = 50.0\text{ N}$, customer tolerance $\Delta_0 = 5.0\text{ N}$, and failure cost $A_0 = \$40.00$, giving loss coefficient $k = 40.00 / 5.0^2 = 1.60\text{ \$/N}^2$. Two control-factor settings are evaluated across $n = 3$ outer noise runs:

- Setting $1$: $y = (48.0, 50.0, 52.0)\text{ N}$ ($\bar{y} = 50.0\text{ N}$, sample $s = 2.00\text{ N}$, $s^2 = 4.00\text{ N}^2$).
- Setting $2$: $y = (51.5, 52.0, 52.5)\text{ N}$ ($\bar{y} = 52.0\text{ N}$, sample $s = 0.500\text{ N}$, $s^2 = 0.250\text{ N}^2$).

1. **Pre-adjustment expected quality loss (using $s^2$ as variance estimate):**
   - Setting $1$: $E[L_1] = 1.60\,(0^2 + 4.00) = \$6.40/\text{unit}$.
   - Setting $2$: $E[L_2] = 1.60\,((52.0 - 50.0)^2 + 0.250) = 1.60\,(4.25) = \$6.80/\text{unit}$—currently worse than Setting $1$ solely because of the $+2.0\text{ N}$ mean offset!
2. **Nominal-is-Best $S/N$ ratio:**
   $$\eta_1 = 10\log_{10}\!\left(\frac{50.0^2}{4.00}\right) = 10\log_{10}(625) = 27.96\text{ dB}, \qquad \eta_2 = 10\log_{10}\!\left(\frac{52.0^2}{0.250}\right) = 10\log_{10}(10{,}816) = 40.34\text{ dB}.$$
3. **Two-step optimization gain:** Setting $2$ beats Setting $1$ by $+12.38\text{ dB}$ in robustness. Re-centering Setting $2$ onto $\mu = 50.0\text{ N}$ via an additive spring-preload adjustment cuts expected loss to $1.60(0.250) = \$0.40/\text{unit}$ (a $16\times$ reduction), and under proportional linear rescaling ($\sigma_{\text{adj}} = (50/52)(0.500) = 0.4808\text{ N}$) cuts loss even further to $1.60(50.0)^2(0.500/52.0)^2 = \$0.37/\text{unit}$ ($10^{12.38/10} = 17.3\times$ loss reduction!).

## 7. Model Breakdown and Experimental Confounders

1. **Aliased Control$\times$Control Interactions in Saturated Inner Arrays:** Because $L_4$, $L_8$, and $L_9$ pack factors tightly, an unmodeled interaction between two control factors can inflate one main-effect $S/N$ response and produce an optimal prediction that fails physical confirmation runs. Always execute confirmation runs at the predicted optimum!
2. **Violation of Proportional Scaling ($\sigma \not\propto \mu$):** If dispersion is purely additive (constant noise floor independent of mean), using $\eta_{\text{NB}} = 10\log_{10}(\bar{y}^2/s^2)$ can falsely reward an inflated mean rather than genuinely reduced variance; check whether $s$ scales with $\bar{y}$ before choosing Type II versus Type I ($-10\log_{10} s^2$) ratios.
3. **Asymmetric Loss Functions:** In clearance fits or thermal limits, undershooting target may cause minor rework while overshooting causes seizure ($k_+ \gg k_-$). Symmetric $k(y - m)^2$ misses this asymmetry; optimal target setting shifts slightly toward the cheaper side of $m$.
4. **Non-Representative Outer Noise Levels:** Picking extreme, physically impossible noise corners exaggerates quadratic curvature and drives designs away from realistic field robustness; anchor outer noise levels to $\pm 1\sigma$ (or $\pm \sqrt{3/2}\,\sigma$ for 3-level Gaussian quadrature) of actual field noise distributions.

## 8. Assumptions and Scope Boundaries

Additive $S/N$ screening assumes weak control-by-control interactions, strictly positive data for Nominal-is-Best and Larger-is-Better metrics, and mandatory confirmation runs before locking nominal parameters. All quality-loss coefficients and spring-force models here are synthetic mechanical quality engineering exercises and exclude clinical diagnostic tolerances, PE certification, or commercial warranty-pricing claims.
