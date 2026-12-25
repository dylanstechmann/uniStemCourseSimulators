# Case Analysis: Parameter Identifiability in Semiconductor Diagnostics & Non-Operational Scope Audit

## Learning aims

A curve that fits a single semiconductor test point to six decimal places can still embody the completely wrong physical mechanism—and diverge catastrophically as soon as the device runs at full bias, elevated temperature, or scaled dimensions. In benchtop microdevice characterization, engineers constantly encounter **structural parameter non-identifiability**: distinct microscopic models (such as degraded channel mobility versus parasitic source contact resistance, work-function offset versus fixed oxide charge, or thermally generated dark current versus stray optical leakage) yield identical predictions at one nominal setpoint, leaving the sensitivity Jacobian rank-deficient. This culminating case analysis proves rank-1 Jacobian degeneracy mathematically across three classic semiconductor diagnostics, computes exact discrimination signal-to-noise ratios (SNR) for two degenerate MOSFET models **M1** and **M2** across high- and low-$V_{GS}$ probes, designs minimal orthogonal test matrices (multi-$V_{GS}$ sweep, multi-$L$ transmission-line / $R_{\mathrm{on}}(L)$ extrapolation, multi-$t_{\mathrm{ox}}$ $C$–$V$, and opaque-shutter temperature sweeps), enforces conservative worst-case dissipation bounds under unresolved ambiguity, and completes our explicit non-operational scope audit.

## Case narrative: one clean setpoint, two conflicting transistors

During bench evaluation of a synthetic readout NMOS transistor ($V_{th} = 0.60\ \mathrm{V}$, biased in saturation at $V_{DS} = 3.30\ \mathrm{V}$ and nominal gate voltage $V_{GS,0} = 2.00\ \mathrm{V}$, overdrive $V_{\mathrm{ov},0} = 1.40\ \mathrm{V}$), an automated probe records steady drain current $I_{D,0} = 1.000\ \mathrm{mA}$ with ammeter noise floor $\sigma_I = 0.050\ \mathrm{mA}$ ($50\ \mu\mathrm{A}$). Two engineering sub-teams propose physically distinct explanations that **both reproduce $I_{D,0} = 1.000\ \mathrm{mA}$ identically**:

- **Model M1 (degraded intrinsic mobility / ideal ohmic contacts):** Zero source resistance ($R_s = 0\ \Omega$) and reduced transconductance parameter $k_{n,1} = 2(1.000) / (1.40)^2 = 1.02041\ \mathrm{mA/V^2}$:
  $$
  I_{D,1}(V_{GS}) = \frac{1}{2}\,k_{n,1}\,(V_{GS} - V_{th})^2.
  $$
- **Model M2 (healthy intrinsic channel degraded by parasitic source contact resistance $R_s$):** Full target intrinsic $k_{n,2} = 2.00\ \mathrm{mA/V^2}$, but un-silicided contact resistance $R_s = 400.0\ \Omega$ ($0.400\ \mathrm{k\Omega}$) drops voltage $I_D R_s$ at the source node, shrinking effective gate-to-source overdrive to $V_{GS,\mathrm{eff}} - V_{th} = V_{GS} - V_{th} - I_D R_s$:
  $$
  I_{D,2} = \frac{1}{2}\,k_{n,2}\,(V_{GS} - V_{th} - I_{D,2}\,R_s)^2.
  $$
  Check M2 at $V_{GS,0} = 2.00\ \mathrm{V}$ with $I_{D,2} = 1.000\ \mathrm{mA}$: $I_{D,2} R_s = (1.000\ \mathrm{mA})(0.400\ \mathrm{k\Omega}) = 0.400\ \mathrm{V}$, leaving effective overdrive $1.40 - 0.40 = 1.00\ \mathrm{V}$ and $I_{D,2} = 0.5(2.00)(1.00)^2 = 1.000\ \mathrm{mA}$—exact agreement!

Alongside the MOSFET ambiguity, the bench log holds two companion single-point records: (a) a single flatband voltage measurement $V_{FB} = -0.896\ \mathrm{V}$ from one $10\ \mathrm{nm}$ MOS capacitor, and (b) a single unshuttered dark-room photodiode baseline current $I_{\mathrm{meas}} = 0.005\ \mathrm{pA}$ at $300\ \mathrm{K}$. Which process defect actually occurred—poor channel mobility or bad source contacts? Fixed oxide charge or shifted gate work function? True silicon dark current or stray room-light leak?

## Derivation: Jacobian rank deficiency, quadratic M2 solution, and orthogonal probes

First formalize **local structural identifiability** using the sensitivity Jacobian $\mathbf{J}$ mapping unknown parameter vector $\boldsymbol{\theta} \in \mathbb{R}^p$ to observation vector $\mathbf{y} \in \mathbb{R}^m$. For any single scalar measurement ($m = 1$) trying to identify $p = 2$ parameters—whether $\boldsymbol{\theta} = (k_n, R_s)$ from $I_D(V_{GS,0})$, or $\boldsymbol{\theta} = (\phi_{ms}, Q_f')$ from $V_{FB} = \phi_{ms} - Q_f' / C_{\mathrm{ox}}$, or $\boldsymbol{\theta} = (I_{\mathrm{dark}}, I_{\mathrm{stray}})$ from $I_{\mathrm{meas}} = I_{\mathrm{dark}} + I_{\mathrm{stray}}$—the Jacobian is a $1 \times 2$ row matrix:

$$
\mathbf{J} = \begin{bmatrix} \dfrac{\partial y}{\partial \theta_1} & \dfrac{\partial y}{\partial \theta_2} \end{bmatrix}, \qquad \mathrm{rank}(\mathbf{J}) \le \min(m, p) = 1 < 2.
$$

Because $\mathrm{rank}(\mathbf{J}) = 1 < 2$, the Fisher information matrix $\mathbf{F} = \mathbf{J}^\top \mathbf{J} / \sigma^2$ is **singular** (zero determinant), creating a continuous one-dimensional ridge of parameter pairs matching $y_0$ identically! Notice the vital statistical lesson: repeating $100$ replicate readings at the **same** setpoint $V_{GS,0} = 2.00\ \mathrm{V}$ shrinks random noise $\sigma_I / \sqrt{100}$ around $1.000\ \mathrm{mA}$ yet adds **zero** new linear independence—$\mathrm{rank}(\mathbf{J})$ stays stuck at $1$ forever!

To solve M2 explicitly at any probe voltage $V_{GS} > V_{th}$ (letting $V_{\mathrm{ov}} = V_{GS} - V_{th}$, with $I_D$ in $\mathrm{mA}$, $k_{n,2}$ in $\mathrm{mA/V^2}$, and $R_s$ in $\mathrm{k\Omega}$), expand $I_D = \frac{1}{2} k_{n,2}(V_{\mathrm{ov}} - I_D R_s)^2$ into a quadratic equation in $I_D$:

$$
\left(\frac{1}{2} k_{n,2} R_s^2\right) I_D^2 - \left(1 + k_{n,2} V_{\mathrm{ov}} R_s\right) I_D + \frac{1}{2} k_{n,2} V_{\mathrm{ov}}^2 = 0.
$$

Taking the physical root satisfying $V_{\mathrm{ov}} - I_D R_s > 0$ (the minus sign before the square root) yields:

$$
I_{D,2}(V_{GS}) = \frac{\left(1 + k_{n,2} V_{\mathrm{ov}} R_s\right) - \sqrt{1 + 2 k_{n,2} V_{\mathrm{ov}} R_s}}{k_{n,2} R_s^2}.
$$

Because source feedback $-I_D R_s$ grows nonlinearly with current, sweeping to a second gate bias $V_{GS} \ne V_{GS,0}$ creates a $2 \times 2$ Jacobian of **full rank 2**, separating M1 from M2 with dimensionless **model-discrimination SNR**:

$$
\mathrm{SNR}_{\mathrm{disc}}(V_{GS}) = \frac{\left|I_{D,1}(V_{GS}) - I_{D,2}(V_{GS})\right|}{\sigma_I}.
$$

Each of the three degeneracies breaks cleanly via one **minimal orthogonal probe**:
1. **Breaking $(k_n, R_s)$ degeneracy:** Sweep $V_{GS}$ to high overdrive (nonlinear source degeneration separates M1 from M2) **and** measure deep-triode total on-resistance across an array of drawn channel lengths $L$ at fixed overdrive:
   $$
   R_{\mathrm{on}}(L) = 2 R_s + \frac{L}{\mu_n C_{\mathrm{ox}} W\,(V_{GS} - V_{th})}.
   $$
   Extrapolating $R_{\mathrm{on}}(L)$ to $L \to 0$ (analogous to transfer-length-method TLM contact test structures) isolates total contact resistance $2 R_s$ as the vertical intercept independently of channel mobility!
2. **Breaking $(\phi_{ms}, Q_f')$ degeneracy:** Measure $V_{FB}(t_{\mathrm{ox}}) = \phi_{ms} - (Q_f' / \varepsilon_{\mathrm{ox}})\,t_{\mathrm{ox}}$ across three or more stepped oxide thicknesses on the same wafer; intercept gives $\phi_{ms}$ and slope gives $-Q_f' / \varepsilon_{\mathrm{ox}}$.
3. **Breaking $(I_{\mathrm{dark}}, I_{\mathrm{stray}})$ degeneracy:** Close a verified opaque mechanical shutter (eliminating $I_{\mathrm{stray}}$) and step thermoelectric temperature by $\Delta T = -20\ \mathrm{K}$: true silicon thermal dark current drops $4\times$, whereas stray room-light leakage stays temperature-invariant!

## Fully worked example

Evaluate the exact M1-versus-M2 probe separation at high ($3.60\ \mathrm{V}$), intermediate ($3.00\ \mathrm{V}$), and low ($1.10\ \mathrm{V}$) gate biases against ammeter noise $\sigma_I = 0.050\ \mathrm{mA}$ ($k_{n,1} = 1.02041\ \mathrm{mA/V^2}$, $k_{n,2} = 2.00\ \mathrm{mA/V^2}$, $R_s = 0.400\ \mathrm{k\Omega}$, $V_{th} = 0.60\ \mathrm{V}$):

1. **High-overdrive probe ($V_{GS} = 3.60\ \mathrm{V}$, $V_{\mathrm{ov}} = 3.00\ \mathrm{V}$):**
   - Model M1: $I_{D,1}(3.60) = 0.5(1.02041)(3.00)^2 = 4.5918\ \mathrm{mA}$.
   - Model M2: Solving $0.16 I_D^2 - 3.40 I_D + 9.00 = 0$:
     $$
     I_{D,2}(3.60) = \frac{3.40 - \sqrt{11.56 - 5.76}}{0.32} = \frac{3.40 - \sqrt{5.80}}{0.32} = \frac{3.40 - 2.4083}{0.32} = 3.0990\ \mathrm{mA}.
     $$
   - Discrimination gap and SNR: $|4.5918 - 3.0990| = 1.4928\ \mathrm{mA}$, giving:
     $$
     \mathrm{SNR}_{\mathrm{disc}}(3.60\ \mathrm{V}) = \frac{1.4928\ \mathrm{mA}}{0.050\ \mathrm{mA}} = 29.86\,\sigma,
     $$
     unambiguously separating M1 from M2 in a single sweep! (At intermediate $V_{GS} = 3.00\ \mathrm{V}$, $V_{\mathrm{ov}} = 2.40\ \mathrm{V}$, M2 solves $0.16 I_D^2 - 2.92 I_D + 5.76 = 0$ to yield $I_{D,2} = 2.2082\ \mathrm{mA}$ vs. M1's $2.9388\ \mathrm{mA}$, $14.6\,\sigma$.)

2. **Low-overdrive probe ($V_{GS} = 1.10\ \mathrm{V}$, $V_{\mathrm{ov}} = 0.50\ \mathrm{V}$):**
   - Model M1: $I_{D,1}(1.10) = 0.5(1.02041)(0.50)^2 = 0.1276\ \mathrm{mA}$.
   - Model M2: Solving $0.16 I_D^2 - 1.40 I_D + 0.25 = 0$:
     $$
     I_{D,2}(1.10) = \frac{1.40 - \sqrt{1.96 - 0.16}}{0.32} = \frac{1.40 - 1.3416}{0.32} = 0.1824\ \mathrm{mA}.
     $$
   - Discrimination SNR: $|0.1824 - 0.1276| / 0.050 = 0.0548 / 0.050 = 1.10\,\sigma$—buried inside instrument noise! Notice also the sign flip: M2 lies *above* M1 below $2.00\ \mathrm{V}$ (higher intrinsic $k_n$, tiny $I_D R_s$ drop) and *below* M1 above $2.00\ \mathrm{V}$ (large $I_D R_s$ drop).

3. **Conservative power dissipation bound before probe completion:** At $V_{GS} = 3.60\ \mathrm{V}$ and $V_{DS} = 3.30\ \mathrm{V}$, M1 predicts $P_1 = (3.30)(4.5918) = 15.15\ \mathrm{mW}$ while M2 predicts $P_2 = (3.30)(3.0990) = 10.23\ \mathrm{mW}$. Until the high-$V_{GS}$ or multi-$L$ TLM test breaks the degeneracy, any conservative thermal-margin screen **must carry M1's higher $15.15\ \mathrm{mW}$ upper bound** while explicitly reporting the $4.92\ \mathrm{mW}$ model-ambiguity band.

## Regimes, epistemic limits, and non-operational scope audit

Even a $29.9\,\sigma$ separation between M1 and M2 establishes only **pairwise discrimination within that candidate pair**—never absolute physical validation! Why? Because a third unmodeled mechanism—such as high-field velocity saturation, vertical-field mobility roll-off, or pulsed versus DC self-heating—also bends high-$V_{GS}$ drain current downward like $R_s$. Separating $R_s$ definitively from velocity saturation and self-heating requires combining pulsed low-duty-cycle sweeps with multi-length $R_{\mathrm{on}}(L)$ / TLM structures.

Finally, close every microdevice analysis with a transparent **non-operational scope audit**. This entire fourteen-week package is part of a personal hobby and learning open-source STEM project developed with substantial AI assistance; it is original, unreviewed, formative-only, and built solely on `synthetic-original` teaching models and synthetic CSV records. Nothing in this course—nor passing any practice quiz, virtual lab, or capstone screen—provides cleanroom chemical-safety or hydrofluoric-acid (HF) wet-bench handling authorization, toxic-gas/pyrophoric-precursor procedure approval, foundry PDK mask tape-out sign-off, Class 3B/4 laser or high-voltage probe-station electrical safety certification, university academic credit, or HR credentialing.
