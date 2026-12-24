# Case Analysis: Model Discrimination & Parameter Identifiability in Synthetic Cleanroom & Envelope Diagnostics

## Learning aims

During building commissioning and cleanroom diagnostics, engineers routinely collect single-point scalar metrics—one steady-state particle count $C_{\mathrm{ss}}$ at nominal fan speed, or one single-pressure blower-door leakage reading $Q_{50}$ at $\Delta P = 50\ \mathrm{Pa}$—and use them to forecast off-design energy loads or contamination margins. Yet scalar observations at a single operating setpoint almost never identify underlying physical parameters uniquely: two physically distinct models can reproduce the exact same calibration reading while diverging by more than $50\%$ under real operating conditions! This capstone case module formalizes **structural versus practical identifiability**, derives local logarithmic sensitivity Jacobians and rank deficiency for both cleanroom particle balances and blower-door power-law leakage, executes a complete quantitative model-discrimination calculation comparing competing leakage exponents ($n = 0.50$ versus $n = 0.80$), designs minimal **orthogonal probes** to restore full identifiability, and computes conservative design bounds under unresolved ambiguity.

## Scalar non-identifiability in building and cleanroom diagnostics

Two classic structural degeneracies arise repeatedly in environmental-control field testing:

1. **Single-point cleanroom particle count degeneracy:** Under well-mixed steady operation, $C_{\mathrm{ss}} = G / (Q_{\mathrm{sup}} \eta_{\mathrm{eff}})$. Measuring a single elevated airborne concentration (for instance, $C_{\mathrm{ss}} = 4000\ \mathrm{particles/m^3}$ instead of nominal $2000\ \mathrm{m^{-3}}$) constrains only the lumped ratio $G / (Q_{\mathrm{sup}} \eta_{\mathrm{eff}})$. Three completely different physical faults produce the exact same elevated reading: (a) internal personnel/equipment shedding $G$ doubled; (b) a slipping fan belt or clogged prefilter cut supply airflow $Q_{\mathrm{sup}}$ in half; or (c) a large HEPA filter frame bypass leak collapsed effective filtration efficiency $\eta_{\mathrm{eff}}$ (or room mixing factor $K_{\mathrm{mix}}$). Spending an hour repeating OPC counts at the exact same steady setpoint shrinks Poisson counting noise but never reveals which fault occurred!

2. **Single-pressure blower-door leakage exponent degeneracy (Model M1 vs. Model M2):** Suppose a single-point diagnostic blower-door test at $\Delta P_0 = 50.0\ \mathrm{Pa}$ measures exact leakage $Q(50\ \mathrm{Pa}) = 0.500\ \mathrm{m^3/s}$. Consider two competing physical envelope leakage models calibrated to match $Q(50\ \mathrm{Pa}) = 0.500\ \mathrm{m^3/s}$ identically:
   - **Model M1 (sharp-edged turbulent orifice openings, $n_1 = 0.50$):**
     $$
     Q_1(\Delta P) = C_1\,(\Delta P)^{0.50}, \qquad C_1 = \frac{0.500}{50^{0.50}} = 0.070711\ \mathrm{m^3/(s\cdot Pa^{0.50})}.
     $$
   - **Model M2 (narrow laminar-dominated cracks, $n_2 = 0.80$):**
     $$
     Q_2(\Delta P) = C_2\,(\Delta P)^{0.80}, \qquad C_2 = \frac{0.500}{50^{0.80}} = 0.021867\ \mathrm{m^3/(s\cdot Pa^{0.80})}.
     $$
   At $\Delta P_0 = 50.0\ \mathrm{Pa}$, both models predict $0.5000\ \mathrm{m^3/s}$ with zero discrepancy—yet when extrapolated down to real winter stack/wind infiltration pressure ($\Delta P = 4.0\ \mathrm{Pa}$), Model M1 predicts more than **double** the infiltration heating load of Model M2!

## Derivation: sensitivity Jacobian, rank deficiency, and orthogonal probe design

Let an observable vector $\mathbf{y} = (y_1, \dots, y_m)^T$ depend on an unknown parameter vector $\boldsymbol{\theta} = (\theta_1, \dots, \theta_p)^T$. The normalized (logarithmic) local sensitivity Jacobian $\mathbf{S}$ has dimensionless entries

$$
S_{ij} = \frac{\partial \ln y_i}{\partial \ln \theta_j} = \frac{\theta_j}{y_i}\frac{\partial y_i}{\partial \theta_j}.
$$

A parameter vector $\boldsymbol{\theta}$ is **locally structurally identifiable** only if $\operatorname{rank}(\mathbf{S}) = p$, which requires at least $p$ linearly independent measurement rows ($m \ge p$).

1. **Rank check for steady-state cleanroom concentration:** For $y_1 = C_{\mathrm{ss}} = G / (Q_{\mathrm{sup}} \eta_{\mathrm{eff}})$ with $\boldsymbol{\theta} = (G,\,Q_{\mathrm{sup}},\,\eta_{\mathrm{eff}})$, the single-row sensitivity Jacobian is
   $$
   \mathbf{S}_{\mathrm{clean}} = \begin{bmatrix} 1 & -1 & -1 \end{bmatrix}.
   $$
   Here $\operatorname{rank}(\mathbf{S}_{\mathrm{clean}}) = 1 < 3$, leaving a two-dimensional null space of indistinguishable fault combinations!

2. **Rank check for single-pressure blower-door flow:** For $y_1 = Q(\Delta P_0) = C (\Delta P_0)^n$ with $\boldsymbol{\theta} = (C,\,n)$:
   $$
   \frac{\partial \ln Q}{\partial \ln C} = 1, \qquad \frac{\partial \ln Q}{\partial \ln n} = n \ln(\Delta P_0) \implies \mathbf{S}_{\mathrm{bd},1} = \begin{bmatrix} 1 & n \ln(\Delta P_0) \end{bmatrix}.
   $$
   With one test pressure $\Delta P_0$, $\operatorname{rank}(\mathbf{S}_{\mathrm{bd},1}) = 1 < 2$: $(C, n)$ cannot be separated. Adding a second distinct test pressure $\Delta P_1 \neq \Delta P_0$ stacks a second row:
   $$
   \mathbf{S}_{\mathrm{bd},2} = \begin{bmatrix} 1 & n \ln(\Delta P_0) \\ 1 & n \ln(\Delta P_1) \end{bmatrix}, \qquad \det(\mathbf{S}_{\mathrm{bd},2}) = n \ln\!\left(\frac{\Delta P_1}{\Delta P_0}\right) \neq 0.
   $$
   Because $\det(\mathbf{S}_{\mathrm{bd},2}) \propto \ln(\Delta P_1 / \Delta P_0)$, wide pressure spacing (e.g., $15\ \mathrm{Pa}$ and $60\ \mathrm{Pa}$, ratio $4:1$) maximizes determinant conditioning and shrinks parameter uncertainty!

3. **Practical identifiability and discrimination signal-to-noise ratio ($\mathrm{SNR}_{\mathrm{disc}}$):** Even when $\operatorname{rank}(\mathbf{S}) = p$, competing models M1 and M2 are **practically distinguishable** at probe condition $x$ only if their predicted separation comfortably exceeds the measurement standard uncertainty $\sigma_{\mathrm{meas}}$:
   $$
   \mathrm{SNR}_{\mathrm{disc}}(x) = \frac{|y_{\mathrm{M2}}(x) - y_{\mathrm{M1}}(x)|}{\sigma_{\mathrm{meas}}}.
   $$
   A common diagnostic benchmark requires $\mathrm{SNR}_{\mathrm{disc}} \ge 3.0$ ($3\sigma$ separation) to reject one model cleanly in favor of the other.

4. **Minimal orthogonal probe suite for cleanrooms:** To lift $\mathbf{S}_{\mathrm{clean}}$ from rank $1$ to full rank $3$, pair the room OPC reading with two orthogonal physical measurements:
   - A calibrated **balometer flow hood or Pitot traverse** measuring supply airflow $Q_{\mathrm{sup}}$ directly (adds sensitivity row $\begin{bmatrix} 0 & 1 & 0 \end{bmatrix}$);
   - An **upstream-versus-downstream HEPA aerosol scan or unoccupied burst particle-decay test** ($G = 0$, measuring $N_{\mathrm{eff}} = Q_{\mathrm{sup}}\eta_{\mathrm{eff}}/V$) isolating $\eta_{\mathrm{eff}}$ (adds independent row $\begin{bmatrix} 0 & 1 & 1 \end{bmatrix}$ or $\begin{bmatrix} 0 & 0 & 1 \end{bmatrix}$).
   With $Q_{\mathrm{sup}}$ and $\eta_{\mathrm{eff}}$ pinned independently, $G = C_{\mathrm{ss}} Q_{\mathrm{sup}} \eta_{\mathrm{eff}}$ becomes uniquely identifiable!

## Fully worked example

Quantify model discrimination and conservative winter heating bounds between turbulent-orifice **Model M1** ($n_1 = 0.50$, $C_1 = 0.070711$) and laminar-crack **Model M2** ($n_2 = 0.80$, $C_2 = 0.021867$), both calibrated identically to $Q(50.0\ \mathrm{Pa}) = 0.5000\ \mathrm{m^3/s}$ on a synthetic laboratory envelope, given a blower-door flow-meter uncertainty $\sigma_Q = 0.015\ \mathrm{m^3/s}$.

1. **Exact degeneracy at the single calibration pressure $\Delta P_0 = 50.0\ \mathrm{Pa}$:**
   - $Q_1(50) = 0.070711 \times 50^{0.50} = 0.5000\ \mathrm{m^3/s}$.
   - $Q_2(50) = 0.021867 \times 50^{0.80} = 0.5000\ \mathrm{m^3/s}$.
   Separation is identically $0.000\ \mathrm{m^3/s}$ ($\mathrm{SNR}_{\mathrm{disc}} = 0$): repeating $50\ \mathrm{Pa}$ tests twenty times never distinguishes M1 from M2!

2. **Extrapolation to natural winter infiltration pressure $\Delta P_{\mathrm{nat}} = 4.0\ \mathrm{Pa}$ ($\Delta T = 25.0\ \mathrm{K}$, $\rho = 1.20\ \mathrm{kg/m^3}$, $c_{p,a} = 1006\ \mathrm{J/(kg\cdot K)}$):**
   - Model M1: $Q_1(4.0) = 0.5000 \times (4.0/50.0)^{0.50} = 0.5000 \times 0.28284 = 0.14142\ \mathrm{m^3/s}$, implying sensible infiltration load $\dot{Q}_{\mathrm{inf},1} = 1.20(1006)(0.14142)(25.0) = 4268\ \mathrm{W}$.
   - Model M2: $Q_2(4.0) = 0.5000 \times (4.0/50.0)^{0.80} = 0.5000 \times 0.13258 = 0.06629\ \mathrm{m^3/s}$, implying sensible infiltration load $\dot{Q}_{\mathrm{inf},2} = 1.20(1006)(0.06629)(25.0) = 2001\ \mathrm{W}$.
   Relative separation is $(0.06629 - 0.14142)/0.14142 = -53.1\%$—Model M1 predicts **$2.13\times$ larger** winter heating demand than Model M2 from the exact same $50\ \mathrm{Pa}$ reading!

3. **Evaluating orthogonal diagnostic probes at $\Delta P = 15.0\ \mathrm{Pa}$ and $\Delta P = 100.0\ \mathrm{Pa}$:**
   - **Low-pressure probe ($\Delta P = 15.0\ \mathrm{Pa}$):**
     $$
     Q_1(15) = 0.5000\left(\frac{15}{50}\right)^{0.50} = 0.27386\ \mathrm{m^3/s}, \qquad Q_2(15) = 0.5000\left(\frac{15}{50}\right)^{0.80} = 0.19089\ \mathrm{m^3/s}.
     $$
     Absolute separation is $|0.19089 - 0.27386| = 0.08297\ \mathrm{m^3/s}$ ($-30.3\%$ relative to M1), yielding discrimination SNR:
     $$
     \mathrm{SNR}_{\mathrm{disc}}(15\ \mathrm{Pa}) = \frac{0.08297}{0.015} = 5.53\sigma > 3.0\sigma \quad (\text{cleanly resolved!}).
     $$
   - **High-pressure probe ($\Delta P = 100.0\ \mathrm{Pa}$):**
     $$
     Q_1(100) = 0.5000 \times 2^{0.50} = 0.70711\ \mathrm{m^3/s}, \qquad Q_2(100) = 0.5000 \times 2^{0.80} = 0.87055\ \mathrm{m^3/s}.
     $$
     Separation is $+0.16344\ \mathrm{m^3/s}$ ($+23.1\%$ relative to M1), giving $\mathrm{SNR}_{\mathrm{disc}}(100\ \mathrm{Pa}) = 10.90\sigma$—**provided** $100\ \mathrm{Pa}$ does not pop open a relief damper (Virtual Lab `B5`!), making the safe $15\ \mathrm{Pa}$ to $60\ \mathrm{Pa}$ multi-point sweep the preferred practical probe!

4. **Conservative engineering bound prior to multi-pressure testing:** Until a multi-pressure sweep resolves $n$, sizing winter heating equipment under unresolved model ambiguity must report the conservative upper bound ($4268\ \mathrm{W}$ from M1) rather than optimistic M2 ($2001\ \mathrm{W}$), while flagging the factor-of-two uncertainty explicitly.

## Decision discipline and limits of model discrimination

Distinguishing Model M1 from Model M2 proves only that one parameterized curve fits the probe data better than its rival; it does **not** prove the winning model is physically exact! Unmodeled wind gusts during testing, pressure-flexing flexible duct boots, or thermal-stack drift between pressure stations can mimic elevated $n$ values just as unmonitored door openings mimic HEPA bypass leaks. Every diagnostic case here is a synthetic-original educational exercise and provides no PE mechanical certification, ASTM E779 accreditation, ISO 14644 cleanroom validation, or BSL commissioning sign-off.
