# Case Analysis: Matrix Suppression, Co-Eluting Isobaric Interference & Inference Scope Boundaries

## Learning aims

Quantitative bioanalytical data can appear statistically crisp—yielding tight replicate precision, clean Gaussian chromatographic peaks, and impressive $R^2 > 0.999$ calibration curves—while still encoding completely wrong physical conclusions! Three classic structural failure modes repeatedly compromise unguarded mass spectrometry studies: (1) **single-channel suppression-versus-depletion non-identifiability**, where a genuine $50\%$ drop in analyte concentration produces the exact same raw peak area as $50\%$ ESI matrix ion suppression; (2) **co-eluting isobaric interference** inside a unit-resolution SRM transition that inflates apparent concentration multi-fold while leaving internal-standard recovery untouched; and (3) **injector carryover coupled with confounded run ordering**, where running high-concentration calibrators immediately before low-concentration study samples injects systematic false bias across an entire group. In this capstone case analysis on the synthetic audit scenario `SynCase-16` (paired directly with the Case Studio prompt in `rubrics/case-studio.json`), we prove structural non-identifiability via single-channel Jacobian rank, compute co-eluting $^{13}\mathrm{C}/^{15}\mathrm{N}$ SIL-IS discrimination $\mathrm{SNR}$, quantify isobaric apparent-concentration inflation and qualifier/quantifier ratio collapse, calculate injector carryover bias in $\mathrm{nM}$, and enforce strict non-clinical, non-diagnostic, non-forensic, and non-regulated bioanalytical governance boundaries.

## Case narrative: Three confounded bioanalytical observations (`SynCase-16`)

Consider a synthetic quantitative bioanalytical audit memo reporting three anomalous findings across a strictly abstract simulated mixture series:

1. **Confounded Observation (a) — True concentration drop ($M_1$) vs. ESI matrix ion suppression ($M_2$):**
   Relative to a neat solvent reference producing raw analyte peak area $A_{\mathrm{neat}} = 400000$ counts, a test mixture returns raw analyte peak area $A_{\mathrm{obs}} = 200000$ counts (an exact $50\%$ drop). Two competing mechanistic models explain this single-channel observation identically:
   - **Model $M_1$ (True analyte depletion):** True analyte concentration dropped by $50\%$ ($C_L / C_0 = 0.50$) while ESI matrix factor remained unaffected ($\mathrm{MF} = 1.00$).
   - **Model $M_2$ (Pure ESI matrix suppression):** True analyte concentration remained completely unchanged ($C_L / C_0 = 1.00$), yet co-eluting matrix components suppressed ESI efficiency by $50\%$ ($\mathrm{MF} = 0.50$).
   To break this degeneracy, a constant concentration of co-eluting $^{13}\mathrm{C}/^{15}\mathrm{N}$ stable-isotope-labeled internal standard (SIL-IS) is spiked into both the neat control and the test mixture (neat IS area $400000$ counts, measurement noise $\sigma_{\mathrm{IS}} = 20000$ counts).

2. **Confounded Observation (b) — Co-eluting isobaric interferent on the quantifier SRM transition:**
   In a second synthetic sample with true analyte concentration $C_{\mathrm{true}} = 10.0\ \mathrm{nM}$ and reference qualifier-to-quantifier transition area ratio $r_{\mathrm{ref}} = A_{\mathrm{qual}} / A_{\mathrm{quant}} = 0.400$, a co-eluting nominal isobar shares the exact $Q_1 \to Q_3$ mass pair of the **quantifier** transition (adding $+15.0\ \mathrm{nM}$-equivalent area exclusively to $A_{\mathrm{quant}}$) while contributing zero signal to the orthogonal **qualifier** transition ($A_{\mathrm{qual}}$ stays proportional to $0.400 \times 10.0 = 4.00\ \mathrm{nM}$-equivalent).

3. **Confounded Observation (c) — High-to-low run-order injector carryover:**
   To save setup effort, an automated batch sequence injects all high-concentration calibration standards ($C_{\mathrm{high}} = 1000\ \mathrm{nM}$) consecutively, immediately followed by the low-concentration synthetic Group B samples ($C_{\mathrm{B,true}} = 10.0\ \mathrm{nM}$) with zero intervening solvent blanks. Residual autosampler needle/valve adsorption carries over $f_{\mathrm{carry}} = 0.50\%$ ($0.0050$) of the preceding $1000\ \mathrm{nM}$ injection directly into the first Group B sample!

## Derivation: Single-channel non-identifiability, SIL-IS SNR, isobaric inflation, and carryover bias

### 1. Jacobian rank deficiency and SIL-IS discrimination SNR

With raw single-channel peak area governed by the bilinear product $A_{\mathrm{obs}}(C_L,\ \mathrm{MF}) = k\,C_L\,\mathrm{MF}$, the $1 \times 2$ sensitivity Jacobian $J = [\partial A_{\mathrm{obs}} / \partial C_L,\ \partial A_{\mathrm{obs}} / \partial \mathrm{MF}] = [k\,\mathrm{MF},\ k\,C_L]$ has **rank $1 < 2$ parameters**! Any perturbation satisfying $C_L\,\mathrm{MF} = \mathrm{constant}$ produces an identical single-channel signal—proving mathematically that no amount of single-channel replicate averaging can ever separate $M_1$ from $M_2$.

Adding the co-eluting $^{13}\mathrm{C}/^{15}\mathrm{N}$ SIL-IS introduces a second orthogonal equation $A_{\mathrm{IS}}(\mathrm{MF}) = k_{\mathrm{IS}}\,C_{\mathrm{IS}}\,\mathrm{MF}$ whose $2 \times 2$ Jacobian is full rank ($2$)! Under $M_1$ ($\mathrm{MF} = 1.00$), expected IS area stays at $A_{\mathrm{IS},M_1} = 400000$ counts; under $M_2$ ($\mathrm{MF} = 0.50$), expected IS area drops to $A_{\mathrm{IS},M_2} = 200000$ counts. The statistical separation between $M_1$ and $M_2$ on the orthogonal SIL-IS channel is therefore:

$$
\begin{aligned}
\Delta A_{\mathrm{IS}} &= |A_{\mathrm{IS},M_1} - A_{\mathrm{IS},M_2}|, \\
\mathrm{SNR}_{\mathrm{IS}} &= \frac{\Delta A_{\mathrm{IS}}}{\sigma_{\mathrm{IS}}}.
\end{aligned}
$$

### 2. Isobaric apparent-concentration inflation and qualifier-ratio collapse

When a co-eluting isobar adds interference equivalent to $\Delta C_{\mathrm{int}}$ exclusively onto the quantifier transition of an analyte at true concentration $C_{\mathrm{true}}$, the apparent quantified concentration, inflation fold $F_{\mathrm{infl}}$, distorted qualifier/quantifier ratio $r_{\mathrm{obs}}$, and fractional ratio shift $\delta_{\mathrm{ratio}}$ obey:

$$
\begin{aligned}
C_{\mathrm{app}} &= C_{\mathrm{true}} + \Delta C_{\mathrm{int}}, \qquad F_{\mathrm{infl}} = \frac{C_{\mathrm{app}}}{C_{\mathrm{true}}} = 1 + \frac{\Delta C_{\mathrm{int}}}{C_{\mathrm{true}}}, \\
r_{\mathrm{obs}} &= \frac{r_{\mathrm{ref}}\,C_{\mathrm{true}}}{C_{\mathrm{true}} + \Delta C_{\mathrm{int}}} = \frac{r_{\mathrm{ref}}}{F_{\mathrm{infl}}}, \\
\delta_{\mathrm{ratio}}\ (\%) &= 100 \times \frac{r_{\mathrm{obs}} - r_{\mathrm{ref}}}{r_{\mathrm{ref}}} = 100 \times \left(\frac{1}{F_{\mathrm{infl}}} - 1\right).
\end{aligned}
$$

Notice the exact reciprocal signature: an interferent inflating the quantifier transition by $F_{\mathrm{infl}}$-fold collapses the qualifier-to-quantifier ratio down by $1 / F_{\mathrm{infl}}$! Switching to high-resolution PRM (extracting narrow $\pm 5\ \mathrm{ppm}$ MS2 product-ion windows across multiple unique fragments) or altering LC stationary-phase selectivity resolves the interferent cleanly from the authentic target peak.

### 3. Injector carryover artifact and run-order confounding

With fractional autosampler carryover $f_{\mathrm{carry}}$ following a high calibrator $C_{\mathrm{high}}$, the absolute carryover artifact $\Delta C_{\mathrm{carry}}$ and relative positive bias injected into a subsequent low-concentration sample $C_{\mathrm{low}}$ are:

$$
\begin{aligned}
\Delta C_{\mathrm{carry}} &= f_{\mathrm{carry}}\,C_{\mathrm{high}}, \qquad \mathrm{Bias}_{\mathrm{carry}}\ (\%) = 100 \times \frac{\Delta C_{\mathrm{carry}}}{C_{\mathrm{low}}}.
\end{aligned}
$$

Even a tiny $0.50\%$ mechanical carryover that looks utterly negligible relative to $1000\ \mathrm{nM}$ injects a massive false signal into any $10\ \mathrm{nM}$ sample queued immediately downstream—systematically fabricating artificial group differences whenever sample groups are run in non-randomized concentration blocks!

## Fully worked example

Compute all four quantitative case-audit checkpoints for `SynCase-16` (matching `rubrics/case-studio.json` verbatim):

1. **Co-eluting SIL-IS discrimination SNR ($\sigma_{\mathrm{IS}} = 20000$ vs. $25000$ counts):**
   Between $M_1$ ($A_{\mathrm{IS}} = 400000$ counts) and $M_2$ ($A_{\mathrm{IS}} = 200000$ counts), $\Delta A_{\mathrm{IS}} = 200000$ counts:

$$
\begin{aligned}
\mathrm{SNR}_{\mathrm{IS}}(\sigma = 20000) &= \frac{200000}{20000} = 10.00, \\
\mathrm{SNR}_{\mathrm{IS}}(\sigma = 25000) &= \frac{200000}{25000} = 8.00.
\end{aligned}
$$

   Both deliver decisive $> 8\sigma$ separation between genuine concentration depletion ($M_1$) and pure matrix suppression ($M_2$), breaking the rank-1 degeneracy cleanly.

2. **Isobaric apparent-concentration inflation fold and qualifier-ratio collapse:**
   With $C_{\mathrm{true}} = 10.0\ \mathrm{nM}$, interferent $\Delta C_{\mathrm{int}} = +15.0\ \mathrm{nM}$, and reference ratio $r_{\mathrm{ref}} = 0.400$:

$$
\begin{aligned}
C_{\mathrm{app}} &= 10.0 + 15.0 = 25.0\ \mathrm{nM}, \qquad F_{\mathrm{infl}} = \frac{25.0}{10.0} = 2.50\ \text{fold}, \\
r_{\mathrm{obs}} &= \frac{0.400 \times 10.0}{25.0} = 0.160, \qquad \delta_{\mathrm{ratio}} = 100 \times \frac{0.160 - 0.400}{0.400} = -60.0\%.
\end{aligned}
$$

   The $-60.0\%$ qualifier-ratio collapse far exceeds the $30\%$ severe-interference gate, flagging the peak immediately for high-resolution PRM confirmation and chromatographic re-optimization.

3. **Injector carryover artifact and group-bias amplification:**
   Following a $C_{\mathrm{high}} = 1000\ \mathrm{nM}$ calibrator at $f_{\mathrm{carry}} = 0.50\%$ ($0.0050$):

$$
\begin{aligned}
\Delta C_{\mathrm{carry}} &= 0.0050 \times 1000\ \mathrm{nM} = 5.00\ \mathrm{nM}, \\
\mathrm{Bias}_{\mathrm{carry}} &= 100 \times \frac{5.00}{10.0} = +50.0\%.
\end{aligned}
$$

   Injecting a single unbracketed high calibrator manufactures a $+50.0\%$ false concentration elevation on the next Group B sample! Defending against carryover requires **randomized sample injection order** (preventing group-vs-order collinearity), **double solvent-blank bracketing** after every high calibrator (verifying residual blank signal $< 20\%$ of LOQ before resuming samples), and strong-solvent needle wash optimization.

## Regimes, model breakdown and non-clinical scope

Even rigorous multi-probe experimental audits must respect four institutional and physical boundaries:
- **Identical-fragment structural isomers:** If a co-eluting positional isomer shares BOTH the quantifier AND qualifier SRM transitions at identical relative branching ratios, transition-ratio monitoring alone cannot spot it—chromatographic separation, differential ion mobility, or orthogonal chemical derivatization is required.
- **Matrix-matched calibrator pitfalls:** Preparing calibration curves in pooled blank matrix reduces average suppression error yet still fails when individual biological samples vary widely in lipid, salt, or phospholipid content—making individual co-eluting $^{13}\mathrm{C}/^{15}\mathrm{N}$ SIL-IS normalization indispensable.
- **Carryover memory tails across multiple injections:** Hydrophobic basic analytes and sticky peptides can bleed off stainless-steel rotor seals across $3$–$5$ consecutive injections rather than clearing in a single blank, requiring explicit multi-blank verification traces.
- **Strict non-clinical, non-diagnostic, non-forensic, and non-regulatory governance:** Passing every synthetic quantitative audit check—high SIL-IS SNR, clean qualifier/quantifier transition ratios, zero carryover, low ppm error, and controlled target-decoy FDR—remains **strictly computational and pedagogical** inside this course package. It confers **zero** CLIA/CAP/IVD clinical diagnostic clearance, **zero** patient medical interpretation, **zero** forensic toxicology or legal chain-of-custody admissibility, and **zero** FDA, EMA, or ICH M10 regulated bioanalytical validation sign-off!

All audit scenarios, suppression ratios, interference shifts, and carryover numbers in `SynCase-16` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no academic credit, contains zero actionable wet-lab or clinical protocols, and makes strictly zero clinical, diagnostic, forensic, or regulated bioanalytical claims.
