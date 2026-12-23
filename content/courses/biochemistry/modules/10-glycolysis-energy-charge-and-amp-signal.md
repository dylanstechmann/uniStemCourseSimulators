# Glycolysis and its control: stoichiometry, energy charge and why AMP is a sensitive signal

Glycolysis is the oldest and most universal energy-yielding pathway, and it is a good place to learn how a metabolic pathway is both a chemical bookkeeping problem and a control problem. It converts one glucose into two pyruvate, makes a small net amount of $\mathrm{ATP}$ and reduces $\mathrm{NAD}^+$ to $\mathrm{NADH}$; what happens next to the pyruvate and the $\mathrm{NADH}$ decides whether the cell makes lactate or sends carbon and electrons to the mitochondria. The pathway is also tightly controlled by the energy state of the cell, and the arithmetic of how a small drop in $\mathrm{ATP}$ becomes a large rise in a signaling molecule explains how $\mathrm{AMP}$-sensing kinases such as $\mathrm{AMPK}$, which the geroscience lesson on nutrient sensing introduces, can respond to modest changes. All concentrations are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute $\mathrm{AMP}$ from the adenylate kinase equilibrium and the adenylate energy charge, and show how a small fall in $\mathrm{ATP}$ amplifies $\mathrm{AMP}$.
2. Balance carbon, $\mathrm{ATP}$ and $\mathrm{NADH}$ through glycolysis and lactate fermentation and compute the glucose uptake needed to meet an $\mathrm{ATP}$ demand.
3. Explain allosteric control of phosphofructokinase and distinguish a change in a metabolite pool from a change in flux.

## Stoichiometry: what glycolysis makes

The net reaction of glycolysis and the lactate dehydrogenase redox-regeneration step are

$$
\begin{aligned}
\text{Glycolysis:} &\quad \mathrm{Glucose} + 2\,\mathrm{NAD}^+ + 2\,\mathrm{ADP} + 2\,\mathrm{P_i} \longrightarrow 2\,\mathrm{Pyruvate} + 2\,\mathrm{NADH} + 2\,\mathrm{ATP} + 2\,\mathrm{H}^+ + 2\,\mathrm{H_2O}, \\
\text{LDH step:} &\quad \mathrm{Pyruvate} + \mathrm{NADH} + \mathrm{H}^+ \longrightarrow \mathrm{Lactate} + \mathrm{NAD}^+, \\
\text{Net fermentation:} &\quad \mathrm{Glucose} + 2\,\mathrm{ADP} + 2\,\mathrm{P_i} \longrightarrow 2\,\mathrm{Lactate} + 2\,\mathrm{ATP} + 2\,\mathrm{H_2O}.
\end{aligned}
$$

Two $\mathrm{ATP}$ are spent in the early steps and four are made in the later steps, so the net is $2\;\mathrm{ATP}$. The six carbons of glucose appear as two three-carbon pyruvates, and two $\mathrm{NAD}^+$ are reduced. Because the cell holds only a small amount of $\mathrm{NAD}^+$, the $\mathrm{NADH}$ must be reoxidized for glycolysis to continue. With oxygen and working mitochondria, electrons from $\mathrm{NADH}$ are passed to the respiratory chain through shuttles. Without them, lactate dehydrogenase reduces pyruvate to lactate and regenerates $\mathrm{NAD}^+$.

In lactate fermentation the $\mathrm{NADH}$ made by glycolysis is exactly consumed, so per glucose the cell nets $2\;\mathrm{ATP}$ and $2\;\mathrm{lactate}$, with no net $\mathrm{NADH}$. Because the $\mathrm{ATP}$ yield is small, supplying a given demand $J_{\mathrm{ATP}}$ from glycolysis alone requires a high glucose flux $J_{\mathrm{glc}}$ and matching lactate release $J_{\mathrm{lac}}$:

$$
\begin{aligned}
J_{\mathrm{glc}} &= \frac{J_{\mathrm{ATP}}}{2} = \frac{6.0\;\mathrm{mmol/(L\cdot h)}}{2} = 3.0\;\mathrm{mmol/(L\cdot h)}, \\
J_{\mathrm{lac}} &= 2\,J_{\mathrm{glc}} = 6.0\;\mathrm{mmol/(L\cdot h)}.
\end{aligned}
$$

Lactate, in this view, is a redox outlet: the way a cell reoxidizes $\mathrm{NADH}$ when oxygen-dependent routes cannot.

## Adenylates, energy charge and amplification

$\mathrm{ATP}$, $\mathrm{ADP}$ and $\mathrm{AMP}$ are interconverted by adenylate kinase ($2\,\mathrm{ADP} \rightleftharpoons \mathrm{ATP} + \mathrm{AMP}$), which stays near equilibrium with $K_{\mathrm{AK}} \approx 1$. Combined with Atkinson's **adenylate energy charge** ($\mathrm{EC}$), the equilibrium and pool conservation ($A_T = [\mathrm{ATP}] + [\mathrm{ADP}] + [\mathrm{AMP}]$) are

$$
\begin{aligned}
K_{\mathrm{AK}} &= \frac{[\mathrm{ATP}][\mathrm{AMP}]}{[\mathrm{ADP}]^2} \approx 1 \implies [\mathrm{AMP}] \approx K_{\mathrm{AK}}\,\frac{[\mathrm{ADP}]^2}{[\mathrm{ATP}]}, \\
\mathrm{EC} &= \frac{[\mathrm{ATP}] + \tfrac{1}{2}[\mathrm{ADP}]}{[\mathrm{ATP}] + [\mathrm{ADP}] + [\mathrm{AMP}]}.
\end{aligned}
$$

**Synthetic resting cell ($\mathrm{mM}$):** $[\mathrm{ATP}] = 3.0$, $[\mathrm{ADP}] = 0.3$. Then

$$
\begin{aligned}
[\mathrm{AMP}] &= 1 \times \frac{0.3^2}{3.0} = 0.03\;\mathrm{mM}, \qquad A_T = 3.0 + 0.3 + 0.03 = 3.33\;\mathrm{mM}, \\
\mathrm{EC} &= \frac{3.0 + 0.15}{3.33} = 0.946, \qquad \frac{[\mathrm{ATP}]}{[\mathrm{ADP}]} = 10.
\end{aligned}
$$

Now let $[\mathrm{ATP}]$ fall by $10\%$ to $2.7\;\mathrm{mM}$ while keeping the total adenylate pool constant at $A_T = 3.33\;\mathrm{mM}$. Substituting $[\mathrm{AMP}] = [\mathrm{ADP}]^2/[\mathrm{ATP}]$ into total conservation gives a quadratic for $[\mathrm{ADP}]$:

$$
\begin{aligned}
2.7 + [\mathrm{ADP}] + \frac{[\mathrm{ADP}]^2}{2.7} &= 3.33 \implies [\mathrm{ADP}]^2 + 2.7[\mathrm{ADP}] - 1.701 = 0, \\
[\mathrm{ADP}] &= \frac{-2.7 + \sqrt{2.7^2 + 4(1.701)}}{2} = 0.527\;\mathrm{mM}, \\
[\mathrm{AMP}] &= \frac{0.527^2}{2.7} = 0.103\;\mathrm{mM}, \qquad \mathrm{EC} = \frac{2.7 + 0.2635}{3.33} = 0.890.
\end{aligned}
$$

A $10\%$ fall in $\mathrm{ATP}$ therefore raises $\mathrm{ADP}$ $1.76$-fold ($0.527/0.30$) and $\mathrm{AMP}$ **$3.4$-fold** ($0.103/0.03$), while the energy charge falls only from $0.946$ to $0.890$. Because $[\mathrm{AMP}] \propto [\mathrm{ADP}]^2 / [\mathrm{ATP}]$, a small relative change in the major nucleotide becomes a large relative change in the minor one. That amplification is why $\mathrm{AMP}$ is a sensitive reporter of energy state, and why enzymes and kinases that bind $\mathrm{AMP}$ can respond to modest energy stress.

## Control of phosphofructokinase

The major control point of glycolysis is phosphofructokinase-1 ($\text{PFK-1}$), which phosphorylates fructose-$6$-phosphate ($\text{F6P}$). Its activity is inhibited by high $\mathrm{ATP}$ and citrate (signals of an adequate energy and carbon supply) and enhanced by $\mathrm{AMP}$, $\mathrm{ADP}$ and fructose-$2,6$-bisphosphate. Its kinetics are sigmoidal with respect to $\text{F6P}$ ($n = 2.5$); at $[\mathrm{S}] = 1.0\;\mathrm{mM}$, shifting $K_{0.5}$ fourfold from $2.0\;\mathrm{mM}$ to $0.5\;\mathrm{mM}$ produces a steep amplification:

$$
\begin{aligned}
\frac{v}{V_{\max}} &= \frac{1}{1 + (K_{0.5}/[\mathrm{S}])^n}, \\
K_{0.5} = 2.0\;\mathrm{mM}: &\quad \frac{v}{V_{\max}} = \frac{1}{1 + (2.0/1.0)^{2.5}} = \frac{1}{1 + 5.657} \approx 0.15, \\
K_{0.5} = 0.5\;\mathrm{mM}: &\quad \frac{v}{V_{\max}} = \frac{1}{1 + (0.5/1.0)^{2.5}} = \frac{1}{1 + 0.177} \approx 0.85, \\
\text{Activation ratio:} &\quad \frac{0.85}{0.15} \approx 5.7\text{-fold rise in rate}.
\end{aligned}
$$

## Flux is not pool size

A rise in the concentration of a metabolite does not by itself say whether production increased or consumption fell. If an enzyme is blocked, upstream metabolites rise and downstream metabolites fall, a pattern called a crossover that localizes a block. Energy stress can accelerate flux through $\text{PFK-1}$ while $\mathrm{ATP}$ stays within a few percent of its resting value, because the pool is large and flux is regulated by the small changes in the effectors. Measuring flux requires rates, for example from labeled substrates or from measured glucose uptake and lactate output.

## Common mistakes

- Counting gross $\mathrm{ATP}$ ($4$) instead of net $\mathrm{ATP}$ ($2$) per glucose.
- Forgetting that $\mathrm{NADH}$ must be reoxidized for glycolysis to continue.
- Expecting lactate production to be zero when oxygen is present, or to require no $\mathrm{NADH}$.
- Treating the energy charge as a measure of $\mathrm{ATP}$ alone.
- Assuming that a rise in a metabolite means faster production.
- Looking for a single rate-limiting enzyme and ignoring that $\text{PFK-1}$ control is shared with other steps.

## Worked example

**Problem.** In a second synthetic cell, $[\mathrm{ATP}] = 2.0\;\mathrm{mM}$ and $[\mathrm{ADP}] = 0.5\;\mathrm{mM}$. With $K_{\mathrm{AK}} = 1$, find $[\mathrm{AMP}]$ and the energy charge, and compare with the resting cell above.

**Step 1–3: compute $[\mathrm{AMP}]$, total adenylate pool, and $\mathrm{EC}$.**

$$
\begin{aligned}
[\mathrm{AMP}] &= \frac{[\mathrm{ADP}]^2}{[\mathrm{ATP}]} = \frac{0.5^2}{2.0} = 0.125\;\mathrm{mM}, \\
A_T &= 2.0 + 0.5 + 0.125 = 2.625\;\mathrm{mM}, \\
\mathrm{EC} &= \frac{2.0 + \tfrac{1}{2}(0.5)}{2.625} = \frac{2.25}{2.625} = 0.857, \qquad \frac{[\mathrm{ATP}]}{[\mathrm{ADP}]} = \frac{2.0}{0.5} = 4.
\end{aligned}
$$

**Step 4: comparison.** The resting cell had $\mathrm{EC} = 0.946$; this one is at $0.857$, with $\mathrm{AMP}$ $4.2$ times higher ($0.125$ against $0.03\;\mathrm{mM}$) and the $\mathrm{ATP}/\mathrm{ADP}$ ratio down from $10$ to $4$.

## Limits of this lesson

All concentrations are synthetic and round. The adenylate kinase equilibrium constant is close to $1$ under cellular conditions but varies with magnesium, ionic strength and temperature, free and total nucleotide concentrations differ, and the sigmoidal $\text{PFK-1}$ model is a simplification of its complex allosteric behavior. The lesson explains reasoning about metabolic control and gives no laboratory protocol.
