# Inline Anomaly Detection: Pipette Pressure Waveforms, EWMA/CUSUM Control & Optical Outlier Gating

An autonomous workcell running overnight generates thousands of liquid transfers without human visual inspection. Detecting a partially clogged tip, foam aspiration, or gradual peristaltic tubing drift before it corrupts downstream plates requires combining physics-based **pressure-waveform diagnostics** with **statistical process control (EWMA and CUSUM)** and **robust optical outlier gating**.

## 1. Pipette Pressure-Waveform Signatures

An inline pressure transducer mounted in the air-cushion manifold records gauge pressure $p(t)$ throughout aspiration ($0 \le t \le t_a$) and dwell ($t_a < t \le t_{\text{end}}$). Computing the normalized pressure-time integral $I_p = \int_0^{t_{\text{end}}} |p(t)|\,dt$ and final residual vacuum $|p(t_{\text{end}})|$ separates distinct physical faults from nominal transfers:

- **Nominal aspiration:** $p(t)$ drops smoothly to $-(\Delta P_h + \Delta P_{\text{HP}})$ and relaxes exponentially toward $-\Delta P_h$ during dwell.
- **Tip clog / particulate obstruction:** Hydraulic resistance $R_{\text{hyd}}$ spikes sharply, driving abnormally deep negative peak pressure $|p_{\min}| \gg \Delta P_{\text{nom}}$ and elevated $I_p$, with sluggish decay leaving high residual vacuum $|p(t_{\text{end}})|$.
- **Air aspiration / short sample / foam:** The tip sucks low-viscosity air instead of liquid, collapsing viscous drag and hydrostatic head so $|p_{\min}| \ll \Delta P_{\text{nom}}$ and $I_p$ drops far below nominal bounds, often accompanied by high-frequency bubble-burst spikes.

## 2. Exponentially Weighted Moving Average (EWMA) Drift Control

Whereas Shewhart $\bar{X}$ charts detect large single-point jumps ($\ge 3\sigma$), small sustained mean shifts ($0.5\sigma\text{–}1.5\sigma$, such as gradual seal wear or pump drift) are detected far faster by an **EWMA** statistic. Given baseline target mean $\mu_0$, in-control standard deviation $\sigma$, and smoothing constant $\lambda \in (0, 1]$ (typically $0.10 \le \lambda \le 0.30$), initialize $z_0 = \mu_0$ and update at observation $t$:

$$z_t = \lambda x_t + (1 - \lambda) z_{t-1}$$

The exact variance of $z_t$ grows toward an asymptotic steady-state limit, giving time-varying and asymptotic $L$-sigma control limits:

$$\text{UCL}_t, \text{LCL}_t = \mu_0 \pm L \sigma \sqrt{\frac{\lambda}{2 - \lambda}\big(1 - (1 - \lambda)^{2t}\big)}, \qquad \text{UCL}_{\infty}, \text{LCL}_{\infty} = \mu_0 \pm L \sigma \sqrt{\frac{\lambda}{2 - \lambda}}$$

## 3. Tabular CUSUM Control for Step-Shift Accumulation

A one-sided tabular **Cumulative Sum (CUSUM)** chart accumulates deviations exceeding a slack allowance $K = \frac{\delta_{\text{shift}} \sigma}{2}$ (usually $K = 0.5\sigma$ for detecting a $1\sigma$ shift):

$$C_t^+ = \max\big(0,\ x_t - (\mu_0 + K) + C_{t-1}^+\big), \qquad C_t^- = \max\big(0,\ (\mu_0 - K) - x_t + C_{t-1}^-\big)$$

Starting at $C_0^+ = C_0^- = 0$, an out-of-control alarm triggers whenever $C_t^+ > H$ or $C_t^- > H$ (decision interval typically $H = 4\sigma$ or $5\sigma$). After triggering, resetting $C_t$ requires investigating the root cause rather than blindly zeroing the accumulator.

## 4. Robust Optical Outlier Gating (Median & MAD)

Mean and standard deviation are easily distorted by a single dust-contaminated well or air bubble in a plate reader. Using sample median $\tilde{x}$ and normalized Median Absolute Deviation $\hat{\sigma}_{\text{MAD}} = 1.4826 \cdot \text{median}(|x_i - \tilde{x}|)$ yields a breakdown-resistant modified $z$-score:

$$M_i = \frac{x_i - \tilde{x}}{\hat{\sigma}_{\text{MAD}}}$$

Flagging $|M_i| > 3.5$ isolates gross optical bubbles without masking legitimate replicate spread. Crucially, flagged wells must be labeled `outlier-flagged` in provenance metadata—never silently deleted or replaced with zeros.

## 5. Worked Numerical Example: Synthetic EWMA & CUSUM Trace `SynthQC-09`

A gravimetric check station monitors $100.0\ \mu\text{L}$ dispenses with target $\mu_0 = 100.0\ \mu\text{L}$ and baseline $\sigma = 0.80\ \mu\text{L}$.
1. **EWMA asymptotic limits** for $\lambda = 0.25$ and $L = 3.0$:
   $$\text{Half-width} = 3.0 (0.80) \sqrt{\frac{0.25}{2 - 0.25}} = 2.40 \sqrt{\frac{0.25}{1.75}} = 2.40 \times 0.37796 = 0.9071\ \mu\text{L}$$
   giving $\text{UCL}_\infty = 100.91\ \mu\text{L}$ and $\text{LCL}_\infty = 99.09\ \mu\text{L}$.
2. **Two-step EWMA update** from $z_0 = 100.0$ for observations $x_1 = 101.2$, $x_2 = 101.4$:
   - $z_1 = 0.25(101.2) + 0.75(100.0) = 100.30\ \mu\text{L}$
   - $z_2 = 0.25(101.4) + 0.75(100.30) = 100.575\ \mu\text{L}$ (still within asymptotic limit, approaching drift alarm).
3. **Upper CUSUM update** with $K = 0.5\sigma = 0.40\ \mu\text{L}$ ($\mu_0 + K = 100.40$) and $H = 4.0\sigma = 3.20\ \mu\text{L}$:
   - $C_1^+ = \max(0, 101.2 - 100.40 + 0) = 0.80\ \mu\text{L}$
   - $C_2^+ = \max(0, 101.4 - 100.40 + 0.80) = 1.80\ \mu\text{L} < 3.20\ \mu\text{L}$.

## 6. Model Boundaries

EWMA and CUSUM thresholds assume independent, approximately stationary residuals under nominal operation; correlated thermal cycles or batch-level reagent lot shifts violate independence and elevate false-alarm rates unless grouped by batch.
