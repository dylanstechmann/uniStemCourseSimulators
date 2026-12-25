# Multi-Objective Pareto Binder & Enzyme Selection & Uncertainty Budgets

## Learning aims

Real protein engineering campaigns almost never optimize a single scalar number in isolation: tightening binding affinity ($K_D$) often sacrifices thermal stability ($T_m$) or colloidal solubility ($f_{\mathrm{sol}}$), while boosting catalytic turnover ($k_{\mathrm{cat}}$) can narrow kinetic shelf life. Furthermore, every biophysical measurement—thermal melting midpoint, SPR association and dissociation rates, or virtual-screening enrichment—carries finite statistical repeatability (Type A) and systematic calibration (Type B) uncertainty. Comparing raw point estimates via an arbitrary weighted average routinely promotes brittle, constraint-violating variants whose apparent lead lies inside measurement noise! In this module we formalize **Pareto dominance** and non-dominated frontiers, expose why linear scalarization masks non-convex trade-offs and catastrophic single-trait failures, derive first-order Taylor **Root-Sum-of-Squares (RSS) uncertainty propagation** for $K_D$ and $\Delta G^\circ_{\mathrm{bind}}$, compute fractional variance shares to guide measurement upgrades, and apply **guard-band decision margins**.

## Pareto dominance versus linear composite-score masking

Suppose each engineered protein candidate $x$ is evaluated across $m$ distinct biophysical objectives represented as a vector $\mathbf{f}(x) = (f_1(x), f_2(x), \dots, f_m(x))$ where, by convention, larger values are preferred (for example, $f_1 = T_m$, $f_2 = -\log_{10}(K_D / 1\ \mathrm{M})$, $f_3 = f_{\mathrm{sol}}$).

Candidate $A$ **Pareto-dominates** candidate $B$ (written $A \succ B$) if and only if $A$ is at least as good as $B$ on *every* objective and strictly better on *at least one* objective:

$$\begin{aligned}
A \succ B \iff &\forall\,j \in \{1, \dots, m\},\ f_j(A) \ge f_j(B) \\
&\text{and } \exists\,k \in \{1, \dots, m\}\ \text{such that } f_k(A) > f_k(B).
\end{aligned}$$

The set of all feasible candidates that are not dominated by any other feasible candidate forms the **Pareto-optimal frontier**! Every point on the Pareto frontier represents an irreducible engineering trade-off: you cannot improve affinity further without sacrificing stability or solubility (or finding a genuinely new mutational mechanism that shifts the entire frontier outward).

Two disciplined decision rules protect protein engineers from composite-score illusions:
1. **Constraint-first (hard feasibility gate) filtering:** Before ranking any candidates on a Pareto plot, enforce explicit minimum physical thresholds per link (e.g., $T_m \ge 335\ \mathrm{K}$, $f_{\mathrm{sol}} \ge 0.50$, inter-domain $\mathrm{PAE} \le 8.0\ \text{\AA}$). Collapsing all five traits into a single weighted linear score $S = \sum_j w_j z_j$ creates **composite-score masking**: an extraordinary $K_D = 1\ \mathrm{nM}$ binder that precipitates completely ($f_{\mathrm{sol}} = 0.15$) can still score highest overall and waste weeks of downstream follow-up!
2. **Non-convex frontier blindness of weighted linear sums:** Maximizing a linear scalarization $\sum_j w_j f_j(x)$ over positive weights $w_j > 0$ can *only* discover candidates lying on the convex hull of the feasible set! Whenever epistatic biophysical trade-offs create an inward-curving (**non-convex**) indentation on the Pareto frontier, balanced intermediate designs sitting inside that indentation can *never* win under *any* choice of linear weights—even though they are Pareto-optimal and often the most practical balanced designs!

## Derivation: First-order RSS uncertainty propagation, variance shares, and guard bands

### 1. First-order Taylor uncertainty propagation across nonlinear biophysical ratios

Let a derived biophysical quantity $y = g(x_1, x_2, \dots, x_p)$ depend on independent measured inputs $x_i$ with standard uncertainties $u(x_i)$. Expanding $g$ to first order around the measured means and summing independent variances yields the **GUM first-order Root-Sum-of-Squares (RSS)** combined standard uncertainty $u_c(y)$ and fractional variance share $V_i$:

$$\begin{aligned}
u_c^2(y) &= \sum_{i=1}^{p} \left(\frac{\partial g}{\partial x_i}\right)^2 u^2(x_i), \\
V_i &= \frac{\left(\frac{\partial g}{\partial x_i}\right)^2 u^2(x_i)}{u_c^2(y)} \times 100\%.
\end{aligned}$$

Apply this directly to two ubiquitous structural-biophysics formulas from Module 5!

**Case A — Dissociation constant $K_D = k_{\mathrm{off}} / k_{\mathrm{on}}$:**
Taking logarithms ($\ln K_D = \ln k_{\mathrm{off}} - \ln k_{\mathrm{on}}$) gives unit-magnitude relative sensitivities $\frac{\partial \ln K_D}{\partial \ln k_{\mathrm{off}}} = +1$ and $\frac{\partial \ln K_D}{\partial \ln k_{\mathrm{on}}} = -1$. Assuming independent kinetic rate errors $r_{\mathrm{off}} = u(k_{\mathrm{off}})/k_{\mathrm{off}}$ and $r_{\mathrm{on}} = u(k_{\mathrm{on}})/k_{\mathrm{on}}$:

$$\begin{aligned}
r_{K_D} &= \frac{u(K_D)}{K_D} = \sqrt{r_{\mathrm{on}}^2 + r_{\mathrm{off}}^2}, \\
V_{\mathrm{off}} &= \frac{r_{\mathrm{off}}^2}{r_{\mathrm{on}}^2 + r_{\mathrm{off}}^2} \times 100\%, \qquad V_{\mathrm{on}} = \frac{r_{\mathrm{on}}^2}{r_{\mathrm{on}}^2 + r_{\mathrm{off}}^2} \times 100\%.
\end{aligned}$$

**Case B — Standard binding free energy $\Delta G^\circ_{\mathrm{bind}} = R T \ln(K_D / C^\circ)$:**
Differentiating with respect to $K_D$ at fixed temperature ($\partial \Delta G^\circ / \partial K_D = R T / K_D$) yields a remarkably clean absolute uncertainty law:

$$\begin{aligned}
u(\Delta G^\circ_{\mathrm{bind}}) &= \left|\frac{\partial \Delta G^\circ_{\mathrm{bind}}}{\partial K_D}\right| u(K_D) = R T\,\frac{u(K_D)}{K_D} = R T\,r_{K_D}.
\end{aligned}$$

Notice that a $20\%$ relative uncertainty in $K_D$ translates to an absolute uncertainty of just $0.20 \times 2.479 = 0.496\ \mathrm{kJ/mol}$ in $\Delta G^\circ_{\mathrm{bind}}$ regardless of whether $K_D$ is $10\ \mu\mathrm{M}$ or $10\ \mathrm{pM}$!

### 2. Type A repeatability versus Type B systematic calibration floors

Every experimental uncertainty budget partitions into:
- **Type A uncertainty ($u_A = s / \sqrt{n}$):** statistical scatter evaluated across $n$ independent technical or biological replicates, which shrinks toward zero as $1/\sqrt{n}$.
- **Type B uncertainty ($u_B$):** systematic calibration limits—such as SPR analyte stock-concentration accuracy (often $5\%$–$10\%$), spectrophotometer extinction-coefficient uncertainty, thermocouple offset ($\pm 0.3\ \mathrm{K}$), or surface-activity drift—which do **not** shrink with extra replicates on the same stock!

Combining both in quadrature gives $u_c = \sqrt{u_A^2 + u_B^2} \ge u_B$. Running $100$ extra replicates on the identical mis-calibrated stock solution drives $u_A \to 0$ while leaving total uncertainty pinned at the systematic floor $u_B$!

### 3. Guard-band margins versus point-estimate screening

To prevent passing a borderline candidate whose true value falls below a hard specification $x_{\mathrm{spec}}$ (such as $T_m \ge 335.0\ \mathrm{K}$), metrology applies a **coverage-factor guard band** (commonly $k = 2$, corresponding to approximately $95\%$ confidence under normal errors):

$$\hat{x} - k\,u_c(\hat{x}) \ge x_{\mathrm{spec}} \quad (\text{lower-bounded spec}), \qquad \hat{x} + k\,u_c(\hat{x}) \le x_{\mathrm{spec}} \quad (\text{upper-bounded spec}).$$

A variant measuring $\hat{T}_m = 335.4 \pm 0.8\ \mathrm{K}$ ($u_c = 0.8\ \mathrm{K}$) passes a naive point-estimate screen ($335.4 \ge 335.0$) yet fails a $k = 2$ guard band ($335.4 - 1.6 = 333.8 < 335.0\ \mathrm{K}$), flagging it for either further stabilization or tighter thermal calibration before selection.

## Fully worked example

Construct a complete SPR affinity uncertainty budget and Pareto audit for benign scaffold candidate `SynBind-13` at $T = 298.15\ \mathrm{K}$ ($R T = 2.47897\ \mathrm{kJ/mol}$):

1. **Combined relative uncertainty in $K_D = k_{\mathrm{off}} / k_{\mathrm{on}}$ (base and variant):**
   Suppose global kinetic fitting reports relative standard uncertainties $r_{\mathrm{on}} = u(k_{\mathrm{on}}) / k_{\mathrm{on}} = 6.0\%$ (dominated by analyte stock concentration calibration) and $r_{\mathrm{off}} = u(k_{\mathrm{off}}) / k_{\mathrm{off}} = 8.0\%$ (dominated by short washout baseline drift):

$$\begin{aligned}
r_{K_D} &= \sqrt{(6.0\%)^2 + (8.0\%)^2} = \sqrt{36.0 + 64.0}\% = \sqrt{100.0}\% = 10.0\%.
\end{aligned}$$

   (In a second assay with $r_{\mathrm{on}} = 5.0\%$ and $r_{\mathrm{off}} = 12.0\%$, quadrature yields $\sqrt{25.0 + 144.0}\% = \sqrt{169.0}\% = 13.0\%$.)

2. **Fractional variance shares identifying the dominant error bottleneck:**
   For the base $6.0\%$ / $8.0\%$ pair:

$$\begin{aligned}
V_{\mathrm{off}} &= \frac{8.0^2}{6.0^2 + 8.0^2} \times 100\% = \frac{64.0}{100.0} \times 100\% = 64.0\%, \\
V_{\mathrm{on}} &= \frac{6.0^2}{6.0^2 + 8.0^2} \times 100\% = \frac{36.0}{100.0} \times 100\% = 36.0\%.
\end{aligned}$$

   Because dissociation drift drives $64.0\%$ of the total variance in $K_D$, extending the SPR washout window is far higher leverage than running extra short association replicates!

3. **Propagating relative $K_D$ uncertainty into $\Delta G^\circ_{\mathrm{bind}}$:**
   If a wider screening assay exhibits $r_{K_D} = 20.0\%$ ($0.20$) at $T = 298.15\ \mathrm{K}$:

$$\begin{aligned}
u(\Delta G^\circ_{\mathrm{bind}}) &= 2.47897 \times 0.20 = 0.4958\ \mathrm{kJ/mol}.
\end{aligned}$$

   Consequently, two variants differing by only $0.40\ \mathrm{kJ/mol}$ in apparent binding free energy ($< 1\,\sigma$) are statistically indistinguishable under that assay budget and should NOT be ranked strictly apart!

4. **Pareto dominance check across three feasible candidates:**
   Compare three feasible candidates on $(T_m\ \text{[K]},\ K_D\ \text{[nM]},\ f_{\mathrm{sol}})$:
   - `Cand-A`: $(346\ \mathrm{K},\ 12\ \mathrm{nM},\ 0.78)$
   - `Cand-B`: $(340\ \mathrm{K},\ 18\ \mathrm{nM},\ 0.70)$
   - `Cand-C`: $(338\ \mathrm{K},\ 6\ \mathrm{nM},\ 0.72)$
   Here `Cand-A` strictly dominates `Cand-B` on all three axes ($346 > 340$, $12 < 18$, $0.78 > 0.70$), so `Cand-B` is eliminated immediately; neither `Cand-A` nor `Cand-C` dominates the other (`Cand-A` wins on stability and solubility, `Cand-C` wins on affinity), so both reside on the non-dominated Pareto frontier!

## Regimes, model breakdown and biosafety/non-clinical scope

First-order Taylor RSS propagation assumes small relative errors ($r_i \lesssim 20\%$), smooth local linearity, and uncorrelated input uncertainties. It breaks down when:
- **Strong parameter covariance exists:** In single-injection SPR fits, fitted $k_{\mathrm{on}}$ and $k_{\mathrm{off}}$ are frequently positively correlated ($\rho > 0$); omitting the covariance term $-2\rho\,r_{\mathrm{on}} r_{\mathrm{off}}$ overestimates $r_{K_D}$ (whereas anti-correlated errors underestimate it). Full covariance matrices or bootstrap/Monte Carlo error propagation resolve correlated uncertainty accurately.
- **Asymmetric nonlinear intervals appear:** When $r_{K_D} \gtrsim 40\%$, symmetric $\pm u(K_D)$ intervals extend into unphysical negative concentrations; propagate uncertainty symmetrically in $\ln K_D$ (or $\Delta G^\circ_{\mathrm{bind}}$) instead, then exponentiate to asymmetric $K_D$ bounds.
- **Unmodeled systematic bias dominates:** No statistical guard band rescues an assay corrupted by protein aggregation, ligand depletion, or property-mismatched decoy benchmarks.

All Pareto examples, error budgets, and candidate scores in this module are strictly benign `synthetic-original` teaching exercises. This package is unreviewed, formative-only, non-clinical, and non-GMP, with zero therapeutic, dosing, or regulatory qualification claims.
