# Case Analysis: Model Discrimination & Parameter Identifiability in Synthetic Machining & Metrology

## Learning aims

Probing a single machined datum feature after a two-hour CNC warm-up—and finding a repeatable $+24.0\ \mu\mathrm{m}$ positioning offset—feels temptingly decisive. Many novice machinists immediately type a $-120\ \mathrm{ppm}$ linear pitch-error compensation factor into the CNC controller and walk away—only to discover the next morning on a cold start, or on a taller workpiece fixture, that the controller compensation just *injected* a brand-new $12\text{ to }20\ \mu\mathrm{m}$ error! Why? Because a single scalar measurement at one travel coordinate, one Abbe height, and one temperature state leaves linear scale error, angular Abbe pitch error, and thermal loop expansion completely **structurally non-identifiable**. This capstone case module formalizes local sensitivity Jacobians, rank deficiency, practical signal-to-noise discrimination, and minimal **orthogonal metrology probes** to separate competing manufacturing error models honestly.

## Structural non-identifiability in CNC positioning and bore SPC

Two ubiquitous parameter degeneracies plague precision machining and dimensional metrology:

1. **Scale-gain versus Abbe-pitch versus thermal-drift degeneracy:**
   Consider a linear CNC axis carrying a cutting tool or CMM probe whose measured linear positioning error $\varepsilon$ at travel station $x$, vertical Abbe offset $L_{\mathrm{Abbe}}$, and frame temperature rise $\Delta T$ obeys the linearized superposition model:
   $$
   \varepsilon(x, L_{\mathrm{Abbe}}, \Delta T) = s\, x + \theta\, L_{\mathrm{Abbe}} + \alpha_{\mathrm{eff}}\, x\, \Delta T,
   $$
   where $s$ is the ballscrew/encoder linear pitch gain error ($\mu\mathrm{m/mm}$), $\theta$ is guideway carriage pitch error ($\mu\mathrm{rad} \times 10^{-3} = \mu\mathrm{m/mm}$), and $\alpha_{\mathrm{eff}}$ is the uncompensated structural-loop thermal expansion coefficient ($\mu\mathrm{m/(mm\cdot K)}$). Suppose a technician runs one warm-state calibration artifact at fixed $(x_0, L_{\mathrm{Abbe},0}, \Delta T_0) = (200\ \mathrm{mm},\ 200\ \mathrm{mm},\ 5.0\ \mathrm{K})$ and measures $\varepsilon_{\mathrm{obs}} = +24.00\ \mu\mathrm{m}$. Two starkly different physical models match that exact reading with zero residual:
   - **Model M1 (Pure Linear Scale Error):** $\theta_1 = 0$, $\alpha_{\mathrm{eff},1} = 0$, and $s_1 = 0.120\ \mu\mathrm{m/mm}$ ($120.0\ \mu\mathrm{m/m}$):
     $$
     \varepsilon_1(x, L_{\mathrm{Abbe}}, \Delta T) = 0.120\, x.
     $$
   - **Model M2 (Coupled Abbe Pitch + Thermal Loop Drift):** $s_2 = 0$, pitch error $\theta_2 = 60.0\ \mu\mathrm{rad}$ ($0.060\ \mu\mathrm{m/mm}$), and differential thermal expansion $\alpha_{\mathrm{eff},2} = 12.0\ \mu\mathrm{m/(m\cdot K)}$ ($0.012\ \mu\mathrm{m/(mm\cdot K)}$):
     $$
     \varepsilon_2(x, L_{\mathrm{Abbe}}, \Delta T) = 0.060\, L_{\mathrm{Abbe}} + 0.012\, x\, \Delta T.
     $$
   At $(200,\ 200,\ 5.0)$, **M1** predicts $0.120(200) = 24.00\ \mu\mathrm{m}$ and **M2** predicts $0.060(200) + 0.012(200)(5.0) = 12.00 + 12.00 = 24.00\ \mu\mathrm{m}$—identical to machine precision!

2. **Tool flank wear versus spindle thermal growth in bore SPC:**
   Similarly, when a subgroup $\bar{X}$-chart (as in Virtual Lab subgroup `S6`) flags a $+16\ \mu\mathrm{m}$ bore-diameter shift after forty consecutive parts, single-bore measurements constrain only the sum $\Delta\mu = \Delta\mu_{\mathrm{wear}} + \Delta\mu_{\mathrm{thermal}}$. Indexing the insert immediately without checking a cold reference artifact or probing a fresh test cut with a brand-new insert leaves wear and spindle growth confounded.

## Derivation: sensitivity Jacobian rank deficiency and orthogonal probe SNR

Write the observable measurement vector $\mathbf{y} = (\varepsilon^{(1)}, \dots, \varepsilon^{(m)})^T$ as a linear map of the three unknown machine parameters $\boldsymbol{\theta} = (s,\ \theta,\ \alpha_{\mathrm{eff}})^T$ through the $m \times 3$ **sensitivity Jacobian matrix** $\mathbf{J}$ with entries $J_{ij} = \partial \varepsilon^{(i)} / \partial \theta_j$:

$$
\mathbf{y} = \mathbf{J}\,\boldsymbol{\theta}, \qquad J_{i,\cdot} = \begin{bmatrix} x^{(i)} & L_{\mathrm{Abbe}}^{(i)} & x^{(i)}\,\Delta T^{(i)} \end{bmatrix}.
$$

A parameter vector $\boldsymbol{\theta}$ is **structurally identifiable** if and only if $\mathbf{J}$ achieves full column rank, $\operatorname{rank}(\mathbf{J}) = 3$. When an operator takes $m$ repeat readings at the *single* setpoint $(200,\ 200,\ 5.0)$, every row of $\mathbf{J}$ is identical:

$$
\mathbf{J}_{\mathrm{single}} = \begin{bmatrix} 200 & 200 & 1000 \\ 200 & 200 & 1000 \\ \vdots & \vdots & \vdots \end{bmatrix} \implies \operatorname{rank}\left(\mathbf{J}_{\mathrm{single}}\right) = 1 < 3.
$$

Repeating the identical gage-block check twenty times reduces random noise by $\sqrt{20}$ yet leaves a **two-dimensional unobservable null space** ($\operatorname{dim}\ker\mathbf{J} = 2$): replication at one setpoint *never* breaks structural degeneracy!

To lift $\operatorname{rank}(\mathbf{J})$ from $1$ to $3$, design a minimal set of **orthogonal metrology probes** whose rows span $\mathbb{R}^3$ linearly:
- **Probe A (Cold-start temperature variation, $\Delta T = 0\ \mathrm{K}$ at $x = 200,\ L_{\mathrm{Abbe}} = 200$):** Row $\begin{bmatrix} 200 & 200 & 0 \end{bmatrix}$. Subtracting from the warm row isolates $\alpha_{\mathrm{eff}}$ directly!
- **Probe B (Abbe-offset shift, $L_{\mathrm{Abbe}} = 0\ \mathrm{mm}$ at $x = 200,\ \Delta T = 5.0\ \mathrm{K}$):** Row $\begin{bmatrix} 200 & 0 & 1000 \end{bmatrix}$. Subtracting from the baseline row isolates guideway pitch error $\theta$ directly!
- **Probe C (Multi-station travel sweep, e.g., $x = 20\ \mathrm{mm}$ at $L_{\mathrm{Abbe}} = 200,\ \Delta T = 5.0\ \mathrm{K}$):** Row $\begin{bmatrix} 20 & 200 & 100 \end{bmatrix}$. Because Abbe error stays constant with travel (at fixed pitch $\theta$) while linear scale error scales directly with $x$, short travel cleanly separates constant offset from linear gain!

Checking the determinant of the $3 \times 3$ Jacobian assembled from the baseline plus Probes A and B confirms full rank:

$$
\det \begin{bmatrix} 200 & 200 & 1000 \\ 200 & 200 & 0 \\ 200 & 0 & 1000 \end{bmatrix} = 200 \times (-200) \times (-1000) = 4.0 \times 10^7 \neq 0 \implies \operatorname{rank}(\mathbf{J}) = 3.
$$

Beyond structural identifiability, **practical identifiability** requires that the predicted model separation $|\varepsilon_{\mathrm{M2}} - \varepsilon_{\mathrm{M1}}|$ substantially exceed the metrology standard uncertainty $\sigma_{\mathrm{meas}}$, quantified by the **discrimination signal-to-noise ratio**:

$$
\mathrm{SNR}_{\mathrm{disc}} = \frac{\left|\varepsilon_{\mathrm{M2}} - \varepsilon_{\mathrm{M1}}\right|}{\sigma_{\mathrm{meas}}}.
$$

A clean discrimination protocol targets $\mathrm{SNR}_{\mathrm{disc}} \ge 3.0\text{ to }5.0$ so random CMM noise cannot flip the model decision.

## Fully worked example

Evaluate competing models **M1** ($\varepsilon_1 = 0.120\, x$) and **M2** ($\varepsilon_2 = 0.060\, L_{\mathrm{Abbe}} + 0.012\, x\, \Delta T$) against a synthetic CMM/interferometer noise floor of $\sigma_{\mathrm{meas}} = 1.50\ \mu\mathrm{m}$:

1. **Degenerate baseline at $(x = 200\ \mathrm{mm},\ L_{\mathrm{Abbe}} = 200\ \mathrm{mm},\ \Delta T = 5.0\ \mathrm{K})$:**
   - $\varepsilon_1 = 0.120(200) = 24.00\ \mu\mathrm{m}$; $\varepsilon_2 = 0.060(200) + 0.012(200)(5.0) = 12.00 + 12.00 = 24.00\ \mu\mathrm{m}$.
   - Separation is $0.00\ \mu\mathrm{m}$ ($\mathrm{SNR}_{\mathrm{disc}} = 0.0\sigma$): completely indistinguishable.

2. **Orthogonal Probe A — Cold start ($\Delta T = 0.0\ \mathrm{K}$, $x = 200\ \mathrm{mm}$, $L_{\mathrm{Abbe}} = 200\ \mathrm{mm}$):**
   - Model M1 predicts $\varepsilon_1 = 24.00\ \mu\mathrm{m}$ (scale gain ignores temperature).
   - Model M2 predicts $\varepsilon_2 = 0.060(200) + 0 = 12.00\ \mu\mathrm{m}$.
   - Separation is $|\varepsilon_2 - \varepsilon_1| = 12.00\ \mu\mathrm{m}$ ($50.0\%$ below M1), giving
     $$
     \mathrm{SNR}_{\mathrm{disc,A}} = \frac{12.00}{1.50} = 8.00\sigma \gg 3,
     $$
     decisively separating thermal loop drift from fixed pitch-scale error.

3. **Orthogonal Probe B — Zero Abbe offset ($L_{\mathrm{Abbe}} = 0.0\ \mathrm{mm}$, $x = 200\ \mathrm{mm}$, $\Delta T = 5.0\ \mathrm{K}$):**
   - Measuring directly on the scale axis gives $\varepsilon_1 = 24.00\ \mu\mathrm{m}$ versus $\varepsilon_2 = 0 + 0.012(200)(5.0) = 12.00\ \mu\mathrm{m}$—again a $12.00\ \mu\mathrm{m}$ ($8.00\sigma$) clean separation!

4. **Orthogonal Probe C — Short-travel station ($x = 20.0\ \mathrm{mm}$, $L_{\mathrm{Abbe}} = 200\ \mathrm{mm}$, $\Delta T = 5.0\ \mathrm{K}$):**
   - Model M1 predicts $\varepsilon_1 = 0.120(20.0) = 2.40\ \mu\mathrm{m}$.
   - Model M2 predicts $\varepsilon_2 = 12.00 + 0.012(20.0)(5.0) = 13.20\ \mu\mathrm{m}$.
   - Separation is $10.80\ \mu\mathrm{m}$ ($\mathrm{SNR}_{\mathrm{disc,C}} = 10.80 / 1.50 = 7.20\sigma$); by contrast, a mid-travel probe at $x = 100.0\ \mathrm{mm}$ gives $12.00$ vs. $18.00\ \mu\mathrm{m}$ (only $6.00\ \mu\mathrm{m}$, $4.00\sigma$).

5. **Conservative error bounding under unresolved ambiguity:**
   Suppose an engineer must predict worst-case error at an extended heavy-duty envelope ($x = 300\ \mathrm{mm}$, $L_{\mathrm{Abbe}} = 200\ \mathrm{mm}$, $\Delta T = 8.0\ \mathrm{K}$) *before* running Probes A–C. Model M1 forecasts $36.00\ \mu\mathrm{m}$ whereas Model M2 forecasts $12.00 + 0.012(300)(8.0) = 40.80\ \mu\mathrm{m}$. Reporting the conservative upper bound ($40.80\ \mu\mathrm{m}$ plus $2\sigma_{\mathrm{meas}}$) protects tolerance margins honestly until orthogonal probes settle the model.

## Decision limits and what model discrimination cannot prove

Successfully separating **M1** from **M2** proves only that one candidate fits the new probe observations better than its rival; it does **not** guarantee that **M2** is physically complete! Unmodeled effects—such as position-varying guideway pitch $\theta(x)$, ballscrew backlash hysteresis on travel reversal, foundation thermal tilt, or workpiece fixture clamping distortion—can still mimic linear or constant offsets across a small probe set. Always report remaining confounders alongside orthogonal probe plans. All machine-error scenarios here are original synthetic teaching cases and provide no CNC machine-safety authorization, accredited calibration certificate, or production release approval.
