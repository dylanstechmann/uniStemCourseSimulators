# Genome Perturbation and CRISPR-Cas Targeting Thermodynamics (Non-Clinical Mechanistic Model)

**Course:** Molecular Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with strictly non-clinical mechanistic boundaries.

## 1. Physical Mechanism of RNA-Guided DNA Targeting

Class 2 CRISPR-Cas effectors (such as SpCas9, Cas12a, or catalytically inactive dCas9 in CRISPR interference) interrogate genomic DNA through a two-stage biophysical search rather than global strand melting:
1. **Facilitated diffusion and PAM recognition:** The Cas–sgRNA ribonucleoprotein scans duplex DNA transiently for a short **Protospacer Adjacent Motif (PAM)**—$5'\text{-NGG-3'}$ at the $3'$ target boundary for SpCas9, or $5'\text{-TTTV-3'}$ at the $5'$ boundary for Cas12a—stabilized by specific arginine/lysine side-chain contacts.
2. **Directional R-loop zipping:** PAM distortion initiates directional strand invasion of the $N = 20\text{ nt}$ RNA spacer from the PAM-proximal **seed region** ($k = 1\text{–}8/10$) toward the PAM-distal end ($k = 11\text{–}20$), displacing the non-target DNA strand as a single-stranded R-loop.

In **CRISPRi (dCas9)**, stable R-loop docking sterically blocks RNA polymerase initiation or elongation without introducing DNA breaks. In **active Cas9**, full R-loop locking triggers HNH/RuvC nuclease domain docking and strand cleavage.

## 2. First-Principles Derivation: R-Loop Free-Energy Landscape, Kinetic Rejection, and Genome Partition Function

### A. Equilibrium R-Loop Free-Energy Landscape $\Delta G(k)$ and Locking Partition Function
Model directional R-loop zipping across spacer positions $k = 0, 1, \dots, N$ ($k = 0$: PAM-bound closed duplex; $k = N$: fully zipped locked R-loop) as a 1D discrete statistical-mechanical ladder. Advancing the R-loop from step $i - 1$ to $i$ breaks one DNA:DNA base pair ($\Delta g_{\text{DNA:DNA}}(i)$), forms one RNA:DNA hybrid pair ($\Delta g_{\text{RNA:DNA}}(i)$) plus protein-channel stabilization ($\Delta g_{\text{prot}}(i)$), and incurs a positive thermodynamic penalty $\delta g_{\text{mm}}(i) > 0$ whenever a mismatch occurs at position $i$:

$$\Delta G(k) = \Delta G_{\text{PAM}} + \sum_{i=1}^{k} \left[\Delta g_{\text{RNA:DNA}}(i) - \Delta g_{\text{DNA:DNA}}(i) + \Delta g_{\text{prot}}(i) + \delta g_{\text{mm}}(i)\right].$$

Summing Boltzmann weights across all $N + 1$ partially zipped intermediates yields the exact R-loop internal partition function and locked full-length probability $p_{\text{full}}$:

$$Z_{\text{R-loop}} = 1 + \sum_{k=1}^{N} \exp\!\left(-\frac{\Delta G(k) - \Delta G_{\text{PAM}}}{RT}\right), \qquad p_{\text{full}} = \frac{\exp\!\left(-(\Delta G(N) - \Delta G_{\text{PAM}})/RT\right)}{Z_{\text{R-loop}}}.$$

In a two-state equilibrium binding reduction, cumulative mismatch penalty $\Delta\Delta G_{\text{mm}} = \sum_{i \in \text{mm}} \delta g_{\text{mm}}(i) > 0$ elevates apparent off-target dissociation constant exponentially relative to on-target $K_{d,0}$:

$$K_d(\text{off}) = K_{d,0} \exp\!\left(\frac{\Delta\Delta G_{\text{mm}}}{RT}\right), \qquad S_{\text{off}} = \frac{K_d(\text{off})}{K_{d,0}} = \exp\!\left(\frac{\Delta\Delta G_{\text{mm}}}{RT}\right).$$

Comparing Class 2 effectors highlights how architecture reshapes $\Delta G(k)$: SpCas9 initiates from a $3'$ $\text{NGG}$ PAM with strong tolerance for distal mismatches ($k = 15\text{–}20$) during binding, whereas Cas12a initiates from a $5'$ $\text{TTTV}$ PAM with a narrower, more reversible R-loop landscape that rejects internal mismatches more stringently prior to cleavage locking.

### B. Mismatch Kinetic Rejection Ratio and Seed-Barrier Asymmetry
Why does a single mismatch at PAM-proximal seed position $m = 3$ disrupt targeting far more severely than an identical thermodynamic penalty $\delta g_{\text{mm}}$ at PAM-distal position $m = 18$? Treating R-loop zipping as a biased 1D random walk with absorbing unbinding at $k = 0$ and irreversible conformational locking at $k = N$, the first-passage splitting probability $\Phi_{\text{lock}}$ of reaching $k = N$ before collapsing back to $k = 0$ (for equal forward hopping rates $k_f$) obeys the exact Kramer–Markov discrete barrier sum:

$$\Phi_{\text{lock}} = \left[1 + \sum_{k=1}^{N} \exp\!\left(\frac{\Delta G(k) - \Delta G_{\text{PAM}}}{RT}\right)\right]^{-1}.$$

Notice the **cumulative position asymmetry**: a PAM-proximal mismatch at $m = 3$ raises $\Delta G(k)$ for **all** $k \ge 3$ while the duplex is still near the initial energy peak ($\Delta G(k) \approx \Delta G_{\text{PAM}}$), exponentially inflating the denominator and forcing rapid R-loop collapse ($k_{\text{unbind}} \uparrow$). By contrast, a PAM-distal mismatch at $m = 18$ occurs only after $17$ favorable hybrid pairs have pulled $\Delta G(k)$ deep below $\Delta G_{\text{PAM}}$, contributing little to the barrier sum—though it can still inhibit final HNH conformational docking ($k_{\text{cleave}} \downarrow$).

Once locked, irreversible cleavage ($k_{\text{cleave}}$) competes directly against R-loop collapse ($k_{\text{unbind}}$), yielding single-encounter cleavage probability $P_{\text{cleave}} = \frac{k_{\text{cleave}}}{k_{\text{cleave}} + k_{\text{unbind}}}$ and **mismatch kinetic rejection ratio**:

$$R_{\text{kin}} = \frac{P_{\text{cleave,on}}}{P_{\text{cleave,off}}} = \frac{k_{\text{cleave,on}}}{k_{\text{cleave,off}}}\cdot\frac{k_{\text{cleave,off}} + k_{\text{unbind,off}}}{k_{\text{cleave,on}} + k_{\text{unbind,on}}}.$$

On cognate targets where $k_{\text{unbind,on}} \ll k_{\text{cleave,on}}$, $P_{\text{cleave,on}} \approx 1$ (association-limited); engineered high-fidelity Cas9 variants deliberately reduce $k_{\text{cleave}}$ or elevate $k_{\text{unbind}}$ so mismatches fall off before cleavage commits.

### C. Genome-Wide Off-Target Binding Partition Function and Selectivity Collapse
Consider a genome containing $1$ on-target locus ($K_{d,0}$) and $M_j$ off-target loci across mismatch classes $j = 1, \dots, J$ ($K_{d,j} = K_{d,0} e^{\Delta\Delta G_j / RT}$). At free Cas–sgRNA concentration $C$, occupancy of any site $j$ is $\theta_j(C) = \frac{C}{K_{d,j} + C}$ (residual CRISPRi transcription $f_{\text{tx},j} = 1 - \theta_j = \frac{1}{1 + C/K_{d,j}}$), while total effector conservation obeys:

$$C_{\text{tot}} = C + \frac{C}{K_{d,0} + C} + \sum_{j=1}^{J} \frac{M_j C}{K_{d,j} + C}.$$

Even when $C$ is fixed, dividing on-target occupancy by an off-target site's occupancy exposes **concentration-driven selectivity collapse**:

$$S_{\text{eff}}(C) = \frac{\theta_{\text{on}}(C)}{\theta_{\text{off}}(C)} = \frac{K_d(\text{off}) + C}{K_{d,0} + C}.$$

In the dilute limit ($C \ll K_{d,0}$), $S_{\text{eff}} \to K_d(\text{off})/K_{d,0} = S_{\text{off}}$ achieves full thermodynamic discrimination; in the saturated limit ($C \gg K_d(\text{off})$), $S_{\text{eff}} \to 1$, erasing specificity completely as both target and off-target sites saturate. Conversely, when genomic multiplicity $\sum_j M_j / K_{d,j}$ is large across thousands of near-cognate decoys, those off-target sites act as a competitive thermodynamic sponge that depresses free $C$ well below $C_{\text{tot}}$, slowing on-target search kinetics.

## 3. Worked Example: Specificity Collapse and Kinetic Cleavage Competition

Consider synthetic targeting model `SynthGuide-12A` at $T = 310\text{ K}$ ($RT = 0.616\text{ kcal/mol}$) with $K_{d,0} = 0.500\text{ nM}$ and a seed mismatch penalty $\Delta\Delta G_{\text{mm}} = 2.40\text{ kcal/mol}$.

1. **Intrinsic thermodynamic specificity:**
   $$S_{\text{off}} = \exp\!\left(\frac{2.40}{0.616}\right) = 49.21, \qquad K_d(\text{off}) = 0.500 \times 49.21 = 24.605\text{ nM}.$$
2. **Concentration-dependent CRISPRi selectivity collapse:**
   - At $C = 5.00\text{ nM}$: $f_{\text{tx,on}} = 1 / (1 + 5.00/0.500) = 0.0909$ ($\theta_{\text{on}} = 0.9091$) and $f_{\text{tx,off}} = 1 / (1 + 5.00/24.605) = 0.8311$ ($\theta_{\text{off}} = 0.1689$), dropping effective selectivity to $S_{\text{eff}}(5.00) = (24.605 + 5.00)/(0.500 + 5.00) = 5.383$ ($9.1\times$ lower than $S_{\text{off}}$).
   - At $C = 100.0\text{ nM}$: $f_{\text{tx,on}} = 0.00498$, while off-target expression collapses to $f_{\text{tx,off}} = 1 / (1 + 100.0/24.605) = 0.1974$ ($80.3\%$ unintended repression) and $S_{\text{eff}}(100.0) = 124.605/100.50 = 1.240$.
3. **Kinetic cleavage rejection ratio:** With on-target $k_{\text{cleave,on}} = 1.00\text{ s}^{-1}$, $k_{\text{unbind,on}} = 0.020\text{ s}^{-1}$ ($P_{\text{cleave,on}} = 1.00/1.02 = 0.9804$) and off-target $k_{\text{cleave,off}} = 0.200\text{ s}^{-1}$, $k_{\text{unbind,off}} = 10.0\text{ s}^{-1}$ ($P_{\text{cleave,off}} = 0.200/10.20 = 0.01961$):
   $$R_{\text{kin}} = \frac{0.9804}{0.01961} = 50.0.$$

## 4. Quantitative Scaling & Regime Comparison Table

| CRISPR-Cas Targeting Regime | Controlling Parameter / Criterion | Scaling Law | Specificity & Perturbation Outcome |
| --- | --- | --- | --- |
| Dilute equilibrium CRISPRi | $C \ll K_{d,0} < K_d(\text{off})$ | $S_{\text{eff}} \to S_{\text{off}} = e^{\Delta\Delta G_{\text{mm}}/RT}$ | Maximum thermodynamic discrimination but weak on-target knockdown |
| Optimal CRISPRi window | $K_{d,0} \ll C \ll K_d(\text{off})$ | $f_{\text{tx,on}} \approx K_{d,0}/C \ll 1$, $f_{\text{tx,off}} \approx 1$ | Strong on-target silencing with modest off-target occupancy |
| Overexpressed saturated regime | $C \gg K_d(\text{off})$ | $S_{\text{eff}} = \frac{K_d(\text{off}) + C}{K_{d,0} + C} \to 1$ | Severe off-target silencing erodes thermodynamic mismatch gap |
| PAM-proximal seed mismatch | Position $m \in [1, 8]$ | Early barrier inflates $\sum e^{(\Delta G(k)-\Delta G_{\text{PAM}})/RT}$ | Rapid R-loop collapse ($k_{\text{unbind}} \gg k_{\text{cleave}}$) blocks binding |
| PAM-distal mismatch | Position $m \in [15, 20]$ | Small effect on $K_d$, slows HNH docking | Retains strong dCas9 binding while suppressing active Cas9 cleavage |
| Active Cas9 long exposure | Integration time $t \gg (k_{\text{on}} C P_{\text{cleave,off}})^{-1}$ | Cumulative cut $1 - e^{-k_{\text{eff}} t} \to 1$ | Prolonged Cas9 expression erodes kinetic specificity over time |

## 5. Model Breakdown & Experimental Confounders

1D R-loop landscapes and two-state equilibrium binding break down under four experimental confounders:

1. **Chromatin nucleosome occlusion and local DNA supercoiling:** Nucleosome wrapping sharply reduces effective Cas9 association $k_{\text{on}}$ at buried PAMs, whereas negative supercoiling mechanically lowers the R-loop unwinding barrier and can rescue mismatched off-target invasion.
2. **Non-additive mismatch epistasis and RNA/DNA bulges:** Neighboring mismatches disrupt base-stacking cooperatively beyond additive $\sum \delta g_{\text{mm}}(i)$, while $1\text{–}2\text{ nt}$ bulge formation lets Cas9 skip a mismatch and regain downstream base-pairing stability.
3. **Time-integrated cleavage accumulation:** Because DNA cleavage is irreversible, even a $50\times$ kinetic rejection ratio $R_{\text{kin}}$ yields high cumulative off-target cleavage if active Cas9 remains expressed far longer than the on-target saturation timescale.
4. **Strict non-clinical and non-operational scope boundaries:** This lesson treats CRISPR-Cas strictly as a physical protein–nucleic acid targeting model; **human therapeutic dosing, clinical gene-editing translation, clinical trial endpoints, FDA/EMA regulatory approval pathways, delivery formulations, and wet-lab sgRNA synthesis or transfection recipes are explicitly excluded.**
