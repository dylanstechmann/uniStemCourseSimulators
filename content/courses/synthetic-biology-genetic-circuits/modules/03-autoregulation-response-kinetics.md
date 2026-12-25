# Negative & Positive Autoregulation: Response-Time Speedup & Hysteresis

## Learning aims

Feedback—where a gene product regulates its own promoter—is the most prevalent regulatory motif in both natural bacterial networks and engineered synthetic circuits. Yet reversing a single sign in an autoregulatory loop reverses nearly every dynamical property of the system. **Negative autoregulation (NAR)** accelerates rise times, suppresses sensitivity to promoter or copy-number perturbations, and linearizes dose responses; **positive autoregulation (PAR)** slows response dynamics near switching thresholds, amplifies perturbations, and—when paired with sufficient binding cooperativity—creates hysteretic bistable latches. In this module we derive exact and linearized response times for constitutive expression, NAR, and PAR, compute steady-state logarithmic sensitivity coefficients, and derive the exact saddle-node bifurcation criterion for cooperative positive autoregulation.

## Constitutive baseline versus self-feedback topology

Consider a single synthetic transcription factor $y(t)$ removed by first-order dilution and degradation at rate $\gamma$ ($\mathrm{min}^{-1}$). Under **simple constitutive (unregulated) synthesis** at constant rate $\beta$ ($\mathrm{nM/min}$) starting from $y(0) = 0$:

$$\begin{aligned}
\frac{dy}{dt} &= \beta - \gamma y, \\
y(t) &= y_{\mathrm{ss}}\big(1 - \exp(-\gamma t)\big), \qquad y_{\mathrm{ss}} = \frac{\beta}{\gamma}.
\end{aligned}$$

Setting $y(t_{1/2}) = y_{\mathrm{ss}} / 2$ yields the universal simple-regulation response half-time:

$$t_{1/2}^{(\mathrm{simple})} = \frac{\ln 2}{\gamma}.$$

Notice a fundamental design bottleneck of open-loop (unregulated) gene expression: **increasing promoter strength $\beta$ raises steady-state protein level $y_{\mathrm{ss}}$, yet does not shorten $t_{1/2}$ by a single second!** For a stable synthetic reporter diluted solely by $35$-minute cell division ($\gamma \approx 0.020\ \mathrm{min}^{-1}$), reaching half of steady state always takes $34.7\ \mathrm{min}$. Engineering a faster response in an open-loop gene requires adding an active proteolytic degradation tag (raising $\gamma$) while paying a steep metabolic cost in increased $\beta$ to keep $y_{\mathrm{ss}}$ fixed.

## Derivation: Linearized NAR speedup, sensitivity buffering, and PAR bistability

### 1. Negative autoregulation: linearized speedup and strong-repression rise time

Now connect $y$ to repress its own promoter via a cooperative Hill function with dissociation constant $K$ and Hill coefficient $n$:

$$\frac{dy}{dt} = \frac{\beta K^n}{K^n + y^n} - \gamma y = f_{\mathrm{NAR}}(y) - \gamma y.$$

Because $f_{\mathrm{NAR}}(y)$ is strictly decreasing while $\gamma y$ is strictly increasing, a unique positive steady state $y^*$ always exists satisfying $\frac{\beta K^n}{K^n + (y^*)^n} = \gamma y^*$. To evaluate local response dynamics to a small perturbation $y(t) = y^* + \delta y(t)$, differentiate the right-hand side at $y^*$:

$$\begin{aligned}
\frac{d(\delta y)}{dt} &= \left(f'_{\mathrm{NAR}}(y^*) - \gamma\right)\delta y = -\gamma_{\mathrm{eff}}^{(\mathrm{NAR})}\,\delta y, \\
f'_{\mathrm{NAR}}(y^*) &= -\frac{\beta K^n \cdot n (y^*)^{n-1}}{\big(K^n + (y^*)^n\big)^2} = -\gamma y^* \cdot \frac{n (y^*)^{n-1}}{K^n + (y^*)^n} = -\gamma n\,\theta_{\mathrm{occ}},
\end{aligned}$$

where $\theta_{\mathrm{occ}} = \frac{(y^*)^n}{K^n + (y^*)^n} \in (0, 1)$ is the fractional operator occupancy at steady state! Consequently, the local effective relaxation rate and local half-time are:

$$\begin{aligned}
\gamma_{\mathrm{eff}}^{(\mathrm{NAR})} &= \gamma\big(1 + n\,\theta_{\mathrm{occ}}\big) > \gamma, \\
t_{1/2,\mathrm{local}}^{(\mathrm{NAR})} &= \frac{\ln 2}{\gamma\big(1 + n\,\theta_{\mathrm{occ}}\big)} < t_{1/2}^{(\mathrm{simple})}.
\end{aligned}$$

In the **strong-repression step-response limit** ($K \ll \beta / \gamma$, sharp step-like switch from $y(0) = 0$): while $y(t) < K$, repression is essentially OFF so $\frac{dy}{dt} \approx \beta - \gamma y \approx \beta$, producing linear ballistic accumulation $y(t) \approx \beta t$ until $y$ reaches its steady state $y^* \approx K$ and shuts off its own promoter. The rise half-time to $K / 2$ becomes:

$$t_{1/2,\mathrm{step}}^{(\mathrm{NAR})} \approx \frac{K}{2 \beta} = \frac{\gamma}{2 (\beta / K)} \cdot \frac{1}{\gamma} \ll \frac{\ln 2}{\gamma}.$$

Notice *why* NAR beats open-loop expression without requiring proteolysis tags: NAR uses a high-strength promoter ($\beta \gg \gamma K$) for fast initial acceleration, then brakes automatically at $y^* \approx K$!

Simultaneously, differentiate the steady-state equation $\ln \beta + \ln(K^n / (K^n + (y^*)^n)) = \ln \gamma + \ln y^*$ with respect to $\ln \beta$ to obtain the **steady-state logarithmic sensitivity** (parameter robustness):

$$S_{\beta}^{y^*} = \frac{\partial \ln y^*}{\partial \ln \beta} = \frac{1}{1 + n\,\theta_{\mathrm{occ}}} < 1.$$

Whereas an unregulated gene has unit sensitivity $S_{\beta}^{y^*} = 1$ (a $20\%$ plasmid copy-number jump causes a $20\%$ protein jump), strong dimeric NAR ($\theta_{\mathrm{occ}} \to 1$, $n = 2$) reduces sensitivity to $1/3$, buffering cell-to-cell plasmid copy-number fluctuations!

### 2. Positive autoregulation: critical slowing down and saddle-node bistability

Now reverse feedback polarity so $y$ activates its own promoter with basal leak $\beta_0 \ge 0$:

$$\frac{dy}{dt} = \beta_0 + \frac{\beta y^n}{K^n + y^n} - \gamma y = f_{\mathrm{PAR}}(y) - \gamma y.$$

Differentiating at any steady state $y^*$ (with zero leak $\beta_0 = 0$ and $\theta_{\mathrm{act}} = (y^*)^n / (K^n + (y^*)^n)$) gives:

$$\begin{aligned}
f'_{\mathrm{PAR}}(y^*) &= \gamma n\big(1 - \theta_{\mathrm{act}}\big) > 0, \\
\gamma_{\mathrm{eff}}^{(\mathrm{PAR})} &= \gamma\Big(1 - n\big(1 - \theta_{\mathrm{act}}\big)\Big).
\end{aligned}$$

Two dramatic phenomena emerge immediately:
1. **Response slowdown & sensitivity amplification:** At any stable steady state where $0 < n(1 - \theta_{\mathrm{act}}) < 1$, the effective relaxation rate $\gamma_{\mathrm{eff}}^{(\mathrm{PAR})} < \gamma$ is strictly *slower* than simple regulation, and logarithmic sensitivity $S_{\beta}^{y^*} = \frac{1}{1 - n(1 - \theta_{\mathrm{act}})} > 1$ *amplifies* parameter fluctuations.
2. **Cooperative bistability (for $n = 2$, $\beta_0 = 0$):** Setting $\frac{dy}{dt} = 0$ gives either the trivial OFF state $y_0 = 0$ (always linearly stable since $f'_{\mathrm{PAR}}(0) = 0 < \gamma$) or positive roots satisfying:

$$\frac{\beta y}{K^2 + y^2} = \gamma \iff y^2 - \left(\frac{\beta}{\gamma}\right) y + K^2 = 0.$$

By the quadratic formula, two distinct positive roots exist if and only if the discriminant is positive:

$$\begin{aligned}
\left(\frac{\beta}{\gamma}\right)^2 - 4 K^2 &> 0 \iff \frac{\beta}{\gamma} > 2 K, \\
y_{\pm} &= \frac{1}{2}\left[\frac{\beta}{\gamma} \pm \sqrt{\left(\frac{\beta}{\gamma}\right)^2 - 4 K^2}\,\right].
\end{aligned}$$

The smaller positive root $y_-$ is an **unstable threshold (separatrix)** where $f'_{\mathrm{PAR}}(y_-) > \gamma$, while the larger root $y_+$ is a **stable HIGH (ON) state** where $f'_{\mathrm{PAR}}(y_+) < \gamma$. At the exact saddle-node bifurcation $\beta / \gamma = 2 K$, $y_- = y_+ = K$ and $\gamma_{\mathrm{eff}} = 0$ (**critical slowing down**)! Notice that for non-cooperative $n = 1$ ($\beta_0 = 0$), the equation $\beta / (K + y) = \gamma$ has at most *one* positive root $y^* = \beta/\gamma - K$ (transcritical bifurcation, zero bistability). Thus cooperative self-activation ($n > 1$) is required for a single-gene hysteretic memory switch!

## Fully worked example

1. **Constitutive baseline vs. linearized NAR speedup:**
   Let $\gamma = 0.020\ \mathrm{min}^{-1}$. For an unregulated gene, the rise half-time is:

$$t_{1/2}^{(\mathrm{simple})} = \frac{\ln 2}{0.020} = 34.66\ \mathrm{min}.$$

   Now place the gene under dimeric negative autoregulation ($n = 2$) operating at $y^* = K$ ($\theta_{\mathrm{occ}} = 0.500$). The local relaxation rate, local half-time, and copy-number sensitivity are:

$$\begin{aligned}
\gamma_{\mathrm{eff}}^{(\mathrm{NAR})} &= 0.020\big(1 + 2 \times 0.500\big) = 0.040\ \mathrm{min}^{-1}, \\
t_{1/2,\mathrm{local}}^{(\mathrm{NAR})} &= \frac{\ln 2}{0.040} = 17.33\ \mathrm{min}, \\
S_{\beta}^{y^*} &= \frac{1}{1 + 2 \times 0.500} = 0.500.
\end{aligned}$$

   Increasing cooperativity to $n = 3$ and operating deeper into repression at $y^* = 2 K$ ($\theta_{\mathrm{occ}} = 8/9 = 0.8889$) boosts $\gamma_{\mathrm{eff}} = 0.020(1 + 8/3) = 0.07333\ \mathrm{min}^{-1}$ ($3.67\times$ faster relaxation) and compresses sensitivity to $S_{\beta}^{y^*} = 3/11 = 0.2727$!

2. **Strong-repression ballistic step rise time:**
   If a strongly autorepressed promoter has maximal synthesis rate $\beta = 10.0\ \mathrm{nM/min}$ and repression threshold $K = 20.0\ \mathrm{nM}$ (so $\beta / \gamma = 500\ \mathrm{nM} = 25 K \gg K$), reaching half of the steady state $K / 2 = 10.0\ \mathrm{nM}$ requires only:

$$t_{1/2,\mathrm{step}}^{(\mathrm{NAR})} \approx \frac{20.0}{2 \times 10.0} = 1.00\ \mathrm{min},$$

   nearly $35\times$ faster than the $34.66\ \mathrm{min}$ constitutive baseline!

3. **Dimeric PAR saddle-node thresholds ($n = 2$, $\beta_0 = 0$):**
   Suppose $K = 20.0\ \mathrm{nM}$ and $\beta / \gamma = 50.0\ \mathrm{nM}$ (exceeding the bifurcation threshold $2 K = 40.0\ \mathrm{nM}$). The exact nonzero fixed points are:

$$\begin{aligned}
y_{\pm} &= \frac{50.0 \pm \sqrt{50.0^2 - 4(20.0)^2}}{2} = \frac{50.0 \pm \sqrt{900}}{2} = \frac{50.0 \pm 30.0}{2}, \\
y_- &= 10.0\ \mathrm{nM}\ \text{(unstable threshold)}, \qquad y_+ = 40.0\ \mathrm{nM}\ \text{(stable ON state)}.
\end{aligned}$$

   At $y_+ = 40.0\ \mathrm{nM}$, $\theta_{\mathrm{act}} = 1{,}600 / 2{,}000 = 0.800$, giving $\gamma_{\mathrm{eff}}^{(\mathrm{PAR})} = \gamma\big(1 - 2(0.200)\big) = 0.60\,\gamma$ (40% slower local recovery than constitutive) and amplified sensitivity $S_{\beta}^{y_+} = 1 / 0.60 = 1.667$. Any transient stimulus pushing $y$ above $10.0\ \mathrm{nM}$ latches permanently onto $40.0\ \mathrm{nM}$, whereas stimuli staying below $10.0\ \mathrm{nM}$ decay back to $0$.

## Regimes, model breakdown and biosafety/non-clinical scope

Single-ODE autoregulation models assume negligible transcriptional-translational delay ($\tau_{\mathrm{delay}} \ll 1/\gamma$) and large molecule numbers ($N \gg 100$). Three physical effects break these idealizations:

- **Delay-induced ringing and oscillations in NAR:** When strong negative autoregulation combines high Hill steepness $n$ with transcriptional/translational maturation delay $\tau_{\mathrm{delay}}$ comparable to $1/\gamma$, negative feedback arrives out of phase, converting monotonic speedup into damped ringing or sustained limit-cycle oscillations (analyzed in Module 5).
- **Leaky collapse of PAR OFF-state:** If basal leakiness $\beta_0$ in a positive autoregulator exceeds the lower saddle-node fold threshold, the OFF state disappears completely and every cell snaps permanently into the ON state ("leaky-latch failure").
- **Stochastic noise switching:** In single cells with low copy number, intrinsic bursting noise can spontaneously kick a PAR circuit across $y_-$, producing bimodal populations where mean-field ODEs predict deterministic latching.

All autoregulatory rates, thresholds, and switch parameters in this module are strictly benign `synthetic-original` teaching models. This content is unreviewed, formative-only, non-clinical, and non-GMP, with zero wet-lab protocols or biosafety authorization.
