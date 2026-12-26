# Case Analysis: Stiffness-vs.-Friction & Kalman Q/R Identifiability, Contact Stability & Non-Operational Safety Audit

## Learning aims

A control or estimation model that reproduces one nominal bench reading to three decimal places can still attribute the physics to the completely wrong mechanism—causing an engineering fix to push hardware straight into torque saturation or contact chatter! Across experimental robotics, engineers repeatedly encounter **structural parameter non-identifiability**: measuring steady contact push force at a single penetration depth $x_0$ lumps elastic compliance $K_{\mathrm{eq}} x_0$ and constant Coulomb friction $F_c$ into one scalar sum, leaving the sensitivity Jacobian rank-deficient. Likewise, tuning a steady-state Kalman filter solely from its observed gain $K_\infty$ hides a classical **$(Q, R)$ scale degeneracy** because multiplying both noise covariances by any positive constant $c > 0$ leaves $K_\infty$ strictly invariant!

This culminating case analysis proves Jacobian rank-1 degeneracy mathematically for single-penetration stiffness-versus-friction attribution and Kalman $Q/R$ gain invariance, computes exact discrimination signal-to-noise ratios (SNR) separating elastic-dominated **Model M1** from friction-dominated **Model M2** across orthogonal penetration-step and direction-reversal hysteresis probes, demonstrates how empirical innovation variance $S_{\mathrm{emp}}$ breaks Kalman $Q/R$ scale degeneracy, enforces conservative worst-case design bounds before probe completion, and concludes our fourteen-week curriculum with an unambiguous **non-operational cobot safety audit**.

## Case narrative: one push-force reading, two conflicting contact budgets

A synthetic compliant manipulator axis commanded to slow quasi-static forward penetration $x_0 = 20.0\ \mathrm{mm}$ ($0.0200\ \mathrm{m}$) records total steady resisting force $F_{\mathrm{tot},0} = 18.00\ \mathrm{N}$ on a wrist F/T sensor with noise standard deviation $\sigma_F = 0.250\ \mathrm{N}$. Modeling slow quasi-static pushing (neglecting tiny viscous drag $b_f v \approx 0$) yields the linear two-parameter force law:

$$
F_{\mathrm{tot}}(x, \mathrm{sgn}(v)) = K_{\mathrm{eq}}\,x + \mathrm{sgn}(v)\,F_c.
$$

Two sub-teams propose opposite physical attributions matching the baseline forward reading ($\mathrm{sgn}(v) = +1$, $x_0 = 0.0200\ \mathrm{m}$) identically:

- **Model M1 (Elastic-stiffness dominated / stiff workpiece, low friction):** Assigns $K_{\mathrm{eq},1} = 750.0\ \mathrm{N/m}$ and $F_{c,1} = 3.00\ \mathrm{N}$, predicting $750.0(0.0200) + 3.00 = 15.00 + 3.00 = 18.00\ \mathrm{N}$—exact match!
- **Model M2 (Coulomb-friction dominated / compliant surface, high guide/seal stiction):** Assigns $K_{\mathrm{eq},2} = 250.0\ \mathrm{N/m}$ and $F_{c,2} = 13.00\ \mathrm{N}$, predicting $250.0(0.0200) + 13.00 = 5.00 + 13.00 = 18.00\ \mathrm{N}$—identical match!

Notice the dramatic operational stakes: if Team 1 is right, doubling penetration to $40.0\ \mathrm{mm}$ drives force up to **$33.00\ \mathrm{N}$** (breaching our $25.0\ \mathrm{N}$ synthetic ceiling and threatening contact bounce!), whereas if Team 2 is right, $40.0\ \mathrm{mm}$ stays at **$23.00\ \mathrm{N}$** while lubrication or seal replacement—not stiffness softening—is needed to slash the $13.00\ \mathrm{N}$ drag!

## Derivation: Jacobian rank deficiency, orthogonal probes, and Kalman $Q/R$ scale invariance

### 1. Structural rank-1 non-identifiability at one penetration

Assemble the unknown parameter vector $\boldsymbol{\theta} = [K_{\mathrm{eq}},\; F_c]^\top \in \mathbb{R}^2$. At the single forward penetration $x_0 = 0.0200\ \mathrm{m}$, scalar observation $y_0 = x_0 K_{\mathrm{eq}} + F_c$ has $1 \times 2$ sensitivity Jacobian:

$$
\mathbf{J}_1 = \begin{bmatrix} \dfrac{\partial y_0}{\partial K_{\mathrm{eq}}} & \dfrac{\partial y_0}{\partial F_c} \end{bmatrix} = \begin{bmatrix} x_0 & 1 \end{bmatrix} = \begin{bmatrix} 0.0200 & 1 \end{bmatrix}, \qquad \mathrm{rank}(\mathbf{J}_1) = 1 < 2.
$$

Because $\mathrm{rank}(\mathbf{J}_1) = 1$, the $2 \times 2$ Fisher information matrix $\mathbf{F} = \mathbf{J}_1^\top \mathbf{J}_1 / \sigma_F^2$ is strictly singular ($\det \mathbf{F} = 0$). Taking **$100$ repeated force readings** at $x_0 = 20.0\ \mathrm{mm}$ shrinks random measurement noise around the *sum* $18.00\ \mathrm{N}$ by $10\times$ yet appends $100$ collinear rows $[0.0200,\; 1]$—leaving $\mathrm{rank}(\mathbf{J}) = 1$ forever!

### 2. Full-rank orthogonal probes: penetration step and direction-reversal hysteresis

Appending a second measurement either at a **different penetration** $x_1 \neq x_0$ (forward push) or via a **direction-reversal (pull-back) probe** at the exact same penetration $x_0$ ($\mathrm{sgn}(v) = -1$) restores full rank $2$:

$$
\mathbf{J}_{\mathrm{step}} = \begin{bmatrix} x_0 & 1 \\ x_1 & 1 \end{bmatrix}, \qquad \det(\mathbf{J}_{\mathrm{step}}) = x_0 - x_1 \neq 0,
$$

$$
\mathbf{J}_{\mathrm{rev}} = \begin{bmatrix} x_0 & +1 \\ x_0 & -1 \end{bmatrix}, \qquad \det(\mathbf{J}_{\mathrm{rev}}) = -2 x_0 \neq 0.
$$

In fact, subtracting the pull-back reading from the forward reading at fixed $x_0$ cancels elastic stiffness $K_{\mathrm{eq}} x_0$ identically and isolates Coulomb friction directly via the **hysteresis band width** $F_{\mathrm{push}} - F_{\mathrm{pull}} = 2 F_c$! Measure probe statistical separation power through dimensionless **model-discrimination SNR**:

$$
\mathrm{SNR}_{\mathrm{disc}} = \frac{\left|F_{\mathrm{M1}} - F_{\mathrm{M2}}\right|}{\sigma_F}.
$$

### 3. Companion Kalman $Q/R$ scale invariance and innovation-variance resolution

In our companion discrete-time scalar random-walk Kalman filter ($x_{k+1} = x_k + w_k$, $y_k = x_k + v_k$, $\mathrm{Var}(w_k) = q$, $\mathrm{Var}(v_k) = r$), steady-state prior variance solves $P^2 - q P - q r = 0 \implies P^-_\infty = \frac{1}{2}(q + \sqrt{q^2 + 4 q r})$, yielding steady-state Kalman gain and innovation variance:

$$
K_\infty(q, r) = \frac{P^-_\infty}{P^-_\infty + r}, \qquad S_\infty(q, r) = P^-_\infty + r.
$$

Now scale **both** covariances by any positive constant $c > 0$: $(q', r') = (c q, c r)$. Clearly $P^-_\infty(c q, c r) = c\,P^-_\infty(q, r)$, so the constant $c$ cancels out completely in the steady-state Kalman gain while scaling steady-state innovation variance linearly:

$$
K_\infty(c q, c r) = \frac{c\,P^-_\infty}{c\,P^-_\infty + c\,r} = K_\infty(q, r), \qquad S_\infty(c q, c r) = c\,S_\infty(q, r).
$$

Steady-state Kalman gain $K_\infty$ depends **only on the ratio $q / r$** (structural rank-1 scale degeneracy!), whereas matching **empirical innovation variance** $S_{\mathrm{emp}}$ against predicted $S_\infty$ immediately pins down the absolute noise scale $c$ and checks NIS whiteness!

## Fully worked example

Evaluate exact M1-versus-M2 separation across orthogonal probes ($\sigma_F = 0.250\ \mathrm{N}$) alongside the Kalman $Q/R$ innovation-variance check:

1. **Doubled-penetration probe ($x_1 = 40.0\ \mathrm{mm} = 0.0400\ \mathrm{m}$, forward push):**
   - Model M1 (elastic-dominated):
     $$
     F_{\mathrm{M1}}(40.0\ \mathrm{mm}) = (750.0)(0.0400) + 3.00 = 30.00 + 3.00 = 33.00\ \mathrm{N}.
     $$
   - Model M2 (friction-dominated):
     $$
     F_{\mathrm{M2}}(40.0\ \mathrm{mm}) = (250.0)(0.0400) + 13.00 = 10.00 + 13.00 = 23.00\ \mathrm{N}.
     $$
   - Separation gap $|33.00 - 23.00| = 10.00\ \mathrm{N}$, achieving overwhelming discrimination power:
     $$
     \mathrm{SNR}_{\mathrm{disc}}(40.0\ \mathrm{mm}) = \frac{10.00\ \mathrm{N}}{0.250\ \mathrm{N}} = 40.0\,\sigma!
     $$
   - (At an intermediate safer probe $x = 30.0\ \mathrm{mm}$, M1 predicts $25.50\ \mathrm{N}$ vs. M2's $20.50\ \mathrm{N}$, a $5.00\ \mathrm{N}$ gap or $20.0\,\sigma$!)

2. **Direction-reversal (pull-back hysteresis) probe ($x_0 = 20.0\ \mathrm{mm}$, $\mathrm{sgn}(v) = -1$):**
   - Model M1: $F_{\mathrm{M1,pull}} = 15.00 - 3.00 = +12.00\ \mathrm{N}$ (hysteresis band $2 F_{c,1} = 6.00\ \mathrm{N}$).
   - Model M2: $F_{\mathrm{M2,pull}} = 5.00 - 13.00 = -8.00\ \mathrm{N}$ (hysteresis band $2 F_{c,2} = 26.00\ \mathrm{N}$).
   - Discrimination SNR: $|12.00 - (-8.00)| / 0.250 = 20.00 / 0.250 = 80.0\,\sigma$—double the separation without ever exceeding the baseline $20.0\ \mathrm{mm}$ penetration!

3. **Kalman $Q/R$ scale resolution ($c = 4.00$, nominal $S_{\infty,0} = 0.800\ \mathrm{mm^2}$):**
   Scaling $(q, r) \to (4 q, 4 r)$ leaves $K_\infty$ identical while scaling innovation variance to:
   $$
   S_\infty = (4.00)(0.800) = 3.20\ \mathrm{mm^2},
   $$
   immediately observable via empirical innovation monitoring.

4. **Conservative bounding before probe completion:**
   Until the orthogonal penetration and reversal probes resolve M1 versus M2, never average the two models ($500\ \mathrm{N/m}$, $8.0\ \mathrm{N}$) or pick the optimistic case! Conservative design **must carry M1's worst-case $K_{\mathrm{eq}} = 750.0\ \mathrm{N/m}$ when verifying contact-passivity bandwidth and peak force AND carry M2's worst-case $F_c = 13.00\ \mathrm{N}$ when verifying shoulder torque headroom and slip thresholds**, documenting the unresolved attribution interval transparently.

## Epistemic limits, residual confounders, and non-operational safety audit

Even a $40.0\,\sigma$ or $80.0\,\sigma$ separation between M1 and M2 establishes only **pairwise discrimination inside that two-parameter linear family**—never complete physical truth! Three real-world confounders sit outside $K_{\mathrm{eq}} x + \mathrm{sgn}(v) F_c$: **velocity-dependent viscous damping** ($b_f v$), **nonlinear Hertzian contact stiffening** ($F \propto x^{3/2}$), and **thermal wrist F/T strain-gauge baseline drift**, all requiring multi-velocity sweeps and frequent zero-tare checks before trusting fitted contact parameters.

Finally, close this fourteen-week curriculum with an unambiguous **non-operational safety audit**. This entire course package (`optimal-control-state-estimation-robot-manipulation`, version `0.2.0`) belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. Every dynamic model, virtual-lab CSV, QDD BOM estimate, and capstone candidate is strictly `synthetic-original`, unreviewed, and formative-only. Nothing in these seventeen lessons—nor passing any practice item, virtual lab, or five-link capstone audit—confers **ISO 10218-1/2 or ISO/TS 15066 collaborative-robot (cobot) safety certification**, **IEC 61508 / ISO 13849 functional-safety (STO/SLS/SSM) sign-off**, **physical robot actuation or human–robot physical interaction authorization**, university academic credit, or HR credentialing. Energized robotic manipulators carry severe pinch, crush, impact, high-speed entanglement, and electrical hazards requiring certified hardware safety controllers, formal institutional hazard assessments, and qualified human robotics engineering supervision strictly outside this educational simulation.
