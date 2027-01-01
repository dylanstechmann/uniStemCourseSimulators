# Quality Control and Proficiency Testing: Control Materials and Rule Interpretation

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with 42 CFR Part 493 or any quality-system standard and gives no laboratory QC policy. No physical wet-lab execution is claimed.

Quality control checks whether an analytical run behaved as expected before results are released. Control materials with known target values are measured alongside samples, and the pattern is compared with a mean, standard deviation and decision rules. A Levey-Jennings chart plots control measurements over time so shifts, trends and outliers are visible. Proficiency testing (PT) looks outward: external program samples are tested like patient samples and compared with peer performance. Both activities produce evidence; neither proves clinical validity by itself.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain control materials, Levey-Jennings charts and Westgard-style rule interpretation for synthetic QC.
2. Describe batch acceptance and proficiency-testing concepts with awareness-level limits.
3. Interpret a synthetic two-level QC run and choose a defensible batch decision and follow-up.

## Control materials and Levey-Jennings charts

A control material is a stable, homogeneous sample with an assigned or established target and a measured variability. A new lot is typically evaluated before routine use so that its target and SD are appropriate for the local method. Controls may be at different levels, for example a normal and a high level, to cover the reportable range. The synthetic table `labs/qc-run-results-synthetic.csv` contains Level 1 and Level 2 control runs with replicate values, rule flags and batch decisions for teaching purposes.

A Levey-Jennings chart places the control mean at the centre with lines at plus and minus 1, 2 and 3 standard deviations. A single point beyond 3SD is a clear rejection signal under common teaching rules. Two consecutive points beyond 2SD on the same side can suggest systematic bias, while four consecutive points beyond 1SD on the same side can also suggest a shift. A single point beyond 2SD is commonly treated as a warning to inspect rather than automatic rejection. These are Westgard-style illustrations; laboratories choose and validate their own rule sets.

## Batch acceptance and proficiency testing

Batch acceptance is the decision to release or withhold results from a run. If a control fails a rejection rule, patient results in that run are generally withheld until the failure is investigated. Repeating only the control or changing the target mean to fit the result is not an acceptable fix. The run should be documented, the cause explored and the decision recorded.

Proficiency testing sends unknown samples from an approved external program to a laboratory for analysis. The laboratory treats PT samples like patient specimens, does not refer them to another laboratory, and uses the same method and number of replicates as routine testing. PT performance can reveal systematic problems, but PT is periodic and limited in scope; it complements internal QC rather than replacing it. The CMS CLIA proficiency-testing page and 42 CFR Part 493 are cited here only as link-only awareness references, not as compliance criteria.

## Control-limit arithmetic

For a control with mean $\mu$ and standard deviation $\sigma$, symmetric warning and rejection limits are

$$
L_{2} = \mu \pm 2\sigma, \qquad L_{3} = \mu \pm 3\sigma.
$$

The z-score of a measurement $x$ is

$$
z = \frac{x - \mu}{\sigma}.
$$

The arithmetic converts a measurement into a distance from the mean. The decision rule then interprets that distance together with the run pattern and clinical context.

## Fully worked example

A synthetic Level 1 control has mean **100** and SD **2.5**, so its upper mean-plus-2SD limit is $100 + 2(2.5) = 105$, and a control with mean 50 and SD 2 has a lower mean-minus-3SD limit of $50 - 3(2) = 44$. In a two-level run, Level 1 measures **104.5** against mean 100 and SD 2, giving $z = (104.5 - 100)/2 = 2.25$, which is a 1_2s warning. Level 2 measures **53.6** against mean 50 and SD 1, giving $z = (53.6 - 50)/1 = 3.6$, which exceeds 3SD and triggers a 1_3s rejection. The batch is rejected or held, Level 2 is investigated, and the event and decision are documented. A structured item in the practice bank asks for the same three judgements: rule interpretation, batch decision and follow-up.

## Common mistakes

- Releasing patient results after a control exceeds 3SD because another level passed.
- Changing the control mean or limits to include an outlying result.
- Averaging two control levels as if one could rescue the other.
- Treating a single 2SD event as proof of a specific cause.
- Referring proficiency-testing samples to another laboratory or handling them differently from patient samples.
- Assuming a passing QC run proves clinical validity or absence of all error.

## Limits

The controls, means, SD values, rule flags and batch decisions are synthetic. This lesson teaches awareness-level QC and proficiency-testing concepts with simple arithmetic; it does not specify a laboratory's QC plan or establish compliance with 42 CFR Part 493, CLIA or another framework. Real rule selection, control targets and PT participation follow the laboratory's validated procedures and applicable requirements.

## Sources

ASCP BOC MB credential page (link-only scope comparator), 42 CFR Part 493 and the CMS CLIA proficiency-testing page (link-only awareness references), and the WHO Laboratory Quality Management System Handbook (link-only reference for process control). No source text, table, regulation or figure is reproduced.
