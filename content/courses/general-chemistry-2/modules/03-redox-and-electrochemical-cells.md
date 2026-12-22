# Redox and electrochemical cells

## Learning objectives

By the end of this lesson, you should be able to:

1. Relate a standard cell potential and electron count to a redox reaction's standard free-energy change.
2. Calculate a standard cell potential from reduction potentials and infer the direction favored under standard conditions.

## Oxidation and reduction in a cell

Oxidation is electron loss and an increase in oxidation number; reduction is electron gain and a decrease in oxidation number. A redox reaction couples the two changes, so electrons lost by the reductant must equal electrons gained by the oxidant. In a galvanic, or voltaic, cell, the two half-reactions occur in separate compartments. Their separation forces electron transfer through an external conducting path, where the flow can do electrical work.

The **anode** is where oxidation occurs, and the **cathode** is where reduction occurs. Electrons travel through the external wire from the anode to the cathode. These definitions apply to all electrochemical cells; in a galvanic cell the anode is negative and the cathode is positive. The signs reverse for an electrolytic cell driven by an external power supply. A salt bridge or porous separator permits ions to move and maintain approximate electrical neutrality as oxidation and reduction change each compartment's composition. It completes the ionic part of the circuit; electrons do not travel through the salt bridge.

For the familiar zinc/copper example, summing the balanced half-reactions in the spontaneous galvanic direction cancels $n = 2$ moles of transferred electrons:

$$
\begin{aligned}
\text{Anode (oxidation):}\quad &\mathrm{Zn(s)} \rightarrow \mathrm{Zn^{2+}(aq)} + 2\mathrm{e}^- \\
\text{Cathode (reduction):}\quad &\mathrm{Cu^{2+}(aq)} + 2\mathrm{e}^- \rightarrow \mathrm{Cu(s)} \\
\hline
\text{Net reaction } (n = 2):\quad &\mathrm{Zn(s)} + \mathrm{Cu^{2+}(aq)} \rightarrow \mathrm{Zn^{2+}(aq)} + \mathrm{Cu(s)}
\end{aligned}
$$

The electrons cancel when the half-reactions are added. The two-electron count, $n = 2$, belongs to each mole of the net reaction as written. The inert ions in a salt bridge are not reactants in that net equation.

## Reduction potentials and cell voltage

Tables list standard **reduction** potentials, $E^\circ$, for half-reactions written as reductions under specified standard-state conditions. Individual half-cell potentials are relative quantities; their tabulated values are established against a reference electrode, conventionally the standard hydrogen electrode assigned $E^\circ(\mathrm{H^+/\mathrm{H_2}}) = 0\ \mathrm{V}$. More positive reduction potential means a stronger thermodynamic tendency for the listed oxidized form to accept electrons relative to that reference.

For a galvanic cell assembled from two tabulated standard reduction potentials:

$$
E^\circ_{\mathrm{cell}} = E^\circ_{\mathrm{cathode}} - E^\circ_{\mathrm{anode}}.
$$

The cathode is the reduction half-reaction. The anode is the oxidation site, but the table still gives that couple's reduction potential, so subtract it. This sign convention avoids a common double reversal: either reverse the half-reaction and change its potential's sign, then add, or keep tabulated reduction potentials and subtract the anode value. Do not do both.

For the $\mathrm{Zn}/\mathrm{Cu}$ cell, $E^\circ(\mathrm{Cu^{2+}/Cu}) = +0.34\ \mathrm{V}$ and $E^\circ(\mathrm{Zn^{2+}/Zn}) = -0.76\ \mathrm{V}$:

$$
E^\circ_{\mathrm{cell}}
  = E^\circ(\mathrm{Cu^{2+}/Cu}) - E^\circ(\mathrm{Zn^{2+}/Zn})
  = (+0.34\ \mathrm{V}) - (-0.76\ \mathrm{V})
  = +1.10\ \mathrm{V}.
$$

A positive value predicts the net reaction as written is thermodynamically favored under standard conditions. Reversing the cell reaction reverses the sign of $E^\circ_{\mathrm{cell}}$. Voltage is energy per charge ($1\ \mathrm{V} = 1\ \mathrm{J/C}$), so an electrode-potential difference has units of volts.

When writing cell notation, a single vertical line marks a phase boundary and a double line conventionally marks the salt bridge. With the anode on the left and the cathode on the right, the $\mathrm{Zn}/\mathrm{Cu}$ cell is written:

$$
\mathrm{Zn(s)} \mid \mathrm{Zn^{2+}(aq)} \parallel \mathrm{Cu^{2+}(aq)} \mid \mathrm{Cu(s)}.
$$

Notation records the cell arrangement; it does not replace checking which electrode is oxidized or reduced.

The word **standard** refers to specified reference activities: dissolved solutes are at unit activity (often approximated by $1\ \mathrm{M}$ in introductory problems), gases at the standard pressure, and pure solids and liquids at unit activity. A temperature must also be specified; many tabulated values use $298.15\ \mathrm{K}$. Standard potential is not automatically the measured voltage in a cell whose composition or temperature differs from these conditions.

## Connecting electrical work and free energy

Moving charge $q$ across a potential difference $E_{\mathrm{cell}}$ transfers electrical energy $q E_{\mathrm{cell}}$. One mole of electrons carries charge equal to the Faraday constant $F \approx 96{,}485\ \mathrm{C\ mol^{-1}}$; therefore $n$ moles of electrons per mole of reaction correspond to $q = n F$ coulombs. Under reversible standard-state conditions at constant temperature and pressure, the maximum non-expansion electrical work equals $-\Delta G^\circ$, giving:

$$
\begin{aligned}
w_{\mathrm{elec,max}} &= -q E^\circ_{\mathrm{cell}} = -n F E^\circ_{\mathrm{cell}}, \\[6pt]
\Delta G^\circ &= -n F E^\circ_{\mathrm{cell}}.
\end{aligned}
$$

If $E^\circ_{\mathrm{cell}}$ is measured in volts, the product $F E^\circ_{\mathrm{cell}}$ has units $\mathrm{C\cdot V/mol} = \mathrm{J/mol}$. Convert joules to kilojoules by dividing by $1000$ when needed. The minus sign means that positive $E^\circ_{\mathrm{cell}}$ corresponds to negative $\Delta G^\circ$ and a spontaneous forward reaction at standard state. A negative cell potential has positive $\Delta G^\circ$ for the written direction, so its reverse is favored under those same conditions. Neither sign states how quickly equilibrium will be approached; kinetics is a separate question.

Evaluating $\Delta G^\circ$ for the $\mathrm{Zn}/\mathrm{Cu}$ cell ($E^\circ_{\mathrm{cell}} = +1.10\ \mathrm{V}$, $n = 2$) and for a separate practice check ($E^\circ_{\mathrm{cell}} = +0.30\ \mathrm{V}$, $n = 2$):

$$
\begin{aligned}
\Delta G^\circ_{\mathrm{Zn/Cu}}
  &= -(2)\left(96{,}485\ \mathrm{C\ mol^{-1}}\right)\left(1.10\ \mathrm{J\ C^{-1}}\right)
   = -212{,}267\ \mathrm{J\ mol^{-1}} \approx -212\ \mathrm{kJ\ mol^{-1}}, \\[6pt]
\Delta G^\circ_{\mathrm{check}}
  &= -(2)\left(96{,}485\ \mathrm{C\ mol^{-1}}\right)\left(0.30\ \mathrm{J\ C^{-1}}\right)
   = -57{,}891\ \mathrm{J\ mol^{-1}} \approx -57.9\ \mathrm{kJ\ mol^{-1}}.
\end{aligned}
$$

If the balanced equation were scaled by a positive factor $m$, both $n$ and $\Delta G^\circ$ would multiply by $m$, whereas their ratio $E^\circ_{\mathrm{cell}} = -\Delta G^\circ / (n F)$ stays invariant:

$$
E^\circ_{\mathrm{cell,scaled}} = -\frac{m\,\Delta G^\circ}{(m\,n)F} = -\frac{\Delta G^\circ}{n F} = E^\circ_{\mathrm{cell}}.
$$

Thus doubling the $\mathrm{Zn}/\mathrm{Cu}$ equation leaves $E^\circ_{\mathrm{cell}} = +1.10\ \mathrm{V}$ unchanged while doubling $n$ and $\Delta G^\circ$ per doubled reaction. Potential is an intensive quantity; free-energy change is extensive with the amount of reaction. Keep the electron count, potential, sign, and energy conversion together; if $n$ is missing, a potential alone does not determine the reaction's free-energy change.

## Standard conditions and actual cell conditions

The thermodynamic relation also holds away from standard state when actual quantities are paired: $\Delta G = -n F E_{\mathrm{cell}}$. Substituting $\Delta G = -n F E_{\mathrm{cell}}$ and $\Delta G^\circ = -n F E^\circ_{\mathrm{cell}}$ into the reaction-quotient free-energy relation $\Delta G = \Delta G^\circ + R T \ln Q$ yields the Nernst equation and the equilibrium link at $E_{\mathrm{cell}} = 0$:

$$
\begin{aligned}
-n F E_{\mathrm{cell}} &= -n F E^\circ_{\mathrm{cell}} + R T \ln Q \\[6pt]
E_{\mathrm{cell}} &= E^\circ_{\mathrm{cell}} - \frac{R T}{n F}\ln Q, \\[6pt]
E_{\mathrm{cell}} = 0 \quad (Q = K) &\implies E^\circ_{\mathrm{cell}} = \frac{R T}{n F}\ln K.
\end{aligned}
$$

Here $Q$ is built from dimensionless activities for the balanced reaction at temperature $T$. Under standard-state conditions $Q = 1$, $\ln Q = 0$, and $E_{\mathrm{cell}} = E^\circ_{\mathrm{cell}}$. In simple aqueous calculations concentrations may stand in for activities, but concentrated or nonideal solutions require more careful treatment.

This lesson emphasizes the standard cell calculations in its preserved practice. A later lesson treats Nernst calculations in greater detail and distinguishes biochemical transformed standard potentials, often written $E^{\circ\prime}$ at fixed $\mathrm{pH} = 7$, from ordinary chemical $E^\circ$. A biological redox couple's actual potential depends on its oxidized/reduced ratio and environment. A tabulated standard potential alone does not predict the behavior of an entire cell or organism.

## Worked reasoning and common errors

When given two reduction potentials, first assign the cathode as the reduction site and anode as the oxidation site. Subtract the anode's listed reduction potential from the cathode's. Then check whether the sign matches the stated spontaneous galvanic direction. To find $\Delta G^\circ$, balance electrons in the half-reactions, identify $n$ per net reaction, calculate $-n F E^\circ_{\mathrm{cell}}$ and convert units. Scaling a half-reaction to balance electrons never scales its tabulated potential.

Common errors include reversing the electron-flow direction, confusing anode with the positive electrode in a galvanic cell, adding the anode reduction potential instead of subtracting it, multiplying potential by a stoichiometric coefficient, omitting $n$ from $\Delta G^\circ$, and reporting joules as kilojoules. Another error is to interpret positive $E^\circ$ as “fast”: potential indicates a thermodynamic direction under stated conditions, not a reaction rate.

## Further study

These link-only OpenStax Chemistry 2e sections give further background: [17.2 Galvanic Cells](https://openstax.org/books/chemistry-2e/pages/17-2-galvanic-cells), [17.3 Electrode and Cell Potentials](https://openstax.org/books/chemistry-2e/pages/17-3-electrode-and-cell-potentials), and [17.4 Potential, Free Energy, and Equilibrium](https://openstax.org/books/chemistry-2e/pages/17-4-potential-free-energy-and-equilibrium). This lesson uses original wording and calculations; no source prose, figures, examples, problem wording, or datasets are reproduced.
