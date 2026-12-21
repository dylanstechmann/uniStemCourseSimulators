# DNA Damage Kinetics, Excision Repair, Proofreading, and DSB Pathway Flux

**Course:** Molecular Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Spontaneous Chemical Decay and Excision Repair Pathways

DNA undergoes continuous spontaneous hydrolysis in warm aqueous environments, notably **depurination** (cleaving the $N$-glycosidic bond to create an abasic site) and **cytosine deamination** ($\text{C} \to \text{U}$, fixing $\text{C:G} \to \text{T:A}$ transitions if unrepaired before S phase). Under first-order per-base damage rate $k_{\text{dam}}$ across $N_{\text{target}}$ sites and repair clearance $k_{\text{rep}}$:

$$\frac{dL}{dt} = k_{\text{dam}} N_{\text{target}} - k_{\text{rep}} L \implies L_{\text{ss}} = \frac{k_{\text{dam}} N_{\text{target}}}{k_{\text{rep}}}.$$

Three major excision architectures match lesion geometry:
1. **Base Excision Repair (BER):** Glycosylases flip small non-distorting damaged bases (uracil, 8-oxoG), AP endonuclease incises, and Pol $\beta$ / ligase seal a $1\text{–}10\text{ nt}$ patch.
2. **Nucleotide Excision Repair (NER):** Dual-incision complexes excise $\sim 24\text{–}32\text{ nt}$ oligonucleotides around bulky, helix-distorting lesions (pyrimidine dimers, adducts).
3. **Mismatch Repair (MMR):** Resolves post-replicative mismatches and slippage loops by discriminating the **newly synthesized daughter strand** via hemimethylated GATC sites (*E. coli* MutH) or nascent single-strand nicks (eukaryotes). Losing strand bias turns $50\%$ of repairs into permanent mutations.

## 2. Kinetic Proofreading vs. Equilibrium Discrimination and DSB Partitioning

Because a mismatched base pair ($\text{G:T}$) differs from a cognate pair ($\text{A:T}$) by only $\Delta\Delta G^\circ \approx 2\text{–}3\text{ kcal/mol}$, equilibrium Boltzmann discrimination cannot surpass $f_{\text{eq}} = \exp(-\Delta\Delta G^\circ / RT) \sim 10^{-2}\text{–}10^{-3}$. **Hopfield–Ninio kinetic proofreading** couples an irreversible energy-dissipating step so incorrect substrates face $\Delta\Delta G^\circ$ twice in series, driving the error floor toward $f_{\text{proof}} \approx f_{\text{eq}}^2 = \exp(-2\Delta\Delta G^\circ / RT)$.

For double-strand breaks (DSBs), two primary pathways compete:
- **Non-Homologous End Joining (NHEJ):** Ku70/Ku80, DNA-PKcs, and Ligase IV re-ligate ends directly throughout the cell cycle with small indel risk.
- **Homologous Recombination (HR):** CDK1-activated MRN/CtIP/Exo1 resection generates $3'$ ssDNA overhangs coated by RPA/RAD51 to invade an intact sister chromatid in S/G2.

At commitment rates $k_{\text{NHEJ}}$ and $k_{\text{HR}}$, total clearance is $k_{\text{tot}} = k_{\text{NHEJ}} + k_{\text{HR}}$, mean persistence is $\tau_{\text{DSB}} = 1/k_{\text{tot}}$, and HR yield is $f_{\text{HR}} = k_{\text{HR}}/(k_{\text{NHEJ}} + k_{\text{HR}})$.

## 3. First-Principles Derivation: Repair Flux ODEs, Michaelis–Menten Saturation, and Cycle Mutation Rate

### A. Competing Repair Pathway Flux ODEs
At the excision level, when a lesion population $L(t)$ can be cleared in parallel by overlapping enzymatic channels (such as short-patch BER, backup NER, and mismatch-triggered surveillance with effective first-order rates $k_{\text{BER}}, k_{\text{NER}}, k_{\text{MMR}}$), the aggregate clearance ODE is $\frac{dL}{dt} = R_{\text{dam}} - (k_{\text{BER}} + k_{\text{NER}} + k_{\text{MMR}})L$, so individual pathway shares equal $f_j = k_j / \sum_m k_m$.

Analogously, consider an initial double-strand break pool $D(0) = D_0$ committing irreversibly into NHEJ product $P_{\text{NHEJ}}$ at rate $k_{\text{NHEJ}}$ and HR product $P_{\text{HR}}$ at rate $k_{\text{HR}}$:

$$\frac{dD}{dt} = -(k_{\text{NHEJ}} + k_{\text{HR}})\,D, \qquad \frac{dP_{\text{NHEJ}}}{dt} = k_{\text{NHEJ}}\,D, \qquad \frac{dP_{\text{HR}}}{dt} = k_{\text{HR}}\,D.$$

Integrating the break ODE yields exponential survival $D(t) = D_0 e^{-k_{\text{tot}} t}$ with mean exposure time $\tau_{\text{DSB}} = \int_0^\infty (D(t)/D_0)\,dt = 1/(k_{\text{NHEJ}} + k_{\text{HR}})$. Integrating the HR flux over all time proves the exact branching fraction:

$$P_{\text{HR}}(\infty) = \int_0^\infty k_{\text{HR}} D_0 e^{-(k_{\text{NHEJ}} + k_{\text{HR}})t}\,dt = D_0\,\frac{k_{\text{HR}}}{k_{\text{NHEJ}} + k_{\text{HR}}} = D_0 f_{\text{HR}}.$$

Hence disabling Ku70 ($k_{\text{NHEJ}} \downarrow$) simultaneously increases $f_{\text{HR}}$ (which depends on the rate ratio) while **lengthening** $\tau_{\text{DSB}}$ (which depends on the rate sum).

### B. Michaelis–Menten Lesion-Clearance Saturation
Finite copy numbers of repair enzymes ($E_T$, catalytic ceiling $V_{\max} = k_{\text{cat}} E_T$, half-saturation $K_M$) cap clearance velocity under acute damage flux $R_{\text{dam}} = k_{\text{dam}} N_{\text{target}}$:

$$\frac{dL}{dt} = R_{\text{dam}} - \frac{V_{\max} L}{K_M + L}.$$

Setting $\frac{dL}{dt} = 0$ yields $R_{\text{dam}}(K_M + L_{\text{ss}}) = V_{\max} L_{\text{ss}}$, solving directly to:

$$L_{\text{ss}} = \frac{K_M R_{\text{dam}}}{V_{\max} - R_{\text{dam}}} \qquad (R_{\text{dam}} < V_{\max}).$$

Differentiating logarithmically reveals the exact **damage-amplification sensitivity** near saturation:

$$S_{L,R} = \frac{\partial \ln L_{\text{ss}}}{\partial \ln R_{\text{dam}}} = \frac{V_{\max}}{V_{\max} - R_{\text{dam}}}.$$

For $R_{\text{dam}} \ll V_{\max}$, $S_{L,R} \to 1$ and $L_{\text{ss}} \approx R_{\text{dam}} / k_{\text{rep}}$ with $k_{\text{rep}} = V_{\max}/K_M$. As $R_{\text{dam}} \to V_{\max}^-$, however, $S_{L,R}$ diverges hyperbolically (at $R_{\text{dam}} = 0.75\,V_{\max}$, a $1\%$ rise in damage flux increases steady-state lesion load by $4\%$); once $R_{\text{dam}} > V_{\max}$, no finite steady state exists and unrepaired lesions grow linearly at rate $R_{\text{dam}} - V_{\max}$.

### C. Steady-State Mutation Rate per Replication Cycle
An unrepaired lesion converts into a permanent heritable mutation if it persists until S phase and is bypassed erroneously with probability $p_{\text{mut}}$ (or copied inaccurately by a replicative polymerase, as with $\text{C} \to \text{U}$ pairing with adenine). Starting from a replicated, damage-free duplex ($L(0) = 0$) over inter-division interval $T_c$ in the linear repair regime, solving the inhomogeneous first-order ODE $\frac{dL}{dt} + k_{\text{rep}} L = R_{\text{dam}}$ with integrating factor $e^{k_{\text{rep}} t}$ gives the unrepaired lesion load entering S phase:

$$L(T_c) = \frac{k_{\text{dam}} N_{\text{target}}}{k_{\text{rep}}}\left(1 - e^{-k_{\text{rep}} T_c}\right).$$

Notice that fast repair ($k_{\text{rep}} T_c \gg 1$) equilibrates $L(T_c) \to L_{\text{ss}}$ rapidly so lesion load becomes independent of cell-cycle length, whereas slow repair ($k_{\text{rep}} T_c \ll 1$) lets lesions accumulate linearly as $L(T_c) \approx k_{\text{dam}} N_{\text{target}} T_c$. Summing lesion-driven mutations with intrinsic replicative errors ($G \epsilon_{\text{net}}$) yields the steady-state per-cycle mutation burden:

$$M_{\text{cycle}} = p_{\text{mut}}\,L(T_c) + G\,\epsilon_{\text{net}} \xrightarrow{k_{\text{rep}} T_c \gg 1} p_{\text{mut}}\,L_{\text{ss}} + G\,\epsilon_{\text{net}}.$$

Whenever acute damage pushes $R_{\text{dam}}$ close to $V_{\max}$, hyperbolic growth in $L_{\text{ss}}$ amplifies $M_{\text{cycle}}$ dramatically above linear extrapolation.

## 4. Worked Example: Lesions, Michaelis–Menten Saturation, and DSB Branching

In synthetic genome model `SynthRepair-4A`, $N_{\text{C}} = 1.20 \times 10^9$ cytosines deaminate at $k_{\text{dam}} = 2.00 \times 10^{-12}\text{ s}^{-1}$ and are cleared by BER at $k_{\text{rep}} = 4.00 \times 10^{-3}\text{ s}^{-1}$.

1. **Basal deamination load:**
   $$R_{\text{dam}} = (2.00 \times 10^{-12})(1.20 \times 10^9)(86400) = 207.4\text{ day}^{-1}, \qquad L_{\text{ss}} = \frac{2.40 \times 10^{-3}}{4.00 \times 10^{-3}} = 0.600\text{ lesions/cell}.$$
2. **Proofreading vs. equilibrium bound:** For $\Delta\Delta G^\circ = 3.70\text{ kcal/mol}$ at $RT = 0.616\text{ kcal/mol}$, $f_{\text{eq}} = \exp(-3.70/0.616) = 2.46 \times 10^{-3}$, whereas two-step proofreading reaches $f_{\text{eq}}^2 = 6.07 \times 10^{-6}$.
3. **DSB flux partitioning:** With $k_{\text{NHEJ}} = 0.45\text{ h}^{-1}$ and $k_{\text{HR}} = 0.30\text{ h}^{-1}$, $k_{\text{tot}} = 0.75\text{ h}^{-1}$ ($\tau_{\text{DSB}} = 1.333\text{ h}$) and $f_{\text{HR}} = 0.30 / 0.75 = 0.400$ ($40.0\%$).
4. **Saturable excision blow-up and cycle mutations:** Under an acute synthetic base-damage flux $R_{\text{dam}} = 30.0\text{ lesions/min}$ against glycosylase capacity $V_{\max} = 40.0\text{ lesions/min}$ and $K_M = 80.0\text{ lesions}$, linear scaling predicts $60.0$ lesions, whereas exact Michaelis–Menten balance yields:
   $$L_{\text{ss}} = \frac{80.0 \times 30.0}{40.0 - 30.0} = 240.0\text{ lesions},$$
   a $4.0$-fold nonlinear surge. With bypass error $p_{\text{mut}} = 0.050$, lesion-derived mutations jump from $0.030$ (baseline) to $12.0\text{ mutations/cycle}$.

## 5. Quantitative Scaling & Regime Comparison Table

| Damage & Repair Regime | Controlling Parameter / Criterion | Scaling Law | Cellular & Mutational Outcome |
| --- | --- | --- | --- |
| Unsaturated basal BER/NER | $R_{\text{dam}} \ll V_{\max}$, $k_{\text{rep}} = V_{\max}/K_M$ | $L_{\text{ss}} = R_{\text{dam}} / k_{\text{rep}}$ | Sub-unit lesion count; linear response to enzyme knockdown |
| Saturated excision repair | $R_{\text{dam}} \to V_{\max}^-$ | $L_{\text{ss}} = \frac{K_M R_{\text{dam}}}{V_{\max} - R_{\text{dam}}}$ | Hyperbolic lesion accumulation and sharp mutagenic threshold |
| MMR strand discrimination | Intact vs. lost daughter-strand bias | $50\%$ wrong-strand repair if lost | Converts transient mismatches into permanent duplex mutations |
| DSB repair in G1 phase | Low CDK1, $k_{\text{HR}} \approx 0$ | $f_{\text{NHEJ}} \to 1$, $\tau_{\text{DSB}} = 1/k_{\text{NHEJ}}$ | Fast direct re-ligation with small insertion/deletion risk |
| DSB repair in S/G2 phase | Active CDK1 resection ($k_{\text{HR}} > 0$) | $f_{\text{HR}} = \frac{k_{\text{HR}}}{k_{\text{NHEJ}} + k_{\text{HR}}}$ | Sister-chromatid templated HR competes directly with NHEJ |
| Ku70/Ku80 impairment | $k_{\text{NHEJ}} \downarrow$ at fixed $k_{\text{HR}}$ | $f_{\text{HR}} \uparrow$ and $\tau_{\text{DSB}} \uparrow$ | Higher HR share but prolonged unrepaired break persistence |

## 6. Model Breakdown & Experimental Confounders

Well-mixed repair ODEs and binary NHEJ/HR competition break down under four experimental confounders:

1. **Transcription-coupled NER and chromatin accessibility:** Transcribed strands recruit CSB/CSA-mediated TC-NER far faster than compact heterochromatin, creating strong strand- and locus-asymmetric mutation rates hidden by bulk $k_{\text{rep}}$.
2. **Backup microhomology-mediated end joining (MMEJ / SSA):** When NHEJ or HR is compromised, Pol $\theta$-driven MMEJ captures resected breaks with characteristic flanking-deletion scars omitted from two-branch competition.
3. **Checkpoint feedback and dynamic repair induction:** ATM/ATR DNA-damage checkpoints arrest S-phase entry (stretching $T_c$) and induce repair enzyme transcription (raising $V_{\max}$), breaking constant-parameter steady-state assumptions.
4. **Strict non-operational scope boundaries:** All lesion fluxes, Michaelis–Menten capacities, and pathway rates are original synthetic mathematical teaching models; clinical radiation dosimetry, carcinogen risk thresholds, and DNA-repair inhibitor dosing regimens are strictly excluded.
