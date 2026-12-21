# Somatic vs. Germline Gene Editing: Heritability, Off-Target Propagation, and Intergenerational Governance

**Course:** Bioethics in Regenerative and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no CRISPR protocol recipes, clinical gene-therapy dosing, reproductive clinic procedures, or FDA/EMA regulatory submissions.

## 1. The Moral and Governance Boundary Between Somatic and Germline Editing

Genome-editing ethics draws a foundational line between **somatic editing**—modifying non-reproductive cells whose DNA changes remain confined to one treated organism—and **heritable germline editing**—modifying gametes, zygotes, or early embryos so alterations transmit to all future descendants. WHO and national academy governance frameworks distinguish four analytical dimensions separating the two:

1. **Consent scope:** Competent adults can consent to (or decline) somatic interventions affecting only themselves; future descendants affected by heritable germline edits cannot consent, creating an asymmetric intergenerational commitment.
2. **Reversibility and containment:** Somatic edits terminate with the individual lifespan; unintended germline edits or off-target alleles enter the human gene pool across generations.
3. **Alternative availability:** For monogenic inherited conditions, preimplantation genetic testing (PGT) already identifies unaffected embryos in most couples, narrowing scenarios where heritable editing could claim unique necessity.
4. **Therapy vs. enhancement boundary:** Correcting severe loss-of-function pathology differs normatively from modifying polygenic traits within normal variation, where pleiotropic trade-offs and social inequality concerns amplify.

## 2. First-Principles Formal Derivation: Off-Target Hazard Accumulation, Drift vs. Selection, and Intergenerational Harm

### 2.1 Heterogeneous Multi-Locus Off-Target Hazard and Wright–Fisher Drift vs. Selection

Even a small per-locus off-target cleavage probability $p_\ell \in (0, 1)$ accumulates rapidly across $L$ homologous candidate sites across a genome. Under independent cleavage probabilities across loci $\ell = 1, \dots, L$, the probability of **zero** off-target events is $\prod_{\ell=1}^L (1 - p_\ell)$, so the genome-wide probability of **at least one** unintended off-target edit is:

$$P_{\text{any-off}} = 1 - \prod_{\ell=1}^{L} (1 - p_\ell) = 1 - \exp\!\left(\sum_{\ell=1}^{L} \ln(1 - p_\ell)\right) \approx 1 - \exp\!\left(-\sum_{\ell=1}^{L} p_\ell\right).$$

When all $L$ sites share identical cleavage probability $p_{\text{off}}$, this reduces to $P_{\text{any-off}} = 1 - (1 - p_{\text{off}})^L \approx L\,p_{\text{off}}$ for $L\,p_{\text{off}} \ll 1$. The heterogeneous hazard sum $\Lambda_{\text{off}} = \sum_{\ell=1}^L p_\ell$ exposes a critical engineering-ethics asymmetry: improving average fidelity across $59$ low-risk sites to $10^{-5}$ still leaves total risk dominated by a single unscreened high-homology hotspot ($p_1 = 0.02$).

In early embryo editing, **mosaicism** occurs if nuclease activity persists past the one-cell zygote stage, yielding a chimera of edited and unedited blastomeres. If fraction $f_{\text{mos}} \in [0, 1]$ of primordial germ cells (PGCs) harbor a **homozygous** off-target edit, single-conception transmission probability equals $f_{\text{mos}}$; if those PGCs are **heterozygous**, Mendelian segregation halves transmission probability per gamete to $f_{\text{mos}} / 2$.

Once an unintended heritable variant enters a diploid population of effective size $N_e$ at initial frequency $q_0 \ll 1$ with purifying selective disadvantage $s_{\text{sel}} \in [0, 1)$, deterministic weak selection reduces expected allele frequency geometrically across discrete generations $g = 0, 1, 2, \dots$:

$$q_{g+1} \approx q_g\,(1 - s_{\text{sel}}) \quad \Longrightarrow \quad q_g \approx q_0\,(1 - s_{\text{sel}})^g,$$

with exact allele-clearance **half-life** $g_{1/2} = \frac{\ln 2}{-\ln(1 - s_{\text{sel}})} \approx \frac{\ln 2}{s_{\text{sel}}}$ generations (e.g., $s_{\text{sel}} = 0.05$ requires $\approx 13.5$ generations—over three centuries—just to halve frequency!). For a strictly neutral off-target allele ($s_{\text{sel}} = 0$), expected frequency persists forever ($E[q_g] = q_0$) while one-generation **Wright–Fisher genetic drift** introduces binomial sampling variance:

$$\text{Var}(q_1 \mid q_0) = \frac{q_0\,(1 - q_0)}{2\,N_e}.$$

More generally, Kimura's diffusion approximation gives the ultimate fixation probability of a variant with selection coefficient $s$ (negative for deleterious, $s = -s_{\text{sel}}$) starting at $q_0$:

$$u_{\text{fix}}(q_0) = \frac{1 - e^{-4 N_e s q_0}}{1 - e^{-4 N_e s}}.$$

Whenever $|2 N_e s| \ll 1$ (**effectively neutral drift regime**, e.g., in small isolated founder lineages), purifying selection fails to purge weakly harmful alleles efficiently and fixation probability approaches the neutral baseline $q_0$.

### 2.2 Coupled Selection-Discounted Intergenerational Harm and the PGT Dominance Bound

To evaluate **intergenerational harm-to-benefit proportionality** formally, suppose a heritable off-target variant imposes unit expected harm $h_0$ in the founder generation ($t = 0$), decays in prevalence by $(1 - s_{\text{sel}})^t$ through purifying selection (or $s_{\text{sel}} = 0$ if neutral/late-onset), and carries ethical intergenerational weight $\delta^t$ ($\delta \in (0, 1]$). Defining the combined generational persistence factor $\gamma = \delta\,(1 - s_{\text{sel}}) \in (0, 1)$, total discounted cumulative harm over $T$ generations sums a finite geometric series:

$$H_{\text{cum}}(T) = \sum_{t=0}^{T-1} h_0\,\gamma^t = h_0\,\frac{1 - \gamma^T}{1 - \gamma}, \qquad H_{\text{cum}}(\infty) = \frac{h_0}{1 - \gamma}.$$

When $s_{\text{sel}} = 0$, $\gamma = \delta$ and the formula reduces to $H_{\text{cum}}(T) = h_0\,\frac{1 - \delta^T}{1 - \delta}$. Because a somatic edit terminates after one generation ($T = 1$, $H_{\text{somatic}} = h_0$), the **intergenerational amplification ratio** $H_{\text{cum}}(T) / h_0$ grows steeply as $\gamma \to 1$—explaining why late-onset deleterious germline errors ($s_{\text{sel}} \approx 0$ because they manifest after reproductive age) accumulate massive long-horizon ethical weight!

Finally, formalize the **PGT alternative boundary**. For parents who are heterozygous carriers of an autosomal recessive trait ($Aa \times Aa$), each embryo is unaffected with Mendelian probability $p_{\text{unaff}} = 0.75$; for an autosomal dominant trait in one heterozygous parent ($Aa \times aa$), $p_{\text{unaff}} = 0.50$. Screening $n_{\text{emb}}$ independent embryos via PGT yields at least one unaffected embryo with probability:

$$P_{\text{PGT}}(n_{\text{emb}}) = 1 - (1 - p_{\text{unaff}})^{n_{\text{emb}}}.$$

Even for a dominant condition ($p_{\text{unaff}} = 0.50$) across $n_{\text{emb}} = 6$ embryos, $P_{\text{PGT}} = 1 - 0.50^6 = 0.9844$ ($98.44\%$); for a recessive condition ($p_{\text{unaff}} = 0.75$), $P_{\text{PGT}} = 1 - 0.25^6 = 0.9998$ ($99.98\%$). Only in extraordinary homozygous-parent edge cases ($aa \times aa$ for recessive or $AA \times aa$ for dominant, where $p_{\text{unaff}} = 0$) does PGT lack an unaffected embryo—quantifying why WHO and national academy frameworks treat heritable germline editing as lacking unique clinical necessity for almost all monogenic inheritance patterns.

## 3. Quantitative Scaling and Regime Comparison

The table contrasts five synthetic gene-editing governance regimes across off-target exposure ($L = 60$, $p_{\text{off}} = 4.0 \times 10^{-4}$), intergenerational weighting ($\delta = 0.90$), and horizon persistence:

| Synthetic Governance Regime | Effective Persistence $\gamma$ | 10-Gen Harm Multiplier $H_{\text{cum}}(10)/h_0$ | Infinite-Horizon Cap $H_{\text{cum}}(\infty)/h_0$ | Consent & Reversibility Status | Conceptual Governance Posture |
| --- | ---: | ---: | ---: | --- | --- |
| Adult somatic edit ($T = 1$) | $0.000$ | $1.000$ | $1.000$ | Direct adult consent; terminates at death | Permitted under rigorous safety/oversight |
| Mosaic germline heterozygote ($f_{\text{mos}} = 0.20$, $s = 0.10$) | $0.810$ (if transmitted) | $0.10 \times 4.623 = 0.462$ (expected post-founder) | $1.00 + 0.10(4.263) = 1.426$ | Partial hidden heritability; unconsented offspring | High audit hazard (mosaicism escapes biopsy) |
| Germline weakly deleterious ($s_{\text{sel}} = 0.10, \delta = 0.90$) | $0.810$ | $4.623$ | $5.263$ | Unconsented descendants; multi-century clearance | Moratorium / stringent threshold bar |
| Germline neutral or late-onset ($s_{\text{sel}} = 0, \delta = 0.90$) | $0.900$ | $6.513$ | $10.000$ | Unconsented; persists indefinitely under drift | Strong international prohibition norm |
| PGT screening alternative ($n_{\text{emb}} = 6$, dominant) | N/A (no edit) | $0.000$ edit off-target | $0.000$ edit off-target | Avoids novel heritable off-target alleles ($98.4\%$ success) | Preferred standard alternative where feasible |

Notice how late-onset or neutral germline errors ($s_{\text{sel}} = 0$) double the infinite-horizon harm multiplier compared with $s_{\text{sel}} = 0.10$ ($10.0\times$ versus $5.26\times$ somatic burden) because purifying selection does not remove alleles that cause harm only after reproductive age.

## 4. Worked Example: Multi-Locus Off-Target Accumulation, Mosaicism, and Coupled Intergenerational Harm

Consider a synthetic nuclease with per-locus off-target probability $p_{\text{off}} = 4.0 \times 10^{-4}$ across $L = 60$ homologous candidate off-target loci:

1. **Genome-wide off-target probability:**
   $$P_{\text{any-off}} = 1 - (1 - 4.0 \times 10^{-4})^{60} = 1 - 0.97628 = 0.02372 \quad (2.372\%).$$
   Improving specificity $10\times$ ($p'_{\text{off}} = 4.0 \times 10^{-5}$) lowers $P_{\text{any-off}}$ to $1 - (1 - 4.0 \times 10^{-5})^{60} = 2.397 \times 10^{-3}$ ($0.240\%$).
2. **Heterozygous germline mosaic transmission:** If $f_{\text{mos}} = 0.30$ of primordial germ cells carry a heterozygous off-target allele, transmission probability per offspring is $f_{\text{mos}} / 2 = 0.150$ ($15.0\%$).
3. **Cumulative intergenerational harm (neutral vs. selected):**
   - For a persistent neutral or late-onset heritable error ($s_{\text{sel}} = 0$) weighted at $\delta = 0.85$ over $T = 10$ generations relative to single-generation somatic harm $h_0 = 1.00$:
     $$H_{\text{cum}} = 1.00 \times \frac{1 - 0.85^{10}}{1 - 0.85} = \frac{1 - 0.19687}{0.15} = 5.354\times\text{ the somatic burden}.$$
   - Adding purifying selection $s_{\text{sel}} = 0.05$ lowers persistence to $\gamma = 0.85(0.95) = 0.8075$, reducing $10$-generation cumulative harm slightly to $\frac{1 - 0.8075^{10}}{1 - 0.8075} = 4.583\times$ somatic burden—still more than $4.5$-fold higher than a somatic error!

## 5. Model Breakdown and Governance Confounders

Simple off-target and geometric propagation equations overlook five biological and social confounders:

- **Structural rearrangements and large deletions:** Scalar single-locus probabilities $p_{\text{off}}$ capture point indels at homologous off-target motifs but omit on-target large kilobase deletions, chromosomal translocations, and loss-of-heterozygosity events that standard short-read amplicon panels fail to detect.
- **Pleiotropy and gene-environment context:** An allele that appears benign or beneficial in one environment can impose deleterious trade-offs in another (antagonistic pleiotropy), invalidating static fixed-sign selection coefficients $s_{\text{sel}}$ across future centuries.
- **Biopsy sampling error under embryonic mosaicism:** Testing a few trophectoderm cells cannot guarantee that unbiopsied inner-cell-mass or primordial germ-cell lineages are free of mosaic edits, creating false negative safety assurances.
- **Ethical contestation over intergenerational discounting ($\delta < 1$):** Economic-style exponential discounting ($\delta = 0.85$) treats distant descendants' welfare as exponentially less weighty than present welfare; many bioethicists argue that $\delta$ should approach $1.0$ for irreversible harms, which causes $H_{\text{cum}}(T)$ to grow linearly without bound!
- **Distributive access and stigmatization risks:** Even if technical off-target probabilities dropped to zero, unequal availability of non-therapeutic polygenic enhancement could entrench socioeconomic stratification and undermine disability-justice norms.

## 6. Scope Boundaries

All off-target probabilities, mosaic fractions, drift variances, PGT probabilities, and intergenerational harm multipliers above are synthetic pedagogical models. Wet-lab CRISPR guide design, embryo micromanipulation instructions, reproductive clinic procedures, human gene-therapy dosing, and FDA/EMA clinical regulatory pathways are strictly excluded from this course.
