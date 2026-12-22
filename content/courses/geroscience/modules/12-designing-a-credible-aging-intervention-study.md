# Designing a credible aging-intervention study: endpoints, power for survival, and safeguards against fooling ourselves

The course has examined how aging is measured, which mechanisms are implicated, how to read intervention papers and why evidence from models must be weighed carefully before it says anything about people. This final lesson turns those lessons into a design exercise. It asks what a study must include for its result, positive or negative, to be believed, and it computes how large a lifespan study must be. Everything here is a planning exercise with synthetic numbers; it designs no study in people and recommends no intervention.

## Learning objectives

By the end of this lesson, you should be able to:

1. Specify a primary endpoint, comparison and analysis for an aging-intervention study in advance, and justify the choice between lifespan and healthspan endpoints.
2. Estimate the number of deaths and animals needed to detect a stated hazard ratio with a survival comparison.
3. Evaluate a study design for the safeguards that prevent false positives: randomization, blinding, both sexes, multiple sites, pre-registration and handling of censoring and survivor bias.

## Start with the question and the endpoint

A useful design states, before any data exist:

- **Population:** species, strain, sex (both, analyzed separately and together), age at start, housing.
- **Intervention and comparison:** what is given, from what age, and to what control (matched vehicle, same handling).
- **Primary endpoint:** one outcome on which the main conclusion will rest. Lifespan is unambiguous but slow and says nothing about health in late life. Healthspan measures (grip strength, gait, cognition tests, disease incidence) are closer to what people care about but are many, noisy and, when measured late, subject to survivor bias (as in the week 13 lab). A common approach is lifespan as primary, with a small number of healthspan measures pre-specified as secondary and measured at ages when nearly all animals are alive.
- **Analysis:** the survival test (for example, a log-rank test or a Cox model), how censoring is handled, how multiplicity among secondary endpoints is controlled (see the statistics lessons) and the size of difference considered meaningful.

## How many deaths are needed?

For a survival comparison under proportional hazards ($h_1(t) = \text{HR}\cdot h_0(t)$), statistical power depends on the total number of **events** (deaths $d$), not directly on the number of enrolled animals. For two groups with allocation fraction $p_1 \in (0, 1)$, **Schoenfeld's formula** gives $d = \frac{(z_{1-\alpha/2} + z_{1-\beta})^2}{p_1(1 - p_1)(\ln \text{HR})^2}$. Equal randomization ($p_1 = 0.5$) maximizes $p_1(1 - p_1) = 1/4$ and minimizes required deaths:

$$d = \frac{4\left(z_{1-\alpha/2} + z_{1-\beta}\right)^2}{(\ln \text{HR})^2}, \qquad N_{\text{total}} = \frac{d}{p_{\text{ev}}}, \qquad \text{HR}_{\min} = \exp\!\left(-\frac{2\left(z_{1-\alpha/2} + z_{1-\beta}\right)}{\sqrt{d}}\right),$$

where $\text{HR}$ is the hazard ratio to be detected and $p_{\text{ev}}$ is the fraction of animals expected to die before follow-up ends. For $\alpha = 0.05$ (two-sided, $z_{1-\alpha/2} = 1.96$) and $80\%$ power ($z_{1-\beta} = 0.8416$), $(z_{1-\alpha/2} + z_{1-\beta})^2 = (1.96 + 0.8416)^2 \approx 7.849$:

- To detect $\text{HR} = 0.8$ (a $20\%$ lower death rate at every age): $d = 4 \times 7.849 / (\ln 0.8)^2 \approx 630.5$ ($631$ deaths in total).
- To detect $\text{HR} = 0.7$: $d = 4 \times 7.849 / (\ln 0.7)^2 \approx 246.8$ ($247$ deaths).

If $p_{\text{ev}} = 0.80$ ($80\%$ of animals die before the study ends), total enrollment needed is roughly $N_{\text{total}} = d / 0.80 \approx 788$ animals for $\text{HR} = 0.8$, split between the two groups, before allowing for losses or analysis by sex. Many published single-site lifespan studies used far fewer animals than this; they could detect only large effects, and their positive results are more likely to be overestimates (the "winner's curse").

## Safeguards against false positives

- **Randomization** of animals to groups, and of cages to positions in the facility.
- **Blinding** of everyone who scores health measures or decides when an animal must be euthanized for welfare reasons, since those decisions define lifespan.
- **Both sexes**, because effects can differ or appear in only one.
- **Several sites** running the same protocol, because husbandry, diet and pathogens differ between facilities and can produce site-specific results.
- **Pre-registration** of the primary endpoint, analysis and stopping rules.
- **Reporting everything:** all animals, all censoring, all endpoints, including negative results.

Multi-site, pre-registered designs with these features exist in mouse aging research and have reported both positive and negative results for candidate interventions; their negative results are as informative as their positive ones.

## From animals to people

Even a well-designed animal study answers only the question it asked in that species and strain. The evidence-tier lesson describes what would be needed before any claim about human aging: mechanisms that carry across species, validated biomarkers, safety data and, eventually, trials with outcomes that matter. This course does not recommend any intervention for anyone.

## Common mistakes

- Choosing the primary endpoint after seeing the data.
- Powering a lifespan study by number of animals instead of number of deaths.
- Measuring healthspan only late, in survivors, and comparing groups directly.
- Treating one single-site result as established.

## Worked example

**Problem.** A team can afford 200 animals per group, and expects 80% to die during the study. What hazard ratio could they detect with 80% power?

**Step 1.** Expected deaths $d \approx 0.8 \times 400 = 320$.

**Step 2.** Invert Schoenfeld's formula for the minimum detectable hazard ratio:

$$(\ln \text{HR})^2 = \frac{4 \times 7.849}{320} \approx 0.0981 \implies |\ln \text{HR}| \approx 0.313 \implies \text{HR}_{\min} = e^{-0.313} \approx 0.73.$$

**Step 3.** The study can reliably detect only a reduction in death rate of about 27% or more. If the plausible effect is smaller, the design should change (more animals, more sites) or the study should be framed as exploratory.

## Limits of this lesson

All numbers are synthetic, and the event formula is an approximation for proportional hazards with equal groups. The lesson is a design exercise for animal research reasoning; it is not guidance for any study in people and not a recommendation of any intervention.
