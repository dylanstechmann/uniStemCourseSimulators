# Inline Anomaly Detection: Pipette Pressure Waveforms, EWMA/CUSUM Control & Optical Outlier Gating

**Course:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic engineering reading with no physical actuation, safety certification, clinical, or regulatory compliance claims.

An autonomous workcell running overnight generates thousands of liquid transfers without human visual inspection. Detecting a partially clogged tip, foam aspiration, or gradual peristaltic tubing drift before it corrupts downstream plates requires combining physics-based **pressure-waveform diagnostics** with **statistical process control (EWMA and CUSUM)** and **robust optical outlier gating**.

## 1. Pipette Pressure-Waveform Signatures

An inline air-cushion pressure transducer records gauge pressure $p(t)$ over aspiration ($0 \le t \le t_a$) and dwell ($t_a < t \le t_{\text{end}}$). Tracking peak suction $|p_{\min}|$, integral $I_p = \int_0^{t_{\text{end}}} |p(t)|\,dt$, and residual vacuum $|p(t_{\text{end}})|$ isolates physical faults: **nominal transfers** peak at $-(\Delta P_h + \Delta P_{\text{HP}})$ and relax to $-\Delta P_h$; **tip clogs** spike $R_{\text{hyd}}$, elevating $|p_{\min}|$, $I_p$, and $|p(t_{\text{end}})|$; **air or foam aspiration** collapses $|p_{\min}|$ and $I_p$ with noisy bubble-burst spikes.

## First-Principles Derivation

### Exact EWMA Variance Proof and Steady-State Control Envelope

Shewhart $\bar{X}$ charts detect abrupt $\ge 3\sigma$ jumps immediately but need $\approx 44$ points on average to catch a $1\sigma$ seal drift. An **EWMA** filter averages history with weight $\lambda \in (0, 1]$ ($0.10 \le \lambda \le 0.30$) from $z_0 = \mu_0$:

$$z_t = \lambda x_t + (1 - \lambda) z_{t-1}$$

Unrolling recursively down to $t = 0$ reveals the geometric impulse response:

$$z_t = \lambda \sum_{j=0}^{t-1} (1 - \lambda)^j x_{t-j} + (1 - \lambda)^t \mu_0$$

When in control ($\mathbb{E}[x_i] = \mu_0$), the weights sum to $\lambda \frac{1 - (1-\lambda)^t}{\lambda} = 1 - (1-\lambda)^t$, so $\mathbb{E}[z_t] = \mu_0$ identically. For independent in-control observations with variance $\sigma^2$, summing squared weights yields:

$$\operatorname{Var}(z_t) = \lambda^2 \sigma^2 \sum_{j=0}^{t-1} (1 - \lambda)^{2j} = \lambda^2 \sigma^2 \frac{1 - (1 - \lambda)^{2t}}{1 - (1 - \lambda)^2}$$

Factoring the denominator $1 - (1 - \lambda)^2 = 1 - (1 - 2\lambda + \lambda^2) = \lambda(2 - \lambda)$ cancels one factor of $\lambda$ cleanly, yielding the exact finite-sample EWMA variance:

$$\sigma_{Z,t}^2 = \operatorname{Var}(z_t) = \sigma^2 \frac{\lambda}{2 - \lambda}\Big(1 - (1 - \lambda)^{2t}\Big)$$

Because $|1 - \lambda| < 1$, $(1 - \lambda)^{2t} \to 0$ geometrically as $t \to \infty$, yielding the exact **steady-state EWMA variance** and $L$-sigma control limits:

$$\sigma_Z^2 = \sigma^2 \frac{\lambda}{2 - \lambda}, \qquad \text{UCL}_t, \text{LCL}_t = \mu_0 \pm L \sigma \sqrt{\frac{\lambda}{2 - \lambda}\Big(1 - (1 - \lambda)^{2t}\Big)}, \qquad \text{UCL}_\infty, \text{LCL}_\infty = \mu_0 \pm L \sigma \sqrt{\frac{\lambda}{2 - \lambda}}$$

Three design rules follow immediately: (1) finite-$t$ limits tighten at start-up by $\sqrt{1 - (1 - \lambda)^{2t}}$, catching poor initial calibration early; (2) smaller $\lambda$ shrinks steady noise as $\sqrt{\lambda/(2-\lambda)}$ while increasing lag $\tau_{\text{EWMA}} \approx 1/\lambda$; and (3) $\lambda = 1$ recovers Shewhart $\mu_0 \pm L\sigma$ limits identically.

### Tabular CUSUM Derivation from Log-Likelihood Ratio (SPRT) and ARL Performance

To construct an optimal sequential detector for a sustained mean shift from in-control $\mu_0$ to out-of-control $\mu_1 = \mu_0 + \delta\sigma$ ($\delta > 0$) under independent Gaussian residuals $x_i \sim \mathcal{N}(\mu, \sigma^2)$, form Wald's per-observation **log-likelihood ratio** $\ell_i = \ln\!\big[p(x_i \mid \mu_1) / p(x_i \mid \mu_0)\big]$:

$$\ell_i = -\frac{(x_i - \mu_1)^2}{2\sigma^2} + \frac{(x_i - \mu_0)^2}{2\sigma^2} = \frac{\mu_1 - \mu_0}{\sigma^2}\!\left(x_i - \frac{\mu_0 + \mu_1}{2}\right) = \frac{\delta}{\sigma}\Big(x_i - (\mu_0 + K)\Big)$$

where the **reference allowance (slack)** $K = \frac{\mu_1 - \mu_0}{2} = \frac{\delta\sigma}{2}$ sits exactly halfway between the nominal target and the shifted mean. Under $H_0$ ($\mu = \mu_0$), $\mathbb{E}[\ell_i] = -\delta^2 / 2 < 0$, so the cumulative log-likelihood drifts downward; under $H_1$ ($\mu = \mu_1$), $\mathbb{E}[\ell_i] = +\delta^2 / 2 > 0$, driving the cumulative sum upward.

Because the shift may start at an unknown future time $\tau > 1$, Page's **Tabular CUSUM** resets any negative drift evidence back to zero via a reflecting barrier at $0$ (discarding stale in-control history that would delay alarm response):

$$C_t^+ = \max\big(0,\ x_t - (\mu_0 + K) + C_{t-1}^+\big), \qquad C_t^- = \max\big(0,\ (\mu_0 - K) - x_t + C_{t-1}^-\big)$$

initialized at $C_0^+ = C_0^- = 0$. An alarm triggers whenever $C_t^+ > H$ or $C_t^- > H$ (equivalently in standardized units $k = K/\sigma = \delta/2$ and $h = H/\sigma$, commonly $k = 0.5$ and $h = 4$ or $5$).

Detector performance is quantified by the **Average Run Length (ARL)**—the expected number of observations until an alarm: $\text{ARL}_0$ when in control ($\mu = \mu_0$, desired large so false alarms are rare) versus $\text{ARL}_1$ after a shift $\mu = \mu_0 + \delta_{\text{true}}\sigma$ (desired small so faults halt quickly). Defining standardized drift $\Delta = \delta_{\text{true}} - k$ (so $\Delta = -k < 0$ in control and $\Delta = +k > 0$ at design shift $\delta_{\text{true}} = \delta$), Siegmund's Brownian-motion boundary correction ($b = h + 1.166$) approximates one-sided CUSUM ARL analytically:

$$\text{ARL}(\Delta) \approx \frac{\exp(-2\Delta b) + 2\Delta b - 1}{2\Delta^2} \quad (\Delta \neq 0), \qquad \text{ARL}(0) \approx b^2$$

For a standard $k = 0.5$, $h = 5.0$ ($b = 6.166$) two-sided CUSUM, in-control $\text{ARL}_0 \approx 465$ (nearly matching a $3\sigma$ Shewhart chart's $\text{ARL}_0 = 370$), yet for a $1\sigma$ shift ($\Delta = +0.5$), $\text{ARL}_1 \approx 10.4$—catching pump drift more than **four times faster** than Shewhart ($\text{ARL}_1 \approx 44$). After triggering, resetting $C_t$ requires investigating the root cause rather than blindly zeroing the accumulator.

## 2. Robust Optical Outlier Gating (Median & MAD)

Mean and standard deviation are easily distorted by a single dust-contaminated well or air bubble in a plate reader. Using sample median $\tilde{x}$ and normalized Median Absolute Deviation $\hat{\sigma}_{\text{MAD}} = 1.4826 \cdot \text{median}(|x_i - \tilde{x}|)$ (where $1.4826 = 1/\Phi^{-1}(0.75)$ restores asymptotic consistency with Gaussian $\sigma$) yields a breakdown-resistant modified $z$-score:

$$M_i = \frac{x_i - \tilde{x}}{\hat{\sigma}_{\text{MAD}}}$$

Flagging $|M_i| > 3.5$ isolates gross optical bubbles without masking legitimate replicate spread. Crucially, flagged wells must be labeled `outlier-flagged` in provenance metadata—never silently deleted or replaced with zeros.

## Quantitative Scaling & Regime Comparison

| Monitoring Scheme | In-Control $\text{ARL}_0$ | $\text{ARL}_1$ ($1.0\sigma$ Shift) | $\text{ARL}_1$ ($3.0\sigma$ Jump) | Outlier Robustness | Best Autonomous Lab Fault Target |
| --- | ---: | ---: | ---: | --- | --- |
| Shewhart $3\sigma$ chart ($\lambda = 1$) | $370$ | $44.0$ | $2.0$ | Low (single spike trips) | Abrupt full tip clog or missing tip |
| EWMA ($\lambda = 0.25, L = 3.0$) | $\approx 490$ | $11.1$ | $2.3$ | Moderate (memory inertia) | Moderate seal wear or thermal drift |
| EWMA ($\lambda = 0.10, L = 2.7$) | $\approx 370$ | $9.8$ | $2.9$ | Moderate (slowest jump recovery) | Subtle $0.5\sigma$ tubing creep |
| Tabular CUSUM ($k = 0.5, h = 5.0$) | $\approx 465$ | $10.4$ | $2.6$ | Low without pre-gating | Sustained step shifts in pump calibration |
| Median / MAD ($|M_i| > 3.5$) | N/A (per-plate) | Weak for plate-wide drift | Single-well spike isolation | $50\%$ breakdown point | Dust specks & single-well optical bubbles |

## 3. Worked Numerical Example: Synthetic EWMA & CUSUM Trace `SynthQC-09`

A gravimetric check station monitors $100.0\ \mu\text{L}$ dispenses with target $\mu_0 = 100.0\ \mu\text{L}$ and baseline $\sigma = 0.80\ \mu\text{L}$.
1. **EWMA asymptotic limits** for $\lambda = 0.25$ and $L = 3.0$:
   $$\text{Half-width} = 3.0 (0.80) \sqrt{\frac{0.25}{2 - 0.25}} = 2.40 \sqrt{\frac{0.25}{1.75}} = 2.40 \times 0.37796 = 0.9071\ \mu\text{L}$$
   giving $\text{UCL}_\infty = 100.91\ \mu\text{L}$ and $\text{LCL}_\infty = 99.09\ \mu\text{L}$. (Note that at step $t = 2$, the exact time-varying factor $\sqrt{1 - 0.75^4} = 0.8268$ tightens the upper limit to $100.75\ \mu\text{L}$.)
2. **Two-step EWMA update** from $z_0 = 100.0$ for observations $x_1 = 101.2$, $x_2 = 101.4$:
   - $z_1 = 0.25(101.2) + 0.75(100.0) = 100.30\ \mu\text{L}$
   - $z_2 = 0.25(101.4) + 0.75(100.30) = 100.575\ \mu\text{L}$ (still within both finite-$t$ and asymptotic limits, approaching drift alarm).
3. **Upper CUSUM update** with $K = 0.5\sigma = 0.40\ \mu\text{L}$ ($\mu_0 + K = 100.40$) and $H = 4.0\sigma = 3.20\ \mu\text{L}$:
   - $C_1^+ = \max(0, 101.2 - 100.40 + 0) = 0.80\ \mu\text{L}$
   - $C_2^+ = \max(0, 101.4 - 100.40 + 0.80) = 1.80\ \mu\text{L} < 3.20\ \mu\text{L}$.

## Model Breakdown & Hardware Confounders

Statistical process control formulas assume stationary i.i.d. Gaussian residuals—assumptions that physical workcells routinely violate:
- **Positive autocorrelation from HVAC cycles:** Slow deck temperature swings create lag-1 autocorrelation $\phi_1 > 0$; ignoring it underestimates long-run variance by $(1+\phi_1)/(1-\phi_1)$ and collapses $\text{ARL}_0$ into nuisance alarms.
- **EWMA inertia on sudden jumps:** If $z_{t-1}$ sits near $\text{LCL}$, small-$\lambda$ memory delays an abrupt $+3\sigma$ trip, so production monitors pair EWMA/CUSUM with a Shewhart guard band.
- **ADC quantization and tubing compliance:** Low-bit pressure sensors or flexible tubing smear partial-clog peaks in $p(t)$, while viscosity changes shift $I_p$ unless liquid-class-normalized residuals are charted.
- **Reagent-lot shifts vs. wear:** Switching buffer bottles shifts density cleanly on CUSUM; grouping charts by reagent lot ID separates lot physics from seal wear.

All statistical charts and pressure-waveform models above are synthetic instructional methods only; they establish no clinical QC standard, regulatory compliance workflow, or transducer firmware specification.
