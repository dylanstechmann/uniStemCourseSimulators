# RNA Therapeutics, Antisense Oligonucleotides, and RNAi / RISC Catalytic Turnover

**Course:** Gene Therapy (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Hybridization Thermodynamics of ASOs and siRNA Guide Strands

Antisense oligonucleotides (ASOs) and small interfering RNAs (siRNAs) silence target transcripts through sequence-specific Watson–Crick base-pairing governed by nearest-neighbor nucleic acid thermodynamics. For duplex formation between a single-stranded oligonucleotide $A$ and complementary target mRNA segment $M$ with standard enthalpy $\Delta H^\circ$ and entropy $\Delta S^\circ$, the standard binding free energy at absolute temperature $T$ (in kelvin) and equilibrium dissociation constant $K_D$ are:

$$\Delta G^\circ(T) = \Delta H^\circ - T\,\Delta S^\circ, \qquad K_D = \exp\!\left(\frac{\Delta G^\circ}{RT}\right) \quad \left(R = 1.987 \times 10^{-3}\text{ kcal}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}\right).$$

For a non-self-complementary duplex at equal total strand concentrations $C_T / 2$ each, the thermodynamic melting temperature $T_m$ (where half of total strands are base-paired) obeys the logarithmic concentration law:

$$T_m = \frac{\Delta H^\circ}{\Delta S^\circ + R\ln(C_T / 4)}.$$

Backbone and ribose sugar modifications—such as $2'$-O-methoxyethyl ($2'$-MOE), $2'$-fluoro, or locked nucleic acid (LNA) bridges—pre-organize the ribose ring into an A-form $3'$-endo pucker, lowering the entropic cost $|\Delta S^\circ|$ of hybridization and sharply raising $T_m$ (lowering $K_D$). However, excessive binding affinity creates a thermodynamic specificity trap: over-stabilized oligonucleotides bind partial off-target sequences despite internal mismatches. Thermodynamic discrimination rests on the mismatch free-energy penalty $\Delta\Delta G_{\text{mm}} = \Delta G_{\text{mm}}^\circ - \Delta G_{\text{perfect}}^\circ > 0$, which shifts the off-target dissociation constant upward by the Boltzmann ratio $\exp(\Delta\Delta G_{\text{mm}}/RT)$.

## 2. Michaelis–Menten RISC Catalytic Turnover vs. Stoichiometric Inhibition

A fundamental mechanistic boundary divides **stoichiometric steric-blocking ASOs** from **catalytic RNAi (Ago2–RISC) and RNase H1 gapmers**:

- **Stoichiometric steric blocker:** Each oligonucleotide neutralizes at most one target mRNA via reversible sequestration $\theta = [A]/([A] + K_D)$ (blocking splicing motifs or ribosome initiation). Deep suppression requires excess intracellular drug $[A]_{\text{tot}} \gtrsim [M]_{\text{tot}} + K_D$.
- **Catalytic RISC / RNase H1 turnover:** Once loaded with an siRNA guide strand at active complex concentration $[E]_T$, Argonaute-2 RISC catalyzes repeated endonucleolytic cleavage with catalytic turnover rate $k_{\text{cat}}$ and Michaelis constant $K_m$. In the unsaturated transcript regime ($[M] \ll K_m$), the effective pseudo-first-order cleavage rate is:

$$k_{\text{cleave}} = \frac{k_{\text{cat}}\,[E]_T}{K_m}.$$

Adding catalytic cleavage to basal transcription $\alpha_m$ and intrinsic mRNA decay $\gamma_m$ gives $\frac{dM}{dt} = \alpha_m - (\gamma_m + k_{\text{cleave}})M$, yielding steady-state target survival relative to untreated baseline $M_0 = \alpha_m / \gamma_m$:

$$\frac{M_{\text{ss}}}{M_0} = \frac{\gamma_m}{\gamma_m + k_{\text{cleave}}}, \qquad \text{Knockdown} = 1 - \frac{M_{\text{ss}}}{M_0} = \frac{k_{\text{cleave}}}{\gamma_m + k_{\text{cleave}}}.$$

Stable transcripts with small $\gamma_m$ achieve deep fractional knockdown at far lower $[E]_T$ than rapidly turning-over transcripts, whereas off-target seed-matched mRNAs compete for free RISC and inflate apparent $K_m$.

## 3. First-Principles Derivation: Hybridization Melting Law, Saturable RISC Cleavage ODE, and Competitive Seed Titration

### 3.1 Nearest-Neighbor Duplex Midpoint and Melting-Temperature Concentration Scaling

Consider bimolecular association $A + M \rightleftharpoons AM$ with association constant $K_a(T) = \frac{[AM]}{[A][M]} = \exp\!\left(-\frac{\Delta G^\circ(T)}{RT}\right)$ (taking standard reference state $C^\circ = 1\text{ M}$). For equal initial strand concentrations $[A]_0 = [M]_0 = C_T / 2$, let $f$ be the fraction of strands in duplex form so $[AM] = f\,(C_T / 2)$ and $[A] = [M] = (1 - f)(C_T / 2)$. Substituting into mass action yields:

$$K_a(T) = \frac{f\,(C_T / 2)}{(1 - f)^2 (C_T / 2)^2} = \frac{2 f}{(1 - f)^2\,C_T}.$$

By definition, $T = T_m$ occurs precisely at $f = 1/2$, where $K_a(T_m) = \frac{1}{(1/4) C_T} = \frac{4}{C_T}$. Taking natural logarithms and applying $\Delta G^\circ(T_m) = \Delta H^\circ - T_m \Delta S^\circ$:

$$-\frac{\Delta H^\circ - T_m \Delta S^\circ}{R T_m} = \ln\!\left(\frac{4}{C_T}\right) = -\ln\!\left(\frac{C_T}{4}\right) \implies \frac{\Delta H^\circ}{T_m} = \Delta S^\circ + R\ln\!\left(\frac{C_T}{4}\right).$$

Inverting yields $T_m = \frac{\Delta H^\circ}{\Delta S^\circ + R\ln(C_T/4)}$ exactly. Differentiating $1/T_m$ with respect to $\ln C_T$ gives the van 't Hoff slope $\frac{d(1/T_m)}{d\ln C_T} = \frac{R}{\Delta H^\circ} < 0$, confirming that raising strand concentration always elevates $T_m$ (because $\Delta H^\circ < 0$ for exothermic duplex formation). Similarly, comparing a mismatched duplex ($\Delta G_{\text{mm}}^\circ = \Delta G_{\text{perf}}^\circ + \Delta\Delta G_{\text{mm}}$) against the perfect match at fixed temperature $T$ proves:

$$\frac{K_{D,\text{mm}}}{K_{D,\text{perf}}} = \exp\!\left(\frac{\Delta G_{\text{mm}}^\circ - \Delta G_{\text{perf}}^\circ}{RT}\right) = \exp\!\left(\frac{\Delta\Delta G_{\text{mm}}}{RT}\right).$$

### 3.2 Exact Saturable Michaelis–Menten RISC Cleavage ODE and Knockdown Ceiling

Now relax the unsaturated assumption $[M] \ll K_m$ to analyze high-abundance target mRNAs. Let active RISC complex concentration be $[R_{\text{free}}] + [RM] = [E]_T$, binding target $M$ with association rate $k_1$, dissociation rate $k_{-1}$, and catalytic cleavage/release rate $k_{\text{cat}}$. Under Briggs–Haldane quasi-steady state for the RISC–mRNA intermediate ($\frac{d[RM]}{dt} = k_1 [R_{\text{free}}] M - (k_{-1} + k_{\text{cat}})[RM] = 0$), defining $K_m = (k_{-1} + k_{\text{cat}})/k_1$ and $V_{\max} = k_{\text{cat}}[E]_T$ gives $[RM] = [E]_T \frac{M}{K_m + M}$. Substituting catalytic cleavage velocity $v_{\text{cleave}} = k_{\text{cat}}[RM]$ into the target mRNA conservation equation produces the full nonlinear ODE:

$$\frac{dM}{dt} = \alpha_m - \gamma_m M - \frac{k_{\text{cat}}[E]_T\,M}{K_m + M} = \alpha_m - \left(\gamma_m + \frac{V_{\max}}{K_m + M}\right)M.$$

Setting $\frac{dM}{dt} = 0$ and multiplying by $(K_m + M_{\text{ss}})$ yields an exact quadratic with unique positive root ($\Delta > 0$):

$$\gamma_m M_{\text{ss}}^2 + \left(\gamma_m K_m + V_{\max} - \alpha_m\right)M_{\text{ss}} - \alpha_m K_m = 0,$$

$$M_{\text{ss}} = \frac{\alpha_m - V_{\max} - \gamma_m K_m + \sqrt{\left(\gamma_m K_m + V_{\max} - \alpha_m\right)^2 + 4\gamma_m \alpha_m K_m}}{2\gamma_m}.$$

Two regimes define the knockdown ceiling: (1) in the **unsaturated limit** ($M_0 = \alpha_m/\gamma_m \ll K_m$), $\text{KD} \approx k_{\text{cleave}}/(\gamma_m + k_{\text{cleave}})$ independently of $M_0$; (2) in the **saturated escape limit** ($M_0 \gg K_m$, $\alpha_m > V_{\max}$), cleavage caps at $V_{\max}$, leaving $M_{\text{ss}} \approx M_0 - V_{\max}/\gamma_m$ and fractional knockdown $\text{KD}_{\text{sat}} \approx V_{\max}/\alpha_m = k_{\text{cat}}[E]_T/\alpha_m$. Once synthesis outstrips $V_{\max}$, transcripts escape silencing despite large linear $k_{\text{cleave}}/\gamma_m$.

### 3.3 Competitive Off-Target Seed Titration and Catalytic Amplification Factor

Inside the cytoplasm, $J$ abundant off-target transcripts $M_{\text{off},j}$ sharing complementarity to nucleotides $2\text{–}8$ (the siRNA seed region) reversibly bind free RISC with dissociation constants $K_{m,\text{off},j}$ without undergoing rapid endonucleolytic cleavage. Enzyme conservation expands to:

$$[E]_T = [R_{\text{free}}]\left(1 + \frac{M}{K_m} + \sum_{j=1}^J \frac{M_{\text{off},j}}{K_{m,\text{off},j}}\right) = [R_{\text{free}}]\left(\Omega + \frac{M}{K_m}\right), \qquad \Omega = 1 + \sum_{j=1}^J \frac{M_{\text{off},j}}{K_{m,\text{off},j}}.$$

Solving for $[RM] = [E]_T \frac{M}{\Omega K_m + M}$ proves that off-target sponges leave $V_{\max}$ unchanged while inflating apparent $K_{m,\text{app}} = \Omega K_m$ and cutting $k_{\text{cleave,app}} = k_{\text{cleave}}/\Omega$. For $50\%$ suppression of a high-copy target ($M_0 \gg K_m, K_D$), stoichiometric blockers require $[A]_{\text{tot}} \approx \frac{1}{2}M_0$, whereas catalytic RISC requires $[E]_T \approx \frac{\gamma_m}{2 k_{\text{cat}}} M_0$—a substoichiometric potency gain of order $k_{\text{cat}}/\gamma_m \gg 1$.

## 4. Worked Example: Duplex Specificity, Unsaturated vs. Saturated RISC Steady State, and Seed Competition

Consider a synthetic $20$-mer RNA duplex ($\Delta H^\circ = -152.0\text{ kcal/mol}$, $\Delta S^\circ = -0.415\text{ kcal/(mol}\cdot\text{K)}$) at $T = 310.15\text{ K}$ ($37^\circ\text{C}$), paired with two kinetic models of Ago2–RISC cleavage.

1. **Free energy and single-mismatch $K_D$ shift:**
   $$\Delta G^\circ(310.15\text{ K}) = -152.0 - 310.15(-0.415) = -23.29\text{ kcal/mol}.$$
   A seed mismatch with $\Delta\Delta G_{\text{mm}} = +2.60\text{ kcal/mol}$ raises $K_D$ by:
   $$\frac{K_{D,\text{mm}}}{K_{D,\text{perf}}} = \exp\!\left(\frac{2.60}{1.987 \times 10^{-3} \times 310.15}\right) = e^{4.219} = 67.97\text{-fold}.$$
2. **Unsaturated RISC knockdown and seed competition:** At $[E]_T = 0.80\text{ nM}$, $k_{\text{cat}} = 1.50\text{ min}^{-1}$, $K_m = 12.0\text{ nM}$, and $\gamma_m = 0.025\text{ min}^{-1}$:
   $$k_{\text{cleave}} = \frac{1.50 \times 0.80}{12.0} = 0.100\text{ min}^{-1}, \qquad \frac{M_{\text{ss}}}{M_0} = \frac{0.025}{0.025 + 0.100} = 0.200\quad (80.0\%\text{ knockdown}).$$
   Introducing off-target seed competitors with $\sum_j [M_{\text{off},j}]/K_{m,\text{off},j} = 1.50$ gives $\Omega = 2.50$, cutting $k_{\text{cleave,app}}$ to $0.040\text{ min}^{-1}$ and dropping knockdown to $0.040 / (0.025 + 0.040) = 61.5\%$.
3. **Saturated high-abundance transcript escape:** Now evaluate a highly expressed target with $\alpha_m = 2.40\text{ nM/min}$, $\gamma_m = 0.040\text{ min}^{-1}$ (baseline $M_0 = 60.0\text{ nM}$), $V_{\max} = 1.80\text{ nM/min}$, and $K_m = 10.0\text{ nM}$.
   - The naive unsaturated approximation predicts $k_{\text{cleave}} = 1.80 / 10.0 = 0.180\text{ min}^{-1}$ and $M_{\text{ss,lin}} = 60.0 \times 0.040 / 0.220 = 10.91\text{ nM}$ ($81.8\%$ knockdown).
   - Solving the exact quadratic $0.040\,M_{\text{ss}}^2 + (0.40 + 1.80 - 2.40)M_{\text{ss}} - 24.0 = 0 \implies 0.040\,M_{\text{ss}}^2 - 0.20\,M_{\text{ss}} - 24.0 = 0$ yields:
     $$M_{\text{ss}} = \frac{0.20 + \sqrt{0.04 + 3.84}}{0.080} = \frac{0.20 + 1.9698}{0.080} = 27.12\text{ nM}\quad (54.8\%\text{ knockdown}).$$
   RISC saturation cuts real silencing efficiency by $27.0$ percentage points relative to the linear estimate!

## 5. Quantitative Scaling & Regime Comparison Table

| RNA Silencing Regime | Controlling Criterion | Governing Scaling Law | Knockdown & Specificity Behavior |
| --- | --- | --- | --- |
| Stoichiometric steric blocker | $1:1$ reversible occupancy | $\theta = [A]/([A] + K_D)$ | Requires $[A] \gtrsim M_0 + K_D$; no enzymatic amplification |
| Unsaturated catalytic RISC | $M_0 \ll K_m$, $\Omega \approx 1$ | $\text{KD} = \frac{k_{\text{cleave}}}{\gamma_m + k_{\text{cleave}}}$ | Potent substoichiometric silencing; slow-turnover mRNAs silenced most easily |
| Saturated high-abundance RISC | $M_0 \gg K_m$, $\alpha_m > V_{\max}$ | $\text{KD} \approx V_{\max} / \alpha_m$ | Enzymatic bottleneck limits knockdown regardless of $k_{\text{cleave}}/\gamma_m$ |
| Seed-sponge off-target load | $\Omega = 1 + \sum [M_{\text{off},j}]/K_{m,\text{off},j} \gg 1$ | $K_{m,\text{app}} = \Omega K_m$, $k_{\text{cleave,app}} = k_{\text{cleave}}/\Omega$ | Competitive titration reduces on-target potency and induces miRNA-like repression |
| High-affinity modification trap | Very negative $\Delta G^\circ$, $K_{D,\text{mm}} \ll [A]$ | $K_{D,\text{mm}}/K_{D,\text{perf}} = e^{\Delta\Delta G_{\text{mm}}/RT}$ | Over-stabilization saturates mismatched sites and slows product release ($k_{\text{cat}}$ drop) |
| Rapid-turnover target mRNA | $\gamma_m \gg k_{\text{cleave}}$ | $\text{KD} \approx k_{\text{cleave}}/\gamma_m \ll 1$ | Fast basal clearance masks catalytic degradation; demands higher $[E]_T$ |

## 6. Model Breakdown & Experimental Confounders

Two-state nearest-neighbor thermodynamics and single-substrate Michaelis–Menten kinetics break down under four experimental confounders:

1. **Target mRNA secondary structure and RBP masking:** Intramolecular stem-loops and RNA-binding proteins impose an unfolding penalty $\Delta G_{\text{open}} > 0$ that weakens effective accessibility by $\exp(\Delta G_{\text{open}}/RT)$, causing two siRNAs with identical duplex $\Delta G^\circ$ to differ by orders of magnitude in cellular potency.
2. **Product-release inhibition at excessive affinity:** When $2'$-modifications make the guide–cleaved-fragment hybrid too stable, cleaved $5'$ and $3'$ mRNA fragments dissociate slowly, turning $k_{\text{cat}}$ from chemistry-limited into product-release-limited and collapsing catalytic turnover.
3. **Endogenous Ago2 loading competition and miRNA perturbation:** High exogenous siRNA concentrations saturate the finite cellular pool of Ago2 protein, displacing endogenous microRNAs and invalidating constant $[E]_T$ linearity while creating global transcriptome side effects.
4. **Strict non-operational scope boundaries:** All hybridization enthalpies, RISC turnover constants, and steady-state curves are original synthetic teaching exercises; oligonucleotide solid-phase chemical synthesis recipes, clinical RNA pharmacology, FDA/EMA regulatory assessments, and human dosing are strictly excluded.
