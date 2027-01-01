# Suspension culture: growth modes, seeding density and split arithmetic

**Status:** Original, unreviewed formative instruction for bounded gap-closing lesson 9 of the partial Cell Culture Practice package. All cultures, densities, counts, split ratios and outcomes are synthetic. The lesson develops conceptual instruction and worked arithmetic only; it is not a wet-lab protocol, a bench simulator and does not supply actionable bioreactor operating parameters.

Lesson 3 introduced suspension passaging as direct dilution or transfer of a culture portion, without substrate detachment. This lesson develops that conceptual instruction with worked arithmetic for viable-cell density, seeding volume, fresh-medium volume, split ratio, population doubling level (PDL) and doubling time, and adds awareness-level comparison of shake-flask and stirred/spinner culture, aggregate and clumping behaviour, and sampling representativeness. The eight outlined lessons and the two bounded gap-closing lessons are written and available; the package remains partial, unreviewed and formative-only with no project. Nothing here authorises culture work, predicts real growth or substitutes for a cell-line-specific protocol, a validated counting method or institutional supervision.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compare adherent and suspension growth modes and explain, at awareness level, how shake-flask, static and stirred or spinner vessels differ conceptually without deriving operable bioreactor settings.
2. Calculate viable-cell density, seeding suspension volume, fresh-medium volume and yield-based split ratio for a synthetic suspension passage.
3. Calculate suspension population-doubling and doubling-time values, and evaluate aggregate or clumping awareness, sampling representativeness and the limits of this simulation.

## Adherent and suspension growth modes

Adherent cells need a surface and are judged partly by **confluence**, the fraction of available surface covered. Suspension cells grow dispersed in medium and have no surface-confluence percentage; their corresponding quantity is **viable-cell density**, in viable cells per millilitre. Adherent passage needs washing, dissociation and neutralisation as taught in lesson 3. Suspension passage transfers a portion of the mixed culture, or dilutes the whole culture with fresh medium, so the arithmetic is a dilution and conservation calculation rather than a detachment workflow.

The two modes also differ in what a sample represents. An adherent culture can be locally patchy, but the harvested suspension is mixed before counting. A suspension culture can settle, foam or form clumps; its density must be assessed from a representative, well-mixed sample. The measurement, not the label “suspension”, determines whether the count can support a seeding calculation.

If total cell concentration is $C_{\text{total}}$ and dye-exclusion or fluorescent viability is a percentage, the **viable-cell density** is:

$$
C_{\text{viable}} = C_{\text{total}} \times \frac{\text{viability (\%)}}{100}
$$

For example, a synthetic suspension with $C_{\text{total}} = 2.00 \times 10^{6}$ cells/mL and 90.0% viability has $C_{\text{viable}} = 2.00 \times 10^{6} \times 0.900 = 1.80 \times 10^{6}$ viable cells/mL. In plain text: viable cells/mL = total cells/mL × viability fraction. Seeding from total rather than viable density would systematically deliver fewer viable cells than intended.

## Seeding density and fresh-medium arithmetic

For a target viable-cell density $C_{\text{target}}$ in a final culture volume $V_{\text{final}}$, the number of viable cells wanted is $N_{\text{target}} = C_{\text{target}}V_{\text{final}}$. If the source suspension contains $C_{1}$ viable cells/mL, the volume of suspension to seed is $V_{\text{cells}} = N_{\text{target}}/C_{1}$, and fresh medium brings the culture to its final volume:

$$
N_{\text{target}} = C_{\text{target}}\,V_{\text{final}}, \qquad V_{\text{cells}} = \frac{N_{\text{target}}}{C_{1}} = \frac{C_{\text{target}}\,V_{\text{final}}}{C_{1}}, \qquad V_{\text{fresh}} = V_{\text{final}} - V_{\text{cells}}
$$

**Worked example 1: seeding a suspension split.** A synthetic suspension has $C_{\text{total}} = 2.00 \times 10^{6}$ cells/mL and 90.0% viability, so $C_{\text{viable}} = 1.80 \times 10^{6}$ viable cells/mL. The plan is a 40.0 mL culture at $C_{\text{target}} = 0.45 \times 10^{6}$ viable cells/mL.

- Target viable cells: $N_{\text{target}} = 0.45 \times 10^{6} \times 40.0 = 18.0 \times 10^{6}$ viable cells.
- Seeding suspension volume: $V_{\text{cells}} = 18.0 \times 10^{6} / (1.80 \times 10^{6}) = 10.0$ mL.
- Fresh medium volume: $V_{\text{fresh}} = 40.0 - 10.0 = 30.0$ mL.

If the analyst mistakenly used the total concentration, 2.00 × 10⁶ cells/mL, the calculated volume would be 9.00 mL. That transfers 18.0 × 10⁶ total cells but only 16.2 × 10⁶ viable cells, 10% short of the target. Keep total and viable densities separate in the record.

## Split ratio and population-doubling arithmetic

A **split ratio** records a proportional transfer. Using the yield-based convention from lesson 3, the split denominator is $S = N_{\text{harvest}}/N_{\text{seeded}}$, written as 1:S. It is not interchangeable with a volume ratio unless the concentrations and viabilities before and after transfer are the same. For the synthetic example, a 30.0 mL harvest at 1.80 × 10⁶ viable cells/mL supplies $30.0 \times 1.80 \times 10^{6} = 54.0 \times 10^{6}$ viable cells, that is 54.0 × 10⁶ viable cells. Seeding 18.0 × 10⁶ of them gives $S = 54.0/18.0 = 3.00$, or a yield-based 1:3.00 split.

**Population doubling level** counts doublings, not passage events. For an interval starting with $N_{0}$ viable cells and ending with $N_{f}$, the increment, new cumulative PDL and exponential doubling time over duration $\Delta t$ are:

$$
S = \frac{N_{\text{harvest}}}{N_{\text{seeded}}}, \qquad \Delta\text{PDL} = \log_{2}\!\left(\frac{N_{f}}{N_{0}}\right), \qquad \text{PDL}_{\text{new}} = \text{PDL}_{\text{prev}} + \Delta\text{PDL}, \qquad t_{d} = \frac{\Delta t}{\Delta\text{PDL}}
$$

For a synthetic interval with $N_{0} = 6.75 \times 10^{6}$ viable cells and $N_{f} = 54.0 \times 10^{6}$ viable cells, $N_{f}/N_{0} = 8$, so $\Delta\text{PDL} = \log_{2}(8) = 3.00$, that is log₂(8) = 3.00. A previous cumulative PDL of 12.50 becomes 12.50 + 3.00 = 15.50. If the interval lasted 48.0 h, the estimated doubling time is $48.0/3.00 = 16.0$ h. A ratio below one gives a negative increment and signals loss, incomplete recovery or a counting or volume problem; it is not evidence of negative growth. As in lesson 3, the convention uses viable-cell yield and must be stated explicitly because discarded cells, sampling and aggregation alter it.

## Shake-flask, stirred/spinner and aggregate awareness

Suspension cultures are mixed to keep cells distributed and to support gas exchange. Two common bench formats differ conceptually:

- A **shake flask** (for example, a vented or loosely capped flask on an orbital shaker) mixes by platform motion. Mixing and gas exchange depend on the vessel, fill volume, cap and platform, and cells can settle or form aggregates when motion is insufficient.
- A **spinner flask or stirred vessel** mixes with an impeller. It can give more controlled bulk mixing and gas exchange, but shear near the impeller and air–liquid interface, and uneven mixing, can affect cells. Spinner flasks and stirred-tank bioreactors add ports, probes or control loops that this package does not model.

At awareness level, the important point is that vessel format, inoculum concentration and agitation influence whether suspension cells remain dispersed or form aggregates; published bench comparisons show that aggregate formation and growth can differ across platforms and seeding concentrations (Iworima et al., 2023). This lesson does not give revolutions per minute, impeller geometry, sparging, feed rates, working-volume ratios or any other operable parameter, and supplies no actionable bioreactor parameters. Those are cell-line- and vessel-specific, belong to a validated process or manufacturer instruction, and require institutional review before use.

**Aggregates and clumps** matter to both counting and culture. A suspension may contain single cells, doublets and multicellular clumps. A manual count may treat an unresolved clump as one cell unless a rule is written; an automated image counter may split or merge a clump according to its algorithm, or exclude objects above a size threshold. Large aggregates can develop gradients in nutrients, oxygen and waste, so aggregate size distribution is part of the culture description rather than a cosmetic observation. Record clumping at sampling and when a count is made, and use the cell-line's validated method for dispersal or clump counting; do not infer a single-cell density from a clumped sample without stating the convention.

## Sampling representativeness

A suspension count is only as representative as the sample loaded. Cells settle within minutes, and clumps may settle faster than single cells. Withdraw the sample after gentle but thorough mixing, from the middle of the vessel rather than from the top or bottom, and load or dilute it promptly. Excessive pipetting or foaming can damage cells and bias viability. Replicate samples and replicate chambers help detect settling or loading problems, but they do not remove a shared preparation bias: agreement between two aliquots from the same unmixed culture measures repeatability, not accuracy.

Record the mixing approach, clump state, sample timing, dilution, chamber geometry and any deviations. The synthetic counting rules from lesson 4 apply unchanged; this lesson adds suspension-specific sampling awareness rather than a new wet-lab protocol.

## Limits of this lesson

This lesson is conceptual instruction with synthetic arithmetic. It has no bench simulation, no growth model and no new wet-lab protocol, and it does not model shaking, impeller flow, gas exchange, sparging, feeding schedules or centrifugation choices. Its 40.0 mL culture, 1.80 × 10⁶ viable cells/mL stock, 90.0% viability, 10.0 mL seeding volume, 1:3.00 split, three-doubling interval and 16.0 h doubling time are teaching values, not recommended suspension densities or acceptance criteria. Aggregate awareness is qualitative; no aggregate-size limit or bioreactor setpoint is supplied. Real suspension work requires a cell-line-specific protocol, a validated counting method, appropriate vessel qualification and institutional supervision.

## Common mistakes

- Treating suspension passaging as an adherent detachment protocol, or applying a confluence percentage to a suspension culture.
- Using total rather than viable-cell concentration to calculate seeding volume.
- Adding fresh medium to a final volume without subtracting the seeding suspension volume.
- Treating a 1:3 volume split as a 1:3 yield-based split without checking concentration and viability.
- Confusing passage number with population doubling level, or averaging an unrepresentative settled sample.
- Interpreting automated counts of clumps as single cells, or ignoring aggregate formation when comparing vessels.
- Reading this conceptual lesson as approval to set or change bioreactor operating parameters.

## Scope and sources

| Statement in this lesson | Basis and reuse |
| --- | --- |
| Suspension sampling after mixing, density/viability assessment and direct dilution or transfer without substrate detachment | Thermo Fisher Scientific, Gibco Cell Culture Basics, “Suspension Cell Culture Protocol”, opened 2026-11-15; copyrighted, link-only reference; original wording |
| Letting culture kinetics, records and cell-line-specific requirements guide passage decisions | Thermo Fisher Scientific, Gibco Cell Culture Basics, “Seeding, Subculturing, and Maintaining Cells”, opened 2026-11-15; copyrighted, link-only reference |
| Bench-scale suspension platforms, inoculum concentration and aggregate formation differ; aggregates can be heterogeneous across platforms | Iworima et al., *Frontiers in Bioengineering and Biotechnology* 11 (2023), DOI 10.3389/fbioe.2023.1267007, PMCID PMC10722899; open-access article, link-only reference, no text or figure reproduced |
| Scope comparison only | MIT OpenCourseWare 20.109 Spring 2010 syllabus/calendar; CC BY-NC-SA 4.0, link-only comparator; no equivalence claimed |
| Exact culture volume, densities, split ratio, PDL interval, doubling time and qualitative aggregate/sampling rules | Synthetic teaching choices authored for this lesson; not laboratory acceptance criteria, process validation or operable bioreactor parameters |

All examples and results are original synthetic data developed with substantial AI assistance. Source URLs, licence decisions and access dates are recorded in this package's `source-map.json`, the scope crosswalk and the repository source registry. No text, table, figure, protocol or dataset was copied from a linked source.
