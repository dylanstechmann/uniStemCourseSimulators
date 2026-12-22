# Genome structure, transcript processing and allelic evidence

An association marker can identify a region without identifying the functional change. Before proposing a mechanism, decide what kind of object each assay measures: DNA copy number, RNA abundance, transcript structure, protein activity or phenotype. These quantities are connected, but none can freely substitute for another. This reading develops an original evidence problem in a fictional diploid cell line. It extends [cis/trans regulation](03-gene-regulation-and-causal-perturbation.md) and [expression normalization](14-measuring-gene-expression-normalization-and-false-discoveries.md); those readings supply experimental-unit and normalization prerequisites.

## A locus contains more than a coding interval

A eukaryotic locus can contain a promoter, regulatory elements, transcribed untranslated regions (UTRs), introns and exons contributing to coding sequence (CDS). A primary RNA transcript is processed into mature RNA. Alternative splice choices can change which exon junctions appear without changing the DNA sequence or total number of RNA molecules. A sequence variant may alter protein sequence, transcript processing, RNA stability or regulation, depending on its location and context. Position alone does not prove its effect.

Consider a stipulated transcript with three coding exons of lengths $L_1 = 120$, $L_2 = 81$, and $L_3 = 150$ nucleotides, with complete codons aligned across their boundaries. The included coding segment contains $L_{\text{inc}} = 120 + 81 + 150 = 351$ nucleotides ($117$ codons). Checking whether skipping an internal coding exon of length $\Delta L$ preserves the downstream reading frame reduces to modular arithmetic modulo $3$:

$$
\Delta L \equiv 0 \pmod{3} \implies \text{in-frame deletion of } \frac{\Delta L}{3}\text{ codons.}
$$

Skipping the middle $81$-nucleotide exon gives $L_{\text{skip}} = 351 - 81 = 270$ nucleotides, removing $81 / 3 = 27$ codons and preserving the downstream reading frame because $81 \equiv 0 \pmod{3}$. It does not guarantee that the shortened protein folds or functions. If instead the omitted coding segment were $\Delta L = 80$ nucleotides, $80 \equiv 2 \pmod{3} \ne 0$, so the net deletion shifts the downstream reading frame. This arithmetic assumes the supplied annotation, coding boundaries and splice products are correct; real transcript annotations and nonsense-mediated decay pathways require evidence. Do not divide an entire RNA length by $3$ when untranslated regions are included.

## Copy number and allele dosage

At a heterozygous marker, alleles $A$ and $B$ may initially have one genomic copy each ($1:1$). A duplication of the $A$-bearing segment can produce dosage $A:A:B$ ($c_A = 2$, $c_B = 1$). Under equal DNA sampling and unbiased mapping, the expected genomic $A$ allele fraction is:

$$
f_{\text{DNA},A} = \frac{c_A}{c_A + c_B} = \frac{2}{2 + 1} = \frac{2}{3}.
$$

An RNA $A$ fraction $f_{\text{RNA},A} = \frac{2}{3}$ could therefore simply reflect equal expression per genomic copy. Calling that a twofold regulatory effect from an assumed $1:1$ baseline would confuse DNA dosage with expression per copy.

Read depth alone does not uniquely determine copy number. It depends on library normalization, GC composition, mappability, local repeats, sample mixture and the reference. A heterozygous base fraction adds information, but allele-specific alignment bias can imitate imbalance. Phase also matters: if two variants lie on the same homolog they are in *cis*; if on opposite homologs they are in *trans*. Two unphased heterozygous calls do not reveal which arrangement is present. Distinguishing a regulatory variant from a linked coding change requires phase-aware evidence and functional comparisons.

## Normalize RNA allelic odds by DNA allelic odds

For a simple teaching model, define allelic expression per genomic copy as the ratio of RNA allelic odds to matched genomic DNA allelic odds:

$$
R = \frac{\mathrm{RNA}_A / \mathrm{RNA}_B}{\mathrm{DNA}_A / \mathrm{DNA}_B} = \frac{\mathrm{RNA}_A / \mathrm{DNA}_A}{\mathrm{RNA}_B / \mathrm{DNA}_B}.
$$

This is a **ratio of odds**, not a ratio of allele fractions ($f_{\text{RNA},A} / f_{\text{DNA},A}$). Assume the DNA counts represent genomic dosage and that mapping biases are absent or cancel equivalently between the matched assays. Under those assumptions, $R = 1$ means equal measured RNA per genomic allele copy. It does not prove identical transcription rates: RNA stability and processing also affect steady-state abundance. A value $R < 1$ indicates reduced measured $A$ RNA per copy relative to $B$; it does not by itself locate the causal variant.

In a worked synthetic sample, DNA counts are $\mathrm{DNA}_A = 120$ and $\mathrm{DNA}_B = 60$; RNA counts are $\mathrm{RNA}_A = 90$ and $\mathrm{RNA}_B = 90$. Then:

$$
f_{\text{DNA},A} = \frac{120}{180} = \frac{2}{3}, \qquad f_{\text{RNA},A} = \frac{90}{180} = \frac{1}{2}, \qquad R = \frac{90 / 90}{120 / 60} = \frac{1}{2} = 0.50.
$$

The raw RNA allelic ratio is $1$, yet expression per genomic copy is imbalanced ($R = 0.50$). Repeated sequencing of that same library adds technical reads, not independent biological replicates. Three independently maintained clones come closer to biological replication, though shared origin and culture effects still require explicit experimental design.

For a separate rehearsal, $\mathrm{DNA}_A = 150$, $\mathrm{DNA}_B = 100$, $\mathrm{RNA}_A = 60$, and $\mathrm{RNA}_B = 80$:

$$
f_{\text{DNA},A} = \frac{150}{250} = 0.60, \qquad f_{\text{RNA},A} = \frac{60}{140} = \frac{3}{7}, \qquad R = \frac{60 / 80}{150 / 100} = \frac{0.75}{1.50} = 0.50.
$$

Dividing allele fractions instead, $(3/7) / 0.60 \approx 0.714$, answers a different question and fails to recover the per-copy expression ratio $R = 0.50$. Use the defined odds ratio whenever the scientific estimand is RNA per genomic copy.

## Junction evidence tests transcript structure

Suppose a stipulated, bias-free junction assay has only two possible mature isoforms: the included form carries junction $\text{E1--E2}$ ($J_{\text{inc}}$ reads) and the skipped form carries junction $\text{E1--E3}$ ($J_{\text{skip}}$ reads), with each molecule contributing one informative junction read with equal probability. The estimated inclusion fraction (percent spliced in, $\psi$) and abundance-weighted expected coding length $\mathbb{E}[L]$ are:

$$
\psi = \frac{J_{\text{inc}}}{J_{\text{inc}} + J_{\text{skip}}}, \qquad \mathbb{E}[L] = \psi\,L_{\text{inc}} + (1 - \psi)\,L_{\text{skip}}.
$$

If $J_{\text{inc}} = 72$ reads support inclusion and $J_{\text{skip}} = 24$ support skipping, then:

$$
\psi = \frac{72}{72 + 24} = 0.75, \qquad \mathbb{E}[L] = 0.75(351) + 0.25(270) = 263.25 + 67.50 = 330.75\text{ nucleotides.}
$$

The denominator is the informative included-plus-skipped count ($J_{\text{inc}} + J_{\text{skip}}$), not all reads in the library. In real assays the two junctions can have unequal detection probabilities and additional isoforms; the simple estimate then needs correction or a richer splice model. Note that $330.75$ nucleotides is an expectation over a mixture of full-length ($351\text{ nt}$) and skipped ($270\text{ nt}$) molecules, not the sequence length of a single fractional transcript, and an abundance-weighted average cannot establish whether the shorter isoform is translated, stable, or functional.

In a rehearsal with $J_{\text{inc}} = 54$ and $J_{\text{skip}} = 36$, inclusion is $\psi = 54 / (54 + 36) = 0.60$ (skipping $1 - \psi = 0.40$). If the included coding region is $L_{\text{inc}} = 300\text{ nt}$ and the skipped coding exon is $60\text{ nt}$ ($20$ codons, $L_{\text{skip}} = 240\text{ nt}$), the expected coding length is $\mathbb{E}[L] = 0.60(300) + 0.40(240) = 276\text{ nucleotides}$ under the same two-isoform model.

## A causal design connects several evidence layers

Start by listing the competing explanations. DNA duplication could change dosage; a *cis* regulatory change could affect RNA per copy; a splice change could alter junction usage; cell-state composition could shift several genes simultaneously. Then choose comparisons that separate them. Matched DNA and RNA counts address dosage versus per-copy abundance ($R$). A phase-resolved marker connects a splice product to one homolog. Multiple independent edited and sham-control clones, reciprocal allele edits, and rescue comparisons help distinguish a candidate variant from clonal artifacts. A reporter may isolate one regulatory segment but omit native chromatin and long-range context.

The strongest conclusion must match the endpoints. A change in RNA abundance after a controlled edit supports an effect on measured RNA in that cell model. It does not establish a particular protein activity or an organism-level phenotype. A rescue is stronger when it restores the relevant endogenous dosage and timing; overexpression can bypass the original defect. An absence of an observed difference can also reflect insensitive measurement or the wrong cell state. Report uncertainty and viable alternatives rather than translating an assay label directly into a mechanism.

## Practice and limits

Before opening feedback, reconstruct the two-isoform denominator, calculate genomic and RNA allele fractions, then normalize the allelic odds $R$. List a control for mapping bias, a control for clone effects and an assay for the claimed downstream function. Explain why preserving a reading frame ($\Delta L \equiv 0 \pmod{3}$) is insufficient evidence for normal protein function. The [genome-evidence assignment](../assignments/coursework-02-genome-evidence.md) supplies distinct copy/expression/junction counts and requires a causal diagram and discriminating follow-up.

MIT OCW [7.03 Genetics, Fall 2004 calendar](https://ocw.mit.edu/courses/7-03-genetics-fall-2004/pages/calendar/) and [lecture-note index](https://ocw.mit.edu/courses/7-03-genetics-fall-2004/pages/lecture-notes/) provide link-only scope references for gene structure and eukaryotic genome reasoning. This original reading uses no source sequence, dataset, problem or figure and was developed with substantial AI assistance. Full genome assembly, repeat annotation, chromatin models, gene targeting and cancer genetics remain incomplete. All counts are fictional, assumptions are simplified, and no result concerns a person or clinical interpretation. The package remains partial and unreviewed.
