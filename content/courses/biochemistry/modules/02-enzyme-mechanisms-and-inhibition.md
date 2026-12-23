# Enzyme mechanisms and inhibition

Enzymes change reaction rates by providing a pathway with a lower activation barrier. They do not change the free-energy difference between reactants and products ($\Delta G^\circ$) or the equilibrium constant ($K_{\mathrm{eq}}$); they help the system approach equilibrium faster. To interpret an inhibitor or a kinetic parameter, separate the chemical mechanism from the rate model used to summarize data.

## Catalysis and the active site

An active site positions substrates and stabilizes features of the transition state. Catalytic strategies can include general acid-base transfer, transient covalent bonds, metal-ion assistance, and proximity or orientation effects. These strategies are not mutually exclusive. Binding energy contributes when it preferentially stabilizes the transition state relative to the ground state; binding a substrate tightly in a nonproductive pose does not guarantee fast chemistry.

Enzyme structure can fluctuate, and substrate binding may shift conformational populations. A measured rate may combine substrate association, conformational change, chemical conversion, product release, and product rebinding. A simple Michaelis–Menten curve is useful when those steps can be represented by an effective model, but the fitted parameters do not automatically identify every microscopic step.

## Reading a reaction-coordinate diagram

A reaction-coordinate diagram plots free energy against progress along a reaction. For one elementary step, the transition state is the high-energy configuration at the top of that step's barrier; it is not a stable species that accumulates. An intermediate is different: it occupies a local minimum between barriers and may have a measurable lifetime, even if it is short. A multistep enzyme reaction can therefore have several transition states and one or more intermediates. The highest point on a hand-drawn profile is not automatically the only rate-controlling event: measured kinetics can also depend on substrate binding, conformational changes, product release, and the conditions used.

In a simple Eyring transition-state model at fixed temperature $T$, the unimolecular rate constant $k$ scales exponentially with the activation free energy $\Delta G^{\ddagger}$ when the transmission coefficient $\kappa$ and prefactor $k_B T / h$ are held constant:

$$
\begin{aligned}
k &= \kappa\,\frac{k_B T}{h}\exp\!\left(-\frac{\Delta G^{\ddagger}}{R T}\right), \\
\frac{k_{\mathrm{cat}}}{k_{\mathrm{uncat}}} &= \exp\!\left(\frac{\Delta G_{\mathrm{uncat}}^{\ddagger} - \Delta G_{\mathrm{cat}}^{\ddagger}}{R T}\right) = \exp\!\left(\frac{\Delta\Delta G^{\ddagger}}{R T}\right), \\
\Delta\Delta G^{\ddagger}_{10\times} &= R T \ln(10) = (8.314\;\mathrm{J\cdot mol^{-1}\cdot K^{-1}})(298\;\mathrm{K})(2.3026) \approx 5.71\;\mathrm{kJ/mol}.
\end{aligned}
$$

Thus, at $298\;\mathrm{K}$, a hypothetical pathway whose activation free energy is lower by about $5.7\;\mathrm{kJ/mol}$ would be predicted to run about ten times faster than a comparison pathway under those matched assumptions. This is a scale illustration, not a measured enzyme effect: different activation entropies, transmission factors, mechanisms, or rate-limiting steps can change the comparison. Binding that stabilizes the ground-state enzyme-substrate complex as much as the transition state leaves $\Delta G^{\ddagger}$ unchanged and provides little rate advantage.

## A serine-protease example: chymotrypsin

Chymotrypsin illustrates how catalytic strategies can work together. In a simplified peptide-cleavage cycle, the active-site $\mathrm{Ser195}$ attacks a substrate carbonyl while $\mathrm{His57}$ acts as a general base; $\mathrm{Asp102}$ helps organize and tune the catalytic network. The carbonyl carbon passes through a tetrahedral, oxyanion-like high-energy configuration. Hydrogen bonds from the oxyanion hole stabilize that developing negative charge. Collapse of the first tetrahedral intermediate breaks the peptide bond and leaves a covalent acyl-enzyme intermediate ($\mathrm{EA}$) on $\mathrm{Ser195}$, while $\mathrm{His57}$ helps transfer a proton to the departing amino group ($\mathrm{P}_1$).

Water then enters the active site. $\mathrm{His57}$ can accept a proton as water attacks the acyl-enzyme carbonyl, producing a second tetrahedral intermediate. Its collapse releases the carboxyl-containing product ($\mathrm{P}_2$) and restores $\mathrm{Ser195}$. Kinetic partitioning across the acylation ($k_2$) and deacylation ($k_3$) branches yields the two-step catalytic rate law:

$$
\begin{aligned}
\mathrm{E} + \mathrm{S} &\xrightleftharpoons[k_{-1}]{k_1} \mathrm{ES} \xrightarrow[\text{acylation}]{k_2} \mathrm{EA} + \mathrm{P}_1 \xrightarrow[\text{deacylation},\;\mathrm{H_2O}]{k_3} \mathrm{E} + \mathrm{P}_2, \\
k_{\mathrm{cat}} &= \frac{k_2 k_3}{k_2 + k_3}, \qquad K_m = \left(\frac{k_{-1} + k_2}{k_1}\right)\frac{k_3}{k_2 + k_3}.
\end{aligned}
$$

The tetrahedral configurations are intermediates along this simplified pathway; the transition states occur as bonds form or break between them. That distinction matters in a mechanism sketch: drawing a tetrahedral intermediate as though it were the transition state hides the fact that the pathway has separate barriers for acylation and deacylation. Note also that $k_{\mathrm{cat}}$ is the harmonic combination of $k_2$ and $k_3$, so whichever step is slower dominates turnover—and for esters vs. amides the bottleneck can shift between acylation and deacylation.

This cycle is a teaching model, not a claim that one residue or one step always controls the observed rate. Experiments with a chemically modified chymotrypsin support an important acid-base contribution to deacylation, while also showing that the result depends on $\mathrm{pH}$ and the modified enzyme. Structural and kinetic evidence for the catalytic network should therefore be interpreted with the particular substrate and assay in view. See the linked primary studies below for the catalytic-site proposal and a focused deacylation test.

**Rate-barrier check.** If two hypothetical pathways have the same prefactor at $298\;\mathrm{K}$ and one has an activation free energy $5.71\;\mathrm{kJ/mol}$ lower, their predicted rate-constant ratio is

$$
\frac{k_2}{k_1} = \exp\!\left(\frac{5710\;\mathrm{J/mol}}{8.314\;\mathrm{J\cdot mol^{-1}\cdot K^{-1}} \times 298\;\mathrm{K}}\right) = \exp(2.305) \approx 10.
$$

If the data instead show a much smaller rate change, the pathways may not share the assumed prefactor or kinetic bottleneck. Do not infer a barrier difference from a rate ratio without stating the model assumptions.

## The initial-rate Michaelis–Menten model

For a one-substrate scheme $\mathrm{E} + \mathrm{S} \xrightleftharpoons[k_{-1}]{k_1} \mathrm{ES} \xrightarrow{k_{\mathrm{cat}}} \mathrm{E} + \mathrm{P}$, imposing the Briggs–Haldane quasi-steady-state condition $d[\mathrm{ES}]/dt = 0$ together with enzyme conservation $[\mathrm{E}]_T = [\mathrm{E}] + [\mathrm{ES}]$ gives

$$
\begin{aligned}
\frac{d[\mathrm{ES}]}{dt} &= k_1[\mathrm{E}][\mathrm{S}] - (k_{-1} + k_{\mathrm{cat}})[\mathrm{ES}] = 0 \implies [\mathrm{ES}] = \frac{[\mathrm{E}]_T[\mathrm{S}]}{K_m + [\mathrm{S}]}, \\
K_m &= \frac{k_{-1} + k_{\mathrm{cat}}}{k_1}, \qquad V_{\max} = k_{\mathrm{cat}}[\mathrm{E}]_T, \\
v_0 &= k_{\mathrm{cat}}[\mathrm{ES}] = \frac{V_{\max}[\mathrm{S}]}{K_m + [\mathrm{S}]}.
\end{aligned}
$$

The model assumes an initial-rate window with little product accumulation or reverse reaction, substrate in excess of enzyme ($[\mathrm{S}]_0 \gg [\mathrm{E}]_T$), and approximately steady $[\mathrm{ES}]$ concentration during measurement. It also assumes a suitable single-substrate saturation description. If these conditions fail, a fitted curve may still summarize observations, but its parameters need more cautious interpretation.

At $[\mathrm{S}] = K_m$, the model predicts $v_0 = V_{\max}/2$. At low substrate, $[\mathrm{S}] \ll K_m$, the rate is approximately $(k_{\mathrm{cat}}/K_m)[\mathrm{E}]_T[\mathrm{S}]$; the ratio $k_{\mathrm{cat}}/K_m$ therefore measures catalytic efficiency in the low-substrate regime and has units of $\text{concentration}^{-1}\,\text{time}^{-1}$. At high substrate, $[\mathrm{S}] \gg K_m$, the rate approaches $V_{\max}$ as the enzyme becomes saturated.

$K_m$ is the substrate concentration at half $V_{\max}$ in this model. It is not generally the substrate dissociation constant: $K_m = (k_{-1} + k_{\mathrm{cat}})/k_1$ approaches the binding dissociation constant $K_s = k_{-1}/k_1$ only in the rapid-equilibrium limit when chemistry is slow compared with substrate dissociation ($k_{\mathrm{cat}} \ll k_{-1}$). $V_{\max}$ also depends on total active enzyme $[\mathrm{E}]_T$, so changing enzyme concentration scales $V_{\max}$ proportionally without changing $K_m$.

**Worked example.** Without inhibitor, let $V_{\max} = 100\;\mu\mathrm{mol/min}$ and $K_m = 2\;\mathrm{mM}$. A simple competitive inhibitor with $\alpha = 4$ raises apparent $K_m$ to $K_{m,\mathrm{app}} = 4 \times 2 = 8\;\mathrm{mM}$ while leaving $V_{\max} = 100\;\mu\mathrm{mol/min}$ unchanged. Comparing rates at $[\mathrm{S}] = 2\;\mathrm{mM}$ and near saturation ($[\mathrm{S}] = 1000\;\mathrm{mM}$):

$$
\begin{aligned}
v_0([\mathrm{S}] = 2\;\mathrm{mM},\;\text{uninhibited}) &= \frac{100 \times 2}{2 + 2} = 50\;\mu\mathrm{mol/min}, \\
v_0([\mathrm{S}] = 2\;\mathrm{mM},\;\text{competitive }\alpha = 4) &= \frac{100 \times 2}{8 + 2} = 20\;\mu\mathrm{mol/min}, \\
v_0([\mathrm{S}] = 1000\;\mathrm{mM},\;\text{uninhibited}) &= \frac{100 \times 1000}{2 + 1000} \approx 99.8\;\mu\mathrm{mol/min}, \\
v_0([\mathrm{S}] = 1000\;\mathrm{mM},\;\text{competitive }\alpha = 4) &= \frac{100 \times 1000}{8 + 1000} \approx 99.2\;\mu\mathrm{mol/min}.
\end{aligned}
$$

At saturating substrate, both ideal curves approach the same $V_{\max}$.

## Inhibition as a change in model parameters

Reversible single-inhibitor schemes can be unified with two dimensionless inhibition factors—$\alpha = 1 + [\mathrm{I}]/K_i$ for inhibitor binding to free enzyme $\mathrm{E}$ and $\alpha' = 1 + [\mathrm{I}]/K_i'$ for inhibitor binding to the enzyme–substrate complex $\mathrm{ES}$:

$$
\begin{aligned}
v_0 &= \frac{V_{\max}[\mathrm{S}]}{\alpha K_m + \alpha'[\mathrm{S}]} = \frac{(V_{\max}/\alpha')[\mathrm{S}]}{(\alpha/\alpha')K_m + [\mathrm{S}]}, \\
V_{\max,\mathrm{app}} &= \frac{V_{\max}}{\alpha'}, \qquad K_{m,\mathrm{app}} = \frac{\alpha}{\alpha'}\,K_m, \qquad \left(\frac{V_{\max}}{K_m}\right)_{\mathrm{app}} = \frac{V_{\max}}{\alpha K_m}.
\end{aligned}
$$

- **Competitive** inhibition ($\alpha > 1$, $\alpha' = 1$): inhibitor binds free enzyme and competes with substrate. The apparent $K_m$ rises to $K_{m,\mathrm{app}} = \alpha K_m$ while $V_{\max}$ remains unchanged; enough substrate can overcome the effect in the ideal equilibrium model.
- **Pure noncompetitive** inhibition ($\alpha = \alpha' > 1$, i.e., $K_i = K_i'$): inhibitor binds free enzyme and enzyme-substrate complex equally. The apparent $V_{\max}$ falls to $V_{\max}/\alpha$ while $K_{m,\mathrm{app}} = K_m$ is unchanged.
- **Mixed** inhibition ($\alpha > 1$, $\alpha' > 1$, $\alpha \neq \alpha'$): inhibitor binds the two states unequally and shifts both $V_{\max,\mathrm{app}}$ and $K_{m,\mathrm{app}}$.
- **Uncompetitive** inhibition ($\alpha = 1$, $\alpha' > 1$): inhibitor binds only the enzyme-substrate complex in the idealized scheme and lowers both apparent $V_{\max}$ and apparent $K_m$ by the same factor $\alpha'$, leaving $V_{\max,\mathrm{app}}/K_{m,\mathrm{app}}$ unchanged.

These labels describe model behavior; many real inhibitors are mixed, tight-binding, time-dependent, irreversible, or allosteric, and a dataset may not distinguish them cleanly.

Mechanism should not be inferred from one point or a linearized plot alone. Inspect initial-rate data across a range of substrate and inhibitor concentrations, fit the rate equation directly when appropriate, and examine residuals and parameter uncertainty. Assay $\mathrm{pH}$, temperature, enzyme concentration, preincubation time, substrate depletion, and signal coupling can all alter the apparent result.

## From rate to catalytic efficiency

The catalytic efficiency ratio is $k_{\mathrm{cat}}/K_m$. Convert concentration units before dividing: with $k_{\mathrm{cat}} = 500\;\mathrm{s}^{-1}$ and $K_m = 25\;\mu\mathrm{M} = 25 \times 10^{-6}\;\mathrm{mol/L}$,

$$
\begin{aligned}
\frac{k_{\mathrm{cat}}}{K_m} &= \frac{500\;\mathrm{s}^{-1}}{25 \times 10^{-6}\;\mathrm{mol/L}} = 2.0 \times 10^7\;\mathrm{L\cdot mol^{-1}\cdot s^{-1}}, \\
\frac{v_{\mathrm{A}}}{v_{\mathrm{B}}} &= \frac{(k_{\mathrm{cat}}/K_m)_{\mathrm{A}}\,[\mathrm{A}]}{(k_{\mathrm{cat}}/K_m)_{\mathrm{B}}\,[\mathrm{B}]} \qquad (\text{competing substrates at one active site}).
\end{aligned}
$$

This is an apparent second-order rate constant for the stated model and low-substrate regime. It is not a direct binding-affinity measure, and its interpretation requires consistent conditions and a valid estimate of $k_{\mathrm{cat}}$ and $K_m$.

## Common mistakes

- Saying an enzyme changes the reaction's equilibrium constant rather than the rate of approach to equilibrium.
- Treating $K_m$ as $K_d$ without checking the kinetic assumptions.
- Assuming competitive inhibition lowers $V_{\max}$ in the ideal model, or that all real inhibitors are purely competitive or noncompetitive.
- Comparing rates at different substrate concentrations without accounting for saturation.
- Reporting $k_{\mathrm{cat}}/K_m$ without converting micromolar to molar units.
- Treating a fitted inhibition pattern as a complete molecular mechanism.

## Check your model

State whether a value is measured at initial rate, identify the assumptions behind the one-substrate model, and separate the fitted effect on $K_m$ from the fitted effect on $V_{\max}$. The public items preserve the competitive-inhibition pattern and the calculation $500/(25 \times 10^{-6}) = 2.0 \times 10^7\;\mathrm{L/(mol\cdot s)}$. These are formative calculations and do not characterize a real enzyme preparation.

## Selected primary research connections

- Blow, D. M., Birktoft, J. J. & Hartley, B. S. (1969). [Role of a Buried Acid Group in the Mechanism of Action of Chymotrypsin](https://doi.org/10.1038/221337a0). *Nature*, 221, 337–340.
- Fastrez, J. & Houyet, N. (1977). [Mechanism of Chymotrypsin: Acid/Base Catalysis and Transition-State Solvation by the Active Site](https://doi.org/10.1111/j.1432-1033.1977.tb11977.x). *European Journal of Biochemistry*, 81, 515–522.
- Eyring, H. (1935). [The Activated Complex in Chemical Reactions](https://doi.org/10.1063/1.1749604). *The Journal of Chemical Physics*, 3, 107–115.

These are link-only references; no article text, figure, table, or data are reproduced here.
