# Chromosome segregation errors: nondisjunction, aneuploidy and maternal age

Every egg and sperm should carry exactly one copy of each chromosome. When chromosomes fail to separate during meiosis, a process called nondisjunction, gametes with an extra or missing chromosome result, and a zygote formed from one of them is **aneuploid**: trisomic (three copies, $2n + 1$) or monosomic (one copy, $2n - 1$). Aneuploidy occurs in at least $5\%$ of clinically recognized human pregnancies and is the leading genetic cause of pregnancy loss (Hassold and Hunt, 2001). Its frequency also rises with the mother's age, which makes egg aneuploidy one of the clearest examples of a cellular process that declines with age. This lesson traces how errors arise, computes their frequencies with synthetic numbers and separates a descriptive age pattern from its proposed mechanisms.

## Learning objectives

By the end of this lesson, you should be able to:

1. Trace the gametes produced by nondisjunction in meiosis I versus meiosis II and the resulting zygotes (normal, trisomic or monosomic).
2. Calculate expected aneuploid gamete frequencies from per-meiosis error rates, and compare age groups with a relative risk and a risk difference.
3. Evaluate evidence about why segregation errors increase with maternal age, distinguishing a description from a mechanism.

## Two places to go wrong

Meiosis has two divisions. In **meiosis I**, homologous chromosomes (one from each parent) separate. In **meiosis II**, sister chromatids separate. Counting all four haploid products of a single meiosis with a nondisjunction event yields distinct copy-number distributions:

$$
\begin{aligned}
\text{Meiosis I nondisjunction:}\quad & 2\,(n + 1) + 2\,(n - 1) + 0\,(n), \\
\text{Meiosis II nondisjunction (one secondary cell):}\quad & 1\,(n + 1) + 1\,(n - 1) + 2\,(n).
\end{aligned}
$$

- **Nondisjunction in meiosis I:** both homologs go to the same pole. Of the four products, two carry both homologs (disomic, $n + 1$) and two carry none of that chromosome (nullisomic, $n - 1$). None is normal.
- **Nondisjunction in meiosis II** (in one of the two secondary cells): that cell gives one disomic ($n + 1$) and one nullisomic ($n - 1$) product, while the other secondary cell divides normally. Of the four products, two are normal ($n$), one is disomic and one is nullisomic.

Fertilization by a normal haploid gamete ($n$) turns a disomic gamete into a **trisomic** zygote ($2n + 1$) and a nullisomic one into a **monosomic** zygote ($2n - 1$). Most autosomal monosomies and trisomies are lost early in development; trisomy 21 is one of the few autosomal trisomies compatible with survival to birth, although many trisomy 21 pregnancies are also lost.

Molecular markers can tell the two errors apart, using markers at which the parent is heterozygous ($A/a$). Near the centromere, an extra chromosome from a meiosis I error carries the two different homologs of the parent (**heterodisomy**, $A$ and $a$), while one from a meiosis II error carries two copies of the same homolog (**isodisomy**, $A/A$ or $a/a$). Recombination between the centromere and the marker can blur this signature, so markers close to the centromere are used.

## Frequencies from error rates

**Synthetic rate:** suppose that in a fraction $e = 0.04$ of meioses one particular chromosome pair undergoes nondisjunction. Counting all four products of each meiosis (as in spermatogenesis, where every product matures), the per-product disomic fractions are:

$$
\begin{aligned}
P(\text{disomic} \mid \text{all errors in MI}) &= e \times \frac{2}{4} = 0.04 \times \frac{1}{2} = 0.02, \\
P(\text{disomic} \mid \text{all errors in MII}) &= e \times \frac{1}{4} = 0.04 \times \frac{1}{4} = 0.01.
\end{aligned}
$$

More generally, if a fraction $e_{\text{I}}$ of meioses experience MI nondisjunction and $e_{\text{II}}$ experience MII nondisjunction in one secondary cell, the total per-product disomic frequency is $\frac{1}{2}e_{\text{I}} + \frac{1}{4}e_{\text{II}}$ (and total aneuploid product frequency is $e_{\text{I}} + \frac{1}{2}e_{\text{II}}$).

Eggs need a separate argument, because in oogenesis only one of the four products becomes the egg and the others become polar bodies. After a meiosis I error no product is normal, so whichever one becomes the egg is abnormal (disomic or nullisomic with equal chance, $\frac{1}{2}$ each). After a meiosis II error, the egg is abnormal only if the error happened in the secondary oocyte division that produces the egg rather than in the polar body. Per-product and per-egg fractions therefore differ for meiosis II errors, and a calculation should state which denominator it reports.

## Describing the age pattern

**Synthetic registry:** among $N_0 = 4000$ recognized pregnancies in a younger maternal-age band there are $a_0 = 6$ with trisomy 21, and among $N_1 = 1000$ in an older band there are $a_1 = 12$.

$$
\begin{aligned}
R_0 &= \frac{6}{4000} = 0.0015 \quad (1.5\text{ per }1000), \\
R_1 &= \frac{12}{1000} = 0.0120 \quad (12.0\text{ per }1000), \\
\mathrm{RR} &= \frac{R_1}{R_0} = \frac{0.0120}{0.0015} = 8.0, \\
\mathrm{RD} &= R_1 - R_0 = 0.0120 - 0.0015 = 0.0105 \quad (10.5\text{ per }1000).
\end{aligned}
$$

Both summaries matter. The **relative risk** ($\mathrm{RR} = 8.0$) shows how strongly risk scales multiplicatively with age; the **risk difference** ($\mathrm{RD} = 10.5$ per $1000$ pregnancies) shows how many additional affected pregnancies occur in absolute terms. A relative risk of $8.0$ sounds dramatic, yet $98.8\%$ of pregnancies in the older synthetic band are still unaffected. With counts this small, both estimates carry substantial sampling uncertainty (for instance, $\mathrm{SE}(\ln \mathrm{RR}) \approx \sqrt{\frac{1}{12} + \frac{1}{6}} = 0.50$, producing a wide confidence interval).

## From pattern to mechanism

An age curve describes risk; it does not explain it. Human oocytes enter meiosis I before birth and then pause for decades until ovulation, so a 40-year-old's egg has been held in meiosis I for about 40 years. Leading explanations for the age effect include gradual loss of the cohesin protein complexes that hold chromosomes together during that long arrest, and differences in where crossovers formed in the fetal ovary, since crossovers help homologs stay paired. Each is a hypothesis that predicts specific observations, such as more meiosis I errors, weaker sister-chromatid cohesion in older oocytes, or particular crossover patterns in trisomic offspring. Testing such predictions requires direct measurements in oocytes and model organisms, not more age curves. Paternal age has a much smaller effect on whole-chromosome aneuploidy than maternal age.

## Common mistakes

- Confusing meiosis I errors (no normal products) with meiosis II errors (half of the products normal).
- Assuming every disomic gamete gives a live birth with trisomy; most aneuploid conceptuses are lost.
- Reporting only a relative risk ($\mathrm{RR}$) without the absolute risks ($R_0, R_1$) or risk difference ($\mathrm{RD}$).
- Treating an association with age as evidence for a particular cellular mechanism.
- Forgetting that recombination can make a meiosis I error look like a meiosis II error at distal markers.

## Worked example

**Problem.** In a synthetic set of $n = 50$ trisomic conceptions, genotyping a marker close to the centromere shows two different maternal alleles in $k = 38$ and two identical maternal alleles in $12$. What does this suggest, and what fraction of errors occurred in maternal meiosis I?

**Step 1: classify.** At markers where the mother is heterozygous, two different maternal alleles near the centromere indicate a meiosis I error (heterodisomy); two copies of one maternal allele indicate a meiosis II error (isodisomy).

**Step 2: estimate and uncertainty.** The point estimate and approximate $95\%$ Wald margin of error are:

$$
\hat{p}_{\text{MI}} = \frac{38}{50} = 0.76, \qquad 1.96\,\mathrm{SE}(\hat{p}_{\text{MI}}) = 1.96\sqrt{\frac{0.76 \times 0.24}{50}} \approx 0.118 \approx 0.12.
$$

Thus $0.76$ of the errors appear to be meiosis I errors, with an approximate $95\%$ interval of $0.76 \pm 0.12$.

**Step 3: qualify.** Recombination near the marker or a pre-meiotic error could misclassify a few cases, and with $n = 50$ cases the interval is roughly $\pm 0.12$. The pattern is consistent with most maternal errors arising in meiosis I.

## Limits of this lesson

All rates and counts are synthetic and illustrate the arithmetic, not real risk figures. The lesson is not medical or reproductive advice. The cited review is a link-only reference checked for its record and abstract; it supports the frequency statement in the introduction, and the mechanisms are presented as hypotheses.
