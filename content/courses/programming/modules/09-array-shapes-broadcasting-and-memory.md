# Array shapes, broadcasting and memory-aware reductions

**Status:** original formative instruction with substantial AI assistance. Arrays and timings discussed here are synthetic. The aim is to explain how a compact numerical expression can run successfully while subtracting the wrong baseline. Prerequisites are input contracts, loop tracing and the preserved algorithmic-cost lesson.

## Learning objectives

1. Predict the shape and selected values of an elementwise array operation.
2. Distinguish sample and channel reductions, paired differences and outer differences.
3. Estimate array memory and identify aliasing or chunking decisions that preserve meaning.

## Shape is part of the scientific contract

Let a recording matrix $\mathbf{X} \in \mathbb{R}^{N \times C}$ have shape $(N, C) = (\text{samples}, \text{channels})$. Each row $i \in \{0, \dots, N-1\}$ is one time sample and each column $j \in \{0, \dots, C-1\}$ is one sensor channel. This interpretation belongs in the function contract and report metadata, rather than being inferred from a plot. A vector of channel baselines $\mathbf{b} \in \mathbb{R}^C$ has shape $(C,)$. Subtracting it from $\mathbf{X}$ applies each channel's baseline to every sample ($X'_{ij} = X_{ij} - b_j$). A vector of sample corrections $\mathbf{s} \in \mathbb{R}^N$ has a completely different meaning ($X''_{ij} = X_{ij} - s_i$), even if $N = C$.

NumPy aligns trailing dimensions when broadcasting. Given two arrays with right-aligned shapes $(a_1, \dots, a_d)$ and $(b_1, \dots, b_d)$ (left-padded with $1$s to equal rank $d$), broadcasting succeeds if and only if each axis $k$ satisfies

$$
a_k = b_k \quad \text{or} \quad \min(a_k, b_k) = 1, \qquad c_k = \max(a_k, b_k).
$$

For shapes $(4, 3)$ and $(3,)$ (padded to $(1, 3)$), the trailing dimension $3$ matches and the leading $1$ expands to $4$, giving result shape $(4, 3)$. For $(4, 3)$ and $(4,)$ (padded to $(1, 4)$), the trailing dimensions $3$ and $4$ conflict and raise a shape error. Reshaping the sample vector to $(4, 1)$ makes its intended application explicit, yielding $(4, 3)$ with entry $X_{ij} - s_i$. These rules determine computational compatibility; they do not determine which correction is scientifically appropriate.

A square array ($N = C$) is particularly dangerous. A $(3,)$ vector can broadcast across a $(3, 3)$ matrix without an error regardless of whether it contains channel or sample values. The software cannot read the variable's meaning. A miniature nonsquare test ($N \ne C$) with distinct values on both axes exposes many errors that symmetric or constant arrays conceal.

## Reductions discard an axis

For a matrix $\mathbf{X} \in \mathbb{R}^{N \times C}$ of samples by channels, reducing over `axis=0` averages across samples to produce one value per channel, reducing over `axis=1` averages across channels to produce one value per sample, and the unindexed scalar mean pools both axes:

$$
\bar{x}_{\text{chan},j} = \frac{1}{N}\sum_{i=0}^{N-1} X_{ij} \;\;(\text{axis }0), \qquad
\bar{x}_{\text{samp},i} = \frac{1}{C}\sum_{j=0}^{C-1} X_{ij} \;\;(\text{axis }1), \qquad
\bar{x} = \frac{1}{NC}\sum_{i=0}^{N-1}\sum_{j=0}^{C-1} X_{ij}.
$$

None of those operations is inherently correct. The intended comparison determines the unit of analysis and the axis to retain.

Missingness changes reductions too. This lesson assumes all selected entries are finite; an actual pipeline needs an explicit missing-value policy and counts for each output. Automatically ignoring missing entries can give different denominators $N_j$ to different channels. A result with the right shape can still compare means based on different observation sets.

The following original example makes the axes visible. It uses a small array so that each number can be checked by hand.

```python
import numpy as np

signal = np.array([[10., 100.], [14., 104.], [18., 108.]])
channel_baseline = np.array([10., 100.])
corrected = signal - channel_baseline
channel_means = corrected.mean(axis=0)
sample_means = corrected.mean(axis=1)
```

The corrected rows are $[0, 0]$, $[4, 4]$ and $[8, 8]$. Channel means are $[4, 4]$, while sample means are $[0, 4, 8]$. Both outputs are reasonable summaries of this construction, but they answer different questions. A global mean of $4$ would erase the time trend. Here the channels are intentionally parallel; another fixture with unequal channel increments checks that an implementation has not merely reproduced this special symmetry.

## Pairing is different from an outer operation

For paired baseline $\mathbf{a} = [1, 2, 3]$ and follow-up $\mathbf{b} = [2, 4, 8]$, the elementwise paired difference vector $\boldsymbol{\Delta} \in \mathbb{R}^3$ contrasts sharply with the $(3, 3)$ outer difference matrix $\mathbf{D} \in \mathbb{R}^{3 \times 3}$ created by broadcasting column $(3, 1)$ against row $(3,)$:

$$
\Delta_i = b_i - a_i \implies \boldsymbol{\Delta} = [1, 2, 5], \qquad
D_{ij} = b_i - a_j \implies \mathbf{D} = \begin{bmatrix} 1 & 0 & -1 \\ 3 & 2 & 1 \\ 7 & 6 & 5 \end{bmatrix}.
$$

The mean paired change is $\frac{1}{3}(1 + 2 + 5) = \frac{8}{3}$. Reshaping follow-up to $(3, 1)$ and subtracting baseline produces a $(3, 3)$ grid of every follow-up against every baseline. Its $9$ entries are not $9$ independent paired observations (even though the average of all $9$ entries also happens to equal $\bar{b} - \bar{a} = \frac{8}{3}$). Broadcasting has created comparisons, not new samples.

An outer distance matrix can be intentional, but its storage grows quadratically. For an $N \times M$ array of `float64` elements ($b_{\text{elem}} = 8\;\text{bytes}$ each), the payload memory footprint is

$$
M_{\text{bytes}} = N \cdot M \cdot b_{\text{elem}} = 2000 \times 3000 \times 8\;\text{B} = 4.8 \times 10^7\;\text{B} = 48\;\text{MB} \approx 45.78\;\text{MiB},
$$

using decimal megabytes ($1\;\text{MB} = 10^6\;\text{B}$) versus binary mebibytes ($1\;\text{MiB} = 2^{20}\;\text{B} = 1{,}048{,}576\;\text{B}$). Temporaries, object overhead and inputs add to that cost. Decimal $\text{MB}$ and binary $\text{MiB}$ are different reporting scales; name the one used.

Chunking an outer calculation limits peak memory when the final goal is a reduction. Partitioning the rows into blocks $I_1, \dots, I_B$ of size at most $K$ computes the exact global mean using only $O(K M)$ temporary memory:

$$
\bar{D} = \frac{1}{NM}\sum_{b=1}^{B} \sum_{i \in I_b} \sum_{j=0}^{M-1} D_{ij},
$$

retaining a running sum and count rather than storing all $NM$ entries simultaneously. A scientifically equivalent chunked reduction must include each intended comparison once and preserve the denominator $NM$. Benchmarking then addresses implementation cost after correctness has been established.

## Worked example

Compare sample corrections $\mathbf{s} = [1, 2, 3]$ against the same $3 \times 2$ signal matrix. Reshaping $\mathbf{s}$ to a $(3, 1)$ column and subtracting gives rows $[9, 99]$, $[12, 102]$ and $[15, 105]$. The overall mean becomes $(9 + 99 + 12 + 102 + 15 + 105)/6 = 342/6 = 57$. Using channel baselines instead gave overall mean $4$. These are different operations with different metadata, not competing estimates of one quantity. A shape assertion plus a hand-check of the first and last row can distinguish them.

A slice may share storage with its parent array. If a preprocessing stage needs an independent buffer, an explicit copy avoids changing the raw matrix through a view. Checking that the original signal remains unchanged after transformation provides a behavioral test; merely checking a variable name such as `cleaned` does not prove independence. An advanced-index selection often copies, while basic slicing often returns a view, so the actual operation matters.

## Common mistakes

Treating successful broadcasting as scientific validation, swapping axes, inventing replicate counts from an outer grid, and reporting memory without its unit all mislead. Another mistake is vectorizing first and testing only with equal dimensions ($N = C$). Small rectangular fixtures and preserved raw inputs make silent errors easier to see.

## Limits of this lesson

Examples assume finite `float64` arrays and known axis meanings. Distributed arrays, masked data, sparse matrices and hardware performance need further work. The formative items assess shapes, values and design decisions without executing learner code. No performance claim describes actual hardware. The [NumPy broadcasting reference](https://numpy.org/doc/stable/user/basics.broadcasting.html) is link-only; no examples or figures are imported. Original instruction and code are CC BY 4.0, unreviewed, and provide no evidence of a complete programming course.
