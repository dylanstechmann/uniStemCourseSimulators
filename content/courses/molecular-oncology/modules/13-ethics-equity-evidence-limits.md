# Cancer Ethics, Equity & the Limits of Evidence

## Learning aims

Cancer research produces numbers that are often presented as if they spoke for themselves. They do not. A relative risk reduction, a response rate, a screening detection rate, and a number needed to treat answer different questions, and each can mislead when its denominator, population, or comparison is omitted. This module quantifies three basic evidence summaries — absolute risk reduction, number needed to treat, and overdiagnosis fraction — and then places them in an ethical and equity frame. The aim is to make claims auditable rather than to settle policy.

## Relative and absolute effects

A **relative risk reduction** describes how much a risk changes relative to the control risk. An **absolute risk reduction** (ARR) describes the change in percentage points. The two can differ dramatically. A 25 percent relative reduction from 4 percent to 3 percent is a 1 percentage-point absolute reduction; the same relative reduction from 40 percent to 30 percent is a 10 percentage-point absolute reduction. The relative number sounds the same, but the absolute benefit is ten times larger.

The **number needed to treat** (NNT) is the reciprocal of the absolute risk reduction expressed as a fraction. An ARR of 3 percentage points, or 0.03, gives an NNT of 33.3. That means about 33 patients must be treated for one additional favorable outcome under the trial's conditions. The NNT is a useful communication tool, but it depends on the baseline risk, the time horizon, and the outcome definition.

**Overdiagnosis** occurs when a screening test detects a lesion that would never have caused symptoms or death during the patient's lifetime. The overdiagnosis fraction is the number of such lesions divided by all screen-detected lesions. It is not the same as a false positive: an overdiagnosed lesion is a true cancer by pathology, but it would not have mattered clinically. Overdiagnosis leads to unnecessary treatment and is one of the central harms of screening.

## Derivation: ARR, NNT, and overdiagnosis

Let $R_c$ be the control risk and $R_t$ the treated risk, both as proportions. The absolute risk reduction is

$$
\mathrm{ARR} = R_c - R_t.
$$

With $R_c = 0.15$ and $R_t = 0.12$, the ARR is 0.03, or 3.0 percentage points. The number needed to treat is

$$
\mathrm{NNT} = \frac{1}{\mathrm{ARR}}.
$$

For ARR 0.03, the NNT is 33.3. If the ARR were 0.01, the NNT would be 100; if it were 0.10, the NNT would be 10.

For overdiagnosis, let $D$ be the number of screen-detected lesions and $P$ the number that would have progressed. The overdiagnosis fraction is

$$
f_{\mathrm{over}} = \frac{D - P}{D}.
$$

With 125 detected lesions and 100 that would have progressed, the fraction is $25/125 = 0.20$, or 20.0 percent. The estimate depends on the follow-up period and on the definition of progression; a longer follow-up usually reduces the estimated fraction because more lesions have time to declare themselves.

## Fully worked example

A synthetic trial reduces 10-year risk from 15 percent to 12 percent. The ARR is 3.0 percentage points and the NNT is 33.3. If the control risk were 5 percent and the treated risk 4 percent, the ARR would be 1.0 percentage point and the NNT would be 100. The same relative reduction of 20 percent therefore corresponds to very different absolute benefits.

A screening program detects 125 lesions, of which 25 would never have progressed. The overdiagnosis fraction is 20.0 percent. If the program instead detected 200 lesions with the same 25 non-progressing cases, the fraction would fall to 12.5 percent; the absolute number of overdiagnosed cases is unchanged, but the denominator grew. Reporting both the fraction and the absolute count is more informative than either alone.

An equity example uses the same arithmetic. If a treatment is effective but available only to patients with reliable transport and time off work, the population-level benefit is smaller than the trial's ARR suggests. The trial number describes efficacy under trial conditions; the population number describes effectiveness under real access conditions. The gap between them is an equity issue, not a statistical artifact.

## Model limits and scope

ARR and NNT depend on the baseline risk and the time horizon, so they are not transportable across populations without evidence. Overdiagnosis estimates require long follow-up and are sensitive to the definition of progression. None of these summaries captures quality of life, cost, or distributional effects. A cost-effectiveness analysis requires additional assumptions that this module does not develop.

All values in this module are synthetic teaching inputs. The package is unreviewed, formative-only, and developed with substantial AI assistance. It grants no university credit and provides no clinical, diagnostic, dosing, or treatment guidance. No screening recommendation, treatment recommendation, or health-policy advice is included.
