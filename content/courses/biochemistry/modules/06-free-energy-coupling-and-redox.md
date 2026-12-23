# Free energy in the cell: actual ΔG, coupled reactions and redox potential

Metabolism runs on reactions that would not proceed alone, driven by others that release free energy. Two quantities are easy to confuse here: the transformed biochemical standard free-energy change $\Delta G^{\circ\prime}$, a property of the reaction under defined standard conditions, and the actual $\Delta G$, which depends on the concentrations in the cell and decides the direction of net flux. This lesson computes both, couples an unfavorable step to $\mathrm{ATP}$ hydrolysis, and converts redox potentials into free energy for the electron-transport chain.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calculate the actual free-energy change of a reaction from its standard value and the concentrations of reactants and products.
2. Compute the standard free-energy change and equilibrium constant of a reaction coupled to $\mathrm{ATP}$ hydrolysis.
3. Convert a difference in reduction potential into a free-energy change and interpret where energy is released in electron transport.

## Standard and actual free energy

For a reaction $\mathrm{A} + \mathrm{B} \rightleftharpoons \mathrm{C} + \mathrm{D}$, the actual Gibbs free-energy change and equilibrium relation are

$$
\begin{aligned}
\Delta G &= \Delta G^{\circ\prime} + R T \ln Q, \qquad Q = \frac{a_{\mathrm{C}}\,a_{\mathrm{D}}}{a_{\mathrm{A}}\,a_{\mathrm{B}}} = \frac{([\mathrm{C}]/c^\circ)([\mathrm{D}]/c^\circ)}{([\mathrm{A}]/c^\circ)([\mathrm{B}]/c^\circ)}, \\
\Delta G &= 0 \quad (\text{at equilibrium } Q = K_{\mathrm{eq}}^\prime) \implies \Delta G^{\circ\prime} = -R T \ln K_{\mathrm{eq}}^\prime, \qquad K_{\mathrm{eq}}^\prime = \exp\!\left(-\frac{\Delta G^{\circ\prime}}{R T}\right).
\end{aligned}
$$

Strictly, $Q$ is dimensionless: for each dissolved species use its activity, approximated in a dilute solution by $a_i = [i]/c^\circ$, where $c^\circ = 1\;\mathrm{M}$. Thus the concentration quotient means $([\mathrm{C}]/1\;\mathrm{M})([\mathrm{D}]/1\;\mathrm{M}) / \{([\mathrm{A}]/1\;\mathrm{M})([\mathrm{B}]/1\;\mathrm{M})\}$. $\Delta G^{\circ\prime}$ refers to this biochemical standard state ($1\;\mathrm{M}$ solutes, with water omitted and $\mathrm{pH}$ fixed at $7$). With $R = 8.314\;\mathrm{J/(mol\cdot K)}$, at $37\;^\circ\mathrm{C}$ ($310\;\mathrm{K}$), the thermal energy factor is

$$
R T = (8.314 \times 10^{-3}\;\mathrm{kJ\cdot mol^{-1}\cdot K^{-1}})(310\;\mathrm{K}) = 2.577\;\mathrm{kJ/mol}.
$$

A reaction proceeds net forward when $\Delta G < 0$, is at equilibrium when $\Delta G = 0$, and reverses when $\Delta G > 0$. $\Delta G^{\circ\prime}$ says nothing by itself about whether a reaction runs in a cell. A reaction with a positive $\Delta G^{\circ\prime}$ runs forward when products are removed fast enough to keep $Q < K_{\mathrm{eq}}^\prime$, and a reaction with a negative $\Delta G^{\circ\prime}$ stops when products accumulate to $Q = K_{\mathrm{eq}}^\prime$.

## ATP hydrolysis in a cell

Hydrolysis of $\mathrm{ATP}$ ($\mathrm{ATP} + \mathrm{H_2O} \to \mathrm{ADP} + \mathrm{P_i}$) has $\Delta G^{\circ\prime} \approx -30.5\;\mathrm{kJ/mol}$ (the exact value depends on $\mathrm{Mg}^{2+}$ and ionic strength). For **synthetic cell concentrations** $[\mathrm{ATP}] = 3.0\;\mathrm{mM}$, $[\mathrm{ADP}] = 0.3\;\mathrm{mM}$, and $[\mathrm{P_i}] = 3.0\;\mathrm{mM}$, relative to $c^\circ = 1\;\mathrm{M}$ the dimensionless activities are $a_{\mathrm{ATP}} = 3.0 \times 10^{-3}$, $a_{\mathrm{ADP}} = 3.0 \times 10^{-4}$, and $a_{\mathrm{P_i}} = 3.0 \times 10^{-3}$, giving

$$
\begin{aligned}
Q &= \frac{a_{\mathrm{ADP}}\,a_{\mathrm{P_i}}}{a_{\mathrm{ATP}}} = \frac{(3.0 \times 10^{-4})(3.0 \times 10^{-3})}{3.0 \times 10^{-3}} = 3.0 \times 10^{-4}, \\
\ln Q &= \ln(3.0 \times 10^{-4}) = -8.11, \\
\Delta G &= \Delta G^{\circ\prime} + R T \ln Q = -30.5 + (2.577)(-8.11) = -30.5 - 20.9 = -51.4\;\mathrm{kJ/mol}.
\end{aligned}
$$

Cells keep the $[\mathrm{ATP}]/[\mathrm{ADP}]$ ratio far from equilibrium, which is why the energy available from each $\mathrm{ATP}$ in a cell ($-51.4\;\mathrm{kJ/mol}$) is substantially larger in magnitude than the standard value ($-30.5\;\mathrm{kJ/mol}$). The ratio itself is an important readout of cellular energy status.

## Coupling

Phosphorylation of glucose by $\mathrm{P_i}$ alone ($\text{glucose} + \mathrm{P_i} \to \text{glucose-6-phosphate} + \mathrm{H_2O}$) is thermodynamically unfavorable ($\Delta G^{\circ\prime}_1 \approx +13.8\;\mathrm{kJ/mol}$), so very little product would form at equilibrium. Hexokinase couples phosphorylation to $\mathrm{ATP}$ hydrolysis through a shared mechanism (direct phosphoryl transfer), so standard free-energy changes add and equilibrium constants multiply:

$$
\begin{aligned}
\text{(1)}\quad \text{Glucose} + \mathrm{P_i} &\longrightarrow \text{Glucose-6-phosphate} + \mathrm{H_2O}, & \Delta G^{\circ\prime}_1 &= +13.8\;\mathrm{kJ/mol}, & K_{\mathrm{eq},1}^\prime &= \exp\!\left(-\frac{13.8}{2.577}\right) = 4.73 \times 10^{-3}, \\
\text{(2)}\quad \mathrm{ATP} + \mathrm{H_2O} &\longrightarrow \mathrm{ADP} + \mathrm{P_i}, & \Delta G^{\circ\prime}_2 &= -30.5\;\mathrm{kJ/mol}, & K_{\mathrm{eq},2}^\prime &= \exp\!\left(+\frac{30.5}{2.577}\right) = 1.38 \times 10^{5}, \\
\text{Net}\quad \text{Glucose} + \mathrm{ATP} &\longrightarrow \text{Glucose-6-phosphate} + \mathrm{ADP}, & \Delta G^{\circ\prime}_{\mathrm{net}} &= 13.8 + (-30.5) = -16.7\;\mathrm{kJ/mol}, & K_{\mathrm{eq,net}}^\prime &= K_{\mathrm{eq},1}^\prime K_{\mathrm{eq},2}^\prime \approx 652.
\end{aligned}
$$

Coupling is a property of the enzyme mechanism, not of two reactions happening in the same cell. Free energies add only because the overall reaction is the sum of the two half-reactions connected through the shared catalytic transfer.

## Redox reactions and the electron-transport chain

For electron transfer of $n$ moles of electrons across a reduction-potential difference $\Delta E^{\circ\prime} = E^{\circ\prime}(\text{acceptor}) - E^{\circ\prime}(\text{donor})$, with Faraday constant $F = 96.485\;\mathrm{kJ/(V\cdot mol)}$, the standard free energy and actual Nernst potential are

$$
\begin{aligned}
\Delta G^{\circ\prime} &= -n F\,\Delta E^{\circ\prime} = -n F\bigl[E^{\circ\prime}(\text{acceptor}) - E^{\circ\prime}(\text{donor})\bigr], \\
E &= E^{\circ\prime} + \frac{R T}{n F}\ln\!\left(\frac{[\mathrm{oxidized}]}{[\mathrm{reduced}]}\right).
\end{aligned}
$$

For two electrons moving from $\mathrm{NADH}$ ($E^{\circ\prime} \approx -0.320\;\mathrm{V}$ for $\mathrm{NAD}^+/\mathrm{NADH}$) to oxygen ($E^{\circ\prime} \approx +0.815\;\mathrm{V}$ for $\tfrac{1}{2}\mathrm{O}_2/\mathrm{H_2O}$),

$$
\begin{aligned}
\Delta E^{\circ\prime} &= (+0.815\;\mathrm{V}) - (-0.320\;\mathrm{V}) = +1.135\;\mathrm{V}, \\
\Delta G^{\circ\prime} &= -2 \times 96.485\;\mathrm{kJ/(V\cdot mol)} \times 1.135\;\mathrm{V} = -219\;\mathrm{kJ/mol}.
\end{aligned}
$$

The respiratory chain releases this energy in steps between carriers of increasing reduction potential, and three of those steps pump protons. The proton gradient, not the redox reaction directly, drives $\mathrm{ATP}$ synthase. The ratio of $\mathrm{NAD}^+$ to $\mathrm{NADH}$ in a compartment sets the actual potential $E$ of the couple in the same way $Q$ sets the actual $\Delta G$; $\mathrm{NAD}^+$ metabolism is studied in aging research, and this lesson's arithmetic is the background for reading that work, not an evaluation of it.

## Common mistakes

- Using $\Delta G^{\circ\prime}$ alone to decide whether a reaction runs in a cell, when the direction depends on the actual $\Delta G$ and so on the concentrations.
- Dropping the $R T \ln Q$ term, or mixing natural ($\ln$) and base-$10$ ($\log_{10}$) logarithms.
- Calling two reactions coupled because they occur in the same cell, when coupling needs a shared intermediate or a direct transfer within one mechanism.
- Adding free-energy changes of steps that do not sum to the stated overall reaction.
- Taking $\Delta E^{\circ\prime}$ as donor minus acceptor, or leaving out $n$ or $F$, when computing $\Delta G^{\circ\prime} = -n F \Delta E^{\circ\prime}$.
- Saying that the redox reaction itself makes $\mathrm{ATP}$, when the proton gradient drives $\mathrm{ATP}$ synthase.

## Worked example

**Problem.** A synthetic isomerization $\mathrm{A} \rightleftharpoons \mathrm{B}$ has $\Delta G^{\circ\prime} = +5\;\mathrm{kJ/mol}$. In a cell, the next enzyme keeps $[\mathrm{B}]/[\mathrm{A}]$ at $0.05$. Does the step run forward, and at what ratio would it stop?

**Step 1: actual $\Delta G$ and stopping ratio.** Because the reaction is unimolecular, $c^\circ$ cancels in $Q = [\mathrm{B}]/[\mathrm{A}]$:

$$
\begin{aligned}
\Delta G &= \Delta G^{\circ\prime} + R T \ln\!\left(\frac{[\mathrm{B}]}{[\mathrm{A}]}\right) = +5 + 2.577 \times \ln(0.05) = +5 + 2.577 \times (-3.00) = -2.72\;\mathrm{kJ/mol}, \\
\Delta G = 0 &\implies \left(\frac{[\mathrm{B}]}{[\mathrm{A}]}\right)_{\mathrm{eq}} = K_{\mathrm{eq}}^\prime = \exp\!\left(-\frac{5}{2.577}\right) = 0.144.
\end{aligned}
$$

**Step 2: check direction and stopping point.** Because $\Delta G = -2.72\;\mathrm{kJ/mol} < 0$, net flux is forward. Net flux stops when $[\mathrm{B}]/[\mathrm{A}]$ reaches $K_{\mathrm{eq}}^\prime = 0.144$; if downstream consumption slowed and $\mathrm{B}$ accumulated past that ratio, the step would reverse.

**Step 3: interpret.** Steps with $\Delta G$ near zero are readily reversible and are set by mass action. Steps with large negative actual $\Delta G$, such as those catalyzed by hexokinase or phosphofructokinase, are effectively one-way and are where pathways are usually regulated.

## Limits of this lesson

Concentrations are synthetic and treated as activities. Real cells compartmentalize metabolites, bind much of their $\mathrm{ADP}$ and $\mathrm{Mg}^{2+}$, and differ between tissues and states, so free-energy values for any specific cell require measured, compartment-specific concentrations.
