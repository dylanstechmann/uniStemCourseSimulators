# Bottom-Up Proteomics Statistics: Target-Decoy FDR, $q$-Values, Protein Inference & DDA vs. DIA

## Learning aims

A single $60$-minute bottom-up LC-MS/MS proteomics injection generates $30000$ to $100000$ tandem MS2 spectra searched against theoretical in-silico digests containing millions of candidate peptides. At that scale, naive single-spectrum $p$-value cutoffs ($p < 0.01$) flood results with thousands of false identifications, while collapsing peptide-spectrum matches (PSMs) up to peptide and protein levels introduces a severe statistical error-inflation trap that has historically derailed poorly controlled proteomics studies. In this module we derive the concatenated Target-Decoy Approach (TDA) for global False Discovery Rate (FDR) estimation on the synthetic proteomics inference engine `SynProt-8`, define monotonic $q$-values and contrast them against marginal local Posterior Error Probability (PEP), prove mathematically why $1\%$ PSM-level FDR routinely inflates to $4\%$–$10\%$ protein-level FDR unless controlled independently, formulate Occam's-razor parsimonious protein grouping for shared peptides, and compare Data-Dependent Acquisition (DDA) stochastic sampling against Data-Independent Acquisition (DIA) multiplexed-window cycle budgets.

## From MS2 spectra to proteomes: Search, inference, and acquisition paradigms

In **bottom-up (shotgun) proteomics**, proteins are enzymatically cleaved (classically with trypsin C-terminal to Lys/Arg) into manageable peptides ($7$–$30$ residues) whose MS2 spectra are scored against a reference sequence database using cross-correlation, hyperscore, or spectral-library models. Three distinct statistical layers separate raw spectra from biological protein tables:
1. **Peptide-Spectrum Match (PSM) level:** Multiple spectra frequently match the same abundant peptide across consecutive scans.
2. **Distinct peptide level:** Collapsing redundant PSMs down to unique modified or unmodified peptide sequences.
3. **Protein-group level:** Assembling identified peptides back into parent proteins—complicated fundamentally because short tryptic peptides are often **shared** across splice isoforms, paralogs, and gene families. Under **parsimonious (Occam's-razor) protein inference**, algorithms report the minimal set of protein groups required to explain all observed peptides, grouping indistinguishable isoforms together and assigning shared "razor" peptides exclusively to the protein group with the strongest unique-peptide evidence rather than double-counting every homologous sequence as independently confirmed!

Acquisition strategy shapes the statistical missingness of the resulting proteome matrix profoundly:
- **Data-Dependent Acquisition (DDA):** Each MS1 survey scan selects the Top-$K$ most intense precursor ions sequentially for narrow-window MS2 fragmentation (with temporary dynamic exclusion to avoid re-sampling the same peak). DDA yields clean, mostly non-chimeric MS2 spectra yet suffers from **stochastic precursor under-sampling**—medium-to-low abundance peptides are randomly triggered in one run and missed in the next, producing $30\%$–$60\%$ missing values across large cohorts.
- **Data-Independent Acquisition (DIA / SWATH):** Rather than picking individual precursors dynamically, the quadrupole steps deterministically across the entire precursor mass range (for example $m/z\ 400$–$1000$) in contiguous fixed or variable isolation windows ($10$–$25\ \mathrm{Th}$ wide), co-fragmenting **every** eluting ion in every cycle! DIA achieves dramatically higher quantitative completeness ($< 5\%$–$10\%$ missingness) and deterministic chromatographic MS2 peak reconstruction, yet shifts computational burden onto deconvolving heavily multiplexed chimeric spectra via spectral libraries or library-free deep-learning predictors (DIA-NN / Spectronaut).

## Derivation: Concatenated target-decoy FDR, monotonic $q$-values, protein FDR inflation, and DIA cycle budgets

### 1. Concatenated Target-Decoy Approach (TDA) FDR

To estimate the unknown number of false target matches above any search-score threshold $s$ without assuming a parametric null distribution, Elias and Gygi's **concatenated Target-Decoy Approach** appends an equal-size database of physically impossible **decoy** sequences (typically reversed or shuffled target proteins preserving tryptic length and amino-acid composition) directly to the target database prior to searching. Under the key assumption that any false (random) spectrum match is equally likely to score highest against a target or a decoy sequence, the observed count of decoy hits $N_D(s)$ estimates the hidden count of false target hits above threshold $s$. When decoys are discarded from the final reported target list of size $N_T(s)$, the estimated global target-list False Discovery Rate is:

$$
\begin{aligned}
\mathrm{FDR}(s) &= \frac{N_D(s)}{N_T(s)}, \qquad \mathrm{FDR\ (\%)} = 100 \times \frac{N_D(s)}{N_T(s)}.
\end{aligned}
$$

(Note: if decoys are instead retained in the denominator, $\mathrm{FDR}_{\mathrm{total}} = 2 N_D / (N_T + N_D)$; throughout this course and the Module 15 capstone we follow the standard target-list convention $\mathrm{FDR} = N_D / N_T$.)

### 2. Monotonic $q$-values versus marginal Posterior Error Probability (PEP)

Because discrete decoy counts jump irregularly as score threshold $s$ decreases, raw empirical $\mathrm{FDR}(s)$ is often locally non-monotonic (wiggling up and down slightly as adjacent targets and decoys enter). Converting raw FDR into a rigorously monotonic significance statistic defines the **$q$-value**—the smallest global FDR threshold at which a PSM with score $s$ is accepted:

$$
\begin{aligned}
q(s) &= \min_{s' \le s}\,\mathrm{FDR}(s').
\end{aligned}
$$

Critically, learners must never confuse **global cumulative FDR ($q$-value)** with **local marginal Posterior Error Probability ($\mathrm{PEP}(s)$)**. Global $q(s) = 1\%$ guarantees that $1\%$ of the *entire accepted set* above $s$ (which mixes thousands of near-certain high-scoring hits with marginal hits) is false; by contrast, $\mathrm{PEP}(s)$ gives the probability that a *specific individual PSM sitting right at score $s$* is false—routinely $10\%$–$25\%$ at a $1\%$ global FDR cutoff!

### 3. Protein-level FDR inflation

Why does filtering PSMs cleanly at $1\%$ FDR routinely fail at the protein level? True target PSMs are concentrated non-uniformly onto the finite subset of actually expressed proteins (averaging $m_T \approx 4$–$10$ PSMs per true protein), whereas false decoy PSMs scatter almost uniformly across the vast unexpressed decoy proteome (averaging $m_D \approx 1.0$–$1.2$ PSMs per decoy protein—"single-hit wonders"). Collapsing PSMs to distinct proteins shrinks the target denominator $P_T = N_T / m_T$ dramatically while barely shrinking the decoy numerator $P_D = N_D / m_D$:

$$
\begin{aligned}
\mathrm{FDR}_{\mathrm{prot}} &= \frac{P_D}{P_T} = \frac{N_D / m_D}{N_T / m_T} = \left(\frac{m_T}{m_D}\right)\mathrm{FDR}_{\mathrm{PSM}}.
\end{aligned}
$$

Whenever expressed target proteins average $5$ PSMs while decoy hits land mostly as singletons ($m_D \approx 1.1$), a seemingly strict $0.9\%$ PSM FDR inflates $> 4$-fold into a $4.0\%$ protein-level FDR! Dedicated protein-level target-decoy scoring (such as the picked-protein strategy) is mandatory.

### 4. DIA multiplexed window count and scan cycle budget

For a DIA method tiling precursor span $[m_{\min}, m_{\max}]$ with uniform isolation window width $W_{\mathrm{win}}$ (ignoring small $1\ \mathrm{Th}$ overlap margins), the number of sequential MS2 windows $N_{\mathrm{win}}$ and total deterministic cycle time $t_{\mathrm{cycle}}$ are:

$$
\begin{aligned}
N_{\mathrm{win}} &= \frac{m_{\max} - m_{\min}}{W_{\mathrm{win}}}, \\
t_{\mathrm{cycle}} &= t_{\mathrm{MS1}} + N_{\mathrm{win}}\,t_{\mathrm{MS2}}.
\end{aligned}
$$

Keeping $N_{\mathrm{pts}} = w_b / t_{\mathrm{cycle}} \ge 10$ across $14\ \mathrm{s}$ UHPLC peaks caps $t_{\mathrm{cycle}} \le 1.40\ \mathrm{s}$, locking $N_{\mathrm{win}}$, $W_{\mathrm{win}}$, and Orbitrap/TOF MS2 scan speed into a tight engineering trade-off.

## Fully worked example

Audit all five statistical and acquisition-budget metrics on the synthetic bottom-up proteomics engine `SynProt-8`:

1. **Concatenated target-decoy PSM FDR ($N_T = 4000$ vs. $5000$):**
   Above score cutoff $s$, $N_T = 4000$ target PSMs and $N_D = 36$ decoy PSMs pass:

$$
\begin{aligned}
\mathrm{FDR}_{\mathrm{PSM}} &= 100 \times \frac{36}{4000} = 0.900\%.
\end{aligned}
$$

   In a second replicate passing $N_T = 5000$ target PSMs and $N_D = 40$ decoy PSMs, $\mathrm{FDR}_{\mathrm{PSM}} = 100 \times 40 / 5000 = 0.800\%$. Both clear a $1.00\%$ PSM FDR ceiling.

2. **Protein-level FDR inflation from single-hit decoy scatter:**
   Suppose the $4000$ target PSMs above collapse onto $P_T = 800$ distinct target proteins ($m_T = 5.0$ PSMs/protein), whereas $32$ of the $36$ decoy PSMs scatter onto $P_D = 32$ distinct decoy proteins ($m_D = 1.125$):

$$
\begin{aligned}
\mathrm{FDR}_{\mathrm{prot}} &= 100 \times \frac{32}{800} = 4.00\%.
\end{aligned}
$$

   Protein-level FDR jumps $4.44$-fold above PSM-level FDR ($4.00\%$ vs. $0.90\%$), reproducing the exact statistical failure mode audited on candidate `P_MS_2` in the Module 15 capstone!

3. **Monotonic $q$-value calculation across descending thresholds:**
   Suppose three descending score cutoffs $s_1 > s_2 > s_3$ yield raw target-decoy estimates $\mathrm{FDR}(s_1) = 0.50\%$, $\mathrm{FDR}(s_2) = 1.20\%$, and $\mathrm{FDR}(s_3) = 0.95\%$. Applying the reverse cumulative minimum $q(s_k) = \min_{j \ge k} \mathrm{FDR}(s_j)$ assigns:

$$
\begin{aligned}
q(s_3) &= 0.95\%, \qquad q(s_2) = \min(1.20\%,\ 0.95\%) = 0.95\%, \qquad q(s_1) = \min(0.50\%,\ 0.95\%) = 0.50\%.
\end{aligned}
$$

   Notice that accepting threshold $s_2$ achieves monotonic $q(s_2) = 0.95\%$ (because relaxing slightly to $s_3$ pulls in additional true targets without adding decoys), while local $\mathrm{PEP}(s_2)$ at the boundary stays substantially higher than $0.95\%$.

4. **DIA window count and cycle time budget:**
   Spanning $m/z\ 400$ to $1000$ ($600\ \mathrm{Th}$) with uniform $W_{\mathrm{win}} = 15.0\ \mathrm{Th}$ windows, $t_{\mathrm{MS1}} = 200\ \mathrm{ms} = 0.200\ \mathrm{s}$, and $t_{\mathrm{MS2}} = 30\ \mathrm{ms} = 0.030\ \mathrm{s}$:

$$
\begin{aligned}
N_{\mathrm{win}} &= \frac{1000 - 400}{15.0} = 40\ \text{windows}, \\
t_{\mathrm{cycle}} &= 0.200 + 40 \times 0.030 = 1.400\ \mathrm{s}.
\end{aligned}
$$

   Across $14.0\ \mathrm{s}$ UHPLC peaks, this cycle guarantees $N_{\mathrm{pts}} = 14.0 / 1.400 = 10.0$ deterministic MS2 quantitative points across every eluting peptide simultaneously.

## Regimes, model breakdown and non-clinical scope

Target-decoy FDR estimation and DIA library deconvolution fail silently when their statistical assumptions are violated:
- **Small databases and target-decoy exchangeability violations:** In targeted immunopeptidomics, metaproteomics, or tiny single-pathway databases, decoy counts become too small for low-variance FDR estimates, while homologous peptides differing by a single residue or PTM isomer (non-random "near-target" matches) score systematically higher than reversed decoys—requiring **entrapment database** benchmarks (known absent foreign-species proteins mixed into targets) to verify true FDR calibration!
- **Overfitting in machine-learning rescoring (Percolator / DIA-NN):** Deep-learning retention-time and fragment-intensity rescoring boosts sensitivity dramatically, yet leaks target-decoy labels if cross-validation splits fail to keep identical peptides or homologous sequences strictly separated across folds.
- **Unresolved isoform ambiguity:** Parsimonious grouping controls false protein inflation conservatively, yet cannot prove which specific splice variant is present unless unique proteotypic peptides spanning exon–exon junctions are detected.
- **DIA chimeric fragment interference:** Wide fixed windows ($15$–$25\ \mathrm{Th}$) in dense elution regions co-fragment dozens of peptides simultaneously; variable-width DIA windows (narrower across dense $m/z\ 450$–$750$, wider above $m/z\ 900$) balance precursor density per window far more uniformly.

All PSM tables, decoy counts, and DIA cycle budgets in `SynProt-8` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it confers no academic credit, contains zero clinical proteomics biomarker claims or wet-lab workflows, and makes strictly zero clinical, diagnostic, forensic, or regulated bioanalytical claims.
