# TCR Signaling, McKeithan Kinetic Proofreading, Thymic Selection, and Co-Stimulation Logic

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. The TCR Specificity Paradox and McKeithan Kinetic Proofreading

A single T cell must detect as few as 1 to 10 agonist peptide-MHC (pMHC) complexes on an antigen-presenting cell amidst $10^4$ to $10^5$ endogenous self-pMHC complexes whose equilibrium dissociation constants $K_d$ may differ from the agonist by only 5- to 20-fold. If TCR activation depended solely on equilibrium occupancy $\theta = [L]/([L] + K_d)$, a 10,000-fold excess of weak self-pMHC would drown out the rare agonist signal.

In 1995, Timothy McKeithan resolved this paradox through **kinetic proofreading**: upon pMHC binding, the TCR-CD3 complex must traverse $N$ sequential energy-consuming biochemical modifications (Lck recruitment, CD3 ITAM phosphorylation, ZAP-70 docking, LAT signalosome assembly) at forward rate $k_p$. If pMHC dissociates at rate $k_{\text{off}}$ before step $N$ finishes, phosphatases rapidly reset the complex to its basal state. Each step advances rather than unbinding with probability $k_p/(k_p + k_{\text{off}})$, giving per-encounter completion probability and discrimination ratio:

$$\Phi_N(k_{\text{off}}) = \left(\frac{k_p}{k_p + k_{\text{off}}}\right)^N, \qquad \Phi_{\text{disc}} = \frac{\Phi_N(k_{\text{off,ag}})}{\Phi_N(k_{\text{off,self}})} = \left(\frac{k_p + k_{\text{off,self}}}{k_p + k_{\text{off,ag}}}\right)^N.$$

## 2. Thymic Positive and Negative Selection Windows

Developing thymocytes undergo two-stage calibration in the thymus governed by pMHC dwell time $\tau = 1/k_{\text{off}}$:
- **Death by neglect ($\tau < \tau_{\text{pos}}$):** Cortical thymocytes whose TCR fails to exceed the positive-selection dwell threshold with any self-pMHC apoptose.
- **Negative selection ($\tau > \tau_{\text{neg}}$):** Thymocytes recognizing self-pMHC (including AIRE-driven medullary tissue-restricted antigens) above the upper deletion threshold undergo clonal deletion or Treg diversion.
- **Survival window ($\tau_{\text{pos}} \le \tau \le \tau_{\text{neg}}$):** Only clones inside the narrow intermediate window exit to the periphery, balancing foreign sensitivity against self-tolerance.

## 3. Two-Signal Co-Stimulation and Competitive CTLA-4 Checkpointing

Mature naive T cells require **Signal 1** (TCR proofreading) together with **Signal 2** (CD28 binding B7-1/B7-2 on licensed dendritic cells); Signal 1 alone induces clonal anergy. Activated T cells upregulate higher-affinity **CTLA-4**, competing for limiting B7 ligands:

$$f_{\text{CD28}} = \frac{[\text{CD28}]/K_{d,\text{CD28}}}{1 + [\text{CD28}]/K_{d,\text{CD28}} + [\text{CTLA4}]/K_{d,\text{CTLA4}}}.$$

By sequestering and trans-endocytosing B7 from APC surfaces, CTLA-4 raises the effective T-cell activation threshold dynamically.

## 4. First-Principles Derivation: McKeithan Proofreading Chain and Thymic Double-Threshold Survival Integral

### 4.1 Exact Steady-State Proofreading Cascade and Asymptotic Selectivity

Let $C_0, C_1, \dots, C_N$ represent concentrations of TCR-pMHC complexes occupying sequential phosphorylation states $0, 1, \dots, N$ in the presence of free receptor $R$ and ligand $L$. Reversible initial binding occurs at rate $k_{\text{on}} R L$, forward energy-driven modification proceeds irreversibly at rate $k_p$ (consuming ATP via Lck/ZAP-70), and dissociation occurs from every state $C_j$ at rate $k_{\text{off}}$, immediately returning receptor to the unmodified free pool:

$$\frac{dC_0}{dt} = k_{\text{on}} R L - (k_p + k_{\text{off}}) C_0, \qquad \frac{dC_j}{dt} = k_p C_{j-1} - (k_p + k_{\text{off}}) C_j \quad (1 \le j \le N - 1),$$

$$\frac{dC_N}{dt} = k_p C_{N-1} - k_{\text{off}} C_N.$$

Summing all $N + 1$ equations cancels the internal $k_p$ terms identically, proving that total bound complex concentration obeys ordinary equilibrium mass action:

$$\frac{dC_{\text{tot}}}{dt} = k_{\text{on}} R L - k_{\text{off}} C_{\text{tot}} = 0 \implies C_{\text{tot}} = \sum_{j=0}^{N} C_j = \frac{k_{\text{on}}}{k_{\text{off}}} R L.$$

Now set each intermediate derivative to zero sequentially. From $dC_0/dt = 0$, $C_0 = \frac{k_{\text{on}} R L}{k_p + k_{\text{off}}} = C_{\text{tot}} \frac{k_{\text{off}}}{k_p + k_{\text{off}}}$. Iterating $C_j = \frac{k_p}{k_p + k_{\text{off}}} C_{j-1}$ up to $j = N - 1$, and finally solving $k_{\text{off}} C_N = k_p C_{N-1}$, yields the exact signaling fraction in terminal state $C_N$:

$$\frac{C_N}{C_{\text{tot}}} = \left(\frac{k_p}{k_p + k_{\text{off}}}\right)^N = \Phi_N(k_{\text{off}}).$$

Comparing two ligands with identical $k_{\text{on}}$ and concentrations (so $C_{\text{tot},1}/C_{\text{tot},2} = k_{\text{off},2}/k_{\text{off},1}$) shows that total signaling output $C_N$ discriminates by $(k_{\text{off},2}/k_{\text{off},1})\,\Phi_{\text{disc}}$. For the per-encounter proofreading ratio $\Phi_{\text{disc}}$ itself, in the **high-specificity kinetic regime** where both off-rates exceed the forward step rate ($k_{\text{off,2}} > k_{\text{off,1}} \gg k_p$), $(k_p + k_{\text{off},i}) \to k_{\text{off},i}$ and selectivity reaches its theoretical power-law ceiling:

$$\Phi_{\text{disc}} = \left(\frac{k_p + k_{\text{off,2}}}{k_p + k_{\text{off,1}}}\right)^N \xrightarrow{k_p \ll k_{\text{off,1}}} \left(\frac{k_{\text{off,2}}}{k_{\text{off,1}}}\right)^N.$$

Crucially, this selectivity carries an unavoidable **sensitivity-specificity trade-off**: shrinking $k_p$ or raising $N$ pushes $\Phi_{\text{disc}}$ toward $(k_{\text{off,2}}/k_{\text{off,1}})^N$, but simultaneously depresses agonist completion $\Phi_N(k_{\text{off,1}}) \approx (k_p/k_{\text{off,1}})^N \to 0$. Optimal immune discrimination therefore positions $k_p$ strictly between the two off-rates ($k_{\text{off,ag}} < k_p < k_{\text{off,self}}$), preserving high agonist signaling ($\Phi_N(\text{ag}) \sim 0.5\text{–}0.8$) while suppressing self-peptides exponentially.

### 4.2 Thymic Positive/Negative Selection Double-Threshold Survival Integral

Model a newly rearranged thymocyte TCR encountering $M$ independent self-pMHC ligands presented across cortical and medullary thymic epithelial cells. Let the dwell time $\tau = 1/k_{\text{off}}$ of a random TCR–self-pMHC pair follow probability density $p(\tau)$ with cumulative distribution $F(\tau) = \int_0^\tau p(\tau')\,d\tau'$ and upper tail survival probability $S(\tau) = 1 - F(\tau) = \int_\tau^\infty p(\tau')\,d\tau'$.

For the thymocyte to survive thymic selection, the maximum dwell time $\tau_{\max} = \max_{1 \le m \le M} \tau_m$ across all $M$ self-peptides must satisfy *both* selection inequalities simultaneously: $\tau_{\text{pos}} \le \tau_{\max} \le \tau_{\text{neg}}$. Because the $M$ encounters are independent, the event $\{\tau_{\max} \le \tau\}$ has probability $\left[F(\tau)\right]^M$. Taking the difference of cumulative probabilities yields the exact **double-threshold survival integral**:

$$P_{\text{surv}} = P(\tau_{\max} \le \tau_{\text{neg}}) - P(\tau_{\max} < \tau_{\text{pos}}) = \left[1 - S(\tau_{\text{neg}})\right]^M - \left[1 - S(\tau_{\text{pos}})\right]^M.$$

Because thymic selection operates deep in the extreme-value tail ($S(\tau_{\text{neg}}) < S(\tau_{\text{pos}}) \ll 1$ and $M \gg 1$), applying $(1 - S)^M \approx e^{-MS}$ collapses the survival law to a clean Poisson extreme-value difference:

$$P_{\text{surv}} \approx \exp\!\left(-M \int_{\tau_{\text{neg}}}^{\infty} p(\tau)\,d\tau\right) - \exp\!\left(-M \int_{\tau_{\text{pos}}}^{\infty} p(\tau)\,d\tau\right).$$

Differentiating with respect to $M$ proves that survival peaks at an intermediate self-peptidome size $M^* = \frac{\ln[S(\tau_{\text{pos}})/S(\tau_{\text{neg}})]}{S(\tau_{\text{pos}}) - S(\tau_{\text{neg}})}$: too few self-peptides cause death by neglect ($P_{\text{surv}} \to 0$ as $M \to 0$), while too many self-peptides cause excessive negative deletion ($P_{\text{surv}} \to 0$ as $M \to \infty$), quantitatively explaining why thymic export efficiency stays near $\sim 3\text{–}10\%$.

## 5. Worked Example: Synthetic TCR Cascade `SynthTCR-7`

Consider synthetic TCR chain `SynthTCR-7` with $N = 4$ steps, $k_p = 0.50\text{ s}^{-1}$, agonist $k_{\text{off,ag}} = 0.050\text{ s}^{-1}$, and self $k_{\text{off,self}} = 1.50\text{ s}^{-1}$.

1. **Completion probabilities:** $\Phi_4(\text{ag}) = (0.50/0.55)^4 = 0.6830$; $\Phi_4(\text{self}) = (0.50/2.00)^4 = 0.003906$.
2. **Discrimination ratio:** $\Phi_{\text{disc}} = (2.00/0.55)^4 = 174.9$, sacrificing only $31.7\%$ of agonist yield while keeping $k_{\text{off,ag}} < k_p < k_{\text{off,self}}$.
3. **Thymic dwell times:** $\tau_{\text{ag}} = 20.0\text{ s}$ vs. $\tau_{\text{self}} = 0.667\text{ s}$.
4. **Thymic survival check:** If a clone samples $M = 150$ self-peptides with $S(\tau_{\text{pos}}) = 0.015$ and $S(\tau_{\text{neg}}) = 0.009$, exact survival is $0.991^{150} - 0.985^{150} = 0.2576 - 0.1036 = 0.1540$ (15.4%).

## 6. Quantitative Scaling & Regime Comparison Table

| TCR / Thymic Regime | Dimensionless Parameter | Scaling Law | Functional Consequence |
| --- | --- | --- | --- |
| Equilibrium occupancy ($N = 0$) | $K_{d,\text{self}}/K_{d,\text{ag}}$ | $\theta_{\text{ag}}/\theta_{\text{self}} \propto K_{d,\text{self}}/K_{d,\text{ag}}$ | Cannot reject $10^4$-fold self-pMHC excess |
| Optimal proofreading window | $k_{\text{off,ag}} < k_p < k_{\text{off,self}}$ | $\Phi_{\text{disc}} = \left(\frac{k_p + k_{\text{off,self}}}{k_p + k_{\text{off,ag}}}\right)^N$ | High specificity ($10^2\text{–}10^4$) with $\sim 50\text{–}70\%$ agonist yield |
| High-specificity ceiling | $k_p \ll k_{\text{off,ag}} < k_{\text{off,self}}$ | $\Phi_{\text{disc}} \to (k_{\text{off,self}}/k_{\text{off,ag}})^N$ | Maximal selectivity, but severe sensitivity loss ($\Phi_N \to 0$) |
| Thymic neglect limit | $M S(\tau_{\text{pos}}) \ll 1$ | $P_{\text{surv}} \approx M[S(\tau_{\text{pos}}) - S(\tau_{\text{neg}})]$ | Most immature clones fail cortical positive selection |
| Thymic hyper-deletion limit | $M S(\tau_{\text{neg}}) \gg 1$ | $P_{\text{surv}} \sim e^{-M S(\tau_{\text{neg}})} \to 0$ | Broad self-peptidome prunes repertoire heavily |

## 7. Model Breakdown & Experimental Confounders

Standard McKeithan and independent-encounter thymic models fail under four experimental confounders:
1. **Catch-bond force dependence:** Under physiological piconewton shear forces across the T-cell–APC synapse, agonist TCR-pMHC bonds act as **catch bonds** whose lifetime $\tau(F)$ *increases* under $10\text{–}15\text{ pN}$ tension whereas self-peptides act as slip bonds; zero-force 3D SPR measurements miss this mechanical selectivity amplifier.
2. **Serial triggering and rapid rebinding:** Confined within the 2D immunological synapse, a rapidly dissociating pMHC can rebind the same TCR before diffusing away, inflating effective dwell time $\tau_{\text{eff}}$ beyond solution $1/k_{\text{off}}$; conversely, overly slow off-rates prevent one rare pMHC from serially triggering multiple TCRs.
3. **Co-receptor (CD4/CD8) Lck delivery and SHP-1 feedback:** Heterogeneous Lck loading onto CD4/CD8 co-receptors makes $k_p$ ligand- and cell-state-dependent, while antagonistic peptides recruit SHP-1 phosphatase that actively dampens neighboring agonist signaling.
4. **Non-operational scope boundaries:** All kinetic parameters (`SynthTCR-7`) are synthetic teaching values; this reading contains no clinical checkpoint-blockade dosing, immunotherapy trial design, or wet-lab assay recipes.
