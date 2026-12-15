# Genome Perturbation and CRISPR-Cas Targeting Thermodynamics (Non-Clinical Mechanistic Model)

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with strictly non-clinical mechanistic boundaries.

## 1. Physical Mechanism of RNA-Guided DNA Targeting

Class 2 CRISPR-Cas effectors (such as SpCas9 or catalytically inactive dCas9 used in CRISPR interference) locate target DNA sites through a two-stage biophysical mechanism rather than exhaustive base-pair melting:
1. **3D/1D facilitated diffusion and PAM interrogation:** The Cas–sgRNA ribonucleoprotein scans duplex DNA transiently for a short **Protospacer Adjacent Motif (PAM)**—for example, $5'\text{-NGG-3'}$ for canonical SpCas9—stabilized by arginine side-chain hydrogen bonds in the PAM-interacting domain.
2. **Directional R-loop propagation:** PAM recognition locally distorts the DNA duplex, initiating directional strand invasion of the $20\text{ nt}$ RNA spacer from the PAM-proximal **seed region** ($+1$ to $+8/10$) toward the PAM-distal end ($+11$ to $+20$), displacing the non-target DNA strand as a single-stranded R-loop.

In **CRISPRi (dCas9)**, a stable R-loop sterically blocks RNA polymerase initiation or elongation without introducing double-strand breaks. In **active Cas9**, full R-loop extension triggers conformational docking of the HNH and RuvC nuclease domains to cleave target and non-target strands.

## 2. R-Loop Hybridization Energetics and Mismatch Specificity

Why do PAM-proximal seed mismatches abolish targeting far more strongly than PAM-distal mismatches? Model directional R-loop formation across $L = 20$ base pairs as a sequential free-energy landscape $\Delta G(j)$ as a function of R-loop length $j = 0, \dots, 20$:

$$\Delta G(j) = \Delta G_{\text{PAM}} + \sum_{i=1}^{j} \left(\Delta g_{\text{RNA:DNA}}(i) - \Delta g_{\text{DNA:DNA}}(i) + \delta g_{\text{mm}}(i)\right),$$

where $\Delta g_{\text{RNA:DNA}} - \Delta g_{\text{DNA:DNA}}$ is the local RNA:DNA vs. DNA:DNA pairing free-energy step (plus protein stabilization) and $\delta g_{\text{mm}}(i) > 0$ is the mismatch penalty at position $i$.

In a **two-state equilibrium dissociation approximation**, introducing $m$ mismatches with cumulative thermodynamic penalty $\Delta\Delta G_{\text{mm}} = \sum_{i \in \text{mm}} \delta g_{\text{mm}}(i) > 0$ raises the apparent dissociation constant exponentially relative to the on-target $K_{d,0}$:

$$K_d(\text{off}) = K_{d,0} \exp\!\left(\frac{\Delta\Delta G_{\text{mm}}}{RT}\right), \qquad S_{\text{off}} = \frac{K_d(\text{off})}{K_{d,0}} = \exp\!\left(\frac{\Delta\Delta G_{\text{mm}}}{RT}\right).$$

At physiological $T = 310\text{ K}$ ($RT = 0.616\text{ kcal/mol}$), a mismatch penalty of $\Delta\Delta G_{\text{mm}} = 2.80\text{ kcal/mol}$ weakens binding affinity by $S_{\text{off}} = \exp(2.80 / 0.616) = 94.2\times$. For CRISPRi transcriptional repression at dCas9 concentration $C$, promoter block occupancy $\theta_{\text{block}}$ and residual fractional transcription $f_{\text{tx}} = 1 - \theta_{\text{block}}$ follow:

$$f_{\text{tx}} = \frac{1}{1 + C / K_d} = \frac{1}{1 + \frac{C}{K_{d,0}} \exp\!\left(-\frac{\Delta\Delta G_{\text{mm}}}{RT}\right)}.$$

Notice the **concentration saturation hazard**: if $C \gg K_d(\text{off})$ (overexpressing Cas9/dCas9), even a $94\times$ weaker off-target site still achieves substantial occupancy ($\theta_{\text{block}} \to 1$), eroding practical specificity!

## 3. Kinetic Competition: Cleavage vs. R-Loop Unbinding (Kinetic Proofreading)

Active Cas9 cleavage specificity depends not merely on equilibrium $K_d$, but on **kinetic competition** between irreversible HNH/RuvC cleavage (rate $k_{\text{cleave}}$) and R-loop collapse/unbinding (rate $k_{\text{unbind}}$):

$$P_{\text{cleave}} = \frac{k_{\text{cleave}}}{k_{\text{cleave}} + k_{\text{unbind}}}.$$

- On a **cognate on-target site**, $k_{\text{unbind}} \ll k_{\text{cleave}}$, so $P_{\text{cleave}} \approx 1$ (**diffusion/association-limited**—cleavage occurs on almost every productive PAM-to-R-loop encounter, masking small thermodynamic differences!).
- On a **mismatched off-target site**, R-loop destabilization increases $k_{\text{unbind}} \gg k_{\text{cleave}}$, dropping $P_{\text{cleave}} \approx k_{\text{cleave}} / k_{\text{unbind}}$. Moreover, engineered high-fidelity Cas9 variants work primarily by slowing HNH docking ($k_{\text{cleave}}$) or weakening non-specific protein–DNA contacts so mismatched R-loops unbind before cleavage locks in.

## 4. Worked Example: CRISPRi Specificity Saturation and Kinetic Cleavage Competition

Consider a synthetic dCas9/Cas9 targeting model `SynthGuide-12A` at $T = 310\text{ K}$ ($RT = 0.616\text{ kcal/mol}$) with on-target $K_{d,0} = 0.500\text{ nM}$ and an off-target site carrying a seed mismatch penalty $\Delta\Delta G_{\text{mm}} = 2.40\text{ kcal/mol}$.

1. **Off-target dissociation constant:**
   $$S_{\text{off}} = \exp\!\left(\frac{2.40}{0.616}\right) = \exp(3.8961) = 49.21, \qquad K_d(\text{off}) = 0.500 \times 49.21 = 24.605\text{ nM}.$$
2. **Concentration-dependent CRISPRi selectivity:**
   - At $C = 5.00\text{ nM}$: on-target residual expression is $f_{\text{tx,on}} = 1 / (1 + 5.00 / 0.500) = 0.0909$ ($90.9\%$ knockdown), while off-target residual expression is $f_{\text{tx,off}} = 1 / (1 + 5.00 / 24.605) = 0.8311$ ($16.9\%$ unintended knockdown).
   - At $C = 100.0\text{ nM}$ ($20\times$ excess): on-target $f_{\text{tx,on}} = 0.00498$, while off-target drops to $f_{\text{tx,off}} = 1 / (1 + 100.0 / 24.605) = 0.1974$ ($80.3\%$ unintended off-target knockdown!).
3. **Kinetic cleavage probability:** Suppose on-target cleavage has $k_{\text{cleave}} = 1.00\text{ s}^{-1}$ and $k_{\text{unbind,on}} = 0.020\text{ s}^{-1}$, giving $P_{\text{cleave,on}} = 1.00 / 1.02 = 0.9804$. If a distal mismatch accelerates unbinding $500\times$ to $k_{\text{unbind,off}} = 10.0\text{ s}^{-1}$ while $k_{\text{cleave}}$ drops to $0.200\text{ s}^{-1}$, then $P_{\text{cleave,off}} = 0.200 / 10.20 = 0.0196$.

## 5. Strict Scope Exclusions and Model Assumptions

Equilibrium $K_d$ and single-barrier kinetic competition simplify a multi-step 20-nt R-loop random walk and ignore chromatin nucleosome occlusion, DNA supercoiling torque, and cellular repair dynamics (NHEJ/HR). This lesson treats CRISPR-Cas strictly as a physical protein–nucleic acid targeting system: **human therapeutic dosing, clinical gene-editing translation, clinical trial outcomes, regulatory approval pathways, delivery formulations, and wet-lab sgRNA synthesis or transfection recipes are explicitly excluded.**
