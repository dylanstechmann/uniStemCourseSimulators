**Status:** Original, explicitly partial advanced university/industry survey material; unreviewed and formative-only. All species, equipment, records, values and organizations are synthetic and fictional. This is a paper design-review exercise, not an operating, fabrication, safety, validation or release instruction.

# Multicomponent separation sequencing, azeotropic and extractive distillation

## Learning objectives

- Distinguish direct, indirect and heuristic multicomponent distillation sequences using relative volatility, feed splits and non-sharp separation boundaries.
- Recompute Fenske minimum stages, Underwood minimum reflux bounds and Gilliland correlation approximations under declared constant-relative-volatility assumptions.
- Evaluate residue-curve distillation boundaries, entrainer selection criteria and missing VLE/entrainer-recovery evidence with HOLD for unresolved gaps.

## Separation sequencing for multicomponent mixtures

When a synthetic feed stream carries three or more generic accounting species (such as light component A, intermediate B and heavy component C ordered from most volatile to least volatile), choosing the order of simple sharp distillation columns defines the vapor traffic, reboiler temperature level and condenser cooling demand across the separation train. In a direct sequence, the lightest component A is taken overhead first, leaving B and C for a downstream column. In an indirect sequence, the heaviest component C leaves in the first bottoms stream, leaving A and B for the second tower. Neither sequence is universally superior; both depend on relative volatilities, feed composition, product purity specifications and heat-integration constraints.

Shortcut heuristics provide screening guidance rather than design authority. Removing corrosive, reactive or thermally sensitive components early reduces downstream equipment exposure. Separating the largest molar fraction early can lower total vapor flow through subsequent columns, while delaying the most difficult split (lowest relative volatility near unity) avoids carrying extra inert mass through a high-reflux tower. For a synthetic three-component comparison with total feed 100 kmol/h (40 A, 40 B, 20 C), a direct sequence taking $D_1 = 40$ kmol/h at declared reflux ratio $R_1 = 1.5$ and then $D_2 = 40$ kmol/h at $R_2 = 2.0$ carries an overhead vapor load $V_1 + V_2 = (R_1 + 1)D_1 + (R_2 + 1)D_2 = 2.5(40) + 3.0(40) = 220$ kmol/h. Under an alternate feed split (30 A, 50 B, 20 C) with $R_1 = 2.0$ and $R_2 = 1.8$, total vapor load shifts to $3.0(30) + 2.8(50) = 230$ kmol/h. These numbers compare declared shortcut vapor traffic only; they do not price columns, rate condensers or establish hydraulic feasibility.

## Fenske–Underwood–Gilliland shortcut bounds

Preliminary stage and reflux screening often relies on the Fenske–Underwood–Gilliland (FUG) framework for ideal or nearly constant-relative-volatility mixtures. The Fenske equation estimates minimum theoretical equilibrium stages at total reflux between a light key (A) and heavy key (B):

$N_{\min} = \frac{\ln\left[\left(\frac{x_{D,A}}{x_{D,B}}\right)\left(\frac{x_{W,B}}{x_{W,A}}\right)\right]}{\ln(\alpha_{AB})}$.

For a fictional split with $x_{D,A} = 0.96$, $x_{D,B} = 0.04$, $x_{W,A} = 0.04$, $x_{W,B} = 0.96$ and constant relative volatility $\alpha_{AB} = 2.4$, $N_{\min} = \ln(576)/\ln(2.4) = 7.2584781$ equilibrium stages (including the partial reboiler if modeled as a stage). Notice that both distillate and bottoms ratios appear inside the logarithm; using only one end undercounts the required stage count by half.

To bound minimum reflux ratio $R_{\min}$ without assuming binary McCabe–Thiele pinching, the Underwood equations introduce a root $\theta$ bounded between the key volatilities ($\alpha_B < \theta < \alpha_A$). For a saturated-liquid feed ($q = 1$) of generic A ($z_A = 0.40$, $\alpha_A = 2.5$) and B ($z_B = 0.60$, $\alpha_B = 1.0$), the feed equation $\frac{2.5(0.40)}{2.5 - \theta} + \frac{1.0(0.60)}{1.0 - \theta} = 0$ solves directly to $\theta = 1.5625$. With $\theta$ determined, the distillate equation $R_{\min} + 1 = \sum \frac{\alpha_i x_{D,i}}{\alpha_i - \theta}$ yields the minimum reflux ratio. The Gilliland correlation then maps $(R - R_{\min})/(R + 1)$ to $(N - N_{\min})/(N + 1)$ for an operating reflux choice $R > R_{\min}$.

Every FUG step assumes constant molar overflow, constant relative volatility across the tower, negligible heat effects of mixing and absence of azeotropes. Converging shortcut equations gives no information about stage Murphree efficiency, foaming, weeping, flooding or column internals.

## Azeotropic boundaries and extractive distillation

When nonideal liquid-phase interactions produce an azeotrope where vapor and liquid compositions equalize ($y_i = x_i$ at fixed pressure), simple distillation cannot cross the resulting distillation boundary. On a ternary residue-curve map involving generic species A, B and a third component or entrainer E, singular points (pure components and azeotropes) act as unstable nodes, saddles or stable nodes connected by separatrices. A single-feed simple column can only reach products lying within the same distillation region unless curvature permits boundary crossing under specific feed placement or process topology changes.

Two principal strategies bypass binary azeotropic pinches conceptually: pressure-swing distillation (when azeotropic composition shifts appreciably with operating pressure) and entrainer-assisted separation (extractive or homogeneous/heterogeneous azeotropic distillation). In extractive distillation, a high-boiling, non-azeotrope-forming entrainer E alters the relative volatility between A and B selectively in the liquid phase so A can leave overhead while B and E exit in the bottoms to a solvent-recovery tower. In heterogeneous azeotropic distillation, an entrainer introduces a liquid–liquid immiscibility gap that enables phase decanting across a distillation boundary.

## Evidence gates and common pitfalls

Because nonideal multicomponent and entrainer flowsheets depend heavily on phase-equilibrium models, missing or extrapolated activity-coefficient parameters cannot be treated as valid design inputs. Entrainer makeup rates, trace decomposition products, corrosion compatibility of entrainer-rich streams with seals and gaskets, and thermal decomposition limits in reboilers all require explicit evidence owners. Any candidate flowsheet lacking verified nonideal VLE data or entrainer-recovery accounting remains **unresolved** and stays on **HOLD** at G1/G2.

Common mistakes in separation sequencing include applying constant-$\alpha$ FUG formulas near an azeotrope, omitting entrainer recycle purity from energy accounting, assuming a shortcut stage count represents actual tray requirements without efficiency and hydraulic review, and overlooking corrosive or polymerizing trace impurities that concentrate in an intermediate or bottoms recycle loop.

## Scope and sources

The official [MIT OCW 10.32 Separation Processes Readings](https://ocw.mit.edu/courses/10-32-separation-processes-spring-2005/pages/readings/) page serves as a link-only comparator for multicomponent staged separations and nonideal distillation concepts. No source prose, problem, figure, table, dataset or operating procedure is imported. All species A, B, C and E and all numerical flows, volatilities and stage counts are original synthetic teaching constructions; real separation design requires qualified process and mechanical review against current authoritative standards.
