# Within-Host Viral Escape and Mutation–Selection Dynamics: Emergence, Selective Advantage, and Time-to-Escape

**Course:** Immunology (partial version 0.4.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Mutant Generation During Replication

Replication errors create genetic diversity whenever a pathogen genome is copied. Let $u$ be the synthetic per-replication probability that a copied genome carries a mutation at a locus of interest, let $B$ be the mean number of progeny genomes produced per infected cell (burst size), and let $I_0$ be the number of infected cells actively replicating in a compartment. The expected number of replication events is $N_{\text{rep}} = B I_0$, and the expected number of new mutants is the mutation supply

$$\Lambda_{\mu} = u B I_0.$$

Treating mutation events as independent and rare gives the **at-least-one-mutant probability**

$$P_{\text{mut}} = 1 - \exp\!\left(-\Lambda_{\mu}\right).$$

This probability is a generation probability, not an establishment probability: most newly created mutants still die out or are cleared. Mutations can also arise at different loci, and only a subset of replication errors produces viable antigenic variants. In synthetic teaching models we collapse genotype space to a single biallelic wild-type/mutant pair and treat $u$ as an effective mutation probability per replicated genome.

## 2. Antibody and CTL Pressure Define the Selective Landscape

Without immune pressure, a mutant may be neutral or carry a fitness cost. Under **antibody pressure**, a mutation that alters a neutralizing epitope can reduce the neutralization fraction $\theta_{\text{Ab}}$, restoring effective infectivity $\beta \to \beta(1-\theta_{\text{Ab}})$ or reducing antibody-mediated clearance. Under **cytotoxic T-lymphocyte (CTL) pressure**, a mutation in a presented epitope can reduce peptide-MHC binding, antigen processing, or T-cell receptor recognition, lowering per-effector killing $k_E$ or infected-cell clearance $\delta_{\text{eff}} = \delta + k_E E$.

Approximate the early two-strain dynamics with net per-capita growth rates $r_W$ for wild type and $r_M$ for mutant under fixed immune pressure. Define the **absolute growth-rate advantage** $\Delta r = r_M - r_W$ and the **relative selective advantage**

$$s = \frac{r_M - r_W}{r_W}.$$

Wild type is suppressed when $r_W < 0$, whereas an escape mutant expands when $r_M > 0$. If both strains grow ($r_W > 0$ and $r_M > r_W$), the mutant's relative frequency $x$ increases; if both decline but $r_M > r_W$, the mutant still rises in frequency even while total load falls. Selection therefore acts on differences in growth rates, not on absolute viral load alone.

## 3. Two-Strain ODE and Branching Approximation

A minimal synthetic two-strain ODE with susceptible targets $T$, wild-type infected cells $I_W$, and escape mutant infected cells $I_M$ is

$$\frac{dI_W}{dt} = (1-u)\beta T I_W - (\delta_W + k_{E,W} E) I_W,$$

$$\frac{dI_M}{dt} = u \beta T I_W + \beta_M T I_M - (\delta_M + k_{E,M} E) I_M.$$

Here mutation during replication transfers a fraction $u$ of new wild-type infections into the mutant compartment, while mutant infections grow at their own infectivity and clearance parameters. During early exponential growth with nearly constant target density and effector pressure, write $r_W = \beta T_0 - (\delta_W + k_{E,W} E)$ and $r_M = \beta_M T_0 - (\delta_M + k_{E,M} E)$. The deterministic mutant frequency obeys, after mutant lineages are present and mutation/back-mutation are neglected, the logistic selection equation

$$\frac{dx}{dt} = \Delta r\, x(1-x).$$

The deterministic ODE predicts that any mutant with $\Delta r > 0$ and $x(0) > 0$ eventually approaches fixation. By contrast, a **branching approximation** treats a single newly generated mutant as a founder with relative advantage $s \ll 1$. Expanding the extinction fixed point $q = G(q)$ of a near-critical offspring distribution gives the establishment probability

$$P_{\text{est}} \approx \frac{2s}{\sigma^2} \approx 2s \quad (\text{Poisson-like offspring, } \sigma^2 \approx 1).$$

Thus a mutant with a $15\%$ growth advantage has a per-mutant establishment probability of roughly $2(0.15) = 0.3000$ rather than certainty. Combining generation and establishment gives the approximate probability that at least one surviving escape lineage appears:

$$P_{\text{escape}} \approx P_{\text{mut}}\, P_{\text{est}} \approx \left[1-\exp(-\Lambda_{\mu})\right] \cdot 2s.$$

This product is an explicit approximation: it ignores multiple simultaneous mutants, mutation while wild type declines, fitness interactions, and saturation of target cells.

## 4. Emergence Probability and Time-to-Escape

The logistic selection equation integrates between initial mutant frequency $x_0$ and a target frequency $x_{\text{target}}$ to give the **time-to-escape**

$$t_{\text{esc}} = \frac{1}{\Delta r} \ln\!\left[\frac{x_{\text{target}}(1-x_0)}{x_0(1-x_{\text{target}})}\right].$$

The formula makes the tradeoff explicit: larger $\Delta r$ shortens escape time logarithmically in the odds ratio, while starting from a smaller mutant frequency $x_0$ lengthens it. When wild type is already suppressed ($r_W < 0$) and the mutant grows ($r_M > 0$), the same odds-ratio expression with $\Delta r = r_M - r_W$ describes the time for the mutant-to-wild-type ratio to cross a threshold. A separate detection-time approximation for a surviving mutant lineage starting from one cell and growing at rate $r_M$ is $t_{\text{detect}} = \ln(N_{\text{threshold}}/N_0)/r_M$. Both expressions assume constant rates, no target depletion, and no additional immune expansion after the escape mutation appears.

## 5. Antigenic Escape Concepts

**Antigenic escape** is the reduction of immune recognition by pathogen variation. Three synthetic mechanisms are useful to distinguish. **Neutralization escape** changes a surface epitope so antibody binding or neutralization efficiency falls, effectively increasing $\beta$ or lowering $\theta_{\text{Ab}}$. **CTL escape** changes a peptide-MHC interface or processing motif so recognition by a specific T-cell population falls, effectively lowering $k_E$ for that clone. **Antigenic drift** is the accumulation of such changes across a population over time, producing variants that partially evade polyclonal or previously generated recognition. Escape often carries a **fitness cost**: a mutation that avoids immune recognition can reduce receptor binding, replication, or transmission in the absence of that immune pressure. In synthetic models this cost appears as a lower baseline $r_M$ without pressure and a selective advantage $\Delta r > 0$ only when pressure is present. Escape thresholds therefore depend on the balance between immune pressure and replication cost, not on mutation rate alone.

## 6. Worked Example: Synthetic Escape System `SynthEscape-17`

Consider a synthetic within-host mutant-generation model `SynthEscape-17` with effective mutation probability $u = 1.0 \times 10^{-5}$ per replicated genome, burst size $B = 1.0 \times 10^{2}$ progeny per infected cell, and $I_0 = 5.0 \times 10^{3}$ infected cells.

1. **Mutation supply:** $N_{\text{rep}} = B I_0 = 5.0 \times 10^{5}$ replication events and $\Lambda_{\mu} = u N_{\text{rep}} = 5.000$ expected mutants, so $P_{\text{mut}} = 1 - e^{-5.000} = 0.9933$.
2. **Establishment of a single mutant:** a mutant with relative growth advantage $s = 0.15$ has near-critical branching establishment probability $P_{\text{est}} \approx 2s = 0.3000$. The approximate probability of at least one surviving mutant is $P_{\text{escape}} \approx 0.9933 \times 0.3000 = 0.2980$.
3. **Time-to-escape:** from mutant frequency $x_0 = 0.002$ to $x_{\text{target}} = 0.50$ with growth-rate advantage $\Delta r = 0.15\text{ day}^{-1}$, the odds-ratio term is $[0.50(1-0.002)]/[0.002(1-0.50)] = 499$, so $t_{\text{esc}} = (1/0.15)\ln(499) = 41.42\text{ days}$.
4. **Model-boundary check:** these are synthetic teaching values. A deterministic two-strain ODE would predict eventual mutant fixation from any $x_0 > 0$ when $\Delta r > 0$, whereas the branching factor reduces the probability of emergence from one mutation to roughly $30\%$. Neither result is a patient diagnosis, treatment recommendation, vaccine-dosing calculation, or clinical prediction.

## 7. Quantitative Regime Table

| Escape regime | Criterion | Deterministic ODE prediction | Branching/stochastic correction | Synthetic interpretation |
| --- | --- | --- | --- | --- |
| No escape mutant generated | $\Lambda_{\mu} \ll 1$ | No mutant compartment | $P_{\text{mut}} \approx \Lambda_{\mu}$ | Mutation supply limits adaptation |
| Mutant generated but deleterious | $s \le 0$ | Mutant declines or stays rare | $P_{\text{est}} \approx 0$ | Fitness cost blocks escape without pressure |
| Neutral escape mutant | $s \approx 0$ | Neutral drift | Establishment depends on variance and drift | No deterministic selection guarantee |
| Beneficial escape mutant | $s>0$ | Logistic rise to fixation | $P_{\text{est}} \approx 2s/\sigma^2$ | Stochastic loss can still occur early |
| Wild type suppressed, mutant grows | $r_W<0<r_M$ | Ratio crosses threshold | Lineage must survive first | Time-to-escape controlled by $\Delta r$ |
| Multiple epitopes or clones | heterogeneous $r_M$ | Fastest clone dominates | Aggregate emergence rises with supply | Single-strain approximation breaks down |

## 8. Explicit Model Limits and Confounders

The following limits are part of the model definition, not footnotes:

1. **Single biallelic locus with constant fitness:** real antigenic variation spans multiple epitopes, structural constraints, and epistatic interactions; the two-strain ODE collapses this into a fixed $\Delta r$ and fixed $s$.
2. **Constant immune pressure:** antibody and CTL responses expand, contract, and broaden over time; treating $\theta_{\text{Ab}}$ and $k_E E$ as constants ignores dynamic immune selection and memory recall.
3. **No recombination, back mutation, or multi-hit pathways:** the mutation term $u \beta T I_W$ is one-way and linear, so compensatory mutations and reversion are absent.
4. **Well-mixed compartment:** spatial structure, tissue reservoirs, and transmission bottlenecks are omitted; a well-mixed ODE cannot resolve local clone competition or anatomical sanctuaries.
5. **Deterministic versus stochastic mismatch:** the ODE gives fixation for any surviving mutant with $\Delta r > 0$, while the branching approximation gives $P_{\text{est}} \approx 2s$; both are approximations and neither establishes a real-world outcome.
6. **Non-clinical scope:** every parameter (`SynthEscape-17`) is a synthetic teaching value. This reading makes no patient diagnosis, treatment, vaccine-dosing, clinical-trial, or regulatory claim, and it must not be used to infer real pathogen evolution or therapeutic resistance.
