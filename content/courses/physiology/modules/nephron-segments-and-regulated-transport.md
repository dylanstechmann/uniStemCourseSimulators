# Nephron segments and regulated transport

Clearance summarizes urinary excretion relative to plasma concentration, yet it neither localizes where tubular transport occurred nor separates changes in solute mass rate from changes in water volume flow. This reading connects [tubular handling](06-renal-clearance-and-tubular-handling.md) and [integrated regulation](04-renal-endocrine-and-integrated-regulation.md) to a serial segment-by-segment conservation ledger. It uses invented fractional removals to teach exact mass and volume bookkeeping, not measured human nephron percentages or clinical reference values.

## Connect mechanisms to separate ledgers

Tubular epithelia exhibit distinct transport properties along the nephron. Basolateral $\mathrm{Na}^+/\mathrm{K}^+$-ATPase maintains the electrochemical sodium gradient that powers multiple apical cotransporters and exchangers. Proximal reabsorption reclaims the majority of filtered solute and water, including coupled nutrient uptake. Loop of Henle segments decouple water and salt transport: water-permeable descending regions and active salt-reclaiming thick ascending regions collaborate with countercurrent exchange in the vasa recta and urea recycling to build and preserve a medullary osmotic gradient.

Late distal and collecting segments perform regulated fine tuning. Aldosterone promotes sodium reabsorption and potassium secretion in responsive distal cells. Vasopressin (antidiuretic hormone, ADH) inserts aquaporin water channels into collecting-duct principal cells, increasing water permeability. Greater permeability permits water movement down an existing osmotic gradient; it does not create that gradient by itself. Renin–angiotensin signaling also links circulatory status to renal and endocrine effectors. In vivo these mechanisms interact; the isolated parameter perturbations below separate ledger effects cleanly rather than reproducing a complete hormonal axis.

The mechanism summary is supported by link-only [OpenStax A&P 2e tubular reabsorption](https://openstax.org/books/anatomy-and-physiology-2e/pages/25-6-tubular-reabsorption) and [endocrine regulation](https://openstax.org/books/anatomy-and-physiology-2e/pages/25-8-endocrine-regulation-of-kidney-function). No source table, diagram, or numerical reabsorption fractions are reproduced below.

## Fractions apply to what arrives

Let $J_0 = \mathrm{GFR}\cdot P_{\mathrm{Na}}$ denote the filtered solute amount rate entering segment $1$. If serial segment $i \in \{1, \dots, n\}$ reabsorbs fraction $f_i \in [0, 1]$ of the solute *delivered* to it (with zero secretion in this sodium model), the recovered rate $R_i$, outgoing rate $J_i$, and overall conservation identity are

$$
\begin{aligned}
R_i &= f_i J_{i-1}, \qquad J_i = (1 - f_i)J_{i-1}, \\
J_n &= J_0 \prod_{i=1}^{n}(1 - f_i), \qquad \mathrm{FE} = \frac{J_n}{J_0} = \prod_{i=1}^{n}(1 - f_i), \qquad \sum_{i=1}^{n} R_i + J_n = J_0.
\end{aligned}
$$

Summing the fractional removals $\sum_i f_i$ is mathematically invalid because each $f_i$ acts on a different delivered denominator $J_{i-1}$, not on the original filtered load $J_0$.

Maintain a completely separate volume-flow ledger for water with segment removal fractions $w_i \in [0, 1]$ and initial filtrate flow $\dot{V}_0 = \mathrm{GFR}$:

$$
\dot{V}_i = (1 - w_i)\dot{V}_{i-1}, \qquad \dot{V}_n = \dot{V}_0 \prod_{i=1}^{n}(1 - w_i), \qquad U_{\mathrm{Na}} = \frac{J_n}{\dot{V}_n},
$$

using compatible volume units ($\mathrm{L/min}$ with $\mathrm{mmol/min}$ gives $\mathrm{mmol/L}$). A high or low urinary concentration $U_{\mathrm{Na}}$ alone never determines whether excreted solute rate $J_n$ rose or fell without knowing $\dot{V}_n$. If secretion occurred for another solute, it would enter as a positive additive mass flux $+S_i$ in the solute ledger, never as a negative water fraction.

## Worked synthetic sequence

Stipulate $\dot{V}_0 = \mathrm{GFR} = 100\;\mathrm{mL/min} = 0.100\;\mathrm{L/min}$ and plasma sodium $P_{\mathrm{Na}} = 140\;\mathrm{mmol/L}$, with invented four-segment sodium removal fractions $(f_1, f_2, f_3, f_4) = (0.6, 0.75, 0.8, 0.9)$ and water removal fractions $(w_1, w_2, w_3, w_4) = (0.6, 0.5, 0, 0.95)$:

$$
\begin{aligned}
J_0 &= (0.100\;\mathrm{L/min})(140\;\mathrm{mmol/L}) = 14\;\mathrm{mmol/min}, \\
\text{Sodium flow }J_i:&\quad 14 \xrightarrow{f_1=0.6} 5.6 \xrightarrow{f_2=0.75} 1.4 \xrightarrow{f_3=0.8} 0.28 \xrightarrow{f_4=0.9} J_4 = 0.028\;\mathrm{mmol/min}, \\
\mathrm{FE}_{\mathrm{Na}} &= \frac{0.028}{14} = 0.002 \quad (0.2\%), \\
\text{Water flow }\dot{V}_i:&\quad 100 \xrightarrow{w_1=0.6} 40 \xrightarrow{w_2=0.5} 20 \xrightarrow{w_3=0} 20 \xrightarrow{w_4=0.95} \dot{V}_4 = 1\;\mathrm{mL/min} = 0.001\;\mathrm{L/min}, \\
U_{\mathrm{Na}} &= \frac{J_4}{\dot{V}_4} = \frac{0.028\;\mathrm{mmol/min}}{0.001\;\mathrm{L/min}} = 28\;\mathrm{mmol/L}.
\end{aligned}
$$

At every stage $i$, removed amount $R_i$ plus delivered output $J_i$ recovers incoming amount $J_{i-1}$ exactly (for example, $8.4 + 5.6 = 14\;\mathrm{mmol/min}$). These fractions are mathematical teaching choices—including the idealized $w_3 = 0$ water-impermeable segment—not a validated anatomical or hormonal model.

## Water and sodium perturbations can look different

Isolating a single terminal parameter exposes why concentration and excretion rate must never be conflated:

$$
\begin{aligned}
\text{Water-only perturbation }(w_4: 0.95 \to 0.5):&\quad \dot{V}_4' = 10\;\mathrm{mL/min}, \quad J_4' = 0.028\;\mathrm{mmol/min}, \quad U_{\mathrm{Na}}' = \frac{0.028}{0.010} = 2.8\;\mathrm{mmol/L}, \\
\text{Sodium-only perturbation }(f_4: 0.9 \to 0.8):&\quad \dot{V}_4'' = 1\;\mathrm{mL/min}, \quad J_4'' = 0.056\;\mathrm{mmol/min}, \quad U_{\mathrm{Na}}'' = \frac{0.056}{0.001} = 56\;\mathrm{mmol/L}.
\end{aligned}
$$

Dropping final water recovery from $0.95$ to $0.5$ cuts urinary sodium concentration tenfold ($28 \to 2.8\;\mathrm{mmol/L}$) solely via water dilution while leaving sodium excretion completely unchanged at $0.028\;\mathrm{mmol/min}$. Conversely, reducing terminal sodium recovery from $0.9$ to $0.8$ doubles sodium excretion ($0.028 \to 0.056\;\mathrm{mmol/min}$) at fixed water flow.

Sodium clearance $C_{\mathrm{Na}}$ adds a third ratio that recovers fractional excretion when the solute is freely filtered with no external source:

$$
C_{\mathrm{Na}} = \frac{J_4}{P_{\mathrm{Na}}} = \frac{0.028\;\mathrm{mmol/min}}{140\;\mathrm{mmol/L}} = 0.0002\;\mathrm{L/min} = 0.2\;\mathrm{mL/min}, \qquad \frac{C_{\mathrm{Na}}}{\mathrm{GFR}} = \frac{0.2}{100} = 0.002 = \mathrm{FE}_{\mathrm{Na}}.
$$

Do not interpret clearance volume ($0.2\;\mathrm{mL/min}$) as actual urine volume ($1\;\mathrm{mL/min}$) or as an anatomical tubular flow.

## Distinct rehearsal and state balance

For rehearsal, set $\mathrm{GFR} = 80\;\mathrm{mL/min}$, $P_{\mathrm{Na}} = 125\;\mathrm{mmol/L}$, sodium fractions $(0.5, 0.8, 0.75, 0.9)$, and water fractions $(0.5, 0.5, 0, 0.96)$. Compute filtered load, final excretion, fractional excretion, urine flow, and urine concentration; then change only final water fraction $w_4$ from $0.96$ to $0.8$ and contrast amount rate against concentration explicitly.

At the whole-body level, total body sodium amount $N$ and fluid volume $V$ obey coupled conservation balances, so plasma concentration $C = N/V$ changes whenever *either* numerator or denominator changes:

$$
\begin{aligned}
\frac{dN}{dt} &= \dot{N}_{\mathrm{in}} - J_{\mathrm{renal}} - \dot{N}_{\mathrm{other}}, \\
\frac{dC}{dt} &= \frac{d}{dt}\!\left(\frac{N}{V}\right) = \frac{1}{V}\frac{dN}{dt} - \frac{N}{V^2}\frac{dV}{dt} = \frac{1}{V}\!\left(\frac{dN}{dt} - C\frac{dV}{dt}\right).
\end{aligned}
$$

Thus a steady concentration ($dC/dt = 0$) does not guarantee unchanged sodium amount $N$ if $N$ and $V$ shift proportionally. Hormonal feedback and reserve determine how these flows evolve over time; the [feedback reading](delayed-feedback-and-water-balance.md) develops one limited normalized example.

The [renal-ledger assignment](../assignments/coursework-03-nephron-ledger.md) uses new inputs and asks for conservation, unit, perturbation, and body-pool reasoning. [MIT OCW HST.542J Organ Transport Systems Spring 2004 calendar](https://ocw.mit.edu/courses/hst-542j-quantitative-physiology-organ-transport-systems-spring-2004/pages/calendar/) supplies a link-only renal/integration scope comparator. Text, fractions, and tasks here are original and developed with substantial AI assistance. This is a selected quantitative model, with no actual renal measurement, health interpretation, or treatment target. Qualified review and measured workload remain open; the course is partial and unreviewed.
