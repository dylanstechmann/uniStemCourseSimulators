# TCR Signaling, McKeithan Kinetic Proofreading, Thymic Selection, and Co-Stimulation Logic

**Course:** Immunology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. The TCR Specificity Paradox and McKeithan Kinetic Proofreading

A single T cell must detect as few as 1 to 10 agonist peptide-MHC (pMHC) complexes on an antigen-presenting cell amidst a sea of $10^4$ to $10^5$ endogenous self-pMHC complexes whose equilibrium dissociation constants $K_d$ may differ from the agonist by only a factor of 5 to 20. If TCR activation depended solely on equilibrium occupancy $\theta = [L]/([L] + K_d)$, a 10,000-fold excess of weak self-pMHC would completely drown out the rare agonist signal.

In 1995, Timothy McKeithan resolved this paradox through **kinetic proofreading**: upon pMHC engagement, the TCR-CD3 complex does not trigger downstream calcium flux instantaneously. Instead, it must traverse $N$ sequential energy-consuming biochemical steps (e.g., Lck recruitment, ITAM tyrosine phosphorylation across CD3 $\zeta\zeta/\varepsilon\delta\gamma$ chains, ZAP-70 docking, and LAT signalosome assembly), each proceeding at forward rate $k_p$. If the pMHC dissociates at rate $k_{\text{off}}$ at *any* intermediate stage before step $N$ completes, phosphatases rapidly reset the complex to the basal unphosphorylated state.

At each step, the probability of advancing forward rather than unbinding is $k_p / (k_p + k_{\text{off}})$. Across $N$ independent irreversible steps, the completion probability per binding encounter is:

$$\Phi_N(k_{\text{off}}) = \left(\frac{k_p}{k_p + k_{\text{off}}}\right)^N.$$

Comparing an agonist ligand ($k_{\text{off,ag}}$) against a self-peptide ($k_{\text{off,self}} > k_{\text{off,ag}}$) yields the **kinetic proofreading discrimination ratio**:

$$\Phi_{\text{disc}} = \frac{\Phi_N(k_{\text{off,ag}})}{\Phi_N(k_{\text{off,self}})} = \left(\frac{k_p + k_{\text{off,self}}}{k_p + k_{\text{off,ag}}}\right)^N.$$

Even a modest 3-fold difference in $(k_p + k_{\text{off}})$ is amplified to $3^4 = 81$-fold over $N = 4$ steps and $3^6 = 729$-fold over $N = 6$ steps!

## 2. Thymic Positive and Negative Selection Windows

Developing thymocytes undergo stringent two-stage calibration in the thymus based on pMHC dwell time $\tau = 1/k_{\text{off}}$ (or integrated TCR signal):
- **Death by neglect ($\tau < \tau_{\text{pos}}$):** Thymocytes whose rearranged TCR cannot bind any self-pMHC in the thymic cortex above the positive-selection threshold fail to receive survival signals and undergo apoptosis.
- **Negative selection / clonal deletion ($\tau > \tau_{\text{neg}}$):** Thymocytes recognizing self-pMHC (including tissue-restricted antigens driven by AIRE in medullary thymic epithelial cells) too strongly undergo apoptosis or divert into regulatory T-cell lineages.
- **Positive survival window ($\tau_{\text{pos}} \le \tau \le \tau_{\text{neg}}$):** Only clones falling inside a narrow intermediate window survive to populate the periphery—producing an exported repertoire sensitive enough to respond to subtle foreign agonist gains while remaining tolerant of abundant self-peptides.

## 3. Two-Signal Co-Stimulation and Competitive CTLA-4 Checkpointing

Mature naive T cells enforce a second safeguard: **Signal 1** (TCR-pMHC proofreading) without **Signal 2** (CD28 binding B7-1/CD80 or B7-2/CD86 on licensed dendritic cells) induces clonal anergy rather than proliferation. Activated T cells subsequently upregulate **CTLA-4**, a higher-affinity structural homolog of CD28 that competes for the same B7 ligands. In a competitive-occupancy model with effective receptor availability terms $R_{\text{CD28}} = [\text{CD28}]/K_{d,\text{CD28}}$ and $R_{\text{CTLA4}} = [\text{CTLA4}]/K_{d,\text{CTLA4}}$, the fraction of B7 bound by activating CD28 drops whenever CTLA-4 increases or $K_{d,\text{CTLA4}} \ll K_{d,\text{CD28}}$:

$$f_{\text{CD28}} = \frac{[\text{CD28}]/K_{d,\text{CD28}}}{1 + [\text{CD28}]/K_{d,\text{CD28}} + [\text{CTLA4}]/K_{d,\text{CTLA4}}}$$

(written in normalized receptor-pool form when B7 is limiting). By outcompeting CD28 for B7 and trans-endocytosing B7 from APC membranes, CTLA-4 raises the activation threshold dynamically.

## 4. Worked Example: Synthetic TCR Cascade `SynthTCR-7`

Consider a synthetic TCR proofreading chain `SynthTCR-7` with $N = 4$ sequential phosphorylation steps, forward rate $k_p = 0.50\text{ s}^{-1}$, foreign agonist off-rate $k_{\text{off,ag}} = 0.050\text{ s}^{-1}$, and self-peptide off-rate $k_{\text{off,self}} = 1.50\text{ s}^{-1}$.

1. **Agonist completion probability per encounter:**
   $$\Phi_4(\text{ag}) = \left(\frac{0.50}{0.50 + 0.050}\right)^4 = (0.9091)^4 = 0.6830.$$
2. **Self-peptide completion probability per encounter:**
   $$\Phi_4(\text{self}) = \left(\frac{0.50}{0.50 + 1.50}\right)^4 = (0.2500)^4 = 0.003906.$$
3. **Proofreading discrimination ratio:**
   $$\Phi_{\text{disc}} = \frac{0.6830}{0.003906} = \left(\frac{2.00}{0.55}\right)^4 = (3.6364)^4 = 174.9.$$
   Whereas equilibrium $k_{\text{off}}$ alone differed by $1.50/0.050 = 30$-fold (and $(k_p + k_{\text{off}})$ by only 3.64-fold), four proofreading steps achieve 175-fold per-encounter discrimination, sacrificing only $1 - 0.683 = 31.7\%$ of agonist sensitivity.
4. **Thymic dwell times:** The agonist dwell time is $\tau_{\text{ag}} = 1/0.050 = 20.0\text{ s}$, whereas the self-peptide dwell time is $\tau_{\text{self}} = 1/1.50 = 0.667\text{ s}$.

## 5. Model Assumptions and Non-Operational Boundaries

The classic McKeithan model assumes identical irreversible forward rates $k_p$, memoryless single-exponential unbinding, and immediate complete dephosphorylation upon dissociation without rebinding or serial triggering. All kinetic parameters (`SynthTCR-7`) are synthetic teaching values; this reading contains no clinical checkpoint-blockade dosing, immunotherapy trial design, or wet-lab assay recipes.
