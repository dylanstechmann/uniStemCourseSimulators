**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Quantitative techno-economic uncertainty, sensitivity and lifecycle carbon-water accounting

## Learning objectives

- Distinguish equipment-factor (Lang/Guthrie) capital-cost uncertainty intervals from deterministic point estimates and unvalidated project budgets.
- Recompute Monte Carlo sample-mean/variance summaries, minimum selling price (MSP) break-even bounds, and Scope 1–2 carbon-water intensity trade-offs.
- Evaluate joint parameter correlations, boundary sensitivity in lifecycle carbon-water metrics and unresolved evidence gates with HOLD.

## Capital-cost factor uncertainty and MSP bounds

Early-stage process design relies on factored capital estimates rather than vendor quotes or detailed engineering bills of material. In a Lang-factor screening model, total installed plant capital allowance scales delivered major-equipment cost $E$ by a process-type multiplier $F_L$, wrapped with an explicit screening contingency factor to reflect unquoted piping, instrumentation, site development and scope-growth uncertainty. If delivered equipment allowances sum to $E = 250$ cost units, fluid-process Lang factor is $F_L = 4.2$ and upper screening contingency is $+25\%$ (multiplier $1.25$), the upper-bound screening capital allowance is $C_{upper} = 250 \times 4.2 \times 1.25 = 1312.5$ cost units. Treating a factored screening figure as an EPC budget or investment commitment violates G0–G1 governance.

To compare process alternatives with differing capital-versus-operating profiles without assuming product market prices, analysts compute a synthetic break-even Minimum Selling Price (MSP) by summing annualized capital charge and annual operating cost divided by annual generic product output. For an annualized capital charge of $400$ cost units/yr, annual operating cost of $800$ cost units/yr and output of $50$ mass units/yr, $\text{MSP} = (400 + 800)/50 = 24.0$ cost units per mass unit. Omitting the annualized capital charge understates break-even cost by one third ($16.0$).

## Correlated sensitivity and Monte Carlo discipline

One-at-a-time sensitivity tables (tornado charts) rank individual input impacts when each variable moves alone while others stay fixed, missing joint interactions between feedstock cost, energy tariff, catalyst life and capital escalation. Quantitative Monte Carlo sampling can map joint outcome distributions only if input correlations (such as electricity and natural-gas price co-movement, or CAPEX escalation coupled to construction delay) and bounded parameter supports are modeled explicitly. Treating correlated economic inputs as independent draws underestimates tail NPV downside and inflates apparent confidence.

Reviewers can inspect multi-candidate screening entries in [design-review-candidates.csv](/api/v1/courses/chemical-process-design-scale-up/resources/assessment-specs/design-review-candidates.csv) (`assessment-specs/design-review-candidates.csv`). For baseline candidate `DRC-01` (`capex = 1000`, `annual_cash = 350`, `discount_rate = 0.10`, `years = 5`), discounted NPV is $-1000 + 350[1 - (1.10)^{-5}]/0.10 = +326.7753415$ cost units. Notice that rows `DRC-01` through `DRC-04` are correlated design-candidate alternatives sharing scenario structure, never independent statistical samples.

## Scope 1–2 carbon and generic water-intensity trade-offs

Process decarbonization and utility shifts frequently trade one environmental burden against another. Under corporate and process accounting conventions, Scope 1 covers direct on-site fuel or process emissions, whereas Scope 2 covers indirect emissions associated with purchased electricity, steam or chilled utilities. Switching a synthetic process heat load from direct fuel firing to electric heating might reduce Scope 1 emissions from $600$ to $120\text{ kg CO}_2\text{e/t}$ while increasing Scope 2 grid-electricity emissions from $80$ to $360\text{ kg CO}_2\text{e/t}$. The net Scope 1+2 intensity change is $(120 + 360) - (600 + 80) = -200\text{ kg CO}_2\text{e/t}$—only one-third the apparent Scope 1 reduction ($-480$) if Scope 2 shifting were ignored.

Similarly, evaporative cooling or carbon-capture scrubbing can lower stack emissions while increasing generic process water withdrawal or blowdown treatment demand. On `DRC-04` in the candidate CSV (`scope12_carbon_units = 420`, `water_intensity_units = 160`), an illustrative composite ledger `420 + 0.5 × 160 = 500.0` combines carbon and water terms under a declared $0.5$ weighting, but transparent reporting must always display carbon and generic water intensities separately alongside boundary assumptions and grid emission-factor provenance.

## Evidence gates before capstone handoff

Favorable MSP, positive NPV or low composite carbon-water scores never override missing technical evidence. In addition, lifecycle boundary shifts—such as omitting Scope 3 upstream feedstock embodied energy, assuming zero blowdown treatment burden or failing to document grid-marginal versus grid-average electricity emission factors—can reverse apparent option rankings under identical process mass balances. Notice in `design-review-candidates.csv` that `DRC-01`, `DRC-02` and `DRC-03` remain **HOLD** due to missing entrainer compatibility, open manifold maldistribution checks and missing fouling acceptance, while `DRC-04` reaches only `REVIEW_COMPLETE_SYNTHETIC_ONLY`—indicating internal completeness of fictional teaching fields, never commercial release or investment authorization.

Common mistakes include treating Lang-factor estimates as fixed bids, neglecting annualized capital in MSP, sampling correlated economic uncertainties independently, reporting Scope 1 savings without Scope 2 shifts, and collapsing multi-criteria carbon-water-cost metrics to hide unresolved safety or materials HOLDs.

## Scope and sources

Link-only references for this module are [U.S. EPA — Understanding Global Warming Potentials](https://www.epa.gov/ghgemissions/understanding-global-warming-potentials) and [U.S. EPA — WaterSense Program Reference](https://www.epa.gov/watersense). No proprietary cost database, regulatory compliance certification or plant financial model is imported. All candidate rows, cost units and emission/water metrics are synthetic teaching constructions requiring qualified economic, environmental, engineering and safety review before any real decision.
