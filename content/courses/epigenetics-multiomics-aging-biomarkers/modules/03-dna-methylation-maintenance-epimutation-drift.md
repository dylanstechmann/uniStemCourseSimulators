# DNA Methylation CpG Maintenance Fidelity, De Novo Rates & Stochastic Epimutation Drift Across Cell Divisions

## Learning aims

Whereas histone modifications rely on rapid multi-nucleosome positive feedback to survive replication, cytosine methylation at symmetric 5'-CpG-3' dinucleotides (5-methylcytosine, 5mC) possesses a built-in molecular copying template: semi-conservative DNA replication converts every fully methylated CpG dyad into two hemimethylated daughter dyads that directly recruit the maintenance methyltransferase DNMT1 via UHRF1. Yet biochemical copying is never error-free. Even a $1\%$ to $2\%$ per-division maintenance failure rate or a $0.5\%$ de novo methylation error rate accumulates relentlessly across decades of somatic stem-cell divisions, driving monotonic age-associated **epimutation drift**: globally methylated intergenic and repetitive elements lose methylation while unmethylated Polycomb-marked CpG islands gradually gain methylation. In this module we derive the Pfeifer–Otto–Walbot discrete mitotic Markov recurrence for CpG methylation dynamics, solve for exact steady-state equilibria and division half-lives, link site-level convergence to binary Shannon methylation entropy maximization, and contrast passive replication-dependent dilution with active TET-mediated oxidation in post-mitotic tissues.

## Molecular enzymology of CpG dyad maintenance, de novo writing, and TET erasure

In mammalian genomes, approximately $70\%$ to $80\%$ of all CpG dinucleotides are methylated across somatic cells, whereas dense GC-rich **CpG islands** spanning roughly two-thirds of human gene promoters remain largely unmethylated. Three distinct enzymatic processes act on each CpG strand across the life history of a somatic lineage:
1. **Maintenance methylation ($E_m$, DNMT1/UHRF1):** Immediately following DNA synthesis, UHRF1 recognizes hemimethylated CpG dyads via its SRA domain and targets DNMT1 to methylate the newly synthesized daughter strand. Typical in vivo maintenance efficiencies range from $E_m \approx 0.95$ to $0.995$ per division depending on local chromatin accessibility and replication timing (late-replicating partially methylated domains exhibit systematically lower $E_m$).
2. **De novo methylation ($E_d$, DNMT3A and DNMT3B):** De novo methyltransferases add methyl groups to previously unmethylated CpG strands with per-division probability $E_d$, typically $0.002$ to $0.03$ depending on H3K36me3 recruitment (which stimulates DNMT3B over gene bodies) versus H3K4me3 repulsion (which blocks DNMT3A/3B ADD domains at active promoters).
3. **Active enzymatic demethylation (TET1/2/3–TDG–BER):** Even in strictly non-dividing post-mitotic cells such as adult cortical neurons, ten-eleven translocation (TET) dioxygenases oxidize 5mC stepwise into 5-hydroxymethylcytosine (5hmC), 5-formylcytosine (5fC), and 5-carboxylcytosine (5caC); thymine DNA glycosylase (TDG) excises 5fC and 5caC, and base-excision repair (BER) restores unmodified cytosine independently of DNA replication.

## Derivation: Discrete mitotic CpG recurrence, equilibrium drift, relaxation half-life, and methylation entropy

### 1. Strand-level Markov recurrence and closed-form trajectory

Let $m_n \in [0, 1]$ denote the population-averaged methylated fraction of a given CpG locus after $n$ mitotic cell divisions. During division $n \to n + 1$, DNA replication separates each parental strand to pair with a nascent unmethylated strand. With probability $m_n$, a daughter dyad begins hemimethylated and retains methylation with maintenance fidelity $E_m$; with probability $1 - m_n$, a daughter dyad begins unmethylated and acquires a new methyl group with de novo probability $E_d$. Summing both pathways yields the exact linear affine recurrence:

$$\begin{aligned}
m_{n+1} &= E_m\,m_n + E_d\,(1 - m_n) = E_d + (E_m - E_d)\,m_n.
\end{aligned}$$

Setting $m_{n+1} = m_n = m^*$ solves for the unique dynamic equilibrium methylation fraction $m^*$ determined strictly by the ratio of de novo gain to total turnover $(1 - E_m) + E_d$:

$$\begin{aligned}
m^* &= \frac{E_d}{1 - E_m + E_d}.
\end{aligned}$$

Subtracting $m^*$ from both sides gives $(m_{n+1} - m^*) = (E_m - E_d)(m_n - m^*)$, which telescopes immediately to the exact closed-form methylation trajectory after $n$ cell divisions:

$$\begin{aligned}
m_n &= m^* + (m_0 - m^*)\,(E_m - E_d)^n.
\end{aligned}$$

Whenever $0 < E_m - E_d < 1$ (which holds for all imperfectly faithful somatic lineages), $r = E_m - E_d$ acts as a strict geometric contraction factor. Notice a striking biological consequence: regardless of whether a CpG begins heavily methylated ($m_0 \approx 0.90$, e.g., an intergenic repeat) or nearly unmethylated ($m_0 \approx 0.05$, e.g., a Polycomb-poised CpG island), stochastic epimutation drift pulls **both** initial extremes monotonically inward toward intermediate equilibrium $m^*$. Thus the same underlying imperfect copying machinery simultaneously generates age-related global hypomethylation in repeat/PMD regions and focal hypermethylation in developmental CpG islands!

### 2. Epimutation relaxation half-life in cell divisions

Define the relaxation half-life $n_{1/2}$ as the number of cell divisions required to close half of the gap between the initial state $m_0$ and the asymptotic equilibrium $m^*$:

$$\begin{aligned}
(E_m - E_d)^{n_{1/2}} &= \frac{1}{2} \implies n_{1/2} = \frac{-\ln 2}{\ln(E_m - E_d)} \approx \frac{\ln 2}{1 - E_m + E_d}.
\end{aligned}$$

In the continuous-time limit for a stem-cell pool dividing at rate $\lambda$ divisions per year, defining loss rate $\mu_l = \lambda(1 - E_m)$ and gain rate $\mu_d = \lambda E_d$ transforms the recurrence into the linear epimutation ODE:

$$\begin{aligned}
\frac{dm}{dt} &= \mu_d(1 - m) - \mu_l\,m, \qquad m(t) = m^* + (m_0 - m^*)\exp\!\big(-(\mu_l + \mu_d)t\big).
\end{aligned}$$

This continuous-time relaxation law forms the biophysical backbone of mitotic epigenetic clocks (such as epiTOC and Solo-WCGW hypomethylation clocks): tissues with faster cumulative stem-cell turnover accumulate larger $\lambda t$ and therefore drift farther toward $m^*$ at the same chronological age.

### 3. Binary Shannon methylation entropy as a measure of epigenetic disorder

At any single CpG locus with methylated fraction $m \in (0, 1)$, cell-to-cell epigenetic heterogeneity across a tissue population is quantified by the binary Shannon entropy $H(m)$ in bits:

$$\begin{aligned}
H(m) &= -m \log_2(m) - (1 - m)\log_2(1 - m).
\end{aligned}$$

Near clean somatic extremes ($m = 0.02$ or $m = 0.98$), $H(m) = 0.141\ \text{bits}$, indicating uniform epigenetic specification across cells. As mitotic epimutation drift moves $m_n$ toward $0.50$, $H(m)$ climbs monotonically toward its theoretical maximum of $1.000\ \text{bit}$—directly quantifying the progressive loss of cell-to-cell epigenomic fidelity ("epigenetic noise") observed across mammalian aging cohorts.

## Fully worked example

Consider the synthetic somatic CpG locus `SynMeth-3` tracking both an intergenic repeat domain and a Polycomb-poised CpG island:

1. **Equilibrium methylation $m^*$ under varying maintenance/de novo rates:**
   - For a late-replicating locus with maintenance fidelity $E_m = 0.960$ ($4\%$ failure per division) and de novo rate $E_d = 0.010$:

$$\begin{aligned}
m^* &= \frac{0.010}{1 - 0.960 + 0.010} = \frac{0.010}{0.050} = 0.200 \quad (20.0\%).
\end{aligned}$$

   - Raising maintenance fidelity to $E_m = 0.970$ and de novo activity to $E_d = 0.020$ keeps total turnover $1 - E_m + E_d = 0.050$ identical yet doubles the equilibrium level to $m^* = 0.020 / 0.050 = 0.400$ ($40.0\%$).

2. **Methylation drift across $n = 40$ mitotic divisions:**
   Starting from a highly methylated baseline $m_0 = 0.900$ with $E_m = 0.980$ and $E_d = 0.005$:
   - Equilibrium: $m^* = 0.005 / (0.020 + 0.005) = 0.005 / 0.025 = 0.200$.
   - Contraction factor: $r = E_m - E_d = 0.980 - 0.005 = 0.975$.
   - After $n = 40$ divisions ($0.975^{40} = 0.363236$):

$$\begin{aligned}
m_{40} &= 0.200 + (0.900 - 0.200)(0.975)^{40} = 0.200 + 0.700(0.363236) = 0.454265 \quad (45.43\%).
\end{aligned}$$

3. **Focal hypermethylation of an initially unmethylated promoter CpG island:**
   Starting from $m_0 = 0.050$ with $E_m = 0.990$ and $E_d = 0.010$ ($m^* = 0.010 / 0.020 = 0.500$, $r = 0.980$), after $n = 20$ divisions ($0.980^{20} = 0.667608$):

$$\begin{aligned}
m_{20} &= 0.500 + (0.050 - 0.500)(0.980)^{20} = 0.500 - 0.450(0.667608) = 0.199577 \quad (19.96\%).
\end{aligned}$$

4. **Exact epimutation relaxation half-life:**
   For a CpG locus with $E_m = 0.985$ and $E_d = 0.005$ ($r = E_m - E_d = 0.980$):

$$\begin{aligned}
n_{1/2} &= \frac{-\ln 2}{\ln(0.980)} = \frac{-0.693147}{-0.0202027} = 34.31\ \text{cell divisions}.
\end{aligned}$$

   Notice that the small-error continuous approximation $\ln(2) / 0.020 = 34.66$ divisions agrees within $1.0\%$.

5. **Binary Shannon methylation entropy at $m = 0.20$:**

$$\begin{aligned}
H(0.20) &= -0.20 \log_2(0.20) - 0.80 \log_2(0.80) = -0.20(-2.321928) - 0.80(-0.321928) \\
&= 0.464386 + 0.257542 = 0.7219\ \text{bits}.
\end{aligned}$$

   Compare this with $H(0.4543) = 0.9940\ \text{bits}$ after $40$ divisions in step 2: epimutation drift drove the locus nearly all the way to maximal $1.0\ \text{bit}$ disorder!

## Regimes, model breakdown and non-clinical scope

The independent-site affine CpG recurrence captures the core directional physics of mitotic drift, yet breaks down in four biologically vital regimes:
- **Post-mitotic TET-driven remodeling:** Neurons, cardiomyocytes, and skeletal myofibers divide rarely or not at all after development; methylation shifts in these tissues reflect active TET oxidation, DNA-repair-coupled resynthesis, and transcriptional-factor binding rather than DNMT1 mitotic copying errors.
- **Cooperative neighboring-CpG maintenance and collaborative bistability:** DNMT1 exhibits processive activity along clustered CpG stretches and couples with H3K9me2/3 and H3K27me3 chromatin readers; dense CpG islands therefore exhibit cooperative threshold behavior rather than strictly independent single-site decay.
- **Clonal selection and somatic sweep distortion:** In aging hematopoietic or epithelial stem-cell compartments, clones harboring somatic mutations in *DNMT3A*, *TET2*, or *ASXL1* expand preferentially, shifting bulk tissue methylation abruptly through clonal population replacement rather than uniform intracellular drift.
- **Strand-asymmetric hemimethylation pools:** Full two-strand dyad models track unmethylated ($U$), hemimethylated ($H$), and fully methylated ($M$) states separately; the scalar strand recurrence above assumes maintenance completes before the next S phase.

All rates and trajectories for `SynMeth-3` are strictly benign `synthetic-original` computational teaching models. This package is an unreviewed, formative-only, personal open-source learning resource developed with substantial AI assistance; it grants no university credit, contains zero actionable wet-lab DNA-methylation manipulation protocols, and makes strictly zero clinical, diagnostic, or longevity intervention claims.
