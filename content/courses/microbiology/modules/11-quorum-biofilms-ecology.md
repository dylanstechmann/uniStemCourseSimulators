# Quorum Sensing, Biofilm Reaction-Diffusion, and Resource Competition

**Course:** Microbiology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab pathogen-culturing claims.

## 1. Autoinducer Accumulation and Quorum-Sensing Thresholds

Bacteria coordinate collective behaviors—such as bioluminescence, matrix polysaccharide secretion, and competence—by secreting diffusible autoinducers (acyl-homoserine lactones in Gram-negatives, oligopeptides in Gram-positives). In a well-mixed volume of cell concentration $X$ ($\text{cells/L}$) where each cell secretes autoinducer at constant rate $k_p$ ($\text{mol}/(\text{cell}\cdot\text{h})$) and external dilution plus chemical degradation removes signal with first-order rate constant $\gamma_A$ ($\text{h}^{-1}$):

$$\frac{d[A]}{dt} = k_p\,X - \gamma_A\,[A], \qquad [A]^* = \frac{k_p\,X}{\gamma_A}.$$

When $[A]^*$ exceeds the receptor binding threshold $K_d$, positive feedback (e.g., LuxI/LuxR autoinduction) locks the population into an activated collective state. Because $\gamma_A$ increases sharply under high convective flushing or alkaline lactonolysis, both population density and mass-transfer confinement ("diffusion sensing") govern activation.

## 2. Biofilm Reaction-Diffusion and Critical Penetration Depth

Within surface-attached biofilms, cells embedded in extracellular polymeric substances (EPS) consume diffusing solutes (such as oxygen or glucose) faster than Fickian diffusion can replenish deep layers. For a planar biofilm of thickness $L_b$ exposed to bulk surface concentration $S_0$ ($\text{kg/m}^3$), with effective diffusivity $D_e$ ($\text{m}^2/\text{s}$) and constant zero-order volumetric consumption $R_v = q_{\max}\,X_f$ ($\text{kg}/(\text{m}^3\cdot\text{s})$), steady-state 1D diffusion-reaction reads:

$$D_e\,\frac{d^2 S}{dz^2} = R_v, \qquad S(0) = S_0, \qquad \left.\frac{dS}{dz}\right|_{z = L_b} = 0.$$

Solving gives the parabolic concentration profile $S(z) = S_0 - \frac{R_v}{D_e}\!\left(L_b z - \frac{z^2}{2}\right)$. Setting $S(L_{\text{crit}}) = 0$ at $z = L_{\text{crit}}$ defines the **critical penetration depth** beyond which the substrate vanishes completely:

$$L_{\text{crit}} = \sqrt{\frac{2\,D_e\,S_0}{q_{\max}\,X_f}} \quad [\text{m}].$$

When actual biofilm thickness $L_b > L_{\text{crit}}$, interior layers become starved/anoxic, entering slow-growing dormant physiological states that tolerate antimicrobials requiring active division or aerobic electron transport—purely via transport limitation and metabolic arrest without genetic resistance mutations.

## 3. Chemostat Resource Competition and Tilman's $R^*$ Rule

When two microbial populations compete in a well-mixed chemostat for a single growth-limiting nutrient at fixed dilution rate $D$, each species $i$ requires a break-even substrate concentration $R^*_i = S^*_i(D) = \frac{K_{s,i}\,D}{\mu_{\max,i} - D}$ to match washout. Whichever species achieves the strictly lower break-even concentration ($R^*_B < R^*_A$) draws the reactor substrate down to $R^*_B$, forcing $\mu_A(R^*_B) < D$ and competitively excluding Species A at steady state.

## 4. Worked Example: Biofilm Penetration and $R^*$ Exclusion

Consider a synthetic aerobic biofilm with $D_e = 8.00 \times 10^{-10}\text{ m}^2/\text{s}$, surface oxygen concentration $S_0 = 8.00 \times 10^{-3}\text{ kg/m}^3$, and volumetric uptake $q_{\max} X_f = 4.00 \times 10^{-3}\text{ kg}/(\text{m}^3\cdot\text{s})$:

1. **Critical oxygen penetration depth:**
   $$L_{\text{crit}} = \sqrt{\frac{2 \times 8.00 \times 10^{-10} \times 8.00 \times 10^{-3}}{4.00 \times 10^{-3}}} = \sqrt{3.20 \times 10^{-9}} = 5.657 \times 10^{-5}\text{ m} = 56.6\ \mu\text{m}.$$
   A $150\ \mu\text{m}$ biofilm will therefore maintain an anoxic core below $56.6\ \mu\text{m}$.
2. **Chemostat $R^*$ competition at $D = 0.250\text{ h}^{-1}$:** Strain 1 ($\mu_{\max}=0.750\text{ h}^{-1}, K_s=0.080\text{ g/L}$) has $R^*_1 = \frac{0.080 \times 0.250}{0.500} = 0.0400\text{ g/L}$, while Strain 2 ($\mu_{\max}=0.500\text{ h}^{-1}, K_s=0.025\text{ g/L}$) has $R^*_2 = \frac{0.025 \times 0.250}{0.250} = 0.0250\text{ g/L}$, so Strain 2 wins at $D = 0.250\text{ h}^{-1}$ despite its lower $\mu_{\max}$.

## 5. Model Assumptions and Scope Boundaries

Zero-order penetration profiles ignore Monod transition zones near $S \sim K_s$, boundary-layer mass-transfer resistance above the biofilm, and heterogeneous water channels; $R^*$ exclusion assumes homogeneous mixing without cross-feeding or wall attachment. All numbers are synthetic instructional constructs with no clinical implant-infection or patient-treatment claims.
