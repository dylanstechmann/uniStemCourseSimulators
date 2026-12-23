# Bioenergetics and central carbon metabolism

This reading is a map of carbon, reducing equivalents and $\mathrm{ATP}$ through central metabolism. It establishes what each ledger describes; the quantitative thermodynamics and mitochondrial $\mathrm{ATP}$ accounting are developed in the dedicated [free-energy and redox](06-free-energy-coupling-and-redox.md) and [mitochondrial bioenergetics](11-mitochondrial-bioenergetics-and-atp-yield.md) lessons. The [glycolysis](10-glycolysis-energy-charge-and-amp-signal.md) and [citric-acid-cycle](15-citric-acid-cycle-carbon-and-redox.md) lessons develop those pathways in detail.

## Follow carbon and direct ATP

In glycolysis, one six-carbon glucose becomes two three-carbon pyruvate molecules. Splitting the accounting into the preparatory (investment) phase and payoff phase makes the net stoichiometry explicit:

$$
\begin{aligned}
\text{Investment phase:} &\quad 2\;\mathrm{ATP} \longrightarrow 2\;\mathrm{ADP}, \\
\text{Payoff phase:} &\quad 4\;\mathrm{ADP} + 4\;\mathrm{P_i} + 2\;\mathrm{NAD}^+ \longrightarrow 4\;\mathrm{ATP} + 2\;\mathrm{NADH} + 2\;\mathrm{H}^+, \\
\text{Net glycolysis:} &\quad \mathrm{C_6H_{12}O_6} + 2\,\mathrm{NAD}^+ + 2\,\mathrm{ADP} + 2\,\mathrm{P_i} \longrightarrow 2\,\mathrm{C_3H_3O_3^-} + 2\,\mathrm{NADH} + 2\,\mathrm{H}^+ + 2\,\mathrm{ATP} + 2\,\mathrm{H_2O}.
\end{aligned}
$$

The net yield is $2\;\mathrm{ATP}$ and $2\;\mathrm{NADH}$ per glucose, after subtracting the $2\;\mathrm{ATP}$ invested. Scaling to $n_{\mathrm{glc}} = 5\;\mathrm{mol}$ of glucose gives the direct substrate-level $\mathrm{ATP}$ yield:

$$
n_{\mathrm{ATP,direct}} = 5\;\mathrm{mol\ glucose} \times \frac{2\;\mathrm{mol\ ATP}}{1\;\mathrm{mol\ glucose}} = 10\;\mathrm{mol\ ATP}.
$$

Five moles of glucose therefore yield ten moles of $\mathrm{ATP}$ directly from glycolysis; this count excludes later oxidation and oxidative phosphorylation.

Pyruvate can be oxidized to acetyl-$\mathrm{CoA}$, releasing carbon dioxide and transferring electrons to $\mathrm{NADH}$. The citric-acid cycle further oxidizes acetyl-derived carbon and generates reduced cofactors. Summing carbon atoms across aerobic oxidation confirms complete conservation from one six-carbon glucose to six one-carbon $\mathrm{CO}_2$ molecules:

$$
\begin{aligned}
\text{PDH (}\times 2\text{):} &\quad 2\,\mathrm{Pyruvate}\;(6\,\mathrm{C}) + 2\,\mathrm{NAD}^+ + 2\,\mathrm{CoA} \longrightarrow 2\,\text{Acetyl-}\mathrm{CoA}\;(4\,\mathrm{C}) + 2\,\mathrm{CO}_2\;(2\,\mathrm{C}) + 2\,\mathrm{NADH}, \\
\text{TCA (}\times 2\text{):} &\quad 2\,\text{Acetyl-}\mathrm{CoA}\;(4\,\mathrm{C}) \longrightarrow 4\,\mathrm{CO}_2\;(4\,\mathrm{C}) + 6\,\mathrm{NADH} + 2\,\mathrm{FADH}_2 + 2\,\mathrm{GTP\ (or\ ATP)}, \\
\text{Carbon check:} &\quad 6\,\mathrm{C}_{\mathrm{glc}} = 2\,\mathrm{C}_{\mathrm{PDH}} + 4\,\mathrm{C}_{\mathrm{TCA}}.
\end{aligned}
$$

Carbon atoms mix with pathway pools, so the carbon released as $\mathrm{CO}_2$ in one turn need not be the carbon that entered in that turn. In oxygen-limited conditions, homolactic fermentation regenerates $\mathrm{NAD}^+$ from $\mathrm{NADH}$ so glycolysis can continue without adding oxidative-phosphorylation $\mathrm{ATP}$:

$$
\begin{aligned}
\text{Lactate step:} &\quad 2\,\mathrm{Pyruvate} + 2\,\mathrm{NADH} + 2\,\mathrm{H}^+ \longrightarrow 2\,\mathrm{Lactate} + 2\,\mathrm{NAD}^+, \\
\text{Overall fermentation:} &\quad \mathrm{C_6H_{12}O_6} + 2\,\mathrm{ADP} + 2\,\mathrm{P_i} \longrightarrow 2\,\mathrm{Lactate}^- + 2\,\mathrm{H}^+ + 2\,\mathrm{ATP} + 2\,\mathrm{H_2O}.
\end{aligned}
$$

## Keep the ledgers separate

An atom balance tracks where carbon goes. A redox balance tracks oxidation and the acceptors that receive electrons. $\mathrm{NADH}$ and $\mathrm{FADH}_2$ carry reducing equivalents (two electrons per molecule); they are not $\mathrm{ATP}$. Their oxidation can support $\mathrm{ATP}$ synthesis only when electron transfer is coupled to a proton gradient and $\mathrm{ATP}$ synthase. Writing a conditional partial accounting explicitly separates direct $\mathrm{ATP}$ from assumed carrier equivalents—for example, under a textbook illustrative assumption of $y_{\mathrm{NADH}}$ $\mathrm{ATP}$ equivalents per cytosolic $\mathrm{NADH}$:

$$
\begin{aligned}
\text{Direct glycolytic }\mathrm{ATP} &= 2\;\mathrm{mol/mol\ glucose}, \\
\text{Conditional glycolytic total (if } y_{\mathrm{NADH}} = 3\text{)} &= 2 + 2(3) = 8\;\mathrm{mol\ ATP\ equiv/mol\ glucose}.
\end{aligned}
$$

Changing the shuttle or $\mathrm{P/O}$ convention changes the conditional total without altering the direct glycolytic yield of $2\;\mathrm{ATP}$. The [free-energy lesson](06-free-energy-coupling-and-redox.md) derives reaction direction, coupling and redox-energy changes; the [mitochondrial lesson](11-mitochondrial-bioenergetics-and-atp-yield.md) develops proton-motive force, leak and $\mathrm{ATP}$-yield conventions. Oxygen use reports terminal electron transfer under the stated conditions, not $\mathrm{ATP}$ production by itself.

## ATP pool change is not turnover

A synthetic pool ledger compares rates of $\mathrm{ATP}$ appearance ($r_{\mathrm{syn}}$) and utilization ($r_{\mathrm{use}}$) via an amount balance:

$$
\begin{aligned}
\frac{dn_{\mathrm{ATP}}}{dt} &= r_{\mathrm{syn}} - r_{\mathrm{use}}, \\
\text{Steady turnover:}&\quad r_{\mathrm{syn}} = r_{\mathrm{use}} = 120\;\mu\mathrm{mol/min} \implies \frac{dn_{\mathrm{ATP}}}{dt} = 0\;\mu\mathrm{mol/min}, \\
\text{Net expansion:}&\quad r_{\mathrm{syn}} = 146\;\mu\mathrm{mol/min},\; r_{\mathrm{use}} = 134\;\mu\mathrm{mol/min} \implies \frac{dn_{\mathrm{ATP}}}{dt} = +12\;\mu\mathrm{mol/min}.
\end{aligned}
$$

If synthesis and utilization are each $120\;\mu\mathrm{mol/min}$, the net $\mathrm{ATP}$-pool change is zero even though both rates are nonzero. If synthesis is $146\;\mu\mathrm{mol/min}$ and utilization is $134\;\mu\mathrm{mol/min}$, the net amount increases by $12\;\mu\mathrm{mol/min}$. This is an amount-per-time calculation; without compartment volume $V$ it gives no concentration change ($d[\mathrm{ATP}]/dt = V^{-1}dn_{\mathrm{ATP}}/dt$) and does not identify the pathway carrying $\mathrm{ATP}$ flux. A stable amount is compatible with substantial simultaneous synthesis and consumption.

## Check the model boundary

Label each quantity before calculating: carbon amount, electron carrier, $\mathrm{ATP}$ amount, oxygen use or pathway rate. Distinguish direct glycolytic $\mathrm{ATP}$ from $\mathrm{ATP}$ estimated from oxidative phosphorylation, and state the shuttle and coupling assumptions for a whole-pathway yield. With an uncoupler, proton return bypasses $\mathrm{ATP}$ synthase (increasing the leak fraction $f_{\mathrm{leak}} \in [0, 1]$), so the effective $\mathrm{P/O}$ ratio falls even if electron flow and oxygen consumption $J_{\mathrm{O}}$ continue or rise:

$$
\mathrm{P/O}_{\mathrm{eff}} = \frac{J_{\mathrm{ATP}}}{J_{\mathrm{O}}} = \frac{n_{\mathrm{H^+,\text{pump}}}}{n_{\mathrm{H^+,\text{ATP}}}}\,\bigl(1 - f_{\mathrm{leak}}\bigr) \xrightarrow{f_{\mathrm{leak}} \to 1} 0.
$$

The detailed prediction belongs to the [mitochondrial lesson](11-mitochondrial-bioenergetics-and-atp-yield.md). The public practice items preserve the direct net yield of $2\;\mathrm{ATP}$ per glucose, the qualitative uncoupling prediction, and the distinction between pool change and turnover. These are formative bookkeeping models, not measurements of a cell.

## Common mistakes

- Counting $\mathrm{ATP}$ consumed during glycolysis instead of reporting its net direct yield.
- Treating $\mathrm{NADH}$ as $\mathrm{ATP}$ rather than as an electron carrier.
- Assuming oxygen consumption is a direct $\mathrm{ATP}$ meter.
- Treating a stable $\mathrm{ATP}$ amount as zero $\mathrm{ATP}$ turnover, or inferring pathway flux from a pool-change rate.
