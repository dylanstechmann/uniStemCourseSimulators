# The Bohr effect, 2,3-BPG allostery and carbon dioxide transport

In the [binding equilibria lesson](07-binding-equilibria-and-cooperativity.md), one sentence noted that lower $\mathrm{pH}$, higher $\mathrm{CO}_2$, and $2,3$-bisphosphoglycerate ($2,3\text{-BPG}$) shift hemoglobin's $P_{50}$ to the right, and [Lesson 35](35-allosteric-models-and-hemoglobin-cooperativity.md) established the quaternary $T \rightleftharpoons R$ switch and heterotropic $L_{\mathrm{eff}}$ scaling. This lesson supplies the quantitative chemistry behind those heterotropic effects and closes the reciprocal $\mathrm{O}_2$–$\mathrm{CO}_2$–$\mathrm{H}^+$ transport ledger between metabolically active tissue and the lungs: how protonation of $T$-state salt bridges creates the **Bohr effect**, how **2,3-BPG** binds the central cavity of deoxyhemoglobin ($T$) to set $P_{50}$ (and why fetal hemoglobin differs), and how blood partitions $\mathrm{CO}_2$ among dissolved gas, **carbaminohemoglobin**, and **carbonic-anhydrase**-generated bicarbonate exported via the **Hamburger chloride shift**. Every constant, concentration and blood-gas ledger below is synthetic or textbook-level.

Both curriculum comparators in the scope crosswalk teach this sequence immediately after cooperativity: [MIT OCW 7.05 General Biochemistry (Spring 2020) readings](https://ocw.mit.edu/courses/7-05-general-biochemistry-spring-2020/pages/readings/) (session 7 on the Bohr effect and $\mathrm{O}_2$, $\mathrm{H}^+$, and $\mathrm{CO}_2$ transport) and the [University of Guelph BIOC*3560 outline (Winter 2023)](https://www.uoguelph.ca/mcb/system/files/BIOC3560_W23_SG_Final_0.pdf) (Part A on oxygen-binding proteins), alongside the link-only [RCSB PDB-101 Hemoglobin overview](https://pdb101.rcsb.org/motm/41) and [OpenStax Anatomy and Physiology 2e Section 22.5 Transport of Gases](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-5-transport-of-gases). These sources are link-only scope comparators and references; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Quantify the Bohr effect by computing how pH changes the protonation of T-state stabilizing groups (such as His146 beta), the Bohr coefficient, P_50 and O_2 unloading.
2. Model 2,3-bisphosphoglycerate (2,3-BPG) as a T-state-selective heterotropic effector that shifts the apparent allosteric constant L_eff and oxygen unloading without altering intrinsic R/T site affinities.
3. Partition blood CO_2 transport across dissolved CO_2, N-terminal carbaminohemoglobin and carbonic-anhydrase-catalyzed bicarbonate with the Hamburger chloride shift.

## Thermodynamic linkage and the Bohr effect

The **Bohr effect** is the decrease in hemoglobin's oxygen affinity (higher $P_{50}$, rightward curve shift) as $\mathrm{pH}$ falls or $P_{\mathrm{CO}_2}$ rises. By thermodynamic reciprocity—often called the **Haldane effect** when viewed from the perspective of $\mathrm{CO}_2$ and $\mathrm{H}^+$ binding—if $\mathrm{H}^+$ stabilizes the low-affinity $T$ state, then $\mathrm{O}_2$ binding (shifting $T \to R$) must lower the $\mathrm{p}K_a$ of those $T$-stabilizing groups and release protons:

$$
\mathrm{Hb}(\mathrm{H}^+)_x + 4\,\mathrm{O}_2 \rightleftharpoons \mathrm{Hb}(\mathrm{O}_2)_4 + x\,\mathrm{H}^+.
$$

Structurally, a major contributor in adult hemoglobin ($\alpha_2\beta_2$) is the C-terminal **$\mathrm{His146}\beta$** residue. In the $T$ state, $\mathrm{His146}\beta$ sits adjacent to the negatively charged carboxylate of **$\mathrm{Asp94}\beta$** within the same $\beta$ subunit, while its terminal $\alpha$-carboxylate forms an intersubunit salt bridge with $\mathrm{Lys40}\alpha$. This local electrostatic stabilization favors the positively charged imidazolium form ($\mathrm{His146}\beta\text{-H}^+$), raising its $\mathrm{p}K_a$ to roughly $8.0$ in the $T$ state. In the $R$ state, the quaternary rotation breaks the $\mathrm{His146}\beta$–$\mathrm{Asp94}\beta$ salt bridge, exposing $\mathrm{His146}\beta$ to solvent and dropping its $\mathrm{p}K_a$ back to $\approx 6.5$.

From the [amino-acid charge lesson](08-amino-acids-charge-and-isoelectric-points.md), the protonated fraction of a basic group is $f_{\mathrm{BH}^+} = 1/(1 + 10^{\mathrm{pH} - \mathrm{p}K_a})$. Evaluating $\mathrm{His146}\beta$ with synthetic $\mathrm{p}K_{a,T} = 8.0$ and $\mathrm{p}K_{a,R} = 6.5$ at $\mathrm{pH}\;7.40$ (and $T$-state protonation at tissue $\mathrm{pH}\;7.20$):

$$
\begin{aligned}
f_T(\mathrm{pH}\;7.40) &= \frac{1}{1 + 10^{7.40 - 8.0}} = \frac{1}{1 + 10^{-0.6}} = 0.7992, \\
f_R(\mathrm{pH}\;7.40) &= \frac{1}{1 + 10^{7.40 - 6.5}} = \frac{1}{1 + 10^{0.9}} = 0.1118, \\
\Delta n_{\mathrm{H}^+,\;\text{per }\beta} &= f_T - f_R = 0.7992 - 0.1118 = 0.6874\;\mathrm{H}^+, \\
\Delta n_{\mathrm{H}^+,\;\text{tetramer (2 }\beta\text{)}} &= 2 \times 0.6874 = 1.375\;\mathrm{H}^+, \qquad f_T(\mathrm{pH}\;7.20) = \frac{1}{1 + 10^{-0.8}} = 0.8632.
\end{aligned}
$$

Other Bohr groups make up the remainder of the $\approx 2.0\text{--}2.4$ protons released per tetramer at $\mathrm{pH}\;7.40$. Conversely, when metabolically active tissue generates lactic acid and $\mathrm{CO}_2$, $\mathrm{pH}$ drops (say to $7.20$), increasing $f_T$ to $0.8632$ and selectively stabilizing the $T$ state.

Macroscopically, the $\mathrm{pH}$ dependence of oxygen affinity is summarized by the **Bohr coefficient** $\Phi_B$ (negative, $\approx -0.45$ to $-0.50$, because lower $\mathrm{pH}$ raises $P_{50}$):

$$
\begin{aligned}
\Phi_B &= \frac{\Delta \log_{10} P_{50}}{\Delta\mathrm{pH}} \approx -\frac{\Delta n_{\mathrm{H}^+}}{4} < 0, \\
P_{50,2} &= P_{50,1}\, 10^{\Phi_B (\mathrm{pH}_2 - \mathrm{pH}_1)}.
\end{aligned}
$$

## 2,3-Bisphosphoglycerate allostery

Inside erythrocytes, **$2,3$-bisphosphoglycerate ($2,3\text{-BPG}$)** is maintained at millimolar concentration ($\approx 4\text{--}5\;\mathrm{mM}$, roughly equimolar with hemoglobin tetramers). Carrying five negative charges at physiological $\mathrm{pH}$ (on its carboxylate and two phosphate groups), $2,3\text{-BPG}$ binds with $1:1$ stoichiometry inside the **positively charged central cavity** between the two $\beta$ chains of the **$T$ state**, making electrostatic contacts with $\mathrm{His2}\beta$, $\mathrm{Lys82}\beta$, and $\mathrm{His143}\beta$ (plus the N-terminal $\alpha$-amino groups). When hemoglobin shifts to the $R$ state, the $\beta$ subunits move closer together, narrowing the central cavity and physically expelling $2,3\text{-BPG}$.

In the MWC framework of [Lesson 35](35-allosteric-models-and-hemoglobin-cooperativity.md), $2,3\text{-BPG}$ acts as an ideal **$T$-exclusive heterotropic inhibitor** with $m = 1$ binding site per tetramer:

$$
L_{\mathrm{eff}} = L_0 \left(1 + \frac{[\mathrm{BPG}]}{K_{\mathrm{BPG},T}}\right), \qquad \Delta\Delta G_{T\text{-stab}} = -R T \ln\!\left(1 + \frac{[\mathrm{BPG}]}{K_{\mathrm{BPG},T}}\right).
$$

Because $2,3\text{-BPG}$ binds only to the central $T$ cavity and not to the heme iron, it raises $L_{\mathrm{eff}}$ by two orders of magnitude without altering the intrinsic heme affinities $K_R$ or $K_T$. Stripped adult hemoglobin (free of $2,3\text{-BPG}$) has such a small $P_{50}$ ($\approx 1\text{--}2\;\mathrm{mmHg}$, close to $R$-like behavior) that it would load well in the lungs but unload almost nothing in resting tissues; physiological $2,3\text{-BPG}$ shifts $P_{50}$ rightward into the $\approx 26\;\mathrm{mmHg}$ window where unloading is steep.

This cavity geometry also explains the biochemical difference between adult hemoglobin (**$\mathrm{HbA}$**, $\alpha_2\beta_2$) and fetal hemoglobin (**$\mathrm{HbF}$**, $\alpha_2\gamma_2$). In the $\gamma$ subunit of $\mathrm{HbF}$, the positively charged **$\mathrm{His143}\beta$** is replaced by neutral **$\mathrm{Ser143}\gamma$**, removing two positive charges from the central cavity. Consequently, $2,3\text{-BPG}$ binds much more weakly to $\mathrm{HbF}$ ($K_{\mathrm{BPG},T}$ is larger), $L_{\mathrm{eff}}$ increases less than in $\mathrm{HbA}$, and $\mathrm{HbF}$ retains a lower $P_{50}$ (left-shifted curve) in the presence of $2,3\text{-BPG}$, establishing a favorable thermodynamic gradient for $\mathrm{O}_2$ transfer from maternal $\mathrm{HbA}$ to fetal $\mathrm{HbF}$ across the placenta.

## Carbon dioxide transport, carbamates and the Hamburger chloride shift

Active tissues produce $\mathrm{CO}_2$ that must travel in venous blood back to the lungs. Blood transports that added $\mathrm{CO}_2$ in three coupled chemical pools, governed by Henry's law, reversible N-terminal carbamate formation, carbonic anhydrase hydration, and electroneutral $1:1$ Band 3 ($\mathrm{AE1}$) antiport:

$$
\begin{aligned}
\text{1. Dissolved }\mathrm{CO}_2\;(\approx 5\text{--}10\%): &\quad [\mathrm{CO}_2]_{\mathrm{diss}} = k_H\,P_{\mathrm{CO}_2}, \\
\text{2. Carbaminohemoglobin }(\approx 10\text{--}20\%): &\quad \mathrm{R\text{-}NH}_2 + \mathrm{CO}_2 \rightleftharpoons \mathrm{R\text{-}NH\text{-}COO}^- + \mathrm{H}^+, \\
\text{3. Bicarbonate }(\approx 70\text{--}85\%): &\quad \mathrm{CO}_2 + \mathrm{H_2O} \xrightarrow{\text{carbonic anhydrase}} \mathrm{H_2CO_3} \rightleftharpoons \mathrm{H}^+ + \mathrm{HCO}_3^-, \\
\text{4. Band 3 (AE1) chloride shift:} &\quad \mathrm{HCO}_{3,\;\mathrm{RBC}}^- + \mathrm{Cl}_{\mathrm{plasma}}^- \xrightleftharpoons{1:1\text{ antiport}} \mathrm{HCO}_{3,\;\mathrm{plasma}}^- + \mathrm{Cl}_{\mathrm{RBC}}^-.
\end{aligned}
$$

- **Carbaminohemoglobin** forms at unprotonated **N-terminal $\alpha$-amino groups** ($\mathrm{p}K_a \approx 7.8$, leaving a substantial neutral $-\mathrm{NH}_2$ fraction at $\mathrm{pH}\;7.4$), not on lysine $\varepsilon$-amino groups ($\mathrm{p}K_a \approx 10.5$, overwhelmingly protonated) or side-chain carboxylates. Deoxyhemoglobin ($T$ state) binds $\mathrm{CO}_2$ as carbamate more readily than oxyhemoglobin ($R$ state) because the negatively charged carbamate forms additional stabilizing salt bridges in $T$, further shifting the curve right and releasing an $\mathrm{H}^+$ ion that augments the Bohr effect.
- **Intracellular buffering (Haldane coupling)**: As hemoglobin unloads $\mathrm{O}_2$ and shifts $R \to T$, the rising $\mathrm{p}K_a$ of $\mathrm{His146}\beta$ and partner Bohr groups absorbs the $\mathrm{H}^+$ released by carbonic anhydrase without a large drop in red-cell $\mathrm{pH}$.
- **Hamburger chloride shift (Band 3 / $\mathrm{AE1}$)**: Most of the newly formed $\mathrm{HCO}_3^-$ exits the erythrocyte into blood plasma in an **electroneutral $1:1$ exchange** for extracellular **$\mathrm{Cl}^-$** entering the cell, preventing product accumulation from halting carbonic anhydrase while keeping net transmembrane charge movement zero. In pulmonary capillaries, where $P_{\mathrm{O}_2}$ is high and $P_{\mathrm{CO}_2}$ is low, $\mathrm{O}_2$ binding releases Bohr protons, $\mathrm{Cl}^-$ exits, $\mathrm{HCO}_3^-$ re-enters via Band 3, and carbonic anhydrase dehydrates $\mathrm{H_2CO_3}$ back to $\mathrm{CO}_2$ for exhalation.

## Worked example

**Problem.** Use the following synthetic parameters for an adult-like hemoglobin model: $\mathrm{His146}\beta$ has $\mathrm{p}K_{a,T} = 8.0$ and $\mathrm{p}K_{a,R} = 6.5$; Bohr coefficient $\Phi_B = -0.48$; at lung conditions ($\mathrm{pH} = 7.40$, $P_{\mathrm{O}_2} = 100\;\mathrm{mmHg}$) $P_{50} = 26.0\;\mathrm{mmHg}$ with Hill $n = 2.8$; intrinsic MWC $L_0 = 250$ and $K_{\mathrm{BPG},T} = 0.050\;\mathrm{mM}$. (a) Find $P_{50}$ at an active-tissue $\mathrm{pH} = 7.20$ and compare unloading at $P_{\mathrm{O}_2} = 30.0\;\mathrm{mmHg}$ with and without the Bohr $\mathrm{pH}$ drop. (b) Compute $L_{\mathrm{eff}}$ at $[\mathrm{BPG}] = 4.95\;\mathrm{mM}$. (c) If total blood $\mathrm{CO}_2$ increases by $2.00\;\mathrm{mmol/L}$ across the capillary bed ($0.14\;\mathrm{mmol/L}$ dissolved, $0.26\;\mathrm{mmol/L}$ carbamino, remainder $\mathrm{HCO}_3^-$) and $75\%$ of the $\mathrm{HCO}_3^-$ moves into plasma via Band 3, how much $\mathrm{Cl}^-$ enters erythrocytes per liter of blood?

**Step 1 & 2: Bohr $P_{50}$ shift ($\Delta\mathrm{pH} = 7.20 - 7.40 = -0.20$) and Hill unloading gain.**

$$
\begin{aligned}
P_{50}(\mathrm{pH}\;7.20) &= 26.0 \times 10^{(-0.48)(-0.20)} = 26.0 \times 10^{0.096} = 32.43\;\mathrm{mmHg}, \\
Y_{\mathrm{lung}}\;(100,\;26.0) &= \frac{100^{2.8}}{26.0^{2.8} + 100^{2.8}} = 0.9775 \;(97.75\%), \\
Y_{\mathrm{tissue,\;7.4}}\;(30.0,\;26.0) &= \frac{30.0^{2.8}}{26.0^{2.8} + 30.0^{2.8}} = 0.5989 \;(59.89\%) \implies \Delta Y_{7.4} = 97.75\% - 59.89\% = 37.87\%, \\
Y_{\mathrm{tissue,\;7.2}}\;(30.0,\;32.43) &= \frac{30.0^{2.8}}{32.43^{2.8} + 30.0^{2.8}} = 0.4457 \;(44.57\%) \implies \Delta Y_{7.2} = 97.75\% - 44.57\% = 53.19\%, \\
\text{Bohr unloading gain:} &\quad 53.19\% - 37.87\% = +15.3\;\text{percentage points}.
\end{aligned}
$$

Without the $\mathrm{pH}$ shift, unloading is 37.87%; with the Bohr shift to $P_{50} = 32.43\;\mathrm{mmHg}$, unloading rises to 53.19%.

**Step 3 & 4: $2,3$-BPG linkage and $\mathrm{CO}_2$/Band 3 chloride partition.**

$$
\begin{aligned}
L_{\mathrm{eff}} &= 250 \left(1 + \frac{4.95}{0.050}\right) = 250 \times 100 = 25{,}000, \\
\Delta[\mathrm{HCO}_3^-] &= 2.00 - 0.14 - 0.26 = 1.60\;\mathrm{mmol/L} \quad (80.0\%\text{ of added }\mathrm{CO}_2), \\
\Delta[\mathrm{Cl}^-]_{\mathrm{imported}} &= 0.75 \times 1.60 = 1.20\;\mathrm{mmol/L}.
\end{aligned}
$$

Because $75\%$ of the newly generated bicarbonate is exported $1:1$ in exchange for $\mathrm{Cl}^-$, erythrocytes import $1.20\;\mathrm{mmol/L}$ of $\mathrm{Cl}^-$ per liter of blood.

## Common mistakes and checks

- Getting the sign of the Bohr coefficient backwards: lower $\mathrm{pH}$ ($\Delta\mathrm{pH} < 0$) raises $P_{50}$ ($\Delta\log_{10} P_{50} > 0$), so $\Phi_B < 0$.
- Placing $2,3$-BPG at the heme iron or using exponent $n = 4$ in $L_{\mathrm{eff}}$; only **one** $2,3$-BPG molecule binds per tetramer in the central $\beta$-subunit cavity, so the exponent is $1$.
- Claiming that $\mathrm{HbF}$ binds $\mathrm{O}_2$ tighter *at the heme site*; stripped $\mathrm{HbF}$ and stripped $\mathrm{HbA}$ have similar intrinsic heme affinities, and $\mathrm{HbF}$'s higher affinity in blood arises from weaker $2,3$-BPG binding due to $\mathrm{His143}\beta \to \mathrm{Ser143}\gamma$.
- Attributing carbamate formation to amino-acid side-chain carboxylates or attributing bicarbonate export to passive channel leakage without $\mathrm{Cl}^-$ exchange; Band 3 performs electroneutral $1:1$ $\mathrm{HCO}_3^-/\mathrm{Cl}^-$ antiport.
- Confusing the direction of the chloride shift: in **tissue** capillaries $\mathrm{HCO}_3^-$ leaves erythrocytes and $\mathrm{Cl}^-$ enters; in **pulmonary** capillaries $\mathrm{HCO}_3^-$ enters and $\mathrm{Cl}^-$ leaves.

A check: in active tissues, both $\mathrm{H}^+$ and $\mathrm{CO}_2$ reinforce unloading of $\mathrm{O}_2$ (Bohr), while $\mathrm{O}_2$ unloading reinforces uptake of $\mathrm{H}^+$ and $\mathrm{CO}_2$ (Haldane).

## Limits of this lesson

All $\mathrm{p}K_a$ values, Bohr coefficients, allosteric constants, $\mathrm{BPG}$ levels, and blood-gas partitions are synthetic teaching parameters. Real hemoglobin exhibits multiple coupled Bohr residues beyond $\mathrm{His146}\beta$, temperature sensitivity, and plasma–erythrocyte Gibbs–Donnan and water-shift adjustments omitted here. Nothing here describes a drug, a dose or a treatment, and the lesson gives no laboratory protocol or medical advice. Original instruction has substantial AI assistance and uses link-only scope comparators and references without copied source text. The course remains partial, unreviewed and formative-only.
