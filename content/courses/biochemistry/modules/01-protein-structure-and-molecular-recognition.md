# Protein structure and molecular recognition

Proteins are chains whose sequence constrains a changing three-dimensional ensemble. Their shape and dynamics arise from interactions among the backbone, side chains, solvent, and sometimes other protein subunits or ligands. A binding calculation is easiest to interpret when structure, equilibrium, and kinetics are kept distinct.

## Structural levels and stabilizing interactions

The **primary structure** is the amino-acid sequence. Local backbone geometry produces recurring **secondary structures**, including alpha helices and beta sheets, whose hydrogen bonds form between backbone groups. The **tertiary structure** describes the overall arrangement of one chain; **quaternary structure** describes an assembly of multiple chains. These levels are useful descriptions, not separate forces that act independently.

Folding reflects the free-energy balance between protein-protein, protein-solvent, and solvent-solvent interactions:

$$
\begin{aligned}
\Delta G_{\mathrm{fold}} &= \Delta H_{\mathrm{fold}} - T\,\Delta S_{\mathrm{fold}} \\
&= \bigl(\Delta H_{\mathrm{noncov}} + \Delta H_{\mathrm{solv}}\bigr) - T\bigl(\Delta S_{\mathrm{chain}} + \Delta S_{\mathrm{solv}}\bigr).
\end{aligned}
$$

Hydrophobic side chains are often more favorable in a buried environment than exposed to water because releasing ordered hydration-shell water raises $\Delta S_{\mathrm{solv}}$; hydrogen bonds, electrostatic interactions, van der Waals packing, and covalent disulfide bonds can also contribute. No single interaction explains every fold. A buried polar group, an unsatisfied charge, or a packing defect can offset favorable contacts, leaving the net stability $\Delta G_{\mathrm{fold}}$ as a small difference between large opposing enthalpic and entropic terms.

The native state is not necessarily one rigid shape. Proteins occupy an ensemble of conformations whose Boltzmann populations $p_i$ depend on conditions such as temperature $T$, $\mathrm{pH}$, ionic strength, solvent, and binding partners:

$$
p_i = \frac{\exp\!\bigl(-G_i / (RT)\bigr)}{\sum_j \exp\!\bigl(-G_j / (RT)\bigr)}, \qquad \frac{p_i}{p_j} = \exp\!\left(-\frac{G_i - G_j}{RT}\right).
$$

A mutation can alter folding stability, flexibility, or the fraction of protein in an active conformation without changing a ligand-contact atom directly. A structure is therefore a model of states and interactions under specified conditions, not a complete description of all dynamics.

## Binding as an equilibrium

For a simple reversible $1:1$ interaction, $\mathrm{P} + \mathrm{L} \rightleftharpoons \mathrm{PL}$, the dissociation constant $K_d$, its kinetic ratio, and the standard binding free energy $\Delta G_{\mathrm{bind}}^\circ$ (relative to standard concentration $c^\circ = 1\;\mathrm{M}$) are

$$
\begin{aligned}
K_d &= \frac{[\mathrm{P}][\mathrm{L}]}{[\mathrm{PL}]} = \frac{k_{\mathrm{off}}}{k_{\mathrm{on}}}, \\
\Delta G_{\mathrm{bind}}^\circ &= R T \ln\!\left(\frac{K_d}{c^\circ}\right).
\end{aligned}
$$

Applying protein mass conservation $[\mathrm{P}]_T = [\mathrm{P}] + [\mathrm{PL}]$ with $[\mathrm{P}] = K_d[\mathrm{PL}]/[\mathrm{L}]$, if the free ligand concentration $[\mathrm{L}]$ is known and ligand depletion is negligible, fractional occupancy $\theta$ follows a rectangular hyperbola:

$$
\begin{aligned}
\theta &= \frac{[\mathrm{PL}]}{[\mathrm{P}] + [\mathrm{PL}]} = \frac{[\mathrm{PL}]}{(K_d/[\mathrm{L}])[\mathrm{PL}] + [\mathrm{PL}]} = \frac{[\mathrm{L}]}{K_d + [\mathrm{L}]}, \\
\theta &= \begin{cases}
[\mathrm{L}]/K_d, & [\mathrm{L}] \ll K_d, \\
\tfrac{1}{2}, & [\mathrm{L}] = K_d, \\
1 - K_d/[\mathrm{L}], & [\mathrm{L}] \gg K_d.
\end{cases}
\end{aligned}
$$

At $[\mathrm{L}] = K_d$, occupancy is one half. At concentrations well below $K_d$, occupancy is low and nearly linear in $[\mathrm{L}]$; well above $K_d$, it approaches one. **Worked example:** with $K_d = 4\;\mu\mathrm{M}$ and free $[\mathrm{L}] = 12\;\mu\mathrm{M}$,

$$
\theta = \frac{[\mathrm{L}]}{K_d + [\mathrm{L}]} = \frac{12\;\mu\mathrm{M}}{4\;\mu\mathrm{M} + 12\;\mu\mathrm{M}} = \frac{12}{16} = 0.75 \quad (75\%).
$$

This result assumes equilibrium, one class of independent sites, and that free ligand is close to the stated concentration; if binding depletes ligand, a mass-balance calculation is needed.

A smaller $K_d$ means tighter equilibrium binding in this model. It does not say how quickly the complex forms or dissociates. For the elementary two-state mechanism, $K_d = k_{\mathrm{off}}/k_{\mathrm{on}}$: a small value can arise from a faster association rate $k_{\mathrm{on}}$, a slower dissociation rate $k_{\mathrm{off}}$, or both. Two interactions with the same $K_d$ can have different time courses.

## Affinity, specificity, and cooperativity

**Affinity** describes the equilibrium strength of binding for a particular pair (summarized by $K_d$ or $\Delta G_{\mathrm{bind}}^\circ$). **Specificity** describes discrimination among possible ligands; comparing a target ligand $\mathrm{L}_1$ against a competing ligand $\mathrm{L}_2$ at equal free concentrations uses the selectivity ratio and differential binding free energy:

$$
\begin{aligned}
\frac{[\mathrm{PL}_1]}{[\mathrm{PL}_2]} &= \frac{K_{d,2}}{K_{d,1}} \cdot \frac{[\mathrm{L}_1]}{[\mathrm{L}_2]}, \\
\Delta\Delta G_{\mathrm{spec}}^\circ &= \Delta G_{\mathrm{bind},1}^\circ - \Delta G_{\mathrm{bind},2}^\circ = R T \ln\!\left(\frac{K_{d,1}}{K_{d,2}}\right).
\end{aligned}
$$

Specificity therefore requires comparing binding to more than one ligand and depends on the tested alternatives and conditions. **Cooperativity** describes how occupancy at one site changes binding at another. These are separate properties: a protein can bind one ligand tightly but distinguish poorly among similar ligands, or bind cooperatively without having the tightest midpoint.

For a cooperative response, an empirical Hill form and its log-odds (Hill plot) linearization are

$$
\begin{aligned}
\theta &= \frac{[\mathrm{L}]^{n_H}}{K_{0.5}^{n_H} + [\mathrm{L}]^{n_H}}, \\
\ln\!\left(\frac{\theta}{1 - \theta}\right) &= n_H \ln[\mathrm{L}] - n_H \ln K_{0.5}.
\end{aligned}
$$

Here $K_{0.5}$ is the concentration giving half response in this model, and $n_H$ describes response steepness (the slope of the Hill plot at $\theta = 0.5$). A Hill coefficient above one is evidence of a steeper cooperative response over a concentration range; it is not a literal count of binding sites or proof of a particular molecular mechanism.

For the practice comparison, Protein X has $K_d = 1\;\mu\mathrm{M}$ and $n_H = 1$, while Protein Y has apparent $K_{0.5} = 10\;\mu\mathrm{M}$ and $n_H = 3$. Evaluating both models at $[\mathrm{L}] = 5\;\mu\mathrm{M}$ gives

$$
\begin{aligned}
\theta_{\mathrm{X}} &= \frac{5}{1 + 5} = \frac{5}{6} \approx 0.833, \\
\theta_{\mathrm{Y}} &= \frac{5^3}{10^3 + 5^3} = \frac{125}{1125} = \frac{1}{9} \approx 0.111.
\end{aligned}
$$

This example illustrates why a larger Hill coefficient alone does not mean higher affinity: compare the midpoint ($K_{0.5}$) and the response shape ($n_H$) separately.

## Conformational selection and induced fit

In conformational selection, a ligand binds a conformation $\mathrm{P}_c$ that the unbound protein already visits in equilibrium with an open state $\mathrm{P}_o$ ($K_{\mathrm{conf}} = [\mathrm{P}_c]/[\mathrm{P}_o]$), shifting the ensemble toward that state. In induced fit, initial binding to $\mathrm{P}_o$ is followed by a structural adjustment to $\mathrm{P}_c\mathrm{L}$ that improves complementarity. In a pure conformational-selection limit where only $\mathrm{P}_c$ binds $\mathrm{L}$ with intrinsic dissociation constant $K_{d,c}$, the observed apparent dissociation constant depends on the pre-existing equilibrium:

$$
\begin{aligned}
\theta_{\mathrm{obs}} &= \frac{[\mathrm{P}_c\mathrm{L}]}{[\mathrm{P}_o] + [\mathrm{P}_c] + [\mathrm{P}_c\mathrm{L}]} = \frac{[\mathrm{L}]}{K_{d,\mathrm{app}} + [\mathrm{L}]}, \\
K_{d,\mathrm{app}} &= K_{d,c}\left(1 + \frac{1}{K_{\mathrm{conf}}}\right).
\end{aligned}
$$

Because both conformational selection and induced fit reduce to a hyperbolic equilibrium isotherm with an effective $K_{d,\mathrm{app}}$, both descriptions can contribute to real binding pathways, and an equilibrium occupancy measurement alone generally cannot decide which sequence of events dominates. Structural changes can also alter activity after binding, so affinity does not by itself determine catalytic rate or function.

## What a structure can and cannot say

A structure is an experimentally constrained model of a sample prepared under stated conditions. A ligand-free and a ligand-bound structure can reveal different endpoint conformations, but the pair alone does not show whether the ligand selected a pre-existing state, caused a later adjustment, or participated in both parts of the pathway. Crystal packing, temperature, $\mathrm{pH}$, ligand occupancy, resolution and model refinement can affect what is visible. Solution methods such as NMR can detect conformations and exchange processes that a single crystal model does not show, although each method observes a limited range of time scales and populations.

The glucose/galactose-binding protein of *E. coli* is a useful case. Its apo and ligand-bound structures show different domain arrangements. Unione and colleagues combined paramagnetic NMR with molecular-dynamics simulations and reported open-like and closed-like apo populations of about 68% and 32%, respectively; their simulations estimated exchange near $25\;\mathrm{ns}$. In that specific system, the ligand shifted the ensemble toward the closed state, consistent with a substantial conformational-selection contribution. These values describe one protein under one study's conditions; they are not universal fractions or rates for ligand binding.

This reading introduces affinity, specificity and cooperativity to interpret molecular recognition. The week-4 [binding-equilibria lesson](07-binding-equilibria-and-cooperativity.md) is the main quantitative treatment of ligand depletion, Hill-response comparisons and binding measurements.

**Synthetic ensemble check.** Suppose an apo sample has $30\%$ closed molecules ($p_{\mathrm{apo}} = 0.30$) and a matched ligand condition has $90\%$ closed molecules ($p_{\mathrm{lig}} = 0.90$). The closed-to-open odds ratio and corresponding apparent ensemble free-energy shift are

$$
\begin{aligned}
\mathrm{Odds}_{\mathrm{apo}} &= \frac{0.30}{1 - 0.30} = \frac{3}{7} \approx 0.429, \qquad \mathrm{Odds}_{\mathrm{lig}} = \frac{0.90}{1 - 0.90} = 9, \\
\frac{\mathrm{Odds}_{\mathrm{lig}}}{\mathrm{Odds}_{\mathrm{apo}}} &= \frac{0.90/0.10}{0.30/0.70} = \frac{9}{3/7} = 21, \\
\Delta\Delta G_{\mathrm{ens}} &= -R T \ln(21) \approx -3.04\,R T.
\end{aligned}
$$

Thus the closed-to-open odds change from $0.30/0.70$ to $0.90/0.10$, a factor of $21$. This calculation describes an ensemble shift. It does not give a $K_d$ because the free ligand concentration, binding stoichiometry and full state-binding model have not been supplied.

To test a binding claim, match the method to the question. A concentration-dependent equilibrium titration estimates affinity and stoichiometry under its model; it does not provide association and dissociation rates. A time-resolved or relaxation measurement can help resolve exchange and binding steps. A mutation can test whether a residue or hinge contributes to the observed behavior, but the comparison needs controls showing that the variant still folds and remains in the relevant assembly. Koshland's induced-fit proposal and later ensemble measurements motivate useful models; no one structure or equilibrium readout settles the mechanism by itself.

## Common mistakes

- Treating a protein as a single rigid structure independent of its environment.
- Calling every favorable contact a hydrogen bond or assuming one force alone determines folding.
- Using total ligand concentration in the simple occupancy equation when ligand depletion is substantial.
- Interpreting low $K_d$ as fast association or high catalytic efficiency.
- Equating specificity with affinity, or cooperativity with a number of sites.
- Claiming that an equilibrium binding curve alone distinguishes conformational selection from induced fit.
- Reading a crystal-model occupancy or a pair of structures as a direct solution-state population, rate, or dissociation constant.

## Check your model

Before using an occupancy equation, identify the binding stoichiometry, equilibrium assumption, free-ligand concentration, and whether sites are independent. Then report $K_d$ or $K_{0.5}$ with units and distinguish the midpoint from response steepness. The public practice item gives $0.75$ occupancy for $12\;\mu\mathrm{M}$ free ligand and $K_d = 4\;\mu\mathrm{M}$. The second item separates affinity, specificity, and cooperativity; its answer key is unchanged. These are formative biochemical models, not measurements of a real molecule.

## Selected primary research connections

- Koshland, D. E. (1958). [Application of a Theory of Enzyme Specificity to Protein Synthesis](https://doi.org/10.1073/pnas.44.2.98). *Proceedings of the National Academy of Sciences*, 44, 98–104.
- Unione, L. et al. (2016). [Unraveling the Conformational Landscape of Ligand Binding to Glucose/Galactose-Binding Protein by Paramagnetic NMR and MD Simulations](https://doi.org/10.1021/acschembio.6b00148). *ACS Chemical Biology*, 11, 2149–2157.

These are link-only references; no article text, figure, table, or data are reproduced here.
