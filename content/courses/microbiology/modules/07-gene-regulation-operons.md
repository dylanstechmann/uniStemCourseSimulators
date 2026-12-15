# Prokaryotic Gene Regulation, Operon Thermodynamics, and Two-Component Signaling

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Transcriptional Operon Logic and Two-Component Phosphorelays

Bacteria coordinate gene expression across rapidly shifting environments using single-promoter polycistronic operons, alternative sigma ($\sigma$) factors, global second-messenger alarmones (cAMP, ppGpp), and membrane-bound two-component systems. Classic transcriptional circuits fall into distinct regulatory motifs:
- **Negative inducible control (e.g., *lac* operon):** A repressor binds the operator to block RNA polymerase until a small-molecule inducer (allolactose) binds the repressor, lowering its DNA affinity and derepressing transcription. Simultaneously, glucose depletion raises cAMP, enabling CRP-cAMP positive activation.
- **Negative repressible control (e.g., *trp* operon):** An aporepressor cannot bind the operator alone until an abundant corepressor (tryptophan) binds and triggers operator repression, supplemented by transcriptional attenuation via ribosome stalling across upstream leader codons.
- **Two-component signaling:** A membrane sensor histidine kinase autophosphorylates at a conserved histidine upon extracellular stimulus and transfers the phosphoryl group to an aspartate residue on a cytoplasmic response regulator, modulating DNA binding.

## 2. Thermodynamic Occupancy, Hill Repression, and Sensitivity Ratios

Under equilibrium statistical mechanics, a repressor $R$ binding a single operator site with dissociation constant $K_d$ occupies the operator with fractional probability $p_{\text{bound}} = \frac{[R]/K_d}{1 + [R]/K_d}$, leaving the unbound fractional transcription activity $f([R]) = \frac{1}{1 + [R]/K_d}$. Cooperative binding across multiple sites or oligomeric repressor states with Hill coefficient $n$ sharpens the transition:

$$f([R]) = \frac{1}{1 + ([R]/K_d)^n}.$$

To quantify switch sharpness, define the stimulus ratio $S_{90}/S_{10}$ spanning $10\%$ to $90\%$ of maximal response. Setting $f = 0.90$ and $f = 0.10$ gives $([R]_{10}/K_d)^n = 9$ and $([R]_{90}/K_d)^n = 1/9$, so:

$$\frac{S_{90}}{S_{10}} = 81^{1/n}.$$

A non-cooperative Michaelis/Langmuir switch ($n = 1$) requires an $81$-fold change in regulator concentration to swing from $10\%$ to $90\%$ activity, whereas cooperative binding ($n = 3$) compresses that dynamic range to $81^{1/3} = 4.33$-fold.

## 3. Steady-State Protein Accumulation and Dilution Limits

Even when transcription turns off instantaneously, stable bacterial proteins persist because intracellular dilution by exponential cell division ($\mu$) dominates over active proteolysis ($\gamma_{\text{deg}}$). Modeling protein concentration $P(t)$ with synthesis rate $\alpha$ ($\text{nM/h}$) and total clearance $\gamma = \mu + \gamma_{\text{deg}}$ ($\text{h}^{-1}$):

$$\frac{dP}{dt} = \alpha - \gamma\,P, \qquad P^* = \frac{\alpha}{\gamma}, \qquad t_{1/2,\text{protein}} = \frac{\ln 2}{\gamma}.$$

Consequently, response time to transcriptional shutoff is bounded by the cell's generation time unless targeted protease degradation (e.g., ClpXP tagging) elevates $\gamma_{\text{deg}} \gg \mu$.

## 4. Worked Example: Cooperative Repression and Steady-State Protein Level

Suppose a synthetic promoter exhibits maximal unrepressed expression at $1.00$ relative units, repressed by a tetrameric regulator with Hill coefficient $n = 2$ and $K_d = 15.0\text{ nM}$:

1. **Fractional transcription at $[R] = 45.0\text{ nM}$:**
   $$f([R]) = \frac{1}{1 + (45.0 / 15.0)^2} = \frac{1}{1 + 9} = 0.100.$$
2. **Switch dynamic range:** For $n = 2$, $S_{90}/S_{10} = 81^{1/2} = 9.00$.
3. **Steady-state protein level:** If activated transcription drives synthesis $\alpha = 24.0\text{ nM/h}$ while cell growth $\mu = 0.650\text{ h}^{-1}$ and degradation $\gamma_{\text{deg}} = 0.150\text{ h}^{-1}$ sum to $\gamma = 0.800\text{ h}^{-1}$, steady-state protein concentration reaches $P^* = 24.0 / 0.800 = 30.0\text{ nM}$.

## 5. Model Assumptions and Scope Boundaries

Equilibrium Hill curves neglect stochastic transcriptional bursting at low copy numbers, RNA polymerase sequestration, and finite promoter-clearance delays. All regulatory parameters are synthetic conceptual values; genetic circuit wet-lab assembly, engineered organism release, and clinical therapeutic gene regulation are excluded.
