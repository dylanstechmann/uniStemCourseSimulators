# Case Analysis: Model Discrimination & Parameter Identifiability in Synthetic Microfluidic Chips

## Learning aims

Measuring a single steady pressure drop $\Delta P$ at one flow rate $Q$—or capturing one fluorescence mixing image at one downstream station—feels reassuringly quantitative, yet such scalar observations almost never identify the physical parameters of a microfluidic chip uniquely. Two competing physical models can reproduce the exact same single-point measurement while predicting wildly different performance at operating pressures or flow rates just a factor of two away! This capstone case module formalizes **structural versus practical identifiability**, computes local sensitivity Jacobians for rigid versus compliant (PDMS-bulging) microchannels and diffusion versus Taylor-Aris broadening, and designs minimal **orthogonal probes** to break parameter degeneracies.

## Scalar non-identifiability in microchannel flow and transport

Consider two pervasive degeneracies encountered in microfluidic characterization:

1. **Viscosity-height-compliance degeneracy in pressure-flow readings:** In rigid slit flow, $\Delta P / Q = 12\mu L / (w h^3)$. A single measurement at $(\Delta P_0, Q_0)$ constrains only the lumped ratio $\mu / h^3$. Raising fluid viscosity by $+15.8\%$ (for example, unmonitored room cooling or added protein/dextran) while widening channel height by $+5.0\%$ leaves $\mu / h^3$ unchanged ($1.158 / 1.05^3 = 1.000$)! Worse still, in an elastomeric PDMS channel, internal pressure $\Delta P$ deflects the thin polymer ceiling upward, increasing effective height according to the linearized Gervais bulging model $h(\Delta P) = h_0(1 + \beta \Delta P)$. Because $Q \propto h^3 \Delta P$, the compliant pressure-flow relation becomes nonlinear:
   $$
   Q_{\mathrm{bulge}}(\Delta P) = \frac{\Delta P}{R_{h,0}}\left(1 + \beta \Delta P\right)^3.
   $$
   At any *single* calibration pressure $\Delta P_0$, a rigid model **M1** with constant resistance $R_{h,1}$ and a compliant model **M2** with zero-pressure resistance $R_{h,2} = R_{h,1}(1 + \beta \Delta P_0)^3$ produce the **exact same flow rate** $Q_1(\Delta P_0) = Q_2(\Delta P_0)$!

2. **Molecular diffusivity versus Taylor-Aris shear dispersion:** Measuring plug width $\sigma_x$ at a single residence time $t_0$ and single velocity $U_0$ yields one effective diffusivity $D_{\mathrm{eff}} = \sigma_x^2 / (2t_0)$. Without varying velocity $U$, an observer cannot tell whether wide peaks come from high molecular diffusivity $D$ (independent of $U$), parabolic Taylor-Aris shear dispersion ($\propto U^2 h^2 / D$), or dead-volume mixing inside an inlet port!

## Derivation: sensitivity Jacobian, rank deficiency, and orthogonal probe design

Let observable vector $\mathbf{y} = (y_1, \dots, y_m)^T$ depend on unknown parameter vector $\boldsymbol{\theta} = (\theta_1, \dots, \theta_p)^T$. The normalized (logarithmic) local sensitivity Jacobian has entries

$$
S_{ij} = \frac{\partial \ln y_i}{\partial \ln \theta_j} = \frac{\theta_j}{y_i}\frac{\partial y_i}{\partial \theta_j}.
$$

A parameter vector is **locally structurally identifiable** only if $\operatorname{rank}(\mathbf{S}) = p$ (requiring $m \ge p$ linearly independent rows). For a single steady pressure observation $y_1 = \Delta P = 12\mu L Q / (w h^3)$ with unknown parameters $\boldsymbol{\theta} = (\mu, h, w)$, the single-row sensitivity Jacobian is

$$
\mathbf{S} = \begin{bmatrix} 1 & -3 & -1 \end{bmatrix}.
$$

Its rank is $1 < 3$, leaving a two-dimensional degenerate null space! Repeating the exact same flow rate $Q_0$ ten times shrinks random measurement noise by $\sqrt{10}$ but leaves $\operatorname{rank}(\mathbf{S}) = 1$: **replication never breaks structural non-identifiability.**

To restore full rank and distinguish competing models **M1** (rigid) and **M2** (compliant bulging), introduce an **orthogonal probe**—a measurement whose sensitivity row points in a linearly independent direction in parameter space:
- **Multi-pressure sweep ($\Delta P_1 \neq \Delta P_0$):** For rigid **M1**, the apparent conductance $G(\Delta P) = Q / \Delta P = 1/R_{h,1}$ is flat ($dG/d\Delta P = 0$). For compliant **M2**, $G(\Delta P) = (1 + \beta\Delta P)^3 / R_{h,2}$ rises monotonically with $\Delta P$, exposing $\beta$ directly!
- **Reference-fluid swap or optical profilometry:** Measuring $h$ independently by stylus/optical profilometry adds the sensitivity row $\begin{bmatrix} 0 & 1 & 0 \end{bmatrix}$; swapping in a NIST-traceable calibration oil of known viscosity adds $\begin{bmatrix} 1 & 0 & 0 \end{bmatrix}$—lifting rank cleanly to full identifiability!
- **Multi-velocity sweep for dispersion:** Plotting $D_{\mathrm{eff}}$ versus $U^2$ separates the zero-velocity intercept (molecular $D$) from the quadratic slope ($h^2 / (210 D)$ in a slit or $R^2 / (48 D)$ in a capillary).

Even when a model is *structurally* identifiable ($\operatorname{rank}(\mathbf{S}) = p$), it is **practically identifiable** only if the predicted separation $|y_{\mathrm{M2}} - y_{\mathrm{M1}}|$ significantly exceeds the combined measurement uncertainty $\sigma_{\mathrm{meas}}$ (for example, discrimination signal-to-noise ratio $\mathrm{SNR}_{\mathrm{disc}} = |y_{\mathrm{M2}} - y_{\mathrm{M1}}| / \sigma_{\mathrm{meas}} \ge 3$).

## Fully worked discrimination example

Compare two competing synthetic models of a PDMS perfusion channel calibrated identically at $\Delta P_0 = 10{,}000\ \mathrm{Pa}$:
- **Model M1 (rigid channel):** Constant hydraulic resistance $R_{h,1} = 200.0\ \mathrm{Pa\cdot min/\mu L}$, predicting
  $$
  Q_1(\Delta P) = \frac{\Delta P}{200.0}.
  $$
- **Model M2 (compliant PDMS roof bulging):** Zero-pressure resistance $R_{h,2} = 266.2\ \mathrm{Pa\cdot min/\mu L}$ and bulging coefficient $\beta = 1.0 \times 10^{-5}\ \mathrm{Pa}^{-1}$, predicting
  $$
  Q_2(\Delta P) = \frac{\Delta P}{266.2}\left(1 + 1.0 \times 10^{-5}\,\Delta P\right)^3.
  $$

1. **Verify exact degeneracy at the single calibration point $\Delta P_0 = 10{,}000\ \mathrm{Pa}$:**
   - Model M1: $Q_1(10{,}000) = 10{,}000 / 200.0 = 50.00\ \mu\mathrm{L/min}$.
   - Model M2: $(1 + 0.10)^3 = 1.331$, so $Q_2(10{,}000) = (10{,}000 / 266.2) \times 1.331 = 50.00\ \mu\mathrm{L/min}$.
   The separation is identically $0.00\ \mu\mathrm{L/min}$: no amount of repeat averaging at $10{,}000\ \mathrm{Pa}$ can distinguish M1 from M2!

2. **Test a high-pressure orthogonal probe at $\Delta P_1 = 20{,}000\ \mathrm{Pa}$:**
   - Model M1: $Q_1(20{,}000) = 20{,}000 / 200.0 = 100.00\ \mu\mathrm{L/min}$.
   - Model M2: $(1 + 0.20)^3 = 1.728$, so
     $$
     Q_2(20{,}000) = \frac{20{,}000}{266.2} \times 1.728 = 129.83\ \mu\mathrm{L/min}.
     $$
   The separation is $+29.83\ \mu\mathrm{L/min}$ ($+29.8\%$ above M1). With a $\pm 3.0\%$ flow-sensor uncertainty ($\sigma_Q \approx 3.0\ \mu\mathrm{L/min}$ at $100\ \mu\mathrm{L/min}$), the discrimination ratio is $29.83 / 3.0 = 9.9\sigma$—cleanly separating the two models!

3. **Test a low-pressure probe at $\Delta P_2 = 2{,}000\ \mathrm{Pa}$:**
   - Model M1: $Q_1(2{,}000) = 10.00\ \mu\mathrm{L/min}$.
   - Model M2: $(1 + 0.02)^3 = 1.0612$, so $Q_2(2{,}000) = (2000 / 266.2)(1.0612) = 7.973\ \mu\mathrm{L/min}$ ($-20.3\%$ below M1).
   Notice an important practical lesson: if the flow sensor has a fixed *absolute* noise floor of $\sigma_Q = 1.0\ \mu\mathrm{L/min}$, the $2{,}000\ \mathrm{Pa}$ probe gives only a $2.0\sigma$ separation (ambiguous!), whereas the $20{,}000\ \mathrm{Pa}$ probe gives a $29.8\sigma$ separation—provided $20{,}000\ \mathrm{Pa}$ stays safely below the PDMS bond-delamination threshold and maintains $Re < 10$.

## Decision matrix and limits of model discrimination

A disciplined case analysis reports: (i) the complete observable-by-model matrix showing predicted values and measurement uncertainties; (ii) which parameter combinations remain degenerate (e.g., $\mu/h^3$ before independent geometry or reference-fluid calibration); (iii) the minimal orthogonal probe plan (two or more pressures plus optical height metrology or a calibration fluid swap); and (iv) conservative bounds that survive even under model ambiguity (for example, wall shear stress under M2 at $20{,}000\ \mathrm{Pa}$ is lower than M1 at the same flow rate because bulging increases $h$, whereas at fixed $\Delta P$, bulging raises $\tau_w = \frac{h}{2}\frac{\Delta P}{L}$ by $+20\%$). Remember: distinguishing M1 from M2 does not *prove* M2 is exact—unmodeled temperature drift, partial bubble trapping, or shear-thinning fluid rheology could mimic pressure-dependent conductance! All case scenarios here are synthetic-original and strictly formative, carrying no clinical, GMP, or medical-device certification authority.
