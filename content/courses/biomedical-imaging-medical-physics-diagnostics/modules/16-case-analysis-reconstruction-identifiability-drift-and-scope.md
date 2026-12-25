# Case Analysis: Reconstruction Identifiability, Phantom Calibration Drift & Non-Clinical Scope Audit

## Learning aims

A quantitative imaging model that matches a single phantom calibration measurement to six decimal places can still encode the completely wrong physical mechanism—and diverge dangerously as soon as phantom diameter, flip angle, or scanning depth changes! Across CT, MRI, and ultrasound phantom metrology, engineers repeatedly confront **structural parameter non-identifiability**: two physically distinct mechanisms (linear detector/water calibration drift versus nonlinear polychromatic beam hardening; MRI equilibrium signal scale $S_0$ versus relaxation time $T_1$; ultrasound interface reflectivity $R_I$ versus path attenuation slope $\alpha_0$) produce **identical** scalar outputs at a single operating point, leaving the sensitivity Jacobian rank-deficient. This culminating case analysis proves Jacobian rank-1 deficiency mathematically across all three modalities, evaluates exact discrimination signal-to-noise ratios ($\mathrm{SNR}_{\mathrm{disc}}$) between two degenerate CT water-phantom models **M1** and **M2** across thick ($24.0\ \mathrm{cm}$) and near-crossover ($14.0\ \mathrm{cm}$) chords, specifies minimal orthogonal phantom probes (multi-thickness water chords plus scatter beam-stop, variable-flip-angle or inversion-recovery MRI sweeps, and multi-depth/multi-frequency ultrasound sweeps), enforces conservative worst-case flux bounds under unresolved ambiguity, and closes the entire 14-week curriculum with an airtight non-clinical scope audit.

## Case narrative: one clean water chord, two conflicting CT physics hypotheses

During a routine synthetic desktop CT calibration check on a uniform distilled-water cylinder of diameter $L_0 = 16.0\ \mathrm{cm}$ (nominal $70\ \mathrm{keV}$ monochromatic water reference $\mu_0 = 0.1950\ \mathrm{cm}^{-1}$, ideal central line integral $\mu_0 L_0 = 3.120$), the central ray logs an apparent line integral of **$p_{\mathrm{meas}}(16.0\ \mathrm{cm}) = 2.880$**—a $-0.240$ attenuation deficit—with line-integral measurement noise floor $\sigma_p = 0.015$. Two calibration engineers propose physically different hypotheses that **both reproduce $p(16.0\ \mathrm{cm}) = 2.880$ identically**:

- **Model M1 (Linear Calibration Drift / Higher Effective Energy, Zero Hardening):** The X-ray tube voltage or detector air-reference drifted upward slightly, shifting monochromatic-equivalent water attenuation down to $\mu_1 = 2.880 / 16.0 = 0.1800\ \mathrm{cm}^{-1}$ with zero quadratic hardening ($\beta = 0$):
  $$
  p_1(L) = \mu_1\,L = 0.1800\,L.
  $$
- **Model M2 (True Monochromatic Anchor $\mu_2 = 0.1950\ \mathrm{cm}^{-1}$ + Quadratic Beam Hardening):** True narrow-beam water attenuation remains $\mu_2 = 0.1950\ \mathrm{cm}^{-1}$, but uncompensated polychromatic beam hardening bends measured line integrals downward quadratically as $p_2(L) = \mu_2 L - \beta L^2$, with hardening curvature fixed by the $16.0\ \mathrm{cm}$ reading:
  $$
  \beta = \frac{\mu_2 L_0 - p_{\mathrm{meas}}(L_0)}{L_0^2} = \frac{3.120 - 2.880}{256.0} = \frac{0.240}{256.0} = 0.0009375\ \mathrm{cm}^{-2},
  $$
  $$
  p_2(L) = 0.1950\,L - 0.0009375\,L^2.
  $$
  Check M2 at $L_0 = 16.0\ \mathrm{cm}$: $0.1950(16.0) - 0.0009375(256.0) = 3.120 - 0.240 = 2.880$—exact agreement to every digit!

Sitting right beside the CT log in the same synthetic phantom bench notebook are two companion single-point calibration entries: (a) a single MRI SPGR vial amplitude $S(35^\circ) = 31.57\ \text{a.u.}$ recorded at one flip angle ($\mathrm{TR} = 50\ \mathrm{ms}$), and (b) a single $5.0\ \mathrm{MHz}$ ultrasound echo amplitude from an acrylic plate seated at one depth $d = 5.0\ \mathrm{cm}$. Which defect actually happened—linear CT drift or polychromatic hardening? Changed MRI proton density $S_0$ or drifted $T_1$? Altered ultrasound reflector impedance $R_I$ or shifted agar attenuation $\alpha_0$?

## Derivation: Jacobian rank deficiency, Fisher singularity & minimal orthogonal probes

Formalize **local structural identifiability** using the $m \times p$ sensitivity Jacobian $\mathbf{J}$ linking unknown physical parameter vector $\boldsymbol{\theta} \in \mathbb{R}^p$ to observation vector $\mathbf{y} \in \mathbb{R}^m$. Whenever a bench collects only a single scalar measurement ($m = 1$) while attempting to estimate $p = 2$ coupled parameters—CT $(\mu, \beta)$ from $p(L_0) = \mu L_0 - \beta L_0^2$, MRI $(S_0, T_1)$ from $S(\alpha_0)$, or ultrasound $(R_I, \alpha_0)$ from $\mathrm{Echo}(d_0, f_0)$—the Jacobian is a single $1 \times 2$ row:

$$
\mathbf{J} = \begin{bmatrix} \dfrac{\partial y}{\partial \theta_1} & \dfrac{\partial y}{\partial \theta_2} \end{bmatrix}, \qquad \mathrm{rank}(\mathbf{J}) \le \min(m, p) = 1 < 2.
$$

For CT specifically at single chord $L_0$:

$$
\mathbf{J}_{\mathrm{CT}}(L_0) = \begin{bmatrix} L_0 & -L_0^2 \end{bmatrix}, \qquad \mathbf{F} = \frac{1}{\sigma_p^2}\mathbf{J}^\top\mathbf{J} = \frac{1}{\sigma_p^2}\begin{bmatrix} L_0^2 & -L_0^3 \\ -L_0^3 & L_0^4 \end{bmatrix}, \qquad \det(\mathbf{F}) = 0.
$$

Because the Fisher information matrix $\mathbf{F}$ has zero determinant, an infinite continuous ridge of $(\mu, \beta)$ pairs fits $p(L_0) = 2.880$ identically! Notice a crucial statistical truth: repeating **$100$ identical scans** at the exact same diameter $L_0 = 16.0\ \mathrm{cm}$ shrinks random noise around $2.880$ by $10\times$ yet appends $100$ strictly proportional rows to $\mathbf{J}$—keeping $\mathrm{rank}(\mathbf{J}) = 1$ and $\det(\mathbf{F}) = 0$ forever!

How do we restore full rank ($\mathrm{rank}(\mathbf{J}) = 2$)? Acquire at least one **orthogonal probe** at a second operating point $L_1 \ne L_0$ (whose $2 \times 2$ Jacobian determinant $\det\begin{bmatrix} L_0 & -L_0^2 \\ L_1 & -L_1^2 \end{bmatrix} = L_0 L_1 (L_0 - L_1) \ne 0$), and measure its **pairwise model-discrimination SNR**:

$$
\mathrm{SNR}_{\mathrm{disc}}(L_1) = \frac{\left|p_1(L_1) - p_2(L_1)\right|}{\sigma_p} = \frac{\beta\,L_1\,|L_1 - L_0|}{\sigma_p}.
$$

Inspect the three **minimal orthogonal phantom probes** that break degeneracy across our modalities:
1. **Breaking CT $(\mu, \beta)$ degeneracy:** Scan stepped water-phantom chord thicknesses (e.g., $L = 8, 16, 24\ \mathrm{cm}$) to raise $\mathrm{rank}(\mathbf{J}) = 2$ AND add a narrow-collimation or lead beam-stop check to separate true beam hardening from Compton scatter!
2. **Breaking MRI SPGR $(S_0, T_1)$ degeneracy:** Acquire a multi-flip-angle VFA sweep bracketing the Ernst angle $\alpha_E$ (such as $10^\circ, 20^\circ, 35^\circ, 60^\circ$, as in Module 13) or an inversion-recovery multi-$\mathrm{TI}$ sweep so $\partial S/\partial S_0$ and $\partial S/\partial T_1$ become linearly independent.
3. **Breaking Ultrasound $(R_I, \alpha_0)$ degeneracy:** Record echoes from identical acrylic reflectors seated at multiple depths $d_1, d_2, d_3$ (or sweep multiple probe frequencies $f_1, f_2, f_3$ at fixed depth $d$, as in Module 13 `labs/ultrasound-impedance-attenuation-synthetic.csv`) so depth/frequency slope isolates $\alpha_0$ independently of boundary reflection $R_I$.

## Fully worked example

Quantify M1-versus-M2 CT discrimination across three probe chords ($L = 24.0$, $22.0$, and $14.0\ \mathrm{cm}$) against measurement noise $\sigma_p = 0.015$, and derive the conservative pre-probe flux bound:

1. **Thick-chord probe ($L = 24.0\ \mathrm{cm}$):**
   - Model M1 (linear drift): $p_1(24.0) = 0.1800(24.0) = 4.3200$.
   - Model M2 (quadratic beam hardening):
     $$
     p_2(24.0) = 0.1950(24.0) - 0.0009375(24.0)^2 = 4.6800 - 0.5400 = 4.1400.
     $$
   - Separation and discrimination SNR: $|4.3200 - 4.1400| = 0.1800$, yielding:
     $$
     \mathrm{SNR}_{\mathrm{disc}}(24.0\ \mathrm{cm}) = \frac{0.1800}{0.015} = 12.00\,\sigma,
     $$
     decisively resolving M1 versus M2 in a single scan! (At intermediate thick chord $L = 22.0\ \mathrm{cm}$, $p_1 = 3.9600$ vs. $p_2 = 4.2900 - 0.45375 = 3.83625$, separating by $0.12375$ or $8.25\,\sigma$.)

2. **Near-crossover probe ($L = 14.0\ \mathrm{cm}$):**
   - Model M1: $p_1(14.0) = 0.1800(14.0) = 2.5200$.
   - Model M2:
     $$
     p_2(14.0) = 0.1950(14.0) - 0.0009375(14.0)^2 = 2.7300 - 0.18375 = 2.54625.
     $$
   - Separation and SNR: $|2.5200 - 2.54625| = 0.02625$, giving $\mathrm{SNR}_{\mathrm{disc}}(14.0\ \mathrm{cm}) = 0.02625 / 0.015 = 1.75\,\sigma$—buried inside $2\,\sigma$ measurement noise! Notice also the physical **sign reversal** across $L_0 = 16.0\ \mathrm{cm}$: M2 sits *above* M1 for $L < 16.0\ \mathrm{cm}$ (steeper initial slope $\mu_2 > \mu_1$) and bends *below* M1 for $L > 16.0\ \mathrm{cm}$ (quadratic hardening overtakes).

3. **Conservative phantom flux budget prior to probe resolution ($L = 24.0\ \mathrm{cm}$):**
   At $L = 24.0\ \mathrm{cm}$, M1 predicts transmission $e^{-4.3200} = 1.330\%$ whereas M2 predicts higher transmission $e^{-4.1400} = 1.592\%$. Holding fixed target Rose SNR requires incident fluence inversely proportional to transmission, so M1 requires $e^{4.3200 - 4.1400} = e^{0.1800} = 1.197\times$ ($+19.7\%$) more incident photon flux than M2. Until the multi-thickness probe breaks the degeneracy, conservative bench planning **must carry M1's higher $1.197\times$ flux bound** while reporting the $19.7\%$ model-ambiguity band explicitly!

## Epistemic limits and strict non-clinical scope audit

Even a $12.0\,\sigma$ triumph of M2 over M1 at $L = 24.0\ \mathrm{cm}$ establishes only **pairwise discrimination inside that two-model hypothesis set**—never absolute proof that beam hardening is the sole physical effect! Why? Because unrejected wide-angle **Compton phantom scatter** (Module 3) ALSO bends thick-chord measured line integrals downward below linearity, mimicking quadratic beam hardening almost identically! Disentangling beam hardening from scatter requires a third orthogonal dimension—such as narrow slit collimation, a small lead beam-stop array, or dual-energy spectral binning.

Finally, close this entire 14-week curriculum with a transparent, unambiguous **non-clinical scope audit**. Every reading, equation, virtual-lab CSV, capstone configuration, and identifiability case in `biomedical-imaging-medical-physics-diagnostics` belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. The package is strictly `synthetic-original`, unreviewed, formative-only, **non-clinical**, and **non-diagnostic**. Nothing in this course—nor passing any practice quiz, virtual-lab table, or capstone screening check—provides human imaging procedures, clinical radiological diagnosis, patient radiological exposure or ALARA dosimetry approval, MRI Zone IV clinical magnet safety licensure, FDA 510(k) or CE-MDR medical-device regulatory clearance, university academic credit, or HR credentialing.
