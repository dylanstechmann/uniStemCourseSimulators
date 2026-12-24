# Plasmid Copy-Number Partitioning, Selection-Mutation Balance & Evolutionary Stability

## Learning aims

Unlike silicon microprocessors, synthetic genetic circuits replicate inside evolving living populations. Whenever a synthetic circuit imposes a non-zero ribosomal or metabolic fitness cost $s > 0$ (Module 7), natural selection relentlessly favors any cell that loses the plasmid during cell division or acquires a loss-of-function mutation silencing the circuit. Predicting how many host generations an engineered circuit survives before broken mutants dominate the culture is therefore a first-order engineering requirement. In this module we derive binomial random-partitioning plasmid loss probabilities across copy number $N_p$, solve deterministic logistic takeover trajectories and evolutionary circuit half-life $T_{50}$, derive mutation-selection balance equilibria, and analyze the fundamental copy-number trade-off between partitioning retention and burden-driven selective collapse.

## Failure modes of synthetic circuit longevity

A functional synthetic circuit hosted on a multicopy plasmid fails at the population level through two linked stochastic-evolutionary channels:
1. **Segregational loss (plasmid curing):** At cytokinesis, a daughter cell accidentally receives zero copies of the plasmid, immediately converting it into a fast-growing, burden-free competitor (growth rate $g_0 > g$).
2. **Structural / mutational inactivation:** Point mutations, homologous recombination deletions across repeated parts (such as identical terminators or promoters), or mobile-element insertions silence expression while leaving the plasmid backbone intact—escaping antibiotic resistance selection completely!

Even when initial mutation or plasmid-loss rates are tiny ($10^{-6}$ to $10^{-3}$), exponential differential growth magnifies broken subpopulations rapidly whenever $s$ is substantial.

## Derivation: Binomial partitioning, logistic takeover, and mutation-selection balance

### 1. Random binomial plasmid partitioning loss

Consider a mother cell carrying $N_p$ plasmid copies prior to replication. Assuming plasmid replication doubles the pool to $2 N_p$ independently segregating monomers immediately before symmetric cell division, each copy lands in Daughter 1 or Daughter 2 with probability $1/2$. The probability that Daughter 1 receives $0$ copies is $(1/2)^{2 N_p}$, and by symmetry the same holds for Daughter 2 (mutually exclusive events for $N_p \ge 1$). Therefore, the probability per cell division that a plasmid-free cell is generated is:

$$p_{\mathrm{loss}}(N_p) = 2\left(\frac{1}{2}\right)^{2 N_p} = 2^{1 - 2 N_p}.$$

Look at the razor-sharp exponential dependence on copy number $N_p$:
- At $N_p = 2$, $p_{\mathrm{loss}} = 2^{-3} = 12.5\%$ per division (catastrophic curing!).
- At $N_p = 5$, $p_{\mathrm{loss}} = 2^{-9} = 1 / 512 = 0.195\%$ per division.
- At $N_p = 10$, $p_{\mathrm{loss}} = 2^{-19} = 1 / 524{,}288 = 1.91 \times 10^{-6}$ per division!

Note, however, that if plasmids form **multimers (dimers or trimers)** via homologous recombination, the number of independently segregating units drops from $2 N_p$ to $2 N_p / k$, inflating $p_{\mathrm{loss}}$ by orders of magnitude! Active partitioning systems (e.g., Par-like mechanisms) or chromosomal integration reduce segregational loss dramatically without requiring high $N_p$.

### 2. Deterministic logistic takeover and evolutionary half-life $T_{50}$

Suppose a culture starts with a small fraction $f_0 \in (0, 1)$ of circuit-broken (or plasmid-free) fast-growing cells with specific growth rate $g_0$, competing against functional circuit-bearing cells growing at burdened rate $g = g_0(1 - s)$ (where $s = (g_0 - g) / g_0 \in (0, 1)$ is the selective disadvantage from Module 7). Let $N_b(t)$ and $N_f(t)$ denote broken and functional cell densities, measuring time in **unburdened host generations** $T = g_0 t / \ln 2$ (or continuous normalized exponential time $\tau_{\mathrm{gen}} = g_0 t$; let us state explicitly our textbook continuous-generation convention where $N_b(T) = N_b(0) e^{T}$? Wait—check consistency with $e^{s T}$!).

Let us be completely explicit about units of $T$: let $T$ measure **elapsed e-folding population doublings in natural-log time** (or equivalently define per-generation Malthusian selection rate $s_{\mathrm{gen}} = s$, so the ratio of broken to functional cells grows by factor $e^{s T}$ across $T$ effective host generations, i.e., $N_b(T) / N_f(T) = (N_b(0) / N_f(0))\,e^{s T}$). Let $r(T) = f(T) / (1 - f(T)) = N_b(T) / N_f(T)$ be the broken-to-functional odds ratio:

$$\begin{aligned}
\frac{dr}{dT} &= s\,r \implies r(T) = r_0 \exp(s T) = \frac{f_0}{1 - f_0}\exp(s T), \\
f(T) &= \frac{r(T)}{1 + r(T)} = \frac{f_0 \exp(s T)}{1 - f_0 + f_0 \exp(s T)}.
\end{aligned}$$

Solving $f(T_{50}) = 0.50$ (i.e., $r(T_{50}) = 1$) gives the exact **evolutionary circuit half-life** $T_{50}$—the number of generations until $50\%$ of the population has lost circuit function:

$$T_{50} = \frac{1}{s}\ln\!\left(\frac{1 - f_0}{f_0}\right).$$

Compare this exact equation's two levers:
- **Linear sensitivity to burden $s$:** Halving selective burden $s$ (e.g., from $0.40$ to $0.20$) **doubles** evolutionary lifetime $T_{50}$!
- **Only logarithmic sensitivity to $f_0$:** Slashing initial escaper/mutation seeding $f_0$ by a full factor of $100$ (from $10^{-3}$ to $10^{-5}$) increases $\ln((1 - f_0)/f_0)$ only from $6.91$ to $11.51$ ($+67\%$ gain)!

Therefore, **reducing heterologous burden $s$ is far more powerful for extending circuit longevity than merely reducing mutation rates alone**, though eliminating repeat-mediated deletions remains essential to avoid massive $f_0$!

### 3. Mutation-selection equilibrium and the copy-number paradox

When a functional circuit *is* actively maintained by a positive selection pressure giving functional cells a net growth advantage $s_{\mathrm{pos}} > 0$ over deleterious loss-of-function mutants arising at rate $\mu$ per generation ($\mu < s_{\mathrm{pos}}$), the mutant fraction $f$ obeys $\frac{df}{dT} = \mu(1 - f) - s_{\mathrm{pos}} f(1 - f)$. Setting $\frac{df}{dT} = 0$ gives the classic **mutation-selection balance equilibrium**:

$$f_{\mathrm{eq}} = \frac{\mu}{s_{\mathrm{pos}}}.$$

In the opposite (unselected) case with continuous segregational/mutational generation at rate $\mu > 0$ plus growth penalty $s > 0$ starting from a clonal population ($f(0) = 0$), solving $\frac{df}{dT} = \mu(1 - f) + s f(1 - f)$ yields:

$$f(T) = \frac{\mu\big(\exp((s + \mu)T) - 1\big)}{s + \mu \exp((s + \mu)T)}, \qquad T_{50} \approx \frac{1}{s}\ln\!\left(1 + \frac{s}{\mu}\right).$$

Now observe the **plasmid copy-number paradox**: suppose burden scales linearly with copy number ($b c = b_1 N_p$, so $s(N_p) = \frac{b_1 N_p}{1 + b_1 N_p}$) while segregational loss scales as $\mu_{\mathrm{seg}}(N_p) = 2^{1 - 2 N_p}$.
- At very low $N_p$ ($N_p = 2$–$3$), random partitioning loss $2^{1 - 2 N_p}$ rapidly cures the plasmid.
- At very high $N_p$ ($N_p = 50$–$100$), partitioning loss vanishes ($< 10^{-29}$), yet burden $s(N_p)$ surges so high that even rare structural mutants ($\mu_{\mathrm{mut}} \sim 10^{-6}$) sweep the population within $10$–$20$ generations!
- Consequently, **moderate low-copy plasmids with active partitioning or single-copy chromosomal integration** maximize evolutionary longevity!

## Fully worked example

1. **Binomial partitioning loss across plasmid copy numbers:**

$$\begin{aligned}
N_p = 2: &\quad p_{\mathrm{loss}} = 2^{1 - 4} = 2^{-3} = 0.1250\ (12.50\%\ \text{per division}), \\
N_p = 5: &\quad p_{\mathrm{loss}} = 2^{1 - 10} = 2^{-9} = 0.001953\ (0.195\%\ \text{per division}), \\
N_p = 8: &\quad p_{\mathrm{loss}} = 2^{1 - 16} = 2^{-15} = 3.052 \times 10^{-5}\ \text{per division}.
\end{aligned}$$

2. **Logistic takeover and $T_{50}$ reconciliation (matching `BG_02` and `R_SYN_1`):**
   With burden cost $s = 0.200$ and initial escaper fraction $f_0 = 0.001$:

$$\begin{aligned}
T_{50} &= \frac{1}{0.200}\ln\!\left(\frac{0.999}{0.001}\right) = 5.0 \times \ln(999) = 5.0 \times 6.9068 = 34.53\ \text{generations}.
\end{aligned}$$

   At $T = 20.0$ generations ($s T = 4.00$, $e^{4.00} = 54.598$), the broken population fraction is:

$$f(20) = \frac{0.001 \times 54.598}{0.999 + 0.05460} = \frac{0.05460}{1.0536} = 0.05182\ (5.18\%).$$

   By contrast, if burden rises to the productivity-optimal load $b c = 1$ ($s = 0.500$, `BG_04`), $T_{50}$ plummets by $60\%$ to $6.9068 / 0.500 = 13.81$ generations, and by $T = 20.0$ generations ($e^{10} = 22{,}026$), broken mutants already comprise $f(20) = 22.026 / 23.025 = 95.66\%$ of the culture!

3. **Mutation-selection equilibrium under positive maintenance:**
   If functional cells carry a positive fitness advantage $s_{\mathrm{pos}} = 0.050$ over loss-of-function mutants generated at rate $\mu = 2.0 \times 10^{-4}$ per generation, the equilibrium mutant fraction stabilizes at $f_{\mathrm{eq}} = (2.0 \times 10^{-4}) / 0.050 = 0.0040$ ($0.40\%$).

## Regimes, model breakdown and biosafety/non-clinical scope

Deterministic logistic takeover models apply cleanly once the mutant subpopulation has grown past the stochastic establishment threshold ($N_b \gg 1 / s$). Three biological phenomena complicate idealized predictions:

- **Stochastic establishment and clonal interference:** A single newly arisen mutant cell faces high early extinction probability by genetic drift; conversely, in large populations ($N \mu \gg 1$), multiple competing mutant lineages arise simultaneously and interfere with one another.
- **Repeated-sequence homologous recombination:** Placing identical promoter or terminator sequences twice on the same construct elevates deletion rates $\mu$ by $10^2$- to $10^4$-fold compared to point-mutation baselines, causing rapid structural collapse even at moderate burden.
- **Antibiotic resistance bypass:** Plasmid antibiotic resistance protects only against full plasmid loss, NOT against point mutations or deletions inside the synthetic circuit cassette itself!

All copy-number, selection, and evolutionary parameters in this module are strictly benign `synthetic-original` teaching models. This content is unreviewed, formative-only, non-clinical, and non-GMP, with zero wet-lab instructions or biosafety authorization.
