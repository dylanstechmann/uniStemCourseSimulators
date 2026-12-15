# Case Analysis: Small-Signal, Bandwidth, and Noise Model Identifiability in Analog Circuits

**Course:** Analog Electronics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; identifiability diagnostics address mathematical parameter observability in synthetic circuit models without claiming metrology certification.

## 1. Why Single-Point Amplifier Observations Are Non-Unique

A single scalar measurement of midband gain, $-3\text{ dB}$ corner frequency, or total RMS noise cannot uniquely separate internal transistor parameters from external circuit elements:

1. **Gain–Load Degeneracy:** Measuring $|A_v| = g_m (R_D \parallel r_o)$ at one fixed drain resistor $R_D$ constrains only the product $g_m R_{\text{eff}}$. Two models—say ($g_m = 2.50\text{ mS}, r_o = 50.0\text{ k}\Omega$) vs. ($g_m = 2.25\text{ mS}, r_o = \infty$)—produce the exact same $|A_v| = 22.5$ when $R_D = 10.0\text{ k}\Omega$ ($2.50 \times (10.0 \parallel 50.0) = 2.50 \times 8.333 = 20.83$ vs. $2.083 \times 10.0$).
2. **Miller Pole Degeneracy:** Observing a single $f_{-3\text{dB}}$ from $\tau_{\text{OCTC}} = R_{\text{sig}}[C_{gs} + C_{gd}(1 + g_m R_D)] + R_D(C_{gd} + C_L)$ leaves $(C_{gs}, C_{gd}, C_L)$ collinear along a single hyperplane.
3. **Noise-Floor Degeneracy:** Integrating white plus $1/f$ noise over one bandwidth $f_c$ yields one scalar $v_{n,\text{rms}}$, mixing thermal density $e_{nw}^2$, resistor Johnson noise $4k_B T R_s$, and flicker corner $f_{ce}$.

## 2. Orthogonal Perturbation Design to Break Degeneracies

To isolate degenerate parameters without modifying silicon internals, apply orthogonal external circuit perturbations:

- **Load-resistor stepping ($R_D$ sweep):** Measuring $|A_v(R_D)|$ across two distinct $R_D$ values breaks $(g_m, r_o)$ degeneracy because $1/|A_v| = \frac{1}{g_m r_o} + \frac{1}{g_m R_D}$ is linear in $1/R_D$, giving slope $1/g_m$ and intercept $1/(g_m r_o)$!
- **Source-resistance stepping ($R_{\text{sig}}$ sweep):** Varying $R_{\text{sig}}$ scales only the input node time constant $\tau_{\text{in}} = R_{\text{sig}}[C_{gs} + C_{gd}(1 + |A_v|)]$ while leaving $R_D(C_{gd} + C_L)$ unchanged, separating input Miller capacitance from output load capacitance.
- **Frequency-band splitting and source-$R_s$ variation:** Sweeping $R_s$ isolates amplifier voltage noise $e_n^2$ from current noise $i_n^2 R_s^2$, while octave-band PSD measurements separate $1/f$ slope from the flat thermal floor.

## 3. Worked Example: Breaking $(g_m, r_o)$ Gain Degeneracy via $R_D$ Stepping

Consider two competing synthetic CS models at $R_D = 10.0\text{ k}\Omega$:
- **Model M1:** $g_m = 2.40\text{ mS}$, $r_o = 40.0\text{ k}\Omega \implies |A_v(10\text{ k}\Omega)| = 2.40 \times (10.0 \parallel 40.0) = 2.40 \times 8.00 = 19.20$.
- **Model M2:** $g_m = 2.1333\text{ mS}$, $r_o = 90.0\text{ k}\Omega \implies |A_v(10\text{ k}\Omega)| = 2.1333 \times (10.0 \parallel 90.0) = 2.1333 \times 9.00 = 19.20$.

Both models match $|A_v| = 19.20$ identically at $R_D = 10.0\text{ k}\Omega$. However, stepping the external load to $R_D = 40.0\text{ k}\Omega$ separates them cleanly:
- **M1:** $|A_v(40\text{ k}\Omega)| = 2.40 \times (40.0 \parallel 40.0) = 48.00$ (slope $1/g_m = 0.4167\text{ k}\Omega$, intercept $1/(g_m r_o) = 0.01042$).
- **M2:** $|A_v(40\text{ k}\Omega)| = 2.1333 \times (40.0 \parallel 90.0) = 59.08$ (slope $1/g_m = 0.4688\text{ k}\Omega$, intercept $1/(g_m r_o) = 0.005208$).

The $11.08$ gain separation ($23\%$) unambiguously discriminates M1 from M2.

## 4. Model Assumptions and Scope Boundaries

Linear $1/|A_v|$ vs. $1/R_D$ regression requires adjusting external bias/coupling so the DC operating point $(I_D, V_{DS})$ stays fixed as AC load $R_D$ changes (otherwise changing $R_D$ shifts $V_{DS}$ and perturbs $r_o$). Bench probe-loading calibration and statistical Bayesian model selection lie outside this deterministic identifiability analysis.
