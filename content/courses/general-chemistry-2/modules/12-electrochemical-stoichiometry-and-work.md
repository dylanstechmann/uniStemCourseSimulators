# Electrochemical stoichiometry, composition and work

## Learning objectives

1. Calculate a cell potential using reduction conventions and a dimensionless reaction quotient.
2. Relate potential, reaction free energy and electron-count scaling.
3. Account for current, charge and a stipulated product current efficiency.

## Write the reaction before the potential

Tabulated reduction potentials describe reactions written as reductions. To obtain a forward cell potential, subtract the anode's reduction potential from the cathode's reduction potential. Do not reverse the anode entry and then subtract its reversed value a second time. Electron accounting identifies the combined reaction and the positive electron number $n$ transferred per mole of that written reaction extent.

For synthetic couples with stipulated standard reduction potentials $E^\circ_{\mathrm{cathode}} = +0.40\ \mathrm{V}$ and $E^\circ_{\mathrm{anode}} = -0.10\ \mathrm{V}$, with a combined two-electron reaction ($n = 2$) and Faraday constant $F = 96{,}485\ \mathrm{C\ mol^{-1}}$:

$$
\begin{aligned}
E^\circ_{\mathrm{cell}} &= E^\circ_{\mathrm{cathode}} - E^\circ_{\mathrm{anode}}
                           = (+0.40\ \mathrm{V}) - (-0.10\ \mathrm{V}) = +0.50\ \mathrm{V}, \\[6pt]
\Delta G^\circ &= -n F E^\circ_{\mathrm{cell}}
                = -(2)\left(96{,}485\ \mathrm{C\ mol^{-1}}\right)(0.50\ \mathrm{V})
                = -96{,}485\ \mathrm{J\ mol^{-1}} = -96.485\ \mathrm{kJ\ mol^{-1}}.
\end{aligned}
$$

Potential is energy per charge ($\mathrm{J/C} = \mathrm{V}$); free energy includes how much charge ($n F$) the written equation transfers.

## Composition can reverse direction

For the same written reaction, the Nernst equation combines $E^\circ_{\mathrm{cell}}$ with dimensionless activities in the reaction quotient $Q$ using the natural logarithm. Take $R = 8.314\ \mathrm{J/(mol\cdot K)}$, $T = 300\ \mathrm{K}$, $n = 2$, and $Q = 100$:

$$
\begin{aligned}
E &= E^\circ_{\mathrm{cell}} - \frac{R T}{n F}\ln Q \\[6pt]
  &= 0.50\ \mathrm{V} - \frac{\left(8.314\ \mathrm{J\ mol^{-1}\ K^{-1}}\right)(300\ \mathrm{K})}{2\left(96{,}485\ \mathrm{C\ mol^{-1}}\right)}\ln(100)
   \approx 0.50\ \mathrm{V} - 0.059522\ \mathrm{V}
   \approx 0.440478\ \mathrm{V}, \\[6pt]
\Delta G &= -n F E
          \approx -(2)(96{,}485)(0.440478)\ \mathrm{J\ mol^{-1}}
          \approx -85.0\ \mathrm{kJ\ mol^{-1}}.
\end{aligned}
$$

These are stipulated ideal calculations rather than actual electrode measurements.

If $Q$ becomes large enough, the potential can become zero and then negative for the chosen forward reaction. At equilibrium ($E = 0$, $Q = K$), the Nernst equation links $E^\circ_{\mathrm{cell}}$ directly to $\ln K$:

$$
0 = E^\circ_{\mathrm{cell}} - \frac{R T}{n F}\ln K
  \implies \ln K = \frac{n F E^\circ_{\mathrm{cell}}}{R T}
                 = \frac{2(96{,}485)(0.50)}{(8.314)(300)}
                 \approx 38.683746.
$$

Reporting $\ln K$ avoids a huge exponential ($K = e^{38.683746}$) and preserves the exact relation to free energy ($\Delta G^\circ = -RT\ln K$). A positive standard potential does not guarantee a positive operating potential for every composition.

The quotient must match the balanced reaction. A pure solid in its standard phase may have unit activity, while a dissolved ion needs the selected activity convention. Concentration alone is an approximation in nonideal solutions. The preserved redox lesson also uses a transformed biological standard convention; a prime ($E^{\circ\prime}$) or an imposed $\mathrm{pH}$ must not be silently interchanged with an untransformed chemical standard potential.

## Scaling is different for potential

Multiplying every stoichiometric coefficient by a positive factor $m$ scales $n \to m n$, $\Delta G^\circ \to m\,\Delta G^\circ$, $Q \to Q^m$, and $K \to K^m$, yet leaves both $E^\circ_{\mathrm{cell}}$ and $E$ strictly invariant because $m$ cancels in the Nernst ratio:

$$
\begin{aligned}
E^\circ_{\mathrm{scaled}} &= -\frac{m\,\Delta G^\circ}{(m\,n)F} = E^\circ_{\mathrm{cell}}, \\[6pt]
E_{\mathrm{scaled}} &= E^\circ_{\mathrm{cell}} - \frac{R T}{(m\,n)F}\ln\!\left(Q^m\right)
                     = E^\circ_{\mathrm{cell}} - \frac{m\,R T}{m\,n F}\ln Q
                     = E^\circ_{\mathrm{cell}} - \frac{R T}{n F}\ln Q = E.
\end{aligned}
$$

For $m = 2$, doubling the equation doubles $n$ and $\Delta G^\circ$ and squares $Q$ and $K$, while $E^\circ$ and $E$ stay unchanged for the same physical comparison. Adding arbitrary potentials as though they were reaction enthalpies is therefore incorrect.

Reversing the entire cell reaction reverses $E$ and $\Delta G$ while keeping a positive electron-count magnitude for the reversed equation. Swapping which half-reaction is the cathode is a physical redefinition of the forward direction, not merely a different display preference. Check that the predicted direction and free-energy sign agree after every such change.

## Charge is an amount balance

A constant current $I$ maintained for a time $t$ transfers charge $q = I t$ when the sign and current direction are specified. For a stipulated magnitude $I = 0.50\ \mathrm{A}$ over $t = 120\ \mathrm{s}$, Faraday's law converts charge to electron moles, ideal two-electron product amount, and target product amount under an explicitly stipulated current efficiency $\eta_I = 80\% = 0.80$:

$$
\begin{aligned}
q &= I t = (0.50\ \mathrm{A})(120\ \mathrm{s}) = 60\ \mathrm{C}, \\[6pt]
n_{\mathrm{e}^-} &= \frac{q}{F} = \frac{60\ \mathrm{C}}{96{,}485\ \mathrm{C\ mol^{-1}}}
                  \approx 6.21858 \times 10^{-4}\ \mathrm{mol\ e^-}, \\[6pt]
n_{\mathrm{ideal}} &= \frac{q}{2 F} \approx 3.10929 \times 10^{-4}\ \mathrm{mol}, \\[6pt]
n_{\mathrm{target}} &= \eta_I\,\frac{q}{2 F} = 0.80\,\frac{60\ \mathrm{C}}{2\left(96{,}485\ \mathrm{C\ mol^{-1}}\right)}
                     \approx 2.48743 \times 10^{-4}\ \mathrm{mol}.
\end{aligned}
$$

Those ideal amounts assume all transferred charge serves the specified reaction. Current efficiency $\eta_I$ is not the same as energy efficiency or recovered mass yield. A side reaction can consume charge without making the target; product loss can alter recovery after charge has already been used.

The potential used for an ideal reversible energy comparison also differs from a measured operating terminal voltage under load:

$$
W_{\mathrm{elec}} = q\,E_{\mathrm{const}} = (60\ \mathrm{C})(0.50\ \mathrm{V}) = 30\ \mathrm{J}.
$$

A real system can involve resistance, polarization, time-dependent voltage and energy dissipation. The simple charge balance neither designs an electrolysis apparatus nor specifies safe electrical or chemical conditions.

## Boundaries of inference

An equilibrium potential constrains thermodynamic direction under the selected activity and reaction convention. It does not specify exchange currents, reaction barriers, mass-transfer limitations or electrode degradation. Observing current also does not prove the identity of every product. Product-sensitive information and a complete charge/material balance would be required for a real mechanism or selectivity claim.

Concentration errors, temperature changes and junction effects can all alter measured voltages. An agreement with a synthetic Nernst calculation establishes internal consistency of that model, while a mismatch does not identify a unique cause. The lesson uses hypothetical couples rather than a recommendation about a battery, reagent or biological metal center.

## Worked example

Subtract the stipulated reduction values for $E^\circ_{\mathrm{cell}} = 0.50\ \mathrm{V}$. Form $-2 \times 96{,}485 \times 0.50$ and convert joules to kilojoules for $\Delta G^\circ = -96.485\ \mathrm{kJ/mol}$. At $Q = 100$, subtract the natural-log composition term for $E \approx 0.440478\ \mathrm{V}$. Double the whole equation and verify that potential stays fixed while reaction free energy doubles. Separately, use $0.50 \times 120 = 60\ \mathrm{C}$, divide by $2F$, and apply the stated $80\%$ current efficiency to calculate target amount $2.48743 \times 10^{-4}\ \mathrm{mol}$.

## Common mistakes

Do not multiply a standard potential by a reaction coefficient. Do not use a dimensional concentration product as a thermodynamic quotient without normalization. Distinguish charge efficiency, energy efficiency and recovery yield.

## Limits of this lesson

All potentials, currents and efficiencies here are synthetic teaching values, with no apparatus or chemical handling procedure. Original instruction has substantial AI assistance. The package remains partial, unreviewed and formative-only.
