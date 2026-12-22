# Microbial genetic exchange: transfer, mapping, and complementation

Bacteria and their phages provide compact systems for asking how genes move, whether two loci are close on a chromosome, and which gene may underlie a mutant phenotype. The transfer event itself does not prove that a transferred gene causes a phenotype. This lesson compares the major routes of genetic exchange and develops two kinds of evidence: entry or co-transfer patterns for linkage, and plasmid complementation for gene function. All strains and counts are fictional teaching examples; the lesson describes inference rather than laboratory procedures.

## Three routes move DNA between cells

**Conjugation** transfers DNA through cell-to-cell contact. An F plasmid can move from an $\mathrm{F}^+$ donor to an $\mathrm{F}^-$ recipient. If F DNA has integrated into the donor chromosome, the strain is called Hfr; transfer then begins at the integrated origin of transfer ($\mathit{oriT}$) and carries chromosomal genes linearly in a characteristic order. Mating is often interrupted before the entire chromosome enters, so early-arriving markers are more likely to be recovered in recipients than late markers. Entry time is a map in minutes of transfer under that donor's orientation and conditions, not a direct distance in base pairs.

**Transformation** occurs when a cell takes up free DNA from its surroundings. A transformed cell can recombine part of that DNA into its genome, but survival or uptake alone does not show which sequence caused a later phenotype. **Transduction** is phage-mediated DNA transfer. In generalized transduction, a phage particle occasionally packages a fragment of bacterial chromosome; genes close enough to fit on the same fragment may be co-transduced. In specialized transduction, imprecise excision of a prophage carries particular bacterial genes adjacent to its insertion site. These mechanisms differ in the source and packaging of the DNA, so the right interpretation depends on which route the experiment used.

## Infer order from entry and linkage from co-transfer

In an interrupted-mating Hfr experiment with ordered median entry times $t_1 < t_2 < \cdots < t_k$, adjacent transfer intervals measure the time difference between consecutive markers:

$$
\Delta t_{i, i+1} = t_{i+1} - t_i, \qquad \sum_{i=1}^{k-1} \Delta t_{i, i+1} = t_k - t_1.
$$

Imagine an Hfr donor in which selected markers first appear at median times of $t_{\text{ilv}} = 4\text{ min}$ for `ilv`, $t_{\text{leu}} = 9\text{ min}$ for `leu`, $t_{\text{azi}} = 15\text{ min}$ for `azi`, and $t_{\text{ton}} = 22\text{ min}$ for `ton`. The supported entry order is `ilv → leu → azi → ton`, with adjacent transfer intervals:

$$
\Delta t_{\text{ilv},\text{leu}} = 9 - 4 = 5\text{ min}, \qquad \Delta t_{\text{leu},\text{azi}} = 15 - 9 = 6\text{ min}, \qquad \Delta t_{\text{azi},\text{ton}} = 22 - 15 = 7\text{ min}.
$$

A later marker can appear less often because mating was interrupted before it entered (transfer survival falls roughly exponentially with distance from $\mathit{oriT}$), so absence from a selected colony is not automatically evidence that the allele is nonfunctional. Selection, recombination, donor orientation and sampling can all shape the observed frequencies.

For generalized transduction, compare co-transduction among $n_x$ recipients selected for a focal marker $x$. If $n_{xm}$ of those transductants also inherit an unselected donor marker $m$, the empirical co-transduction frequency is:

$$
\hat{f}_{\text{co}}(x, m) = \frac{n_{xm}}{n_x}, \qquad \mathrm{SE}(\hat{f}_{\text{co}}) = \sqrt{\frac{\hat{f}_{\text{co}}(1 - \hat{f}_{\text{co}})}{n_x}}.
$$

In a synthetic sample of $n_x = 120$ transductants carrying allele `x`, $n_{xb} = 72$ also carry marker `b`, while $n_{xc} = 18$ carry marker `c`:

$$
\hat{f}_{\text{co}}(x, b) = \frac{72}{120} = 0.60 \quad (\mathrm{SE} \approx 0.045), \qquad \hat{f}_{\text{co}}(x, c) = \frac{18}{120} = 0.15 \quad (\mathrm{SE} \approx 0.033).
$$

Because $\hat{f}_{\text{co}}(x, b) > \hat{f}_{\text{co}}(x, c)$ by a wide margin, `b` is closer to `x` than `c` is under comparable sampling and recovery conditions. Under Wu's idealized uniform-packaging model for a phage carrying fragments of fixed length $L$, co-transduction frequency declines cubically with physical separation $d \le L$:

$$
f_{\text{co}} = \left(1 - \frac{d}{L}\right)^3 \iff \frac{d}{L} = 1 - f_{\text{co}}^{1/3}.
$$

Even under that idealized model ($d_{xb}/L \approx 1 - 0.60^{1/3} \approx 0.157$ versus $d_{xc}/L \approx 1 - 0.15^{1/3} \approx 0.469$), co-transduction provides relative linkage evidence, not a direct base-pair distance: packaged fragment-length variation, local recombination rates, selection and viability all affect recovery. Pairwise co-transduction rates alone may not determine a unique three-marker order (for instance, `b` and `c` could lie on the same side or opposite sides of `x`); a three-factor transduction cross or an Hfr ordering experiment resolves that ambiguity.

## Complementation tests a functional hypothesis

Suppose a bacterial mutant fails to grow when compound Q is the only supplied nutrient. Introduce an empty vector ($V_0$), a plasmid with a wild-type copy of candidate gene `A` ($pA^+$), or a plasmid with candidate gene `B` ($pB^+$). Writing growth outcome $G \in \{0, 1\}$ across the host-plasmid panel:

$$
\begin{aligned}
\text{Wild type} + V_0 &: G = 1\quad (\text{media/assay positive control}), \\
\text{Mutant} + V_0 &: G = 0\quad (\text{empty-vector baseline}), \\
\text{Mutant} + pA^+ &: G = 1\quad (\text{trans complementation supports gene } A), \\
\text{Mutant} + pB^+ &: G = 0\quad (\text{no rescue by gene } B).
\end{aligned}
$$

If only the `A` plasmid restores growth, the result supports the hypothesis that the original defect disrupts `A` function. It does not show which DNA change occurred, whether `A` directly catalyzes the relevant reaction, or whether the plasmid reproduces native expression levels.

The comparison needs controls matched to the claim. A wild-type strain shows that the growth condition can support the phenotype; the empty vector checks for effects of the vector itself; and the mutant without a complementing insert defines the unrescued baseline. A known functional copy serves as a positive control. Independent transformants reduce the chance that one unusual clone explains the result. Expression level and plasmid copy number matter: rescue from strong overexpression can bypass a defect indirectly, while failure to rescue may reflect a missing promoter or an incompatible gene product rather than the wrong candidate. Complementation narrows a functional hypothesis; sequence and expression analyses answer different questions.

## Worked example

In a synthetic interrupted-mating study, marker `m1` enters at $t_1 = 3\text{ min}$, `m2` at $t_2 = 8\text{ min}$, and `m3` at $t_3 = 14\text{ min}$. Computing consecutive differences gives the supported order `m1 → m2 → m3` with intervals:

$$
\Delta t_{1,2} = 8 - 3 = 5\text{ min}, \qquad \Delta t_{2,3} = 14 - 8 = 6\text{ min}, \qquad \Delta t_{1,3} = 14 - 3 = 11\text{ min}.
$$

In a separate transduction study, $\hat{f}_{\text{co}}(x, b) = 72/120 = 0.60$ versus $\hat{f}_{\text{co}}(x, c) = 18/120 = 0.15$ supports closer linkage of `b` to `x`, but gives no exact physical distance without a calibrated packaging and recovery model. A wild-type `A` plasmid that rescues a mutant while an empty vector does not supports an `A`-function hypothesis, subject to expression and vector controls.

## Common reasoning errors

- Confusing transformation, conjugation and phage-mediated transduction because each can move DNA.
- Treating an Hfr entry time ($\Delta t$) as an exact physical distance or ignoring which direction the donor transfers.
- Converting co-transduction frequency $\hat{f}_{\text{co}}$ directly to base pairs without a model for fragment size $L$ and recovery.
- Treating rescue by a plasmid as proof of the exact mutation or a direct biochemical mechanism.
- Interpreting no rescue as evidence against a candidate without checking expression and vector controls.

## Limits of this lesson

All strains, marker names, entry times and counts are synthetic. The unit samples microbial transfer and functional complementation; it does not cover all phage life cycles, transposition, or recombinant-DNA methods, and it is not a protocol for handling microbes. These examples establish no evidence about any clinical isolate or person. The broader course remains partial, unreviewed and formative-only.
