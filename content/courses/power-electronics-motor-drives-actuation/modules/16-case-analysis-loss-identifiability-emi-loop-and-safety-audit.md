# Case Analysis: Switching-Loss vs. Core-Loss Identifiability, EMI Loop Inductance & Non-Operational Safety Audit

## Learning aims

A thermal or efficiency model that matches one nominal operating point to three decimal places can still assign the heat to the completely wrong physical component—causing an engineering redesign to make the hardware *hotter* instead of cooler! On power-electronics test benches, engineers repeatedly confront **structural parameter non-identifiability**: measuring total input-minus-output power loss at a single nominal bus voltage, load current, and switching frequency lumps MOSFET overlap switching loss $P_{\mathrm{sw}}$ and magnetic ferrite core loss $P_{\mathrm{core}}$ together into one scalar sum, leaving the sensitivity Jacobian rank-deficient. Likewise, observing one drain-source overshoot spike $\Delta V_{\mathrm{os}}$ on an oscilloscope cannot separate PCB power-loop inductance $L_{\mathrm{loop}}$ from turn-off current slew rate $di/dt$ or parasitic output capacitance $C_{\mathrm{oss}}$.

This culminating case analysis proves Jacobian rank-1 degeneracy mathematically for switching-versus-core-loss attribution and loop-inductance overshoot, computes exact discrimination signal-to-noise ratios (SNR) separating switching-dominated **Model M1** from core-loss-dominated **Model M2** across orthogonal frequency-stepping and forced-CCM light-load probes, specifies the two-capacitor switch-node ringing test to isolate $L_{\mathrm{loop}}$, enforces conservative worst-case thermal bounds under unresolved ambiguity, and completes our explicit **non-operational safety audit**.

## Case narrative: one calorimetric reading, two conflicting loss budgets

A synthetic $48.0\ \mathrm{V} \to 12.0\ \mathrm{V}$, $I_0 = 10.0\ \mathrm{A}$ ($120\ \mathrm{W}$) synchronous buck stage operating at nominal switching frequency $f_0 = 100.0\ \mathrm{kHz}$ with fixed inductor $L$ undergoes baseline calorimetric loss testing. After subtracting cleanly measured DC ohmic conduction loss ($I^2 R_{\mathrm{dc}}$ from four-wire Kelvin DC resistance measurements), the remaining AC dynamic power loss measures $P_{\mathrm{dyn},0} = 4.00\ \mathrm{W}$ with calorimetric noise uncertainty $\sigma_P = 0.120\ \mathrm{W}$. Simultaneously, a high-bandwidth voltage probe catches a sharp $\Delta V_{\mathrm{os}} = 20.0\ \mathrm{V}$ turn-off drain overshoot spike pushing peak switch-node voltage to $68.0\ \mathrm{V}$ (threatening a $60\ \mathrm{V}$ MOSFET rating!).

Two engineering teams propose conflicting explanations for the $4.00\ \mathrm{W}$ AC dynamic loss using the exact physical scaling laws derived in Modules 4, 6, and 16 (at fixed inductance $L$ with MnZn ferrite Steinmetz exponents $\alpha = 1.50$, $\beta = 2.50 \implies \alpha - \beta = -1.00$):

$$
P_{\mathrm{dyn}}(f_{\mathrm{sw}}, I) = P_{\mathrm{sw},0}\left(\frac{f_{\mathrm{sw}}}{f_0}\right)\left(\frac{I}{I_0}\right) + P_{\mathrm{core},0}\left(\frac{f_0}{f_{\mathrm{sw}}}\right).
$$

- **Model M1 (Switching-loss dominated / sluggish gate drive):** Attributes $80\%$ of dynamic loss to MOSFET hard-switching overlap ($P_{\mathrm{sw},0} = 3.20\ \mathrm{W}$) and only $20\%$ to ferrite core loss ($P_{\mathrm{core},0} = 0.80\ \mathrm{W}$). At baseline $(100.0\ \mathrm{kHz}, 10.0\ \mathrm{A})$, M1 predicts $3.20 + 0.80 = 4.00\ \mathrm{W}$—exact match!
- **Model M2 (Core-loss dominated / poor ferrite grade):** Attributes only $20\%$ to MOSFET switching ($P_{\mathrm{sw},0} = 0.80\ \mathrm{W}$) and $80\%$ to ferrite core loss ($P_{\mathrm{core},0} = 3.20\ \mathrm{W}$). At baseline $(100.0\ \mathrm{kHz}, 10.0\ \mathrm{A})$, M2 predicts $0.80 + 3.20 = 4.00\ \mathrm{W}$—identical match!

Notice the dramatic engineering stakes: if Team 1 is right, doubling $f_{\mathrm{sw}}$ to shrink the inductor will **blow up total loss to $6.80\ \mathrm{W}$** and overheat the MOSFETs! If Team 2 is right, doubling $f_{\mathrm{sw}}$ will **cut total loss down to $3.20\ \mathrm{W}$** by halving ferrite flux swing! Guessing wrong sends the prototype in the exact opposite direction!

## Derivation: Jacobian rank deficiency, orthogonal loss probes, and two-capacitor $L_{\mathrm{loop}}$ extraction

### 1. Structural non-identifiability at a single setpoint

Collect the two unknown baseline loss parameters into vector $\boldsymbol{\theta} = [P_{\mathrm{sw},0},\; P_{\mathrm{core},0}]^\top \in \mathbb{R}^2$. At the single operating point $(f_0, I_0)$, the scalar observation $y_0 = P_{\mathrm{sw},0} + P_{\mathrm{core},0}$ has $1 \times 2$ sensitivity Jacobian:

$$
\mathbf{J}_1 = \begin{bmatrix} \dfrac{\partial y_0}{\partial P_{\mathrm{sw},0}} & \dfrac{\partial y_0}{\partial P_{\mathrm{core},0}} \end{bmatrix} = \begin{bmatrix} 1 & 1 \end{bmatrix}, \qquad \mathrm{rank}(\mathbf{J}_1) = 1 < 2.
$$

Because $\mathrm{rank}(\mathbf{J}_1) = 1 < 2$, the Fisher information matrix $\mathbf{F} = \mathbf{J}_1^\top \mathbf{J}_1 / \sigma_P^2$ is strictly singular ($\det \mathbf{F} = 0$). Crucially, taking **$100$ replicate calorimeter measurements** at $(100.0\ \mathrm{kHz}, 10.0\ \mathrm{A})$ shrinks random noise around the *sum* $4.00\ \mathrm{W}$ by $10\times$ yet adds **zero** linear independence—$\mathrm{rank}(\mathbf{J})$ stays locked at $1$ forever!

### 2. Full-rank orthogonal probes: frequency step and forced-CCM light-load sweep

Now append a second measurement at a **different switching frequency** $f_1 = \gamma f_0$ ($\gamma \ne 1$, holding $I = I_0$) or at a **forced-CCM light load** $I_1 = \lambda I_0$ ($\lambda \ne 1$, holding $f_{\mathrm{sw}} = f_0$):

$$
\mathbf{J}_{\mathrm{freq}} = \begin{bmatrix} 1 & 1 \\ \gamma & \gamma^{-1} \end{bmatrix}, \qquad \det(\mathbf{J}_{\mathrm{freq}}) = \gamma^{-1} - \gamma \ne 0 \quad (\gamma \ne 1),
$$

$$
\mathbf{J}_{\mathrm{load}} = \begin{bmatrix} 1 & 1 \\ \lambda & 1 \end{bmatrix}, \qquad \det(\mathbf{J}_{\mathrm{load}}) = 1 - \lambda \ne 0 \quad (\lambda \ne 1).
$$

Both orthogonal probes restore **full rank $2$**! Quantify probe statistical power via dimensionless **model-discrimination SNR**:

$$
\mathrm{SNR}_{\mathrm{disc}} = \frac{\left|P_{\mathrm{dyn},1} - P_{\mathrm{dyn},2}\right|}{\sigma_P}.
$$

Notice how large step levers ($\gamma = 2.0$ or $\lambda = 0.2$) maximize $|\det(\mathbf{J})|$ and $\mathrm{SNR}_{\mathrm{disc}}$, whereas a tiny $5\%$ frequency nudge ($\gamma = 1.05$) leaves the rows nearly collinear and buries model separation inside instrument noise!

### 3. Companion EMI loop-inductance overshoot & two-capacitor ringing extraction

At turn-off, current commuting abruptly out of the high-side MOSFET through PCB power-loop inductance $L_{\mathrm{loop}}$ (formed by the input ceramic decoupling capacitor, high-side drain-source, low-side drain-source, and return plane) generates inductive drain-to-source voltage overshoot:

$$
\Delta V_{\mathrm{os}} = L_{\mathrm{loop}}\,\frac{di}{dt}.
$$

Observing $\Delta V_{\mathrm{os}} = 20.0\ \mathrm{V}$ alone leaves $(L_{\mathrm{loop}}, di/dt)$ degenerate unless $L_{\mathrm{loop}}$ is measured independently. How do power engineers measure $L_{\mathrm{loop}}$ cleanly on a prototype PCB? Record the switch-node parasitic ringing frequency $f_{\mathrm{ring},1}$ right after turn-off (resonating $L_{\mathrm{loop}}$ against switch output capacitance $C_{\mathrm{oss}}$), then solder a tiny known low-inductance NP0/C0G shunt capacitor $C_{\mathrm{add}}$ across the switch node to record a shifted lower ringing frequency $f_{\mathrm{ring},2}$:

$$
f_{\mathrm{ring},1} = \frac{1}{2\pi\sqrt{L_{\mathrm{loop}}\,C_{\mathrm{oss}}}}, \qquad f_{\mathrm{ring},2} = \frac{1}{2\pi\sqrt{L_{\mathrm{loop}}\,(C_{\mathrm{oss}} + C_{\mathrm{add}})}}.
$$

Solving the two equations simultaneously eliminates unknown $C_{\mathrm{oss}}$ cleanly and extracts PCB loop inductance directly:

$$
C_{\mathrm{oss}} = \frac{C_{\mathrm{add}}}{(f_{\mathrm{ring},1} / f_{\mathrm{ring},2})^2 - 1}, \qquad L_{\mathrm{loop}} = \frac{1}{(2\pi f_{\mathrm{ring},1})^2\,C_{\mathrm{oss}}}.
$$

## Fully worked example

Evaluate the exact M1-versus-M2 separation across three probes ($\sigma_P = 0.120\ \mathrm{W}$) alongside the PCB EMI loop-inductance audit:

1. **Frequency-doubling probe ($f_{\mathrm{sw}} = 200.0\ \mathrm{kHz}$, $\gamma = 2.0$, $I = 10.0\ \mathrm{A}$):**
   - Model M1 (switching-dominated):
     $$
     P_{\mathrm{dyn},1}(200\ \mathrm{kHz}) = 3.20(2.0) + 0.80(0.5) = 6.40 + 0.40 = 6.80\ \mathrm{W}.
     $$
   - Model M2 (core-loss-dominated):
     $$
     P_{\mathrm{dyn},2}(200\ \mathrm{kHz}) = 0.80(2.0) + 3.20(0.5) = 1.60 + 1.60 = 3.20\ \mathrm{W}.
     $$
   - Separation gap and SNR: $|6.80 - 3.20| = 3.60\ \mathrm{W}$, achieving decisive:
     $$
     \mathrm{SNR}_{\mathrm{disc}}(200\ \mathrm{kHz}) = \frac{3.60\ \mathrm{W}}{0.120\ \mathrm{W}} = 30.0\,\sigma!
     $$
   - (At intermediate probe $f_{\mathrm{sw}} = 150.0\ \mathrm{kHz}$, M1 gives $3.20(1.5) + 0.80/1.5 = 5.333\ \mathrm{W}$ versus M2's $3.333\ \mathrm{W}$, gap $2.00\ \mathrm{W} \implies 16.7\,\sigma$; whereas a timid $5\%$ step to $105.0\ \mathrm{kHz}$ yields only $4.122$ vs. $3.888\ \mathrm{W}$, a weak $1.95\,\sigma$!)

2. **Forced-CCM light-load probe ($f_{\mathrm{sw}} = 100.0\ \mathrm{kHz}$, $I = 2.00\ \mathrm{A}$, $\lambda = 0.20$):**
   Because CCM inductor ripple $\Delta I_L$—and hence ferrite core flux swing $\hat{B}$—stays constant in forced CCM regardless of DC load current, core loss stays flat while overlap switching loss drops $5\times$:
   - Model M1: $P_{\mathrm{dyn},1}(2.0\ \mathrm{A}) = 3.20(0.20) + 0.80 = 1.44\ \mathrm{W}$.
   - Model M2: $P_{\mathrm{dyn},2}(2.0\ \mathrm{A}) = 0.80(0.20) + 3.20 = 3.36\ \mathrm{W}$.
   - Discrimination SNR: $|1.44 - 3.36| / 0.120 = 1.92 / 0.120 = 16.0\,\sigma$, providing an independent cross-check!

3. **PCB EMI power-loop overshoot audit ($L_{\mathrm{loop}} = 25.0\ \mathrm{nH} = 0.0250\ \mu\mathrm{H}$, $di/dt = 800.0\ \mathrm{A/\mu s}$):**
   $$
   \Delta V_{\mathrm{os}} = (0.0250\ \mu\mathrm{H})(800.0\ \mathrm{A/\mu s}) = 20.0\ \mathrm{V} \implies V_{DS,\mathrm{pk}} = 48.0 + 20.0 = 68.0\ \mathrm{V},
   $$
   violating a $60\ \mathrm{V}$ MOSFET ceiling! Tightening layout loop area to $L_{\mathrm{loop}} = 8.0\ \mathrm{nH}$ (placing MLCC decoupling directly across the half-bridge over a tight inner return plane) slashes overshoot to $6.4\ \mathrm{V}$ ($54.4\ \mathrm{V}$ peak).

4. **Conservative thermal bounding before probe completion:**
   Until the $200\ \mathrm{kHz}$ and forced-CCM light-load probes resolve M1 versus M2, an engineer must NOT average the two models or pick the lower loss! Conservative thermal screening **must carry M1's worst-case $3.20\ \mathrm{W}$ semiconductor loss bound when sizing the MOSFET heatsink AND carry M2's worst-case $3.20\ \mathrm{W}$ core-loss bound when sizing the inductor thermal rise**, explicitly documenting the $2.40\ \mathrm{W}$ attribution uncertainty band.

## Epistemic limits, residual confounders, and non-operational safety audit

Even a $30.0\,\sigma$ separation between M1 and M2 establishes only **pairwise discrimination inside that two-model family**—never absolute physical certainty! Why? Because a third unmodeled mechanism—such as **Dowell high-frequency AC winding proximity loss** (Lesson 5, scaling upward with $f_{\mathrm{sw}}$) or **capacitive $E_{\mathrm{oss}} f_{\mathrm{sw}}$ and gate-drive $Q_g V_{\mathrm{drv}} f_{\mathrm{sw}}$ losses**—also rises linearly or super-linearly with frequency and can masquerade as overlap switching loss unless audited separately with zero-load forced-CCM runs and infrared thermal imaging of the inductor versus MOSFET packages!

Finally, close this fourteen-week curriculum with an unambiguous **non-operational safety audit**. This entire course package (`power-electronics-motor-drives-actuation`, version `0.2.0`) belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. Every dataset, worked example, virtual-lab CSV, and capstone candidate is strictly `synthetic-original`, unreviewed, and formative-only. Nothing in these seventeen lessons—nor passing any practice item, virtual lab, or five-link capstone audit—confers **UL/IEC electrical safety certification** (such as UL 62368-1 or IEC 61800-5-1), **grid-tie or utility interconnection sign-off** (such as IEEE 1547 or UL 1741), **high-voltage laboratory bench authorization**, CISPR/FCC EMC compliance sign-off, university academic credit, or HR credentialing. Energized power-electronics hardware and spinning motor-drive testbeds carry lethal electric-shock, arc-flash, capacitor-discharge, burn, and mechanical-entanglement hazards that require formal institutional safety training, certified isolation equipment, and qualified human engineering supervision well outside this educational simulation.
