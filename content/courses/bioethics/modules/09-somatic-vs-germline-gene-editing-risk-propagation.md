# Somatic vs. Germline Gene Editing: Heritability, Off-Target Propagation, and Intergenerational Governance

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no CRISPR protocol recipes, clinical gene-therapy dosing, reproductive clinic procedures, or FDA/EMA regulatory submissions.

## 1. The Moral and Governance Boundary Between Somatic and Germline Editing

Genome-editing ethics draws a foundational line between **somatic editing**—modifying non-reproductive cells whose DNA changes remain confined to one treated organism—and **heritable germline editing**—modifying gametes, zygotes, or early embryos so alterations transmit to all future descendants. WHO and national academy governance frameworks distinguish four analytical dimensions separating the two:

1. **Consent scope:** Competent adults can consent (or decline) somatic interventions affecting only themselves; future descendants affected by heritable germline edits cannot consent, creating an asymmetric intergenerational commitment.
2. **Reversibility and containment:** Somatic edits terminate with the individual lifespan; unintended germline edits or off-target alleles enter the human gene pool across generations.
3. **Alternative availability:** For monogenic inherited conditions, preimplantation genetic testing (PGT) already identifies unaffected embryos in most couples, narrowing scenarios where heritable editing could claim unique necessity.
4. **Therapy vs. enhancement boundary:** Correcting severe loss-of-function pathology differs normatively from modifying polygenic traits within normal variation, where pleiotropic trade-offs and social inequality concerns amplify.

## 2. Quantitative Off-Target Risk, Mosaicism, and Intergenerational Propagation

Even a low per-locus off-target cleavage probability $p_{\text{off}}$ accumulates rapidly across $L$ homologous genomic candidate sites. Assuming independent off-target events across $L$ candidate loci, the probability of **at least one** unintended off-target edit in a treated genome is:

$$P_{\text{any-off}} = 1 - (1 - p_{\text{off}})^L \approx L\,p_{\text{off}} \quad (\text{when } L p_{\text{off}} \ll 1).$$

In early embryo editing, **mosaicism** arises if editing occurs after the one-cell zygote stage, creating a mixture of edited and unedited blastomeres. If $k$ of $m$ embryonic cells contribute to the primordial germ-cell (PGC) lineage and an off-target edit occurs in fraction $f_{\text{mos}}$ of PGCs, the probability of transmitting that off-target allele in a single conception is $f_{\text{mos}}$ (for a homozygous edit) or $f_{\text{mos}}/2$ (for a heterozygous edit under Mendelian segregation).

Once an unintended neutral or weakly deleterious allele enters a population at initial frequency $q_0$ with per-generation selective disadvantage $s \in [0, 1)$, its expected frequency after $g$ discrete generations under weak selection ($q_g \ll 1$) decays geometrically as:

$$q_g \approx q_0\,(1 - s)^g,$$

whereas a strictly neutral off-target variant ($s = 0$) persists indefinitely in expectation ($E[q_g] = q_0$) subject to genetic drift variance $\text{Var}(q_1) = \frac{q_0(1 - q_0)}{2 N_e}$ in effective population size $N_e$.

Evaluating **intergenerational harm-to-benefit proportionality** discounts future expected harms by factor $\delta^t$ ($\delta \in (0, 1]$):

$$H_{\text{cum}} = \sum_{t=0}^{T-1} h_0\,\delta^t = h_0\,\frac{1 - \delta^T}{1 - \delta} \quad (\text{for } \delta < 1),$$

demonstrating why high generational persistence ($\delta \to 1$) magnifies small per-generation germline errors into large cumulative burdens compared to single-generation somatic interventions ($T = 1$).

## 3. Worked Example: Multi-Locus Off-Target Accumulation and Intergenerational Harm

Consider a synthetic nuclease with per-locus off-target probability $p_{\text{off}} = 4.0 \times 10^{-4}$ across $L = 60$ homologous candidate off-target loci:

1. **Genome-wide off-target probability:**
   $$P_{\text{any-off}} = 1 - (1 - 4.0 \times 10^{-4})^{60} = 1 - 0.97628 = 0.02372 \quad (2.372\%).$$
   Improving specificity $10\times$ ($p'_{\text{off}} = 4.0 \times 10^{-5}$) lowers $P_{\text{any-off}}$ to $1 - (1 - 4.0 \times 10^{-5})^{60} = 2.397 \times 10^{-3}$ ($0.240\%$).
2. **Heterozygous germline mosaic transmission:** If $f_{\text{mos}} = 0.30$ of primordial germ cells carry a heterozygous off-target allele, transmission probability per offspring is $f_{\text{mos}} / 2 = 0.150$ ($15.0\%$).
3. **Cumulative intergenerational harm:** If a single-generation somatic error imposes harm $h_0 = 1.00$ ($T = 1$), whereas an identical heritable error persists with intergenerational weight $\delta = 0.85$ over $T = 10$ generations:
   $$H_{\text{cum}} = 1.00 \times \frac{1 - 0.85^{10}}{1 - 0.85} = \frac{1 - 0.19687}{0.15} = 5.354\times\text{ the somatic burden}.$$

## 4. Model Assumptions and Scope Boundaries

Independent locus probabilities neglect chromatin accessibility heterogeneity and sequence-similarity clustering across off-target sites. Deterministic geometric selection ignores genetic drift fixation in small founder lineages and gene-environment interactions. All quantities are synthetic pedagogical models; wet-lab CRISPR guide design, embryo micromanipulation instructions, human gene-therapy dosing, and clinical regulatory pathways are strictly excluded.
