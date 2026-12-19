# Genomic Stability, Passage-Dependent Mutation Accumulation, and Selective Sweeps

**Course:** Stem Cell Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Replication-Coupled Mutation Accumulation Across Serial Passages

Every mitotic cell division carries a small nonzero probability of DNA replication error, double-strand break misrepair, or mitotic chromosome mis-segregation. Over prolonged serial passaging of dividing stem-cell populations, single-nucleotide variants (SNVs), structural variants, and recurrent copy-number aneuploidies accumulate systematically—posing a central challenge for interpreting both developmental models and clonal stability.

In a simple neutral, clock-like replication-error model, let each stem cell harbor $M_0$ baseline somatic variants at passage $P = 0$, undergo $d_{\text{div}}$ effective population doublings per passage (where split ratio $1{:}S$ corresponds roughly to $d_{\text{div}} = \log_2(S)$ doublings per passage in exponential growth), and acquire $\mu$ de novo neutral point mutations per genome per cell division. Ignoring cell death within the subclone, the expected neutral mutation burden per cell after $P$ passages is linear in cumulative divisions:

$$M(P) = M_0 + \mu \, d_{\text{div}} \, P.$$

For example, if a synthetic diploid genome acquires $\mu = 1.5\text{ SNVs/division}$ with $d_{\text{div}} = 3.0\text{ divisions/passage}$ starting from $M_0 = 80$, after $P = 40$ passages the mean neutral burden rises to $80 + 1.5(3.0)(40) = 260\text{ SNVs/cell}$. Crucially, **genetic drift bottlenecks** during clonal picking or low-density transfers can fix neutral passenger variants at high allele frequency ($VAF \approx 0.50$ for heterozygous diploid loci) purely by sampling, without any selective advantage!

## 2. Selective Sweep Kinetics for Growth-Advantaged Aneuploid Subclones

Unlike neutral passenger SNVs, recurrent genomic alterations—such as trisomy gains on chromosomes carrying anti-apoptotic or proliferative loci, or dominant-negative *TP53* missense mutations—can confer a **net proliferation advantage** $\Delta r = r_{\text{mut}} - r_{\text{wt}} > 0$ ($\text{d}^{-1}$ or $\text{passage}^{-1}$) by either accelerating the cell cycle or suppressing apoptosis/differentiation exit.

Suppose a population begins at time $t = 0$ with a tiny aneuploid subclone fraction $f_0 \ll 1$ competing against wild-type cells ($1 - f_0$) under shared carrying capacity or serial dilution. The ratio $u(t) = f(t) / [1 - f(t)]$ grows exponentially at rate $\Delta r$:

$$\frac{du}{dt} = \Delta r \, u \implies \ln\!\left[\frac{f(t)}{1 - f(t)}\right] = \ln\!\left[\frac{f_0}{1 - f_0}\right] + \Delta r \, t.$$

Solving explicitly for the mutant fraction $f(t)$ yields the **logistic selective sweep equation**:

$$f(t) = \frac{f_0 e^{\Delta r \, t}}{1 - f_0 + f_0 e^{\Delta r \, t}} = \frac{1}{1 + \left(\frac{1 - f_0}{f_0}\right) e^{-\Delta r \, t}}.$$

Two practical consequences follow directly from this logistic curve:
1. **Detection-limit lag followed by rapid takeover:** While $f(t) < 0.05$–$0.10$, low-resolution bulk karyotyping or SNP arrays frequently miss the emerging variant. Once the mutant crosses $f \approx 0.10$, it races across the steepest part of the logistic curve (passing $f = 0.50$ at $t_{50} = \frac{1}{\Delta r}\ln\!\left(\frac{1 - f_0}{f_0}\right)$ and $f = 0.90$ soon after).
2. **Mitotic-index illusion:** A small per-division advantage $\Delta r$ compounds over passages, so an apparently stable culture at $P = 10$ can become $> 80\%$ mutant by $P = 25$ without any sudden jump in mutation rate.

## 3. Distinguishing Selective Advantage from Bottleneck Drift

How can an analyst distinguish a genuine selective sweep ($\Delta r > 0$) from a neutral founder bottleneck?
- **Deterministic recurrence across parallel sublines:** A neutral variant fixed by a random bottleneck appears unpredictably across independent parallel lineages, whereas a selective driver variant sweeps reproducibly along the same logistic trajectory $\Delta r$ across replicate sublines once present.
- **Continuous trajectory check:** Measuring $f(t)$ at multiple timepoints tests linearity of $\text{logit}(f) = \ln[f/(1-f)]$ versus time: a constant positive slope estimates $\Delta r$ directly, whereas a bottleneck produces a step jump followed by flat allele frequency ($\Delta r \approx 0$).

## 4. Worked Example: Logistic Sweep Takeover and Midpoint Time

Consider synthetic stem-cell line `SynthGenom-12A` seeded with an initially rare aneuploid subclone at $f_0 = 0.010$ ($1.0\%$) that carries a net growth advantage $\Delta r = 0.12\text{ d}^{-1}$ over wild-type cells:

1. **Takeover midpoint ($f = 0.50$):**
   $$t_{50} = \frac{1}{0.12} \ln\!\left(\frac{0.990}{0.010}\right) = \frac{\ln(99)}{0.12} = \frac{4.5951}{0.12} = 38.29\text{ d}.$$
2. **Mutant fraction at $t = 30.0\text{ d}$:**
   $$f(30.0) = \frac{1}{1 + 99\,e^{-0.12 \times 30.0}} = \frac{1}{1 + 99\,e^{-3.60}} = \frac{1}{1 + 99(0.027324)} = \frac{1}{1 + 2.7050} = 0.2699 \quad (27.0\%).$$
   Notice that in the first $20\text{ d}$ ($f(20.0) = \frac{1}{1 + 99 e^{-2.4}} = 0.1001$), the subclone barely reaches $10\%$, yet over the next $18.3\text{ d}$ it crosses $50\%$, and by $t = 50\text{ d}$ it reaches $1 / (1 + 99 e^{-6.0}) = 0.8029$ ($80.3\%$).
3. **Neutral passage burden comparison:** Meanwhile, with $M_0 = 50$, $\mu = 1.2\text{ SNVs/div}$, and $d_{\text{div}} = 3.0\text{ div/passage}$, $P = 25$ passages yields $M(25) = 50 + 1.2(3.0)(25) = 140\text{ SNVs/cell}$.

## 5. Model Assumptions and Non-Operational Boundaries

The logistic sweep equation assumes density-independent relative fitness difference $\Delta r$, infinite population size above the establishment threshold ($N f_0 \gg 1/\Delta s$, ignoring early stochastic loss), and no frequency-dependent niche interactions. All parameters are synthetic mathematical models; this module supplies no laboratory cytogenetics assay, GMP cell-bank release criterion, or clinical risk threshold.
