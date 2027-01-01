# Allometric Scaling, Sensitivity & Parameter Identifiability Analysis

## Learning aims

Before a synthetic compound ever enters a new biological scale—or before a multi-parameter PK/PD ODE is extrapolated beyond its calibration dataset—quantitative systems pharmacologists must confront two orthogonal questions: (1) how reliably do pharmacokinetic parameters scale across species body weights $W$, and (2) which parameters are actually **identifiable** and **influential** given the available observations? Fitting a complex model without checking Jacobian sensitivity and Fisher information routinely yields deceptively tight curve fits built on wildly non-unique parameters that collapse upon extrapolation.

This module develops empirical interspecies **allometric scaling** ($Y = a W^b$ across $V_d \propto W^{1.0}$, $CL \propto W^{0.75}$, and $t_{1/2} \propto W^{0.25}$) alongside its mechanistic breakdown modes, derives **normalized local sensitivity elasticities** (proving exact complementarity $S_{CL_{\mathrm{int}}} = 1 - E_H$ and $S_{Q_H} = E_H$ in the well-stirred liver), formulates the **Fisher Information Matrix** $F = J^\top \Sigma^{-1} J$ and its determinant criterion $\det(F) > 0$, proves rank-1 **structural non-identifiability** of oral-only $(F, CL)$, and separates structural from practical non-identifiability via orthogonal experimental design.

All species weights, clearance exponents, Fisher matrices, and synthetic compounds (`Compound X-14`, `Probe L-08`, `Analogue K-22`) are `synthetic-original` computational teaching models authored for an AI-assisted personal hobby and learning open-source STEM project. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical and non-regulatory: it contains zero first-in-human (FIH) clinical starting-dose calculations, zero regulatory MABEL/NOAEL toxicology filings, zero medical advice, and zero academic credentialing claims.

## Interspecies allometry: geometric scaling versus mechanistic divergence

Empirical power-law **allometry** relates a physiological or pharmacokinetic quantity $Y$ to body mass $W$ across reference species through two constants $(a, b)$:

$$
Y = a\,W^b \iff \ln Y = \ln a + b \ln W.
$$

Classical mammalian scaling principles yield canonical theoretical exponents:

- **Distribution volume ($b \approx 1.00$):** Because blood volume and organ masses scale roughly linearly with total body mass, $V_d \propto W^{1.00}$ whenever unbound plasma and tissue fractions ($f_u / f_{u,t}$) remain conserved across species.
- **Clearance ($b \approx 0.75$):** Basal metabolic rate, cardiac output, hepatic blood flow, and glomerular filtration scale near Kleiber's three-quarter power law, $CL \propto W^{0.75}$.
- **Elimination half-life ($b \approx 0.25$):** Combining $t_{1/2} = (\ln 2) V_d / CL$ immediately predicts:
  $$
  t_{1/2} \propto \frac{W^{1.00}}{W^{0.75}} = W^{0.25},
  $$
  explaining why larger species exhibit systematically slower fractional washout and longer half-lives!

When does simple power-law allometry break down catastrophically? Whenever **species-divergent molecular mechanisms** override geometric body-size scaling—specifically: (1) divergent CYP, UGT, or aldehyde-oxidase enzyme orthologs with different substrate affinities across species; (2) major species differences in plasma protein binding $f_u$ (partially mitigated by scaling **unbound** clearance $CL_u = CL / f_u$); and (3) active hepatobiliary or renal transporter expression differences. Empirical "rule-of-exponents" adjustments (multiplying by maximum lifespan potential or brain weight when fitted $b > 0.71$) are heuristic teaching benchmarks rather than mechanistic physical laws.

## Derivation: local sensitivity elasticity, Fisher information & structural identifiability

### 1. Normalized local sensitivity (elasticity)

To compare the influence of parameters carrying completely different physical units (such as $Q_H$ in $\mathrm{L/h}$, $CL_{\mathrm{int}}$ in $\mathrm{L/h}$, and dimensionless $f_u$), compute the dimensionless **normalized local sensitivity (logarithmic elasticity)** of output $y(\theta)$ with respect to parameter $\theta_j$:

$$
S_j \equiv \frac{\theta_j}{y}\frac{\partial y}{\partial \theta_j} = \frac{\partial \ln y}{\partial \ln \theta_j}.
$$

Apply this definition directly to the well-stirred hepatic clearance model $CL_H = Q_H f_u CL_{\mathrm{int}} / (Q_H + f_u CL_{\mathrm{int}})$ (Module 7). Taking logarithms gives $\ln CL_H = \ln Q_H + \ln f_u + \ln CL_{\mathrm{int}} - \ln(Q_H + f_u CL_{\mathrm{int}})$. Differentiating with respect to $\ln CL_{\mathrm{int}}$ and $\ln Q_H$ yields an exact, remarkably clean complementarity law:

$$
S_{CL_{\mathrm{int}}} = \frac{CL_{\mathrm{int}}}{CL_H}\frac{\partial CL_H}{\partial CL_{\mathrm{int}}} = 1 - \frac{f_u CL_{\mathrm{int}}}{Q_H + f_u CL_{\mathrm{int}}} = 1 - E_H,
$$

$$
S_{Q_H} = \frac{Q_H}{CL_H}\frac{\partial CL_H}{\partial Q_H} = 1 - \frac{Q_H}{Q_H + f_u CL_{\mathrm{int}}} = E_H.
$$

Observe that $S_{CL_{\mathrm{int}}} + S_{Q_H} = 1$ identically across all regimes! At low extraction ($E_H = 0.25$), intrinsic clearance dominates ($S_{CL_{\mathrm{int}}} = 0.75$) while flow sensitivity is weak ($S_{Q_H} = 0.25$); at high extraction ($E_H = 0.85$), blood flow dominates ($S_{Q_H} = 0.85$) while metabolic sensitivity falls to $0.15$.

### 2. Sensitivity Jacobian and Fisher Information Matrix

Consider a vector of $N$ observations $y = [y(t_1), \dots, y(t_N)]^\top$ predicted by a parameter vector $\theta = [\theta_1, \dots, \theta_p]^\top$ under independent Gaussian measurement noise of variance $\sigma_i^2$. Stacking the partial derivatives $J_{ij} = \partial y(t_i) / \partial \theta_j$ forms the $N \times p$ **sensitivity Jacobian** $J$. The $p \times p$ **Fisher Information Matrix (FIM)** is:

$$
F = J^\top \Sigma^{-1} J, \qquad \Sigma = \mathrm{diag}(\sigma_1^2, \dots, \sigma_N^2).
$$

By the Cramér–Rao inequality, $F^{-1}$ lower-bounds the covariance matrix of any unbiased estimator of $\theta$:

- **Structural non-identifiability ($\mathrm{rank}(J) < p \implies \det(F) = 0$):** Two or more columns of $J$ are linearly dependent at **every** time point, even with infinite noise-free continuous sampling! No statistical optimizer can separate the individual parameters without changing the experimental design (adding an orthogonal measurement or input route).
- **Practical non-identifiability ($\det(F) > 0$ mathematically, yet $\det(F) \approx 0$ or condition number $\kappa(F) \gg 1$):** The model is structurally identifiable in principle, but sparse sampling (e.g., collecting all plasma samples late and missing the early $\alpha$-phase) or large assay noise $\sigma_i$ makes parameter confidence intervals absurdly wide. **D-optimal design** resolves practical ill-conditioning by choosing sampling times $\{t_i\}$ that maximize $\det(F)$.

### 3. Proof of oral-only $(F, CL)$ structural non-identifiability

In an oral-only linear Bateman experiment (Module 3), every plasma concentration depends on $(F, CL, V_d)$ strictly through the ratios $V_d / F$ and $CL / F$:

$$
C(t) = \frac{D_{\mathrm{PO}}}{V_d / F} \frac{k_a}{k_a - (CL/F)/(V_d/F)} \left(e^{-k_e t} - e^{-k_a t}\right).
$$

Scaling $(F, CL, V_d) \mapsto (c F, c CL, c V_d)$ for any positive constant $c > 0$ leaves $C(t)$ identically invariant for all $t \ge 0$! Consequently, the sensitivity columns satisfy $F\,\partial C/\partial F + CL\,\partial C/\partial CL + V_d\,\partial C/\partial V_d \equiv 0$, proving $\mathrm{rank}(J) < p$ and $\det(F) = 0$. Only $CL/F$ and $V_d/F$ are structurally identifiable from oral plasma alone; separating $F$ from $CL$ demands an orthogonal IV bolus arm (where $F \equiv 1$ breaks the scaling symmetry).

## Fully worked example

Evaluate five synthetic allometry, sensitivity, and identifiability benchmarks across `Compound X-14`, `Probe L-08`, and `Analogue K-22`:

1. **Power-law allometric clearance scaling for `Compound X-14` ($CL(W) = 0.400\,W^{0.75}\ \mathrm{L/h}$ at $W = 16.0\ \mathrm{kg}$ and $W = 81.0\ \mathrm{kg}$):**
   Using exact fourth roots ($16^{1/4} = 2$, $81^{1/4} = 3$):
   $$
   CL(16.0\ \mathrm{kg}) = (0.400)(16.0^{0.75}) = (0.400)(8.00) = 3.200\ \mathrm{L/h},
   $$
   $$
   CL(81.0\ \mathrm{kg}) = (0.400)(81.0^{0.75}) = (0.400)(27.0) = 10.80\ \mathrm{L/h}.
   $$

2. **Allometric half-life scaling for `Probe L-08` ($t_{1/2}(W) = 2.00\,W^{0.25}\ \mathrm{h}$ from $1.00\ \mathrm{kg}$ to $81.0\ \mathrm{kg}$):**
   $$
   t_{1/2}(81.0\ \mathrm{kg}) = (2.00\ \mathrm{h})(81.0^{0.25}) = (2.00)(3.00) = 6.000\ \mathrm{h}.
   $$

3. **Well-stirred clearance elasticity to $CL_{\mathrm{int}}$ for `Compound X-14` at $E_H = 0.250$:**
   $$
   S_{CL_{\mathrm{int}}} = 1 - E_H = 1 - 0.250 = 0.7500, \qquad S_{Q_H} = E_H = 0.2500.
   $$

4. **Fisher Information determinant check for a two-parameter synthetic PK fit ($F = \begin{bmatrix} 10.0 & 6.0 \\ 6.0 & 5.0 \end{bmatrix}$):**
   $$
   \det(F) = (10.0)(5.0) - (6.0)(6.0) = 50.0 - 36.0 = 14.00 > 0,
   $$
   confirming local structural and practical identifiability (though moderate off-diagonal correlation $r = 6/\sqrt{50} = 0.849$ signals mild parameter collinearity).

5. **Oral-only structural identifiability audit for `Analogue K-22` ($D_{\mathrm{PO}} = 200.0\ \mathrm{mg}$, $\mathrm{AUC}_{0\to\infty} = 25.0\ \mathrm{mg\cdot h/L}$):**
   The uniquely identifiable apparent quotient is:
   $$
   \frac{CL}{F} = \frac{200.0\ \mathrm{mg}}{25.0\ \mathrm{mg\cdot h/L}} = 8.000\ \mathrm{L/h},
   $$
   whereas individual $F$ and $CL$ remain rank-1 degenerate until an IV reference is obtained.

## Regimes and model breakdown

Sensitivity and identifiability analyses have well-defined operational limits:

- **Local versus global sensitivity:** Local partial derivatives $S_j$ hold strictly for infinitesimal perturbations around one nominal parameter vector $\theta_0$. Across wide multi-fold variations (such as saturating Michaelis–Menten regimes or switching $E_H$ from $0.2$ to $0.9$), **global variance-based sensitivity** (Sobol first-order and total-effect indices) is required to capture nonlinear interactions.
- **Unobserved internal compartments:** Adding intermediate receptor-trafficking or metabolite compartments without measuring those species creates structural non-identifiability manifolds that parameter bounds alone cannot hide.
- **Empirical allometry is strictly non-clinical here:** Body-weight power laws in this module illustrate scaling algebra on synthetic reference weights only; human first-in-human (FIH) translational projection demands mechanistic IVIVE, PBPK, and validated non-clinical safety pharmacology outside this teaching package.

All compounds, scaling exponents, and Fisher matrices in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero human clinical dosing, translational FIH regulatory filing, medical advice, or credentialing claims.
