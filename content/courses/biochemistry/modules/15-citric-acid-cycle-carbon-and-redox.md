# The citric acid cycle: carbon, reducing equivalents and replenishment

The citric acid (tricarboxylic acid, or TCA) cycle oxidizes acetyl groups while regenerating the four-carbon acceptor oxaloacetate. It also supplies precursors for biosynthesis. Keeping a carbon ledger and an electron-carrier ledger separate makes the cycle easier to reason about: carbon dioxide reports carbon loss, while $\mathrm{NADH}$ and $\mathrm{FADH}_2$ carry electrons toward respiratory oxidation. All numerical examples here are bookkeeping models, not measurements from cells.

## Learning objectives

By the end of this lesson, you should be able to:

1. Account for carbon and cofactor outputs from one acetyl-$\mathrm{CoA}$ turn of the citric acid cycle and distinguish those outputs from pyruvate oxidation and electron transport.
2. Explain how withdrawal and replenishment of cycle intermediates and changing redox or energy demand can affect pathway flux.

## One turn: follow two ledgers

Pyruvate dehydrogenase (PDH) acts **before** the cycle: one three-carbon pyruvate becomes a two-carbon acetyl group on $\mathrm{CoA}$, releasing one $\mathrm{CO}_2$ and making one $\mathrm{NADH}$. The cycle proper begins when acetyl-$\mathrm{CoA}$ condenses with four-carbon oxaloacetate ($\mathrm{OAA}$) to form six-carbon citrate. Citrate is rearranged to isocitrate, then undergoes two oxidative decarboxylations, passing through $\alpha$-ketoglutarate and succinyl-$\mathrm{CoA}$. The remaining four-carbon intermediates pass through succinate, fumarate and malate to regenerate oxaloacetate. Writing PDH and one TCA turn explicitly separates the pre-cycle step from the catalytic cycle:

$$
\begin{aligned}
\text{PDH (pre-cycle):} &\quad \mathrm{Pyruvate}\;(3\mathrm{C}) + \mathrm{CoA} + \mathrm{NAD}^+ \longrightarrow \text{Acetyl-}\mathrm{CoA}\;(2\mathrm{C}) + \mathrm{CO}_2\;(1\mathrm{C}) + \mathrm{NADH}, \\
\text{One TCA turn:} &\quad \text{Acetyl-}\mathrm{CoA}\;(2\mathrm{C}) + 3\,\mathrm{NAD}^+ + \mathrm{FAD} + \mathrm{GDP} + \mathrm{P_i} + 2\,\mathrm{H_2O} \\
&\qquad \longrightarrow 2\,\mathrm{CO}_2\;(2\mathrm{C}) + 3\,\mathrm{NADH} + 3\,\mathrm{H}^+ + \mathrm{FADH}_2 + \mathrm{GTP} + \mathrm{CoA}.
\end{aligned}
$$

The acceptor ($\mathrm{OAA}$) is regenerated rather than consumed in the cycle’s net bookkeeping.

| Per acetyl-CoA entering the cycle | Carbon or energy-carrier result |
|---|---|
| Acetyl group | 2 carbons enter; the four-carbon oxaloacetate acceptor is regenerated |
| Oxidative decarboxylation | 2 CO₂ are released per turn |
| NAD⁺ reduction | 3 NADH are produced per turn |
| FAD reduction | 1 FADH₂ is produced per turn |
| Substrate-level phosphorylation | 1 GTP is produced per turn; the high-energy phosphate can be transferred to ADP |

One of the $\mathrm{FAD}$-linked reactions is catalyzed by succinate dehydrogenase, which is also respiratory-chain Complex II. That connection does not make $\mathrm{FADH}_2$ a direct source of $\mathrm{ATP}$: its electrons enter the respiratory chain, and $\mathrm{ATP}$ synthesis depends on the resulting proton-motive force and coupling. The $\mathrm{GTP}$-forming step is substrate-level phosphorylation and does not require the membrane gradient.

The two $\mathrm{CO}_2$ released in a turn do not have to be the two carbons that entered as the acetyl group in that same turn. At first, carbon atoms mix among cycle intermediates; label can remain in the pool and appear as $\mathrm{CO}_2$ during later turns. A carbon count across a complete oxidation boundary is valid, but “new acetyl carbon immediately becomes $\mathrm{CO}_2$” is not a safe single-turn interpretation.

## From glucose to two turns

One glucose makes two pyruvate molecules, so complete processing supplies two acetyl-$\mathrm{CoA}$ molecules and runs the cycle twice:

$$
\begin{aligned}
\text{Glycolysis:} &\quad 1\;\mathrm{Glucose}\;(6\mathrm{C}) \longrightarrow 2\;\mathrm{Pyruvate}\;(6\mathrm{C}) + 2\;\mathrm{ATP}_{\mathrm{net}} + 2\;\mathrm{NADH}_{\mathrm{cyt}}, \\
\text{PDH (}\times 2\text{):} &\quad 2\;\mathrm{Pyruvate}\;(6\mathrm{C}) \longrightarrow 2\;\text{Acetyl-}\mathrm{CoA}\;(4\mathrm{C}) + 2\;\mathrm{CO}_2 + 2\;\mathrm{NADH}_{\mathrm{mito}}, \\
\text{TCA (}\times 2\text{):} &\quad 2\;\text{Acetyl-}\mathrm{CoA}\;(4\mathrm{C}) \longrightarrow 4\;\mathrm{CO}_2 + 6\;\mathrm{NADH}_{\mathrm{mito}} + 2\;\mathrm{FADH}_2 + 2\;\mathrm{GTP}, \\
\text{Combined total:} &\quad 6\;\mathrm{CO}_2,\quad 10\;\mathrm{NADH}\;(2_{\mathrm{gly}} + 2_{\mathrm{PDH}} + 6_{\mathrm{TCA}}),\quad 2\;\mathrm{FADH}_2,\quad 2\;\mathrm{ATP} + 2\;\mathrm{GTP}.
\end{aligned}
$$

The cycle therefore produces **4 CO₂, 6 NADH, 2 FADH₂ and 2 GTP per glucose** under this simplified accounting. Pyruvate dehydrogenase separately contributes 2 CO₂ and 2 NADH; glycolysis contributes 2 pyruvate and 2 cytosolic $\mathrm{NADH}$, plus a net $2\;\mathrm{ATP}$. Thus the familiar six-$\mathrm{CO}_2$ carbon count includes both pyruvate oxidation and the two cycle turns. It is not a count of two $\mathrm{CO}_2$ from one glucose during the cycle’s first turn.

Do not add a fixed $\mathrm{ATP}$ number to the cycle’s $\mathrm{NADH}$ and $\mathrm{FADH}_2$ without stating a $\mathrm{P/O}$ convention and the cell’s shuttle and coupling assumptions. The mitochondrial-bioenergetics lesson treats those qualifications. Here, report the carrier molecules and the one $\mathrm{GTP}$ per turn directly.

## A metabolic hub, not a closed pipe

Cycle intermediates can leave for other pathways (**cataplerosis**). Citrate can supply carbon for lipid synthesis; $\alpha$-ketoglutarate and oxaloacetate connect to amino-acid metabolism; oxaloacetate can enter gluconeogenesis. Maintaining the total four- and six-carbon TCA catalytic pool $P_{\mathrm{TCA}}$ requires balancing withdrawal against replenishing (**anaplerotic**) inflow, notably pyruvate carboxylase (PC):

$$
\begin{aligned}
\frac{dP_{\mathrm{TCA}}}{dt} &= v_{\mathrm{anaplerosis}} - v_{\mathrm{cataplerosis}}, \\
\text{Pyruvate carboxylase:} &\quad \mathrm{Pyruvate} + \mathrm{HCO}_3^- + \mathrm{ATP} \longrightarrow \mathrm{Oxaloacetate} + \mathrm{ADP} + \mathrm{P_i}.
\end{aligned}
$$

If intermediates leave faster than they are replenished ($v_{\mathrm{cataplerosis}} > v_{\mathrm{anaplerosis}}$), the cycle pool can shrink and limit ongoing oxidation even when acetyl-$\mathrm{CoA}$ is available. Amino-acid carbon can also refill cycle intermediates. These routes restore pools but do not erase the need to track where each carbon entered or left.

Flux also responds to the state of the system. A high $[\mathrm{NADH}]/[\mathrm{NAD}^+]$ ratio can signal that electron carriers are reduced and respiratory oxidation is constrained; high $\mathrm{ATP}$ and low $\mathrm{ADP}$ often indicate less immediate demand for oxidative phosphorylation. Some control points respond to $\mathrm{ADP}$, calcium or substrate availability, and the size of those effects depends on tissue and conditions. No one metabolite is a universal “on/off switch.” A stable citrate or oxaloacetate concentration does not prove cycle flux stayed constant: production and consumption can change together. Isotope time courses, oxygen use, redox measurements and enzyme-state measurements answer different parts of that question.

## Worked example

**Problem.** A synthetic cell completely processes $3.0\;\mathrm{mmol}$ of glucose through pyruvate oxidation and two TCA turns per glucose. How much $\mathrm{GTP}$ is formed in the cycle, and how many $\mathrm{NADH}$ molecules are produced by pyruvate dehydrogenase plus the cycle? Exclude glycolytic $\mathrm{NADH}$.

**Step 1–3: cycle turns, $\mathrm{GTP}$, and mitochondrial $\mathrm{NADH}$.**

$$
\begin{aligned}
n_{\mathrm{turns}} &= 3.0\;\mathrm{mmol\ glucose} \times \frac{2\;\mathrm{turns}}{1\;\mathrm{glucose}} = 6.0\;\mathrm{mmol\ turns}, \\
n_{\mathrm{GTP}} &= 6.0\;\mathrm{mmol\ turns} \times \frac{1\;\mathrm{mmol\ GTP}}{1\;\mathrm{turn}} = 6.0\;\mathrm{mmol\ GTP}, \\
n_{\mathrm{NADH,mito}} &= 3.0\;\mathrm{mmol\ glucose} \times (2_{\mathrm{PDH}} + 6_{\mathrm{TCA}})\;\frac{\mathrm{NADH}}{\mathrm{glucose}} = 3.0 \times 8 = 24\;\mathrm{mmol\ NADH}.
\end{aligned}
$$

Cytosolic glycolytic $\mathrm{NADH}$ ($6.0\;\mathrm{mmol}$) is outside this requested boundary.

## Common mistakes

- Including pyruvate dehydrogenase inside the cycle’s per-turn output.
- Counting the four $\mathrm{CO}_2$, six $\mathrm{NADH}$ or two $\mathrm{FADH}_2$ from two turns as the products of one turn.
- Treating $\mathrm{GTP}$ as oxidative phosphorylation or treating $\mathrm{NADH}$ as $\mathrm{ATP}$.
- Assuming the acetyl carbons must be the first carbons released as $\mathrm{CO}_2$.
- Calling the cycle closed when biosynthetic withdrawal can require anaplerotic refill.
- Inferring flux from a single pool concentration or a single tracer fraction.

## Reading isotope labels without overclaiming flux

Stable-isotope tracers add a second carbon ledger. A mass isotopologue written **$\mathrm{M}+n$** contains $n$ heavy-isotope atoms (here, $^{13}\mathrm{C}$) in the measured molecule; $\mathrm{M}+2$ does not specify which two carbon positions are labeled. Position-specific isotopomers distinguish those arrangements, which can matter when a pathway rearranges or loses particular carbons.

For a simplified entry map, uniformly labeled $[\mathrm{U}\text{-}^{13}\mathrm{C}_6]\text{glucose}$ produces $[\mathrm{U}\text{-}^{13}\mathrm{C}_3]\text{pyruvate}$ ($\mathrm{M}+3$) in glycolysis. Two distinct mitochondrial entry pathways yield different first-turn citrate isotopologues when the partner pool is unlabeled ($\mathrm{M}+0$):

$$
\begin{aligned}
\text{PDH entry:} &\quad \mathrm{Pyruvate}\;(\mathrm{M}+3) \xrightarrow{-\mathrm{CO}_2\;(\mathrm{M}+1)} \text{Acetyl-}\mathrm{CoA}\;(\mathrm{M}+2) + \mathrm{OAA}\;(\mathrm{M}+0) \longrightarrow \mathrm{Citrate}\;(\mathrm{M}+2), \\
\text{PC entry:} &\quad \mathrm{Pyruvate}\;(\mathrm{M}+3) + \mathrm{HCO}_3^-\;(\mathrm{M}+0) \longrightarrow \mathrm{OAA}\;(\mathrm{M}+3) + \text{Acetyl-}\mathrm{CoA}\;(\mathrm{M}+0) \longrightarrow \mathrm{Citrate}\;(\mathrm{M}+3).
\end{aligned}
$$

These are conditional entry signatures, not unique fingerprints: the result changes with bicarbonate labeling, precursor enrichment, other carbon sources, exchange, and later cycle turns.

**Synthetic illustration.** Suppose a deliberately reduced teaching dataset reports only $\mathrm{M}+0$, $\mathrm{M}+2$ and $\mathrm{M}+3$ citrate fractions after the same labeled-glucose pulse. Each row sums to $100\%$; the omitted isotopologue classes are assumed to be zero in this simplified example.

| Time after pulse | M+0 citrate | M+2 citrate | M+3 citrate | Fraction labeled (M+2 + M+3) |
|---|---:|---:|---:|---:|
| 2 min | 70% | 20% | 10% | 30% |
| 12 min | 40% | 45% | 15% | 60% |

Comparing the two time points gives

$$
\begin{aligned}
f_{\mathrm{lab}}(2\;\mathrm{min}) &= 20\% + 10\% = 30\%, \qquad f_{\mathrm{lab}}(12\;\mathrm{min}) = 45\% + 15\% = 60\%, \\
\Delta f_{\mathrm{lab}} &= 60\% - 30\% = +30\;\text{percentage points}, \qquad \frac{f_{\mathrm{lab}}(12\;\mathrm{min})}{f_{\mathrm{lab}}(2\;\mathrm{min})} = \frac{60\%}{30\%} = 2.0.
\end{aligned}
$$

The labeled fraction rises by **30 percentage points**, from $30\%$ to $60\%$, and doubles over this interval. That establishes greater label incorporation in the measured citrate pool under the stated pulse. It does **not** show that cycle flux doubled: labeling can rise as the tracer reaches more of the pool even if the underlying steady flux is unchanged. A different precursor enrichment, pool size, unlabeled nutrient contribution, exchange rate or sampling time can also change the observed fractions.

To estimate flux, investigators need an explicit model connecting tracer delivery and precursor labeling to time-resolved product labeling, along with measurements or defensible constraints on relevant pools and competing entry, exchange and exit routes. Position-specific measurements can distinguish patterns that a total $\mathrm{M}+n$ count merges. Multiple time points help constrain rates, but do not rescue an incomplete network model or make every rate identifiable. A concentration is a pool measurement; an isotopologue fraction is a labeling measurement; a flux is an amount per time inferred from a defined model and data. Keep those quantities distinct.

Primary studies illustrate both the opportunity and the limits. In a cultured-cell study, Alves and colleagues combined positional labeling of citrate with precursor/product relationships and dynamic modeling to estimate several mitochondrial rates; their analysis also showed that fitting glutamate labeling alone could admit more than one flux solution under their model. In perfused rat hearts, Comte and colleagues found that the precision and estimate of pyruvate-carboxylation contribution depended on the supplied substrate mixture. These are system-specific examples, not universal flux fractions. See the link-only primary reports: [Alves et al. (2015), integrated step-wise mass-isotopomeric flux analysis](https://doi.org/10.1016/j.cmet.2015.08.021) and [Comte et al. (1997), ¹³C analysis of anaplerotic pyruvate carboxylation](https://doi.org/10.1074/jbc.272.42.26125). No paper text, figure, table or data is reproduced here.

## Practice and pathway references

The accompanying questions use public formative answers with unlimited retries; no work is collected or graded. For an optional pathway map and a human pathway reconstruction, see the link-only [KEGG citrate-cycle map](https://www.kegg.jp/entry/map00020) and [Reactome human citric-acid-cycle pathway](https://reactome.org/content/detail/R-HSA-71403). These sources support pathway identity and canonical reaction accounting; no pathway diagrams or source text are reproduced here.
