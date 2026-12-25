# Nernst Thermodynamics, Activity Quotients & Electrochemical Cell EMF

## Learning aims

Every electrochemical battery, fuel cell, electrolyzer, and corrosion interface converts chemical free energy directly into electrical work—or consumes electrical work to drive non-spontaneous chemical transformations—across phase boundaries where ions and electrons separate. Unlike Carnot heat engines constrained by thermal reservoir temperatures, reversible isothermal electrochemical cells can convert the full Gibbs free energy change of a redox reaction into electrical potential without passing through intermediate thermal degradation. This opening lesson establishes the thermodynamic foundation of electrochemical energy systems: the link between Gibbs free energy and open-circuit electromotive force (EMF), the Nernst equation for non-standard activity quotients, entropic temperature coefficients and thermoneutral voltages, concentration cells, and Faradaic mass-to-charge stoichiometry.

## Electrochemical potential and cell EMF

Inside a galvanic cell, oxidation proceeds at the negative electrode (anode during discharge) and reduction proceeds at the positive electrode (cathode during discharge), while an electronically insulating, ionically conducting electrolyte prevents internal electron shorting. Moving $n$ moles of electrons reversibly through an external circuit across an equilibrium cell potential $E$ performs maximum non-expansion electrical work $w_{\mathrm{elec,rev}} = n F E$, where $F = 96{,}485.33\ \mathrm{C/mol}$ is the Faraday constant (the charge carried by one mole of elementary charges).

Under constant temperature $T$ and pressure $P$, the first and second laws of thermodynamics equate the maximum reversible non-expansion work extracted from a closed reaction system to the negative Gibbs free energy change $\Delta_r G$:

$$
\Delta_r G = -n F E, \qquad \Delta_r G^\circ = -n F E^\circ,
$$

where $E^\circ = E^\circ_{\mathrm{cathode}} - E^\circ_{\mathrm{anode}}$ is the standard cell potential measured when all reacting species are at unit thermodynamic activity ($a_i = 1$) relative to the standard hydrogen electrode (SHE, defined as $E^\circ_{\mathrm{H^+/H_2}} = 0.000\ \mathrm{V}$ at all temperatures). A spontaneous discharge reaction exhibits $\Delta_r G < 0$ and $E > 0$. Conversely, charging a secondary battery or driving water electrolysis requires applying an external voltage exceeding the thermodynamic EMF so that electrical work overcomes the positive $\Delta_r G$ of the reverse reaction.

Because standard electrode potentials are intensive quantities (energy per unit charge, $\mathrm{J/C} = \mathrm{V}$), multiplying a half-reaction by a stoichiometric scalar does not alter its electrode potential. However, combining two half-reactions that transfer unequal electron numbers $n_1$ and $n_2$ into a third half-reaction requires conserving free energy ($\Delta G_3 = \Delta G_1 + \Delta G_2$) rather than adding voltages directly:

$$
E_3^\circ = \frac{n_1 E_1^\circ + n_2 E_2^\circ}{n_3}.
$$

This Latimer-style free-energy conservation rule is indispensable when evaluating multi-valent battery couples such as vanadium ($+2/+3/+4/+5$) or manganese oxides where disproportionation pathways compete with single-electron steps.

## Derivation: Nernst equation, temperature coefficient, and thermoneutral voltage

For a general balanced cell reaction $\sum_i \nu_i \mathrm{A}_i = 0$ (taking stoichiometric coefficients $\nu_i > 0$ for products and $\nu_i < 0$ for reactants), the molar reaction Gibbs free energy depends on the species activities $a_i$ through the reaction quotient $Q = \prod_i a_i^{\nu_i}$:

$$
\Delta_r G = \Delta_r G^\circ + R T \ln Q,
$$

where $R = 8.31446\ \mathrm{J/(mol\cdot K)}$ is the universal gas constant. Dividing both sides by $-n F$ and substituting $E = -\Delta_r G / (n F)$ immediately yields the Nernst equation:

$$
E = E^\circ - \frac{R T}{n F} \ln Q = E^\circ - \frac{2.30259\,R T}{n F} \log_{10} Q.
$$

At the standard reference temperature $T = 298.15\ \mathrm{K}$ ($25\ ^\circ\mathrm{C}$), the thermal voltage scale is $R T / F = 0.025693\ \mathrm{V}$ ($25.69\ \mathrm{mV}$) and the base-10 Nernst prefactor is $2.30259\,R T / F = 0.059159\ \mathrm{V}$ ($59.16\ \mathrm{mV}$ per decade of activity ratio for a one-electron transfer). At chemical equilibrium, $\Delta_r G = 0$ and $E = 0$, while $Q = K_{\mathrm{eq}}$, linking the equilibrium constant exponentially to the standard EMF:

$$
\ln K_{\mathrm{eq}} = \frac{n F E^\circ}{R T}, \qquad K_{\mathrm{eq}} = \exp\!\left(\frac{n F E^\circ}{R T}\right).
$$

Notice the extreme sensitivity of $K_{\mathrm{eq}}$ to voltage: at $298.15\ \mathrm{K}$ with $n = 2$, even $E^\circ = 1.10\ \mathrm{V}$ corresponds to $K_{\mathrm{eq}} \approx 1.6 \times 10^{37}$, meaning the redox reaction proceeds virtually to completion unless constrained by a separator or external load.

Next, differentiate $\Delta_r G = -n F E$ with respect to temperature at constant pressure and composition using the fundamental thermodynamic identity $\left(\partial \Delta_r G / \partial T\right)_P = -\Delta_r S$:

$$
\left(\frac{\partial E}{\partial T}\right)_P = \frac{\Delta_r S}{n F}.
$$

This measurable entropic temperature coefficient $\partial E / \partial T$ (typically $-0.5$ to $+0.5\ \mathrm{mV/K}$ in intercalation cells, and $-0.85\ \mathrm{mV/K}$ for liquid-water PEM fuel cells) governs reversible entropic heating and cooling inside operating batteries. Combining $\Delta_r G = \Delta_r H - T \Delta_r S$ with the two identities above defines the thermoneutral voltage $E_{\mathrm{th}}$:

$$
E_{\mathrm{th}} = -\frac{\Delta_r H}{n F} = E - T \left(\frac{\partial E}{\partial T}\right)_P.
$$

If an isothermal cell operates reversibly at voltage $E$, it exchanges reversible entropic heat $q_{\mathrm{rev}} = T \Delta_r S = n F T (\partial E / \partial T)_P$ with its surroundings per mole of reaction. Operating an electrolyzer at exactly $E_{\mathrm{th}}$ balances electrical input against total reaction enthalpy so net heat exchange vanishes; operating below $E_{\mathrm{th}}$ (between $E$ and $E_{\mathrm{th}}$) actually absorbs ambient heat endothermically!

Finally, charge conservation ties external current $I(t)$ directly to reacted mass via Faraday's law of electrolysis. Passing total charge $q = \int_0^t I(\tau)\,\mathrm{d}\tau$ transfers $q / (n F)$ moles of reaction, converting active mass $m$ of molar mass $M$:

$$
m = \frac{M}{n F} \int_0^t I(\tau)\,\mathrm{d}\tau.
$$

For constant current $I$ over duration $t$, $m = I t M / (n F)$, which anchors every gravimetric capacity, active-material utilization, and hydrogen-production calculation in later modules.

## Concentration cells and thermodynamic efficiency

When two identical electrodes dip into solutions of the same active ion at different activities $a_{\mathrm{high}}$ and $a_{\mathrm{low}}$, $E^\circ = 0$ identically, yet mixing entropy still generates a positive Nernst EMF:

$$
E_{\mathrm{conc}} = \frac{R T}{n F} \ln\!\left(\frac{a_{\mathrm{high}}}{a_{\mathrm{low}}}\right).
$$

For a ten-fold concentration ratio at $298.15\ \mathrm{K}$ with $n = 1$, $E_{\mathrm{conc}} = 59.16\ \mathrm{mV}$. Concentration potentials are central both to ion-selective electrochemical sensors (such as pH glass electrodes) and to differential aeration corrosion, where oxygen-starved crevices become anodic relative to well-aerated exterior metal surfaces.

The ideal thermodynamic efficiency of converting reaction enthalpy $\Delta_r H$ into electrical work $\Delta_r G$ is $\eta_{\mathrm{th}} = \Delta_r G / \Delta_r H = E / E_{\mathrm{th}}$. When $\Delta_r S < 0$ (for example, hydrogen plus oxygen forming liquid water, $\Delta_r G^\circ = -237.13\ \mathrm{kJ/mol}$ versus $\Delta_r H^\circ = -285.83\ \mathrm{kJ/mol}$), $\eta_{\mathrm{th}} = 83.0\%$ at $298.15\ \mathrm{K}$, substantially higher than a low-temperature Carnot heat engine. Remarkably, when $\Delta_r S > 0$ (such as carbon oxidation to carbon monoxide at high temperature), $\eta_{\mathrm{th}} > 100\%$ thermodynamically because the reversible cell draws ambient thermal energy from the environment to supplement chemical enthalpy.

## Fully worked example

Consider a synthetic aqueous $\mathrm{Zn}/\mathrm{Cu}^{2+}$ galvanic cell operating at $T = 298.15\ \mathrm{K}$ with overall reaction $\mathrm{Zn(s)} + \mathrm{Cu}^{2+}\mathrm{(aq)} \rightarrow \mathrm{Zn}^{2+}\mathrm{(aq)} + \mathrm{Cu(s)}$ ($n = 2$), standard potential $E^\circ = 1.100\ \mathrm{V}$, standard entropy change $\Delta_r S^\circ = -15.0\ \mathrm{J/(mol\cdot K)}$, and synthetic electrolyte concentrations approximated by activities $a_{\mathrm{Zn}^{2+}} = 0.250$ and $a_{\mathrm{Cu}^{2+}} = 0.050$.

1. **Standard Gibbs free energy and enthalpy:** With $n = 2$ and $F = 96{,}485.33\ \mathrm{C/mol}$,
   $$
   \Delta_r G^\circ = -n F E^\circ = -2(96{,}485.33)(1.100) = -212{,}268\ \mathrm{J/mol} = -212.27\ \mathrm{kJ/mol}.
   $$
   Using $\Delta_r H^\circ = \Delta_r G^\circ + T \Delta_r S^\circ$:
   $$
   \Delta_r H^\circ = -212.27 + (298.15)(-0.0150) = -216.74\ \mathrm{kJ/mol}.
   $$

2. **Non-standard Nernst EMF:** The reaction quotient is $Q = a_{\mathrm{Zn}^{2+}} / a_{\mathrm{Cu}^{2+}} = 0.250 / 0.050 = 5.00$. Substituting into the Nernst equation gives
   $$
   E = 1.100 - \frac{8.31446 \times 298.15}{2 \times 96{,}485.33} \ln(5.00) = 1.100 - (0.012846)(1.60944) = 1.0793\ \mathrm{V}.
   $$
   Depleting $\mathrm{Cu}^{2+}$ relative to $\mathrm{Zn}^{2+}$ lowers the open-circuit voltage by $20.7\ \mathrm{mV}$.

3. **Entropic temperature coefficient and thermoneutral voltage:**
   $$
   \left(\frac{\partial E^\circ}{\partial T}\right)_P = \frac{-15.0}{2 \times 96{,}485.33} = -7.773 \times 10^{-5}\ \mathrm{V/K} = -0.0777\ \mathrm{mV/K},
   $$
   $$
   E_{\mathrm{th}}^\circ = -\frac{\Delta_r H^\circ}{n F} = \frac{216{,}740}{192{,}971} = 1.1232\ \mathrm{V}.
   $$
   Because $\Delta_r S^\circ < 0$, the cell releases a small amount of reversible entropic heat ($23.2\ \mathrm{mV}$ equivalent) even at vanishing discharge current, and its ideal reversible voltage declines slightly as temperature rises.

4. **Faradaic zinc consumption:** Suppose the cell sustains a constant discharge current $I = 2.00\ \mathrm{A}$ for $t = 1.00\ \mathrm{h}$ ($3600\ \mathrm{s}$), passing $q = 7200\ \mathrm{C}$. With molar mass $M_{\mathrm{Zn}} = 65.38\ \mathrm{g/mol}$,
   $$
   m_{\mathrm{Zn}} = \frac{7200 \times 65.38}{2 \times 96{,}485.33} = 2.439\ \mathrm{g}.
   $$
   Simultaneously, an equal molar amount ($0.03731\ \mathrm{mol}$) of $\mathrm{Cu}^{2+}$ plates out as $2.371\ \mathrm{g}$ of metallic copper at the cathode.

## Regimes and model breakdown

Ideal Nernst predictions replace thermodynamic activities $a_i = \gamma_i c_i / c^\circ$ with molar concentrations $c_i / c^\circ$, an approximation that fails rapidly in concentrated battery electrolytes ($1\text{–}5\ \mathrm{M}$ salts such as $\mathrm{LiPF_6}$ in carbonates or $2\ \mathrm{M}$ $\mathrm{VOSO_4}$ in $\mathrm{H_2SO_4}$). Strong ion-ion Coulombic coupling and solvent coordination shift mean ionic activity coefficients $\gamma_\pm$ well away from unity, requiring Debye-Hückel corrections at low ionic strength or Pitzer/Bromley correlations in concentrated storage brines. Second, Nernst potentials represent strictly zero-current thermodynamic equilibrium: liquid-junction potentials across dissimilar electrolyte membranes introduce irreversible diffusion voltage offsets, and parasitic mixed-potential side reactions (such as electrolyte oxidation or corrosion) prevent open-circuit terminals from reaching a single reversible Nernst state. Finally, finite discharge currents introduce activation, ohmic, and concentration overpotentials analyzed in Modules 3 through 5. All cell configurations and values in this course are original synthetic teaching models and do not constitute laboratory operating procedures, battery-pack qualification data, or safety certifications.
