# Final synthesis: ledgers for energy, carbon, redox and control (weeks 8–14)

The second half of the course followed metabolism as a set of linked accounts. An $\mathrm{ATP}$ ledger counted energy under stated conventions. A carbon ledger followed which atoms can become glucose, fat or carbon dioxide. A redox ledger tracked $\mathrm{NADH}$, $\mathrm{FADH}_2$ and $\mathrm{NADPH}$, and a nitrogen ledger, begun in week 2, sent amino nitrogen to urea. Around these ledgers sat the questions of control: which signal changes which enzyme, how fast, and how a measured pool, label or rate can tell a flux change from a pool change. This reading puts the ledgers side by side and ends with one fasting-liver calculation that needs all of them. It prepares for the open final review practice, which is cumulative, ungraded and not a final exam. All cells, compounds and values are synthetic.

## Learning objectives

By the end of this reading, you should be able to:

1. Build $\mathrm{ATP}$, carbon, redox and nitrogen ledgers with stated conventions, and keep each ledger's boundary explicit.
2. Separate pool sizes, labeled fractions and fluxes, and say what extra information a flux claim needs.
3. Predict the direction of hepatic metabolism from signals that act on different time scales.
4. Distinguish uncoupling, respiratory-chain inhibition and a primary glycolytic defect from oxygen, lactate and glucose data.

## The ATP ledger and its conventions

Every $\mathrm{ATP}$ total in this course depends on a convention, and a total without its convention cannot be compared with another.

| Quantity | Value used in this course | What the value assumes |
| --- | --- | --- |
| Mitochondrial $\mathrm{NADH}$ | $2.5\;\mathrm{ATP}$ | About $10\;\mathrm{H}^+$ pumped per $\mathrm{NADH}$ and about $4\;\mathrm{H}^+$ per $\mathrm{ATP}$ made and exported |
| $\mathrm{FADH}_2$ (via ubiquinone) | $1.5\;\mathrm{ATP}$ | Electrons enter after Complex I, so fewer protons are pumped |
| One acetyl-$\mathrm{CoA}$ through the citric acid cycle | $10\;\mathrm{ATP}$ equivalents | $3\;\mathrm{NADH} + 1\;\mathrm{FADH}_2 + 1\;\mathrm{GTP}$, with $\mathrm{GTP}$ counted as $\mathrm{ATP}$ |
| Glucose, complete oxidation | $32\;\mathrm{ATP}$ | Cytosolic $\mathrm{NADH}$ enters by the malate–aspartate shuttle; the glycerol-phosphate shuttle gives $30$ |
| Free fatty acid activation | $2\;\mathrm{ATP}$ equivalents | $\mathrm{ATP} \to \mathrm{AMP} + \mathrm{PP_i}$, and the pyrophosphate is hydrolyzed |
| Proton leak | Removes oxidative $\mathrm{ATP}$ only | Substrate-level $\mathrm{ATP}$ is unaffected |

Under this explicit convention, comparing complete oxidation across glucose, palmitate, and the two oxidative ketone bodies yields:

$$
\begin{aligned}
Y_{\mathrm{ATP}}(\text{glucose}) &= 4_{\mathrm{SLP}} + 10(2.5) + 2(1.5) = 32\;\mathrm{ATP}, & \frac{\mathrm{ATP}}{\mathrm{O}_2} &= \frac{32}{6} = 5.33, \\
Y_{\mathrm{ATP}}(\text{palmitate}) &= 31(2.5) + 15(1.5) + 8 - 2 = 106\;\mathrm{ATP\ equiv}, & \frac{\mathrm{ATP}}{\mathrm{O}_2} &= \frac{106}{23} \approx 4.61, \\
Y_{\mathrm{ATP}}(\mathrm{AcAc}) &= 6(2.5) + 2(1.5) + (2 - 1_{\mathrm{SCOT}}) = 19\;\mathrm{ATP\ equiv}, \\
Y_{\mathrm{ATP}}(\text{D-BHB}) &= 7(2.5) + 2(1.5) + (2 - 1_{\mathrm{SCOT}}) = 21.5\;\mathrm{ATP\ equiv}.
\end{aligned}
$$

Fuels that send a higher share of electrons through $\mathrm{FADH}_2$ give less $\mathrm{ATP}$ per $\mathrm{O}_2$ under this convention. That ranking is bookkeeping, not a measured cellular efficiency.

## The carbon ledger: what can become what

- **Glucose to fat is open.** Glycolysis gives two pyruvate per glucose; pyruvate dehydrogenase releases one $\mathrm{CO}_2$ and makes acetyl-$\mathrm{CoA}$, which leaves the mitochondrion as citrate for fatty-acid synthesis.
- **Even-chain fat to net glucose is closed in mammals.** Pyruvate dehydrogenase is effectively one-way, and each acetyl-$\mathrm{CoA}$ that enters the cycle brings two carbons in while two leave as $\mathrm{CO}_2$, so no net oxaloacetate is made ($\Delta\mathrm{OAA}_{\mathrm{net}} = 0$). Glycerol from triacylglycerol is a separate glucose precursor.
- **Amino-acid skeletons split.** Skeletons that give pyruvate or cycle intermediates can support net glucose; leucine and lysine give only acetyl-$\mathrm{CoA}$ or acetoacetate.
- **Label is not net conversion.** Label from a ketogenic carbon source can reach glucose by exchange through cycle intermediates without any net glucose being made from it.

## The redox and nitrogen ledgers

**$\mathrm{NADH}$** carries electrons from catabolism to the respiratory chain. When the chain is blocked, lactate dehydrogenase becomes the outlet that regenerates $\mathrm{NAD}^+$ for glycolysis. If that enzyme is near equilibrium at constant $\mathrm{pH}$, the lactate/pyruvate ratio tracks the cytosolic $[\mathrm{NADH}]/[\mathrm{NAD}^+]$ ratio.

**$\mathrm{NADPH}$** supplies reducing power for synthesis: $14$ per palmitate, plus cholesterol synthesis and antioxidant systems. The oxidative pentose phosphate branch makes $2\;\mathrm{NADPH}$ and $1\;\mathrm{CO}_2$ per glucose $6$-phosphate, and malic enzyme is another source. When a cell needs more ribose than $\mathrm{NADPH}$, the reversible nonoxidative reactions rearrange glycolytic intermediates into pentose phosphates. When it needs more $\mathrm{NADPH}$ than ribose, the same reactions return pentose carbon to glycolysis.

**Nitrogen** leaves as urea: two nitrogen atoms per urea, the second from aspartate, at $3\;\mathrm{ATP}$ molecules ($= 4$ high-energy phosphate equivalents) per urea. Coupling the carbon and nitrogen ledgers for making $1\;\mathrm{mol}$ glucose from $2\;\mathrm{mol}$ alanine makes both costs visible simultaneously:

$$
\begin{aligned}
\text{Carbon (gluconeogenesis from } 2\,\mathrm{Pyr}\text{):} &\quad 4\;\mathrm{ATP} + 2\;\mathrm{GTP} + 2\;\mathrm{NADH} = 6\;\sim\mathrm{P} + 2\;\mathrm{NADH}, \\
\text{Nitrogen (} 2\,\mathrm{N} \to 1\;\mathrm{Urea}\text{):} &\quad 3\;\mathrm{ATP\ molecules} = 4\;\sim\mathrm{P}, \\
\text{Combined phosphate demand:} &\quad 6 + 4 = 10\;\sim\mathrm{P\ equivalents} \quad (\text{plus } 2\;\mathrm{NADH}).
\end{aligned}
$$

A carbon ledger alone would miss that second cost.

## Pools, labels and fluxes

A **pool size** is an amount at one time. A **labeled fraction** is the share of a pool that carries an isotope at one time. A **flux** is a rate through a step. None of the three can stand in for another:

$$
\begin{aligned}
\text{Pool balance:} &\quad \frac{dM}{dt} = v_{\mathrm{in}} - v_{\mathrm{out}} \qquad \bigl(\tfrac{dM}{dt} = 0 \text{ does not determine } v_{\mathrm{in}} = v_{\mathrm{out}}\bigr), \\
\text{Small-perturbation MCA:} &\quad C_i^J = \frac{\partial \ln J}{\partial \ln E_i}, \qquad \sum_i C_i^J = 1, \qquad C = 0.40,\;\frac{\Delta E}{E} = +10\% \implies \frac{\Delta J}{J} \approx +4\%.
\end{aligned}
$$

- A constant $\mathrm{ATP}$ pool can hide a large $\mathrm{ATP}$ turnover, because synthesis and use change together.
- A rising labeled fraction can reflect tracer spreading through pools; converting it to a flux needs precursor labeling over time, pool sizes and a fitted model.
- In a crossover plot, a step whose substrate ratio rises above $1$ while its product ratio falls below $1$ is a candidate control site. The pattern locates a change; it does not measure the new flux.
- A flux control coefficient states the share of control one enzyme holds under one condition. With $C = 0.40$, a $10\%$ rise in that enzyme predicts about a $4\%$ rise in flux. The coefficients sum to $1$, and the linear estimate holds only for small changes.

## Signals and their time scales

| Layer | Example from the course | Typical time scale |
| --- | --- | --- |
| Substrate and product levels | Keeping a product low lets a step with positive $\Delta G^{\circ\prime}$ run forward | Immediate |
| Allosteric effectors | $\mathrm{AMP}$ and fructose $2,6$-bisphosphate on phosphofructokinase-1; malonyl-$\mathrm{CoA}$ on $\text{CPT1}$ | Seconds |
| Covalent modification | Hormone-triggered phosphorylation of the $\text{PFK-2/FBPase-2}$ enzyme, glycogen phosphorylase and acetyl-$\mathrm{CoA}$ carboxylase | Seconds to minutes |
| Enzyme amount | $\mathrm{SREBP2}$-driven $\mathrm{LDL}$-receptor and $\text{HMG-CoA}$ reductase expression; induced enzymes | Hours to days |

A change in enzyme amount approaches its new steady state with first-order turnover ($k_{\mathrm{deg}} = \ln 2 / t_{1/2}$):

$$
f_{\mathrm{progress}}(t) = 1 - 2^{-t/t_{1/2}} \implies \begin{cases}
t = t_{1/2} = 10\;\mathrm{h}: & 1 - 2^{-1} = 0.500 \;(50.0\%), \\
t = 3\,t_{1/2} = 30\;\mathrm{h}: & 1 - 2^{-3} = 0.875 \;(87.5\%).
\end{cases}
$$

An enzyme with a $10$-hour half-life gets halfway in $10$ hours and $87.5\%$ of the way in $30$ hours, however large the change.

In a simplified fasting liver, the layers act together. Glucagon signaling lowers fructose $2,6$-bisphosphate, which relieves inhibition of fructose $1,6$-bisphosphatase and favors gluconeogenesis. Phosphorylated acetyl-$\mathrm{CoA}$ carboxylase makes less malonyl-$\mathrm{CoA}$, so $\text{CPT1}$ admits more long-chain acyl groups for $\beta$-oxidation. Acetyl-$\mathrm{CoA}$ then accumulates while oxaloacetate is drawn into gluconeogenesis, so more acetyl-$\mathrm{CoA}$ is directed to ketone bodies, which the liver exports.

## Telling three energy failures apart

Low $\mathrm{ATP}$ can come from several causes. The perturbation lesson compared two of them; an uncoupler adds a third pattern.

| Measurement | Uncoupler | Respiratory-chain inhibitor | Primary glycolytic defect |
| --- | --- | --- | --- |
| Oxygen use | Rises, because the gradient no longer restrains electron flow | Falls sharply | Stays near normal or falls a little if other fuels supply the mitochondria |
| $\mathrm{ATP}$ made per $\mathrm{O}_2$ | Falls | Little oxygen is used | About unchanged for the fuels still oxidized |
| Lactate | May rise as glycolysis compensates | Rises, as an outlet for $\mathrm{NADH}$ | Falls |
| Glucose uptake | May rise | Rises | Falls or is limited by the defect |

No single row is decisive in every case. Oxygen use separates the first two columns most directly, and lactate separates the last two. A second, independent measurement is still needed before naming a mechanism, because hypoxia, fuel switching and transport changes can mimic parts of each pattern.

## Worked integration: a fasting hepatocyte ledger

A synthetic fasting hepatocyte model takes up $1.0\;\mu\mathrm{mol}$ palmitate. It oxidizes all of it by $\beta$-oxidation, converts $6$ of the resulting $8$ acetyl-$\mathrm{CoA}$ to acetoacetate for export and oxidizes the other $2$ in the citric acid cycle. Using the course convention:

$$
\begin{aligned}
\text{1. }\beta\text{-Oxidation (7 turns, net of activation):} &\quad 7(2.5) + 7(1.5) - 2 = 17.5 + 10.5 - 2 = 26\;\mu\mathrm{mol\ ATP\ equiv}, \\
\text{2. Hepatic TCA (2 AcCoA):} &\quad 2 \times 10 = 20\;\mu\mathrm{mol\ ATP\ equiv} \implies \mathrm{ATP}_{\mathrm{liver}} = 26 + 20 = 46\;\mu\mathrm{mol}, \\
\text{3. Ketone export (6 AcCoA} \to 3.0\;\mu\mathrm{mol\ AcAc):} &\quad \mathrm{ATP}_{\mathrm{extrahepatic}} = 3.0 \times 19 = 57\;\mu\mathrm{mol\ ATP\ equiv}, \\
\text{4. Whole-system closure:} &\quad 46 + 57 = 103\;\mu\mathrm{mol} \quad \bigl(106 - 103 = 3\;\text{SCOT-bypassed GTP steps}\bigr), \\
\text{5. Hepatic gluconeogenic ceiling (from lactate):} &\quad n_{\mathrm{glucose,max}} = \frac{46\;\mu\mathrm{mol\ ATP\ equiv}}{6\;\mu\mathrm{mol\ ATP\ equiv/\mu\mathrm{mol\ glucose}}} \approx 7.7\;\mu\mathrm{mol\ glucose}.
\end{aligned}
$$

1. **$\beta$-Oxidation.** Palmitate gives $7$ turns and $8$ acetyl-$\mathrm{CoA}$, yielding $26\;\mu\mathrm{mol}$ $\mathrm{ATP}$ equivalents after subtracting $2$ for activation.
2. **The citric acid cycle.** Two acetyl-$\mathrm{CoA}$ add $20\;\mu\mathrm{mol}$, giving a hepatic total of $46\;\mu\mathrm{mol}$ $\mathrm{ATP}$ equivalents.
3. **Ketone export.** Six acetyl-$\mathrm{CoA}$ form $3.0\;\mu\mathrm{mol}$ acetoacetate (using no $\mathrm{ATP}$ in this convention); extrahepatic mitochondria can recover $57\;\mu\mathrm{mol}$ $\mathrm{ATP}$ equivalents.
4. **Closing the ledger.** $46 + 57 = 103$, three fewer than the $106$ from complete oxidation in one place, matching the one $\mathrm{GTP}$-forming step per acetoacetate bypassed by $\mathrm{SCOT}$. The ledger closes only because the convention was stated.
5. **What the liver's $\mathrm{ATP}$ can buy.** Gluconeogenesis from lactate costs $6\;\mathrm{ATP}$ equivalents per glucose (oxidizing lactate supplies the $\mathrm{NADH}$). If all $46\;\mathrm{ATP}$ equivalents went to that pathway, they would cover at most 46/6 ≈ 7.7 $\mu\mathrm{mol}$ glucose. That is a ceiling, not a prediction, because the cell has other $\mathrm{ATP}$ demands.

The calculation links four lessons: fatty-acid oxidation, ketone bodies, gluconeogenesis and mitochondrial bioenergetics. It also shows why fat oxidation can pay for glucose synthesis even though fat carbon cannot become net glucose.

## A final-review scratch pad

1. State the ledger: $\mathrm{ATP}$, carbon, redox or nitrogen, and the convention it uses.
2. Draw the boundary: one cell type, one compartment, one interval.
3. Say whether each number is a pool, a labeled fraction or a rate.
4. For a regulatory question, name the signal, the enzyme it acts on, the direction and the time scale.
5. For a perturbation, list two explanations and the measurement on which they differ.

## Using the final review practice

Open **Practice gradebook** and select **Week 14 cumulative final review practice (ungraded; not a final exam)**. It combines seven new cross-week items with earlier lesson items from both halves of the course, because the final candidate it rehearses is cumulative. Before starting, reread the midterm synthesis for weeks 1–7. The points are formative and do not form a grade. The answer specifications are public in this repository. A separate, inactive final review candidate has an unreviewed private key and is not served to learners.

## Limits of this reading

All cells, compounds and values are synthetic. $\mathrm{ATP}$ equivalents, $\mathrm{P/O}$ values and shuttle choices are conventions, and measured yields in cells differ and vary. The regulatory summary is simplified: it omits other hormones, other tissues and the many enzymes not taught here. Nothing here is dietary, medical or treatment advice, and this reading has not been reviewed by a qualified instructor.
