# Hidden Markov Models: Viterbi & Forward Decoding for Motif & Gene Finding

## Learning aims

Genomic sequences are piecewise heterogeneous: CpG islands alternate with GC-poor intergenic DNA, exons alternate with introns separated by donor and acceptor splice sites, and transmembrane protein segments alternate with cytoplasmic and extracellular loops. Hidden Markov Models (HMMs) provide a unified probabilistic architecture for segmenting sequences into latent biological states. This module formulates discrete-time HMMs, derives the Viterbi maximum-a-posteriori path algorithm, the Forward total-likelihood algorithm, and the Backward posterior-decoding recurrence, and analyzes log-space scaling to prevent floating-point underflow.

## Formal specification of a biological HMM

A discrete HMM is defined by a five-tuple $\mathcal{M} = (\mathcal{Q}, \Sigma, \pi, A, E)$:
- A finite set of hidden biological states $\mathcal{Q} = \{1, 2, \dots, K\}$ (for example, $K = 2$ states: `I` for CpG island and `B` for background).
- An emission alphabet $\Sigma$ (e.g., $\{A, C, G, T\}$).
- Initial state probabilities $\pi_k = P(z_1 = k)$ with $\sum_{k=1}^{K} \pi_k = 1$.
- State transition probabilities $a_{kl} = P(z_t = l \mid z_{t-1} = k)$ with $\sum_{l=1}^{K} a_{kl} = 1$ for every $k \in \mathcal{Q}$.
- Emission probabilities $e_k(b) = P(x_t = b \mid z_t = k)$ with $\sum_{b \in \Sigma} e_k(b) = 1$ for every $k \in \mathcal{Q}$.

Given an observed sequence $x = x_1 \cdots x_L$ and a candidate hidden state path $z = z_1 \cdots z_L$, the Markov property and conditional emission independence yield the exact joint probability:

$$P(x, z) = \pi_{z_1} e_{z_1}(x_1) \prod_{t=2}^{L} a_{z_{t-1}, z_t} e_{z_t}(x_t).$$

Wait-time (sojourn-time) duration in a single state $k$ with self-transition probability $a_{kk} \in (0, 1)$ is automatically **geometric**:

$$P(\text{stay exactly } d \text{ steps in state } k) = a_{kk}^{d-1}(1 - a_{kk}), \qquad \mathbb{E}[d] = \frac{1}{1 - a_{kk}}.$$

Understanding this geometric dwell-time constraint is essential: real bacterial open reading frames or human exons rarely follow a memoryless geometric length distribution (whose mode is $d = 1$), which motivates generalized semi-Markov HMMs (GHMMs) in practical eukaryotic gene finders.

## Derivation: Viterbi, Forward, and Posterior decoding recurrences

Three core inference problems arise in biological HMM analysis, each solved in $O(L K^2)$ time by dynamic programming over the $K \times L$ trellis.

### 1. Viterbi decoding (single most probable state path)

We seek $z^* = \arg\max_{z} P(x, z)$. Define $v_l(t) = \max_{z_1, \dots, z_{t-1}} P(x_1 \cdots x_t, z_1 \cdots z_{t-1}, z_t = l)$. Taking logarithms prevents numerical underflow (a product of $10^{4}$ nucleotide probabilities is smaller than $10^{-6000}$, well below IEEE 754 double precision):

$$\begin{aligned}
V_l(1) &= \ln \pi_l + \ln e_l(x_1), \\
V_l(t) &= \ln e_l(x_t) + \max_{k \in \mathcal{Q}} \big[ V_k(t-1) + \ln a_{kl} \big], \qquad t = 2, \dots, L, \\
\mathrm{ptr}_l(t) &= \arg\max_{k \in \mathcal{Q}} \big[ V_k(t-1) + \ln a_{kl} \big].
\end{aligned}$$

The joint log-probability of the optimal path is $\max_l V_l(L)$, and backtracking via $\mathrm{ptr}$ recovers $z^*$.

### 2. Forward algorithm (exact marginal sequence likelihood)

Summing $P(x, z)$ over all $K^L$ possible hidden paths yields the exact marginal likelihood $P(x) = \sum_{z} P(x, z)$, required for model comparison (e.g., comparing a gene HMM against a background HMM). Define the forward variable $f_l(t) = P(x_1 \cdots x_t, z_t = l)$:

$$\begin{aligned}
f_l(1) &= \pi_l e_l(x_1), \\
f_l(t) &= e_l(x_t) \sum_{k=1}^{K} f_k(t-1) a_{kl}, \qquad t = 2, \dots, L, \\
P(x) &= \sum_{l=1}^{K} f_l(L).
\end{aligned}$$

In log space, the sum is computed stably using the log-sum-exp identity:

$$\ln\!\left(\sum_{k=1}^{K} \exp(u_k)\right) = m + \ln\!\left(\sum_{k=1}^{K} \exp(u_k - m)\right), \qquad m = \max_k u_k.$$

Notice the structural duality: replacing $\max$ in Viterbi with $\sum$ converts optimal-path decoding into exact total-likelihood summation over all $K^L$ paths.

### 3. Backward algorithm and posterior decoding

Define the backward variable $b_k(t) = P(x_{t+1} \cdots x_L \mid z_t = k)$, initialized at $b_k(L) = 1$ and computed backwards via

$$b_k(t) = \sum_{l=1}^{K} a_{kl} e_l(x_{t+1}) b_l(t+1), \qquad t = L-1, \dots, 1.$$

Multiplying forward and backward variables gives the **exact posterior state probability** at every single sequence position $t$:

$$P(z_t = k \mid x) = \frac{f_k(t) b_k(t)}{P(x)}.$$

Posterior decoding ($\hat{z}_t = \arg\max_k P(z_t = k \mid x)$) maximizes the expected number of correctly labeled positions, whereas Viterbi maximizes the probability of getting the *entire* path exact. When many nearly optimal paths share a common state at position $t$, posterior decoding can outperform Viterbi—though the position-wise argmax sequence is not guaranteed to follow only nonzero transitions in $A$.

## Fully worked example

Consider a synthetic two-state GC-island HMM with states `H` (GC-rich) and `L` (AT-rich), initial distribution $\pi_H = 0.5$, $\pi_L = 0.5$, symmetric transitions $a_{HH} = 0.80$, $a_{HL} = 0.20$, $a_{LL} = 0.80$, $a_{LH} = 0.20$, and emissions over $\{G/C, A/T\}$ condensed as $e_H(\mathrm{GC}) = 0.80$, $e_H(\mathrm{AT}) = 0.20$, $e_L(\mathrm{GC}) = 0.20$, $e_L(\mathrm{AT}) = 0.80$. Let the observed two-base synthetic symbol string be $x = (\mathrm{GC}, \mathrm{AT})$.

1. **Step $t = 1$ ($x_1 = \mathrm{GC}$):**

$$\begin{aligned}
f_H(1) = v_H(1) &= 0.5 \times 0.80 = 0.40, \\
f_L(1) = v_L(1) &= 0.5 \times 0.20 = 0.10.
\end{aligned}$$

2. **Viterbi step $t = 2$ ($x_2 = \mathrm{AT}$):**

$$\begin{aligned}
v_H(2) &= e_H(\mathrm{AT}) \max\big(0.40 \times 0.80,\; 0.10 \times 0.20\big) = 0.20 \times 0.32 = 0.064 \quad (\text{from } H), \\
v_L(2) &= e_L(\mathrm{AT}) \max\big(0.40 \times 0.20,\; 0.10 \times 0.80\big) = 0.80 \times 0.08 = 0.064 \quad (\text{tie: } H \text{ or } L).
\end{aligned}$$

Thus paths `HH`, `HL`, and `LL` all tie at Viterbi path probability $0.064$, whereas `LH` has probability $0.10 \times 0.20 \times 0.20 = 0.004$.

3. **Forward marginal likelihood $P(x)$ at $t = 2$:**

$$\begin{aligned}
f_H(2) &= 0.20 \times (0.40 \times 0.80 + 0.10 \times 0.20) = 0.20 \times (0.32 + 0.02) = 0.068, \\
f_L(2) &= 0.80 \times (0.40 \times 0.20 + 0.10 \times 0.80) = 0.80 \times (0.08 + 0.08) = 0.128, \\
P(x) &= f_H(2) + f_L(2) = 0.068 + 0.128 = 0.196.
\end{aligned}$$

Notice the crucial quantitative lesson: even though `HH` and `HL` have identical Viterbi score ($0.064$), the **posterior probability of ending in state `L`** at $t = 2$ is $f_L(2) / P(x) = 0.128 / 0.196 = 0.6531$ ($65.3\%$), nearly double state `H` ($0.068 / 0.196 = 0.3469$), because *two* strong paths (`HL` and `LL`) converge onto state `L` at position $2$!

4. **Expected sojourn length in state `H`:**
   With $a_{HH} = 0.80$, the geometric mean run length is $\mathbb{E}[d_H] = 1 / (1 - 0.80) = 5.0$ bases.

## Regimes, model breakdown and non-clinical scope

Standard first-order HMMs excel at fast linear-time ($O(L K^2)$) segmentation of genomic features (CpG islands, profile HMM protein domains such as Pfam models, and prokaryotic gene calling). They break down when:
- Biological state durations are strongly non-geometric (requiring explicit-duration semi-Markov HMMs).
- Long-range dependencies exist between distant positions, such as nested RNA stem-loop base pairing or enhancer-promoter chromatin looping across tens of kilobases.
- Parameter estimation via unsupervised Baum-Welch (Expectation-Maximization) gets trapped in poor local likelihood optima or assigns states that fail to correspond to biological annotations unless labeled training segments or strong priors are supplied.

All state transition tables, emission distributions, and synthetic sequences in this module are synthetic-original educational models. They are strictly formative and non-clinical and must not be used for clinical exon/splice-site pathogenicity prediction or diagnostic genome annotation.
