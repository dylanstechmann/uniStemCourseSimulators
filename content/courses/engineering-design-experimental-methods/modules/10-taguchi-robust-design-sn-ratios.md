# Taguchi Robust Parameter Design: Quality Loss Functions, Orthogonal Arrays, and Signal-to-Noise Ratios

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Quadratic Quality Loss Function

Classical "goalpost" specifications treat every part inside $[m - \Delta_0,\, m + \Delta_0]$ as equally good and every part outside as equally bad. Genichi Taguchi replaced this step function with a continuous **quadratic quality loss function** centered at target $m$:

$$L(y) = k\,(y - m)^2, \qquad k = \frac{A_0}{\Delta_0^2},$$

where $A_0$ is the rework/warranty cost incurred when a unit deviates to the customer tolerance boundary $\Delta_0$. Averaging over a production distribution with mean $\mu$ and variance $\sigma^2$ yields expected unit loss:

$$E[L(y)] = k\left[(\mu - m)^2 + \sigma^2\right].$$

This decomposition reveals a central robust-design principle: even a perfectly centered process ($\mu = m$) incurs loss $k\sigma^2$ unless variance is reduced, while a low-variance process can be shifted to target if an adjustment factor exists.

## 2. Inner/Outer Orthogonal Arrays and Signal-to-Noise (S/N) Ratios

Rather than shielding a sensitive system from environmental noise (temperature drift, humidity, supply voltage, component aging) at high hardware cost, **robust parameter design** selects nominal **control factor** levels (inner array: $L_4, L_8, L_9$) that minimize sensitivity to uncontrollable **noise factors** (outer array). At each inner-array row, responses $y_1, \dots, y_n$ across outer-array noise conditions collapse into a decibel **Signal-to-Noise ($S/N$) ratio**—always defined so **larger $S/N$ is better**:
- **Smaller-is-Better (target $0$, e.g., deflection, harmonic distortion):**
  $$\eta_{\text{SB}} = -10\log_{10}\!\left(\frac{1}{n}\sum_{i=1}^{n} y_i^2\right) = -10\log_{10}\!\left(\bar{y}^2 + \frac{n-1}{n}s^2\right).$$
- **Larger-is-Better (target $\infty$, e.g., bond pull force, efficiency):**
  $$\eta_{\text{LB}} = -10\log_{10}\!\left(\frac{1}{n}\sum_{i=1}^{n} \frac{1}{y_i^2}\right).$$
- **Nominal-is-Best (target $m > 0$, scaling error proportional to mean):**
  $$\eta_{\text{NB}} = 10\log_{10}\!\left(\frac{\bar{y}^2}{s^2}\right).$$

Robust optimization follows a **two-step procedure**: (1) choose control factors that maximize $S/N$ (minimizing relative dispersion against noise), and (2) tune an active **adjustment factor** (one that shifts $\bar{y}$ strongly with minimal effect on $S/N$) to align $\mu = m$.

## 3. Orthogonal Array Balance and Confounding Trade-Offs

An $L_9(3^4)$ orthogonal array evaluates up to 4 three-level control factors in 9 runs—versus $3^4 = 81$ full-factorial runs—while maintaining pairwise level balance (every pair of levels between any two columns occurs equally often). However, Taguchi arrays intentionally sacrifice pure two-factor interaction estimation to gain main-effect breadth; if severe control$\times$control interactions exist, additive $S/N$ confirmation predictions fail and require fractional/RSM follow-up.

## 4. Worked Example: Synthetic Quality Loss and S/N Ratio Comparison

Suppose a precision spring force has target $m = 50.0\text{ N}$, customer tolerance $\Delta_0 = 5.0\text{ N}$, and failure cost $A_0 = \$40.00$, giving loss coefficient $k = 40.00 / 5.0^2 = 1.60\text{ \$/N}^2$. Two design settings are tested across $n = 3$ outer noise runs:
- Setting $1$: $y = (48.0, 50.0, 52.0)\text{ N}$ ($\bar{y} = 50.0\text{ N}$, $s = 2.00\text{ N}$, $s^2 = 4.00\text{ N}^2$).
- Setting $2$: $y = (51.5, 52.0, 52.5)\text{ N}$ ($\bar{y} = 52.0\text{ N}$, $s = 0.500\text{ N}$, $s^2 = 0.250\text{ N}^2$).

1. **Expected quality loss:** Setting $1$ gives $E[L_1] = 1.60(0 + 4.00) = \$6.40/\text{unit}$. Setting $2$ gives $E[L_2] = 1.60((52.0 - 50.0)^2 + 0.250) = 1.60(4.25) = \$6.80/\text{unit}$—currently slightly worse due to off-target mean bias!
2. **Nominal-is-Best S/N:** $\eta_1 = 10\log_{10}(50.0^2 / 4.00) = 10\log_{10}(625) = 27.96\text{ dB}$, whereas $\eta_2 = 10\log_{10}(52.0^2 / 0.250) = 10\log_{10}(10816) = 40.34\text{ dB}$.
3. **Two-step insight:** Setting $2$ wins by $+12.38\text{ dB}$ in robustness; re-centering Setting $2$ to $\mu = 50.0\text{ N}$ cuts its expected loss to $1.60(0.250) = \$0.40/\text{unit}$ (a $16\times$ loss reduction!).

## 5. Assumptions and Scope Boundaries

$S/N$ additivity assumes weak control-by-control interactions and strictly positive data for Nominal-is-Best and Larger-is-Better ratios. Confirmation runs at predicted optimal settings are mandatory because saturated orthogonal arrays alias interactions. All examples are synthetic mechanical/quality engineering models with no clinical or commercial warranty claims.
