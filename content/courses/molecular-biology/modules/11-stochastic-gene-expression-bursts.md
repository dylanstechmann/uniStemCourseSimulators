# Stochastic Gene Expression: Telegraph Models, Bursting, Fano Factor, and Noise Decomposition

**Course:** Molecular Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, or wet-lab protocol claims.

## 1. Why Genetically Identical Cells Fluctuate

Isogenic cells in identical environments display substantial cell-to-cell variability in mRNA and protein copy numbers because gene expression operates with small discrete molecule counts ($1\text{–}2$ gene copies, $1\text{–}50$ mRNAs). For a **constitutive Poisson birth–death** promoter (constant synthesis $\alpha_m$, first-order decay $\gamma_m$), steady-state copy number $m$ is Poisson-distributed with mean $\mu_m = \alpha_m/\gamma_m$, variance $\sigma_m^2 = \mu_m$, **Fano factor** $F_{\text{Poisson}} = \sigma_m^2 / \mu_m = 1$, and squared coefficient of variation $\eta_{\text{Poisson}}^2 = \sigma_m^2/\mu_m^2 = 1/\mu_m$. Empirical mRNA counts routinely exhibit $F > 1$ (**super-Poissonian noise**), revealing episodic **transcriptional bursting**.

## 2. First-Principles Derivation: Telegraph Master Equation, Exact Fano Factor, and Negative-Binomial Bursting

### A. Chemical Master Equation and Exact Moment Equations
In the **Peccoud–Ycart two-state telegraph model**, a single gene switches stochastically between an inactive OFF state ($0$) and an active ON state ($1$) while mRNA is transcribed only from the ON state:

$$G_{\text{off}} \xrightarrow{k_{\text{on}}} G_{\text{on}}, \qquad G_{\text{on}} \xrightarrow{k_{\text{off}}} G_{\text{off}}, \qquad G_{\text{on}} \xrightarrow{k_{\text{tx}}} G_{\text{on}} + M, \qquad M \xrightarrow{\gamma_m} \varnothing.$$

Let $P_0(m, t)$ and $P_1(m, t)$ denote the joint probabilities that the promoter is OFF or ON with exactly $m \ge 0$ transcripts present (with $P_1(-1, t) = 0$). Writing probability inflow minus outflow yields the coupled **Chemical Master Equation (CME)**:

$$\frac{dP_0(m)}{dt} = -k_{\text{on}} P_0(m) + k_{\text{off}} P_1(m) + \gamma_m \left[(m+1)P_0(m+1) - m P_0(m)\right],$$

$$\frac{dP_1(m)}{dt} = k_{\text{on}} P_0(m) - k_{\text{off}} P_1(m) + k_{\text{tx}}\left[P_1(m-1) - P_1(m)\right] + \gamma_m \left[(m+1)P_1(m+1) - m P_1(m)\right].$$

Define total probability $P(m) = P_0(m) + P_1(m)$, promoter ON occupancy $p_1 = \sum_{m=0}^\infty P_1(m)$, total mean $\mu_m = \langle m \rangle = \sum m P(m)$, conditional ON first moment $\mu_1 = \sum m P_1(m)$, and second factorial moment $\langle m(m-1) \rangle = \sum m(m-1) P(m)$. Summing the $P_1$ CME over all $m$ at steady state ($\frac{d}{dt} = 0$) gives $k_{\text{on}}(1 - p_1) = k_{\text{off}} p_1$, hence $p_1 = \frac{k_{\text{on}}}{k_{\text{on}} + k_{\text{off}}}$.

1. **First moment (mean mRNA):** Summing the two CMEs eliminates switching terms; multiplying by $m$ and summing over $m \ge 0$ yields $0 = k_{\text{tx}} p_1 - \gamma_m \mu_m$, proving:
   $$\mu_m = \frac{k_{\text{on}}}{k_{\text{on}} + k_{\text{off}}}\cdot\frac{k_{\text{tx}}}{\gamma_m}.$$
2. **Conditional ON moment $\mu_1$:** Multiplying the $P_1$ equation by $m$ and summing over $m \ge 0$ (using $\sum m P_0(m) = \mu_m - \mu_1$) gives:
   $$0 = k_{\text{on}}(\mu_m - \mu_1) - k_{\text{off}} \mu_1 + k_{\text{tx}} p_1 - \gamma_m \mu_1 \implies \mu_1 = \frac{k_{\text{on}} \mu_m + k_{\text{tx}} p_1}{k_{\text{on}} + k_{\text{off}} + \gamma_m}.$$
3. **Second factorial moment and exact Fano factor:** Multiplying the summed CME by $m(m-1)$ and summing over $m$ gives $0 = 2 k_{\text{tx}} \mu_1 - 2\gamma_m \langle m(m-1) \rangle$, so $\langle m(m-1) \rangle = \frac{k_{\text{tx}}}{\gamma_m}\mu_1$. Since $\sigma_m^2 = \langle m(m-1) \rangle + \mu_m - \mu_m^2$, dividing by $\mu_m$ yields $F_m = 1 + \frac{k_{\text{tx}}}{\gamma_m}\frac{\mu_1}{\mu_m} - \mu_m$. Substituting $\mu_1$ and $k_{\text{tx}} p_1 = \gamma_m \mu_m$ cancels terms cleanly:
   $$F_m = 1 + \frac{k_{\text{tx}}}{\gamma_m}\cdot\frac{k_{\text{on}} + \gamma_m}{k_{\text{on}} + k_{\text{off}} + \gamma_m} - \frac{k_{\text{on}} k_{\text{tx}}}{\gamma_m(k_{\text{on}} + k_{\text{off}})} = 1 + \frac{k_{\text{off}} \, k_{\text{tx}}}{(k_{\text{on}} + k_{\text{off}})(k_{\text{on}} + k_{\text{off}} + \gamma_m)}.$$

This exact identity holds for **all** positive rate parameters without approximation! In the fast-switching limit ($k_{\text{on}} + k_{\text{off}} \gg k_{\text{tx}}, \gamma_m$), $F_m \to 1$ (Poissonian); in the slow/bursting limit ($k_{\text{off}} \gg k_{\text{on}}, \gamma_m$), $F_m \to 1 + k_{\text{tx}}/k_{\text{off}} = 1 + b$.

### B. Probability Generating Function Derivation of Negative-Binomial and Gamma Steady States
In the **bursting limit** ($k_{\text{off}} \gg k_{\text{on}}, \gamma_m$), each brief ON episode produces a geometrically distributed burst $B$ of transcripts with mean **burst size** $b = k_{\text{tx}} / k_{\text{off}}$, arriving as a Poisson process at **burst frequency** $k_{\text{on}}$ (dimensionless burst count per mRNA lifetime $a = k_{\text{on}} / \gamma_m$).

Introduce the probability generating function $G(z) = \sum_{m=0}^\infty z^m P(m)$ ($G(1) = 1$). Because the generating function of a single geometric burst of mean $b$ is $g_B(z) = \frac{1}{1 - b(z - 1)}$, the effective bursting CME transforms into a first-order ODE for $G(z)$ at steady state:

$$\gamma_m (z - 1)\frac{dG}{dz} = k_{\text{on}}\left[g_B(z) - 1\right] G(z) = k_{\text{on}}\left(\frac{b(z - 1)}{1 - b(z - 1)}\right) G(z).$$

Dividing through by $\gamma_m (z - 1)$ separates variables cleanly:

$$\frac{d\ln G}{dz} = \frac{a b}{1 - b(z - 1)} \implies G(z) = \left[1 - b(z - 1)\right]^{-a},$$

where $G(1) = 1$ sets the integration constant to unity. Expanding $G(z) = (1 + b)^{-a}\left(1 - \frac{b}{1+b}z\right)^{-a}$ via the generalized binomial series proves the exact **Negative Binomial** steady-state transcript distribution:

$$P(m) = \frac{\Gamma(m + a)}{m!\,\Gamma(a)}\left(\frac{1}{1 + b}\right)^a\left(\frac{b}{1 + b}\right)^m, \qquad P(0) = (1 + b)^{-a}.$$

Checking derivatives of $\ln G(z)$ at $z = 1$ verifies $\mu_m = a b$, $\sigma_m^2 = a b (1 + b)$, and $F_m = 1 + b$. For large burst sizes ($b \gg 1$, or continuous protein counts $x = m$ under translational bursting $b_p = k_{\text{tl}}/\gamma_m$ when $\gamma_p \ll \gamma_m$), the discrete Negative Binomial converges smoothly to the **Friedman–Cai–Xie Gamma density**:

$$p(x) = \frac{x^{a - 1} e^{-x / b}}{\Gamma(a)\,b^a},$$

whose two parameters separate biologically: **burst frequency** ($a = k_{\text{on}}/\gamma_m$) scales mean without changing Fano factor, whereas **burst size** ($b$) scales both mean and $F - 1$ proportionally.

## 3. Intrinsic vs. Extrinsic Noise Decomposition (Dual-Reporter Identity)

Total cellular protein noise ($\eta_{\text{tot}}^2 = \text{Var}(P)/\langle P \rangle^2$) combines allele-specific **intrinsic noise** ($\eta_{\text{int}}^2$) and shared cell-wide **extrinsic noise** ($\eta_{\text{ext}}^2$: RNAP, ribosomes, volume, cell cycle). For two identical, conditionally independent reporters $Y$ and $C$ normalized by their means ($\tilde{Y} = Y/\langle Y\rangle$, $\tilde{C} = C/\langle C\rangle$), the law of total variance guarantees:

$$\eta_{\text{tot}}^2 = \eta_{\text{int}}^2 + \eta_{\text{ext}}^2, \qquad \eta_{\text{ext}}^2 = \text{Cov}(\tilde{Y}, \tilde{C}), \qquad \eta_{\text{int}}^2 = \frac{1}{2}\left\langle (\tilde{Y} - \tilde{C})^2 \right\rangle.$$

## 4. Worked Example: Exact Fano Factor, Negative-Binomial Zeros, and Dual-Reporter Split

Consider synthetic inducible locus `SynthBurst-11B` ($k_{\text{on}} = 0.020\text{ min}^{-1}$, $k_{\text{off}} = 1.20\text{ min}^{-1}$, $k_{\text{tx}} = 5.00\text{ min}^{-1}$, $\gamma_m = 0.100\text{ min}^{-1}$).

1. **Exact telegraph mean and Fano factor:**
   $$\mu_m = \frac{0.020}{1.22}\cdot\frac{5.00}{0.100} = 0.8197\text{ mRNAs/cell}, \qquad F_m = 1 + \frac{1.20 \times 5.00}{(1.22)(1.32)} = 1 + 3.7258 = 4.726.$$
   Relative to the asymptotic burst limit $1 + k_{\text{tx}}/k_{\text{off}} = 1 + 4.167 = 5.167$, finite $k_{\text{on}}$ and $\gamma_m$ damp $F_m$ by $8.5\%$.
2. **Negative-Binomial zero-mRNA fraction:** Using burst parameters $a = k_{\text{on}}/\gamma_m = 0.200$ and $b = k_{\text{tx}}/k_{\text{off}} = 4.167$ ($\mu \approx 0.833$):
   $$P_{\text{NB}}(0) = (1 + 4.167)^{-0.200} = 0.7200\ (72.0\%\text{ empty cells}),$$
   far higher than a constitutive Poisson gene of identical mean ($e^{-0.833} = 0.4346$, $43.5\%$ empty cells).
3. **Dual-reporter decomposition:** Given $\eta_{\text{tot}}^2 = \text{Var}(\tilde{Y}) = 0.160$ and $\eta_{\text{ext}}^2 = \text{Cov}(\tilde{Y}, \tilde{C}) = 0.115$, intrinsic noise is $\eta_{\text{int}}^2 = 0.160 - 0.115 = 0.045$, meaning $71.9\%$ of total variance is extrinsic.

## 5. Quantitative Scaling & Regime Comparison Table

| Stochastic Expression Regime | Controlling Parameter / Criterion | Scaling Law | Single-Cell Distribution Outcome |
| --- | --- | --- | --- |
| Constitutive Poisson gene | $k_{\text{on}} \gg k_{\text{off}}$ or $k_{\text{on}}+k_{\text{off}} \gg k_{\text{tx}}, \gamma_m$ | $F_m \to 1$, $\eta^2 = 1/\mu_m$ | Unimodal narrow Poisson count distribution |
| Bursting limit (Negative Binomial) | $k_{\text{off}} \gg k_{\text{on}}, \gamma_m$; $a = k_{\text{on}}/\gamma_m$, $b = k_{\text{tx}}/k_{\text{off}}$ | $F_m = 1 + b$, $P(0) = (1+b)^{-a}$ | Heavy right tail; sharply elevated zero-mRNA fraction when $a < 1$ |
| Burst-frequency modulation | Vary $k_{\text{on}}$ at fixed $k_{\text{tx}}/k_{\text{off}}$ | $\mu_m \propto k_{\text{on}}$, $F_m \approx \text{const}$ | Raises mean while reducing relative noise $\eta^2 \propto 1/\mu_m$ |
| Burst-size modulation | Vary $k_{\text{tx}}$ at fixed $k_{\text{on}}, k_{\text{off}}$ | $\mu_m \propto b$, $F_m - 1 \propto b$ | Scales mean and Fano excess together; $\eta^2 \approx 1/a$ stays flat |
| Slow switching (bimodal) | $k_{\text{on}}, k_{\text{off}} \ll \gamma_m$ | Promoter equilibrates slower than mRNA decay | Bimodal ON/OFF peaks at $m \approx 0$ and $m \approx k_{\text{tx}}/\gamma_m$ |
| Translational burst coupling | $\gamma_p \ll \gamma_m$, $b_p = k_{\text{tl}}/\gamma_m$ | $F_p \approx 1 + b_p(1 + b_{\text{tx}})$ | Multiplicative amplification of transcriptional bursts at protein level |

## 6. Model Breakdown & Experimental Confounders

Two-state Markovian telegraph equations and dual-reporter variance splits fail under four confounders:

1. **Multi-step refractory promoter states:** Chromatin remodeling and Mediator assembly introduce non-exponential OFF dwell times (Gamma-distributed refractory intervals), lowering Fano factor below two-state predictions at matched mean.
2. **Cell-cycle replication and binomial partitioning:** Gene copy number doubles across S phase (creating correlated $2\times$ dosage steps) and cytokinesis partitions molecules stochastically between daughters, contributing variance absent from constant-volume CMEs.
3. **Single-cell RNA-seq dropout vs. true biological zeros:** Low capture efficiency $p_{\text{cap}} \ll 1$ thins counts binomially ($F_{\text{obs}} = 1 + p_{\text{cap}}(F_{\text{true}} - 1)$), shrinking apparent Fano factors toward $1$ and confounding technical dropouts with Negative-Binomial transcriptional zeros.
4. **Strict non-operational scope boundaries:** All switching rates, burst parameters, and covariances are original synthetic teaching values; single-cell clinical biomarker classifiers and experimental FISH/flow-cytometry protocols are strictly excluded.
