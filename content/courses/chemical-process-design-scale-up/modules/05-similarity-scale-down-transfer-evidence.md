**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Similarity, scale effects and technology-transfer evidence

## Learning objectives

- Derive dimensionless stirred-tank, heat-removal and reaction-transport scaling laws to quantify exact non-similarity conflicts across length scales.
- Analyze mixing, selectivity, separation and fouling scale effects and formulate targeted scale-down hypotheses without asserting full physical equivalence.
- Plan DOE structures, correlated measurement-uncertainty budgets, pilot campaigns and technology-transfer dossiers preserving true experimental units and fail-closed **HOLD** gates.

## 1. Similarity is selective, never universal

Chemical process scale-up begins by identifying which physical mechanisms govern yield, selectivity, thermal safety and product quality. **Geometric similarity** maintains constant shape ratios ($H/D$, $D_i/D$, baffle width $/D$), **kinematic similarity** preserves homologous velocity-ratio fields, and **dynamic similarity** equates all active force, heat and mass-transfer dimensionless groups—such as Reynolds ($\mathrm{Re}$), Froude ($\mathrm{Fr}$), Power ($\mathrm{Po}$ or $N_p$), Nusselt ($\mathrm{Nu}$), Sherwood ($\mathrm{Sh}$) and Damköhler ($\mathrm{Da}$). Because a single working fluid under Earth gravity cannot simultaneously keep every dimensionless group invariant as characteristic diameter $D$ grows by a factor $S = D_2 / D_1 > 1$, complete dynamic similarity is mathematically overdetermined. A rigorous G2 scale-up review must therefore declare explicitly which governing group is matched, which secondary groups inevitably drift, and why the resulting distortion does or does not invalidate the scale-transfer hypothesis.

Dimensionless groups are analytical tools, not certificates of safe operation. Correlation validity ranges, impeller and baffle geometry, rheological transitions and transient feed histories all constrain extrapolation. Generic accounting species $\mathrm{A}$, $\mathrm{B}$ and $\mathrm{S}$ forbid inferring real thermophysical properties; unknown property or regime parameters remain **unresolved** rather than assigned convenient defaults.

## 2. First-principles scale-up derivations and non-similarity conflicts

### 2.1 Stirred-tank power, impeller tip speed, Reynolds number and turbulent blend time

For geometrically similar baffled vessels ($V \propto D^3$) operated in the fully turbulent regime ($\mathrm{Re}_i = \rho N D^2 / \mu > 10^4$), the impeller Power number $N_p = P / (\rho N^3 D^5)$ approaches a geometry-dependent constant. Total shaft power $P$ and volume-averaged power dissipation $\bar{\varepsilon} \propto P / V$ therefore scale as:

$$P = N_p \rho N^3 D^5 \propto N^3 D^5, \qquad \frac{P}{V} \propto \frac{N^3 D^5}{D^3} = N^3 D^2.$$

Let $S = D_2 / D_1$ denote the linear geometric scale ratio (volume ratio $V_2 / V_1 = S^3$) at identical fluid properties ($\rho_2 = \rho_1$, $\mu_2 = \mu_1$). Notice how different scale-up rules generate irreconcilable exponents of $S$:

1. **Constant impeller rotational speed ($N_2 = N_1$):** Power per volume grows quadratically with diameter,
   $$\frac{(P/V)_2}{(P/V)_1} = \left(\frac{D_2}{D_1}\right)^2 = S^2.$$
   Tripling diameter ($S = 3$) multiplies modeled $P/V$ by $3^2 = 9$ (and total power by $S^5 = 243$!), quickly violating mechanical shaft and motor limits.
2. **Constant power per unit volume ($(P/V)_2 = (P/V)_1$):** Holding $N^3 D^2$ invariant forces rotational speed to decrease as:
   $$\frac{N_2}{N_1} = \left(\frac{D_2}{D_1}\right)^{-2/3} = S^{-2/3}.$$
   Two critical consequences follow immediately. First, **impeller tip speed** $u_{\text{tip}} = \pi N D$ (which governs maximum local shear and fragile crystal or cell attrition) *increases* with scale:
   $$\frac{u_{\text{tip},2}}{u_{\text{tip},1}} = \frac{N_2 D_2}{N_1 D_1} = S^{-2/3} \cdot S = S^{+1/3}.$$
   Second, because dimensionless turbulent mixing time satisfies $N \theta_m \approx \text{const}$ in geometrically similar fully turbulent vessels, **macromixing blend time** $\theta_m \propto N^{-1}$ *lengthens* substantially at plant scale:
   $$\frac{\theta_{m,2}}{\theta_{m,1}} = \frac{N_1}{N_2} = \left(\frac{D_2}{D_1}\right)^{2/3} = S^{2/3}.$$
   Scaling linear diameter by $S = 8$ ($V_2/V_1 = 512$) at constant $P/V$ quadruples macromixing blend time ($\theta_{m,2}/\theta_{m,1} = 8^{2/3} = 4.0$) and doubles tip speed ($8^{1/3} = 2.0$) while increasing total shaft power by $S^3 = 512\times$!
3. **Constant impeller tip speed ($u_{\text{tip},2} = u_{\text{tip},1} \implies N_2/N_1 = S^{-1}$):** Power per volume drops inversely with scale, $(P/V)_2/(P/V)_1 = S^{-3} S^2 = S^{-1}$, while blend time lengthens linearly ($\theta_{m,2}/\theta_{m,1} = S$), risking poor solids suspension, slower gas-liquid mass transfer ($k_L a$) and feed-plume concentration gradients.
4. **Constant blend time ($\theta_{m,2} = \theta_{m,1} \implies N_2 = N_1$):** Collapses back to Case 1, demanding $P/V \propto S^2$ and $P \propto S^5$—physically infeasible across large commercial ratios.

### 2.2 Thermal area-to-volume penalty and Damköhler reaction-mixing competition

Under geometric similarity, wetted jacket area scales as $A \propto L^2$ while reacting volume scales as $V \propto L^3$, imposing the universal thermal scale-up penalty:

$$a_v = \frac{A}{V} \propto \frac{1}{L} \implies \frac{a_{v,2}}{a_{v,1}} = \left(\frac{L_2}{L_1}\right)^{-1} = \frac{1}{S}.$$

A fourfold linear scale increase ($S = 4$) reduces specific heat-removal area to $a_{v,2}/a_{v,1} = 1/4 = 0.25$ at fixed volumetric heat generation. Because jacket heat removal $\dot{Q}_{\text{rem}} = U A \Delta T$ falls relative to volumetric generation $\dot{Q}_{\text{gen}} \propto V$, large vessels require internal coils, external pumped heat-exchanger loops, staged semi-batch dosing or continuous intensified channels (Module 11). Neither $a_v$ nor $P/V$ arithmetic supplies an exchanger or agitator duty rating.

To diagnose whether reaction kinetics outpace residence time or fluid mixing, form the first-order **Damköhler number**:

$$\mathrm{Da}_I = k\,\tau, \qquad \mathrm{Da}_M = \frac{\tau_{\text{mix}}}{\tau_{\text{rxn}}}.$$

In the synthetic baseline with apparent rate constant $k = 0.3\text{ time}^{-1}$ and characteristic residence time $\tau = 8\text{ time units}$, $\mathrm{Da}_I = (0.3)(8) = 2.4$. While $\mathrm{Da}_I$ compares intrinsic reaction speed against bulk residence time, **selectivity loss on scale-up** is governed by $\mathrm{Da}_M$ comparing local mixing time (macromixing $\theta_m \propto S^{2/3}$ at constant $P/V$, or Kolmogorov micromixing engulfment time $\tau_E \approx 17.2(\nu/\varepsilon_{\text{loc}})^{1/2}$) against fast competitive or consecutive side-reaction timescales $\tau_{\text{rxn}}$. Whenever $\theta_m$ stretches past $\tau_{\text{rxn}}$ at plant scale, reagent plumes encounter high local excess concentrations and hot spots, shifting yield from desired $\mathrm{B}$ toward byproduct $\mathrm{S}$ even with unchanged intrinsic kinetics.

## 3. Quantitative scale-up non-similarity matrix ($S = D_2 / D_1$)

All table entries express the ratio (Large Scale / Small Scale) for geometrically similar fully turbulent stirred vessels with constant fluid properties ($\rho, \mu, \nu$):

| Scale-Up Criterion Held Constant | Speed $N_2/N_1$ | Tip Speed $u_{\text{tip},2}/u_{\text{tip},1}$ | Power/Vol $(P/V)_2/(P/V)_1$ | Total Power $P_2/P_1$ | Blend Time $\theta_{m,2}/\theta_{m,1}$ | Reynolds $\mathrm{Re}_2/\mathrm{Re}_1$ | Area/Vol $a_{v,2}/a_{v,1}$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Constant $P/V$ (average dissipation) | $S^{-2/3}$ | $S^{+1/3}$ | $1$ | $S^{3}$ | $S^{+2/3}$ | $S^{+4/3}$ | $S^{-1}$ |
| Constant tip speed ($N D$) | $S^{-1}$ | $1$ | $S^{-1}$ | $S^{2}$ | $S$ | $S$ | $S^{-1}$ |
| Constant rotational speed ($N$) / blend time | $1$ | $S$ | $S^{2}$ | $S^{5}$ | $1$ | $S^{2}$ | $S^{-1}$ |
| Constant Reynolds number ($\mathrm{Re}_i$) | $S^{-2}$ | $S^{-1}$ | $S^{-4}$ | $S^{-1}$ | $S^{2}$ | $1$ | $S^{-1}$ |
| Constant Froude number ($N^2 D / g$) | $S^{-1/2}$ | $S^{+1/2}$ | $S^{+1/2}$ | $S^{7/2}$ | $S^{+1/2}$ | $S^{+3/2}$ | $S^{-1}$ |

## 4. Separation, fouling, scale-down models, DOE and pilot transfer

Multiphase separations couple equilibrium, interfacial area, maldistribution, entrainment and hydraulic pressure drop; scaling column or membrane throughput cannot rely on a single area multiplier. Fouling progressively degrades heat-transfer area, narrows flow channels and alters surface roughness over run length; short bench campaigns cannot validate plant cleaning cycles without matched foulant histories and surface conditioning. Pumping transfers likewise shift net positive suction head margins, cavitation risk and solids settling as line lengths and elevations scale. No pump curve, cleaning recipe or pilot run sheet is supplied here.

A **scale-down model** deliberately biases bench geometry or operating protocol to reproduce a predicted plant-scale bottleneck—for instance, installing a slow recycle loop or deliberately lowering impeller speed to replicate plant blend time $\theta_{m,2}$ or thermal lag—so reviewers test a specific mechanistic hypothesis rather than pretending a bench vessel "is" the plant. Design of experiments (DOE) must define the true **experimental unit**, randomize run order, block batch-to-batch feed lots and evaluate factor interactions and curvature before fitting linear sensitivities. Repeated inline probes or grab samples inside a single batch refine run description but **never** create independent runs: reused scenarios and repeated instrument records are correlated and descriptive, not independent replicates.

Measurement-uncertainty budgets separate bias, repeatability, reproducibility, calibration drift, sampling representativeness and model-inference error, accounting for covariance when channels share calibration standards. A pilot campaign is a hypothesis-driven evidence program prioritizing unresolved mechanisms with pre-declared stop-interpretation rules, not a ceremonial scale step. Technology transfer hands over controlled design bases, versioned models, equipment/compatibility records, analytical methods, deviations, open risks and receiving-site continued-verification responsibilities.

## 5. Application links, engineering failure modes and model limits

The owner's `open-perfusion-rig` and `perfusion-calibration-lab` repositories are link-only personal hobby and learning references contrasting modeled actuation against measured delivery and independent-run uncertainty; `habitat-resource-sandbox` is link-only for resource-ledger boundaries. No code, dataset or calibration claim is imported. Four critical failure modes recur in scale-up reviews: (1) matching one dimensionless group (such as $P/V$) while assuming blend time, shear and thermal history remain invariant; (2) treating algebraic $P/V$ or $a_v$ ratios as agitator or exchanger ratings; (3) pooling repeated sensor readings into inflated sample sizes; and (4) mistaking a single successful pilot demonstration for validated technology transfer. Arithmetic similarity is never physical equivalence; missing scale or measurement evidence holds G2/G6 on **HOLD**.

## Scope and sources

MIT 10.490 Fall 2006 and 10.491 Spring 2006 are link-only comparators for model-based design and team evidence. Existing transport and statistics records support prerequisite scope. FDA 2011 is link-only for lifecycle evidence context, not validation authority. The readings, ratios and synthetic campaign examples are original and unreviewed; real scale-up requires qualified process, reaction, transport, equipment, measurement, safety and quality reviewers with current data and standards.
