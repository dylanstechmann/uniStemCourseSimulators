# Capstone Project Guide: Synthetic Molecular Oncology Case Audit

## Purpose and scope

This guide supports an optional, ungraded capstone in which you audit a small table of synthetic tumor cases. The audit is a reproducibility exercise: every metric is computed from stated inputs with a stated formula, every threshold is applied explicitly, and every limitation is recorded. It is not a clinical exercise. The rows are invented teaching values, not patients, and no output is a diagnosis, prognosis, dosing suggestion, or treatment recommendation.

The capstone uses four package files. `assignments/capstone-rehearsal.csv` contains two rehearsal rows, `assignments/capstone-candidates.csv` contains four candidate rows, `labs/tumor-response-expression-synthetic.csv` supplies a normalized-expression example, and `labs/biomarker-contingency-synthetic.csv` supplies a prevalence-dependent biomarker example. `assignments/capstone-worked-example.md` records the expected arithmetic for the rehearsal rows so that you can check your implementation before auditing the candidates.

## Derivation: the six audit checks

Each row carries a tumor doubling time in days, an expected driver-event count per gene, a tumor mutational burden in mutations per megabase, a cell-free DNA mass in nanograms, a circulating tumor DNA variant allele fraction in percent, a half-maximal inhibitor concentration, a peak concentration, a Hill coefficient, a starting resistant fraction, and a per-day growth advantage. Six checks are computed.

**Check 1, growth rate.** Convert the doubling time to a continuous rate with

$$
r = \frac{\ln 2}{t_d}.
$$

The label `fast-growth` applies when $r$ exceeds 0.030 per day.

**Check 2, driver probability.** Convert the expected driver count $\mu$ to a probability with

$$
P = 1 - e^{-\mu}.
$$

Express $P$ as a percentage; the label `low-driver-probability` applies when $P$ is below 20 percent.

**Check 3, tumor mutational burden.** Use the supplied burden directly. The label `low-tmb` applies when the value is below 10 mutations per megabase. The panel size is fixed for this exercise, so no rescaling is required.

**Check 4, circulating tumor DNA copies.** Convert the cell-free DNA mass to haploid genome equivalents using 3.3 picograms per genome equivalent, then multiply by the variant allele fraction:

$$
n_{\mathrm{mut}} = \frac{W}{0.0033}\,v.
$$

The label `low-ctdna-sensitivity` applies when the expected count is below 20 copies.

**Check 5, target inhibition.** Apply the Hill form

$$
f = \frac{C^n}{K^n + C^n}
$$

with the supplied peak concentration, half-maximal concentration, and coefficient. The label `insufficient-target-inhibition` applies when $f$ is below 60 percent.

**Check 6, resistance outgrowth.** Compute the time for the resistant fraction to rise from $f_0$ to 0.10 at advantage $s$:

$$
t = \frac{\ln(0.10/f_0)}{s}.
$$

The label `early-resistance-risk` applies when $t$ is below 120 days.

A row can carry several labels. The labels are audit flags, not a severity score; a row with one flag is not automatically "better" than a row with two, because the flags describe different failure modes.

## Fully worked example

Rehearsal row R_ONC_1 has a 25.0-day doubling time, a driver count of 0.40, a burden of 12.0 mutations per megabase, 40 nanograms of cell-free DNA at 0.60 percent allele fraction, a half-maximal concentration of 80 nanomolar, a peak of 240 nanomolar, a coefficient of 2.0, a starting resistant fraction of 0.0005, and a 0.06 per day advantage.

The growth rate is $\ln 2/25.0 = 0.02773$ per day, below 0.030, so no fast-growth flag applies. The driver probability is $1 - e^{-0.40} = 0.3297$, or 32.97 percent, above 20 percent. The burden is 12.0, above 10. The expected mutant copies are $(40/0.0033) \times 0.006 = 72.73$, above 20. The inhibited fraction is $240^2/(80^2 + 240^2) = 0.90$, above 60 percent. The outgrowth time is $\ln(0.10/0.0005)/0.06 = 88.31$ days, which is below 120 days, so R_ONC_1 carries the `early-resistance-risk` flag and no other flag.

Rehearsal row R_ONC_2 has a 18.0-day doubling time, a driver count of 0.10, a burden of 6.0, 15 nanograms at 0.20 percent, a half-maximal concentration of 200 nanomolar, a peak of 100 nanomolar, a coefficient of 2.0, a starting resistant fraction of 0.01, and a 0.04 per day advantage. Its growth rate is 0.03851 per day, so it is flagged fast-growth. Its driver probability is 9.52 percent, so it is flagged low-driver-probability. Its burden is 6.0, so it is flagged low-tmb. Its expected copies are 9.09, so it is flagged low-ctdna-sensitivity. Its inhibited fraction is 20.0 percent, so it is flagged insufficient-target-inhibition. Its outgrowth time is 57.56 days, so it is flagged early-resistance-risk. R_ONC_2 therefore carries all six flags, which makes it a useful contrast case rather than a plausible candidate.

The candidate rows apply the same arithmetic. P_ONC_1 carries only the early-resistance flag. P_ONC_2 carries only low-tmb. P_ONC_3 carries fast-growth, low-ctdna-sensitivity, insufficient-target-inhibition, and early-resistance-risk. P_ONC_4 carries low-driver-probability and early-resistance-risk. Your implementation should reproduce those sets exactly before you write any interpretation.

## Milestones and self-assessment

The capstone has five private milestones in Case studio. M1 builds the deterministic audit script and preserves blanks. M2 reproduces the two rehearsal rows by hand and compares them with the worked example. M3 audits the four candidates and ranks them by the severity and reversibility of their weaknesses. M4 perturbs one input per candidate and records which labels flip. M5 writes the one-page scope and limitations statement. Each milestone is a zero-point self-assessment; completing it is evidence of practice, not a grade, credential, or certification.

The final case prompt asks you to connect three confounded observations: a variant with a mid-range posterior that was reported as actionable, a biomarker whose predictive value was transported across prevalence settings, and a targeted agent with high model inhibition but rapid resistant outgrowth. A defensible answer recomputes the predictive value for the new prevalence, explains why the variant remains a variant of uncertain significance, separates target engagement from clinical benefit, and proposes independent combination and monitoring logic without giving clinical advice.

## Data hygiene and limits

Blank cells must remain missing. A zero is a real count in expression data and must not be substituted for an unknown value. Samples flagged for low library complexity are quarantined from the primary comparison and the exclusion is reported. Predictive values are recomputed for each prevalence rather than transported. Every metric is reported with its formula, its inputs, and its precision.

The audit is a synthetic teaching exercise. It cannot establish clinical validity, utility, safety, or cost-effectiveness. It ignores tumor heterogeneity, pharmacokinetics, immune interactions, and patient factors. This package is unreviewed, formative-only, and developed with substantial AI assistance; it grants no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. A real case audit requires validated assays, qualified review, and regulatory oversight that this package does not provide.
