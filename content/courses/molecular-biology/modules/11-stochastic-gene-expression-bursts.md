# Stochastic Gene Expression: Telegraph Models, Bursting, Fano Factor, and Noise Decomposition

**Course:** Molecular Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Why Genetically Identical Cells Fluctuate

Isogenic cells sharing identical genomes and uniform environments exhibit wide cell-to-cell variability in mRNA and protein copy numbers. Because transcription and translation operate with small molecule counts ($1$–$2$ gene copies, $1$–$50$ mRNAs), discrete random birth–death events produce irreducible fluctuations even at steady state.

Consider the simplest **constitutive Poisson birth–death** promoter: mRNAs are produced at constant rate $\alpha_m$ and degraded at rate $\gamma_m$. At steady state, copy number $m$ follows a Poisson distribution with mean $\mu_m = \alpha_m / \gamma_m$ and variance $\sigma_m^2 = \mu_m$. Thus, the **Fano factor** (variance-to-mean ratio) equals:

$$F_{\text{Poisson}} = \frac{\sigma_m^2}{\mu_m} = 1, \qquad \eta_{\text{Poisson}}^2 = \frac{\sigma_m^2}{\mu_m^2} = \frac{1}{\mu_m}.$$

Measured mRNA distributions in bacteria and eukaryotes routinely display $F > 1$ (**super-Poissonian noise**), signaling that transcription arrives in **transcriptional bursts** rather than memoryless Poisson arrivals.

## 2. Two-State Telegraph Model: Exact Mean, Variance, and Fano Factor

In the **Peccoud–Ycart two-state telegraph model**, a gene switches stochastically between an inactive OFF state ($G_{\text{off}}$) and an active ON state ($G_{\text{on}}$):

$$G_{\text{off}} \xrightarrow{k_{\text{on}}} G_{\text{on}}, \qquad G_{\text{on}} \xrightarrow{k_{\text{off}}} G_{\text{off}}, \qquad G_{\text{on}} \xrightarrow{k_{\text{tx}}} G_{\text{on}} + M, \qquad M \xrightarrow{\gamma_m} \varnothing.$$

Exact master-equation moments at steady state yield the mean mRNA count $\mu_m$ and exact Fano factor $F_m = \sigma_m^2 / \mu_m$:

$$\mu_m = \frac{k_{\text{on}}}{k_{\text{on}} + k_{\text{off}}} \cdot \frac{k_{\text{tx}}}{\gamma_m}, \qquad F_m = 1 + \frac{k_{\text{off}} \, k_{\text{tx}}}{(k_{\text{on}} + k_{\text{off}})(k_{\text{on}} + k_{\text{off}} + \gamma_m)}.$$

Two important limiting regimes emerge cleanly:
1. **Fast promoter switching ($k_{\text{on}} + k_{\text{off}} \gg k_{\text{tx}}, \gamma_m$):** Promoter occupancy averages out before mRNA turns over, so $F_m \to 1$ (recovering constitutive Poisson noise with effective rate $\alpha_{\text{eff}} = p_{\text{ON}} k_{\text{tx}}$).
2. **Bursting limit ($k_{\text{off}} \gg k_{\text{on}}$ and $k_{\text{off}} \gg \gamma_m$):** The promoter fires brief pulses at **burst frequency** $f_{\text{burst}} \approx k_{\text{on}}$, producing an average **transcriptional burst size** $b_{\text{tx}} = k_{\text{tx}} / k_{\text{off}}$ mRNAs per ON episode. In this limit, the exact Fano factor simplifies directly to:

$$F_m \approx 1 + b_{\text{tx}} = 1 + \frac{k_{\text{tx}}}{k_{\text{off}}}, \qquad \mu_m \approx \frac{k_{\text{on}} \, b_{\text{tx}}}{\gamma_m}.$$

Notice how **burst frequency** ($k_{\text{on}}$) and **burst size** ($b_{\text{tx}}$) separate cleanly: increasing $k_{\text{on}}$ raises mean $\mu_m$ while keeping $F_m \approx 1 + b_{\text{tx}}$ constant (lowering $\eta^2 = F_m / \mu_m$), whereas increasing $k_{\text{tx}}$ raises both $\mu_m$ and $F_m$ proportionally!

At the **protein level**, translational bursting (each mRNA translated into $b_p = k_{\text{tl}} / \gamma_m$ proteins before mRNA decay when $\gamma_p \ll \gamma_m$) adds an extra multiplicative amplification factor, giving protein Fano factor $F_p \approx 1 + b_p (1 + b_{\text{tx}})$ in the slow-protein-decay limit.

## 3. Intrinsic vs. Extrinsic Noise Decomposition (Dual-Reporter Identity)

Total cell-to-cell protein noise ($\eta_{\text{tot}}^2 = \text{Var}(P)/\langle P \rangle^2$) arises from two orthogonal sources:
- **Intrinsic noise ($\eta_{\text{int}}^2$):** Stochasticity of individual promoter switching, transcription, and translation events acting independently on each allele.
- **Extrinsic noise ($\eta_{\text{ext}}^2$):** Cell-wide fluctuations in shared machinery (RNAP, ribosomes, cell volume, ATP, cell-cycle phase) affecting two identical reporter alleles $Y$ and $C$ inside the same cell identically.

When two identical, uncorrelated reporter genes $Y$ and $C$ (normalized by their means, $\tilde{Y} = Y/\langle Y\rangle$ and $\tilde{C} = C/\langle C\rangle$) are co-expressed in the same cell, the law of total variance guarantees:

$$\eta_{\text{tot}}^2 = \eta_{\text{int}}^2 + \eta_{\text{ext}}^2,$$

where **extrinsic noise equals the normalized covariance** and **intrinsic noise equals half the mean-squared difference**:

$$\eta_{\text{ext}}^2 = \text{Cov}(\tilde{Y}, \tilde{C}) = \frac{\langle Y C \rangle - \langle Y \rangle \langle C \rangle}{\langle Y \rangle \langle C \rangle}, \qquad \eta_{\text{int}}^2 = \frac{1}{2}\left\langle (\tilde{Y} - \tilde{C})^2 \right\rangle.$$

## 4. Worked Example: Exact Telegraph Fano Factor and Dual-Reporter Decomposition

Consider a synthetic inducible locus `SynthBurst-11B` with telegraph rates $k_{\text{on}} = 0.020\text{ min}^{-1}$, $k_{\text{off}} = 1.20\text{ min}^{-1}$, $k_{\text{tx}} = 5.00\text{ min}^{-1}$, and mRNA decay $\gamma_m = 0.100\text{ min}^{-1}$.

1. **Exact mean mRNA copy number:**
   $$\mu_m = \frac{0.020}{0.020 + 1.20} \cdot \frac{5.00}{0.100} = 0.016393 \times 50.0 = 0.8197\text{ mRNAs/cell}.$$
2. **Exact telegraph Fano factor:**
   $$F_m = 1 + \frac{1.20 \times 5.00}{(1.22)(1.32)} = 1 + \frac{6.00}{1.6104} = 1 + 3.7258 = 4.726.$$
   Compare this against the asymptotic bursting approximation $1 + k_{\text{tx}}/k_{\text{off}} = 1 + 5.00/1.20 = 5.167$: finite $k_{\text{on}}$ and $\gamma_m$ reduce the Fano factor by $\sim 8.5\%$.
3. **Dual-reporter noise decomposition:** Suppose single-cell measurements of normalized reporters give $\eta_{\text{tot}}^2 = \text{Var}(\tilde{Y}) = 0.160$ and cross-reporter covariance $\eta_{\text{ext}}^2 = \text{Cov}(\tilde{Y}, \tilde{C}) = 0.115$. Then intrinsic squared CV is $\eta_{\text{int}}^2 = 0.160 - 0.115 = 0.045$, showing that $0.115 / 0.160 = 71.9\%$ of total variance stems from shared extrinsic cellular factors.

## 5. Model Assumptions and Non-Operational Boundaries

The two-state telegraph equation assumes Markovian exponential dwell times in ON and OFF states (no multi-step chromatin refractory periods), constant cell volume without binomial partitioning noise at division, and uncorrelated reporter alleles in the dual-reporter identity. All rates and covariances are synthetic teaching values; no single-cell clinical biomarker classifiers or experimental flow-cytometry protocols are included.
