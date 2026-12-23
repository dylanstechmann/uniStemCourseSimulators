# Sizing oxygen supply in a culture: kLa, driving force and the cell density a reactor can support

A culture is limited by its scarcest input, and for dense mammalian cell cultures that is usually oxygen. Oxygen dissolves poorly in water, so the supply has to be engineered: through the surface of a dish, through bubbles in a stirred reactor, or through a membrane. This lesson turns that into arithmetic. It computes the maximum oxygen transfer rate of a vessel, converts it to the cell density the vessel can support, and discusses what raising the supply costs.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the maximum oxygen transfer rate and the cell density it can support from $k_L a$, saturation concentration, a critical dissolved-oxygen level and specific uptake.
2. Compare strategies for raising oxygen supply with their side effects.
3. Evaluate an empirical $k_L a$ correlation's domain of validity.

## Transfer and demand

Oxygen moves from gas to liquid at a volumetric oxygen transfer rate ($\mathrm{OTR}$) governed by the liquid-film mass-transfer coefficient $k_L a$ and the concentration driving force relative to Henry's-law equilibrium $C^* = y_{\mathrm{O}_2} P_{\mathrm{tot}} / H_{\mathrm{O}_2}$:

$$
\begin{aligned}
\mathrm{OTR} &= k_L a\,(C^* - C), \\[4pt]
\mathrm{OUR} &= q_{\mathrm{O}_2} X,
\end{aligned}
$$

where $C^*$ is the dissolved-oxygen concentration in equilibrium with the gas phase, $C$ is the actual dissolved concentration, and $k_L a$ (units of $\mathrm{h^{-1}}$) is the volumetric mass-transfer coefficient—the product of the liquid-side film coefficient $k_L$ and the gas–liquid interfacial area per liquid volume $a$. Demand is the **oxygen uptake rate** $\mathrm{OUR} = q_{\mathrm{O}_2} X$, with $q_{\mathrm{O}_2}$ the specific uptake per cell and $X$ the cell density.

Steady operation requires $\mathrm{OTR} \ge \mathrm{OUR}$. Cells need dissolved oxygen above some critical level $C_{\mathrm{crit}}$ for normal metabolism, so the largest steady-state supply the vessel can deliver without dropping below that level, and the corresponding ceiling on cell density, are

$$
\begin{aligned}
\mathrm{OTR}_{\max} &= k_L a\,(C^* - C_{\mathrm{crit}}), \\[6pt]
X_{\max} &= \frac{\mathrm{OTR}_{\max}}{q_{\mathrm{O}_2}}
          = \frac{k_L a\,(C^* - C_{\mathrm{crit}})}{q_{\mathrm{O}_2}}.
\end{aligned}
$$

The supply is limited by two levers: how fast oxygen is transferred ($k_L a$) and how much driving force exists ($C^* - C_{\mathrm{crit}}$). The driving force is bounded by the gas composition, since $C^*$ is proportional to the oxygen partial pressure $y_{\mathrm{O}_2} P_{\mathrm{tot}}$ in the gas.

## Ways to raise supply, and their costs

- **Raise $k_L a$** by faster agitation, higher gas flow or finer bubbles. Costs: more shear stress on cells, more foam and bubble damage, and more carbon dioxide stripping, which shifts the dissolved $\mathrm{CO}_2$–bicarbonate equilibrium ($\mathrm{CO}_2 + \mathrm{H}_2\mathrm{O} \rightleftharpoons \mathrm{H}^+ + \mathrm{HCO}_3^-$) and raises pH.
- **Raise $C^*$** by enriching the gas with oxygen. Costs: higher dissolved oxygen can generate oxidative stress, and the oxygen level that cells experience is itself a variable of the experiment.
- **Lower demand** by operating at a lower cell density or a lower temperature, at the price of productivity.
- **Change the format.** Static dishes depend on diffusion through a layer of medium, so deeper medium lowers oxygen at the cells; thin layers, gas-permeable membranes and perfusion shorten the path.

## Empirical correlations and their limits

Reactors are often characterized by a van 't Riet–style empirical correlation linking $k_L a$ to specific power input $P/V$ and superficial gas velocity $v_s = Q_{\mathrm{gas}} / A_{\mathrm{vessel}}$:

$$
\begin{aligned}
k_L a &= a\,\left(\frac{P}{V}\right)^b (v_s)^c, \\[6pt]
\ln(k_L a) &= \ln a + b\ln\!\left(\frac{P}{V}\right) + c\ln(v_s).
\end{aligned}
$$

The constants $a$, $b$, and $c$ are fitted to measurements in a particular vessel geometry, medium, and range of operating conditions. They carry no guarantee elsewhere: changing the sparger, the impeller, the scale, or the medium (which affects ionic strength, surfactants, and bubble coalescence) can shift $a$, $b$, and $c$ substantially. A correlation is safe inside the range of the data it was fitted to, and a measurement of $k_L a$ in the actual system—for example by tracking the rise of dissolved oxygen after a step change in gas supply—is the check before relying on it.

## Static cultures: oxygen through a layer of medium

In an unstirred dish, oxygen reaches a uniform cell monolayer on the bottom ($z = h$) by one-dimensional molecular diffusion across a stagnant medium layer of depth $h$ from an equilibrated free surface ($z = 0$). Solving the steady-state one-dimensional diffusion equation with zero bulk reaction inside the liquid layer and a surface uptake flux $J_{\mathrm{O}_2} = q_{\mathrm{O}_2}\rho$ at the monolayer gives a linear concentration gradient:

$$
\begin{aligned}
D\frac{\mathrm{d}^2 C}{\mathrm{d}z^2} &= 0, \qquad
  C(0) = C^*, \qquad
  -D\left.\frac{\mathrm{d}C}{\mathrm{d}z}\right|_{z=h} = q_{\mathrm{O}_2}\rho, \\[6pt]
C(z) &= C^* - \frac{q_{\mathrm{O}_2}\rho}{D}\,z
  \implies C(h) = C^* - \frac{q_{\mathrm{O}_2}\rho}{D}\,h.
\end{aligned}
$$

Requiring the bottom concentration to stay above the critical threshold $C(h) \ge C_{\mathrm{crit}}$ yields the maximum allowable medium depth:

$$
C^* - \frac{q_{\mathrm{O}_2}\rho}{D}\,h \ge C_{\mathrm{crit}}
  \iff h \le h_{\max} = \frac{D\,(C^* - C_{\mathrm{crit}})}{q_{\mathrm{O}_2}\,\rho}.
$$

Deeper medium holds more total oxygen initially but lengthens the diffusion path, so the steady supply flux falls with depth; this is why dense monolayers are cultured under thin layers or on gas-permeable membranes. Evaluating with $D = 3 \times 10^{-9}\ \mathrm{m^2/s}$ (a typical value for oxygen in culture medium at $37\ ^\circ\mathrm{C}$), $C^* - C_{\mathrm{crit}} = 0.15\ \mathrm{mol/m^3}$, $q_{\mathrm{O}_2} = 2.0 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)}$, and $\rho = 2 \times 10^5\ \mathrm{cells/cm^2}$ after converting every quantity to SI ($\mathrm{mol, m, s}$):

$$
\begin{aligned}
q_{\mathrm{O}_2} &= \frac{2.0 \times 10^{-10} \times 10^{-3}\ \mathrm{mol}}{3600\ \mathrm{s}}
                  = 5.556 \times 10^{-17}\ \mathrm{mol/(cell\cdot s)}, \\[4pt]
\rho &= (2 \times 10^5\ \mathrm{cells/cm^2})(10^4\ \mathrm{cm^2/m^2})
      = 2.0 \times 10^9\ \mathrm{cells/m^2}, \\[4pt]
h_{\max} &= \frac{(3 \times 10^{-9}\ \mathrm{m^2/s})(0.15\ \mathrm{mol/m^3})}{(5.556 \times 10^{-17}\ \mathrm{mol/(cell\cdot s)})(2.0 \times 10^9\ \mathrm{cells/m^2})}
          = 4.05 \times 10^{-3}\ \mathrm{m} = 4.05\ \mathrm{mm}.
\end{aligned}
$$

The largest depth is $4.05\ \mathrm{mm}$. The estimate is for a uniform monolayer at steady state and ignores convection in the medium and any oxygen stored in plastic.

## Synthetic parameters

**Synthetic teaching values:** $k_L a = 5.0\ \mathrm{h^{-1}}$, $C^* = 0.2\ \mathrm{mmol/L}$ (air-saturated medium), $C_{\mathrm{crit}} = 0.05\ \mathrm{mmol/L}$, $q_{\mathrm{O}_2} = 2.0 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)}$.

## Common mistakes

- Sizing cell density from the total oxygen in the vessel instead of the rate at which oxygen can be transferred.
- Using $C^* - C$ rather than $C^* - C_{\mathrm{crit}}$ as the driving force for the largest supply.
- Raising $k_L a$ without counting the costs in shear, foam and carbon dioxide stripping.
- Applying a $k_L a$ correlation outside the range of the data it was fitted to.
- Assuming that deeper medium gives cells at the bottom of a dish more oxygen, when it lengthens the diffusion path.
- Treating oxygen enrichment as free, when the dissolved-oxygen level is itself an experimental variable.

## Worked example

Using the synthetic teaching parameters above, compare the baseline vessel against doubled $k_L a$, $50\%$ oxygen enrichment ($C^* = 0.5\ \mathrm{mmol/L}$), and an overloaded culture at $X = 8 \times 10^6\ \mathrm{cells/mL} = 8 \times 10^9\ \mathrm{cells/L}$:

$$
\begin{aligned}
\text{Baseline:}\quad
  \mathrm{OTR}_{\max} &= 5.0\ \mathrm{h^{-1}} \times (0.2 - 0.05)\ \mathrm{mmol/L}
                       = 0.75\ \mathrm{mmol/(L\cdot h)}, \\[4pt]
  X_{\max} &= \frac{0.75\ \mathrm{mmol/(L\cdot h)}}{2.0 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)}}
            = 3.75 \times 10^9\ \mathrm{cells/L}
            = 3.75 \times 10^6\ \mathrm{cells/mL}, \\[6pt]
\text{Doubled } k_L a\text{:}\quad
  X_{\max} &= 2 \times (3.75 \times 10^6\ \mathrm{cells/mL})
            = 7.50 \times 10^6\ \mathrm{cells/mL}, \\[6pt]
50\%\ \mathrm{O}_2\ (C^* = 0.5)\text{:}\quad
  \mathrm{OTR}_{\max} &= 5.0 \times (0.5 - 0.05) = 2.25\ \mathrm{mmol/(L\cdot h)}, \\[4pt]
  X_{\max} &= \frac{2.25}{2.0 \times 10^{-10}}\ \mathrm{cells/L}
            = 1.125 \times 10^{10}\ \mathrm{cells/L}
            = 1.125 \times 10^7\ \mathrm{cells/mL}, \\[6pt]
\text{Overloaded check:}\quad
  \mathrm{OUR} &= (2.0 \times 10^{-10})(8 \times 10^9)
                = 1.60\ \mathrm{mmol/(L\cdot h)} > 0.75\ \mathrm{mmol/(L\cdot h)}.
\end{aligned}
$$

A culture at $8 \times 10^6\ \mathrm{cells/mL}$ requires $\mathrm{OUR} = 1.60\ \mathrm{mmol/(L\cdot h)}$, which exceeds the $0.75\ \mathrm{mmol/(L\cdot h)}$ that the baseline vessel can deliver at $C_{\mathrm{crit}}$.

## Limits of this lesson

The numbers are synthetic and the arithmetic is steady-state. The lesson is not an operating procedure for any bioreactor and does not cover carbon dioxide, pH, shear thresholds or scale-up beyond oxygen.
