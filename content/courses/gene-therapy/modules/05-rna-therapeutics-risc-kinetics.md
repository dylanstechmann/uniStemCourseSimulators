# RNA Therapeutics, Antisense Oligonucleotides, and RNAi / RISC Catalytic Turnover

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Hybridization Thermodynamics of ASOs and siRNA Guide Strands

Antisense oligonucleotides (ASOs) and small interfering RNAs (siRNAs) silence target transcripts through Watson–Crick base-pairing governed by nearest-neighbor hybridization thermodynamics. For a duplex forming between an oligonucleotide $A$ and target mRNA $M$ with enthalpy $\Delta H^\circ$ and entropy $\Delta S^\circ$, the standard binding free energy at temperature $T$ (in kelvin) is:

$$\Delta G^\circ(T) = \Delta H^\circ - T\,\Delta S^\circ, \qquad K_D = \exp\!\left(\frac{\Delta G^\circ}{RT}\right) \quad \left(R = 1.987 \times 10^{-3}\text{ kcal}\cdot\text{mol}^{-1}\cdot\text{K}^{-1}\right).$$

For a non-self-complementary duplex at equal total strand concentrations $C_T/2$ (or excess oligonucleotide $C_{\text{ASO}} \gg C_{\text{mRNA}}$ yielding $f_{\text{bound}} = 1/2$ when $C_{\text{ASO}} = K_D$), the thermodynamic melting temperature $T_m$ (in kelvin) under total concentration $C_T$ is:

$$T_m = \frac{\Delta H^\circ}{\Delta S^\circ + R\ln(C_T / 4)}.$$

Chemical modifications (such as $2'$-O-methoxyethyl or locked nucleic acids) reduce the entropic penalty of pre-organizing the sugar pucker, raising $T_m$ and lowering $K_D$. However, excessively negative $\Delta G^\circ$ also stabilizes off-target partial duplexes bearing single or double mismatches; discrimination relies on the free-energy penalty $\Delta\Delta G_{\text{mm}} = \Delta G_{\text{mm}}^\circ - \Delta G_{\text{perfect}}^\circ > 0$ shifting the mismatch dissociation constant upward by $\exp(\Delta\Delta G_{\text{mm}}/RT)$.

## 2. Michaelis–Menten RISC Catalytic Turnover vs. Stoichiometric Inhibition

A key mechanistic distinction separates **stoichiometric steric-blocking ASOs** from **catalytic RNAi (RISC) and RNase H1 gapmers**:
- **Stoichiometric steric blocker:** One oligonucleotide neutralizes at most one mRNA molecule via reversible binding $\theta = [A]/([A] + K_D)$, requiring $[A] \gtrsim [M]_{\text{tot}} + K_D$ for deep suppression.
- **Catalytic RISC / RNase H1 cleavage:** Once loaded with an siRNA guide strand at active complex concentration $[E]_T$, Ago2-RISC catalyzes multiple rounds of endonucleolytic cleavage with turnover rate $k_{\text{cat}}$ and Michaelis constant $K_m$. In the unsaturated cellular regime ($[M] \ll K_m$), the effective pseudo-first-order cleavage rate is:

$$k_{\text{cleave}} = \frac{k_{\text{cat}}\,[E]_T}{K_m}.$$

Adding catalytic cleavage to intrinsic mRNA synthesis $\alpha_m$ and basal decay $\gamma_m$ yields $\frac{dM}{dt} = \alpha_m - (\gamma_m + k_{\text{cleave}})M$, so steady-state fractional knockdown relative to baseline $M_0 = \alpha_m / \gamma_m$ is:

$$\frac{M_{\text{ss}}}{M_0} = \frac{\gamma_m}{\gamma_m + k_{\text{cleave}}}, \qquad \text{Knockdown} = 1 - \frac{M_{\text{ss}}}{M_0} = \frac{k_{\text{cleave}}}{\gamma_m + k_{\text{cleave}}}.$$

Notice that stable mRNAs with small basal decay $\gamma_m$ achieve deep knockdown at lower $[E]_T$ than rapidly turning-over transcripts, and that competitive binding of off-target seed transcripts $[M_{\text{off}}]$ with $K_{m,\text{off}}$ reduces available RISC by the competitive factor $1 + [M_{\text{off}}]/K_{m,\text{off}}$.

## 3. Worked Example: Hybridization Stability and RISC Knockdown Balance

Consider a synthetic $20$-mer RNA duplex with $\Delta H^\circ = -152.0\text{ kcal/mol}$ and $\Delta S^\circ = -0.415\text{ kcal/(mol}\cdot\text{K)}$ at $T = 310.15\text{ K}$ ($37^\circ\text{C}$), and a separate RISC catalytic model where $[E]_T = 0.80\text{ nM}$, $k_{\text{cat}} = 1.50\text{ min}^{-1}$, $K_m = 12.0\text{ nM}$, and basal mRNA decay $\gamma_m = 0.025\text{ min}^{-1}$ ($t_{1/2} = 27.7\text{ min}$).

1. **Free energy and mismatch shift:**
   $$\Delta G^\circ(310.15\text{ K}) = -152.0 - 310.15(-0.415) = -23.29\text{ kcal/mol}.$$
   If a single seed mismatch introduces $\Delta\Delta G_{\text{mm}} = +2.60\text{ kcal/mol}$, the mismatch $K_D$ increases by:
   $$\frac{K_{D,\text{mm}}}{K_{D,\text{perf}}} = \exp\!\left(\frac{2.60}{1.987 \times 10^{-3} \times 310.15}\right) = e^{4.219} = 67.97\text{-fold}.$$
2. **RISC cleavage rate and fractional knockdown:**
   $$k_{\text{cleave}} = \frac{1.50 \times 0.80}{12.0} = 0.100\text{ min}^{-1}.$$
   $$\frac{M_{\text{ss}}}{M_0} = \frac{0.025}{0.025 + 0.100} = 0.200\quad (80.0\%\text{ knockdown}).$$
   If off-target competitor transcripts satisfy $[M_{\text{off}}]/K_{m,\text{off}} = 1.50$, apparent $K_m$ increases by $2.50\times$ so $k_{\text{cleave,app}} = 0.040\text{ min}^{-1}$ and knockdown falls to $0.040 / (0.025 + 0.040) = 61.5\%$.

## 4. Model Assumptions and Scope Boundaries

Two-state nearest-neighbor thermodynamics neglects target mRNA secondary structure unfolding penalties and protein masking by RNA-binding proteins, while Michaelis–Menten RISC kinetics assumes rapid product release and constant active complex $[E]_T$ without Ago2 saturation. All numerical scenarios are synthetic pedagogical exercises; oligonucleotide manufacturing, chemical synthesis recipes, clinical RNA pharmacology, and human dosing are excluded.
