# Mutation rates, the fluctuation test and somatic mutation with age

New mutations are the raw material of evolution, the source of many genetic diseases and, in the body's own cells, one of the processes that accumulate with age. Measuring how often they happen is harder than it sounds, because a mutation that occurs early in a growing population is copied into many descendants. This lesson shows how mutation rates are estimated from parallel cultures, how the classic fluctuation test of Luria and Delbrück (1943) used the spread of mutant counts to show that mutations arise before selection, and how sequencing now counts the mutations that accumulate in human stem cells during life.

## Learning objectives

By the end of this lesson, you should be able to:

1. Estimate a mutation rate from the fraction of parallel cultures that contain no mutants, using the Poisson zero class.
2. Explain how the fluctuation test distinguishes mutations that arise before selection from mutations induced by it, using the variance of mutant counts across cultures.
3. Calculate somatic mutation accumulation from a per-year rate and evaluate what mutation counts in aging stem cells do and do not show.

## Rate versus frequency

The **mutation rate** $\mu$ is the probability of a mutation per cell per division (or per generation). The **mutant frequency** $f$ is the fraction of cells in a population that carry a mutation. They differ because each mutant divides: a mutation in the first few divisions of a culture becomes a large clone, a "jackpot", while one in the last division leaves a single mutant cell. Mutant frequency therefore depends strongly on when mutations happened and is a poor estimate of $\mu$.

## The zero-class ($p_0$) method

Grow $C$ small, independent cultures from tiny inocula ($N_0 \ll N$), each to final size $N$ cells, so that roughly $N - N_0 \approx N$ cell divisions occur in each culture. If mutation events arise independently at rate $\mu$ per cell division with mean $m = \mu N$ mutation events per culture, the number of mutation events $K$ in a culture follows a $\mathrm{Poisson}(m)$ distribution:

$$
P(K = k) = \frac{m^k e^{-m}}{k!}, \qquad p_0 = P(K = 0) = e^{-m}.
$$

Counting the fraction $p_0 = C_0 / C$ of cultures with **zero** mutants bypasses clonal jackpots completely: zero mutation events means zero mutants regardless of subsequent divisions. Inverting $p_0 = e^{-m}$ gives the Luria–Delbrück zero-class estimator:

$$
m = -\ln p_0, \qquad \hat{\mu} = \frac{m}{N} = -\frac{\ln p_0}{N}.
$$

**Synthetic experiment:** $C = 50$ parallel cultures, each grown to $N = 2 \times 10^8$ cells, are plated on a selective medium; $C_0 = 22$ show no resistant colonies. Substituting gives:

$$
p_0 = \frac{22}{50} = 0.44, \qquad m = -\ln(0.44) \approx 0.821, \qquad \hat{\mu} = \frac{0.821}{2 \times 10^8} \approx 4.10 \times 10^{-9},
$$

or $4.10$ per $10^9$ cell divisions. The method is most precise when $p_0$ is well away from both $0$ and $1$ (for example, $0.1 \le p_0 \le 0.7$).

## The fluctuation test

In 1943, bacteria that become resistant to a virus posed a question: does exposure to the virus induce resistance in a few cells, or do resistant mutants arise at random during growth, before any exposure? The two hypotheses make sharply different predictions for the sample **variance-to-mean ratio** (Fano factor) $\mathrm{VMR} = s^2 / \bar{x}$ across cultures of equal final size:

$$
\bar{x} = \frac{1}{C}\sum_{i=1}^{C} x_i, \qquad s^2 = \frac{1}{C - 1}\sum_{i=1}^{C} (x_i - \bar{x})^2, \qquad \mathrm{VMR} = \frac{s^2}{\bar{x}}.
$$

- If exposure **induces** resistance independently in each plated cell with small probability, the mutant count per culture is Poisson-distributed, so $\mathrm{Var}(X) = \mathbb{E}[X]$ and $\mathrm{VMR} \approx 1$.
- If mutations arise **at random before exposure**, cultures in which a mutation occurred early contain large jackpot clones, producing a heavy right tail with $\mathrm{VMR} \gg 1$. Aliquots sampled from a single large culture, by contrast, all share that culture's history and vary only by Poisson sampling noise, so their $\mathrm{VMR}$ stays near $1$.

**Synthetic counts** of resistant colonies: $C = 8$ independent cultures gave $\{0, 1, 0, 2, 0, 0, 13, 0\}$; $8$ aliquots from a single large culture gave $\{1, 3, 2, 0, 3, 4, 1, 2\}$. Both share mean $\bar{x} = 2.0$, yet their variances separate the hypotheses cleanly:

$$
\begin{aligned}
\text{Independent cultures:}\quad & s^2 = \frac{142}{7} \approx 20.3, \qquad \mathrm{VMR} = \frac{20.3}{2.0} \approx 10.1 \gg 1, \\
\text{Single-culture aliquots:}\quad & s^2 = \frac{12}{7} \approx 1.71, \qquad \mathrm{VMR} = \frac{1.71}{2.0} \approx 0.86 \approx 1.
\end{aligned}
$$

The excess variance among independent cultures points to mutations that arose during growth before selection, matching the logic of the original experiment.

## Somatic mutation in aging human cells

Body cells accumulate mutations too. Sequencing of clonal organoid cultures grown from single adult stem cells of the human small intestine, colon and liver found that mutations accumulate steadily with age, at roughly $r \approx 40$ new mutations per year in each tissue examined, with tissue-specific mutation spectra (Blokzijl and colleagues, 2016). Under a linear accumulation model with developmental baseline $M_0$ and coding fraction $f_{\text{coding}}$:

$$
M(t) = M_0 + r t, \qquad M_{\text{coding}}(t) = f_{\text{coding}}\,M(t).
$$

**Synthetic illustration:** setting $M_0 = 0$, $r = 40\text{ yr}^{-1}$, age $t = 75\text{ yr}$, and protein-coding fraction $f_{\text{coding}} = 0.015$ ($1.5\%$ of the genome) gives:

$$
M(75) = 40 \times 75 = 3000\text{ mutations}, \qquad M_{\text{coding}}(75) = 0.015 \times 3000 = 45\text{ coding mutations}.
$$

These counts describe accumulation. On their own they do not show that the mutations cause aging phenotypes: most fall in sequence where they have little effect, and the effect of the rest depends on which genes they hit and whether a mutant cell expands into a clone, as in clonal hematopoiesis (see the geroscience course). Testing a causal role needs experiments that change the mutation burden and measure function.

## Common mistakes

- Estimating a mutation rate $\mu$ from mutant frequency $f$, which jackpots inflate.
- Applying the $p_0$ method when nearly all ($p_0 \approx 0$) or almost no ($p_0 \approx 1$) cultures have mutants.
- Concluding "induced by selection" from a single culture's count; the fluctuation test depends on the variance-to-mean ratio across independent cultures.
- Reading a steady accumulation of somatic mutations as proof that mutations drive aging.
- Forgetting that a per-year rate starting at birth ignores mutations from development, which add an intercept $M_0 > 0$.

## Worked example

**Problem.** In a second synthetic experiment, $C = 40$ cultures each reach $N = 5 \times 10^8$ cells, and $C_0 = 10$ contain no mutants. Estimate the mutation rate.

**Step 1.** Compute the zero-class fraction and mean mutation events per culture:

$$
p_0 = \frac{10}{40} = 0.25, \qquad m = -\ln(0.25) = \ln 4 \approx 1.386\text{ events per culture}.
$$

**Step 2.** Divide by total divisions $N$:

$$
\hat{\mu} = \frac{1.386}{5 \times 10^8} \approx 2.77 \times 10^{-9}\quad (2.77\text{ per }10^9\text{ cell divisions}).
$$

**Step 3.** Check the conditions: $p_0 = 0.25$ lies in the useful range, the cultures were independent, and resistant mutants are assumed to grow and plate as efficiently as non-mutants. If mutants plate with efficiency $\epsilon < 1$, the observed zero class overestimates $e^{-m}$ and $\hat{\mu}$ is underestimated.

## Limits of this lesson

All counts are synthetic. Modern rate estimates use maximum-likelihood fits of the full distribution of mutant counts rather than the zero class alone. The two references are link-only. The stem-cell figure comes from the paper's abstract; the 1943 paper was checked for its record and title, but its scanned text was not read for this lesson, which describes the experiment in standard textbook terms.
