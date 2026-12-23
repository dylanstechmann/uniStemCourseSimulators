# Receptors, G-protein switches and second messengers

The [glycogen lesson](17-glycogen-storage-and-mobilization.md) later this week uses glucagon and epinephrine to raise cyclic $\mathrm{AMP}$ and activate protein kinase A, and the week-13 [fatty-acid synthesis lesson](23-fatty-acid-synthesis.md) uses the same messenger to release stored fat. Neither explains how a hormone outside the cell changes the concentration of a small molecule inside it. This lesson supplies that chemistry first: receptor occupancy and spare receptors, the $\mathrm{GTP}$-timed switch of G proteins, the synthesis, degradation and targets of second messengers, a lipid-kinase route from the insulin receptor, and receptors that act on $\mathrm{DNA}$. The Cell Biology [receptor signaling lesson](../../cell-biology/modules/10a-receptor-signaling-and-network-logic.md) treats network logic and experimental inference and is not repeated here. Every receptor, rate and concentration below is synthetic.

The undergraduate [MIT OCW 7.05 General Biochemistry (Spring 2020) calendar](https://ocw.mit.edu/courses/7-05-general-biochemistry-spring-2020/pages/calendar/) gives sessions 14 and 15 to hormones, receptors, small G proteins and signal transduction. The [University of Guelph BIOC*3560 outline (Winter 2023)](https://www.uoguelph.ca/mcb/system/files/BIOC3560_W23_SG_Final_0.pdf) gives a lecture part to biological signalling, with gated ion channels, receptor enzymes, G protein-coupled receptors and steroid hormone receptors. The local package used cyclic $\mathrm{AMP}$ in two metabolic lessons without a reading on how it is made. Both courses are link-only scope comparators; no text, figure or problem is reproduced.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute receptor occupancy from a dissociation constant, and use a saturating transducer model to explain why a response can be half-maximal at low occupancy.
2. Trace a G protein-coupled receptor to protein kinase A, calculating G-protein active lifetime, cascade amplification and steady-state cyclic AMP, and predict the effect of perturbing each step.
3. Compare the phospholipase C, insulin-receptor and nuclear-receptor routes by their messengers, enzymes and termination steps.

## Occupancy and the spare-receptor effect

A receptor $\mathrm{R}$ binds a ligand $\mathrm{L}$ with dissociation constant $K_d$. At equilibrium, with free ligand well in excess of receptor, fractional occupancy $\theta$ follows the hyperbola of the [binding-equilibria lesson](07-binding-equilibria-and-cooperativity.md):

$$
\theta = \frac{[\mathrm{L}]}{[\mathrm{L}] + K_d}, \qquad \theta(K_d) = 0.5, \qquad \theta(9 K_d) = 0.9.
$$

The cell's response is not occupancy. Downstream enzymes amplify the signal and then saturate. In a stipulated saturating transducer model (Black–Leff operational form) with stimulus $\theta\tau$—where efficacy $\tau \propto R_T$ scales with receptor number and coupling strength—the unnormalized output is $E = \theta\tau / (1 + \theta\tau)$ with maximum $E_{\max} = \tau/(1 + \tau)$. Normalizing so full occupancy ($\theta = 1$) gives $R = 1$ yields the response law and half-maximal concentration $\mathrm{EC}_{50}$:

$$
\begin{aligned}
R &= \frac{E}{E_{\max}} = \frac{(1 + \tau)\,\theta}{1 + \tau\theta}, \\
R = \frac{1}{2} &\implies \theta_{1/2} = \frac{1}{2 + \tau}, \qquad \mathrm{EC}_{50} = \frac{K_d}{1 + \tau}.
\end{aligned}
$$

With $\tau = 9$, the response is half-maximal at $\theta_{1/2} = 1/11$ occupancy and $\mathrm{EC}_{50} = K_d/10$. The cell is said to have **spare receptors**: it reaches half its maximum response while most receptors are empty. Removing receptors lowers $\tau$, which first shifts $\mathrm{EC}_{50}$ toward $K_d$ and only later lowers the maximum response $E_{\max}$. A measured $\mathrm{EC}_{50}$ is therefore not a binding constant, and $\mathrm{EC}_{50} \ll K_d$ is evidence of downstream amplification.

## The G protein as a timed switch

A G protein-coupled receptor ($\mathrm{GPCR}$) has seven transmembrane helices. Ligand binding shifts it to an active conformation that acts as a **guanine-nucleotide exchange factor** ($\mathrm{GEF}$) for a heterotrimeric G protein, $\mathrm{G}\alpha\beta\gamma$. The receptor opens the nucleotide pocket of $\mathrm{G}\alpha$, which releases $\mathrm{GDP}$ and binds $\mathrm{GTP}$, abundant in the cytosol. $\mathrm{G}\alpha{\cdot}\mathrm{GTP}$ separates from $\mathrm{G}\beta\gamma$, and both can regulate effectors. One active receptor can activate many G proteins before it is switched off.

$\mathrm{G}\alpha$ is also a slow $\mathrm{GTP}$ase. It stays active until it hydrolyzes its bound $\mathrm{GTP}$ to $\mathrm{GDP}$, then reassociates with $\mathrm{G}\beta\gamma$. Under first-order hydrolysis with rate constant $k_{\mathrm{hyd}}$, the surviving active fraction $S(t)$ and mean active lifetime $\langle t \rangle$ are

$$
\begin{aligned}
S(t) &= e^{-k_{\mathrm{hyd}} t}, \qquad \langle t \rangle = \int_0^{\infty} e^{-k_{\mathrm{hyd}} t}\,dt = \frac{1}{k_{\mathrm{hyd}}}, \\
\text{Intrinsic }(k_{\mathrm{hyd}} = 0.05\;\mathrm{s}^{-1}): &\quad \langle t \rangle = \frac{1}{0.05} = 20\;\mathrm{s}, \\
\text{With RGS GAP }(k_{\mathrm{hyd}} = 2.0\;\mathrm{s}^{-1}): &\quad \langle t \rangle = \frac{1}{2.0} = 0.5\;\mathrm{s}.
\end{aligned}
$$

**Regulators of G-protein signalling** ($\mathrm{RGS}$ proteins) act as $\mathrm{GTP}$ase-activating proteins ($\mathrm{GAPs}$) and shorten this lifetime.

$\mathrm{G}\alpha_s$ activates **adenylyl cyclase**, which converts $\mathrm{ATP}$ to $3',5'$-cyclic $\mathrm{AMP}$ ($\mathrm{cAMP}$) and pyrophosphate. Amplification multiplies across stages (cyclase rate $r_{\mathrm{AC}} = 20\;\mathrm{cAMP/s}$, $N_{\mathrm{G}} = 30\;\mathrm{G}\alpha_s$ per receptor, and $\mathrm{PKA}$ tetramer stoichiometry $\mathrm{R}_2\mathrm{C}_2 + 4\,\mathrm{cAMP} \rightleftharpoons \mathrm{R}_2(\mathrm{cAMP})_4 + 2\,\mathrm{C}$):

$$
\begin{aligned}
\text{cAMP per }\mathrm{G}\alpha_s\text{ activation:} &\quad \begin{cases}
20 \times 20 = 400\;\mathrm{cAMP} & (\text{no RGS}), \\
20 \times 0.5 = 10\;\mathrm{cAMP} & (\text{with RGS}),
\end{cases} \\
\text{cAMP per receptor }(30\;\mathrm{G}\alpha_s): &\quad 30 \times 400 = 12{,}000\;\mathrm{cAMP}, \\
\text{Max PKA catalytic subunits freed:} &\quad \frac{12{,}000\;\mathrm{cAMP}}{4\;\mathrm{cAMP/R_2C_2}} \times 2\;\mathrm{C} = 6{,}000\;\text{catalytic subunits}.
\end{aligned}
$$

Small changes in a timer change the output of every downstream step, and each freed catalytic subunit phosphorylates many substrate molecules, such as phosphorylase kinase in the glycogen cascade.

## Steady-state messenger levels and termination

A second messenger's concentration is set by a balance between synthesis rate $V_{\mathrm{syn}}$ (adenylyl cyclase) and first-order hydrolysis to $5'\text{-AMP}$ by cyclic-nucleotide **phosphodiesterases** ($\mathrm{PDEs}$, rate constant $k_{\mathrm{PDE}}$):

$$
\begin{aligned}
\frac{d[\mathrm{cAMP}]}{dt} &= V_{\mathrm{syn}} - k_{\mathrm{PDE}}\,[\mathrm{cAMP}], \qquad [\mathrm{cAMP}]_{\mathrm{ss}} = \frac{V_{\mathrm{syn}}}{k_{\mathrm{PDE}}}, \qquad \tau_{\mathrm{cAMP}} = \frac{1}{k_{\mathrm{PDE}}}, \\
\text{Baseline }(V_{\mathrm{syn}} = 1.2\;\mu\mathrm{M/s},\; k_{\mathrm{PDE}} = 3.0\;\mathrm{s}^{-1}): &\quad [\mathrm{cAMP}]_{\mathrm{ss}} = \frac{1.2}{3.0} = 0.40\;\mu\mathrm{M}, \qquad \tau_{\mathrm{cAMP}} = \frac{1}{3.0} = 0.33\;\mathrm{s}, \\
\text{PDE inhibited }(k_{\mathrm{PDE}} = 0.75\;\mathrm{s}^{-1}): &\quad [\mathrm{cAMP}]_{\mathrm{ss}} = \frac{1.2}{0.75} = 1.6\;\mu\mathrm{M}\;(4\times), \qquad \tau_{\mathrm{cAMP}} = \frac{1}{0.75} = 1.33\;\mathrm{s}\;(4\times).
\end{aligned}
$$

The level approaches steady state exponentially as $[\mathrm{cAMP}]_t = [\mathrm{cAMP}]_{\mathrm{ss}}\,(1 - e^{-k_{\mathrm{PDE}} t})$, and decays as $e^{-k_{\mathrm{PDE}} t}$ when synthesis stops, with time constant $\tau_{\mathrm{cAMP}} = 1/k_{\mathrm{PDE}}$. A $\mathrm{PDE}$ inhibitor that lowers $k_{\mathrm{PDE}}$ fourfold raises the steady state fourfold, to $1.6\;\mu\mathrm{M}$, and slows both rise and decay fourfold. Raising a messenger by blocking its removal therefore also makes the signal slower to switch off.

Signalling ends at every stage: the ligand dissociates, $\mathrm{G}\alpha$ hydrolyzes $\mathrm{GTP}$, $\mathrm{PDEs}$ remove $\mathrm{cAMP}$, and protein phosphatases remove the phosphates that kinases added. The receptor is also switched off directly. A G protein-coupled receptor kinase ($\mathrm{GRK}$) phosphorylates the active receptor, and arrestin binds the phosphorylated receptor, blocking further G-protein coupling and promoting internalization. This **desensitization** lowers the response to a sustained stimulus.

Two bacterial toxins show what happens when one step is removed. Cholera toxin transfers an $\mathrm{ADP}$-ribose group to $\mathrm{G}\alpha_s$ and blocks its $\mathrm{GTP}$ase, so $\mathrm{G}\alpha_s$ stays active and $\mathrm{cAMP}$ stays high without any hormone. Pertussis toxin $\mathrm{ADP}$-ribosylates $\mathrm{G}\alpha_i$, the inhibitory $\alpha$ subunit, and prevents receptors from activating it, so cyclase loses an inhibitory input. Both raise $\mathrm{cAMP}$, by different mechanisms.

## Other routes

**Phospholipase C.** $\mathrm{GPCRs}$ coupled to $\mathrm{G}\alpha_q$ activate phospholipase $\mathrm{C}\beta$, which cleaves the membrane lipid phosphatidylinositol $4,5$-bisphosphate ($\mathrm{PIP}_2$) into two messengers. Soluble inositol $1,4,5$-trisphosphate ($\mathrm{IP}_3$) opens a $\mathrm{Ca}^{2+}$ channel in the endoplasmic reticulum. Resting cytosolic $\mathrm{Ca}^{2+}$ is roughly ten thousand times lower than outside the cell, so opening channels raises it quickly. Diacylglycerol ($\mathrm{DAG}$) stays in the membrane and, with $\mathrm{Ca}^{2+}$, activates protein kinase C. $\mathrm{Ca}^{2+}$ also acts through calmodulin, which binds four $\mathrm{Ca}^{2+}$ and then activates other kinases and enzymes.

**Receptor tyrosine kinases.** The insulin receptor is a preformed dimer whose intracellular domains are tyrosine kinases. Insulin binding brings them into position to phosphorylate each other in the activation loop, raising kinase activity. The receptor then phosphorylates insulin receptor substrate ($\mathrm{IRS}$) proteins, whose phosphotyrosines are docking sites for proteins with $\mathrm{SH2}$ domains, among them phosphoinositide $3$-kinase ($\mathrm{PI3K}$). $\mathrm{PI3K}$ is a lipid kinase: it adds a phosphate at the $3$-position of $\mathrm{PIP}_2$ to make $\mathrm{PIP}_3$. Proteins with $\mathrm{PH}$ domains that bind $\mathrm{PIP}_3$, including the kinases $\mathrm{PDK1}$ and $\mathrm{Akt}$, gather at the membrane, where $\mathrm{Akt}$ is phosphorylated and activated. $\mathrm{Akt}$ phosphorylates many targets. It inhibits glycogen synthase kinase $3$, which relieves inhibition of glycogen synthase; it promotes movement of $\mathrm{GLUT4}$ glucose transporters to the plasma membrane in muscle and fat; it phosphorylates $\mathrm{FOXO}$ transcription factors, keeping them out of the nucleus; and it helps activate the growth-promoting kinase complex $\mathrm{mTORC1}$. The lipid phosphatase $\mathrm{PTEN}$ removes the $3$-phosphate from $\mathrm{PIP}_3$ and opposes $\mathrm{PI3K}$. Other growth-factor receptors use adaptor proteins and a $\mathrm{GEF}$ to load the small G protein $\mathrm{Ras}$ with $\mathrm{GTP}$. $\mathrm{Ras}$ is a single-subunit switch with the same logic as $\mathrm{G}\alpha$, and mutants that resist $\mathrm{GAP}$-stimulated hydrolysis stay active. The Geroscience [nutrient-sensing lesson](../../geroscience/modules/07-nutrient-sensing-and-lifespan-interventions.md) reads model-organism evidence about this insulin/$\mathrm{IGF}$, $\mathrm{FOXO}$ and $\mathrm{TOR}$ network; this lesson describes only its biochemistry.

**Nuclear receptors and channels.** Steroid hormones such as cortisol are lipid-soluble and cross the membrane. Their receptors are intracellular transcription factors: ligand binding releases chaperones and lets the receptor bind response elements in $\mathrm{DNA}$ and change transcription. Responses take hours, because new $\mathrm{mRNA}$ and protein must be made. At the other extreme, ligand-gated ion channels such as the nicotinic acetylcholine receptor open within milliseconds of binding. G protein and kinase routes fall between, acting over seconds to minutes.

## Worked example

**Problem.** A synthetic $\mathrm{G}_s$-coupled receptor has $K_d = 5.0\;\mathrm{nM}$ and efficacy $\tau = 9$ in the transducer model. Find the occupancy and response at $[\mathrm{L}] = 15\;\mathrm{nM}$ ligand, the $\mathrm{EC}_{50}$, and the effect of a drug that irreversibly removes $80$ per cent of the receptors ($\tau' = 0.2\,\tau$). Then explain what cholera toxin would do in the same cell.

**Step 1–4: occupancy, normalized response, $\mathrm{EC}_{50}$, and $80\%$ receptor loss.**

$$
\begin{aligned}
\text{1. Occupancy:} &\quad \theta = \frac{15}{15 + 5.0} = 0.75, \\
\text{2. Response:} &\quad R = \frac{(1 + 9)(0.75)}{1 + 9(0.75)} = \frac{7.5}{7.75} = 0.968, \\
\text{3. Baseline }\mathrm{EC}_{50}: &\quad \mathrm{EC}_{50} = \frac{K_d}{1 + \tau} = \frac{5.0}{10} = 0.50\;\mathrm{nM} = \frac{K_d}{10}, \\
\text{4. After 80\% loss }(\tau' = 0.2 \times 9 = 1.8): &\quad \mathrm{EC}_{50}' = \frac{5.0}{1 + 1.8} = \frac{5.0}{2.8} = 1.79\;\mathrm{nM}, \\
&\quad \frac{E_{\max}'}{E_{\max}} = \frac{\tau' / (1 + \tau')}{\tau / (1 + \tau)} = \frac{1.8/2.8}{9/10} = 0.714 \quad (\approx 29\%\text{ drop in top}).
\end{aligned}
$$

Three-quarters occupancy gives nearly the full response ($0.968$). Losing four-fifths of the receptors moves $\mathrm{EC}_{50}$ right more than threefold ($0.50 \to 1.79\;\mathrm{nM}$) while lowering the top of the curve by only about $29$ per cent.

**Step 5: cholera toxin.** The toxin blocks $\mathrm{G}\alpha_s$ $\mathrm{GTP}$ hydrolysis downstream of the receptor. Cyclic $\mathrm{AMP}$ rises without ligand, receptor antagonists cannot prevent it, and a $\mathrm{PDE}$ inhibitor would raise it further.

## Common mistakes and checks

- Equating $\mathrm{EC}_{50}$ with $K_d$, or occupancy $\theta$ with response $R$.
- Treating $\mathrm{G}\alpha{\cdot}\mathrm{GTP}$ as switched off by the receptor rather than by its own $\mathrm{GTP}$ hydrolysis.
- Confusing $\mathrm{GEFs}$, which load $\mathrm{GTP}$ and activate, with $\mathrm{GAPs}$, which accelerate hydrolysis and inactivate.
- Forgetting that $\mathrm{PKA}$ needs four $\mathrm{cAMP}$ to release two catalytic subunits.
- Expecting a $\mathrm{PDE}$ inhibitor to raise $\mathrm{cAMP}$ without also slowing its return to baseline.
- Calling $\mathrm{DAG}$ a soluble messenger; it stays in the membrane, while $\mathrm{IP}_3$ diffuses.
- Treating $\mathrm{PI3K}$ as a protein kinase; it phosphorylates a lipid, and $\mathrm{PTEN}$ reverses it.
- Expecting steroid receptor responses within seconds.

A check: at $[\mathrm{L}] = K_d$ occupancy is one half, but with spare receptors the response is already well above one half.

## Limits of this lesson

All receptors, rates, efficacies and concentrations are synthetic. The transducer law is a stipulated saturating model, not a fitted description of any receptor, and assumes equilibrium binding without ligand depletion. First-order $\mathrm{GTP}$ hydrolysis and $\mathrm{PDE}$ removal ignore enzyme saturation, compartmentalization by scaffold proteins and spatial gradients of messengers. The amplification count is an upper bound that ignores losses at every step. Receptor structures, receptor families beyond the examples, cytokine and integrin signalling, and network feedback are not developed; the Cell Biology lessons treat network logic. Nothing here describes a drug, a dose or a treatment, and the lesson gives no laboratory protocol or medical advice. Original instruction has substantial AI assistance and uses link-only references without copied source text. The course remains partial, unreviewed and formative-only.
