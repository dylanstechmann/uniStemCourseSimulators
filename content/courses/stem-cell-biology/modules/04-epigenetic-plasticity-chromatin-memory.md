# Epigenetic Plasticity and Chromatin Memory: Bivalent Domains, Methylation Fidelity, and X-State

**Course:** Stem Cell Biology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, dosing, regulatory, or wet-lab culture claims.

## 1. Bivalent Chromatin Poising in Pluripotent Genomes

Even when two cells share identical DNA sequences and similar baseline transcription-factor levels, their responsiveness to inductive signals differs dramatically depending on **chromatin accessibility** and **histone modification memory**. A signature feature of pluripotent stem-cell promoters is **bivalent chromatin**: the simultaneous coexistence of the activating mark **H3K4me3** (trimethylation of histone H3 lysine 4, deposited by Trithorax/COMPASS complexes) and the repressive mark **H3K27me3** (trimethylation of histone H3 lysine 27, deposited by Polycomb repressive complex 2, PRC2) at developmentally poised lineage-specifying loci.

In a kinetic three-state chromatin model, each nucleosome array at a lineage promoter transitions among **unmodified ($U$)**, **active ($A$, H3K4me3-dominated)**, **bivalent ($B$, H3K4me3 + H3K27me3 poised)**, and **silenced ($R$, H3K27me3-dominated)** states. Because H3K4me3 recruits RNA Polymerase II initiation machinery while H3K27me3 holds elongation in check, a bivalent locus maintains near-zero steady-state mRNA output while reducing the kinetic transition barrier needed to resolve rapidly into either $A$ (upon inductive activation) or $R$ (upon silencing of alternative lineages).

Quantitatively, if a promoter resolves from bivalent state $B$ into active state $A$ at rate $k_{BA}$ and into stable repression $R$ at rate $k_{BR}$, the **resolving branching probability** toward activation is:

$$P_{\text{act}} = \frac{k_{BA}}{k_{BA} + k_{BR}}, \qquad \tau_{\text{res}} = \frac{1}{k_{BA} + k_{BR}}.$$

Note the contrast with deeply silenced heterochromatin ($R \to A$), where DNA methylation and H3K9me3 compaction can reduce $k_{RA}$ by orders of magnitude, creating strong **epigenetic hysteresis**: pushing a differentiated cell back to pluripotency requires overcoming far higher chromatin barriers than maintaining an already poised pluripotent locus.

## 2. CpG Maintenance Methylation Fidelity and Exponential Memory Decay

While histone marks turn over within hours to a few cell cycles unless reinforced, **5-methylcytosine (5mC) at symmetric CpG dinucleotides** provides durable mitotically heritable memory. During DNA replication (S phase), a fully methylated parental CpG site becomes **hemimethylated** across both daughter duplexes. Maintenance methyltransferase **DNMT1** (guided by UHRF1) restores full methylation with per-division **maintenance fidelity** $f_m \in [0, 1]$, while *de novo* methylation (DNMT3A/3B) acts at rate $f_d \ll 1$ and active TET-mediated or passive replication-coupled demethylation removes marks.

In the pure passive-loss limit ($f_d = 0$, no active erasure beyond imperfect maintenance), a CpG site initially methylated with probability $M_0$ retains methylation after $n$ cell divisions according to the geometric decay law:

$$M(n) = M_0 \, f_m^{n}.$$

Even a subtle drop in maintenance fidelity causes dramatic divergence over dozens of divisions:
- At high somatic/primed fidelity $f_m = 0.995$, after $n = 50$ divisions $f_m^{50} = 0.995^{50} = 0.7783$ ($77.8\%$ retention).
- In naive hypomethylation regimes (for example, global erasure when DNMT1/UHRF1 recruitment is suppressed and $f_m$ drops to $0.50$, pure replication dilution), methylation halves every division: $0.50^{10} = 9.77 \times 10^{-4}$ after only 10 divisions.

When *de novo* methylation rate $f_d$ per division also operates on unmethylated sites, the single-site Markov transition across one cell cycle is:

$$M_{n+1} = f_m M_n + f_d (1 - M_n) = f_d + (f_m - f_d) M_n,$$

which converges exponentially (with contraction factor $f_m - f_d$) to the steady-state methylation equilibrium:

$$M_\infty = \frac{f_d}{1 - f_m + f_d}.$$

For example, if $f_m = 0.990$ and $f_d = 0.010$, then $M_\infty = \frac{0.010}{0.010 + 0.010} = 0.500$, whereas if $f_m = 0.995$ and $f_d = 0.020$, $M_\infty = \frac{0.020}{0.005 + 0.020} = 0.800$. Incomplete erasure during reprogramming leaves **residual somatic methylation memory** when $n$ is too small for $(f_m - f_d)^n$ to decay below measurement noise, biasing progeny toward their tissue of origin.

## 3. X-Chromosome Dosage State Across Pluripotency Transitions

In female ($XX$) mammalian pluripotent cells, X-chromosome status serves as a sensitive quantitative readout of chromatin state:
- **Naive pluripotency ($X_a X_a$):** Both X chromosomes remain transcriptionally active (*XIST* repressed by the naive pluripotency network), giving an X-linked to autosomal median expression ratio near $X{:}A \approx 1.0$ relative to active baseline (or $2\times$ single-X output prior to dosage compensation, depending on normalization).
- **Primed pluripotency and somatic differentiation ($X_a X_i$):** One X chromosome is coated by *XIST* lncRNA, recruits PRC2/H3K27me3 and CpG island methylation, and becomes transcriptionally silenced ($X_i$), producing monoallelic expression of X-linked genes ($f_{\text{biallelic}} \to 0$ outside escapees) and characteristic Barr-body heterochromatin.
- **Erosion artifact ($X_a X_e$):** Prolonged maintenance in suboptimal primed states can cause irreversible *XIST* loss and partial reactivation without restoring true naive regulation, creating an epigenetic artifact that compromises lineage differentiation fidelity.

## 4. Worked Example: Methylation Decay and Steady-State Epigenetic Memory

Consider synthetic stem-cell locus `SynthEpi-4A` starting at full somatic methylation $M_0 = 0.950$ during a transition where maintenance fidelity is $f_m = 0.960$ and *de novo* methylation rate is $f_d = 0.010$ per cell division:

1. **Steady-state equilibrium:**
   $$M_\infty = \frac{f_d}{1 - f_m + f_d} = \frac{0.010}{1 - 0.960 + 0.010} = \frac{0.010}{0.050} = 0.200.$$
2. **Methylation after $n = 20$ divisions:** Using the exact recurrence solution $M_n = M_\infty + (M_0 - M_\infty)(f_m - f_d)^n$:
   $$f_m - f_d = 0.960 - 0.010 = 0.950, \qquad 0.950^{20} = 0.35849.$$
   $$M_{20} = 0.200 + (0.950 - 0.200)(0.35849) = 0.200 + 0.750(0.35849) = 0.4689.$$
3. **Pure passive loss comparison ($f_d = 0, f_m = 0.960$):** Without *de novo* methylation, $M_{20}^{\text{passive}} = 0.950 \times 0.960^{20} = 0.950 \times 0.44200 = 0.4199$.

Even after 20 divisions, $M_{20} = 0.4689$ remains more than double the asymptotic floor $M_\infty = 0.200$, illustrating why low-passage reprogrammed cells retain detectable **epigenetic memory** of their starting state.

## 5. Model Assumptions and Non-Operational Boundaries

Single-CpG Markov models neglect cooperative neighbor-assisted methylation spreading (histone–DNA cross-talk across CpG islands) and cell-cycle phase heterogeneity. Bivalent poising models simplify multi-subunit chromatin remodeling into lumped first-order rates. All numbers are synthetic mathematical inputs; no laboratory protocols or clinical actions are implied.
