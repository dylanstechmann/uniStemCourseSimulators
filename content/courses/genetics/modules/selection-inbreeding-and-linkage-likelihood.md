# Selection, inbreeding and linkage likelihood

The [Hardy–Weinberg reading](05-allele-frequencies-and-hardy-weinberg.md) counts alleles and compares genotype proportions at one sampling stage. Population change requires a model connecting stages. A separate linkage question asks how a series of informative transmissions compares with independent assortment. Both problems require normalized probabilities, but their denominators and assumptions differ. This reading develops each model before using fictional examples. It makes no claims about human populations or anyone's genetic risk.

## Follow the life cycle before writing a recurrence

Let $q$ be the frequency of allele $a$ in gametes, $p = 1 - q$ the frequency of allele $A$, and assume random union produces zygotes $AA$, $Aa$, and $aa$ at Hardy–Weinberg proportions $p^2$, $2pq$, and $q^2$. Assign relative survival/reproductive weights $w_{AA}$, $w_{Aa}$, and $w_{aa}$ for the transition from zygotes to the contributing adult gene pool. The unnormalized adult contributions are $p^2 w_{AA}$, $2pq w_{Aa}$, and $q^2 w_{aa}$, and their sum is the population mean fitness:

$$
\bar{w} = p^2 w_{AA} + 2pq w_{Aa} + q^2 w_{aa}.
$$

When $\bar{w} > 0$, normalize each adult genotype contribution by $\bar{w}$. The allele frequency $q_s$ after selection, and the one-generation selective allele-frequency change $\Delta q = q_s - q$ (with $\Delta p = -\Delta q$), are:

$$
q_s = \frac{pq w_{Aa} + q^2 w_{aa}}{\bar{w}}, \qquad \Delta q = q_s - q = \frac{pq\,\big[p(w_{Aa} - w_{AA}) + q(w_{aa} - w_{Aa})\big]}{\bar{w}}, \qquad \Delta p = -\Delta q.
$$

The heterozygote term contributes one $a$ copy per two alleles, which cancels the factor of $2$ in $2pq$. Leaving out normalization ($\bar{w}$) makes genotype frequencies sum to less than $1$ and confuses loss of individuals with change in allele frequency. Relative weights may combine survival and reproduction in this ideal model; they are stipulated coefficients, not moral or medical values.

If bidirectional mutation occurs after selection during gamete production—with probability $u$ for $A \to a$ and $v$ for $a \to A$—the next generation's gametic allele frequency is:

$$
q' = q_s(1 - v) + (1 - q_s)u.
$$

Changing the order of mutation and selection changes the exact recurrence. State the life-cycle order explicitly whenever comparing an approximation against a simulation. Random mating then regenerates the next zygote proportions from $q'$.

In a finite diploid population of effective size $N_e$, random gamete sampling introduces **Wright–Fisher genetic drift** around the deterministic expectation. Under pure neutral drift ($w_{AA} = w_{Aa} = w_{aa} = 1$, $u = v = 0$), the allele count $2N_e p'$ is drawn from $\mathrm{Binomial}(2N_e, p)$, so the single-generation change $\Delta p = p' - p$ has zero mean and binomial sampling variance:

$$
\mathbb{E}[\Delta p] = 0, \qquad \mathrm{Var}(\Delta p) = \frac{p(1 - p)}{2N_e}, \qquad H_t = H_0\left(1 - \frac{1}{2N_e}\right)^t,
$$

where expected heterozygosity $H_t$ decays geometrically at rate $1/(2N_e)$ per generation. The worked calculations below remain purely deterministic one-locus recurrences (the infinite-population limit $N_e \to \infty$); finite-population drift is omitted from the numerical ledgers here.

## Worked normalized selection example

Take $q = 0.2$ ($p = 0.8$), $w_{AA} = 1$, $w_{Aa} = 0.9$, and $w_{aa} = 0.6$. Initial zygote proportions are $(p^2, 2pq, q^2) = (0.64, 0.32, 0.04)$. Multiplying by fitness weights gives adult contributions $(0.64, 0.288, 0.024)$, so:

$$
\begin{aligned}
\bar{w} &= 0.64 + 0.288 + 0.024 = 0.952, \\
q_s &= \frac{0.144 + 0.024}{0.952} = \frac{0.168}{0.952} \approx 0.17647059.
\end{aligned}
$$

Applying forward mutation $u = 0.001$ and $v = 0$ after selection yields $q' = q_s + (1 - q_s)(0.001) \approx 0.17729412$. Mutation raises the post-selection frequency slightly; it does not undo the selective drop ($\Delta q \approx -0.0235$) in this example.

A rehearsal uses $q = 0.3$ ($p = 0.7$), weights $(1, 0.8, 0.5)$, followed by $u = 0.002$ and $v = 0.001$. The weighted genotype contributions are $(0.49, 0.336, 0.045)$, summing to $\bar{w} = 0.871$, with weighted $a$-allele contribution $0.168 + 0.045 = 0.213$:

$$
q_s = \frac{0.213}{0.871} \approx 0.2445465, \qquad q' = q_s(1 - 0.001) + (1 - q_s)(0.002) = 0.997\,q_s + 0.002.
$$

Check that every frequency stays inside $[0, 1]$ and that normalized adult genotype proportions sum to $1$.

## Mutation–selection balance is an approximation with a boundary

For a deleterious allele with selection coefficient $s > 0$ and dominance $h$ ($w_{AA} = 1$, $w_{Aa} = 1 - hs$, $w_{aa} = 1 - s$), unidirectional forward mutation $u \ll s$ ($v = 0$) balances selective loss at an equilibrium $\hat{q}$ where mutational gain $(1 - q_s)u \approx u$ offsets selective removal $|\Delta q|$:

$$
\begin{aligned}
\text{Completely recessive }(h = 0):\quad & |\Delta q| \approx sq^2 \implies \hat{q} \approx \sqrt{\frac{u}{s}}, \\
\text{Partially dominant }(h > 0,\; q \ll h):\quad & |\Delta q| \approx hsq \implies \hat{q} \approx \frac{u}{hs}.
\end{aligned}
$$

For a fully recessive disadvantage ($w_{AA} = w_{Aa} = 1$, $w_{aa} = 1 - s$), rare $a$ alleles are sheltered in heterozygotes, so the equilibrium scales as the square root $\sqrt{u/s}$ rather than linearly in $u$. Do not apply the recessive square-root formula to a partially dominant model.

For $u = 8 \times 10^{-6}$ ($0.000008$) and $s = 0.5$, the recessive approximation gives:

$$
\hat{q} \approx \sqrt{\frac{8 \times 10^{-6}}{0.5}} = \sqrt{16 \times 10^{-6}} = 0.004.
$$

This closed-form approximation is not an exact fixed point of every life-cycle recurrence order. Iterate the declared exact recurrence, evaluate its residual $|q' - \hat{q}|$ at that approximation, and explain the difference. A measured allele frequency cannot by itself identify mutation input, selective coefficients, migration and demographic history; several processes can produce a similar snapshot. This lesson uses no disease-specific selection estimates or historical population claims.

## Inbreeding changes genotype association before it changes allele counts

In Wright's identity-by-descent mixture model, two alleles in an individual are identical by descent from one ancestral draw with probability $F \in [0, 1]$, and independent draws from the allele pool with probability $1 - F$:

$$
P(AA) = p^2 + Fpq, \qquad P(Aa) = 2pq(1 - F), \qquad P(aa) = q^2 + Fpq.
$$

Checking the two conservation identities shows directly that inbreeding shifts homozygosity without altering allele frequencies:

$$
\begin{aligned}
P(AA) + P(Aa) + P(aa) &= (p^2 + 2pq + q^2) + Fpq(1 - 2 + 1) = 1, \\
P(aa) + \frac{1}{2}P(Aa) &= q^2 + Fpq + pq(1 - F) = q(q + p) = q.
\end{aligned}
$$

Inbreeding increases homozygosity for both alleles symmetrically ($+Fpq$ to $AA$ and $+Fpq$ to $aa$, offsetting $-2Fpq$ in $Aa$). Here $F$ is a stipulated ancestry-mixture parameter; a heterozygote-deficit statistic from a pooled sample does not uniquely estimate pedigree inbreeding, because population structure and genotyping error produce a similar deficit.

For $q = 0.2$ ($p = 0.8$) and $F = 0.125$, $Fpq = 0.02$, so genotype proportions become $(0.66, 0.28, 0.06)$, preserving $0.06 + 0.28/2 = 0.20$. For rehearsal $q = 0.1$ ($p = 0.9$) and $F = 0.2$, $Fpq = 0.018$, giving $(0.828, 0.144, 0.028)$. An incorrect formula adds $Fq$ only to $aa$ and leaves the other classes unchanged, violating total probability $1$. If selection is then applied, use these actual pre-selection genotype proportions rather than Hardy–Weinberg proportions: inbreeding exposes recessive homozygotes and thereby accelerates subsequent selection even though the mating step itself preserves $q$.

## Linkage evidence uses informative transmissions

Suppose phase is known in a stipulated cross, each scored meiosis is independent, genotypes are error-free, and recombinant ($R$) versus nonrecombinant ($NR$) transmissions are unambiguous. The binomial likelihood at recombination fraction $\theta \in [0, 0.5]$ is proportional to $\theta^R (1 - \theta)^{NR}$. Comparing linkage at $\theta$ against independent assortment ($\theta = 0.5$) defines the base-$10$ **LOD score** $Z(\theta)$:

$$
Z(\theta) = \log_{10}\!\left(\frac{\theta^R (1 - \theta)^{NR}}{0.5^{R + NR}}\right) = R\log_{10}(2\theta) + NR\log_{10}\!\big(2(1 - \theta)\big).
$$

The common binomial coefficient $\binom{R + NR}{R}$ cancels. Maximizing $Z(\theta)$ over the physically admissible domain $\theta \in [0, 0.5]$ yields the constrained maximum-likelihood estimate:

$$
\hat{\theta} = \min\!\left(\frac{R}{R + NR},\; 0.5\right).
$$

With $R = 2$ and $NR = 18$ ($\hat{\theta} = 2/20 = 0.10$), evaluating at $\theta = 0.10$ gives:

$$
Z(0.10) = 2\log_{10}(0.20) + 18\log_{10}(1.80) \approx -1.39794 + 4.59491 = 3.19697.
$$

This is a log-likelihood ratio comparing two explicitly specified transmission models; it is **not** a posterior probability that a gene causes a phenotype. A larger positive $Z(\theta)$ favors the proposed $\theta$ over independent assortment ($\theta = 0.5$) under the model. Searching over markers or $\theta$, uncertain phase, shared family structure, incomplete penetrance and genotyping errors complicate interpretation. Conventional evidence thresholds are neither a guarantee of causality nor a substitute for a declared analysis plan.

For $R = 3$ and $NR = 17$, the constrained likelihood peaks at $\hat{\theta} = 3 / (3 + 17) = 0.15$; evaluate $Z(0.15)$ directly. If the observed recombinant fraction exceeds $0.5$ (for example $R = 24$, $NR = 16$), the constrained maximum sits at the boundary $\hat{\theta} = 0.5$ where $Z(0.5) = 0$, rather than at an inadmissible $\theta > 0.5$. Computing log-likelihoods directly avoids floating-point underflow when multiplying many small probabilities, and boundary points $\theta \in \{0, 1\}$ require handling zero exponents ($0^0 = 1$) and impossible observations explicitly in code.

## Work across the models

The [population/linkage assignment](../assignments/coursework-03-population-and-linkage.md) asks for a declared life cycle, exact iteration, approximation comparison, genotype conservation check and separate linkage likelihood calculation. Keep the models separate: a population allele frequency $q$ is not a recombination fraction $\theta$, mean fitness $\bar{w}$ is not a likelihood, and a linkage LOD score $Z(\theta)$ is not an expression effect size.

MIT OCW [7.03 Genetics, Fall 2004 calendar](https://ocw.mit.edu/courses/7-03-genetics-fall-2004/pages/calendar/) and [lecture-note index](https://ocw.mit.edu/courses/7-03-genetics-fall-2004/pages/lecture-notes/) are link-only references for mutation/selection, inbreeding and linkage evaluation scope. Derivations and all inputs here are original, developed with substantial AI assistance; no source exercise, disease example or dataset was imported. These idealized one-locus and known-phase models omit drift, migration, multi-locus interactions and real pedigree ascertainment. Workload and qualified review remain open; the course remains partial and unreviewed.
