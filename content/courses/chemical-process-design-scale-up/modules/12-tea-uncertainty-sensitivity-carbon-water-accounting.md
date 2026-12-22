**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Quantitative techno-economic uncertainty, sensitivity and lifecycle carbon-water accounting

## Learning objectives

- Distinguish equipment-factor (Lang/Guthrie) capital-cost uncertainty classes from deterministic point estimates and binding EPC budgets.
- Derive and recompute factored screening capital allowances, break-even Minimum Selling Price (MSP) bounds, first-order correlated cost-variance propagation ($\sigma_{\text{tot}}$) and Scope 1–2 carbon-water intensity trade-offs.
- Evaluate joint input correlations, Monte Carlo sampling boundaries, lifecycle boundary sensitivity and fail-closed **HOLD** governance before capstone handoff.

## 1. Factored capital uncertainty and break-even Minimum Selling Price (MSP)

Conceptual techno-economic analysis (TEA) precedes detailed mechanical engineering and therefore relies on **factored screening estimates** carrying wide uncertainty bands (typically $\pm 30\%$ to $+50\% / -30\%$ for AACE Class 4–5 conceptual estimates) rather than vendor quotes or fixed bids. In a Lang-factor screening model, delivered major-equipment cost allowance $E$ is scaled by a process-type installation multiplier $F_L$ (reflecting piping, instrumentation, electrical, civil works and indirects) and wrapped by an explicit screening contingency multiplier $(1 + f_{\text{cont}})$:

$$C_{\text{cap,upper}} = E \cdot F_L \cdot (1 + f_{\text{cont}}).$$

For delivered equipment allowance $E = 250$ cost units, fluid-process Lang factor $F_L = 4.2$ and $+25\%$ upper contingency ($1 + f_{\text{cont}} = 1.25$), $C_{\text{cap,upper}} = 250 \times 4.2 \times 1.25 = 1312.5$ cost units (compared to $1050.0$ without contingency). More refined Guthrie bare-module methods apply equipment-specific pressure, alloy and installation multipliers, yet still supply screening ranges rather than EPC commitments. Treating a factored screening estimate as an investment authorization violates G0–G1 governance.

To compare capital-intensive intensified plants against operating-cost-heavy conventional routes without guessing volatile product sale prices, engineers derive the **levelized Minimum Selling Price (MSP)**—the exact break-even unit revenue at which discounted $\text{NPV} = 0$. Setting the Module 1 NPV equation to zero for annual product output $Q_{\text{prod}}$ (mass units/yr), total capital allowance $C_{\text{cap}}$, capital recovery factor $\text{CRF}(i, n) = i / [1 - (1 + i)^{-n}]$ and annual fixed plus variable operating cost $C_{\text{op}}$ yields:

$$0 = -C_{\text{cap}} + \frac{\text{MSP}\cdot Q_{\text{prod}} - C_{\text{op}}}{\text{CRF}(i, n)} \implies \text{MSP} = \frac{C_{\text{cap}}\cdot\text{CRF}(i, n) + C_{\text{op}}}{Q_{\text{prod}}} = \frac{C_{\text{cap,ann}} + C_{\text{op}}}{Q_{\text{prod}}}.$$

With annualized capital charge $C_{\text{cap,ann}} = 400$ cost units/yr, annual operating cost $C_{\text{op}} = 800$ cost units/yr and output $Q_{\text{prod}} = 50$ mass units/yr, $\text{MSP} = (400 + 800)/50 = 24.0$ cost units per mass unit. Omitting the annualized capital charge understates break-even price by one-third ($16.0$).

## 2. First-principles uncertainty propagation, correlation variance and Monte Carlo discipline

### 2.1 Analytical correlated variance propagation versus naive independence

One-at-a-time (OAT) tornado charts vary each parameter singly around a nominal baseline, revealing local partial derivatives $\partial Y / \partial x_k$ while completely missing **joint covariance** among economic drivers. In real chemical processes, feedstock cost, natural-gas heating cost and grid-electricity tariffs frequently co-move positively ($\rho > 0$), while CAPEX escalation co-moves positively with construction schedule delay.

Derive the exact variance of a linear combination of two uncertain unit-cost components—say feedstock cost $C_F$ (mean $\mu_F$, standard deviation $\sigma_F$) and utility energy cost $C_E$ (mean $\mu_E$, standard deviation $\sigma_E$) with Pearson correlation coefficient $\rho = \text{Cov}(C_F, C_E)/(\sigma_F \sigma_E) \in [-1, 1]$—forming total unit operating cost $C_{\text{tot}} = C_F + C_E$:

$$\text{Var}(C_{\text{tot}}) = \mathbb{E}\!\left[\big((C_F - \mu_F) + (C_E - \mu_E)\big)^2\right] = \text{Var}(C_F) + \text{Var}(C_E) + 2\,\text{Cov}(C_F, C_E),$$

which gives the combined standard deviation:

$$\sigma_{\text{tot}} = \sqrt{\sigma_F^2 + \sigma_E^2 + 2\,\rho\,\sigma_F \sigma_E}.$$

More generally, for a smooth nonlinear TEA output $Y(\mathbf{x})$ (such as NPV or MSP) expanded to first order around nominal vector $\boldsymbol{\mu}$ with sensitivity gradient $\mathbf{g} = \nabla_{\mathbf{x}} Y$ and input covariance matrix $\boldsymbol{\Sigma}$, the multivariate delta-method variance is $\text{Var}(Y) \approx \mathbf{g}^T \boldsymbol{\Sigma}\, \mathbf{g}$. Inspect the synthetic cost pair $\sigma_F = 3.0$ cost units/t and $\sigma_E = 5.0$ cost units/t with positive correlation $\rho = 0.50$:

$$\sigma_{\text{tot}} = \sqrt{3.0^2 + 5.0^2 + 2(0.50)(3.0)(5.0)} = \sqrt{9 + 25 + 15} = \sqrt{49} = 7.0\text{ cost units/t}.$$

Sampling $C_F$ and $C_E$ independently ($\rho = 0$) would yield only $\sigma_{\text{ind}} = \sqrt{9 + 25} = \sqrt{34} \approx 5.831$ cost units/t—understating unit-cost dispersion by $16.7\%$ and severely underestimating downside NPV tail risk (such as P10 NPV or P90 MSP)! Quantitative Monte Carlo simulations therefore require explicit copulas or Cholesky-factored correlation matrices ($\boldsymbol{\Sigma} = \mathbf{L}\mathbf{L}^T$), bounded physical parameter supports and convergence checks on Monte Carlo standard error ($\text{SE}_{\text{MC}} = s / \sqrt{N_{\text{draws}}}$).

Reviewers inspect correlated multi-candidate rows in [design-review-candidates.csv](/api/v1/courses/chemical-process-design-scale-up/resources/assessment-specs/design-review-candidates.csv) (`assessment-specs/design-review-candidates.csv`). For `DRC-01` (`capex = 1000`, `annual_cash = 350`, `discount_rate = 0.10`, `years = 5`), discounted $\text{NPV} = -1000 + 350\,[1 - (1.10)^{-5}]/0.10 = +326.7753415$ cost units. Critically, rows `DRC-01` through `DRC-04` are correlated design-candidate alternatives sharing scenario assumptions—never independent statistical samples.

## 3. Scope 1–2 carbon and generic water-intensity accounting trade-offs

Industrial decarbonization frequently shifts emissions across accounting boundaries or trades carbon intensity against water withdrawal. Under greenhouse-gas accounting conventions, **Scope 1** quantifies direct on-site fuel combustion and process vents, **Scope 2** quantifies indirect emissions embedded in purchased electricity, steam or chilled utilities, and **Scope 3** spans upstream feedstocks and downstream product end-of-life (declared outside the Scope 1–2 numeric ledger unless explicitly added). Evaluating a process electrification or utility switch requires net boundary conservation:

$$\Delta E_{\text{Scope 1+2}} = \left(E_{1,\text{new}} + E_{2,\text{new}}\right) - \left(E_{1,\text{base}} + E_{2,\text{base}}\right).$$

Consider switching a synthetic fired heater to electric process heating: Scope 1 drops from $600$ to $120\text{ kg CO}_2\text{e/t}$ while Scope 2 rises from $80$ to $360\text{ kg CO}_2\text{e/t}$ under the regional grid emission factor. The net Scope 1+2 intensity change is $(120 + 360) - (600 + 80) = 480 - 680 = -200\text{ kg CO}_2\text{e/t}$—only $41.7\%$ of the apparent Scope 1 drop ($-480\text{ kg CO}_2\text{e/t}$)! Furthermore, choosing grid-average versus grid-marginal electricity emission factors can flip whether electrification reduces or raises near-term emissions.

Parallel trade-offs arise between carbon capture, evaporative cooling and generic process water consumption (makeup plus blowdown treatment). On candidate `DRC-04` (`scope12_carbon_units = 420`, `water_intensity_units = 160`), an illustrative scalar composite ledger $I_{\text{comp}} = 420 + 0.5(160) = 500.0$ applies a declared $0.5$ trade-off weight. Honest reporting must always tabulate Scope 1, Scope 2, Scope 3 boundary exclusions and generic water intensities separately alongside factor provenance rather than hiding burden shifting inside one opaque index.

## 4. Quantitative comparison: TEA uncertainty and carbon-water accounting regimes

| Analytical Element | Governing Formula | Baseline Synthetic Value | Key Distortion / Boundary Trap | Mandatory Governance Rule |
| --- | --- | --- | --- | --- |
| Lang-factor CAPEX | $C_{\text{cap,upper}} = E\, F_L (1 + f_{\text{cont}})$ | $1312.5$ vs $1050.0$ unbuffered | Treating Class 4–5 factored range as binding EPC quote | Declare estimate class, basis year & contingency |
| Break-even MSP | $(C_{\text{cap}}\cdot\text{CRF} + C_{\text{op}})/Q_{\text{prod}}$ | $24.0$ vs $16.0$ opex-only | Omitting annualized capital understates break-even by $33\%$ | Report $\text{CRF}(i, n)$, tax & utilization basis |
| Correlated cost variance | $\sqrt{\sigma_F^2 + \sigma_E^2 + 2\rho\sigma_F\sigma_E}$ | $7.0$ ($\rho=0.50$) vs $5.831$ ($\rho=0$) | Independent MC sampling understates P10 NPV downside tail | Model empirical covariance ($\mathbf{L}\mathbf{L}^T$) explicitly |
| Scope 1+2 net shift | $(E_{1,\text{new}} + E_{2,\text{new}}) - (E_{1,\text{base}} + E_{2,\text{base}})$ | $-200\text{ kg CO}_2\text{e/t}$ vs $-480$ Scope 1 | Ignoring Scope 2 grid shift or marginal vs average grid factors | Report Scope 1, Scope 2 & Scope 3 boundaries separately |
| Carbon-water trade-off | Separate vectors + sensitivity weight $w$ | `DRC-04`: $420 + 0.5(160) = 500.0$ | Collapsing water scarcity into carbon masks local watershed limits | Keep metrics disaggregated; missing factors stay unresolved |

## 5. Evidence gates before capstone handoff and failure modes

Attractive MSP, positive NPV (`DRC-01`: $+326.78$ cost units) or low composite carbon-water indices never waive unresolved technical gates. In `design-review-candidates.csv`, `DRC-01`, `DRC-02` and `DRC-03` stay on **HOLD** due to missing entrainer compatibility, open manifold maldistribution checks and missing fouling acceptance; `DRC-04` attains only `REVIEW_COMPLETE_SYNTHETIC_ONLY` because its fictional teaching fields are complete—never commercial release or capital sanction. Five recurrent TEA/LCA failure modes are: (1) presenting factored Lang estimates as binding capital bids; (2) dropping annualized capital from MSP; (3) assuming $\rho = 0$ independence across correlated feedstock and energy Monte Carlo inputs; (4) claiming gross Scope 1 reductions without Scope 2 grid shifts or water-treatment burdens; and (5) using composite economic-environmental scores to override unresolved G0–G7 technical **HOLD** gates.

## Scope and sources

Link-only references for this module are [U.S. EPA — Understanding Global Warming Potentials](https://www.epa.gov/ghgemissions/understanding-global-warming-potentials) and [U.S. EPA — WaterSense Program Reference](https://www.epa.gov/watersense). No proprietary cost database, regulatory compliance certification or plant financial model is imported. All candidate rows, cost units and emission/water metrics are synthetic teaching constructions requiring qualified economic, environmental, engineering and safety review before any real decision.
