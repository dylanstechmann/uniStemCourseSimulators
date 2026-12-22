**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Multicomponent separation sequencing, azeotropic and extractive distillation

## Learning objectives

- Distinguish direct, indirect, heuristic and thermally coupled multicomponent distillation sequences using relative volatility, feed splits, vapor traffic and non-sharp separation boundaries.
- Derive and recompute Fenske minimum stages, Underwood minimum reflux bounds and Molokanov–Gilliland theoretical stage estimates under declared constant-relative-volatility assumptions.
- Evaluate ternary residue-curve distillation boundaries, pressure-swing and entrainer-assisted separation topologies, and fail-closed **HOLD** gates for missing VLE or entrainer-recovery evidence.

## 1. Combinatorial separation sequencing and vapor-load screening

When a synthetic feed stream carries $C \ge 3$ generic accounting components ordered by decreasing volatility ($\mathrm{A}$ lightest, $\mathrm{B}$ intermediate, $\mathrm{C}$ heaviest), sharp simple distillation trains require $C - 1$ columns. The number of distinct simple-column sequences grows super-exponentially via the Catalan recurrence:

$$N_{\text{seq}}(C) = \frac{\big[2(C - 1)\big]!}{C!\,(C - 1)!}.$$

For $C = 3$, two simple sequences exist ($N_{\text{seq}}(3) = 2$): the **direct sequence**, taking lightest $\mathrm{A}$ overhead first ($\mathrm{A}/\mathrm{BC}$ followed by $\mathrm{B}/\mathrm{C}$), and the **indirect sequence**, rejecting heaviest $\mathrm{C}$ in the first bottoms ($\mathrm{AB}/\mathrm{C}$ followed by $\mathrm{A}/\mathrm{B}$). By $C = 5$, $N_{\text{seq}}(5) = 14$, and by $C = 6$, $N_{\text{seq}}(6) = 42$—before even counting thermally coupled Petlyuk or dividing-wall columns (DWC) that reduce remixing entropy losses for intermediate-rich feeds.

Sequence screening uses total vapor traffic $\sum V_k$ as a first-order proxy for combined reboiler energy and column cross-sectional area. Under constant molar overflow with total condenser and saturated-liquid reflux, each column's vapor load is $V_k = (R_k + 1) D_k$, giving total train vapor load:

$$V_{\text{total}} = \sum_{k=1}^{C-1} (R_k + 1)\, D_k.$$

For a synthetic $100\text{ kmol/h}$ feed ($40\text{ A}$, $40\text{ B}$, $20\text{ C}$) processed via the direct sequence with $D_1 = 40\text{ kmol/h}$ at $R_1 = 1.5$ and $D_2 = 40\text{ kmol/h}$ at $R_2 = 2.0$, $V_{\text{total}} = (1.5 + 1)(40) + (2.0 + 1)(40) = 100 + 120 = 220\text{ kmol/h}$. Under an alternate split ($30\text{ A}$, $50\text{ B}$, $20\text{ C}$) with $R_1 = 2.0$ and $R_2 = 1.8$, $V_{\text{total}} = (3.0)(30) + (2.8)(50) = 230\text{ kmol/h}$. Classic screening heuristics advise removing thermally unstable or corrosive species first, separating abundant components early to shrink downstream towers, preferring equimolar splits when volatilities are comparable, and deferring the hardest low-$\alpha$ split last so non-key mass does not ride through a high-reflux tower. Yet heuristics can conflict when a high-concentration species also has a tight volatility split, so shortcut quantitative bounds are always required.

## 2. First-principles Fenske–Underwood–Gilliland (FUG) derivation

### 2.1 Fenske minimum stages at total reflux

Assume constant relative volatility $\alpha_{AB} = K_A / K_B = (y_A / x_A) / (y_B / x_B)$ between light key $\mathrm{A}$ and heavy key $\mathrm{B}$ across $N_{\min}$ theoretical equilibrium stages numbered top-to-bottom from condenser ($1$) to partial reboiler ($N_{\min}$). At total reflux ($L_n / V_{n+1} = 1$), the operating line coincides with the $45^\circ$ diagonal ($y_{n+1,i} = x_{n,i}$). Applying phase equilibrium recursively from the bottoms composition $(x_{W,A}, x_{W,B})$ upward stage by stage gives:

$$\frac{y_{W,A}}{y_{W,B}} = \alpha_{AB} \frac{x_{W,A}}{x_{W,B}}, \qquad \frac{x_{n-1,A}}{x_{n-1,B}} = \frac{y_{n,A}}{y_{n,B}} = \alpha_{AB} \frac{x_{n,A}}{x_{n,B}}.$$

Telescoping this geometric ratio across all $N_{\min}$ equilibrium stages to the distillate ($x_{D,A}, x_{D,B}$) yields:

$$\frac{x_{D,A}}{x_{D,B}} = \alpha_{AB}^{N_{\min}} \frac{x_{W,A}}{x_{W,B}} \implies N_{\min} = \frac{\ln\!\left[\left(\dfrac{x_{D,A}}{x_{D,B}}\right)\left(\dfrac{x_{W,B}}{x_{W,A}}\right)\right]}{\ln(\alpha_{AB})}.$$

For the synthetic symmetric split $x_{D,A} = 0.96$, $x_{D,B} = 0.04$, $x_{W,A} = 0.04$, $x_{W,B} = 0.96$ at constant $\alpha_{AB} = 2.4$, $(x_{D,A}/x_{D,B})(x_{W,B}/x_{W,A}) = 24 \times 24 = 576$, so $N_{\min} = \ln(576)/\ln(2.4) = 7.2602337$ equilibrium stages (including the partial reboiler if modeled as an equilibrium stage). Omitting the bottoms ratio undercounts $N_{\min}$ by exactly $50\%$. Because $\ln(\alpha_{AB}) \approx \alpha_{AB} - 1$ as $\alpha_{AB} \to 1$, required stages blow up hyperbolically as relative volatility approaches unity.

### 2.2 Underwood minimum reflux and Molokanov–Gilliland finite-reflux stages

At minimum reflux $R_{\min}$, infinite theoretical stages create constant-composition pinch zones in rectifying and stripping sections. Under constant molar overflow and constant $\alpha_i$ (relative to the heavy key $\alpha_{\text{HK}} = 1$), matching mass balances across both pinch zones yields the coupled **Underwood equations**. First, solve the feed equation for the root(s) $\theta$ bounded strictly between adjacent key volatilities ($\alpha_{\text{HK}} < \theta < \alpha_{\text{LK}}$):

$$\sum_{i=1}^{C} \frac{\alpha_i\, z_i}{\alpha_i - \theta} = 1 - q,$$

where $q$ is the feed liquid fraction ($q = 1$ for saturated liquid, $q = 0$ for saturated vapor). For a synthetic saturated-liquid binary feed ($q = 1$) with $z_A = 0.40$, $\alpha_A = 2.5$ and $z_B = 0.60$, $\alpha_B = 1.0$:

$$\frac{2.5(0.40)}{2.5 - \theta} + \frac{1.0(0.60)}{1.0 - \theta} = 0 \implies 1.0(1.0 - \theta) + 0.60(2.5 - \theta) = 0 \implies 2.5 - 1.6\theta = 0 \implies \theta = 1.5625.$$

Second, substitute the valid root $\theta$ into the distillate balance to bound minimum vapor flow $V_{\min} / D = R_{\min} + 1$:

$$R_{\min} + 1 = \sum_{i=1}^{C} \frac{\alpha_i\, x_{D,i}}{\alpha_i - \theta}.$$

Finally, operating columns balance capital cost (stages $N$) against utility cost (reflux ratio $R$, typically screened near $1.15 R_{\min} \le R \le 1.5 R_{\min}$). Defining normalized coordinates $X$ and $Y$, Molokanov's analytical fit to the **Gilliland correlation** maps operating reflux directly to theoretical equilibrium stages $N$:

$$X = \frac{R - R_{\min}}{R + 1}, \qquad Y = \frac{N - N_{\min}}{N + 1} = 1 - \exp\!\left[\left(\frac{1 + 54.4 X}{11 + 117.2 X}\right)\left(\frac{X - 1}{\sqrt{X}}\right)\right], \qquad N = \frac{N_{\min} + Y}{1 - Y}.$$

Evaluate this full shortcut closure for a synthetic column with $N_{\min} = 8.0$, $R_{\min} = 1.50$ and $R = 2.00$: $X = (2.00 - 1.50)/(2.00 + 1.00) = 1/6 \approx 0.166667$, yielding exponent argument $\left(\frac{10.0667}{30.5333}\right)\left(\frac{-0.833333}{0.408248}\right) = -0.672986$, $Y = 1 - e^{-0.672986} = 0.489817$, and $N = (8.0 + 0.489817)/(1 - 0.489817) = 16.6407$ equilibrium stages. Notice how dropping $+Y$ in the numerator ($N_{\min}/(1-Y) = 15.6806$) underestimates stages by nearly one full stage! Every FUG calculation assumes ideal constant molar overflow, constant $\alpha_i$, zero heat of mixing and absence of azeotropes—never actual tray efficiency or hydraulic capacity.

## 3. Nonideal VLE, residue-curve maps and entrainer topologies

Nonideal liquid-phase activity coefficients ($\gamma_i \neq 1$, modeled via Wilson, NRTL or UNIQUAC outside this synthetic exercise) distort vapor-liquid equilibrium $y_i P = \gamma_i(T, \mathbf{x})\, x_i P_i^{\text{sat}}(T)$ into composition-dependent volatility:

$$\alpha_{AB}(\mathbf{x}) = \frac{\gamma_A(\mathbf{x})\, P_A^{\text{sat}}(T)}{\gamma_B(\mathbf{x})\, P_B^{\text{sat}}(T)}.$$

Where $\alpha_{AB}(\mathbf{x}^*) = 1$, vapor and liquid compositions equalize ($y_i = x_i$), creating an **azeotrope** that halts simple distillation. For ternary $\mathrm{A}$, $\mathrm{B}$ and entrainer $\mathrm{E}$, simple-distillation trajectories obey the **residue-curve ODE** in warped time $\xi$:

$$\frac{d x_i}{d \xi} = x_i - y_i(\mathbf{x}), \qquad \sum_{i=1}^{3} x_i = 1.$$

Pure components and azeotropes act as unstable nodes (lowest boilers), stable nodes (highest boilers) or saddles whose separatrices partition composition space into **distillation regions** bounded by boundaries that simple columns generally cannot cross. Three strategies bypass binary azeotropes conceptually: (1) **pressure-swing distillation**, exploiting pressure-sensitive azeotropic shifts across dual-pressure columns; (2) **extractive distillation**, feeding heavy non-azeotropic entrainer $\mathrm{E}$ near the top of the primary tower to shift $\gamma_A / \gamma_B$ selectively so $\mathrm{A}$ exits overhead while $\mathrm{B} + \mathrm{E}$ feed a solvent-recovery column; and (3) **heterogeneous azeotropic distillation**, inducing liquid-liquid immiscibility so an overhead decanter splits phases across the boundary.

## 4. Quantitative comparison: separation-train and nonideal topologies

| Separation Architecture | Governing Shortcut / Constraint | Key Trade-Off Advantage | Dominant Failure / Scale-Up Mode | Required G1–G3 Evidence |
| --- | --- | --- | --- | --- |
| Direct sequence ($\mathrm{A}/\mathrm{BC} \to \mathrm{B}/\mathrm{C}$) | $V_{\text{tot}} = \sum (R_k + 1) D_k$ | Removes light or corrosive $\mathrm{A}$ early; lower downstream pressure | High vapor load if $\mathrm{B}/\mathrm{C}$ split dominates feed | Verified $\alpha_i$, FUG bounds, hydraulic check |
| Indirect sequence ($\mathrm{AB}/\mathrm{C} \to \mathrm{A}/\mathrm{B}$) | Removes heavy $\mathrm{C}$ first | Avoids reboiling heavy $\mathrm{C}$ twice; saves energy when $\mathrm{C}$ is abundant | Heavy bottoms thermal degradation; higher $T_{\text{reb}}$ | Reboiler stability & fouling boundary |
| Thermally coupled / DWC | Eliminates remixing of intermediate $\mathrm{B}$ | Up to $20\text{--}30\%$ reboiler duty reduction conceptually | Tight vapor-split control coupling; limited turndown | Dynamic operability & vapor-divider evidence |
| Pressure-swing train | Requires large $|\Delta x_{\text{az}} / \Delta P|$ | No foreign entrainer contamination or recovery tower | High recycle traffic if $\Delta x_{\text{az}}$ is small; elevated $T_{\text{reb}}$ | Verified multi-pressure VLE & reboiler limits |
| Extractive distillation | $\gamma_A/\gamma_B$ selectively shifted by heavy $\mathrm{E}$ | Avoids vaporizing entrainer overhead; flexible purity | Entrainer buildup, thermal breakdown, seal swelling, high recycle | Full ternary VLE, entrainer makeup & wetted seal data |
| Heterogeneous azeotropic | Liquid-liquid decanter crosses boundary | Sharp separation without high pressure swings | Multiple steady states; three-phase tray hydraulics; trace $\mathrm{E}$ slip | VLLE tie-line data & decanter coalescence evidence |

## 5. Engineering failure modes and fail-closed HOLD criteria

Four severe failure modes recur in multicomponent separation scale-up: (1) applying constant-$\alpha$ FUG formulas near an azeotrope or tangent pinch where $\alpha_{AB}(\mathbf{x}) \to 1$; (2) converting theoretical equilibrium stages $N$ directly into tower height without verified Murphree stage efficiency ($E_{MV}$), foaming factor, weeping floor or flooding margin; (3) omitting entrainer recycle purity, thermal decomposition products and solvent-recovery reboiler load from energy and materials reviews; and (4) failing to account for trace corrosive or polymerizing impurities that accumulate inside closed solvent-recycle loops. Any candidate separation train lacking experimentally grounded nonideal VLE/VLLE parameters, entrainer recovery accounting or all-wetted seal compatibility remains **unresolved** and stays on **HOLD** at G1–G3.

## Scope and sources

The official [MIT OCW 10.32 Separation Processes Readings](https://ocw.mit.edu/courses/10-32-separation-processes-spring-2005/pages/readings/) page serves as a link-only comparator for multicomponent staged separations and nonideal distillation concepts. No source prose, problem, figure, table, dataset or operating procedure is imported. All species $\mathrm{A}$, $\mathrm{B}$, $\mathrm{C}$ and $\mathrm{E}$ and all numerical flows, volatilities and stage counts are original synthetic teaching constructions; real separation design requires qualified process and mechanical review against current authoritative standards.
