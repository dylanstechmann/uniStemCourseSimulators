# Hematopoietic Stem-Cell Hierarchy: Quiescent LT-HSCs, Transit Amplification, and Clonal Competition

**Course:** Stem Cell Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Hierarchical Tissue Architecture and Division-Budget Amplification

High-turnover tissues such as mammalian blood and bone marrow generate billions to trillions of mature cells daily while preserving lifelong genomic integrity. Rather than forcing rare **long-term hematopoietic stem cells (LT-HSCs)** to divide rapidly—which would accelerate replication-error accumulation and telomere attrition—hematopoiesis inserts a multi-tiered **transit-amplifying (TA) cascade** between quiescent LT-HSCs, short-term HSCs / multipotent progenitors (ST-HSCs/MPPs), and lineage-committed precursors.

In a deterministic TA cascade of $k$ (equivalently $m$) sequential mitotic generations with negligible progenitor apoptosis, each committed daughter entering the cascade undergoes $k$ doublings before terminal maturation, producing geometric amplification $A_{\text{TA}} = 2^k$. Adding just $k = 12$ transit-amplifying divisions yields $2^{12} = 4{,}096$-fold expansion, permitting a deep-quiescent stem pool of $N_{\text{LT}} \sim 10^4$ cells dividing once every $\sim 100\text{ d}$ to sustain enormous peripheral flux while insulating stem-cell genomes from frequent S-phase replication.

## 2. Two-Compartment Quiescent/Active LT-HSC Dynamics

To capture reversible switching between deep quiescence ($G_0$ pool $Q$) and actively cycling stem cells ($A$), define activation rate $k_{QA}$, quiescence re-entry rate $k_{AQ}$, active division rate $\lambda_A$, and symmetric self-renewal vs. differentiation balance $p_A - q_A$:

$$\frac{dQ}{dt} = -k_{QA} Q + k_{AQ} A, \qquad \frac{dA}{dt} = k_{QA} Q - k_{AQ} A + \lambda_A (p_A - q_A) A.$$

At homeostatic steady state ($p_A = q_A$), detailed balance $k_{QA} Q^* = k_{AQ} A^*$ fixes the quiescent fraction $f_Q^*$ and pool-averaged effective division rate $\lambda_{\text{eff}}$:

$$f_Q^* = \frac{Q^*}{Q^* + A^*} = \frac{k_{AQ}}{k_{QA} + k_{AQ}}, \qquad \lambda_{\text{eff}} = \lambda_A (1 - f_Q^*) = \lambda_A \frac{k_{QA}}{k_{QA} + k_{AQ}}.$$

Thus reversible $G_0$ sequestration dilutes the average stem-cell mitotic rate by the active fraction $1 - f_Q^*$ while keeping a responsive cycling reserve available to match acute hematopoietic demand.

## 3. First-Principles Derivation: Compartmental TA Cascade ODEs, Geometric Flux Scaling, and Simpson Clonal Dominance

### 3.1 Compartmental Transit-Amplifying Cascade ODEs and Exact $2^k$ Amplification

Consider an ordered $k$-tier progenitor hierarchy $P_0 \to P_1 \to \cdots \to P_k \to M$ fed by LT-HSC progenitor export flux $J_0 = N_{\text{LT}}\,\lambda_{\text{eff}}\,\phi_{\text{exp}}$ (where $\phi_{\text{exp}} = r_A + 2 q_A = 1$ at asymmetric/balanced homeostasis). Let compartment $P_j$ divide and advance into tier $j + 1$ at per-cell rate $\lambda_j$, with fractional progenitor apoptosis $\delta_j \in [0, 1/2)$ during division (so each dividing tier-$j$ cell yields $2(1 - \delta_j)$ surviving daughters in tier $j + 1$), and let mature blood cells $M$ clear at first-order turnover rate $\gamma_M$:

$$\frac{dP_0}{dt} = J_0 - \lambda_0 P_0, \qquad \frac{dP_j}{dt} = 2(1 - \delta_j)\lambda_{j-1} P_{j-1} - \lambda_j P_j \quad (j = 1, \dots, k - 1),$$

$$\frac{dM}{dt} = 2(1 - \delta_k)\lambda_{k-1} P_{k-1} - \gamma_M M.$$

Setting all time derivatives to zero gives the steady-state flux balance across each boundary:

$$\lambda_0 P_0^* = J_0, \qquad \lambda_j P_j^* = 2(1 - \delta_j)\,\lambda_{j-1} P_{j-1}^*.$$

Telescoping this recurrence from $j = 0$ to $j = k$ yields BOTH the exact steady-state mature output flux $J_{\text{mat}} = \gamma_M M^*$ and every intermediate compartment size $P_j^*$:

$$J_{\text{mat}} = \gamma_M M^* = J_0 \prod_{j=1}^{k} 2(1 - \delta_j) = N_{\text{LT}}\,\lambda_{\text{eff}}\,\phi_{\text{exp}}\,2^k \prod_{j=1}^{k}(1 - \delta_j),$$

$$P_j^* = \frac{J_0}{\lambda_j}\,2^j \prod_{i=1}^{j}(1 - \delta_i), \qquad \tau_{\text{transit}} = \sum_{j=0}^{k-1} \frac{1}{\lambda_j}.$$

This derivation reveals two profound architectural laws:
1. In the zero-apoptosis limit ($\delta_j = 0$), steady-state mature flux collapses identically to $J_{\text{mat}} = N_{\text{LT}}\,\lambda_{\text{eff}}\,\phi_{\text{exp}}\,2^k$: **progenitor division speeds $\lambda_j$ cancel completely out of steady-state mature output!** Accelerating $\lambda_j$ shrinks intermediate pool sizes $P_j^*$ and shortens transit delay $\tau_{\text{transit}}$, but cannot increase steady-state blood production unless either $J_0$, survival $(1 - \delta_j)$, or division count $k$ increases.
2. Even a modest per-tier progenitor death fraction $\delta$ compounds exponentially across $k$ divisions via $(1 - \delta)^k$: for $k = 10$ and $\delta = 0.10$, effective amplification falls from $2^{10} = 1{,}024$ to $1{,}024 \times 0.90^{10} = 357.0$ ($65\%$ loss).

### 3.2 Clonal Competition, Neutral Drift, and Simpson Clonal Dominance Index

Suppose $C$ barcoded HSC clones share a fixed niche carrying capacity $K_{\text{HSC}}$. First, in the deterministic selection limit where mutant clone $1$ has differential net self-renewal advantage $\Delta r = r_1 - r_0 = \lambda_1(p_1 - q_1) - \lambda_0(p_0 - q_0)$ against background clones, its stem-pool fraction $x_1(t) = N_1 / (N_1 + N_0)$ satisfies the logistic replicator ODE:

$$\frac{dx_1}{dt} = \Delta r\,x_1(1 - x_1) \implies x_1(t) = \frac{x_1(0)\,e^{\Delta r\,t}}{1 - x_1(0) + x_1(0)\,e^{\Delta r\,t}}.$$

Second, to quantify **oligoclonal dominance** across an entire polyclonal ensemble with clonal fractions $\{x_i\}_{i=1}^C$ ($\sum_{i=1}^C x_i = 1$), define the **Simpson clonal dominance index** $D_S$ (the probability that two randomly sampled mature cells originate from the same founder clone) and its reciprocal, the **effective clone number** $C_{\text{eff}}$ (Hill diversity of order $q = 2$):

$$D_S = \sum_{i=1}^{C} x_i^2, \qquad C_{\text{eff}} = \frac{1}{D_S}, \qquad 1 \le C_{\text{eff}} \le C.$$

By Cauchy–Schwarz, $D_S \ge 1/C$ with equality only for perfectly even polyclonal output ($x_i = 1/C$). Under neutral Wright–Fisher drift in an effective pool of $N_e$ stem cells (where two sampled daughter cells share a parent from the previous generation with probability $1/N_e$, or derive from distinct parents with probability $1 - 1/N_e$), the expected dominance index satisfies the one-generation coalescent recurrence:

$$\mathbb{E}[D_S(g + 1)] = \frac{1}{N_e} + \left(1 - \frac{1}{N_e}\right)\mathbb{E}[D_S(g)] \implies 1 - \mathbb{E}[D_S(g)] = \left[1 - D_S(0)\right]\left(1 - \frac{1}{N_e}\right)^g.$$

Taking the continuous-time limit ($g = \lambda_{\text{eff}} t$, $N_e \gg 1$) gives:

$$\mathbb{E}[D_S(t)] = 1 - \left[1 - D_S(0)\right]\exp\!\left(-\frac{\lambda_{\text{eff}} t}{N_e}\right).$$

Thus **oligoclonal drift occurs inevitably even when every clone is strictly neutral ($\Delta r = 0$)**, accelerating whenever effective active stem pool size $N_e$ contracts or $\lambda_{\text{eff}}$ increases. Critically, a peripheral clone acquiring one extra TA division ($k \to k + 1$) immediately doubles its mature share ($2^{k+1}$ vs. $2^k$) and inflates peripheral $D_S$ **without** changing its bone-marrow LT-HSC fraction $x_1$!

## 4. Quantitative Scaling & Regime Comparison Table

| Hematopoietic Regime | Quiescent Share $f_Q^*$ | Effective Amplification $A_{\text{TA}}$ | Mature Flux $J_{\text{mat}}$ Scaling | Effective Clones $C_{\text{eff}} = 1/D_S$ | LT-HSC Genomic Replication Stress |
| --- | :---: | :---: | :---: | :---: | --- |
| Homeostatic deep quiescence | High ($0.85\text{–}0.95$) | $2^k$ ($\delta \approx 0$) | $N_{\text{LT}}\lambda_A(1-f_Q^*)2^k$ | High polyclonal ($C_{\text{eff}} \sim N_e$) | Minimal ($\lambda_{\text{eff}} \ll \lambda_A$) |
| Acute stress mobilization ($k_{QA} \uparrow$) | Drops sharply | $2^k$ | Rises proportionally to $(1 - f_Q^*)$ | Transiently stable | Elevated S-phase error accrual |
| Progenitor apoptosis ($\delta > 0$) | Unchanged | $2^k (1 - \delta)^k$ | Exponentially suppressed by $(1-\delta)^k$ | Unchanged if uniform $\delta$ | Compensatory $k_{QA}$ increase risk |
| Extra TA tier ($k \to k + \Delta k$) | Unchanged | $2^{k + \Delta k}$ | Multiplies by $2^{\Delta k}$ | Peripheral $D_S$ shifts if clone-specific | Zero extra LT-HSC divisions |
| Neutral HSC drift ($\Delta r = 0$) | Unchanged | $2^k$ | Constant total $J_{\text{mat}}$ | Decays on timescale $N_e / \lambda_{\text{eff}}$ | Baseline |
| Selective HSC clone ($\Delta r > 0$) | Reduced in mutant | $2^k$ | Constant under niche cap | Drops rapidly as $x_1(t) \to 1$ | High in expanding mutant clone |

## 5. Worked Example: Quiescent Partitioning, TA Budgets, and Simpson Dominance

Consider synthetic hematopoietic hierarchy model `SynthHSC-7A` with $N_{\text{LT}} = 2{,}000$ LT-HSCs, activation rate $k_{QA} = 0.010\text{ d}^{-1}$, quiescence return rate $k_{AQ} = 0.090\text{ d}^{-1}$, active division rate $\lambda_A = 0.50\text{ d}^{-1}$ at homeostasis ($p_A = q_A$, $\phi_{\text{exp}} = 1$), and $k = m = 10$ transit-amplifying divisions ($\delta = 0$):

1. **Quiescent fraction and effective turnover:**
   $$f_Q^* = \frac{0.090}{0.010 + 0.090} = 0.900 \quad (90.0\%\text{ in } G_0), \qquad f_A^* = 1 - f_Q^* = 0.100.$$
   Pool-averaged LT-HSC division rate is $\lambda_{\text{eff}} = 0.50 \times 0.100 = 0.050\text{ d}^{-1}$ (mean inter-division time $\tau_{\text{eff}} = 20.0\text{ d}$).
2. **Mature cell output flux:** With $A_{\text{TA}} = 2^{10} = 1{,}024$:
   $$J_{\text{mat}} = 2{,}000 \times 0.050 \times 1 \times 1{,}024 = 102{,}400\text{ cells/day}.$$
   Adding $\Delta k = 2$ extra TA divisions ($k = 12$, $2^{12} = 4{,}096$) quadruples daily output to $409{,}600\text{ cells/day}$ without adding a single LT-HSC replication cycle.
3. **Simpson clonal dominance check:** Suppose four dominant barcoded clones supply mature blood shares $(0.50, 0.25, 0.15, 0.10)$. Then $D_S = 0.25 + 0.0625 + 0.0225 + 0.0100 = 0.3450$, yielding $C_{\text{eff}} = 1 / 0.3450 = 2.90$ effective clones rather than $4.00$.

## 6. Model Breakdown & Experimental Confounders

1. **Native vs. post-transplantation hematopoiesis:** Unperturbed native blood production is frequently buffered for months by long-lived multipotent progenitors (ST-HSCs/MPPs) with partial self-renewal ($p_{\text{TA}} > 0$), so ablative transplantation assays systematically overestimate steady-state native LT-HSC flux $J_0$.
2. **Lineage-biased HSC subsets:** Real LT-HSC pools contain megakaryocyte/myeloid-biased and lymphoid-biased clones; pooling total blood counts masks branch-specific dominance $D_S$ and violates single-cascade flux conservation.
3. **Mature-cell lifespan disparities:** Peripheral neutrophils turn over in hours to days ($\gamma_M$ large), whereas memory lymphocytes persist for years ($\gamma_M$ tiny), causing instantaneous blood clone fractions $x_i$ to reflect historical rather than current bone-marrow output across lineages.
4. **Feedback coupling from peripheral cytopenia:** Cytokines such as EPO, TPO, and G-CSF dynamically regulate $k_{QA}$, $\delta_j$, and effective $k$ in response to $M(t)$, turning linear cascade ODEs into closed-loop nonlinear feedback systems.
5. **Non-clinical and non-operational boundary:** All stem-cell pool sizes, transition rates, and clonal dominance numbers are synthetic teaching models; this reading provides no clinical hematology diagnosis, transplantation protocol, or dosing guidance.
