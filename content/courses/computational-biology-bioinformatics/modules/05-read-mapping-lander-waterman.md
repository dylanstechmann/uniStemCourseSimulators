# Read-Mapping Quality Control & Lander-Waterman Coverage Statistics

## Learning aims

High-throughput short-read and long-read sequencing platforms generate millions to billions of sequence fragments that must be filtered for base-calling quality, mapped back to a reference genome, and audited for coverage uniformity and assembly completeness. Before any differential-expression or variant-calling model is trusted, a computational biologist must verify whether sequencing depth, mapping ambiguity, and base-error rates support the downstream inference. In this module we derive Phred quality-score conversions, Lander-Waterman shotgun coverage statistics, expected gap and contig counts, and read-mapping quality (MAPQ) ambiguity diagnostics.

## Base-calling quality scores (Phred scale) and mapping quality

Base callers emit a logarithmic **Phred quality score** $Q$ quantifying the estimated probability $p_{\mathrm{err}}$ that an individual nucleotide call is erroneous:

$$\begin{aligned}
Q &= -10 \log_{10} p_{\mathrm{err}}, \\
p_{\mathrm{err}} &= 10^{-Q / 10}.
\end{aligned}$$

Thus $Q = 10$ corresponds to $p_{\mathrm{err}} = 0.10$ ($90\%$ accuracy), $Q = 20$ to $p_{\mathrm{err}} = 0.01$ ($99\%$), $Q = 30$ to $p_{\mathrm{err}} = 0.001$ ($99.9\%$), and $Q = 40$ to $p_{\mathrm{err}} = 10^{-4}$ ($99.99\%$). Because a read of length $L$ contains $L$ independent base positions (under an idealized independence assumption), the expected number of base errors in one read is

$$\mathbb{E}[E_{\mathrm{read}}] = \sum_{i=1}^{L} 10^{-Q_i / 10}.$$

Separately, aligners such as BWA-MEM or Bowtie 2 (built on the Burrows-Wheeler Transform and FM-index for $O(L)$ exact seed lookup) assign each aligned read a **Mapping Quality** ($\mathrm{MAPQ}$) using the same Phred formula, where $p_{\mathrm{wrong}}$ is the estimated probability that the read originated from a *different* genomic locus. A read matching two identical paralogous repeats with equal alignment score has $p_{\mathrm{wrong}} \ge 0.5$, yielding $\mathrm{MAPQ} \le -10 \log_{10}(0.5) = 3$ (conventionally reported as $\mathrm{MAPQ} = 0$ for an exact tie). Filtering solely on base quality $Q$ while ignoring $\mathrm{MAPQ}$ retains multi-mapping reads that systematically bias both transcript quantification and variant allele fractions.

## Derivation: Lander-Waterman Poisson coverage and contig-gap equations

Consider shotgun sequencing of a genome of length $G$ bases with $N$ independent, uniformly distributed reads each of length $L$. The average **depth of coverage** (redundancy) is

$$c = \frac{N L}{G}.$$

Fix any single nucleotide coordinate $x \in \{1, \dots, G\}$ (neglecting chromosome-end boundary effects when $G \gg L$). A random read covers position $x$ if its starting coordinate falls within the $L$-base window $[x - L + 1, x]$, which occurs with probability $p_{\mathrm{cov}} = L / G$. Across $N$ independent reads, the number of reads $K$ covering position $x$ follows $\mathrm{Binomial}(N, L/G)$. In the shotgun limit $N \to \infty$, $L/G \to 0$ with $N L / G = c$ fixed, $K$ converges to a **Poisson distribution** with mean $c$:

$$\begin{aligned}
P(K = k) &= \frac{c^k \exp(-c)}{k!}, \qquad k = 0, 1, 2, \dots, \\
P(\text{uncovered base, } K = 0) &= \exp(-c), \\
P(\text{covered at least once, } K \ge 1) &= 1 - \exp(-c).
\end{aligned}$$

To derive the expected number of **contigs** (maximal islands of overlapping reads), define a minimum required overlap of $T$ bases ($0 \le T < L$) to merge two adjacent reads, with effective non-overlap step $\sigma = (L - T) / L = 1 - T / L$. A read initiates the right end of a contig (equivalently, terminates a contig) if no other read starts within the interval of length $L - T$ immediately following its start coordinate. Under the Poisson-process approximation with arrival rate $\lambda_{\mathrm{read}} = N / G = c / L$ reads per base, the probability that no read starts in a window of length $L - T$ is

$$\begin{aligned}
P(\text{no overlapping successor}) &= \exp\!\big(-\lambda_{\mathrm{read}} (L - T)\big) = \exp(-c \sigma).
\end{aligned}$$

Because every contig has exactly one rightmost read, summing this indicator probability over all $N$ reads yields the classical **Lander-Waterman expected contig count** $\mathbb{E}[N_{\mathrm{contigs}}]$:

$$\begin{aligned}
\mathbb{E}[N_{\mathrm{contigs}}] &= N \exp(-c \sigma) = \frac{c G}{L} \exp\!\left(-c \left(1 - \frac{T}{L}\right)\right).
\end{aligned}$$

Notice the non-monotonic shape of $\mathbb{E}[N_{\mathrm{contigs}}]$ as coverage $c$ rises: at very low coverage ($c \sigma < 1$), each new read usually starts a new isolated island so contig count *increases*; once $c \sigma > 1$, new reads predominantly bridge gaps between existing islands, so contig count peaks at $c = 1/\sigma$ and declines exponentially thereafter! The expected length of an uncovered gap between adjacent contigs (for $T = 0$) is $G \exp(-c) / (N \exp(-c)) = G / N = L / c$.

## Fully worked example

A synthetic bacterial genome of length $G = 4.0 \times 10^{6}$ bp is sequenced with $N = 1.6 \times 10^{5}$ uniform short reads of length $L = 150$ bp.

1. **Average coverage depth $c$:**

$$c = \frac{N L}{G} = \frac{1.6 \times 10^{5} \times 150}{4.0 \times 10^{6}} = \frac{2.4 \times 10^{7}}{4.0 \times 10^{6}} = 6.0\times.$$

2. **Expected uncovered fraction and uncovered bases ($K = 0$):**

$$\begin{aligned}
P(K = 0) &= \exp(-6.0) = 0.002479 \quad (0.248\%), \\
\mathbb{E}[\text{uncovered bases}] &= 4.0 \times 10^{6} \times 0.002479 = 9{,}915\ \text{bp}.
\end{aligned}$$

Thus $99.752\%$ of the synthetic genome is covered at least once, yet nearly $10\ \mathrm{kb}$ still remains uncovered purely by Poisson randomness.

3. **Probability of depth at least $3\times$ at a site:**

$$\begin{aligned}
P(K \ge 3) &= 1 - \exp(-6.0)\left(1 + 6.0 + \frac{6.0^2}{2}\right) \\
           &= 1 - 0.002479 \times (1 + 6 + 18) = 1 - 0.06197 = 0.9380 \quad (93.8\%).
\end{aligned}$$

4. **Expected contig count with required overlap $T = 30$ bp:**
   Here $\sigma = 1 - 30 / 150 = 0.80$, so $c \sigma = 6.0 \times 0.80 = 4.80$:

$$\mathbb{E}[N_{\mathrm{contigs}}] = 1.6 \times 10^{5} \times \exp(-4.80) = 1.6 \times 10^{5} \times 0.008230 = 1{,}316.8 \approx 1{,}317\ \text{contigs}.$$

5. **Phred error audit:**
   A $150$-bp read containing $120$ bases at $Q = 30$ ($p_{\mathrm{err}} = 10^{-3}$) and $30$ trailing $3'$-end bases at $Q = 10$ ($p_{\mathrm{err}} = 0.10$) has expected total base errors

$$\mathbb{E}[E_{\mathrm{read}}] = 120 \times 0.001 + 30 \times 0.10 = 0.12 + 3.00 = 3.12\ \text{errors/read}.$$

Trimming the low-quality $3'$ tail cuts expected errors per read by $96\%$ (from $3.12$ down to $0.12$) while sacrificing only $20\%$ of raw bases.

## Regimes, model breakdown and non-clinical scope

The Lander-Waterman Poisson model assumes uniform random fragment sampling across the genome and unambiguous overlap detection. Real sequencing libraries systematically violate both assumptions:
- **PCR amplification and GC-content bias** create overdispersed coverage (variance exceeding the mean $c$), leaving GC-extreme promoters or AT-rich exons far more poorly covered than $\exp(-c)$ predicts.
- **Genomic repeats longer than read length $L$** collapse in de Bruijn or overlap graphs regardless of coverage depth—even $100\times$ short-read coverage cannot span a $5\ \mathrm{kb}$ transposon repeat, requiring paired-end insert spans or long reads ($L > 10\ \mathrm{kb}$).
- **Duplicate reads** inflate nominal coverage $c$ without adding independent sampling molecules; unique molecular identifiers (UMIs) or coordinate deduplication must precede statistical depth calculations.

All read counts, genome sizes, quality scores, and coverage budgets in this module are synthetic-original teaching constructs. This package is strictly formative and non-clinical and does not authorize clinical sequencing QC thresholds, diagnostic depth validation, or wet-lab library preparation protocols.
