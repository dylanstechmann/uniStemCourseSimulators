# Transgenes and homologous gene targeting

Mutagenesis is not the only way to change a locus: a designed construct can replace it through homologous recombination, and embryonic-stem-cell chimera work can carry that replacement into an organism. This original reading adds targeting-construct design, double selection and the chimera route to the existing recombination and mapping material. Every construct, cell count and percentage here is an invented teaching parameter, not a protocol, an animal-work authorization or a validated procedure.

## A targeting construct is two arms and a marker

Stipulate a replacement targeting vector with left homology arm $L_{\text{left}} = 5.0\text{ kb}$, right homology arm $L_{\text{right}} = 3.0\text{ kb}$, and between them a positive-selection marker of length $L_{\text{marker}} = 2.0\text{ kb}$ designed to replace a $L_{\text{deleted}} = 1.5\text{ kb}$ genomic interval containing the gene's second exon. Total homology and net locus length change follow directly from linear bookkeeping:

$$
L_{\text{hom}} = L_{\text{left}} + L_{\text{right}} = 5.0 + 3.0 = 8.0\text{ kb}, \qquad \Delta L = L_{\text{marker}} - L_{\text{deleted}} = 2.0 - 1.5 = +0.5\text{ kb}.
$$

A **replacement**—as opposed to a single-crossover insertion—requires a **double crossover**, one homologous exchange in each arm, so exactly $2$ crossover events are required. The targeted locus comes out $0.5\text{ kb}$ longer than wild type because $2.0\text{ kb}$ of marker DNA replaces $1.5\text{ kb}$ of coding sequence. Net length change $\Delta L$ is an exact design prediction checkable on a restriction or PCR digest before any cell is touched, reflecting the audit habit of this package: write down the predicted allele structure first, then inspect the data.

## Positive and negative selection

Stipulate $N_0 = 2 \times 10^7$ electroporated stem cells with homologous replacement frequency $p_{\text{HR}} = 1.0 \times 10^{-6}$ and random non-homologous integration frequency $p_{\text{rand}} = 1.0 \times 10^{-4}$ ($100$-fold higher than homologous targeting). Positive selection (marker inside the arms) retains both targeted and random integrants, while negative selection (a toxic-prodrug enzyme placed outside the homology arms, lost during homologous double-crossover replacement but retained in most random integrations) kills a fraction $\eta_{\text{neg}} = 0.99$ ($99\%$) of random integrants:

$$
\begin{aligned}
N_{\text{targ}} &= N_0\,p_{\text{HR}} = (2 \times 10^7)(1.0 \times 10^{-6}) = 20\text{ targeted colonies}, \\
N_{\text{rand}} &= N_0\,p_{\text{rand}} = (2 \times 10^7)(1.0 \times 10^{-4}) = 2000\text{ random colonies}, \\
N_{\text{rand,surv}} &= (1 - \eta_{\text{neg}})\,N_{\text{rand}} = (0.01)(2000) = 20\text{ surviving random colonies}.
\end{aligned}
$$

Before negative selection, the targeted share is $f_{\text{pre}} = \frac{20}{20 + 2000} = \frac{1}{101} \approx 0.99\%$. After positive–negative double selection, the surviving pool contains $N_{\text{pool}} = N_{\text{targ}} + N_{\text{rand,surv}} = 20 + 20 = 40$ double-resistant colonies, yielding post-selection purity and enrichment fold:

$$
f_{\text{post}} = \frac{N_{\text{targ}}}{N_{\text{targ}} + N_{\text{rand,surv}}} = \frac{20}{40} = 0.50\;(50\%), \qquad \text{Enrichment fold} = \frac{f_{\text{post}}}{f_{\text{pre}}} = \frac{1/2}{1/101} = 50.5\times.
$$

The enrichment is large ($50.5$-fold) yet still imperfect—$50\%$, not $100\%$—so verifying every surviving colony by DNA analysis (junction PCR or Southern/sequencing audit) is mandatory bookkeeping. Selection enriches a pool; it never identifies an individual clone.

## From chimera to germline

Targeted heterozygous stem cells ($+/m$) are introduced into an early embryo of a distinguishable coat-color genotype; the resulting animal is a chimera whose coat mosaicism reports donor contribution. Stipulate a chimera with donor contribution $c_{\text{donor}} = 0.40$ ($40\%$): if donor contribution to the germline matches that stipulated fraction, a testcross expects about $40\%$ donor-colored offspring, making coat color a convenient screening proxy for donor-derived progeny (note that among donor-derived gametes from a $+/m$ ES line, Mendelian segregation transmits $m$ with probability $\frac{1}{2}$).

Crossing a confirmed heterozygous carrier ($+/m$) to wild type ($+/+$) yields $50\%$ carriers. The informative intercross of two heterozygous carriers ($+/m \times +/m$) recovers standard $1:2:1$ Mendelian proportions:

$$
P(m/m) = \frac{1}{4}\;(25.0\%), \qquad P(+/m) = \frac{1}{2}\;(50.0\%), \qquad P(+/+) = \frac{1}{4}\;(25.0\%).
$$

Once transmitted through the germline, the replacement allele is a heritable strain property tracked by ordinary Mendelian bookkeeping, and the sex-chromosome and pedigree rules from earlier lessons apply unchanged.

## Conditional targeting with *loxP*

A constitutive null allele in every cell is often too blunt (for instance, when global loss causes embryonic lethality). A conditional (*floxed*) allele flanks a chosen critical exon—here exon $4$—with $2$ directly oriented *loxP* recognition sites per modified allele, leaving the allele functionally wild type in the absence of Cre recombinase:

$$
n_{\text{loxP}}(\text{heterozygous floxed } +/\text{fl}) = 2, \qquad n_{\text{loxP}}(\text{homozygous floxed } \text{fl}/\text{fl}) = 2 \times 2 = 4.
$$

When Cre recombinase is expressed from a tissue-specific promoter, recombination between the two *loxP* sites on each floxed chromosome excises exon $4$ exclusively in Cre-positive tissues ($\text{fl} \to \Delta$), while Cre-negative organs retain the intact functional $\text{fl}$ allele. Thus a single animal carries tissue-specific genotypes ($\Delta/\Delta$ in target tissue versus $\text{fl}/\text{fl}$ elsewhere). The design choices—exon choice (ideally causing an out-of-frame deletion upon excision), promoter specificity, and timing—determine what causal claim the experiment supports, and the audit habit applies again: state the predicted allele structure per tissue before inspecting any assay.

## Comparator and boundaries

The [MIT OCW 7.03 Genetics, Fall 2004 calendar](https://ocw.mit.edu/courses/7-03-genetics-fall-2004/pages/calendar/) schedules transgenes and gene targeting in mice as lectures 23 and 24; they are link-only scope comparators. No construct design detail, protocol parameter, animal welfare claim or validated efficiency is imported or asserted here. All numbers are original and AI-assisted with stipulated synthetic parameters; the package remains partial, unreviewed and formative-only.

## Common mistakes

Do not treat double selection as proof of targeting: $50\%$ post-selection enrichment still leaves half the colonies as random integrants requiring DNA verification. Do not call a floxed allele a knockout: without Cre recombinase it remains functionally wild type. Do not confuse somatic coat mosaicism with germline transmission: somatic contribution and heritable transmission are distinct quantities for the same chimera. Do not add the marker's length to both sides of the ledger: only the replaced stretch leaves ($\Delta L = L_{\text{marker}} - L_{\text{deleted}}$).

## Limits of this lesson

Every frequency, cell count and percentage is synthetic. Nothing here describes a real cell line, authorizes embryo work, or predicts any experiment's yield. Qualified review and biological validation remain outside this package.
