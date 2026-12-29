# Case Analysis: Unconverged Meshes, Locking Artifacts & Non-PE / Non-Safety-Certification Scope Boundaries

## Learning aims

During a design review of a thin-walled aluminum cooling-channel support bracket ($\nu = 0.30$), a junior analyst presents a single-mesh linear Q4 FEA simulation predicting a reassuring peak bending deflection of **$w_{\mathrm{obs}} = 0.3792\ \mathrm{mm}$**—apparently **$62.1\%$ stiffer** than the textbook Euler–Bernoulli reference deflection $w_0 = 1.000\ \mathrm{mm}$! Should the design team celebrate a generous stiffness margin and ship the part, or halt release immediately? Inspecting only that single scalar output ($w_{\mathrm{obs}} = 0.3792\ \mathrm{mm}$) creates an acute **structural identifiability trap**: **two physically opposite explanations reproduce $w_{\mathrm{obs}} = 0.3792\ \mathrm{mm}$ identically!** Under **Model M1 (Genuine Physical Boundary Stiffening on a Converged Mesh)**, unmodeled bolted flange clamping genuinely raises real structural bending stiffness by $2.637\times$ ($K_{\mathrm{eff}} = 2.637\,K_0$), so the part really deflects only $0.3792\ \mathrm{mm}$—yet concentrates severe root bending stress inside the clamped flange bolts! Under **Model M2 (Full-Integration Linear Q4 Parasitic Shear Locking at $r_{\mathrm{AR}} = 2.00$)**, true physical stiffness is strictly nominal ($K = K_0$, true continuum deflection $w_{\mathrm{exact}} = 1.000\ \mathrm{mm}$), and the reassuring $0.3792\ \mathrm{mm}$ reading is a catastrophic **numerical locking illusion** that under-predicts real deflection by $-62.1\%$ and masks dangerous bending stresses!

This culminating case formalizes **single-mesh Jacobian rank deficiency**, computes exact **discrimination Signal-to-Noise Ratios ($\mathrm{SNR}_{\mathrm{disc}}$)** for orthogonal **$p$-refinement (Q4 $\to$ Q8)** and **$h$-refinement ($r_{\mathrm{AR}}: 2.00 \to 1.00$)** verification probes, enforces **conservative worst-case bounding** prior to diagnostic resolution, and executes an explicit **non-PE / non-ASME / non-FAA-EASA safety-certification scope audit**.

## Structural degeneracy of single-mesh FEA outputs ($w_{\mathrm{obs}}$)

Compare the observable verification signatures of both competing hypotheses calibrated identically to the observed single-mesh reading $w_{\mathrm{obs}} = 0.3792\ \mathrm{mm}$ on an elongated linear Q4 mesh ($r_{\mathrm{AR}} = a/b = 2.00$, $\nu = 0.30$):

| Verification Observable | Nominal Continuum ($K_0$) | **Model M1** (Real stiffening $2.637\,K_0$, converged mesh) | **Model M2** (Q4 shear locking at $r_{\mathrm{AR}}=2.00$, nominal $K_0$) | Separates M1 vs. M2? |
|---|---:|---:|---:|---|
| Baseline Q4 deflection $w_{\mathrm{obs}}$ ($\mathrm{mm}$) | $1.000$ | **$0.3792$** | **$0.3792$** | **No** ($\Delta = 0$, degenerate!) |
| Physical stiffness multiplier $K_{\mathrm{eff}} / K_0$ | $1.000$ | $2.637$ | $1.000$ | Latent physical unknown |
| Element shear-locking recovery $R_{\mathrm{FE}}$ | $100.0\%$ | $100.0\%$ | $37.92\%$ | Latent numerical artifact |
| **Probe 1:** $p$-refinement Q4 $\to$ Q8 $w_{\mathrm{Q8}}$ ($\mathrm{mm}$) | $1.000$ | **$0.3792$** | **$1.0000$** | **Yes** ($\Delta = 0.6208\ \mathrm{mm}$!) |
| **Probe 2:** $h$-refinement ($r_{\mathrm{AR}}: 2 \to 1$) $w_{h/2}$ ($\mathrm{mm}$) | $1.000$ | **$0.3792$** | **$0.6741$** | **Yes** ($\Delta = 0.2949\ \mathrm{mm}$!) |
| Dominant engineering failure hazard | Reference | High clamped-bolt root moment | **Non-conservative $-62\%$ deflection & stress error!** | Opposite remedies! |

Notice why acting without verification probes is reckless under EITHER hypothesis! Assuming M1 when M2 is true releases a dangerously under-designed bracket whose actual deflection is **$2.64\times$ larger** than simulated; conversely, assuming M2 when M1 is true ignores real bolted-flange prying loads and root bending stress concentrations!

## Derivation: sensitivity Jacobian rank deficiency and orthogonal $p$/$h$-refinement SNR

Represent the unknown combined state by $\boldsymbol{\theta} = (\beta_K, \alpha_{\mathrm{lock}})^T$ ($p = 2$ unknowns), where $\beta_K = K_{\mathrm{eff}} / K_0 \ge 1$ is the physical boundary stiffening factor and $\alpha_{\mathrm{lock}} \in \{0, 1\}$ (or continuous locking-penalty parameter $\lambda_{\mathrm{lock}} \ge 0$) scales Q4 parasitic shear energy in the Bathe–Hughes bending law (Module 4):

$$
w_{\mathrm{Q4}}\!\left(r_{\mathrm{AR}};\, \beta_K, \lambda_{\mathrm{lock}}\right) = \frac{w_0}{\beta_K}\,\frac{1 - \nu^2}{1 + \lambda_{\mathrm{lock}}\,\dfrac{1 - \nu}{2}\,r_{\mathrm{AR}}^2} \quad \text{(with } \lambda_{\mathrm{lock}} = 1 \text{ for full-integration Q4, } 0 \text{ for Q8)}.
$$

### 1. Proof of rank deficiency from a single-mesh deflection output ($m = 1$)

Observing only one scalar deflection $y_1 = w_{\mathrm{Q4}}(r_{\mathrm{AR},0})$ on a single fixed mesh produces a $1 \times 2$ sensitivity Jacobian matrix:

$$
\mathbf{J}_1 = \begin{bmatrix} \dfrac{\partial w_{\mathrm{Q4}}}{\partial \beta_K} & \dfrac{\partial w_{\mathrm{Q4}}}{\partial \lambda_{\mathrm{lock}}} \end{bmatrix}, \qquad \operatorname{rank}(\mathbf{J}_1) = 1 < 2.
$$

Because $\operatorname{rank}(\mathbf{J}_1) = 1 < 2$, $\mathbf{J}_1$ possesses a 1D null space along constant product $\beta_K\,[1 + \lambda_{\mathrm{lock}}\frac{1-\nu}{2}r_{\mathrm{AR},0}^2] = \text{const}$: **infinitely many combinations of physical stiffness and numerical locking reproduce the exact same single-mesh output $w_{\mathrm{obs}} = 0.3792\ \mathrm{mm}$!** Tightening the CG linear solver tolerance from $10^{-6}$ to $10^{-14}$ on that single Q4 mesh changes NOTHING—iterative precision never cures spatial discretization locking!

### 2. Lifting Jacobian rank to 2 with orthogonal $p$-refinement and $h$-refinement probes

Introduce a second measurement on a **different discretization basis**:
- **Probe 1 ($p$-refinement Q4 $\to$ Q8 on the identical mesh geometry):** Because quadratic Q8 represents pure bending quadratically without parasitic shear ($\partial w_{\mathrm{Q8}}/\partial \lambda_{\mathrm{lock}} = 0$), the augmented $2 \times 2$ Jacobian becomes lower/upper triangular with strictly nonzero determinant:

$$
\mathbf{J}_2 = \begin{bmatrix} \dfrac{\partial w_{\mathrm{Q4}}}{\partial \beta_K} & \dfrac{\partial w_{\mathrm{Q4}}}{\partial \lambda_{\mathrm{lock}}} \\[8pt] \dfrac{\partial w_{\mathrm{Q8}}}{\partial \beta_K} & 0 \end{bmatrix}, \qquad \det(\mathbf{J}_2) = -\frac{\partial w_{\mathrm{Q8}}}{\partial \beta_K}\,\frac{\partial w_{\mathrm{Q4}}}{\partial \lambda_{\mathrm{lock}}} \neq 0 \implies \operatorname{rank}(\mathbf{J}_2) = 2!
$$

- **Probe 2 (Streamwise $h$-refinement halving element aspect ratio $r_{\mathrm{AR},0} \to r_{\mathrm{AR},0}/2$):** Because physical stiffening $\beta_K$ is strictly mesh-independent whereas Q4 locking depends quadratically on $r_{\mathrm{AR}}^2$, the two rows of $\mathbf{J}$ are linearly independent ($\operatorname{rank} = 2$), cleanly separating numerical mesh error from physical stiffness!

### 3. Practical identifiability via discrimination Signal-to-Noise Ratio ($\mathrm{SNR}_{\mathrm{disc}}$)

When verification comparisons carry combined modeling/measurement uncertainty $\sigma_y$ (e.g., fixture compliance, dial-gauge repeatability, or boundary tolerance), practical hypothesis separation requires exceeding the $3\sigma$ engineering decision threshold:

$$
\mathrm{SNR}_{\mathrm{disc}}(y) = \frac{\left|y_{\mathrm{M2}} - y_{\mathrm{M1}}\right|}{\sigma_y} \ge 3.0.
$$

## Fully worked example

Execute the complete stiffness-inflation, orthogonal-probe SNR, and conservative-bounding audit for the aluminum bracket ($\nu = 0.30$, nominal $w_0 = 1.000\ \mathrm{mm}$, baseline Q4 aspect ratio $r_{\mathrm{AR}} = 2.00$).

1. **Q4 bending recovery and apparent stiffness inflation factor ($K_{\mathrm{app}} / K_0$):**
   - At $r_{\mathrm{AR}} = 2.00$ and $\nu = 0.30$:

$$
R_{\mathrm{Q4}}(2.00) = \frac{1 - (0.30)^2}{1 + \dfrac{1 - 0.30}{2}\,(2.00)^2} = \frac{0.910}{1 + 1.400} = \frac{0.910}{2.400} = 0.37917 \implies w_{\mathrm{obs}} = 0.3792\ \mathrm{mm}.
$$

   - Equivalent apparent stiffness inflation factor:

$$
\frac{K_{\mathrm{app}}}{K_0} = \frac{1}{R_{\mathrm{Q4}}(2.00)} = \frac{2.400}{0.910} = 2.637\ \text{fold!}
$$

   *(Check variant: elongating the linear Q4 elements to $r_{\mathrm{AR}} = 3.00$ at $\nu = 0.30$ collapses recovery to $R_{\mathrm{Q4}}(3.00) = 0.910 / (1 + 0.35 \times 9) = 0.910 / 4.150 = 0.21928$, inflating apparent stiffness by **$K_{\mathrm{app}}/K_0 = 4.150 / 0.910 = 4.560\ \text{fold}$**!)*

2. **Orthogonal Probe 1 ($p$-refinement Q4 $\to$ Q8) discrimination SNR ($\sigma_p = 0.080\ \mathrm{mm}$):**
   - Under M1 (physical clamping, converged): $w_{\mathrm{Q8,M1}} = 0.3792\ \mathrm{mm}$.
   - Under M2 (Q4 locking on nominal stiffness): $w_{\mathrm{Q8,M2}} = 1.0000\ \mathrm{mm}$.

$$
\mathrm{SNR}_{p\text{-ref}} = \frac{|1.0000 - 0.3792|}{0.080} = \frac{0.6208}{0.080} = 7.760\sigma \gg 3.0\sigma!
$$

   Switching element order from linear Q4 to quadratic Q8 on the exact same geometry resolves M1 versus M2 decisively in one solver run!

3. **Orthogonal Probe 2 (streamwise $h$-refinement $r_{\mathrm{AR}}: 2.00 \to 1.00$) discrimination SNR ($\sigma_h = 0.050\ \mathrm{mm}$):**
   - Under M1: $w_{h/2,\mathrm{M1}} = 0.3792\ \mathrm{mm}$ (invariant under refinement).
   - Under M2: halving streamwise element length cuts $r_{\mathrm{AR}}$ to $1.00$, raising recovery to $R_{\mathrm{Q4}}(1.00) = 0.910 / (1 + 0.35) = 0.67407 \implies w_{h/2,\mathrm{M2}} = 0.6741\ \mathrm{mm}$.

$$
\mathrm{SNR}_{h\text{-ref}} = \frac{|0.6741 - 0.3792|}{0.050} = \frac{0.2949}{0.050} = 5.898\sigma > 3.0\sigma!
$$

   Running BOTH probes together also catches **mixed third faults**—for instance, if $w_{\mathrm{Q8}}$ jumps partway to $0.65\ \mathrm{mm}$ rather than $1.00\ \mathrm{mm}$, both partial physical stiffening AND Q4 shear locking were acting simultaneously!

4. **Conservative engineering bounds prior to probe completion:**
   Before $p$- and $h$-refinement settle M1 versus M2, an ethical engineer MUST protect the **worst-case envelope across BOTH hypotheses simultaneously**: design clearance and bending strength for M2's full $1.000\ \mathrm{mm}$ deflection ($2.64\times$ higher compliance!) AND verify bolted-flange clamp stresses for M1's stiffer root reaction—never cherry-picking the single optimistic number!

## Decision discipline and non-PE / non-safety-certification scope audit

Clearing $7.76\sigma$ on a $p$-refinement check eliminates linear Q4 shear locking from the numerical discretization—nothing more! It NEVER proves that the assumed boundary conditions, alloy yield curves, contact friction coefficients, cyclic fatigue knockdowns, or weld-heat-affected zones match manufactured hardware! Physical qualification requires verified code (MMS), verified solution (three-grid GCI), independent benchtop validation testing (strain gauges, digital image correlation, thermocouples), and statutory design review.

Conclude every computational mechanics, FEA, CFD, and multiphysics audit with an explicit **non-PE and non-safety-certification scope audit**: this entire course package (`computational-mechanics-fem-cfd-multiphysics`, `version: 0.2.0`) is a personal hobby and learning open-source STEM project developed with substantial AI assistance using exclusively `synthetic-original` models and datasets (`maturity: partial`, `review: unreviewed`, `mode: formative-only`). It provides **no Professional Engineer (PE) structural, mechanical, or thermal design stamp, no ASME Boiler and Pressure Vessel Code (BPVC) Section III/VIII or nuclear safety qualification, no FAA or EASA aerospace flight-hardware certification, no automotive/medical/pressure-containment regulatory clearance, no university academic credit, and no HR credentialing**.
