# Structural Alerts, Reactive Metabolite Bioactivation, PAINS, and Off-Target hERG Selectivity

**Course:** Medicinal Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Assay Interference (PAINS), Bioactivation Toxophores, and hERG Liability

High-throughput biochemical screens frequently surface false positives driven by nonspecific physical or chemical interference rather than stoichiometric 1:1 target engagement:
- **PAINS structural alerts** (such as rhodanines, 2-aminothiophenes, catechols, quinones, and Mannich bases) covalently label exposed assay cysteines, chelate catalytic metal ions, quench fluorescence, or redox-cycle with reducing agents to generate $\text{H}_2\text{O}_2$.
- **Colloidal aggregators** self-assemble into sub-micron organic nanoparticles above a critical aggregation concentration (CAC), nonspecifically adsorbing and partially unfolding enzymes. Diagnostic hallmarks include **steep Hill slopes** ($n_H > 2.0$), dramatic loss of potency upon adding non-ionic detergent (e.g., $0.01\%$ Triton X-100 shifts $\text{IC}_{50}$ upward $> 10$-fold), and linear sensitivity to $[E]_T$.

Beyond assay artifacts, medicinal chemistry triage audits two biochemical selectivity liabilities early in optimization: (1) CYP450 **metabolic bioactivation** of electron-rich **toxophores** (such as *p*-aminophenols/anilides forming *p*-quinone imines, furans/thiophenes forming epoxides or *cis*-enediones, and terminal alkynes forming reactive ketenes) into electrophiles that covalently adduct proteins, and (2) off-target blockade of the cardiac **hERG** potassium channel, whose wide hydrophobic cavity lined with aromatic Phe656 and Tyr652 residues binds lipophilic bases ($\text{p}K_a > 7.5$, $\log D_{7.4} > 3.0$) via cation–$\pi$ and hydrophobic contacts.

## 2. First-Principles Derivations

### 2.1 Selectivity Index, Unbound Margin Ratio, and Differential Protein-Binding Correction

Comparing total nominal assay potencies $\text{IC}_{50,\text{off}}$ (e.g., hERG patch-clamp or radioligand binding) and $\text{IC}_{50,\text{on}}$ (primary target) defines the apparent **selectivity index** $S_{\text{app}}$ and logarithmic margin $\Delta\text{p}K_i$:

$$S_{\text{app}} = \frac{\text{IC}_{50,\text{off}}}{\text{IC}_{50,\text{on}}}, \qquad S_{\text{hERG}} = \frac{K_{i,\text{hERG}}}{K_{i,\text{target}}}, \qquad \Delta\text{p}K_i = \text{p}K_{i,\text{target}} - \text{p}K_{i,\text{hERG}} = \log_{10} S_{\text{hERG}}.$$

However, primary biochemical assays (low protein, $f_{u,\text{on}} \approx 1$) and cellular/serum-containing off-target assays ($f_{u,\text{off}} \ll 1$ for lipophilic bases) often differ sharply in nonspecific binding. Expressing both equilibria in terms of **unbound** concentrations ($\text{IC}_{50,u} = f_u\,\text{IC}_{50}$) yields the thermodynamically exact **unbound selectivity index** $S_u$:

$$S_u = \frac{\text{IC}_{50,\text{off},u}}{\text{IC}_{50,\text{on},u}} = \frac{f_{u,\text{off}}\,\text{IC}_{50,\text{off}}}{f_{u,\text{on}}\,\text{IC}_{50,\text{on}}}.$$

Evaluating simultaneous Langmuir fractional occupancy at any shared unbound ligand concentration $[L]_u$ connects target engagement $\theta_{\text{on}} = [L]_u / ([L]_u + K_{i,\text{on}})$ directly to unwanted off-target occupancy $\theta_{\text{off}}$ by eliminating $[L]_u = K_{i,\text{on}}\,\theta_{\text{on}} / (1 - \theta_{\text{on}})$:

$$\theta_{\text{off}} = \frac{[L]_u}{[L]_u + K_{i,\text{off}}} = \frac{1}{1 + S_u\,\dfrac{1 - \theta_{\text{on}}}{\theta_{\text{on}}}}.$$

At high primary target engagement ($\theta_{\text{on}} = 0.90$, requiring $[L]_u = 9 K_{i,\text{on}}$), keeping off-target occupancy below $\theta_{\text{off}} \le 0.05$ requires $S_u \ge 9 \times 19 = 171$ (explaining why early-discovery hERG heuristics commonly target $S_{\text{hERG}} \ge 100\text{–}300$ and track an **unbound margin ratio** $\text{MR}_u = \text{IC}_{50,\text{off},u} / C_{u,\text{ref}}$ rather than nominal total concentrations).

### 2.2 Steady-State Reactive-Metabolite Partitioning Fraction ($f_{\text{cov}}$ and $f_{\text{trap}}$)

Suppose CYP450 oxidation converts a parent scaffold into a short-lived electrophilic reactive metabolite $M^*$ at formation rate $v_{\text{bioact}}$. Inside a cellular or microsomal compartment, $M^*$ partitions among three competing irreversible consumption channels: (1) benign aqueous hydrolysis ($k_{\text{hyd}}$), (2) nucleophilic scavenging by cellular glutathione ($k_{\text{GSH}}[\text{GSH}]$), and (3) unwanted covalent protein adduction ($k_{\text{prot}}[P]$):

$$\frac{d[M^*]}{dt} = v_{\text{bioact}} - \left(k_{\text{hyd}} + k_{\text{GSH}}[\text{GSH}] + k_{\text{prot}}[P]\right)[M^*] \approx 0.$$

Solving at steady state gives $[M^*]_{\text{ss}} = \frac{v_{\text{bioact}}}{k_{\text{hyd}} + k_{\text{GSH}}[\text{GSH}] + k_{\text{prot}}[P]}$. The **reactive-metabolite covalent protein partitioning fraction** $f_{\text{cov}}$—the exact fraction of every bioactivated molecule that modifies cellular proteins—is therefore:

$$f_{\text{cov}} = \frac{k_{\text{prot}}[P]}{k_{\text{hyd}} + k_{\text{GSH}}[\text{GSH}] + k_{\text{prot}}[P]}.$$

In standard in vitro microsomal GSH-trapping screens where exogenous millimolar $[\text{GSH}]$ far exceeds protein nucleophiles ($k_{\text{prot}}[P] \ll k_{\text{hyd}} + k_{\text{GSH}}[\text{GSH}]$), the measurable **GSH trapping fraction** reduces to:

$$f_{\text{trap}} = \frac{k_{\text{GSH}}[\text{GSH}]}{k_{\text{GSH}}[\text{GSH}] + k_{\text{hyd}}}.$$

Two quantitative consequences follow immediately. First, if cellular GSH drops sharply from $5\text{ mM}$ to $0.5\text{ mM}$ under oxidative stress, the denominator shrinks and $f_{\text{cov}}$ spikes nonlinearly (explaining threshold-like covalent adduct jumps when thiol pools deplete). Second, total covalent protein adduct flux equals the product $v_{\text{cov}} = v_{\text{bioact}}\,f_{\text{cov}} = f_{\text{met,bioact}}\,CL_{\text{int,u}}\,[C]_u\,f_{\text{cov}}$, proving that blocking the bioactivation soft spot ($f_{\text{met,bioact}} \downarrow$ via fluorination or heterocyclic ring replacement) lowers covalent burden proportionally even without altering intrinsic electrophile reactivity.

### 2.3 Hill-Slope Dynamic-Range Span and Colloidal-Aggregation Detergent Diagnostics

For a phenomenological four-parameter concentration–response curve with Hill coefficient $n_H > 0$, fractional inhibition $\theta([I])$ obeys:

$$\theta([I]) = \frac{[I]^{n_H}}{\text{IC}_{50}^{n_H} + [I]^{n_H}} \implies \frac{\theta}{1 - \theta} = \left(\frac{[I]}{\text{IC}_{50}}\right)^{n_H}.$$

Inverting for the inhibitor concentrations $\text{IC}_{10}$ ($\theta = 0.10$, $\theta/(1-\theta) = 1/9$) and $\text{IC}_{90}$ ($\theta = 0.90$, $\theta/(1-\theta) = 9$) yields:

$$\text{IC}_{10} = \text{IC}_{50}\,9^{-1/n_H}, \qquad \text{IC}_{90} = \text{IC}_{50}\,9^{+1/n_H}.$$

Dividing $\text{IC}_{90}$ by $\text{IC}_{10}$ proves the exact **10%–90% dynamic-range span identity**:

$$\frac{\text{IC}_{90}}{\text{IC}_{10}} = 81^{1/n_H} \iff n_H = \frac{\log_{10}(81)}{\log_{10}(\text{IC}_{90}/\text{IC}_{10})} = \frac{1.9085}{\log_{10}(\text{IC}_{90}/\text{IC}_{10})}.$$

For ideal reversible 1:1 Langmuir binding ($n_H = 1.0$), moving from $10\%$ to $90\%$ inhibition requires an exact **$81$-fold** concentration span ($1.91$ log units). By contrast, colloidal aggregators undergo cooperative phase transition above their critical aggregation concentration ($\text{CAC}$): below $\text{CAC}$ no particles exist ($\theta \approx 0$), whereas slightly above $\text{CAC}$ abundant micellar surface area sequesters enzyme abruptly, producing apparent Hill slopes $n_H \approx 2.5\text{–}5.0$ and collapsing the $10\%\text{–}90\%$ span to just $2.4\text{–}5.8$-fold! Adding $0.01\%$ Triton X-100 or Tween-20 solubilizes colloidal particles by raising the effective $\text{CAC}$ above the assay concentration ceiling, shifting apparent $\text{IC}_{50}$ upward by $> 10\text{–}100$-fold while leaving genuine 1:1 active-site ligands unchanged ($\text{shift} \approx 1.0\text{–}1.5\times$).

## 3. Quantitative Scaling & Regime Comparison

| Interference / Selectivity Regime | Quantitative Diagnostic Metric | Governing Relation | Remediation & Decision Rule |
| --- | --- | --- | --- |
| Ideal 1:1 reversible binder | $n_H \approx 0.9\text{–}1.2$, detergent shift $< 2\times$ | $\text{IC}_{90}/\text{IC}_{10} = 81^{1/n_H} \approx 81$ | Advance to orthogonal biophysical verification (SPR/ITC) |
| Colloidal aggregator | $n_H > 2.0$, Triton shift $> 10\times$, $\text{IC}_{50} \propto [E]_T$ | $\text{IC}_{90}/\text{IC}_{10} = 81^{1/n_H} \lesssim 9$ | Reject as nonspecific artifact; check solubility/CAC |
| Covalent / redox PAINS | Time-dependent $\text{IC}_{50}$ drop, catalase-sensitive | $\text{H}_2\text{O}_2$ or thiol reactivity in DTT | Confirm via catalase counter-screen and MS adduct check |
| High reactive-metabolite trap | $f_{\text{trap}} > 0.5$ with high $v_{\text{bioact}}$ | $f_{\text{cov}} = \dfrac{k_{\text{prot}}[P]}{k_{\text{hyd}} + k_{\text{GSH}}[\text{GSH}] + k_{\text{prot}}[P]}$ | Block oxidation site (F, $\text{CF}_3$) or replace electron-rich ring |
| Narrow hERG margin | $S_u < 30$ (high $\text{p}K_a > 8$, $\log D_{7.4} > 3.5$) | $\theta_{\text{off}} = \left[1 + S_u(1-\theta_{\text{on}})/\theta_{\text{on}}\right]^{-1}$ | Drop amine $\text{p}K_a$ ($\beta$-F, morpholine), cut $\log D_{7.4}$, add zwitterion |
| Wide unbound hERG margin | $S_u \ge 100\text{–}300$ ($\Delta\text{p}K_i \ge 2.0\text{–}2.5$) | $\theta_{\text{hERG}} \le 5\%$ even at $\theta_{\text{on}} = 0.90$ | Acceptable early-discovery selectivity window (nonclinical) |

## 4. Worked Example: Aggregator Span, GSH Trapping, and Unbound hERG Margin

Evaluate two synthetic screening hits: Hit 1 shows $\text{IC}_{50}(\text{no detergent}) = 0.60\ \mu\text{M}$ with $n_H = 3.2$ and $\text{IC}_{50}(0.01\%\text{ Triton}) = 36.0\ \mu\text{M}$; Hit 2 shows primary $K_i = 5.00\text{ nM}$ and $K_{i,\text{hERG}} = 2.00\ \mu\text{M}$ ($2000\text{ nM}$). Separately, a reactive quinone-imine intermediate undergoes $k_{\text{hyd}} = 0.150\text{ s}^{-1}$ and $k_{\text{GSH}} = 45.0\text{ M}^{-1}\text{s}^{-1}$ at $[\text{GSH}] = 5.00\text{ mM}$:

1. **Detergent shift and Hill dynamic span for Hit 1:**
   $$\text{Detergent shift} = \frac{36.0}{0.60} = 60\times, \qquad \frac{\text{IC}_{90}}{\text{IC}_{10}} = 81^{1/3.2} = 3.95.$$
   A $60$-fold detergent potency loss paired with a steep $3.95$-fold transition cliff (vs. $81$-fold for 1:1 binding) confirms colloidal aggregation.
2. **hERG selectivity and off-target occupancy for Hit 2:**
   $$S_{\text{hERG}} = \frac{2000}{5.00} = 400 \quad (\Delta\text{p}K_i = \log_{10} 400 = 2.602).$$
   At $\theta_{\text{on}} = 0.90$ ($[L]_u = 9 K_{i,\text{on}} = 45.0\text{ nM}$), predicted hERG occupancy is $\theta_{\text{hERG}} = [1 + 400(0.10/0.90)]^{-1} = 2.20\%$ (assuming matched unbound fractions).
3. **Microsomal GSH trapping fraction:**
   $$k_{\text{GSH}}[\text{GSH}] = (45.0)(0.00500) = 0.225\text{ s}^{-1}, \qquad f_{\text{trap}} = \frac{0.225}{0.225 + 0.150} = 0.600\;(60.0\%).$$

## 5. Model Breakdown & Experimental Confounders

- **Steep Hill slopes from Morrison tight binding vs. aggregation:** Both colloidal aggregation and genuine stoichiometric tight binding ($[E]_T \gg K_i^{\text{app}}$) compress $\text{IC}_{90}/\text{IC}_{10}$ toward $9$ ($n_H \approx 2$). Distinguishing them requires combining a detergent shift check with $[E]_T$ dilution and dynamic light scattering (DLS): a true tight binder stays potent in $0.01\%$ Triton X-100 and forms no scattering particles.
- **False-positive and false-negative PAINS substructure filters:** Automated PAINS filters flag functional groups based on historical library frequency rather than mechanism; context-dependent steric shielding can silence an alert, while unflagged novel chemotypes can still aggregate or redox-cycle. Experimental counter-screens always outrank static substructure filters.
- **Hard vs. soft electrophile nucleophile selectivity:** Soft electrophiles (e.g., Michael acceptors, quinone imines) trap cleanly with soft thiol GSH, whereas hard electrophiles (e.g., acyl glucuronides, aldehydes, iminium ions) react preferentially with hard lysine amines and require methoxylamine or potassium cyanide trapping probes so bioactivation is not missed.
- **Lipophilic adsorption in hERG patch-clamp rigs:** Automated planar patch-clamp plastics strongly adsorb lipophilic compounds ($\log D_{7.4} > 4$), depleting free bath concentration and artificially inflating apparent $\text{IC}_{50,\text{hERG}}$ unless analytical bath concentration is verified by LC-MS.

All examples are nonclinical early-discovery profiling models excluding preclinical safety toxicology, preparative synthesis, regulatory submissions, or clinical QT risk evaluation.
