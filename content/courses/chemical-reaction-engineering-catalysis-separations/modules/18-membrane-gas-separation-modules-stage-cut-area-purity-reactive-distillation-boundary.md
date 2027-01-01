# Membrane Gas Separation Modules: Cross-Flow/Counter-Current Stage-Cut Arithmetic, Area–Purity Trade-Offs & Reactive-Distillation Coupling Boundaries

## Learning aims

Dense polymeric, carbon, and zeolite gas-separation membranes operate by selective permeation rather than vapor–liquid equilibrium. A binary feed at high pressure contacts one side of a thin selective layer; the faster-permeating species enriches in the low-pressure permeate while the slower species concentrates in the retentate. This module derives **stage-cut arithmetic** for a single membrane stage, compares **cross-flow** and **counter-current** module arrangements for binary gas separation, quantifies the **membrane area–permeate purity–recovery trade-off**, and establishes a disciplined screening boundary for when **reaction–separation coupling** such as reactive distillation or a membrane reactor is worth analyzing rather than using a conventional reactor followed by a separate separator. Every stream, permeance, and area value below is a synthetic teaching value, not a real-plant design or operating claim.

## Membrane transport and module flow patterns

For a binary mixture of fast species $A$ and slow species $B$ across a dense selective layer of thickness $\ell$, the solution–diffusion flux of species $i$ is

$$
J_i = \frac{P_i}{\ell}\left(p_{i,\mathrm{feed}} - p_{i,\mathrm{permeate}}\right) = K_i \left(p_{i,\mathrm{feed}} - p_{i,\mathrm{permeate}}\right),
$$

where $P_i$ is permeability, $K_i = P_i/\ell$ is the lumped permeance in $\mathrm{mol/(m^2\cdot s\cdot kPa)}$, and $p_{i,\mathrm{feed}}$ and $p_{i,\mathrm{permeate}}$ are local partial pressures. The ideal per-species selectivity is

$$
\alpha_{AB} = \frac{K_A}{K_B} = \frac{P_A}{P_B}.
$$

In real membranes $\alpha_{AB}$ falls as temperature, plasticization, aging, or pressure ratio changes, and the simple constant-permeance model omits concentration polarization, pressure drop along the module, and non-ideal gas behavior. The teaching analysis below keeps constant permeances and negligible permeate pressure so that mass and mole balances remain transparent.

Three flow arrangements are common. In **perfectly mixed** modules the feed-side composition is uniform and equal to the retentate outlet composition. In **cross-flow** modules the feed flows axially while permeate is withdrawn locally through the membrane and does not sweep along the feed channel; local feed composition therefore changes continuously from inlet $z$ to retentate $x_r$. In **counter-current** modules the permeate flows opposite to the feed, so the permeate leaving near the feed inlet contacts fresh high-purity feed and is richer in $A$, while the sweep near the retentate outlet contacts the leaner feed. Counter-current operation usually achieves higher permeate purity or recovery than cross-flow at the same membrane area and stage cut, but requires a more careful module seal and pressure-drop design that prevents permeate back-mixing.

## Derivation: stage-cut material balance, cross-flow integration, and area scaling

### 1. Stage-cut definitions and one-stage mass balance

Let the feed molar flow be $F_0$ with fast-species mole fraction $z$, the permeate flow be $P$ with average composition $y_p$, and the retentate flow be $R$ with composition $x_r$. The **stage cut** is the fraction of feed molar flow that permeates:

$$
\theta = \frac{P}{F_0}, \qquad P = \theta F_0, \qquad R = (1-\theta) F_0.
$$

The overall $A$ balance is $F_0 z = P y_p + R x_r$. Solving for the retentate composition and for the permeate composition gives the exact stage-cut arithmetic

$$
x_r = \frac{z - \theta y_p}{1-\theta}, \qquad y_p = \frac{z - (1-\theta)x_r}{\theta},
$$

and the fraction of feed $A$ recovered in the permeate is

$$
S_A = \frac{P y_p}{F_0 z} = \frac{\theta\, y_p}{z}.
$$

As $\theta$ increases at fixed feed composition and selectivity, the stage-cut balance pushes $x_r$ downward or $y_p$ downward depending on the module transport law; the transport law, not the overall balance alone, decides the purity–recovery path.

### 2. Cross-flow differential balance with local selectivity

For cross-flow operation with local feed composition $x$ and negligible permeate pressure, the local flux ratio is $J_A/J_B = \alpha_{AB}\, x/(1-x)$, so the local permeate composition is

$$
y(x) = \frac{\alpha_{AB} x}{1 + (\alpha_{AB}-1)x}.
$$

A differential mole balance over an increment of membrane area where feed flow $F$ loses $dP$ moles into the permeate reads $d(Fx) = y\,dF$ and $dF = -dP$. Substituting $d(Fx) = F\,dx + x\,dF$ gives

$$
F\,dx = \left(y(x) - x\right) dF \quad \Longrightarrow \quad \frac{dF}{F} = \frac{dx}{y(x)-x}.
$$

Integrating from the feed inlet $(F_0, z)$ to the retentate outlet $(F_0(1-\theta), x_r)$ yields the exact cross-flow stage-cut relation

$$
\ln(1-\theta) = \frac{1}{\alpha_{AB}-1}\, \ln\left[\frac{x_r/z}{\left((1-x_r)/(1-z)\right)^{\alpha_{AB}}}\right].
$$

The average permeate composition is then recovered from the overall balance $y_p = [z - (1-\theta)x_r]/\theta$. This equation has no simple closed-form solution for $x_r$ in general, but it is monotonic and solves rapidly by bisection or Newton iteration for synthetic teaching cases.

### 3. Membrane area from local total flux

The total molar flux through the membrane at local feed composition $x$ is

$$
J_{\mathrm{tot}}(x) = p_H\left[K_A x + K_B(1-x)\right] = p_H K_B\left[1 + (\alpha_{AB}-1)x\right],
$$

assuming permeate pressure is negligible compared with $p_H$. Because $dP = J_{\mathrm{tot}}(x)\,dA$, the area required for a specified stage cut is obtained by integrating along the module:

$$
A = \int_{x_r}^{z} \frac{F(x)}{\left(y(x)-x\right) p_H \left[K_A x + K_B(1-x)\right]}\,dx.
$$

For hand checks and synthetic screening, a **midpoint teaching estimate** evaluates the total flux at the arithmetic mean composition $x_{\mathrm{avg}} = (z+x_r)/2$ and uses $A \approx P/[p_H(K_A x_{\mathrm{avg}} + K_B(1-x_{\mathrm{avg}}))]$. The midpoint estimate is systematically close to the full quadrature result when composition changes moderately, and it makes the area–purity–recovery trade-off easy to inspect without hiding the fact that accurate module design requires either the full integral or a validated finite-stage model.

### 4. Counter-current arithmetic and arrangement comparison

A counter-current module cannot be reduced to the single cross-flow integral because the local feed and permeate compositions are coupled in opposite directions. For a synthetic teaching comparison, one may take a counter-current module result as a specified outlet datum and check it with the exact overall balance: if a counter-current stage at $\theta = 0.500$ delivers $y_p = 0.550$ from a feed with $z = 0.300$, then

$$
x_r = \frac{0.300 - 0.500 \times 0.550}{1 - 0.500} = \frac{0.300 - 0.275}{0.500} = 0.0500,
$$

and the permeate $A$ recovery is $S_A = 0.500 \times 0.550 / 0.300 = 91.67\%$. A cross-flow module with the same selectivity and stage cut typically gives a lower average permeate purity because the permeate formed near the retentate outlet is lean in $A$ and is not kept separate from the rich permeate formed near the feed inlet. Counter-current staging recovers that rich end at the permeate outlet, at the cost of extra module complexity and sensitivity to pressure drop.

### 5. Area–purity–recovery trade-off

At fixed feed composition and membrane selectivity, raising the stage cut gives more permeate moles and therefore usually higher $A$ recovery, but the incremental permeate is leaner in $A$, so average permeate purity drops. Raising the stage cut also requires more membrane area because more gas must cross the selective layer and the average driving force composition shifts. Conversely, lowering the stage cut produces a small amount of high-purity permeate at low recovery and modest area. Thus no single stage simultaneously maximizes purity, recovery, and area economy; the practical teaching exercise is to tabulate all three quantities across a stage-cut sweep and select a bounded operating point consistent with the downstream use of the permeate and retentate.

## Fully worked example

A synthetic cross-flow membrane module treats $F_0 = 100.0\ \mathrm{mol/s}$ of binary feed with fast-species fraction $z = 0.300$. The membrane has ideal selectivity $\alpha_{AB} = 4.00$ and permeances $K_B = 2.00 \times 10^{-4}\ \mathrm{mol/(m^2\cdot s\cdot kPa)}$ and $K_A = 8.00 \times 10^{-4}\ \mathrm{mol/(m^2\cdot s\cdot kPa)}$ at feed pressure $p_H = 500\ \mathrm{kPa}$ with negligible permeate pressure. Operate at stage cut $\theta = 0.500$.

1. **Stage-cut flows and cross-flow retentate composition:**
   $$
   P = \theta F_0 = 0.500 \times 100.0 = 50.0\ \mathrm{mol/s}, \qquad R = 50.0\ \mathrm{mol/s}.
   $$
   Solving the cross-flow relation with $\alpha_{AB} = 4.00$, $z = 0.300$, and $\theta = 0.500$ gives
   $$
   x_r = 0.1017.
   $$
   The overall balance then gives
   $$
   y_p = \frac{z - (1-\theta)x_r}{\theta} = \frac{0.300 - 0.500 \times 0.1017}{0.500} = 0.4983,
   $$
   $$
   S_A = \frac{\theta y_p}{z} = \frac{0.500 \times 0.4983}{0.300} = 0.8305 \quad (83.05\%).
   $$

2. **Midpoint membrane area estimate:** The mean feed-side composition is $x_{\mathrm{avg}} = (0.300 + 0.1017)/2 = 0.2009$. The mean total flux is
   $$
   J_{\mathrm{tot}} = 500 \times \left[0.0002 + 0.0006 \times 0.2009\right] = 500 \times 0.0003205 = 0.1603\ \mathrm{mol/(m^2\cdot s)},
   $$
   $$
   A \approx \frac{P}{J_{\mathrm{tot}}} = \frac{50.0}{0.1603} = 312.0\ \mathrm{m^2}.
   $$
   Full quadrature of the cross-flow integral over the same composition interval gives $313.1\ \mathrm{m^2}$, confirming that the midpoint estimate is close but slightly optimistic because the local flux is weighted toward the richer inlet region.

3. **Area–purity–recovery trade-off across stage cuts:** Repeating the cross-flow solution at three stage cuts gives the synthetic teaching table below.
   - $\theta = 0.400$: $x_r = 0.1445$, $y_p = 0.5332$, $S_A = 71.09\%$, quadrature area $240.0\ \mathrm{m^2}$.
   - $\theta = 0.500$: $x_r = 0.1017$, $y_p = 0.4983$, $S_A = 83.05\%$, quadrature area $313.1\ \mathrm{m^2}$.
   - $\theta = 0.600$: $x_r = 0.0619$, $y_p = 0.4587$, $S_A = 91.74\%$, quadrature area $393.6\ \mathrm{m^2}$.
   Moving from $\theta = 0.400$ to $\theta = 0.600$ raises $A$ recovery by $20.65$ percentage points and area by $153.5\ \mathrm{m^2}$, while permeate purity falls by $7.45$ percentage points. This is the central membrane trade-off: high recovery and high purity are not simultaneous at fixed selectivity without additional stages, recycle, or a more selective material.

4. **Counter-current comparison:** A synthetic counter-current module at the same size and stage cut can deliver $y_p = 0.550$ at $\theta = 0.500$. The exact balance gives $x_r = 0.0500$ and $S_A = 91.67\%$, improving both purity and recovery relative to the cross-flow stage at the same nominal stage cut, but the permeate-side pressure drop and module sealing complexity increase. Counter-current operation is therefore attractive when the downstream duty values permeate purity, while cross-flow remains simpler when moderate purity is acceptable and pressure drop must stay low.

## Reaction–separation coupling boundary: when is reactive distillation or a membrane reactor worth analyzing?

Membrane and adsorption modules are often proposed as part of a **reaction–separation coupling** flowsheet. The boundary analysis should start with the question of whether a conventional reactor followed by a separate separator already meets the duty at lower complexity. Coupling is worth analyzing quantitatively only when several screening conditions hold simultaneously:

1. **Equilibrium or product-inhibition limitation:** The reaction is reversible or strongly product-inhibited, so removing a product in situ shifts conversion or rate meaningfully. If the reaction is nearly irreversible and conversion is already high, removing product offers little thermodynamic benefit.
2. **Separation compatibility with reaction conditions:** Reactive distillation requires the reaction and vapor–liquid separation to share a workable temperature and pressure window, a nonvolatile or immobilized catalyst, and sufficient relative volatility between reactants and products; a membrane reactor requires a selective membrane that is stable and permeable at the reaction temperature and does not poison the catalyst or lose selectivity under process conditions. If the membrane must be cooled far below reaction temperature, a separate downstream membrane stage or distillation is usually simpler.
3. **Removal selectivity and capacity:** The membrane or distillation must remove the desired product at a flux or boilup capacity that keeps pace with reaction generation without excessive reactant loss. A membrane with high selectivity but tiny permeance requires large area, while a distillation column with a close-boiling or azeotropic product pair may need excessive reflux or entrainers.
4. **Net lifecycle benefit:** Coupling adds catalyst–membrane or catalyst–column interactions, startup complexity, and operating constraints. The synthetic instructional screen should compare coupled and uncoupled cases on conversion, product purity, energy or pressure work, and approximate equipment cost using consistent synthetic currency units before claiming an advantage.

For gas separations specifically, membrane modules are usually considered as downstream product-recovery or feed-enrichment stages rather than as reactive-distillation replacements, unless a membrane reactor with a hot stable selective layer can remove a product such as hydrogen-like surrogate $A$ from an equilibrium-limited benign reaction. Reactive distillation is more naturally considered for liquid-phase benign reactions with a clear volatility split. In all cases the coupling decision is a screening hypothesis to be tested with consistent balances, not an automatic conclusion from a single selectivity number.

## Regimes, assumptions, and non-operational scope boundaries

The cross-flow derivation assumes constant permeances, negligible permeate pressure, isothermal operation, ideal gas behavior, and a single selectively permeable layer with no support resistance or concentration polarization. Real membrane modules may exhibit pressure-dependent selectivity, plasticization by condensable components, aging, module pressure drop, and temperature limits; multi-component mixtures require multicomponent flux models rather than the binary equations above. Counter-current comparisons presented here use synthetic outlet data checked by overall balances, not a validated counter-current equipment rating. Likewise, the reaction–separation coupling discussion is a teaching screening framework and does not assert that any particular reaction, membrane material, or column configuration is commercially feasible or safe.

All species, streams, permeances, areas, and stage cuts in this personal hobby and learning open-source STEM module are strictly benign synthetic teaching values (`synthetic-original`, `unreviewed`, `formative-only`). The module contains no hazardous, energetic, toxic, or regulated chemical synthesis procedures and confers no industrial plant or pressure-vessel ASME operating approval, emergency relief-valve or rupture-disk sizing, Process Safety Management clearance, Professional Engineer design stamp, academic credit, or HR credentialing.
