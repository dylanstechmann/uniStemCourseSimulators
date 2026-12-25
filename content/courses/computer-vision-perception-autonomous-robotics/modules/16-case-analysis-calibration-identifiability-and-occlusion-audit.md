# Case Analysis: Calibration Identifiability, Occlusion Failure Modes & Non-Operational Scope Audit

## Learning aims

Observing a clean, repeatable $+16.00\ \mathrm{px}$ radial calibration residual on a single planar target ring mounted beneath an overhead lab-deck camera feels deceptively straightforward to fix. A hurried developer often edits focal length $f$ upward by $+40\ \mathrm{px}$ in the configuration file, sees the residual drop identically to $0.00\ \mathrm{px}$, and declares calibration complete—only to discover hours later, when placing tall $50\ \mathrm{mL}$ conical tubes or targeting inner microplate wells, that the vision system now injects $4\text{ to }20\ \mathrm{px}$ of brand-new error! Why? Because observing a single planar circle at one fixed standoff $Z_0$ and one fixed radius $r_0$ leaves **focal-length scale error $\delta f$**, **camera standoff height bias $\delta Z$**, and **radial lens distortion $k_1$** completely **structurally non-identifiable**.

This capstone case analysis formalizes **local calibration sensitivity Jacobians**, proves rank deficiency mathematically, designs minimal **orthogonal calibration probes** across radius and depth that lift Jacobian rank from $1$ to $3$ with high practical **discrimination signal-to-noise ratio ($\mathrm{SNR}_{\mathrm{disc}}$)**, analyzes physical **occlusion failure modes** (RANSAC budget starvation and planar PnP flip ambiguity), and enforces a rigorous **non-operational scope audit**. All models remain strictly original synthetic teaching cases developed for hobby and STEM learning; they provide no physical robot ISO-10218 safety certification, live actuator authorization, clinical automation approval, academic credit, or HR credentialing.

## Structural non-identifiability in planar camera calibration

Consider an overhead pinhole camera with nominal focal length $f_0 = 1000.0\ \mathrm{px}$ observing a horizontal calibration target point at lateral distance $X$ from the optical axis and vertical standoff distance $Z$ below the optical center (normalized radius $r = X / Z$). Under small perturbations—focal-length calibration error $\delta f$ ($\mathrm{px}$), camera mounting height bias $\delta Z$ ($\mathrm{m}$, where $\delta Z < 0$ means the lens sits closer than assumed), and unmodeled first-order radial distortion $k_1$—the exact nonlinear image radius $u(X, Z) = (f_0 + \delta f)\frac{X}{Z + \delta Z}\left(1 + k_1 (X/Z)^2\right)$ linearizes around nominal $(f_0, Z, 0)$ to first order as

$$
\Delta u(X, Z) = \left(\frac{X}{Z}\right) \delta f - \left(f_0 \frac{X}{Z^2}\right) \delta Z + \left(f_0 \frac{X^3}{Z^3}\right) k_1.
$$

Suppose a single planar target ring of lateral radius $X_0 = 0.40\ \mathrm{m}$ sits at nominal deck standoff $Z_0 = 1.00\ \mathrm{m}$ ($r_0 = X_0 / Z_0 = 0.40$), and repeated frames show a clean mean radial displacement of $\Delta u_{\mathrm{obs}} = +16.00\ \mathrm{px}$ relative to nominal pinhole prediction $f_0 r_0 = 400.0\ \mathrm{px}$. Two physically incompatible models reproduce $+16.00\ \mathrm{px}$ identically with zero residual:

- **Model M1 (Pure Focal-Length Scale Error):** $\delta f_1 = +40.0\ \mathrm{px}$, $\delta Z_1 = 0$, $k_{1,1} = 0$:
  $$
  \Delta u_1(X, Z) = 40.0 \left(\frac{X}{Z}\right).
  $$
- **Model M2 (Coupled Standoff Height Bias + Pincushion Radial Distortion):** $\delta f_2 = 0$, camera mounted $20.0\ \mathrm{mm}$ closer than CAD ($\delta Z_2 = -0.020\ \mathrm{m}$, so $-f_0 \delta Z_2 = +20.0\ \mathrm{px \cdot m}$), and radial distortion $k_{1,2} = +0.125$ ($f_0 k_{1,2} = +125.0\ \mathrm{px}$):
  $$
  \Delta u_2(X, Z) = 20.0 \left(\frac{X}{Z^2}\right) + 125.0 \left(\frac{X}{Z}\right)^3.
  $$

Check the baseline setpoint $(X_0 = 0.40\ \mathrm{m},\ Z_0 = 1.00\ \mathrm{m})$: Model **M1** predicts $40.0(0.40) = +16.00\ \mathrm{px}$, while Model **M2** predicts $20.0(0.40 / 1.00) + 125.0(0.40^3) = 8.00 + 8.00 = +16.00\ \mathrm{px}$—completely indistinguishable!

## Derivation: calibration sensitivity Jacobian, rank lift, and orthogonal probe SNR

Stack $m$ calibration target observations $\mathbf{y} = (\Delta u^{(1)}, \dots, \Delta u^{(m)})^T$ as a linear map of the three unknown calibration parameters $\boldsymbol{\theta} = (\delta f,\ \delta Z,\ k_1)^T$ via the $m \times 3$ **sensitivity Jacobian matrix** $\mathbf{J}$ with entries $J_{ij} = \partial (\Delta u^{(i)}) / \partial \theta_j$:

$$
\mathbf{y} = \mathbf{J}\,\boldsymbol{\theta}, \qquad J_{i,\cdot} = \begin{bmatrix} \dfrac{X^{(i)}}{Z^{(i)}} & -\dfrac{f_0\, X^{(i)}}{(Z^{(i)})^2} & f_0 \left(\dfrac{X^{(i)}}{Z^{(i)}}\right)^3 \end{bmatrix}.
$$

Parameter vector $\boldsymbol{\theta}$ is **structurally identifiable** if and only if $\operatorname{rank}(\mathbf{J}) = 3$. If an operator captures $m = 50$ images of the *exact same* planar calibration ring at $(X_0 = 0.40,\ Z_0 = 1.00)$ without shifting radius or depth, every row of $\mathbf{J}$ is identical:

$$
\mathbf{J}_{\mathrm{single}} = \begin{bmatrix} 0.40 & -400.0 & 64.0 \\ 0.40 & -400.0 & 64.0 \\ \vdots & \vdots & \vdots \end{bmatrix} \implies \operatorname{rank}\!\left(\mathbf{J}_{\mathrm{single}}\right) = 1 < 3.
$$

Taking fifty repeat frames reduces random corner noise by $\sqrt{50}$, yet leaves a **two-dimensional unobservable null space** ($\dim \ker \mathbf{J} = 2$)! Even measuring multiple points at *different radii* on the *same* flat plane $Z = Z_0$ only lifts rank from $1$ to $2$ because column 2 ($-f_0 X / Z_0^2$) stays strictly proportional to column 1 ($X / Z_0$) across the entire plane! That exact algebraic degeneracy proves why Zhang's camera calibration method (used inside OpenCV) requires **tilted or multi-depth checkerboard poses** to separate focal length $f$ from target depth $Z$!

Design a minimal set of **orthogonal calibration probes** spanning $\mathbb{R}^3$:
- **Probe A — Inner ring radius at baseline depth $(X = 0.20\ \mathrm{m},\ Z = 1.00\ \mathrm{m},\ r = 0.20)$:** Row $J_A = \begin{bmatrix} 0.20 & -200.0 & 8.0 \end{bmatrix}$. Because cubic distortion $r^3$ drops eightfold ($0.064 \to 0.008$) while linear terms only halve, Probe A cleanly isolates $k_1$!
- **Probe B — Elevated Z-stage lift at constant normalized radius $(X = 0.80\ \mathrm{m},\ Z = 2.00\ \mathrm{m},\ r = 0.40)$:** Row $J_B = \begin{bmatrix} 0.40 & -200.0 & 64.0 \end{bmatrix}$. Holding $r = 0.40$ fixed keeps both $\delta f \cdot r$ and $f_0 k_1 r^3$ strictly invariant while halving the standoff-bias term $-f_0 r \delta Z / Z$, isolating $\delta Z$ directly!
- **Probe C — Close-range Z-stage drop at constant normalized radius $(X = 0.20\ \mathrm{m},\ Z = 0.50\ \mathrm{m},\ r = 0.40)$:** Row $J_C = \begin{bmatrix} 0.40 & -800.0 & 64.0 \end{bmatrix}$, doubling the standoff-bias signal for even sharper separation.

Verify full rank by evaluating the $3 \times 3$ determinant built from Baseline, Probe A, and Probe B:

$$
\det \begin{bmatrix} 0.40 & -400.0 & 64.0 \\ 0.20 & -200.0 & 8.0 \\ 0.40 & -200.0 & 64.0 \end{bmatrix} = \det \begin{bmatrix} 0.00 & -200.0 & 0.0 \\ 0.20 & -200.0 & 8.0 \\ 0.40 & -200.0 & 64.0 \end{bmatrix} = +200.0\left[(0.20)(64.0) - (0.40)(8.0)\right] = +1920.0 \neq 0,
$$

confirming $\operatorname{rank}(\mathbf{J}) = 3$ cleanly! Beyond structural rank, **practical identifiability** against corner-detection noise $\sigma_{\mathrm{meas}}$ requires strong **discrimination signal-to-noise ratio**:

$$
\mathrm{SNR}_{\mathrm{disc}} = \frac{\left|\Delta u_{\mathrm{M2}} - \Delta u_{\mathrm{M1}}\right|}{\sigma_{\mathrm{meas}}} \ge 3.0\text{ to }5.0.
$$

## Fully worked example

Evaluate Models **M1** ($\Delta u_1 = 40.0 X / Z$) and **M2** ($\Delta u_2 = 20.0 X / Z^2 + 125.0 (X / Z)^3$) against a synthetic sub-pixel corner noise floor $\sigma_{\mathrm{meas}} = 0.40\ \mathrm{px}$:

1. **Degenerate planar baseline $(X = 0.40\ \mathrm{m},\ Z = 1.00\ \mathrm{m})$:**
   $\Delta u_1 = 16.00\ \mathrm{px}$ and $\Delta u_2 = 8.00 + 8.00 = 16.00\ \mathrm{px}$; separation is $0.00\ \mathrm{px}$ ($\mathrm{SNR}_{\mathrm{disc}} = 0.00\sigma$).

2. **Orthogonal Probe A — Inner radius $(X = 0.20\ \mathrm{m},\ Z = 1.00\ \mathrm{m},\ r = 0.20)$:**
   - **M1:** $\Delta u_1 = 40.0(0.20) = 8.00\ \mathrm{px}$.
   - **M2:** $\Delta u_2 = 20.0(0.20) + 125.0(0.008) = 4.00 + 1.00 = 5.00\ \mathrm{px}$.
   - Separation is $3.00\ \mathrm{px}$, yielding $\mathrm{SNR}_{\mathrm{disc,A}} = 3.00 / 0.40 = 7.50\sigma \gg 3$—decisively separating cubic distortion $k_1$ from pure linear scale!

3. **Orthogonal Probe B — Elevated Z-stage lift $(X = 0.80\ \mathrm{m},\ Z = 2.00\ \mathrm{m},\ r = 0.40)$:**
   - **M1:** $\Delta u_1 = 40.0(0.40) = 16.00\ \mathrm{px}$.
   - **M2:** $\Delta u_2 = 20.0(0.80 / 4.00) + 125.0(0.064) = 4.00 + 8.00 = 12.00\ \mathrm{px}$.
   - Separation is $4.00\ \mathrm{px}$, yielding $\mathrm{SNR}_{\mathrm{disc,B}} = 4.00 / 0.40 = 10.00\sigma$—breaking the planar focal-versus-standoff degeneracy cleanly!

4. **Orthogonal Probe C — Close-range target $(X = 0.20\ \mathrm{m},\ Z = 0.50\ \mathrm{m},\ r = 0.40)$:**
   - **M1:** $\Delta u_1 = 16.00\ \mathrm{px}$; **M2:** $\Delta u_2 = 20.0(0.20 / 0.25) + 8.00 = 16.00 + 8.00 = 24.00\ \mathrm{px}$.
   - Separation is $8.00\ \mathrm{px}$, yielding $\mathrm{SNR}_{\mathrm{disc,C}} = 8.00 / 0.40 = 20.00\sigma$!

5. **Conservative error envelope under unresolved ambiguity:**
   Suppose an engineer must predict worst-case radial pixel error at an outer tall-tube corner $(X = 0.50\ \mathrm{m},\ Z = 0.80\ \mathrm{m},\ r = 0.625)$ *before* running Probes A–C. Model **M1** forecasts $\Delta u_1 = 40.0(0.625) = 25.00\ \mathrm{px}$, whereas Model **M2** forecasts
   $$
   \Delta u_2 = 20.0\left(\frac{0.50}{0.64}\right) + 125.0(0.625^3) = 15.625 + 30.518 = 46.14\ \mathrm{px}!
   $$
   Reporting the conservative worst-case envelope across competing models ($46.14 + 2(0.40) = 46.94\ \mathrm{px}$) protects collision clearance honestly until orthogonal probes settle parameter identity!

## Occlusion failure modes and non-operational scope audit

Even a fully identifiable, rank-$3$ calibrated camera fails rapidly during live robotic operation under **partial occlusion**: (1) when a moving arm blocks half of a textured rack, dropping inlier ratio $w$ from $0.50$ to $0.20$, required $99\%$ P4P RANSAC trials jump $40\times$ from $72$ to $2876$, starving fixed-budget real-time loops (as seen in Virtual Lab row `B5`); (2) when occlusion eliminates depth-separated keypoints leaving only a small coplanar patch, PnP suffers mirrored tilt **pose-flip ambiguity**; and (3) separating **M1** from **M2** still leaves unmodeled confounders—such as tangential decentering $(p_1, p_2)$, $k_2 r^5$ distortion, rolling-shutter skew, and thermal lens-mount drift—unverified!

**Mandatory Non-Operational Scope Audit:** This course package is a personal hobby and learning open-source STEM project developed with substantial AI assistance (`maturity: partial`, `unreviewed`, `formative-only`). All camera, stereo, SLAM, planning, and calibration records are strictly `synthetic-original` teaching models. Completing these derivations, virtual labs, or capstone audits provides **zero** physical robot ISO-10218 or ISO/TS 15066 safety certification, **zero** live actuator or workcell deployment authorization, **zero** clinical laboratory automation or diagnostic validation, **zero** university academic credit, and **zero** HR credentialing.
