# Free energy, equilibrium and reaction direction

## Learning objectives

1. Calculate reaction free energy with matching energy units and stated temperature assumptions.
2. Connect a dimensionless equilibrium constant to standard free energy and a current reaction quotient.
3. Distinguish thermodynamic direction, attainable work and kinetic information.

## The state and the question

The [entropy lesson](22-entropy-second-and-third-laws.md) developed the second-law comparison between a system and its surroundings. At fixed temperature $T$ and pressure $P$, that comparison can be repackaged into the Gibbs state function $G = H - T S$. Under this common constant-temperature comparison:

$$
G = H - T S, \qquad \Delta G = \Delta H - T\Delta S \quad (\text{constant } T, P).
$$

Identify the system, reaction equation and state conditions before assigning signs. A negative reaction free energy ($\Delta G < 0$) means forward reaction is thermodynamically favored at the current composition under the model; it does not specify how quickly that reaction proceeds.

The [OpenStax free-energy section](https://openstax.org/books/chemistry-2e/pages/16-4-free-energy) provides a link-only reference for the standard relations. The worked values here are independently constructed paper examples, with no copied problem or measured material property. We will use $R = 8.314\ \mathrm{J/(mol\cdot K)}$, a rounded teaching value. Energies are expressed per mole of reaction extent for the exact equation being discussed.

For a hypothetical conversion, stipulate $\Delta H^\circ = +12.0\ \mathrm{kJ/mol}$ and $\Delta S^\circ = +50.0\ \mathrm{J/(mol\cdot K)} = +0.0500\ \mathrm{kJ/(mol\cdot K)}$. At $T = 300\ \mathrm{K}$:

$$
\begin{aligned}
T\Delta S^\circ &= (300\ \mathrm{K})\left(0.0500\ \mathrm{kJ\ mol^{-1}\ K^{-1}}\right) = +15.0\ \mathrm{kJ\ mol^{-1}}, \\[6pt]
\Delta G^\circ &= \Delta H^\circ - T\Delta S^\circ
                = +12.0\ \mathrm{kJ\ mol^{-1}} - 15.0\ \mathrm{kJ\ mol^{-1}}
                = -3.0\ \mathrm{kJ\ mol^{-1}}.
\end{aligned}
$$

The enthalpy is positive while the standard free energy is negative. Using $50$ directly beside $12$ without converting joules to kilojoules would produce a meaningless subtraction despite an apparently clear sign.

## A temperature comparison with limits

If the stipulated enthalpy $\Delta H^\circ$ and entropy $\Delta S^\circ$ are held constant over a teaching interval, their free-energy sign changes where $\Delta G^\circ(T_c) = 0$:

$$
\Delta G^\circ(T_c) = \Delta H^\circ - T_c\,\Delta S^\circ = 0
  \implies T_c = \frac{\Delta H^\circ}{\Delta S^\circ}
               = \frac{12{,}000\ \mathrm{J\ mol^{-1}}}{50.0\ \mathrm{J\ mol^{-1}\ K^{-1}}}
               = 240\ \mathrm{K}.
$$

Above $240\ \mathrm{K}$ the positive entropy term $T\Delta S^\circ$ outweighs the positive enthalpy $\Delta H^\circ$ ($\Delta G^\circ < 0$). Below $240\ \mathrm{K}$, the opposite is true ($\Delta G^\circ > 0$). This is an illustrative constant-parameter comparison, not a measured transition temperature for an actual substance.

Real thermodynamic quantities can change with temperature and phase. A wide-range extrapolation needs heat-capacity and phase information, and the simple crossing can lie outside the stable states assumed by the model. Even when $\Delta G^\circ$ becomes negative, the current composition matters. A standard-state calculation is a reference comparison rather than a guarantee about every initial mixture.

## Reference free energy and K

For the same reaction and temperature, the standard reaction Gibbs energy fixes the dimensionless activity-based equilibrium constant $K$:

$$
\begin{aligned}
\Delta G^\circ &= -R T \ln K \iff K = \exp\!\left(-\frac{\Delta G^\circ}{R T}\right), \\[6pt]
K(300\ \mathrm{K}) &= \exp\!\left(-\frac{-3000\ \mathrm{J\ mol^{-1}}}{\left(8.314\ \mathrm{J\ mol^{-1}\ K^{-1}}\right)(300\ \mathrm{K})}\right)
                    = \exp\!\left(\frac{3000}{2494.2}\right)
                    \approx 3.329395.
\end{aligned}
$$

The natural logarithm ($\ln$) belongs in this formula. A base-ten logarithm needs the corresponding conversion factor ($\ln K = (\ln 10)\log_{10} K \approx 2.303\log_{10} K$); switching logarithm bases silently changes the answer.

$K > 1$ favors products in the standard activity comparison, but it does not mean complete conversion. The actual equilibrium amounts also depend on total inventories and reaction stoichiometry. For an ideal isomerization $\mathrm{A} \rightleftharpoons \mathrm{B}$ with conserved total concentration $C_T = [\mathrm{A}] + [\mathrm{B}] = 1.0\ \mathrm{mol/L}$ and $K = [\mathrm{B}]_{\mathrm{eq}}/[\mathrm{A}]_{\mathrm{eq}}$:

$$
\begin{aligned}
[\mathrm{B}]_{\mathrm{eq}} &= K[\mathrm{A}]_{\mathrm{eq}} = K\left(C_T - [\mathrm{B}]_{\mathrm{eq}}\right)
  \implies [\mathrm{B}]_{\mathrm{eq}} = C_T\,\frac{K}{1 + K}
                                      \approx (1.0\ \mathrm{mol/L})\,\frac{3.329395}{4.329395}
                                      \approx 0.76902\ \mathrm{mol/L}, \\[6pt]
[\mathrm{A}]_{\mathrm{eq}} &= C_T - [\mathrm{B}]_{\mathrm{eq}} \approx 0.23098\ \mathrm{mol/L}.
\end{aligned}
$$

A positive finite $K$ gives both species positive concentrations in this stipulated closed system.

## Current composition changes direction

Away from equilibrium, reaction free energy combines $\Delta G^\circ$ with the current reaction quotient $Q$:

$$
\begin{aligned}
\Delta G &= \Delta G^\circ + R T \ln Q = R T \ln\!\left(\frac{Q}{K}\right), \\[6pt]
\Delta G(Q = 10) &= -3000\ \mathrm{J\ mol^{-1}} + (8.314)(300)\ln(10)\ \mathrm{J\ mol^{-1}}
                  \approx +2743.108\ \mathrm{J\ mol^{-1}}
                  \approx +2.743108\ \mathrm{kJ\ mol^{-1}}.
\end{aligned}
$$

With the same standard free energy and $Q = 10$, $\Delta G \approx +2.743108\ \mathrm{kJ/mol} > 0$. Forward reaction is now disfavored despite negative $\Delta G^\circ$. The mixture is product-rich relative to its equilibrium ratio ($Q > K$), so reverse change lowers the modeled free energy. At $Q = K$ the reaction free energy is zero ($\Delta G = 0$), while microscopic forward and reverse events can continue.

$Q$ uses activities for the written equation. For an ideal concentration approximation, normalize concentration by the chosen standard concentration $c^\circ$ before constructing activities. Stoichiometric powers follow the balanced equation. Reversing or scaling an equation transforms $\Delta G^\circ$ and $K$ consistently:

$$
\begin{aligned}
\text{Reverse reaction:}\quad & \Delta G^\circ_{\mathrm{rev}} = -\Delta G^\circ, \qquad K_{\mathrm{rev}} = K^{-1}, \\[4pt]
\text{Scale by } m:\quad & \Delta G^\circ_{\mathrm{scaled}} = m\,\Delta G^\circ, \qquad K_{\mathrm{scaled}} = K^m.
\end{aligned}
$$

Multiplying every coefficient by two doubles $\Delta G^\circ$ and squares $K$. Cell potentials, introduced later, do not scale the same way because electron count $n$ also changes.

## Work and coupling

In a reversible fixed-temperature, fixed-pressure comparison, negative $\Delta G$ bounds the useful non-expansion work the system can deliver: $w_{\mathrm{non\text{-}PV,max}} = -\Delta G$. A real operating process can deliver less because of dissipation and other constraints. A favorable free-energy difference does not supply a reaction rate, a device design or a safe operating condition. Thermodynamic favorability and practical attainability require different evidence.

Combining compatible reactions adds their free-energy changes and multiplies their equilibrium constants:

$$
\begin{aligned}
\Delta G^\circ_{1+2} &= \Delta G^\circ_1 + \Delta G^\circ_2 = -R T \ln K_1 - R T \ln K_2 = -R T \ln(K_1 K_2), \\[6pt]
K_{1+2} &= K_1 K_2 = (4)(0.5) = 2.
\end{aligned}
$$

Stipulate two linked steps with constants $K_1 = 4$ and $K_2 = 0.5$ under matching conditions; their net constant is $K_{1+2} = 2$. An unfavorable individual step ($K_2 < 1$) can be included in a favorable overall coupled change ($K_{1+2} > 1$), but a mere equation sum does not establish an actual coupling mechanism. Shared intermediates, conservation and conditions still need to be specified.

## Worked example

Convert $50.0\ \mathrm{J/(mol\cdot K)}$ to $0.0500\ \mathrm{kJ/(mol\cdot K)}$, then calculate $12.0 - 300 \times 0.0500 = -3.0\ \mathrm{kJ/mol}$. Convert back to joules for $K = \exp(3000/(8.314 \times 300)) \approx 3.329395$. For $Q = 10$, add $RT\ln 10$ to the standard free energy and obtain positive current $\Delta G \approx +2.743108\ \mathrm{kJ/mol}$. For the separate ideal $\mathrm{A}/\mathrm{B}$ inventory with total $1.0\ \mathrm{mol/L}$, combine $K$ with conservation ($[\mathrm{B}]_{\mathrm{eq}} = K/(1+K) \approx 0.76902\ \mathrm{mol/L}$) instead of claiming complete conversion. Finally, combine compatible constants $4$ and $0.5$ to obtain net $K = 2$.

## Common mistakes

Do not infer reaction speed from a free-energy sign. Do not confuse $\Delta G^\circ$ with $\Delta G$ at the current mixture. Match logarithm bases, energy units, temperature and reaction coefficients.

## Limits of this lesson

All parameters here are synthetic and constant-parameter extrapolation is deliberately limited. No experiment, energy device, biological intervention or real material recommendation is supplied. Original instruction has substantial AI assistance. The package remains partial, unreviewed and formative-only.
