# Rigid & Flexible Docking Scoring Functions & Virtual-Screening Enrichment Audits

## Learning aims

Structure-based computational screening evaluates libraries of thousands to millions of small molecules or peptide motifs against a target 3D binding pocket in silico to prioritize a small subset for follow-up biophysical study. Despite its ubiquity in structural bioinformatics and early discovery education, molecular docking is also one of the easiest tools to misuse: scoring functions suffer severe molecular-weight inflation, rigid receptors miss induced-fit pockets, and biased decoy benchmarks routinely create illusory near-perfect accuracy that collapses completely on prospective tests. In this module we decompose empirical docking scoring functions and Ligand Efficiency ($\mathrm{LE}$), derive virtual-screening early enrichment factors ($\mathrm{EF}_{\chi}$ and their theoretical ceilings $\mathrm{EF}_{\chi,\max}$), compute exact trapezoidal ROC-AUC curves, distinguish early enrichment from global ranking, and audit property-mismatch and analog-bias decoy traps under strict non-clinical teaching boundaries.

## Docking search versus scoring and empirical energy terms

Molecular docking separates into two coupled sub-problems:
1. **Conformational search (pose generation):** samples translational, rotational, and internal torsional degrees of freedom of a ligand inside a defined 3D receptor grid box (using genetic algorithms, Monte Carlo simulated annealing, or incremental fragment placement). **Rigid-receptor docking** holds all protein atoms fixed, which is computationally cheap yet fails whenever a pocket side chain rotates or a loop opens upon ligand binding (induced fit or cryptic pockets). **Flexible-receptor / ensemble docking** partially mitigates this by allowing selected pocket side chains to rotate or docking against an ensemble of distinct receptor conformations from MD or crystal structures—at the cost of higher false-positive rates from extra conformational degrees of freedom!
2. **Scoring (pose ranking and affinity estimation):** evaluates a fast surrogate function approximating binding free energy. Empirical scoring functions (in the spirit of Vina/AutoDock/Glide-style linear regressions) combine pairwise steric contacts, directional hydrogen bonds, hydrophobic burial, and an explicit conformational entropy penalty proportional to the number of ligand rotatable bonds $N_{\mathrm{rot}}$:

$$S_{\mathrm{dock}} = w_{\mathrm{vdW}}\,N_{\mathrm{contact}} + w_{\mathrm{HB}}\,N_{\mathrm{HB}} + w_{\mathrm{rot}}\,N_{\mathrm{rot}}.$$

Here $w_{\mathrm{vdW}} < 0$ and $w_{\mathrm{HB}} < 0$ reward favorable packing and hydrogen bonding, while $w_{\mathrm{rot}} > 0$ penalizes freezing flexible torsions upon binding.

Because additive pairwise terms sum over all heavy atoms in contact with the pocket, raw docking scores systematically favor **large, greasy, high-molecular-weight molecules** simply because they accumulate more contacts! To detect size inflation, computational chemists normalize binding free energy by heavy-atom count $N_{\mathrm{heavy}}$ using **Ligand Efficiency ($\mathrm{LE}$)**:

$$\mathrm{LE} = \frac{-\Delta G_{\mathrm{bind}}}{N_{\mathrm{heavy}}}.$$

A compact $20$-heavy-atom binder at $-36\ \mathrm{kJ/mol}$ ($\mathrm{LE} = 1.80\ \mathrm{kJ/(mol \cdot heavy\ atom)}$) exhibits far tighter per-atom structural complementarity than a bloated $50$-heavy-atom molecule scoring $-42\ \mathrm{kJ/mol}$ ($\mathrm{LE} = 0.84\ \mathrm{kJ/(mol \cdot heavy\ atom)}$).

## Derivation: Virtual-screening enrichment ($\mathrm{EF}_{\chi}$), ROC-AUC, and decoy-bias audits

### 1. Early Enrichment Factor ($\mathrm{EF}_{\chi}$) and its ceiling

Suppose a virtual-screening benchmark ranks a library of $N_{\mathrm{tot}}$ compounds containing $N_{\mathrm{act}}$ known true actives (base prevalence $p_0 = N_{\mathrm{act}} / N_{\mathrm{tot}}$). Selecting the top fraction $\chi \in (0, 1]$ of ranked compounds yields $N_{\mathrm{sel}}(\chi) = \chi\,N_{\mathrm{tot}}$ candidates containing $n_{\mathrm{act}}(\chi)$ true actives. The **Enrichment Factor** $\mathrm{EF}_{\chi}$ is the ratio of active hit rate in the top-$\chi$ slice to the random-baseline hit rate $p_0$:

$$\begin{aligned}
\mathrm{EF}_{\chi} &= \frac{n_{\mathrm{act}}(\chi) / N_{\mathrm{sel}}(\chi)}{N_{\mathrm{act}} / N_{\mathrm{tot}}}.
\end{aligned}$$

A random ranking yields $\mathrm{EF}_{\chi} = 1.0$. Crucially, learners often forget that $\mathrm{EF}_{\chi}$ depends on dataset prevalence $p_0$ and has a strict **theoretical ceiling** $\mathrm{EF}_{\chi,\max}$! Because you can capture at most $n_{\mathrm{act}}(\chi) \le \min(N_{\mathrm{sel}}(\chi), N_{\mathrm{act}})$ actives in the top $\chi$ slice:

$$\begin{aligned}
\mathrm{EF}_{\chi,\max} &= \frac{\min(\chi N_{\mathrm{tot}}, N_{\mathrm{act}}) / (\chi N_{\mathrm{tot}})}{N_{\mathrm{act}} / N_{\mathrm{tot}}} = \min\!\left(\frac{1}{\chi},\, \frac{N_{\mathrm{tot}}}{N_{\mathrm{act}}}\right).
\end{aligned}$$

Look at that ceiling: for $\chi = 0.01$ ($\mathrm{EF}_{1\%}$), if actives comprise $1\%$ of the library ($N_{\mathrm{act}}/N_{\mathrm{tot}} = 0.01$), then $\mathrm{EF}_{1\%,\max} = 100$; if actives comprise $2\%$ of the library ($40$ actives in $2{,}000$ compounds), then even a **perfect** scoring function that puts all $20$ top-$1\%$ slots onto actives caps out at $\mathrm{EF}_{1\%,\max} = \min(100, 50) = 50.0$! Comparing raw $\mathrm{EF}_{1\%}$ across two benchmarks with different active prevalences without checking $\mathrm{EF}_{1\%,\max}$ is a classic methodological error.

### 2. Receiver Operating Characteristic (ROC) curve and trapezoidal AUC

Sweeping the score cutoff from strictest to loosest traces the **True Positive Rate** ($\mathrm{TPR} = \mathrm{TP} / N_{\mathrm{act}}$) against the **False Positive Rate** ($\mathrm{FPR} = \mathrm{FP} / N_{\mathrm{decoy}}$). For discrete ordered operating points $(0, 0) = (\mathrm{FPR}_0, \mathrm{TPR}_0), (\mathrm{FPR}_1, \mathrm{TPR}_1), \dots, (\mathrm{FPR}_m, \mathrm{TPR}_m) = (1, 1)$, the exact area under the piecewise-linear ROC curve is given by the **trapezoidal rule**:

$$\begin{aligned}
\mathrm{AUC} &= \sum_{k=1}^{m} \frac{1}{2}\,\big(\mathrm{FPR}_k - \mathrm{FPR}_{k-1}\big)\,\big(\mathrm{TPR}_k + \mathrm{TPR}_{k-1}\big).
\end{aligned}$$

An uninformative random scorer traces the diagonal ($\mathrm{AUC} = 0.50$); a perfect ranking scores $\mathrm{AUC} = 1.00$. Yet **global ROC-AUC is blind to early recognition!** Because screening campaigns only test the top $0.1\%$–$1\%$ of ranked compounds, a protocol that ranks zero actives in the top $1\%$ ($\mathrm{EF}_{1\%} = 0$ or $4.0$) yet places all actives comfortably between ranks $5\%$ and $30\%$ can still boast an impressive global $\mathrm{AUC} = 0.83$ while failing completely in practical hit selection! This is why rigorous benchmarking always pairs ROC-AUC with an early-enrichment metric ($\mathrm{EF}_{1\%}$ or BEDROC).

### 3. Decoy bias and analog bias (the benchmarking illusion)

Even high $\mathrm{EF}_{1\%}$ and high $\mathrm{AUC}$ prove **nothing** about 3D structural recognition unless decoys are strictly **property-matched** to actives (matching molecular weight, lipophilicity, formal charge, hydrogen-bond donor/acceptor counts, and rotatable bonds) and structurally deduplicated!
- **Property-mismatched decoy bias:** If actives average $420\ \mathrm{Da}$ and decoys average $260\ \mathrm{Da}$, an unphysical scoring function that merely counts heavy atoms achieves $\mathrm{AUC} > 0.90$ without knowing anything about the 3D pocket—and collapses toward $\mathrm{AUC} \approx 0.55$ the moment decoys are property-matched!
- **Congeneric analog bias:** If a benchmark contains $25$ near-identical chemical analogs of the same scaffold, memorizing one chemotype artificially multiplies $\mathrm{EF}_{1\%}$ while failing completely on novel scaffolds.

## Fully worked example

Audit a synthetic virtual-screening benchmark on the benign model esterase pocket `SynEst-1`:

1. **Empirical docking score and Ligand Efficiency ($\mathrm{LE}$):**
   Using the synthetic empirical scoring function $S_{\mathrm{dock}} = -0.45\,N_{\mathrm{contact}} - 3.20\,N_{\mathrm{HB}} + 1.50\,N_{\mathrm{rot}}$ on a candidate pose with $N_{\mathrm{contact}} = 40$, $N_{\mathrm{HB}} = 4$, and $N_{\mathrm{rot}} = 6$:

$$\begin{aligned}
S_{\mathrm{dock}} &= -0.45(40) - 3.20(4) + 1.50(6) \\
&= -18.0 - 12.8 + 9.0 = -21.8\ \mathrm{kJ/mol}.
\end{aligned}$$

   Separately, for a scaffold binder with $\Delta G_{\mathrm{bind}} = -39.6\ \mathrm{kJ/mol}$ and $N_{\mathrm{heavy}} = 24$ heavy atoms:

$$\begin{aligned}
\mathrm{LE} &= \frac{-(-39.6)}{24} = 1.65\ \mathrm{kJ/(mol \cdot heavy\ atom)}.
\end{aligned}$$

2. **Top-$1\%$ Enrichment Factor ($\mathrm{EF}_{1\%}$) and ceiling check:**
   In a library of $N_{\mathrm{tot}} = 10{,}000$ synthetic compounds containing $N_{\mathrm{act}} = 100$ actives, an ensemble docking protocol places $n_{\mathrm{act}} = 32$ actives inside the top $1\%$ ($N_{\mathrm{sel}} = 100$):

$$\begin{aligned}
\mathrm{EF}_{1\%} &= \frac{32 / 100}{100 / 10{,}000} = \frac{0.32}{0.01} = 32.0\text{-fold}.
\end{aligned}$$

   (In a second split with $N_{\mathrm{tot}} = 5{,}000$, $N_{\mathrm{act}} = 50$, and $18$ actives in the top $50$, $\mathrm{EF}_{1\%} = (18/50)/(50/5{,}000) = 36.0$-fold.) By contrast, in a higher-prevalence split with $N_{\mathrm{tot}} = 2{,}000$ and $N_{\mathrm{act}} = 40$ ($p_0 = 2.0\%$), the absolute ceiling is $\mathrm{EF}_{1\%,\max} = \min(1/0.01, 2{,}000/40) = \min(100, 50) = 50.0$-fold!

3. **Exact piecewise-linear trapezoidal ROC-AUC:**
   Evaluate the synthetic ROC operating points $(0, 0) \to (0.10, 0.60) \to (0.30, 0.85) \to (0.60, 0.95) \to (1.00, 1.00)$:

$$\begin{aligned}
\mathrm{AUC} &= \frac{1}{2}(0.10)(0 + 0.60) + \frac{1}{2}(0.20)(0.60 + 0.85) \\
&\quad + \frac{1}{2}(0.30)(0.85 + 0.95) + \frac{1}{2}(0.40)(0.95 + 1.00) \\
&= 0.030 + 0.145 + 0.270 + 0.390 = 0.835.
\end{aligned}$$

## Regimes, model breakdown and biosafety/non-clinical scope

Empirical docking is an effective coarse high-throughput geometric filter for well-defined, pre-organized, largely hydrophobic binding pockets with high-resolution holo receptor structures. It breaks down systematically on flat protein–protein interfaces, shallow polar pockets dominated by bridging water networks, metalloenzymes with coordinate-covalent bond geometry, and flexible cryptic pockets—and even on favorable targets, docking scores correlate only weakly ($R^2 \lesssim 0.2$–$0.4$) with experimental binding free energies $\Delta G^\circ_{\mathrm{bind}}$, making orthogonal biophysical assays (SPR/ITC) mandatory before claiming affinity.

**Strict non-clinical and biosafety boundary:** Every docking score, ROC curve, and enrichment benchmark in this module is a strictly benign `synthetic-original` computational exercise on an abstract model esterase pocket (`SynEst-1`). Computational docking scores **never** establish pharmacological activity, therapeutic efficacy, human dosing, ADMET safety, or clinical translation. This package is unreviewed, formative-only, non-clinical, and non-GMP, with zero drug-synthesis protocols and zero pathogen, toxin, or controlled-substance target screening.
