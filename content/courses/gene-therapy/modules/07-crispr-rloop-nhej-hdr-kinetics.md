# CRISPR-Cas9 R-Loop Energetics, PAM Search, and Double-Strand Break Repair Competition (NHEJ vs. HDR)

**Course:** Gene Therapy (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, human-dosing, or wet-lab viral-packaging protocol claims.

## 1. Facilitated PAM Search and R-Loop Mismatch Discrimination

Programmable RNA-guided endonucleases such as *Streptococcus pyogenes* Cas9 (SpCas9) locate target loci across a genome of $G$ base pairs containing $N_{\text{PAM}}$ protospacer adjacent motifs (PAMs, such as $5'\text{-NGG-}3'$ occurring roughly once every $8\text{–}16\text{ bp}$ in random DNA). If each non-target PAM interrogation requires mean dwell time $\tau_{\text{PAM}}$ and $N_{\text{RNP}}$ active ribonucleoprotein complexes search independently in parallel, the characteristic expected search time $\tau_{\text{search}}$ scales linearly with PAM count and inversely with complex copy number:

$$\tau_{\text{search}} \approx \frac{N_{\text{PAM}}\,\tau_{\text{PAM}}}{N_{\text{RNP}}}.$$

Once bound to a PAM, the sgRNA invades the dsDNA helix starting from the PAM-proximal seed region ($8\text{–}12\text{ nt}$). Mismatch discrimination can be modeled thermodynamically via a kinetic proofreading / conformational gating barrier $\Delta\Delta G_{\text{R-loop}}^\ddagger$: a mismatch inside the seed raises the cleavage transition-state free energy relative to on-target DNA, suppressing the cleavage rate ratio by a Boltzmann factor:

$$\frac{k_{\text{cleave,off}}}{k_{\text{cleave,on}}} = \exp\!\left(-\frac{\Delta\Delta G_{\text{R-loop}}^\ddagger}{RT}\right).$$

## 2. Competing Double-Strand Break Repair Pathways: NHEJ, MMEJ, and HDR

Following nuclease cleavage of unedited alleles $U(t)$ at effective cutting rate $k_{\text{cut}}$, cells resolve double-strand breaks (DSBs) through competing repair pathways: non-homologous end joining (NHEJ, rate $k_{\text{NHEJ}}$, producing insertions/deletions), microhomology-mediated end joining (MMEJ, rate $k_{\text{MMEJ}}$), and homology-directed repair (HDR, rate $k_{\text{HDR}}$ using an exogenous donor template). Treating repair commitments as competing first-order processes from the cleaved DSB intermediate $B(t)$:

$$\frac{dU}{dt} = -k_{\text{cut}}\,U(t), \qquad f_{\text{NHEJ}} = \frac{k_{\text{NHEJ}}}{k_{\text{NHEJ}} + k_{\text{MMEJ}} + k_{\text{HDR}}}, \qquad f_{\text{HDR}} = \frac{k_{\text{HDR}}}{k_{\text{NHEJ}} + k_{\text{MMEJ}} + k_{\text{HDR}}}.$$

Because NHEJ is active throughout the cell cycle ($G_1$, $S$, $G_2$) whereas canonical HDR is restricted largely to $S/G_2$ phases (occupying fraction $\phi_{S/G2}$ of an asynchronous population) and requires donor template co-delivery, effective population-averaged HDR rate scales as $k_{\text{HDR,eff}} = \phi_{S/G2}\,p_{\text{donor}}\,k_{\text{HDR,max}}$. Moreover, if NHEJ indels destroy the sgRNA protospacer or PAM, alleles exit the cleavable pool permanently; total edited fraction after duration $T$ with irreversible NHEJ/HDR resolution is $1 - e^{-k_{\text{cut}} T}$, partitioned into HDR fraction $f_{\text{HDR}}(1 - e^{-k_{\text{cut}} T})$ and NHEJ/MMEJ indel fraction $(1 - f_{\text{HDR}})(1 - e^{-k_{\text{cut}} T})$.

## 3. Worked Example: Synthetic R-Loop Specificity and Repair Partitioning

Consider a synthetic mammalian cell model where $U(0) = 1.000$ undergoes Cas9 cleavage at $k_{\text{cut}} = 0.080\text{ h}^{-1}$ over $T = 24.0\text{ h}$. Cleaved DSBs partition with $k_{\text{NHEJ}} = 0.65\text{ h}^{-1}$, $k_{\text{MMEJ}} = 0.15\text{ h}^{-1}$, and maximal $S/G_2$ HDR rate $k_{\text{HDR,max}} = 0.80\text{ h}^{-1}$ in an asynchronous culture with $\phi_{S/G2} = 0.40$ and donor delivery fraction $p_{\text{donor}} = 0.625$.

1. **Effective HDR rate and pathway branching fractions:**
   $$k_{\text{HDR,eff}} = 0.40 \times 0.625 \times 0.80 = 0.20\text{ h}^{-1}, \qquad k_{\text{tot}} = 0.65 + 0.15 + 0.20 = 1.00\text{ h}^{-1}.$$
   $$f_{\text{HDR}} = \frac{0.20}{1.00} = 0.200\quad (20.0\%), \qquad f_{\text{NHEJ+MMEJ}} = 0.800\quad (80.0\%).$$
2. **Cumulative edited outcomes at $T = 24.0\text{ h}$:**
   $$U(24) = e^{-0.080 \times 24.0} = e^{-1.92} = 0.14661\quad (14.66\%\text{ unedited}).$$
   Total edited alleles $= 1 - 0.14661 = 0.85339$, yielding $\text{HDR} = 0.200 \times 0.85339 = 17.07\%$ and $\text{indel} = 0.800 \times 0.85339 = 68.27\%$.
3. **Mismatch specificity:** If a seed mismatch imposes $\Delta\Delta G_{\text{R-loop}}^\ddagger = 3.20\text{ kcal/mol}$ at $310.15\text{ K}$ ($RT = 0.6163\text{ kcal/mol}$), off-target cleavage slows by $\exp(-3.20/0.6163) = 5.56 \times 10^{-3}$ ($180$-fold suppression).

## 4. Model Assumptions and Scope Boundaries

This linear ODE model neglects iterative re-cleavage of scarless perfect-ligation repairs, donor-template toxicity, and large chromosomal deletions or translocations that evade standard amplicon counting. All constants are synthetic instructional figures; sgRNA design for human therapeutic targets, clinical editing protocols, germline modification, and wet-lab nucleofection recipes are strictly excluded.
