# Alternating access and coupled transport cycles

## A membrane protein changes a kinetic path

A concentration gradient is not a transport mechanism. The existing free-energy and mitochondrial readings provide the energetic tools; this companion connects them to channels, alternating-access carriers and energy-coupled pumps. A channel supplies a selective conductive path whose open probability and driving force affect current. An alternating-access carrier exposes binding sites to opposite sides at different stages rather than leaving a continuously open pore. A pump couples a transport cycle to an energy-releasing process. These descriptions distinguish mechanisms without implying that every real protein fits one two-state diagram.

Binding, accessibility and direction must all appear in a carrier model. A substrate can bind on one side, become occluded, and be released on the other after a conformational change. Return of the empty carrier completes a simple uniport cycle. A coupled transporter instead makes occupancy of another solute part of the permitted cycle. Preventing an uncoupled return step can enforce a stoichiometric relationship between transported species. A mutation that opens a leak pathway can break that relationship even if binding remains measurable.

## Reversible flux and saturation

Use the stipulated symmetric reversible-carrier law with compatible normalized concentrations ($C_{\mathrm{out}}, C_{\mathrm{in}} \ge 0$) and positive parameters $V, K > 0$, defining outward-to-inward flux as positive:

$$
\begin{aligned}
J(C_{\mathrm{out}}, C_{\mathrm{in}}) &= \frac{V\,(C_{\mathrm{out}} - C_{\mathrm{in}})}{K + C_{\mathrm{out}} + C_{\mathrm{in}}}, \\
J(C, C) &= 0, \qquad J(C_{\mathrm{in}}, C_{\mathrm{out}}) = -J(C_{\mathrm{out}}, C_{\mathrm{in}}), \\
\lim_{\lambda \to \infty} J(\lambda r C, \lambda C) &= V\,\frac{r - 1}{r + 1} \qquad (\text{fixed ratio } r = C_{\mathrm{out}}/C_{\mathrm{in}}).
\end{aligned}
$$

It captures a zero at equal concentrations, an exact sign reversal with the gradient, and finite turnover at large concentrations. It is a teaching law, not a complete derivation for every transporter or a model of ion electrical energy.

Evaluating $V = 6$, $K = 1$ at $(C_{\mathrm{out}}, C_{\mathrm{in}}) = (4, 1)$ and after doubling both concentrations to $(8, 2)$ (preserving the $4:1$ ratio):

$$
\begin{aligned}
J(4, 1) &= \frac{6(4 - 1)}{1 + 4 + 1} = \frac{18}{6} = 3, \\
J(8, 2) &= \frac{6(8 - 2)}{1 + 8 + 2} = \frac{36}{11} \approx 3.27273, \\
\lim_{\lambda \to \infty} J(4\lambda, \lambda) &= 6\,\frac{4 - 1}{4 + 1} = \frac{18}{5} = 3.6.
\end{aligned}
$$

Doubling both concentrations preserves their ratio ($4:1$) but increases flux only from $3$ to $36/11 \approx 3.27273$, rather than doubling the flux. Turnover and occupancy matter as well as the concentration ratio. Equal concentrations give zero net flux in this symmetric neutral-solute model even though molecules can still exchange in both directions. A measured zero net rate does not establish that the protein is absent or every microscopic movement stopped.

## Close a coupled free-energy cycle

For transfer from outside to inside, the dimensionless electrochemical free-energy change of an ion with valence $z$ is

$$
\frac{\Delta G_{\mathrm{ion}}}{R T} = \ln\!\left(\frac{C_{\mathrm{in}}}{C_{\mathrm{out}}}\right) + \frac{z F\,(\psi_{\mathrm{in}} - \psi_{\mathrm{out}})}{R T}.
$$

The potential difference $\Delta\psi = \psi_{\mathrm{in}} - \psi_{\mathrm{out}}$ is explicitly inside minus outside; do not transfer the earlier mitochondrial positive-gradient-magnitude convention without translating signs. For a neutral solute ($z = 0$), the electrical term is zero and inward transfer at ratio $R = S_{\mathrm{in}}/S_{\mathrm{out}}$ costs $\Delta G_S/(RT) = \ln R$.

Stipulate a monovalent positive driving ion ($z = +1$) with outside/inside ratio $C_{\mathrm{out}}/C_{\mathrm{in}} = 10$ (so $C_{\mathrm{in}}/C_{\mathrm{out}} = 1/10$) and $F\Delta\psi/(RT) = -\ln 10$. For a tightly coupled symport cycle importing $n$ driving ions per neutral substrate:

$$
\begin{aligned}
\frac{\Delta G_{\mathrm{ion}}}{R T} &= \ln\!\left(\frac{1}{10}\right) - \ln 10 = -2\ln 10, \\
\frac{\Delta G_{\mathrm{cycle}}}{R T} &= \ln R + n\,\frac{\Delta G_{\mathrm{ion}}}{R T} = \ln R - 2n\ln 10, \\
\Delta G_{\mathrm{cycle}} = 0 &\implies R_{\mathrm{stall}} = \exp(2n\ln 10) = 10^{2n}.
\end{aligned}
$$

At stall ($\Delta G_{\mathrm{cycle}} = 0$) the thermodynamic drive is zero; this upper ratio is not a prediction of a useful finite transport rate. Comparing $n = 2$ against $n = 1$ at $R = 1{,}000 = 10^3$:

$$
\begin{aligned}
n = 2,\; R = 1{,}000: &\quad \frac{\Delta G_{\mathrm{cycle}}}{R T} = \ln(10^3) - 4\ln 10 = -\ln 10 < 0, \qquad R_{\mathrm{stall}} = 10^4 = 10{,}000, \\
n = 1,\; R = 1{,}000: &\quad \frac{\Delta G_{\mathrm{cycle}}}{R T} = \ln(10^3) - 2\ln 10 = +\ln 10 > 0, \qquad R_{\mathrm{stall}} = 10^2 = 100.
\end{aligned}
$$

For two ions and substrate ratio $1{,}000$, the cycle free energy is $-\ln 10$, so the specified inward cycle is energetically allowed and stalls only at $10{,}000$. A one-ion cycle stalls at $100$ and cannot drive that same $1{,}000$-fold ratio under these gradients. An uncoupled neutral uniporter ($n = 0$, $R_{\mathrm{stall}} = 1$) also cannot maintain uphill accumulation merely because its binding affinity is high.

## Pumps and dissipative paths

Now reverse the ion movement: exporting each driving ion against the same gradients costs $\Delta G_{\mathrm{export}}/(RT) = +2\ln 10 \approx +4.605$. Suppose $\mathrm{ATP}$ hydrolysis supplies a stipulated $\Delta G_{\mathrm{ATP}}/(RT) = -12$ per pump cycle. Checking candidate integer stoichiometries $n$:

$$
\begin{aligned}
\frac{\Delta G_{\mathrm{pump}}(n)}{R T} &= n\,(2\ln 10) - 12 < 0 \iff n < \frac{12}{2\ln 10} \approx 2.606, \\
n = 2: &\quad \frac{\Delta G_{\mathrm{pump}}}{R T} = 4\ln 10 - 12 \approx 9.210 - 12 = -2.790 < 0 \quad (\text{allowed}), \\
n = 3: &\quad \frac{\Delta G_{\mathrm{pump}}}{R T} = 6\ln 10 - 12 \approx 13.816 - 12 = +1.816 > 0 \quad (\text{unfavorable}).
\end{aligned}
$$

The maximum integer count with strictly negative cycle free energy is therefore $n_{\max} = 2$ in this model. Actual pump stoichiometry is a structural/mechanistic property, not freely chosen after calculating an energy ratio.

A leak dissipates the gradient without performing the intended coupled work. If maintaining a gradient requires a separate pump, account for that pump's energy as well; secondary transport does not create free energy. Similarly, a concentration endpoint alone does not prove a particular coupling count. Measure flux relationships and perturbations that distinguish coupled cycles from independent pathways, while preserving membrane integrity and compatible concentration scales.

## Worked comparison and evidence tasks

Compare a one-ion cycle ($n = 1$) at neutral ratio $R = 10$ against the two-ion cycle ($n = 2$) at $R = 1{,}000$ under the same driving-ion gradient:

$$
\begin{aligned}
n = 1,\; R = 10: &\quad \frac{\Delta G_{\mathrm{cycle}}}{R T} = \ln 10 - 2\ln 10 = -\ln 10, \qquad R_{\mathrm{stall}} = 100, \\
n = 2,\; R = 1{,}000: &\quad \frac{\Delta G_{\mathrm{cycle}}}{R T} = 3\ln 10 - 4\ln 10 = -\ln 10, \qquad R_{\mathrm{stall}} = 10{,}000.
\end{aligned}
$$

Both cycles share the exact same thermodynamic drive ($-\ln 10\,RT$), yet they transport different ion counts and support different stall ratios. Equal energetic drive does not establish identical kinetics, protein abundance or mechanism.

Draw both alternating-access cycles, mark which return steps are permitted, and write signed energy terms beside each transported species. Recompute the carrier-law fluxes, ideal stall ratios and pump limits. Propose one observation that separates a changed carrier abundance from an added leak, and explain what a binding measurement alone cannot identify. Retain the full derivation and diagram locally. MIT OCW 7.05 Spring 2020 lecture 13 is a link-only scope comparator; all equations, parameters and examples are original AI-assisted constructions. Broader channel gating, detailed transporter structures and physiological regulation remain selective, and no real transport measurement or qualified review is implied.
