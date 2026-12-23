# Photosynthetic electrons, carbon and ATP balance

## Extend the course beyond animal-cell oxidation

The central-carbon and mitochondrial lessons emphasize heterotrophic metabolism. Photosynthesis adds an energy-conversion and carbon-assimilation direction that cannot be inferred by reversing glycolysis. In oxygenic photosynthesis, light-driven electron transfer links water oxidation to reducing power, and proton-gradient coupling supports $\mathrm{ATP}$ synthesis. The Calvin–Benson cycle uses energy and reductant to assimilate inorganic carbon. Light reactions and carbon assimilation are coupled through metabolites and regulation; calling the cycle “dark” does not mean it normally proceeds independently of light-supported energy supply.

The two photosystems have different roles. Photosystem II ($\mathrm{PSII}$) supplies oxidizing power to extract electrons from water, releasing oxygen and protons into the lumen-side accounting. Electrons pass through carriers including plastoquinone ($\mathrm{PQ}$) and the cytochrome $b_6 f$ complex. Photosystem I ($\mathrm{PSI}$) uses another light-driven excitation before electrons reduce a terminal acceptor pathway leading to $\mathrm{NADPH}$. Looking at the standard biochemical reduction potentials across the full water-to-$\mathrm{NADPH}$ span explains why two serial photoexcitations are thermodynamically mandatory:

$$
\begin{aligned}
E^{\circ\prime}\!\left(\tfrac{1}{2}\mathrm{O}_2 / \mathrm{H_2O}\right) &\approx +0.815\;\mathrm{V}, \qquad E^{\circ\prime}\!\left(\mathrm{NADP}^+ / \mathrm{NADPH}\right) \approx -0.320\;\mathrm{V}, \\
\Delta E^{\circ\prime}_{\mathrm{overall}} &= (-0.320) - (+0.815) = -1.135\;\mathrm{V}, \\
\Delta G^{\circ\prime}_{\mathrm{4\,e^-}} &= -n F\,\Delta E^{\circ\prime} = -4(96.485)(-1.135) \approx +438\;\mathrm{kJ/mol\ O}_2 > 0.
\end{aligned}
$$

This two-excitation architecture overcomes an uphill energetic span that one ordinary downhill electron-transfer chain cannot supply. Antenna absorption, transfer losses and regulation mean a minimal photon ledger is not a measured quantum efficiency.

## Specify a linear electron ledger

For four electrons supplied by oxidizing two water molecules, one $\mathrm{O}_2$ is released and two $\mathrm{NADPH}$ are formed in the ideal terminal reduction ledger, requiring at least $4$ productive $\mathrm{PSII}$ excitations and $4$ productive $\mathrm{PSI}$ excitations ($8$ photons total). Taking $4$ lumen protons from water oxidation plus $8$ from the coupled $\mathrm{PQ}/b_6 f$ Q-cycle route gives $12$ lumen protons per $4$ linear electrons:

$$
\begin{aligned}
\text{Water oxidation (PSII):} &\quad 2\,\mathrm{H_2O} \xrightarrow{4\,h\nu} \mathrm{O}_2 + 4\,\mathrm{H}^+_{\mathrm{lumen}} + 4\,e^-, \\
\text{Terminal reduction (PSI):} &\quad 4\,e^- + 2\,\mathrm{NADP}^+ + 2\,\mathrm{H}^+_{\mathrm{stroma}} \xrightarrow{4\,h\nu} 2\,\mathrm{NADPH}, \\
\text{Stipulated lumen protons:} &\quad n_{\mathrm{H}^+,\mathrm{linear}} = 4_{\mathrm{H_2O}} + 8_{\mathrm{PQ}/b_6 f} = 12\;\mathrm{H}^+\text{ per } 4\,e^-\;(8\;\text{photons}), \\
\text{Stipulated ATP yield }(h = 14/3\;\mathrm{H}^+/\mathrm{ATP}): &\quad Y_{\mathrm{ATP,linear}} = \frac{12}{h} = \frac{12}{14/3} = \frac{18}{7}\;\mathrm{ATP}\text{ per } 2\,\mathrm{NADPH}.
\end{aligned}
$$

We omit alternative sinks, charge recombination, absorption losses and maintenance. Each omission belongs beside the output rather than hidden inside a universal yield claim, and $h = 14/3\;\mathrm{H}^+/\mathrm{ATP}$ is an explicit model parameter rather than a universal constant. Proton leaks and additional transport demands would lower the usable output.

## Carbon fixation and regeneration

Rubisco carboxylation combines a five-carbon acceptor, ribulose-$1,5$-bisphosphate ($\mathrm{RuBP}$), with one $\mathrm{CO}_2$, splitting into two three-carbon $3$-phosphoglycerate ($3\text{-PGA}$) molecules. Reduction uses $\mathrm{ATP}$ and $\mathrm{NADPH}$ to form triose phosphate ($\mathrm{G3P}$). Balancing three carboxylation turns preserves both carbon and acceptor pools:

$$
\begin{aligned}
\text{Carboxylation:} &\quad 3\,\mathrm{RuBP}\;(15\mathrm{C}) + 3\,\mathrm{CO}_2\;(3\mathrm{C}) + 3\,\mathrm{H_2O} \longrightarrow 6\,(3\text{-PGA})\;(18\mathrm{C}), \\
\text{Reduction:} &\quad 6\,(3\text{-PGA}) + 6\,\mathrm{ATP} + 6\,\mathrm{NADPH} + 6\,\mathrm{H}^+ \longrightarrow 6\,\mathrm{Triose\text{-}P}\;(18\mathrm{C}) + 6\,\mathrm{ADP} + 6\,\mathrm{P_i} + 6\,\mathrm{NADP}^+, \\
\text{Regeneration:} &\quad 5\,\mathrm{Triose\text{-}P}\;(15\mathrm{C}) + 3\,\mathrm{ATP} \longrightarrow 3\,\mathrm{RuBP}\;(15\mathrm{C}) + 3\,\mathrm{ADP} + 2\,\mathrm{P_i}, \\
\text{Net Calvin ledger:} &\quad 3\,\mathrm{CO}_2 + 9\,\mathrm{ATP} + 6\,\mathrm{NADPH} + 6\,\mathrm{H}^+ \longrightarrow 1\,\mathrm{Triose\text{-}P}\;(3\mathrm{C}) + 9\,\mathrm{ADP} + 8\,\mathrm{P_i} + 6\,\mathrm{NADP}^+ + 3\,\mathrm{H_2O}.
\end{aligned}
$$

Six $\mathrm{ATP}$ support phosphorylation before reduction and three support acceptor regeneration ($6 + 3 = 9\;\mathrm{ATP}$). Carbon counts close as $3 \times 1 = 1 \times 3$ net, while the five retained triose equivalents ($5 \times 3 = 15\mathrm{C}$) regenerate three five-carbon acceptors ($3 \times 5 = 15\mathrm{C}$). A net triose-phosphate output is not a whole glucose molecule. Export, starch/sucrose synthesis and photorespiration require additional accounting beyond this bounded cycle.

## Match the two ledgers

Supplying the $6\;\mathrm{NADPH}$ needed per net triose phosphate requires three four-electron linear blocks ($12$ linear electrons, $3\;\mathrm{O}_2$, $24$ productive linear photons, and $36$ lumen protons). Comparing that linear proton supply against the $9\;\mathrm{ATP}$ demand at $h = 14/3\;\mathrm{H}^+/\mathrm{ATP}$ exposes a proton deficit that a declared cyclic $\mathrm{PSI}$ route ($2$ lumen $\mathrm{H}^+$ and $1$ productive $\mathrm{PSI}$ photon per cyclic electron, no net $\mathrm{NADPH}$ or $\mathrm{O}_2$) can close:

$$
\begin{aligned}
\text{Linear supply (3 blocks):} &\quad 6\,\mathrm{NADPH},\quad 3\,\mathrm{O}_2,\quad 24\;\text{photons},\quad n_{\mathrm{H}^+,\mathrm{lin}} = 3 \times 12 = 36\;\mathrm{H}^+, \\
\text{Calvin proton demand }(h = 14/3): &\quad n_{\mathrm{H}^+,\mathrm{req}} = 9 \times \frac{14}{3} = 42\;\mathrm{H}^+, \\
\text{Proton deficit:} &\quad \Delta n_{\mathrm{H}^+} = 42 - 36 = 6\;\mathrm{H}^+, \\
\text{Cyclic PSI electrons / photons:} &\quad n_{\mathrm{cyc}} = \frac{6\;\mathrm{H}^+}{2\;\mathrm{H}^+/e^-} = 3\;\text{cyclic }e^- \implies n_{\mathrm{photons,tot}} = 24 + 3 = 27\;\text{photons}.
\end{aligned}
$$

Thus satisfying the reductant requirement ($6\;\mathrm{NADPH}$) does not automatically satisfy $\mathrm{ATP}$ demand ($9\;\mathrm{ATP}$). More generally, for coupling cost $h$ ($\mathrm{H}^+/\mathrm{ATP}$), linear proton supply $H_{\mathrm{lin}}$, and $p_{\mathrm{cyc}}$ lumen protons per cyclic electron, the cyclic electron requirement is

$$
n_{\mathrm{cyc}} = \max\!\left(0,\; \frac{9 h - H_{\mathrm{lin}}}{p_{\mathrm{cyc}}}\right), \qquad n_{\mathrm{photons,tot}} = 24 + n_{\mathrm{cyc}}.
$$

The cyclic route adjusts the $\mathrm{ATP}$/reductant balance rather than creating additional fixed carbon or terminal reducing power by itself. Its mechanism and stoichiometry are specified assumptions; other routes or costs would require a new ledger.

## Separate worked comparison and limiting resources

Sensitivity to the coupling parameter $h$ and to finite substrate pools is immediate once both constraints are written explicitly:

$$
\begin{aligned}
\text{Alternative } h = 4\;\mathrm{H}^+/\mathrm{ATP}: &\quad n_{\mathrm{H}^+,\mathrm{req}} = 9 \times 4 = 36\;\mathrm{H}^+ = n_{\mathrm{H}^+,\mathrm{lin}} \implies n_{\mathrm{cyc}} = 0 \quad (24\;\text{photons}), \\
\text{Pool rehearsal }(18\;\mathrm{ATP},\; 9\;\mathrm{NADPH}): &\quad n_{\mathrm{triose}} = \min\!\left(\frac{18}{9},\;\frac{9}{6}\right) = \min(2.0,\; 1.5) = 1.5\;\text{triose units}, \\
\text{Consumed \& leftover:} &\quad \mathrm{CO}_2 = 3(1.5) = 4.5, \quad \mathrm{ATP}_{\mathrm{used}} = 9(1.5) = 13.5, \quad \mathrm{ATP}_{\mathrm{left}} = 18 - 13.5 = 4.5.
\end{aligned}
$$

At $h = 4\;\mathrm{H}^+/\mathrm{ATP}$, the $36$ linear protons supply $9\;\mathrm{ATP}$ exactly and no cyclic addition is needed. This comparison shows why an unstated coupling cost can change a claim about cyclic demand; it does not demonstrate that one real organism is always more efficient than another. In the pool rehearsal ($18\;\mathrm{ATP}$ and $9\;\mathrm{NADPH}$), reductant limits net triose output to $1.5$ units, consuming $4.5\;\mathrm{CO}_2$ and $13.5\;\mathrm{ATP}$ and leaving $4.5\;\mathrm{ATP}$. Fractional outputs are ensemble amounts, not fractional individual molecules in a literal single-cycle event. A carbon-output claim must satisfy both energy and reducing-equivalent constraints.

Draw compartments, electron sources/sinks, proton movements and the carbon-regeneration loop. Recalculate both coupling-cost examples and identify one loss pathway that changes the prediction. Retain the complete ledger locally; checkpoints assess selected values. MIT OCW 7.05 Spring 2020 lectures 26–27 are link-only scope references. All models and examples are original AI-assisted instruction. Broader light harvesting, photorespiration, $\mathrm{C}_4/\mathrm{CAM}$ physiology, detailed structures and real photosynthetic measurements remain outside this bounded extension.
