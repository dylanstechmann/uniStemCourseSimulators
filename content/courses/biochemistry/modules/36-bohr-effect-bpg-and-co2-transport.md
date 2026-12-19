# The Bohr effect, 2,3-BPG allostery and carbon dioxide transport

In the [binding equilibria lesson](07-binding-equilibria-and-cooperativity.md), one sentence noted that lower pH, higher $\text{CO}_2$, and 2,3-bisphosphoglycerate (2,3-BPG) shift hemoglobin's $P_{50}$ to the right, and [Lesson 35](35-allosteric-models-and-hemoglobin-cooperativity.md) established the quaternary $T \rightleftharpoons R$ switch and heterotropic $L_{\text{eff}}$ scaling. This lesson supplies the quantitative chemistry behind those heterotropic effects and closes the reciprocal $\text{O}_2$–$\text{CO}_2$–$\text{H}^+$ transport ledger between metabolically active tissue and the lungs: how protonation of $T$-state salt bridges creates the **Bohr effect**, how **2,3-BPG** binds the central cavity of deoxyhemoglobin ($T$) to set $P_{50}$ (and why fetal hemoglobin differs), and how blood partitions $\text{CO}_2$ among dissolved gas, **carbaminohemoglobin**, and **carbonic-anhydrase**-generated bicarbonate exported via the **Hamburger chloride shift**. Every constant, concentration and blood-gas ledger below is synthetic or textbook-level.

Both curriculum comparators in the scope crosswalk teach this sequence immediately after cooperativity: [MIT OCW 7.05 General Biochemistry (Spring 2020) readings](https://ocw.mit.edu/courses/7-05-general-biochemistry-spring-2020/pages/readings/) (session 7 on the Bohr effect and $\text{O}_2$, $\text{H}^+$, and $\text{CO}_2$ transport) and the [University of Guelph BIOC*3560 outline (Winter 2023)](https://www.uoguelph.ca/mcb/system/files/BIOC3560_W23_SG_Final_0.pdf) (Part A on oxygen-binding proteins), alongside the link-only [RCSB PDB-101 Hemoglobin overview](https://pdb101.rcsb.org/motm/41) and [OpenStax Anatomy and Physiology 2e Section 22.5 Transport of Gases](https://openstax.org/books/anatomy-and-physiology-2e/pages/22-5-transport-of-gases). These sources are link-only scope comparators and references; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Quantify the Bohr effect by computing how pH changes the protonation of T-state stabilizing groups (such as His146 beta), the Bohr coefficient, P_50 and O_2 unloading.
2. Model 2,3-bisphosphoglycerate (2,3-BPG) as a T-state-selective heterotropic effector that shifts the apparent allosteric constant L_eff and oxygen unloading without altering intrinsic R/T site affinities.
3. Partition blood CO_2 transport across dissolved CO_2, N-terminal carbaminohemoglobin and carbonic-anhydrase-catalyzed bicarbonate with the Hamburger chloride shift.

## Thermodynamic linkage and the Bohr effect

The **Bohr effect** is the decrease in hemoglobin's oxygen affinity (higher $P_{50}$, rightward curve shift) as pH falls or $P_{\text{CO}_2}$ rises. By thermodynamic reciprocity—often called the **Haldane effect** when viewed from the perspective of $\text{CO}_2$ and $\text{H}^+$ binding—if $\text{H}^+$ stabilizes the low-affinity $T$ state, then $\text{O}_2$ binding (shifting $T \to R$) must lower the $\text{p}K_a$ of those $T$-stabilizing groups and release protons:

\[
\text{Hb}(\text{H}^+)_x + 4\,\text{O}_2 \rightleftharpoons \text{Hb}(\text{O}_2)_4 + x\,\text{H}^+.
\]

Structurally, a major contributor in adult hemoglobin ($\alpha_2\beta_2$) is the C-terminal **$\text{His146}\beta$** residue. In the $T$ state, $\text{His146}\beta$ sits adjacent to the negatively charged carboxylate of **$\text{Asp94}\beta$** within the same $\beta$ subunit, while its terminal $\alpha$-carboxylate forms an intersubunit salt bridge with $\text{Lys40}\alpha$. This local electrostatic stabilization favors the positively charged imidazolium form ($\text{His146}\beta\text{-H}^+$), raising its $\text{p}K_a$ to roughly $8.0$ in the $T$ state. In the $R$ state, the quaternary rotation breaks the $\text{His146}\beta$–$\text{Asp94}\beta$ salt bridge, exposing $\text{His146}\beta$ to solvent and dropping its $\text{p}K_a$ back to ~$6.5$.

From the [amino-acid charge lesson](08-amino-acids-charge-and-isoelectric-points.md), the protonated fraction of a basic group is $f_{BH^+} = 1 / (1 + 10^{\text{pH} - \text{p}K_a})$. At pH $7.40$ with synthetic $\text{p}K_{a,T} = 8.0$ and $\text{p}K_{a,R} = 6.5$:
- In $T$: $f_T = 1 / (1 + 10^{7.40 - 8.0}) = 1 / (1 + 10^{-0.6}) = 0.7992$.
- In $R$: $f_R = 1 / (1 + 10^{7.40 - 6.5}) = 1 / (1 + 10^{0.9}) = 0.1118$.

Switching one $\beta$ chain from $T$ to $R$ at constant pH $7.40$ therefore releases $0.7992 - 0.1118 = 0.6874\text{ H}^+$, or $2 \times 0.6874 = 1.375\text{ H}^+$ per tetramer from $\text{His146}\beta$ alone (other Bohr groups make up the remainder of the ~2.0–2.4 protons released per tetramer at pH 7.4). Conversely, when metabolically active tissue generates lactic acid and $\text{CO}_2$, pH drops (say to $7.20$), increasing $f_T$ to $0.8632$ and selectively stabilizing the $T$ state.

Macroscopically, the pH dependence of oxygen affinity is summarized by the **Bohr coefficient**,

\[
\Phi_B = \frac{\Delta \log_{10} P_{50}}{\Delta \text{pH}},
\]

which is negative ($\approx -0.45$ to $-0.50$ under standard synthetic conditions) because lower pH ($\Delta\text{pH} < 0$) raises $\log_{10} P_{50}$ ($\Delta\log_{10} P_{50} > 0$). Thus, given $\Phi_B$ and $P_{50,1}$ at $\text{pH}_1$, the shifted $P_{50,2}$ at $\text{pH}_2$ is

\[
P_{50,2} = P_{50,1}\, 10^{\Phi_B (\text{pH}_2 - \text{pH}_1)}.
\]

## 2,3-Bisphosphoglycerate allostery

Inside erythrocytes, **2,3-bisphosphoglycerate (2,3-BPG)** is maintained at millimolar concentration (~4–5 mM, roughly equimolar with hemoglobin tetramers). Carrying five negative charges at physiological pH (on its carboxylate and two phosphate groups), 2,3-BPG binds with 1:1 stoichiometry inside the **positively charged central cavity** between the two $\beta$ chains of the **$T$ state**, making electrostatic contacts with $\text{His2}\beta$, $\text{Lys82}\beta$, and $\text{His143}\beta$ (plus the N-terminal $\alpha$-amino groups). When hemoglobin shifts to the $R$ state, the $\beta$ subunits move closer together, narrowing the central cavity and physically expelling 2,3-BPG.

In the MWC framework of [Lesson 35](35-allosteric-models-and-hemoglobin-cooperativity.md), 2,3-BPG acts as an ideal **$T$-exclusive heterotropic inhibitor** with $m = 1$ binding site per tetramer:

\[
L_{\text{eff}} = L_0 \left(1 + \frac{[\text{BPG}]}{K_{\text{BPG},T}}\right).
\]

Because 2,3-BPG binds only to the central $T$ cavity and not to the heme iron, it raises $L_{\text{eff}}$ by two orders of magnitude without altering the intrinsic heme affinities $K_R$ or $K_T$. Stripped adult hemoglobin (free of 2,3-BPG) has such a small $P_{50}$ (~1–2 mmHg, close to $R$-like behavior) that it would load well in the lungs but unload almost nothing in resting tissues; physiological 2,3-BPG shifts $P_{50}$ rightward into the ~26 mmHg window where unloading is steep.

This cavity geometry also explains the biochemical difference between adult hemoglobin (**HbA**, $\alpha_2\beta_2$) and fetal hemoglobin (**HbF**, $\alpha_2\gamma_2$). In the $\gamma$ subunit of HbF, the positively charged **$\text{His143}\beta$** is replaced by neutral **$\text{Ser143}\gamma$**, removing two positive charges from the central cavity. Consequently, 2,3-BPG binds much more weakly to HbF ($K_{\text{BPG},T}$ is larger), $L_{\text{eff}}$ increases less than in HbA, and HbF retains a lower $P_{50}$ (left-shifted curve) in the presence of 2,3-BPG, establishing a favorable thermodynamic gradient for $\text{O}_2$ transfer from maternal HbA to fetal HbF across the placenta.

## Carbon dioxide transport, carbamates and the Hamburger chloride shift

Active tissues produce $\text{CO}_2$ that must travel in venous blood back to the lungs. Blood transports that added $\text{CO}_2$ in three chemical forms, whose relative proportions depend on hemoglobin oxygenation and red-cell anion exchange:

1. **Physically dissolved $\text{CO}_2$ (~5–10%)**: Obeys Henry's law, $[\text{CO}_2]_{\text{diss}} = k_H P_{\text{CO}_2}$.
2. **Carbaminohemoglobin (~10–20%)**: Unprotonated **N-terminal $\alpha$-amino groups** of the globin chains react reversibly with $\text{CO}_2$ to form a negatively charged **carbamate** plus a proton:
   \[
   \text{R-NH}_2 + \text{CO}_2 \rightleftharpoons \text{R-NH-COO}^- + \text{H}^+.
   \]
   Deoxyhemoglobin ($T$ state) binds $\text{CO}_2$ as carbamate more readily than oxyhemoglobin ($R$ state) because the negatively charged carbamate forms additional stabilizing salt bridges in the $T$ conformation, further shifting the curve right and releasing an $\text{H}^+$ ion that augments the Bohr effect. Note that carbamates form at **N-terminal $\alpha$-amino groups** (whose $\text{p}K_a \approx 7.8$ leaves a substantial neutral $-\text{NH}_2$ fraction at pH 7.4), not on lysine $\varepsilon$-amino groups ($\text{p}K_a \approx 10.5$, overwhelmingly protonated) or side-chain carboxylates.
3. **Bicarbonate $\text{HCO}_3^-$ (~70–85%)**: Inside erythrocytes, **carbonic anhydrase** rapidly hydrates $\text{CO}_2$ to carbonic acid, which dissociates into $\text{H}^+$ and $\text{HCO}_3^-$:
   \[
   \text{CO}_2 + \text{H}_2\text{O} \xrightarrow{\text{carbonic anhydrase}} \text{H}_2\text{CO}_3 \rightleftharpoons \text{H}^+ + \text{HCO}_3^-.
   \]
   Two coupled steps keep this reaction moving forward in tissue capillaries:
   - **Intracellular buffering (Haldane coupling)**: As hemoglobin unloads $\text{O}_2$ and shifts $R \to T$, the rising $\text{p}K_a$ of $\text{His146}\beta$ and partner Bohr groups absorbs the $\text{H}^+$ released by carbonic anhydrase without a large drop in red-cell pH.
   - **Hamburger chloride shift (Band 3 / AE1)**: Most of the newly formed $\text{HCO}_3^-$ exits the erythrocyte into blood plasma through the **Band 3** (anion exchanger 1, AE1) antiporter in an **electroneutral 1:1 exchange** for extracellular **$\text{Cl}^-$** entering the cell. Exporting $\text{HCO}_3^-$ prevents product accumulation from halting carbonic anhydrase while keeping net transmembrane charge movement zero. In the pulmonary capillaries, where $P_{\text{O}_2}$ is high and $P_{\text{CO}_2}$ is low, $\text{O}_2$ binding releases Bohr protons, $\text{Cl}^-$ exits, $\text{HCO}_3^-$ re-enters via Band 3, and carbonic anhydrase dehydrates $\text{H}_2\text{CO}_3$ back to $\text{CO}_2$ for exhalation.

## Worked example

**Problem.** Use the following synthetic parameters for an adult-like hemoglobin model: $\text{His146}\beta$ has $\text{p}K_{a,T} = 8.0$ and $\text{p}K_{a,R} = 6.5$; Bohr coefficient $\Phi_B = -0.48$; at lung conditions ($\text{pH} = 7.40$, $P_{\text{O}_2} = 100\text{ mmHg}$) $P_{50} = 26.0\text{ mmHg}$ with Hill $n = 2.8$; intrinsic MWC $L_0 = 250$ and $K_{\text{BPG},T} = 0.050\text{ mM}$. (a) Find $P_{50}$ at an active-tissue $\text{pH} = 7.20$ and compare unloading at $P_{\text{O}_2} = 30.0\text{ mmHg}$ with and without the Bohr pH drop. (b) Compute $L_{\text{eff}}$ at $[\text{BPG}] = 4.95\text{ mM}$. (c) If total blood $\text{CO}_2$ increases by $2.00\text{ mmol/L}$ across the capillary bed ($0.14\text{ mmol/L}$ dissolved, $0.26\text{ mmol/L}$ carbamino, remainder $\text{HCO}_3^-$) and $75\%$ of the $\text{HCO}_3^-$ moves into plasma via Band 3, how much $\text{Cl}^-$ enters erythrocytes per liter of blood?

**Step 1: Bohr $P_{50}$ shift.** With $\Delta\text{pH} = 7.20 - 7.40 = -0.20$,
\[
P_{50}(\text{pH }7.20) = 26.0 \times 10^{(-0.48)(-0.20)} = 26.0 \times 10^{0.096} = 32.43\text{ mmHg}.
\]

**Step 2: Unloading comparison.**
- At lung ($P = 100\text{ mmHg}$, $P_{50} = 26.0$): $Y_{\text{lung}} = 100^{2.8}/(26.0^{2.8} + 100^{2.8}) = 0.9775$ ($97.75\%$).
- At $P = 30.0\text{ mmHg}$ without pH change ($P_{50} = 26.0$): $Y_{\text{tissue, 7.4}} = 30.0^{2.8}/(26.0^{2.8} + 30.0^{2.8}) = 0.5989$ ($59.89\%$), unloading $97.75 - 59.89 = 37.87\%$, i.e. 37.87%.
- At $P = 30.0\text{ mmHg}$ with the Bohr shift ($P_{50} = 32.43$): $Y_{\text{tissue, 7.2}} = 30.0^{2.8}/(32.43^{2.8} + 30.0^{2.8}) = 0.4457$ ($44.57\%$), unloading $97.75 - 44.57 = 53.19\%$, i.e. 53.19%. The Bohr drop increases $\text{O}_2$ delivery by $15.3$ percentage points.

**Step 3: 2,3-BPG linkage.**
\[
L_{\text{eff}} = 250 \left(1 + \frac{4.95}{0.050}\right) = 250 \times 100 = 25{,}000.
\]

**Step 4: $\text{CO}_2$ partition and Band 3 chloride import.**
Bicarbonate formed is $2.00 - 0.14 - 0.26 = 1.60\text{ mmol/L}$ ($80.0\%$ of added $\text{CO}_2$). Because $75\%$ is exported 1:1 in exchange for $\text{Cl}^-$, erythrocytes import $0.75 \times 1.60 = 1.20\text{ mmol/L}$ of $\text{Cl}^-$ per liter of blood.

## Common mistakes and checks

- Getting the sign of the Bohr coefficient backwards: lower pH ($\Delta\text{pH} < 0$) raises $P_{50}$ ($\Delta\log_{10} P_{50} > 0$), so $\Phi_B < 0$.
- Placing 2,3-BPG at the heme iron or using exponent $n = 4$ in $L_{\text{eff}}$; only **one** 2,3-BPG molecule binds per tetramer in the central $\beta$-subunit cavity, so the exponent is $1$.
- Claiming that HbF binds $\text{O}_2$ tighter *at the heme site*; stripped HbF and stripped HbA have similar intrinsic heme affinities, and HbF's higher affinity in blood arises from weaker 2,3-BPG binding due to $\text{His143}\beta \to \text{Ser143}\gamma$.
- Attributing carbamate formation to amino-acid side-chain carboxylates or attributing bicarbonate export to passive channel leakage without $\text{Cl}^-$ exchange; Band 3 performs electroneutral 1:1 $\text{HCO}_3^-/\text{Cl}^-$ antiport.
- Confusing the direction of the chloride shift: in **tissue** capillaries $\text{HCO}_3^-$ leaves erythrocytes and $\text{Cl}^-$ enters; in **pulmonary** capillaries $\text{HCO}_3^-$ enters and $\text{Cl}^-$ leaves.

A check: in active tissues, both $\text{H}^+$ and $\text{CO}_2$ reinforce unloading of $\text{O}_2$ (Bohr), while $\text{O}_2$ unloading reinforces uptake of $\text{H}^+$ and $\text{CO}_2$ (Haldane).

## Limits of this lesson

All $\text{p}K_a$ values, Bohr coefficients, allosteric constants, BPG levels, and blood-gas partitions are synthetic teaching parameters. Real hemoglobin exhibits multiple coupled Bohr residues beyond $\text{His146}\beta$, temperature sensitivity, and plasma–erythrocyte Gibbs–Donnan and water-shift adjustments omitted here. Nothing here describes a drug, a dose or a treatment, and the lesson gives no laboratory protocol or medical advice. Original instruction has substantial AI assistance and uses link-only scope comparators and references without copied source text. The course remains partial, unreviewed and formative-only.
