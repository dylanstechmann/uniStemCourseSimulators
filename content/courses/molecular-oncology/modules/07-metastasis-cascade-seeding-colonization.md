# Metastasis: Seeding, Survival & Colonization

## Learning aims

Metastasis is the leading cause of cancer death, yet it is remarkably inefficient. A tumor can shed millions of cells into the bloodstream, and only a tiny fraction survives, extravasates, and grows in a distant organ. This module quantifies that inefficiency with a simple per-cell probability model and a sequential cascade product. The arithmetic is intentionally transparent so that the assumptions are visible: independent cells, constant probabilities, and no interaction between steps.

## The cascade as a sequence of bottlenecks

The metastatic cascade is usually described as a series of steps: invasion into local tissue, intravasation into vessels, survival in circulation, arrest and extravasation, and colonization of a distant organ. Each step is inefficient, and the product of the step probabilities can be extremely small. A cell that survives the bloodstream may still fail to colonize because the distant tissue lacks the right nutrients, matrix, or vascular support.

Organ tropism is the observation that some cancers metastasize preferentially to specific organs. Explanations include anatomical drainage, seed-and-soil compatibility, and the ability of a tumor cell to recruit a supportive niche. A per-cell probability model with no organ specificity cannot capture tropism, so it should be understood as an aggregate over a heterogeneous population rather than a prediction for any particular site.

Dormancy adds another layer. Disseminated cells can remain viable but non-proliferative for years, and a later change in the microenvironment or immune state can trigger outgrowth. A probability model that counts only immediate colonization therefore misses a clinically important state.

## Derivation: independent seeding and cascade products

Suppose $N$ cells are shed, and each establishes an overt metastasis independently with probability $p$. The probability that at least one succeeds is

$$
P(\text{at least one}) = 1 - (1 - p)^N.
$$

With $p = 0.001$ and $N = 2000$, the probability is $1 - 0.999^{2000} = 0.8648$, or 86.48 percent. For small $p$ and moderate $N$, the approximation $1 - e^{-pN}$ is close: with $pN = 2$, it gives 86.47 percent. The exact and approximate forms agree well here but diverge when $p$ is large.

For a sequential cascade with survival fractions $f_1, f_2, \ldots, f_k$, the overall completion fraction under independence is

$$
F = \prod_{i=1}^{k} f_i.
$$

With fractions 0.8, 0.5, 0.2, and 0.1, the product is $0.8 \times 0.5 \times 0.2 \times 0.1 = 0.008$, or 0.8 percent. A 0.8 percent completion fraction sounds small, but it is applied to a large number of shed cells, which is why absolute shedding rates matter.

The number of cells required for a 50 percent probability of at least one success follows from setting the probability to one half:

$$
0.5 = 1 - (1 - p)^N \quad\Longrightarrow\quad N = \frac{\ln 0.5}{\ln(1 - p)}.
$$

With $p = 0.001$, $N = \ln(0.5)/\ln(0.999) = 692.8$ cells. The logarithmic dependence means that reducing $p$ by a factor of ten requires roughly ten times as many cells to reach the same probability.

## Fully worked example

A synthetic tumor sheds 2000 cells with $p = 0.001$, giving an 86.48 percent probability of at least one metastasis. If the tumor sheds 500 cells instead, the probability falls to $1 - 0.999^{500} = 39.36$ percent. If shedding doubles to 4000 cells, the probability rises to 98.17 percent. The nonlinearity is the point: the first few hundred cells matter far more than the last few thousand.

For the cascade, the four fractions 0.8, 0.5, 0.2, and 0.1 give 0.8 percent. If the first step improves to 0.9, the product becomes 0.9 percent. If the last step falls to 0.05, the product becomes 0.4 percent. A step with a small absolute probability can dominate the product, which is why colonization is often the rate-limiting step.

The 50 percent cell number at $p = 0.001$ is 692.8. At $p = 0.0001$, it rises to 6931.1 cells. The tenfold reduction in per-cell probability requires a tenfold increase in shed cells, a direct consequence of the logarithm.

## Model limits and scope

The model assumes independence across cells and constant probabilities across steps. Neither assumption is biologically exact: cells can cooperate, platelets can shield them, and the microenvironment can change the probability of each step. The model also ignores dormancy and immune surveillance, both of which can change the effective colonization probability over time. A per-cell probability fitted to one setting should not be transported to another without evidence.

All values in this module are synthetic teaching inputs. The package is unreviewed, formative-only, and developed with substantial AI assistance. It grants no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. Nothing here predicts an individual patient's metastatic risk.
