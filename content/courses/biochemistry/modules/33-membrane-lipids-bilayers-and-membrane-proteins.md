# Membrane lipids, bilayer organization and membrane proteins

The [alternating-access lesson](alternating-access-and-coupled-transport-cycles.md) that follows this one treats a transporter as a protein that moves solutes across a membrane, and the week-11 [mitochondrial lesson](11-mitochondrial-bioenergetics-and-atp-yield.md) relies on a membrane that holds a proton gradient. Both take the membrane itself for granted. This lesson builds it from its parts. It explains why amphipathic lipids assemble into a bilayer rather than a droplet, how chain structure and cholesterol set the bilayer's physical state, how proteins sit in or on it, and how fast its components move. The Cell Biology [membranes and transport lesson](../../cell-biology/modules/02-membranes-transport-and-compartmentalization.md) covers electrochemical gradients and is not repeated here. Every lipid, protein and measurement below is synthetic.

The undergraduate [MIT OCW 7.05 General Biochemistry (Spring 2020) calendar](https://ocw.mit.edu/courses/7-05-general-biochemistry-spring-2020/pages/calendar/) introduces membranes in session 12, before channels, transporters and pumps in session 13. The [University of Guelph BIOC*3560 Structure and Function in Biochemistry outline (Winter 2023)](https://www.uoguelph.ca/mcb/system/files/BIOC3560_W23_SG_Final_0.pdf) gives a lecture part to membrane lipids, membrane organization, membrane proteins and membrane dynamics. The local package had a transport reading but no reading on what a membrane is made of. Both courses are link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Relate lipid shape to the aggregate it forms with the packing parameter, and predict how chain length, unsaturation and cholesterol change a bilayer's physical state.
2. Classify membrane proteins as integral, peripheral or lipid-anchored, and use a hydropathy window and helix geometry to judge whether a segment can cross the bilayer.
3. Quantify lateral diffusion and mobile fraction from recovery data, and explain why transverse movement between leaflets is slow and how leaflet asymmetry decays.

## Amphipathic lipids and the shape that decides the aggregate

A membrane lipid has a polar headgroup and one or two hydrocarbon chains. Glycerophospholipids such as phosphatidylcholine ($\mathrm{PC}$), phosphatidylethanolamine ($\mathrm{PE}$) and phosphatidylserine ($\mathrm{PS}$) carry two fatty-acyl chains on glycerol and a phosphate-linked headgroup. Sphingolipids such as sphingomyelin build the same overall shape on sphingosine. Cholesterol is different: a rigid, flat four-ring system with a single hydroxyl group that sits near the headgroups.

In water, the chains are driven together because exposing hydrocarbon disrupts the hydrogen-bonded structure of the surrounding water; this is the hydrophobic effect met in the [folding lesson](09-protein-folding-and-stability.md). What the chains assemble into depends on the lipid's shape. The Israelachvili **packing parameter** $P$ compares the hydrophobic chain volume $v$ with the product of the interfacial headgroup area $a_0$ and critical chain length $l_c$:

$$
\begin{aligned}
P &= \frac{v}{a_0\, l_c}, \\
\text{Aggregate geometry:} &\quad
\begin{cases}
P < \tfrac{1}{3}, & \text{cone} \longrightarrow \text{spherical micelles}, \\
\tfrac{1}{3} \le P < \tfrac{1}{2}, & \text{truncated cone} \longrightarrow \text{cylindrical micelles}, \\
\tfrac{1}{2} \le P \le 1, & \text{cylinder} \longrightarrow \text{flat or gently curved bilayers}, \\
P > 1, & \text{inverted cone} \longrightarrow \text{inverted phases curving toward water}.
\end{cases}
\end{aligned}
$$

Evaluating three synthetic lipids illustrates how doubling chains or shrinking headgroup area shifts $P$ across phase boundaries:

$$
\begin{aligned}
\text{Single-chain surfactant }(v = 0.35\;\mathrm{nm}^3,\; a_0 = 0.70\;\mathrm{nm}^2,\; l_c = 1.67\;\mathrm{nm}): &\quad P = \frac{0.35}{0.70 \times 1.67} = 0.299 < \frac{1}{3} \quad (\text{spherical micelles}), \\
\text{Two-chain PC-like }(v = 0.92\;\mathrm{nm}^3,\; a_0 = 0.70\;\mathrm{nm}^2,\; l_c = 1.75\;\mathrm{nm}): &\quad P = \frac{0.92}{0.70 \times 1.75} = 0.751 \in \left[\frac{1}{2}, 1\right] \quad (\text{bilayer}), \\
\text{Small-head PE-like }(v = 0.92\;\mathrm{nm}^3,\; a_0 = 0.45\;\mathrm{nm}^2,\; l_c = 1.75\;\mathrm{nm}): &\quad P = \frac{0.92}{0.45 \times 1.75} = 1.17 > 1 \quad (\text{inverted phase}).
\end{aligned}
$$

Doubling the chains roughly doubles $v$ while barely changing $l_c$, which is why two-chain lipids make membranes and single-chain detergents dissolve them. Shrinking the headgroup of the two-chain lipid to $a_0 = 0.45\;\mathrm{nm}^2$, as for a $\mathrm{PE}$-like lipid with a small, weakly hydrated head, gives $P = 1.17$. Such lipids favour curvature toward the water and do not form stable flat bilayers alone, although mixed with $\mathrm{PC}$ they help membranes bend and fuse.

## Physical state: gel, fluid and the effect of cholesterol

A bilayer of one saturated lipid melts over a narrow range. Below its transition temperature $T_m$ the chains are extended and packed in an ordered **gel** phase. Above $T_m$ they are disordered and the bilayer is **fluid**, which is the state in which membrane proteins diffuse and function. Two structural rules predict $T_m$. Longer saturated chains have more van der Waals contact, so $T_m$ rises with chain length. A *cis* double bond puts a fixed kink in the chain that prevents tight packing, so unsaturation lowers $T_m$ sharply. Cells adjust both, along with the headgroup mix, to keep their membranes fluid at the temperature they live at.

Cholesterol acts in both directions. Its rigid rings sit beside the first carbons of neighbouring chains. In a fluid bilayer it orders those chains and reduces permeability. Below $T_m$ it keeps chains from crystallizing. At high cholesterol content the transition broadens and a **liquid-ordered** state appears that is fluid in the plane but has ordered chains. Sphingolipid- and cholesterol-rich ordered domains, often called rafts, form readily in model membranes. Their size and lifetime in living cells remain under study, so treat them as a hypothesis about local organization, not a fixed structure.

## Membrane proteins

Proteins associate with a membrane in three ways:

- **Integral** proteins cross the hydrocarbon core or are embedded in it. Releasing them requires disrupting the bilayer, conventionally with a detergent.
- **Peripheral** proteins bind the surface through electrostatic contacts and hydrogen bonds with headgroups or with integral proteins. A change in salt concentration or $\mathrm{pH}$ can release them while the bilayer stays intact.
- **Lipid-anchored** proteins are covalently attached to a lipid that inserts into one leaflet: an N-terminal myristoyl group, a cysteine palmitoyl or prenyl group, or a glycosylphosphatidylinositol ($\mathrm{GPI}$) anchor on the outer surface.

Most segments that cross the core are $\alpha$-helices. In a helix every backbone $\mathrm{N\text{-}H}$ and $\mathrm{C{=}O}$ pairs with another within the same helix, so no polar backbone group is left unsatisfied inside the hydrocarbon. With an axial rise of $r_\alpha = 0.15\;\mathrm{nm/residue}$ across a hydrocarbon core of thickness $d \approx 3.0\;\mathrm{nm}$, the required residue count and window hydropathy mean are

$$
\begin{aligned}
N_{\mathrm{span}} &= \frac{d}{r_\alpha} = \frac{3.0\;\mathrm{nm}}{0.15\;\mathrm{nm/residue}} = 20\;\text{residues}, \\
\bar{H}_w &= \frac{1}{w}\sum_{i=1}^{w} h_i \qquad (w = 19,\; \bar{H}_{19} > 0.5\text{ candidate criterion}).
\end{aligned}
$$

Thicker, cholesterol-rich membranes need slightly longer segments. The outer membranes of bacteria, mitochondria and chloroplasts also use $\beta$-barrels, in which strands of about $9$ to $11$ residues pair into a closed sheet whose hydrogen bonds face inward.

A **hydropathy window** turns this into a sequence test. Assign each residue a value $h_i$, average the values over a window about as long as a transmembrane helix, and slide the window along the chain. Published hydropathy scales are derived from measured transfer free energies; this lesson uses a stipulated three-level teaching scale: $+1$ for $\mathrm{I, L, V, F, M, A, C}$; $0$ for $\mathrm{G, S, T, P, Y, H, W}$; and $-1$ for $\mathrm{D, E, K, R, N, Q}$. Use a $19$-residue window and treat a mean above $0.5$ as a candidate transmembrane segment. A high mean is a prediction, not proof of topology: signal peptides and buried hydrophobic cores also score high. Positively charged residues are often enriched on the cytoplasmic side of a transmembrane segment, a pattern that helps predict orientation.

## Movement within and between leaflets

Lipids and many proteins diffuse laterally in a fluid bilayer. For two-dimensional Brownian random motion with lateral diffusion coefficient $D$, the mean-squared displacement $\langle r^2 \rangle$ and root-mean-square displacement $r_{\mathrm{rms}}$ scale with time $t$ as

$$
\begin{aligned}
\langle r^2 \rangle &= 4 D t, \qquad r_{\mathrm{rms}} = \sqrt{\langle r^2 \rangle} = 2\sqrt{D t}, \qquad t = \frac{\langle r^2 \rangle}{4 D}, \\
\text{Lipid }(D = 1.0\;\mu\mathrm{m}^2/\mathrm{s},\; t = 1\;\mathrm{s}): &\quad \langle r^2 \rangle = 4(1.0)(1) = 4.0\;\mu\mathrm{m}^2, \qquad r_{\mathrm{rms}} = 2.0\;\mu\mathrm{m}, \\
\text{Protein }(D = 0.05\;\mu\mathrm{m}^2/\mathrm{s}): &\quad r_{\mathrm{rms}}(1\;\mathrm{s}) = \sqrt{4(0.05)(1)} = 0.45\;\mu\mathrm{m}, \qquad t(r_{\mathrm{rms}} = 2.0\;\mu\mathrm{m}) = \frac{4.0}{4(0.05)} = 20\;\mathrm{s}.
\end{aligned}
$$

Proteins diffuse more slowly because they are larger and because many are tethered to the cytoskeleton or confined between barriers.

**Fluorescence recovery after photobleaching** ($\mathrm{FRAP}$) measures this. A fluorescent label is bleached in a small spot, and unbleached molecules diffuse in from around it. If $F_i$ is the spot intensity before bleaching, $F_0$ the intensity just after, and $F_\infty$ the plateau reached on recovery, the **mobile fraction** is

$$
M_f = \frac{F_\infty - F_0}{F_i - F_0}.
$$

This assumes the bleached spot is a small part of the labelled pool and that bleaching during observation is negligible. The rate of recovery reflects $D$; the plateau reflects $M_f$. A plateau below the starting intensity means some molecules did not move during the measurement, not that they are absent.

Movement from one leaflet to the other, **transverse diffusion** or flip-flop, is much slower because the polar headgroup must cross the hydrocarbon core. Uncatalyzed flip-flop of a phospholipid takes hours or longer, whereas lateral exchange with a neighbour takes far less than a second. Consider a labelled lipid placed entirely in the outer leaflet ($x(0) = 1$), flipping in each direction with the same first-order rate constant $k = \ln(2)/t_{1/2}$. Solving the exact balance for the outer-leaflet fraction $x(t)$ gives

$$
\begin{aligned}
\frac{dx}{dt} &= k(1 - x) - k x = k(1 - 2x) = -2k\!\left(x - \frac{1}{2}\right), \\
x(t) - \frac{1}{2} &= \left(x(0) - \frac{1}{2}\right)e^{-2kt} = \frac{1}{2}\,e^{-2kt}, \\
t_{1/2,\mathrm{asym}} &= \frac{\ln 2}{2k} = \frac{t_{1/2}}{2}.
\end{aligned}
$$

Thus the leaflet asymmetry $x - 1/2$ decays as $e^{-2kt}$ and halves every $t_{1/2}/2$ (for example, after one single-molecule half-time $t = t_{1/2}$, $e^{-2kt_{1/2}} = e^{-2\ln 2} = 1/4$, so $x(t_{1/2}) = 0.5 + 0.5(0.25) = 0.625$), because molecules leave the crowded leaflet faster than they return. Cells oppose this equilibration with enzymes: $\mathrm{ATP}$-driven flippases move $\mathrm{PS}$ and $\mathrm{PE}$ inward, floppases move lipids outward, and scramblases equalize the leaflets when activated. The plasma membrane therefore keeps $\mathrm{PS}$ and most $\mathrm{PE}$ on its cytoplasmic leaflet and $\mathrm{PC}$, sphingomyelin and glycolipids mostly on the outer leaflet. Exposure of $\mathrm{PS}$ on the outer surface is one signal by which phagocytes recognize apoptotic cells.

## Worked example

**Problem.** A synthetic protein contains the $19$-residue segment `LLVAIFGLLAVLMSCAVLW`. In $\mathrm{FRAP}$ of the labelled protein, the spot reads $F_i = 1000$ before bleaching, $F_0 = 200$ just after and $F_\infty = 760$ at the plateau, and the recovery corresponds to $D = 0.10\;\mu\mathrm{m}^2/\mathrm{s}$. Decide whether the segment can cross the membrane, find the mobile fraction, and estimate how far the mobile protein moves in $t = 10\;\mathrm{s}$.

**Step 1–4: hydropathy mean, helix span, mobile fraction, and two-dimensional displacement.**

$$
\begin{aligned}
\text{Hydropathy }(16\text{ score }+1,\; 3\text{ score }0): &\quad \bar{H}_{19} = \frac{16}{19} = 0.842 > 0.5, \\
\text{Helix length:} &\quad L_{\mathrm{helix}} = 19 \times 0.15\;\mathrm{nm} = 2.85\;\mathrm{nm} \;(\text{close to the }3.0\;\mathrm{nm}\text{ core}), \\
\text{FRAP mobile fraction:} &\quad M_f = \frac{760 - 200}{1000 - 200} = \frac{560}{800} = 0.70 \;(70\%\text{ mobile},\; 30\%\text{ immobile}), \\
\text{Lateral diffusion }(t = 10\;\mathrm{s}): &\quad \langle r^2 \rangle = 4 \times 0.10 \times 10 = 4.0\;\mu\mathrm{m}^2 \implies r_{\mathrm{rms}} = \sqrt{4.0} = 2.0\;\mu\mathrm{m}.
\end{aligned}
$$

The $19$-residue segment (`L, V, A, I, F, M, C` $= +1$; `G, S, W` $= 0$; none $= -1$) is a plausible single transmembrane helix ($2.85\;\mathrm{nm}$ long, with flanking residues completing the $3.0\;\mathrm{nm}$ span), $70\%$ of the labelled protein is mobile, and the mobile population has a root-mean-square displacement of $2.0\;\mu\mathrm{m}$ in $10\;\mathrm{s}$.

**Step 5: what the data do not show.** The immobile $30\%$ could be anchored to the cytoskeleton, trapped in a domain, or aggregated. $\mathrm{FRAP}$ alone does not distinguish these, and the hydropathy window does not say which end of the helix faces the cytoplasm.

## Common mistakes and checks

- Treating the packing parameter $P$ as a property of the chains alone; headgroup area $a_0$ matters as much.
- Expecting unsaturation to raise the transition temperature $T_m$, or chain length to lower it.
- Describing cholesterol as simply fluidizing or simply rigidifying; its effect depends on the phase.
- Calling every membrane-bound protein integral. A protein released by a salt or $\mathrm{pH}$ change, with the bilayer intact, is peripheral.
- Using $\langle r^2 \rangle = 2Dt$, the one-dimensional form, for diffusion in the plane of a membrane, or forgetting to take the square root for a distance.
- Reading a $\mathrm{FRAP}$ plateau below the starting intensity as protein loss rather than an immobile fraction.
- Assuming lipids exchange between leaflets as fast as they diffuse within one.

A check: a transmembrane helix needs about $20$ residues, a lipid crosses a micrometre in about a second, and a phospholipid takes hours to change leaflets unaided.

## Limits of this lesson

All lipids, proteins, sequences and fluorescence values are synthetic, and the hydropathy scale is a stipulated three-level teaching scale, not a published one. The packing parameter is a geometric guide that ignores chain flexibility, headgroup charge and mixing. Transition temperatures are discussed as trends, without values for real lipids. $\mathrm{FRAP}$ analysis is reduced to the mobile fraction and a diffusion scaling, without fitting a recovery curve or correcting for bleaching during acquisition. Membrane protein folding, insertion and structure determination are not developed. The lesson gives no laboratory protocol. Original instruction has substantial AI assistance and uses link-only references without copied source text. The course remains partial, unreviewed and formative-only.
