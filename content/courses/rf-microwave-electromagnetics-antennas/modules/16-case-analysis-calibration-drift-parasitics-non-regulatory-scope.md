# Case Analysis: Calibration Drift, Unmodeled Parasitics & Non-Regulatory RF/Medical Scope Boundaries

## Learning aims

During checkout of an S-band RF resonant probe and receiver front-end on a benchtop vector network analyzer (VNA), suppose the scalar input reflection magnitude suddenly jumps from its healthy baseline $|\Gamma_m| = 0.200$ ($\mathrm{VSWR} = 1.500$, return loss $13.98\ \mathrm{dB}$) up to **$|\Gamma_m| = 0.450$** ($\mathrm{VSWR} = 2.636$, return loss $6.94\ \mathrm{dB}$)! An engineer staring solely at that scalar return-loss spike faces a costly diagnostic trap: **two physically opposite faults generate the exact same $|\Gamma_m| = 0.450$ reading!** Under **Model M1 (VNA 1-Port Directivity Calibration Drift)**, thermal drift in the benchtop directional bridge introduces an uncompensated directivity error $e_{00} = +0.250$ in phase with the healthy DUT ($|\Gamma_a| = 0.200$ unchanged, true reflected power still just $4.00\%$, receiver noise factor healthy); tearing apart and re-soldering the RF coil wastes days and risks damaging healthy hardware! Under **Model M2 (True DUT Connector / Coil Parasitic Detuning)**, VNA calibration remains pristine ($e_{00} = 0$), while mechanical connector stress or stray tuning-capacitor parasitic reactance shifts true DUT reflection to $|\Gamma_a| = 0.450$—spiking real reflected RF power **$5\times$ from $4.00\%$ to $20.25\%$**, overheating a transmit power amplifier (PA) or degrading receiver SNR! This capstone case proves **sensitivity Jacobian rank-1 deficiency**, sizes **orthogonal verification-load and directional-coupler discrimination SNRs**, enforces **conservative pre-resolution power protection**, and completes a rigorous **non-regulatory RF, medical-MRI SAR, and EMC scope audit**.

## Structural degeneracy of a scalar VNA reflection jump ($|\Gamma_m|$)

Compare both competing physical hypotheses calibrated identically to the observed $|\Gamma_m| = 0.450$ upset on a $Z_0 = 50.0\ \Omega$ test bench (under aligned real phase so $|\Gamma_m| = e_{00} + |\Gamma_a|$):

| Diagnostic observable | Healthy baseline | **Model M1** (VNA drift $e_{00} = 0.250$, healthy DUT) | **Model M2** (Clean VNA $e_{00} = 0$, detuned DUT) | Separates M1 vs. M2? |
|---|---:|---:|---:|---|
| Measured VNA scalar $|\Gamma_m|$ | $0.200$ | **$0.450$** | **$0.450$** | **No** ($\Delta = 0$, degenerate!) |
| Displayed VNA $\mathrm{VSWR}_m$ | $1.500$ | **$2.636$** | **$2.636$** | **No** (bijective re-scaling!) |
| Displayed Return Loss ($\mathrm{dB}$) | $13.98$ | **$6.94$** | **$6.94$** | **No** (bijective re-scaling!) |
| Latent VNA directivity error $e_{00}$ | $0.000$ | $0.250$ | $0.000$ | Latent unknown |
| Latent true DUT reflection $|\Gamma_a|$ | $0.200$ | $0.200$ | $0.450$ | Latent unknown |
| Precision $50\ \Omega$ load check $|\Gamma_{m,\mathrm{ver}}|$ | $0.000$ | **$0.250$** | **$0.000$** | **Yes** ($\Delta = 0.250$, $8.33\sigma$!) |
| Directional-coupler reflected power $100|\Gamma_a|^2$ ($\%$) | $4.00\%$ | **$4.00\%$** | **$20.25\%$** | **Yes** ($\Delta = 16.25\ \mathrm{pp}$, $6.50\sigma$!) |

Notice a subtle trap caught immediately by the top three rows: switching the VNA display format from $|\Gamma_m|$ to $\mathrm{VSWR}_m = (1 + |\Gamma_m|)/(1 - |\Gamma_m|)$ or Return Loss $-20\log_{10}|\Gamma_m|$ adds **zero new information**—those are strictly bijective nonlinear functions of the exact same single scalar!

## Derivation: sensitivity Jacobian rank deficiency and orthogonal diagnostic SNR

Let the latent two-component fault vector be $\boldsymbol{\theta} = (e_{00},\,|\Gamma_a|)^T$ ($p = 2$ unknowns). Local **structural identifiability** requires the $m \times 2$ sensitivity Jacobian matrix $J_{ij} = \partial y_i / \partial \theta_j$ of the observed diagnostic vector $\mathbf{y} = (y_1, \dots, y_m)^T$ to have **full column rank** ($\operatorname{rank}(\mathbf{J}) = 2$).

### 1. Proof of rank-1 deficiency from scalar $|\Gamma_m|$ alone ($m = 1$)

Observing only $y_1 = |\Gamma_m| = e_{00} + |\Gamma_a|$ produces a $1 \times 2$ sensitivity row vector:

$$
\mathbf{J}_1 = \begin{bmatrix} \dfrac{\partial |\Gamma_m|}{\partial e_{00}} & \dfrac{\partial |\Gamma_m|}{\partial |\Gamma_a|} \end{bmatrix} = \begin{bmatrix} 1 & 1 \end{bmatrix}, \qquad \operatorname{rank}(\mathbf{J}_1) = 1 < 2.
$$

Because $1 < 2$, $\mathbf{J}_1$ possesses an infinite 1D null-space contour $e_{00} + |\Gamma_a| = 0.450$! Repeating $1{,}000$ averaged VNA sweeps or lowering IF bandwidth to crush trace noise never lifts $\operatorname{rank}(\mathbf{J}_1)$ above $1$—you MUST add an **orthogonal physical measurement** whose sensitivity row is linearly independent of $[1,\ 1]$!

### 2. Lifting Jacobian rank to 2 with two orthogonal bench probes

1. **Precision $50.0\ \Omega$ verification load ($y_2 = |\Gamma_{m,\mathrm{ver}}| = |e_{00}|$):** Detaching the DUT and screwing on a certified $50.0\ \Omega$ termination sets true $\Gamma_{\mathrm{ver}} = 0$ identically, so $y_2$ measures VNA directivity drift $e_{00}$ with $\partial y_2 / \partial |\Gamma_a| = 0$!
2. **Independent directional-coupler RF power sensor ($y_3 = f_{\mathrm{ref}} = 100\,|\Gamma_a|^2$ in $\%$):** Inserting a calibrated external forward/reverse power coupler directly at the DUT port measures true load reflected power with $\partial y_3 / \partial e_{00} = 0$!

Pairing $y_1$ with either orthogonal channel (or better yet, using BOTH $y_2$ and $y_3$ simultaneously!) yields a full-rank Jacobian with strictly nonzero determinant:

$$
\mathbf{J}_{23} = \begin{bmatrix} 1 & 0 \\ 0 & 200\,|\Gamma_a| \end{bmatrix}, \qquad \det(\mathbf{J}_{23}) = 200\,|\Gamma_a| \neq 0 \quad \implies \quad \operatorname{rank}(\mathbf{J}_{23}) = 2!
$$

### 3. Practical identifiability via discrimination Signal-to-Noise Ratio ($\mathrm{SNR}_{\mathrm{disc}}$)

Even at full rank 2, instrument noise can blur competing hypotheses if signal separation is too small. For each orthogonal channel $y$ carrying standard measurement uncertainty $\sigma_y$, practical fault resolution requires exceeding the $3\sigma$ engineering decision bar:

$$
\mathrm{SNR}_{\mathrm{disc}}(y) = \frac{\left|y_{\mathrm{M2}} - y_{\mathrm{M1}}\right|}{\sigma_y} \ge 3.0.
$$

## Fully worked example

Execute the complete quantitative fault-separation, conservative power-protection, and dual-probe audit for the $|\Gamma_m| = 0.450$ VNA upset.

1. **True DUT reflected power under Model M2 ($|\Gamma_a| = 0.450$ vs. milder $0.350$) compared to Model M1 ($|\Gamma_a| = 0.200$):**
   - Under Model M1 (VNA drift $e_{00} = +0.250$, healthy DUT $|\Gamma_a| = 0.200$), true reflected power fraction remains $f_{\mathrm{ref,M1}} = 100(0.200)^2 = 4.00\%$.
   - Under Model M2 (clean VNA $e_{00} = 0$, detuned DUT $|\Gamma_a| = 0.450$):

$$
f_{\mathrm{ref,M2}} = 100\,(0.450)^2 = 20.25\% \qquad (\text{a } 5.06\times \text{ surge in reverse RF power!}).
$$

   - *(Compare a milder parasitic detuning $|\Gamma_a| = 0.350$: $f_{\mathrm{ref}} = 100(0.350)^2 = 12.25\%$.)*

2. **Orthogonal precision $50.0\ \Omega$ verification-load discrimination SNR ($\sigma_\Gamma = 0.030$):**
   - Model M1 predicts $|\Gamma_{m,\mathrm{ver}}| = 0.250$; Model M2 predicts $0.000$:

$$
\mathrm{SNR}_{\mathrm{ver}} = \frac{|0.250 - 0.000|}{0.030} = 8.333\sigma \gg 3.0\sigma!
$$

   A 30-second non-invasive $50\ \Omega$ load check resolves VNA directivity drift decisively!

3. **Orthogonal directional-coupler reflected-power discrimination SNR ($\sigma_{\mathrm{ref}} = 2.50\ \mathrm{pp}$):**
   - Model M1 predicts $4.00\%$; Model M2 predicts $20.25\%$:

$$
\mathrm{SNR}_{\mathrm{pwr}} = \frac{|20.25 - 4.00|}{2.50} = \frac{16.25}{2.50} = 6.500\sigma > 3.0\sigma!
$$

   **Why execute BOTH orthogonal probes?** A single channel could misattribute a **simultaneous mixed fault**—for instance, $e_{00} = +0.100$ mild VNA warm-up drift coinciding with $|\Gamma_a| = 0.350$ cracked solder-joint parasitic capacitance! Running BOTH the $50\ \Omega$ verification load AND the directional power coupler provides an overdetermined check ($m = 3 > p = 2$) that exposes mixed faults and unmodeled cable-connector phase shifts immediately!

4. **Conservative engineering bounds prior to resolution:**
   Before the $50\ \Omega$ load and power coupler settle M1 versus M2, an honest RF engineer enforces **worst-case bounds across BOTH hypotheses simultaneously**: keep RF transmit drive throttled to safe low-power test levels (guarding the power amplifier and coil against M2's $20.25\%$ reverse power) AND run the fast non-invasive $50\ \Omega$ verification-load check BEFORE desoldering or dismantling potentially healthy RF coil hardware!

## Decision discipline and non-regulatory RF, medical-MRI & EMC scope audit

Clearing $8.33\sigma$ on a verification load settles only a binary bench-level diagnostic hypothesis—it NEVER establishes legal regulatory compliance or clinical human-subject safety! In real engineering practice, stray parasitic capacitance across an RF coil tuning capacitor or connector housing shifts resonance downward and changes near-field electric-to-magnetic field ratios, which in clinical MRI hardware can create dangerous localized tissue heating (**Specific Absorption Rate, SAR**) even when port $|S_{11}|$ appears acceptable!

Conclude every RF, microwave, waveguide, RF coil, and EMC instrumentation audit with a crystal-clear **non-regulatory safety and scope verification**: this entire course package (`rf-microwave-electromagnetics-antennas`, `version: 0.2.0`) is a personal hobby and learning open-source STEM project developed with substantial AI assistance using exclusively `synthetic-original` educational models and CSV tables (`maturity: partial`, `review: unreviewed`, `mode: formative-only`). It contains **no FCC, ITU, or national radio-frequency transmitter licensing or Part 15/18/90/97 type acceptance, no medical-MRI Specific Absorption Rate (SAR / IEC 60601-2-33 / FDA) safety clearance or human-subject exposure approval, no CISPR, CE, UL, or MIL-STD-461 regulatory EMC compliance certification, no high-power RF thermal burn or non-ionizing radiation exposure approval, no Professional Engineer (PE) design stamp, no university academic credit, and no HR credentialing**.
