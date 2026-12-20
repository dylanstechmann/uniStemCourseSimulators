# B-Cell Activation, Germinal-Center Somatic Hypermutation, and Clonal Selection

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. B-Cell Activation and Germinal-Center Dark/Light Zone Cycling

Naive B cells bearing low-to-moderate affinity IgM/IgD receptors activate upon multivalent antigen crosslinking (Signal 1) paired with cognate CD4+ T-follicular-helper (Tfh) CD40L-cytokine help (Signal 2) at the T-B border. Activated B cells seed **germinal centers (GCs)** divided into two functional compartments:
- **Dark zone (DZ):** CXCR4-positive centroblasts proliferate rapidly and express activation-induced cytidine deaminase (**AID**), deaminating cytosines to uracils in rearranged immunoglobulin variable ($V$) exons to drive error-prone repair (**somatic hypermutation, SHM**).
- **Light zone (LZ):** Centrocytes exit division, compete to extract intact antigen from follicular dendritic cells (FDCs), process it onto MHC Class II, and solicit limiting Tfh survival and proliferation signals. High-affinity variants recycle to the DZ for additional division bursts, whereas low-affinity or autoreactive clones apoptose.

## 2. Poisson Somatic Hypermutation and Mutation Branching

When AID introduces point substitutions across a $V$-region exon of length $L_V$ base pairs at mean rate $r_{\text{SHM}}$ mutations per bp per division, the mutation count per daughter cell follows a Poisson distribution with mean $\mu_{\text{mut}} = r_{\text{SHM}} L_V$:

$$P(k\text{ mutations}) = \frac{\mu_{\text{mut}}^k e^{-\mu_{\text{mut}}}}{k!}.$$

Physiological SHM rates ($\sim 10^{-3}\text{ mutations/(bp}\cdot\text{div)}$ across $L_V \approx 350\text{–}500\text{ bp}$) yield $\mu_{\text{mut}} \approx 0.35\text{–}0.50$. With probability $P(0) = e^{-\mu_{\text{mut}}}$, a daughter retains its parent affinity; among mutated daughters, a lethal/deleterious fraction $p_{\text{del}}$ disrupts folding or binding, a neutral fraction leaves $K_d$ unchanged, and only a small beneficial fraction $p_{\text{aff+}}$ tightens affinity.

## 3. Competitive Antigen Capture and Multi-Cycle Clonal Expansion

In the light zone, a B-cell clone $i$ with BCR dissociation constant $K_{d,i}$ facing effective FDC antigen $[\text{Ag}]$ achieves fractional antigen capture:

$$\theta_i = \frac{[\text{Ag}]}{[\text{Ag}] + K_{d,i}}.$$

When an affinity-matured mutant (`mut`) competes against wild-type germline (`wt`) with per-cycle survival/expansion multiplier $s_i$, their population ratio grows geometrically across $G$ GC selection cycles:

$$\frac{N_{\text{mut}}(G)}{N_{\text{wt}}(G)} = \frac{N_{\text{mut}}(0)}{N_{\text{wt}}(0)} \left(\frac{s_{\text{mut}}}{s_{\text{wt}}}\right)^G.$$

As antigen depletes or becomes masked by soluble feedback antibody, $\theta_{\text{wt}}$ falls sharply whenever $K_{d,\text{wt}} > [\text{Ag}]$, tightening selection stringency for low-$K_d$ mutants.

## 4. First-Principles Derivation: SHM Branching-Selection ODE, Hill Tfh Competition, and Cyclic DZ/LZ Gain

### 4.1 Germinal-Center Somatic Hypermutation Branching-Selection ODE and Error Catastrophe

Consider discrete affinity classes $i \in \{1, \dots, K\}$ of GC B cells with population $N_i(t)$, per-capita division rate $b_i$, death/exit rate $d_i$, and Poisson AID mutation rate $\mu_{\text{mut}}$ per division. Upon division, each daughter inherits the parent sequence unmutated with probability $Q_0 = e^{-\mu_{\text{mut}}}$ (or preserves affinity via neutral hits with fidelity $Q_{\text{eff}} = e^{-\mu_{\text{mut}}(1 - p_{\text{neut}})}$) and mutates from class $j$ to class $i$ with transition probability $p_{j \to i}$ (excluding lethal hits $p_{\text{del}}$). Conservation of dividing lineages yields the continuous-time branching-selection (quasispecies) ODE:

$$\frac{dN_i}{dt} = b_i \left(2 Q_{\text{eff}} - 1\right) N_i + 2 \sum_{j \ne i} b_j p_{j \to i} N_j - d_i N_i.$$

Notice the factor of 2 in $2 Q_{\text{eff}} - 1$: one parent cell becomes two daughters, so the net fidelity-weighted replication rate of an optimal high-affinity clone $i^*$ (neglecting rare back-mutations into $i^*$) is $r_{\text{eff}} = b_{i^*}(2 Q_{\text{eff}} - 1) - d_{i^*}$. Maintaining the optimal clone against mutational meltdown requires $r_{\text{eff}} > 0$, yielding the **germinal-center error-catastrophe threshold**:

$$Q_{\text{eff}} = e^{-\mu_{\text{mut}} p_{\text{del}}} > \frac{1 + d_{i^*}/b_{i^*}}{2} \implies \mu_{\text{mut}} < \frac{1}{p_{\text{del}}} \ln\!\left(\frac{2 b_{i^*}}{b_{i^*} + d_{i^*}}\right).$$

Equivalently, in discrete single-daughter tracking where lethal mutations destroy a fraction $1 - e^{-\mu_{\text{mut}} p_{\text{del}}}$ of progeny per cycle with proliferation factor $2^D$, net lineage persistence requires $\mu_{\text{mut}} p_{\text{del}} < D \ln 2$. This explains why physiological AID rates sit tightly near $\mu_{\text{mut}} \approx 0.4\text{–}0.5$ per division: fast enough to explore CDR space within 1–2 weeks, yet safely below the error threshold where lethal framework hits extinguish winning clones.

### 4.2 Affinity-Maturation Hill Competition for Limiting Tfh Help

In the light zone, B cells do not divide in proportion to absolute antigen capture $\theta_i$ alone; they compete for a fixed pool of Tfh-derived CD40L/IL-21 help proportional to their MHC-II peptide density relative to neighboring centrocytes. Let $\bar{\theta}(t) = \frac{\sum_j N_j \theta_j}{\sum_j N_j}$ denote the population-average antigen capture across the GC. Cooperative Tfh-B-cell synapse polarization converts relative capture into a Hill Tfh-help share $h_i \in (0, 1)$ with competition steepness $m \ge 1$:

$$h_i = \frac{\theta_i^m}{\theta_i^m + \bar{\theta}^m}.$$

Casting total clone frequencies $f_i = N_i / \sum_j N_j$ with effective net growth rate $r_i(h_i)$ produces the replicator equation:

$$\frac{df_i}{dt} = f_i \left[r_i(h_i) - \bar{r}(t)\right], \qquad \bar{r}(t) = \sum_j f_j r_j(h_j).$$

Because $\bar{\theta}(t)$ rises continuously as higher-affinity mutants expand, the competition midpoint shifts upward like a **moving fitness bar**. A clone that initially enjoyed $h_i \approx 0.8$ when $\bar{\theta} = 0.2$ drops to $h_i = 0.5$ once competitors match its affinity, driving sustained Darwinian escalation of mean affinity $\bar{K}_d^{-1}$ even when external $[\text{Ag}]$ is constant.

### 4.3 Cyclic Dark-Zone / Light-Zone Selection Gain and Takeover Time

Following Victora and Nussenzweig's cyclic re-entry mechanism, Tfh help $h_i$ instructs each positively selected centrocyte to execute a programmed burst of $D_i$ dark-zone mitoses before returning to the light zone:

$$D_i = D_{\min} + \left(D_{\max} - D_{\min}\right) h_i, \qquad s_i = p_{\text{surv},i} \, 2^{D_i}.$$

Comparing an affinity-improved mutant (`mut`) against wild-type (`wt`) with shared baseline LZ survival $p_{\text{surv}}$, the single-cycle selection gain ratio is exponential in the division-count difference $\Delta D = D_{\text{mut}} - D_{\text{wt}} = (D_{\max} - D_{\min})(h_{\text{mut}} - h_{\text{wt}})$:

$$\frac{s_{\text{mut}}}{s_{\text{wt}}} = 2^{\Delta D}.$$

Inverting the geometric takeover equation $N_{\text{mut}}(G)/N_{\text{wt}}(G) = [N_{\text{mut}}(0)/N_{\text{wt}}(0)]\,2^{G\,\Delta D}$ yields the exact number of DZ/LZ cycles $G_{50}$ required for a rare mutant at initial ratio $\eta_0 = N_{\text{mut}}(0)/N_{\text{wt}}(0) < 1$ to reach clonal parity ($N_{\text{mut}} = N_{\text{wt}}$):

$$G_{50} = \frac{\ln(1/\eta_0)}{\ln(s_{\text{mut}}/s_{\text{wt}})} = \frac{\log_2(1/\eta_0)}{\Delta D}.$$

Even a single extra DZ division per cycle ($\Delta D = 1$) doubles the mutant's relative share every ~12–24 hours, enabling a 0.5% founder mutant ($\log_2 200 = 7.64$) to take over the germinal center in under 8 cycles.

## 5. Worked Example: Synthetic Germinal Center Clone `SynthGC-5`

Consider synthetic clone `SynthGC-5` with $L_V = 400\text{ bp}$, $r_{\text{SHM}} = 1.0 \times 10^{-3}\text{ mutations/(bp}\cdot\text{div)}$, light-zone $[\text{Ag}] = 20.0\text{ nM}$, $K_{d,\text{wt}} = 80.0\text{ nM}$, and $K_{d,\text{mut}} = 5.0\text{ nM}$.

1. **Poisson SHM probabilities:** $\mu_{\text{mut}} = 1.0 \times 10^{-3} \times 400 = 0.400$, giving $P(0) = e^{-0.400} = 0.6703$ and $P(1) = 0.400\,e^{-0.400} = 0.2681$.
2. **Light-zone antigen capture:**
   $$\theta_{\text{wt}} = \frac{20.0}{20.0 + 80.0} = 0.2000, \qquad \theta_{\text{mut}} = \frac{20.0}{20.0 + 5.0} = 0.8000,$$
   a $4.00$-fold capture advantage.
3. **Multi-cycle takeover:** At $s_{\text{mut}}/s_{\text{wt}} = 1.50$ from initial ratio $0.010$, $G = 10$ cycles yield $0.010 \times 1.50^{10} = 0.5767$, and $G = 15$ cycles yield $4.379$.
4. **Hill Tfh competition check:** With $m = 2$, $\bar{\theta} = 0.400$, $D_{\min} = 1$, and $D_{\max} = 4$, $h_{\text{mut}} = 0.64/(0.64 + 0.16) = 0.800$ vs. $h_{\text{wt}} = 0.04/(0.04 + 0.16) = 0.200$, giving $\Delta D = 3(0.600) = 1.80$ divisions/cycle and $G_{50} = \log_2(100)/1.80 = 3.69$ cycles to reach parity.

## 6. Quantitative Scaling & Regime Comparison Table

| Germinal-Center Regime | Governing Parameter / Criterion | Scaling Relation | Evolutionary & Functional Outcome |
| --- | --- | --- | --- |
| Sub-optimal mutation rate | $\mu_{\text{mut}} \ll 0.1$ | $P(1) \approx \mu_{\text{mut}}$ | Waiting time for beneficial CDR mutations exceeds GC lifespan |
| Optimal physiological SHM | $\mu_{\text{mut}} \approx 0.35\text{–}0.50$ | $P(0) \approx 0.60\text{–}0.70$ | High exploration rate while preserving winning scaffolds |
| Error catastrophe regime | $\mu_{\text{mut}} p_{\text{del}} > \ln\!\left(\frac{2b}{b+d}\right)$ | $r_{\text{eff}} < 0$ | Lethal framework mutations melt down affinity-matured clones |
| Weakly stringent LZ | $[\text{Ag}] \gg K_{d,\text{wt}}$ | $\theta_{\text{wt}} \approx \theta_{\text{mut}} \approx 1$ | Saturated capture erases selection differential ($\Delta D \to 0$) |
| Stringent Hill Tfh competition | $K_{d,\text{mut}} < [\text{Ag}] < K_{d,\text{wt}}$, $m \ge 2$ | $G_{50} = \log_2(1/\eta_0)/\Delta D$ | Rapid clonal sweeps driving 10–1000-fold affinity maturation |

## 7. Model Breakdown & Experimental Confounders

Deterministic branching-selection and cyclic-gain ODEs break down in four important ways:
1. **Demographic stochasticity and genetic drift:** Individual germinal centers contain only $\sim 10^3\text{–}10^4$ B cells; a rare affinity-improving mutant born at copy number $N = 1$ still faces high stochastic extinction probability ($1 - 1/s$) during its first LZ transit before deterministic geometric growth takes hold.
2. **BCR mechanical extraction ceiling (affinity ceiling):** Because B cells tug antigen off FDC immune complexes using actomyosin force, once $k_{\text{off}}$ falls below the mechanical tether lifetime ($\sim 10^{-4}\text{ s}^{-1}$, $K_d \lesssim 0.1\text{ nM}$), extraction saturates—imposing an *in vivo* affinity ceiling invisible in equilibrium Langmuir $\theta_i$.
3. **Epitope masking by antibody feedback and spatial segregation:** Soluble secreted antibodies from early plasma cells diffuse back into GCs, physically masking immunodominant epitopes and redirecting selection toward subdominant epitopes while shifting effective $[\text{Ag}]$ dynamically over time.
4. **Non-operational scope boundaries:** All parameters (`SynthGC-5`) are synthetic educational models; no vaccine schedule optimization, clinical antibody engineering, or human dosing calculations are presented.
