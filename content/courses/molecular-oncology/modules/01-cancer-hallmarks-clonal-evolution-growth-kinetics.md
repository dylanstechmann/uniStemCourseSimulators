# Cancer Hallmarks, Clonal Evolution & Growth Kinetics

## Learning aims

Molecular oncology begins with a deceptively simple question: what distinguishes a malignant population from ordinary tissue growth? The influential hallmark framework answers with a set of acquired capabilities, including sustained proliferation, evasion of growth suppression, resistance to cell death, replicative immortality, induction of angiogenesis, invasion and metastasis, metabolic reprogramming, immune evasion, and genomic instability. Those capabilities are useful organizing categories, but they are not a checklist that a single cell must complete in a fixed order. A tumor is a population of related clones that accumulates heritable changes, competes for space and resources, and adapts to therapy. This module builds the quantitative vocabulary for that population view: exponential growth, doubling time, detection thresholds, Gompertz saturation, and clonal selection. The arithmetic is deliberately simple so that the assumptions, not the algebra, remain the focus.

## Hallmarks, drivers, and the population view

A **driver** alteration confers a selective advantage in a particular tissue context. A **passenger** alteration is carried along without causing the advantage. The same gene can be a driver in one tissue and irrelevant in another, which is why pathway and lineage context matter more than a gene list. Driver discovery therefore combines frequency across cohorts, functional evidence, and positional or sequence signatures of positive selection.

Clonal evolution describes how a founding population diversifies. A clone that acquires a beneficial alteration expands relative to its siblings; a clone that acquires a deleterious alteration shrinks. Therapy adds a powerful selective pressure, so resistant subclones that were rare before treatment can dominate afterwards. Bulk sequencing averages these populations, which means that an allele fraction is a mixture statistic rather than a direct readout of any single cell.

The hallmark framework is best treated as a map of mechanisms that require quantitative follow-up. "Sustained proliferation" is not an explanation until a growth rate is measured and compared with a model. "Immune evasion" is not an explanation until antigen presentation, effector function, and the suppressive microenvironment are specified. This module therefore pairs every conceptual claim with a calculable quantity and an explicit model boundary.

## Derivation: exponential growth, doubling time, and detection

Let $N(t)$ be the number of malignant cells at time $t$ in days. Under the strong assumption that every cell divides with the same constant per-capita rate and that death and resource limitation are negligible, the population follows

$$
\frac{dN}{dt} = rN \quad\Longrightarrow\quad N(t) = N_0 e^{rt},
$$

where $r$ is the continuous growth rate in per day and $N_0$ is the starting population. The **doubling time** $t_d$ is the time required for the population to multiply by two:

$$
2N_0 = N_0 e^{r t_d} \quad\Longrightarrow\quad t_d = \frac{\ln 2}{r}.
$$

Equivalently, over an interval of length $t$ the population completes $\log_2(N(t)/N_0)$ doublings. A **detection threshold** is a stipulated cell number $N_{\mathrm{det}}$ at which a measurement becomes possible. Solving the exponential law for time gives

$$
t_{\mathrm{det}} = \frac{\ln(N_{\mathrm{det}}/N_0)}{r} = t_d \log_2\!\left(\frac{N_{\mathrm{det}}}{N_0}\right).
$$

The logarithmic dependence is the important lesson. A tenfold increase in the detection threshold adds only $\log_2(10) \approx 3.32$ doubling times, whereas a halving of the doubling time halves the detection time.

Real tumors eventually slow. A **Gompertz** model writes the per-capita rate as $r(t) = r_0 \ln(K/N)$, so growth decelerates as the population approaches a carrying capacity $K$. Early in the trajectory, when $N \ll K$, the Gompertz curve is nearly exponential; late in the trajectory it flattens. Fitting a single exponential to a long series therefore overestimates the rate at late times and underestimates it at early times. Reporting the fitted window is part of honest modeling.

## Fully worked example

A synthetic tumor starts at 1.0 billion cells and doubles every 30.0 days. The continuous rate follows from the doubling relation:

$$
r = \frac{\ln 2}{30.0} = 0.02310\ \text{per day}.
$$

After 90.0 days the population has completed $90.0/30.0 = 3$ doublings, so

$$
N(90.0) = 1.0 \times 2^{3} = 8.0\ \text{billion cells}.
$$

Suppose the detection threshold is 1.0 billion cells and the starting population is 0.001 billion cells. The required fold change is $1.0/0.001 = 1000$, so

$$
t_{\mathrm{det}} = 30.0 \times \log_2(1000) = 298.97\ \text{days}.
$$

For contrast, a Gompertz trajectory with the same early rate but a carrying capacity of 100 billion cells would reach 8.0 billion cells more slowly than the exponential prediction, because the per-capita rate declines as the population grows. The exponential number is therefore an upper bound on early growth, not a forecast.

A clonal-selection calculation uses the same exponential logic on a subpopulation. If a resistant clone starts at frequency 0.01 and grows with a small advantage while sensitive cells decline, its frequency follows a logistic ratio rather than a pure exponential. The key point is that a constant bulk growth rate can hide a rapidly changing composition.

## Model limits and scope

The exponential model fails whenever the per-capita rate is not constant. Resource limitation, necrosis, immune pressure, and therapy all change the rate. A single bulk doubling time also cannot identify clonal structure: two tumors with identical volume trajectories can have very different subclone compositions. Detection thresholds are measurement conventions, not biological transitions, and they differ by assay, sample type, and operator.

All values in this module are synthetic teaching inputs. The package is an unreviewed, formative-only personal learning resource developed with substantial AI assistance. It grants no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. Nothing here should be used to estimate an individual patient's prognosis or to plan care.
