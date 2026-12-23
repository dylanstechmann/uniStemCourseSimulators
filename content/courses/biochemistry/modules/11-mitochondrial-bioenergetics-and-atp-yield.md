# Mitochondrial bioenergetics: the proton-motive force, ATP yield and the cost of leak

Almost all the $\mathrm{ATP}$ that a resting person makes comes from one process: electrons from $\mathrm{NADH}$ and $\mathrm{FADH}_2$ flow to oxygen along the respiratory chain, protons are pumped out of the mitochondrial matrix, and $\mathrm{ATP}$ synthase lets them return and builds $\mathrm{ATP}$. The coupling is chemiosmotic. The energy of electron flow is stored first as a gradient of protons across the inner membrane, and the gradient then pays for $\mathrm{ATP}$ synthesis. This lesson computes the size of that gradient, the number of protons each $\mathrm{ATP}$ needs, the $\mathrm{ATP}$ yield of a glucose molecule and what a leak of protons costs. It prepares the question of what happens to $\mathrm{ATP}$ and lactate when the respiratory chain is blocked. All values are typical and round.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate the proton-motive force from its electrical and $\mathrm{pH}$ components and the free energy per mole of protons.
2. Estimate the minimum and actual protons per $\mathrm{ATP}$ and the $\mathrm{ATP}$ yield per $\mathrm{NADH}$, $\mathrm{FADH}_2$ and glucose.
3. Predict how proton leak or an uncoupler changes $\mathrm{ATP}$ made per oxygen and the whole-body $\mathrm{ATP}$ turnover implied by oxygen uptake.

## The proton-motive force

The inner membrane's electrical potential ($\Delta\psi$, matrix negative, taken as positive magnitude here) and its $\mathrm{pH}$ difference ($\Delta\mathrm{pH} = \mathrm{pH}_{\mathrm{matrix}} - \mathrm{pH}_{\mathrm{IMS}} > 0$) both store electrochemical free energy. Expressing the proton electrochemical gradient $\Delta\tilde{\mu}_{\mathrm{H}^+}$ in voltage units defines the **proton-motive force** ($\Delta p$):

$$
\begin{aligned}
\Delta p &= \frac{|\Delta\tilde{\mu}_{\mathrm{H}^+}|}{F} = \Delta\psi + \left(\frac{2.303\,R T}{F}\right)\Delta\mathrm{pH}, \\
\frac{2.303\,R T}{F} &= \frac{2.303 \times 8.314 \times 310}{96{,}485} \approx 0.0615\;\mathrm{V} = 61.5\;\mathrm{mV}\text{ per pH unit at } 37\;^\circ\mathrm{C}.
\end{aligned}
$$

**Synthetic values:** with $\Delta\psi = 150\;\mathrm{mV}$ and $\Delta\mathrm{pH} = 0.75$, the proton-motive force and free energy released per mole of returning protons are

$$
\begin{aligned}
\Delta p &= 150\;\mathrm{mV} + (61.5\;\mathrm{mV})(0.75) = 150 + 46.1 = 196\;\mathrm{mV} = 0.196\;\mathrm{V}, \\
\Delta G_{\mathrm{H}^+} &= F\,\Delta p = 96.485\;\mathrm{kJ/(V\cdot mol)} \times 0.196\;\mathrm{V} = 18.9\;\mathrm{kJ/mol\ H}^+.
\end{aligned}
$$

The electrical part ($\Delta\psi = 150\;\mathrm{mV}$) supplies about three quarters ($76.5\%$) of the total gradient, and each mole of protons returning down this gradient releases **$18.9\;\mathrm{kJ}$ per mole of protons**.

## How many protons does an ATP cost?

Making $\mathrm{ATP}$ in the cell requires a free-energy input of $\Delta G_{\mathrm{ATP}} \approx 51.4\;\mathrm{kJ/mol}$ (the actual $\Delta G$ of the free-energy lesson, not the standard value). Comparing the thermodynamic lower bound against a realistic mechanistic stoichiometry ($n_{\mathrm{H}^+,\mathrm{actual}} = 4\;\mathrm{H}^+/\mathrm{ATP}$, reflecting the rotating $c$-ring plus $\sim 1\;\mathrm{H}^+$ for $\mathrm{P_i}$ symport and $\mathrm{ATP}/\mathrm{ADP}$ exchange):

$$
\begin{aligned}
n_{\mathrm{H}^+,\min} &= \frac{\Delta G_{\mathrm{ATP}}}{F\,\Delta p} = \frac{51.4\;\mathrm{kJ/mol}}{18.9\;\mathrm{kJ/mol\ H}^+} = 2.72\;\mathrm{H}^+/\mathrm{ATP}, \\
\eta_{\mathrm{synth}} &= \frac{\Delta G_{\mathrm{ATP}}}{n_{\mathrm{H}^+,\mathrm{actual}}\,F\,\Delta p} = \frac{51.4}{4 \times 18.9} = \frac{51.4}{75.6} = 0.680 \;(68\%).
\end{aligned}
$$

The minimum is **$2.72$ protons per $\mathrm{ATP}$**, while a commonly used mechanistic stoichiometry of $4\;\mathrm{H}^+/\mathrm{ATP}$ corresponds to $68\%$ thermodynamic efficiency, with the remaining $32\%$ dissipated as heat. Papers differ in the exact stoichiometry, so $\mathrm{ATP}$ yields are best reported with the assumption used.

## From electrons to ATP

Electrons from $\mathrm{NADH}$ enter at Complex I and pass three proton-pumping complexes, moving about $10\;\mathrm{H}^+$ per $\mathrm{NADH}$. Electrons from $\mathrm{FADH}_2$ enter at Complex II and bypass the first pump, moving about $6\;\mathrm{H}^+$. At $4\;\mathrm{H}^+/\mathrm{ATP}$, complete oxidation of one glucose ($\mathrm{C_6H_{12}O_6} + 6\,\mathrm{O}_2 \to 6\,\mathrm{CO}_2 + 6\,\mathrm{H_2O}$) produces $4\;\mathrm{ATP}$ by substrate-level phosphorylation ($2$ in glycolysis, $2$ in the citric acid cycle), $10\;\mathrm{NADH}$, and $2\;\mathrm{FADH}_2$:

$$
\begin{aligned}
Y_{\mathrm{NADH}} &= \frac{10\;\mathrm{H}^+}{4\;\mathrm{H}^+/\mathrm{ATP}} = 2.5\;\mathrm{ATP/NADH}, \qquad Y_{\mathrm{FADH}_2} = \frac{6\;\mathrm{H}^+}{4\;\mathrm{H}^+/\mathrm{ATP}} = 1.5\;\mathrm{ATP/FADH}_2, \\
Y_{\mathrm{glc}} &= 4_{\mathrm{SLP}} + 10(2.5) + 2(1.5) = 4 + 25 + 3 = 32\;\mathrm{ATP/glucose}, \\
\frac{\mathrm{ATP}}{\mathrm{O}_2} &= \frac{32}{6} \approx 5.3\;\mathrm{ATP/O}_2, \qquad \mathrm{P/O} = \frac{32}{12} = 2.67\;\mathrm{ATP\ per\ O\ atom}.
\end{aligned}
$$

Shuttles that move cytosolic $\mathrm{NADH}$ electrons into the matrix (such as the glycerol-$3$-phosphate shuttle) can deliver them at the lower-yield ubiquinone entry point and reduce the total to about $30$, so values from $30$ to $32$ appear in the literature depending on shuttles, stoichiometry and accounting.

## Leak, uncoupling and respiratory control

Protons also return through the membrane without making $\mathrm{ATP}$ (**leak**), and chemical uncouplers carry protons across directly. If a fraction $f_{\mathrm{leak}}$ of the pumped proton flux bypasses $\mathrm{ATP}$ synthase while electron flow is held fixed, only the oxidative portion ($28\;\mathrm{ATP}$ out of $32$) scales down; substrate-level $\mathrm{ATP}$ ($4$) is unaffected:

$$
\begin{aligned}
Y_{\mathrm{ox}}(f_{\mathrm{leak}}) &= 28\,(1 - f_{\mathrm{leak}}), \qquad Y_{\mathrm{tot}}(f_{\mathrm{leak}}) = 4 + 28\,(1 - f_{\mathrm{leak}}), \\
f_{\mathrm{leak}} = 0.25: &\quad Y_{\mathrm{ox}} = 28(0.75) = 21, \qquad Y_{\mathrm{tot}} = 4 + 21 = 25\;\mathrm{ATP/glucose}.
\end{aligned}
$$

Respiration is also limited by $\mathrm{ADP}$ availability: when $\mathrm{ATP}$ demand is low the gradient builds up and slows electron flow (respiratory control), and when demand rises, $\mathrm{ADP}$ stimulates $\mathrm{ATP}$ synthase and oxygen use rises. Oxygen consumption measured in cells and isolated mitochondria with and without an $\mathrm{ATP}$-synthase inhibitor or an uncoupler therefore separates $\mathrm{ATP}$-linked respiration from leak and shows the maximal capacity.

## What oxygen uptake implies for ATP turnover

Oxygen consumption $\dot{V}_{\mathrm{O}_2}$ can be converted to an $\mathrm{ATP}$ production rate if the yield per $\mathrm{O}_2$ is specified. At rest, $\dot{V}_{\mathrm{O}_2} = 0.25\;\mathrm{L/min}$ at standard molar volume ($22.4\;\mathrm{L/mol}$) with $5.3\;\mathrm{ATP/O}_2$ and $M_{\mathrm{ATP}} = 507\;\mathrm{g/mol}$ implies

$$
\begin{aligned}
\dot{n}_{\mathrm{O}_2} &= \frac{0.25\;\mathrm{L/min}}{22.4\;\mathrm{L/mol}} \times 1000 = 11.2\;\mathrm{mmol\ O_2/min}, \\
\dot{n}_{\mathrm{ATP}} &= 11.2\;\mathrm{mmol\ O_2/min} \times 5.3\;\mathrm{ATP/O}_2 \approx 60\;\mathrm{mmol\ ATP/min} \approx 86\;\mathrm{mol\ ATP/day}, \\
\dot{m}_{\mathrm{ATP}} &= 86\;\mathrm{mol/day} \times 507\;\mathrm{g/mol} \approx 43\;\mathrm{kg\ ATP/day}.
\end{aligned}
$$

That daily turnover ($43\;\mathrm{kg/day}$) is far larger than the mass of $\mathrm{ATP}$ the body contains at one time (on the order of tens of grams; estimates vary), so the same small pool is remade every minute or two. The calculation assumes glucose as the only fuel and full coupling; fat and protein oxidation and leak change the yield per oxygen.

## Common mistakes

- Treating the standard $\mathrm{ATP}$ hydrolysis energy as the cell's cost of making $\mathrm{ATP}$.
- Adding the electrical and $\mathrm{pH}$ terms in different units, or using the wrong sign for $\Delta\mathrm{pH}$.
- Quoting one ATP-per-glucose number without the stoichiometry and shuttle assumptions behind it.
- Assuming that more oxygen consumption always means more $\mathrm{ATP}$: leak and uncouplers raise oxygen use while lowering $\mathrm{ATP}$ per oxygen.
- Forgetting that $\mathrm{ATP}$ made from glycolysis and from the citric acid cycle by substrate-level phosphorylation does not depend on the gradient.
- Reading an $\mathrm{ATP}$ turnover of tens of kilograms per day as a mass of $\mathrm{ATP}$ in the body.

## Worked example

**Problem.** A synthetic uncoupler causes $40\%$ of the proton flux to leak ($f_{\mathrm{leak}} = 0.40$). Assuming the same electron flow, how many $\mathrm{ATP}$ per glucose and per $\mathrm{O}_2$ result?

**Step 1–3: oxidative $\mathrm{ATP}$, total $\mathrm{ATP}$, and yield per $\mathrm{O}_2$.**

$$
\begin{aligned}
Y_{\mathrm{ox}} &= 28 \times (1 - 0.40) = 16.8\;\mathrm{ATP/glucose}, \\
Y_{\mathrm{tot}} &= 4 + 16.8 = 20.8\;\mathrm{ATP/glucose}, \\
\frac{\mathrm{ATP}}{\mathrm{O}_2} &= \frac{20.8}{6} \approx 3.5\;\mathrm{ATP/O}_2 \qquad (\text{vs. } 5.3\;\mathrm{ATP/O}_2\text{ coupled}), \\
\text{Fractional loss} &= \frac{32 - 20.8}{32} = \frac{11.2}{32} = 0.35 \;(35\%\text{ less ATP per glucose}).
\end{aligned}
$$

**Step 4: reading the result.** The cell uses the same oxygen but makes about $35\%$ less $\mathrm{ATP}$ from each glucose. To meet an unchanged $\mathrm{ATP}$ demand it would have to burn more glucose and oxygen, with the lost energy released as heat.

## Limits of this lesson

All values are typical and rounded. Protons per $\mathrm{ATP}$, protons pumped per electron pair and the $\mathrm{ATP}$-per-glucose range vary between sources and cell types. $\Delta\psi$ and $\Delta\mathrm{pH}$ are not measured simply in living cells, and the whole-body estimate ignores fuel mixture and leak. The lesson explains reasoning about bioenergetics and gives no laboratory protocol.
