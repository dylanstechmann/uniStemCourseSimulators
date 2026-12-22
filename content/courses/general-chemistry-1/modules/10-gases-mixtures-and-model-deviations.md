# Gases, mixtures and model deviations

## Learning objectives

1. Calculate ideal-gas pressure with consistent absolute-temperature and volume units.
2. Relate mixture amounts to mole fractions and partial pressures.
3. Compare kinetic-model speed and compressibility while identifying limits of the ideal model.

## A state model with units

The ideal-gas equation $PV = nRT$ links pressure $P$, volume $V$, amount $n$, and absolute temperature $T$. It neglects intermolecular interactions and molecular excluded volume. Use kelvin rather than Celsius in its temperature factor ($T/\mathrm{K} = t/^\circ\mathrm{C} + 273.15$). Use a gas constant $R$ whose pressure–volume units match the other quantities. Its scale follows from the [NIST defining constants](https://www.nist.gov/pml/special-publication-330/sp-330-section-2) via $R = N_A k_B$, giving the rounded value $R = 8.314\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}} = 8.314\ \mathrm{Pa\cdot m^3\cdot mol^{-1}\cdot K^{-1}}$ for the calculations here:

$$
P V = n R T, \qquad R = N_A k_B \approx 8.314\ \mathrm{Pa\cdot m^3\cdot mol^{-1}\cdot K^{-1}}.
$$

For a synthetic gas sample with $n = 0.25\ \mathrm{mol}$, $T = 300\ \mathrm{K}$, and $V = 5.00\ \mathrm{L} = 0.00500\ \mathrm{m}^3$:

$$
P = \frac{n R T}{V} = \frac{(0.25\ \mathrm{mol})(8.314\ \mathrm{Pa\cdot m^3\cdot mol^{-1}\cdot K^{-1}})(300\ \mathrm{K})}{0.00500\ \mathrm{m}^3} = 124{,}710\ \mathrm{Pa} = 124.71\ \mathrm{kPa}.
$$

Using $5.00$ as though it were cubic metres would lower the result by a factor of one thousand ($10^3$). Using a Celsius number without adding the reference offset would describe neither the intended absolute temperature nor the same state.

The equation predicts state-ratio relationships under stated constraints:

$$
\frac{P_2}{P_1} = \frac{T_2}{T_1} \quad (\text{fixed } n, V), \qquad P_1 V_1 = P_2 V_2 \quad (\text{fixed } n, T).
$$

At fixed amount and volume, doubling absolute temperature ($300\ \mathrm{K} \to 600\ \mathrm{K}$) doubles pressure, giving $249.42\ \mathrm{kPa}$ at $600\ \mathrm{K}$ in this construction. At fixed amount and temperature, doubling volume halves pressure. The conditions are essential: allowing gas to escape or react changes $n$, while a temperature change can also affect phase or chemistry.

## Mixture composition

For an ideal mixture of nonreacting gases occupying total volume $V$ at temperature $T$, Dalton's law of partial pressures expresses each component's partial pressure $p_i$ in terms of its amount $n_i$ or mole fraction $y_i$:

$$
p_i = \frac{n_i R T}{V} = y_i P, \qquad y_i = \frac{n_i}{n_{\mathrm{total}}}, \qquad \sum_{i} y_i = 1, \qquad P = \sum_{i} p_i.
$$

Amount fractions sum to one. Mass fractions $w_i = m_i / m_{\mathrm{total}}$ differ when molar masses differ; a component contributing $40\%$ of the moles need not contribute $40\%$ of the mass.

Suppose the $0.25\ \mathrm{mol}$ sample contains $n_{\mathrm{A}} = 0.10\ \mathrm{mol}\ \mathrm{A}$ and $n_{\mathrm{B}} = 0.15\ \mathrm{mol}\ \mathrm{B}$. Then $y_{\mathrm{A}} = 0.10 / 0.25 = 0.4$ and $y_{\mathrm{B}} = 0.15 / 0.25 = 0.6$. At the stated temperature and volume, $p_{\mathrm{A}} = (0.4)(124.71\ \mathrm{kPa}) = 49.884\ \mathrm{kPa}$ and $p_{\mathrm{B}} = (0.6)(124.71\ \mathrm{kPa}) = 74.826\ \mathrm{kPa}$, summing to $124.71\ \mathrm{kPa}$. The component names are hypothetical and their amounts are stipulated. Neither partial pressure is the pressure that would result from inserting each gas into a different container volume.

For a reacting gas mixture, update the species amounts before computing composition. For a gas collected in contact with a liquid, the measured total pressure may include vapor. Removing that contribution needs a justified vapor-pressure value at the relevant temperature. The simple mixture equation does not establish that a real collection is dry, leak-free or at uniform temperature.

## Molecular motion and temperature

The elementary kinetic-molecular model links absolute temperature $T$ to molar translational kinetic energy $\bar{E}_{k,\mathrm{trans}} = \tfrac{1}{2} M u_{\mathrm{rms}}^2 = \tfrac{3}{2} R T$, solving directly for the root-mean-square speed $u_{\mathrm{rms}}$ (with molar mass $M$ in $\mathrm{kg/mol}$ when $R$ is in $\mathrm{J\cdot mol^{-1}\cdot K^{-1}}$):

$$
\frac{1}{2} M u_{\mathrm{rms}}^2 = \frac{3}{2} R T \implies u_{\mathrm{rms}} = \sqrt{\frac{3 R T}{M}}, \qquad \frac{u_{\mathrm{rms},1}}{u_{\mathrm{rms},2}} = \sqrt{\frac{M_2}{M_1}} \quad (\text{same } T).
$$

For a stipulated $M = 0.028\ \mathrm{kg/mol}$ and $T = 300\ \mathrm{K}$:

$$
u_{\mathrm{rms}} = \sqrt{\frac{3(8.314\ \mathrm{J\cdot mol^{-1}\cdot K^{-1}})(300\ \mathrm{K})}{0.028\ \mathrm{kg/mol}}} \approx 516.93\ \mathrm{m/s}.
$$

Substituting $28$ without converting grams to kilograms would produce a speed too small by $\sqrt{1000} \approx 31.6$.

Root-mean-square speed is not the velocity of every molecule, the mean signed velocity ($\langle \vec{v} \rangle = \vec{0}$ for a stationary gas), or the bulk flow speed. A stationary sample can have zero mean directed velocity while its molecules have large individual speeds. Different speed averages have different formulas. The model assumes an equilibrium thermal distribution; a temperature value alone does not justify applying it to every nonequilibrium flow.

At the same temperature, the RMS-speed ratio of two species equals $\sqrt{M_2 / M_1}$. A lighter species therefore has greater RMS speed under the same model. This relation does not mean heavier molecules have a lower average translational energy at that common temperature; mass and squared speed compensate in $\tfrac{1}{2} M u_{\mathrm{rms}}^2 = \tfrac{3}{2} R T$.

## A deviation diagnostic

Define the dimensionless **compressibility factor** $Z$ comparing an observed pressure $P_{\mathrm{obs}}$ to the ideal-gas model pressure $P_{\mathrm{ideal}} = nRT/V$ at the same $(n, V, T)$:

$$
Z \equiv \frac{P V}{n R T} = \frac{P_{\mathrm{obs}}}{P_{\mathrm{ideal}}}.
$$

The ideal model gives $Z = 1$. If the same synthetic state has a supplied pressure reading $P_{\mathrm{obs}} = 135.0\ \mathrm{kPa}$ rather than $P_{\mathrm{ideal}} = 124.71\ \mathrm{kPa}$, then

$$
Z = \frac{135.0\ \mathrm{kPa}}{124.71\ \mathrm{kPa}} \approx 1.082512.
$$

This expresses a departure from the ideal equation using those supplied inputs ($Z > 1$ indicates higher pressure than the ideal baseline; $Z < 1$ indicates lower pressure). It does not by itself identify a unique intermolecular mechanism or distinguish a real-gas effect from an amount, volume, temperature or pressure error.

Real-gas deviations become important in some high-density or low-temperature regimes, but no universal cutoff is specified here. A correction model must be justified for the actual substance and state. A value of $Z$ near one also does not prove that every ideal-mixture or kinetic assumption is satisfied. Agreement with one equation can coexist with other modeling errors.

## Worked example

Convert $5.00\ \mathrm{L}$ to $0.00500\ \mathrm{m}^3$, evaluate $PV = nRT$ and obtain $124.71\ \mathrm{kPa}$. Divide the specified $\mathrm{A}$ amount $0.10\ \mathrm{mol}$ by total $0.25\ \mathrm{mol}$ to obtain mole fraction $y_{\mathrm{A}} = 0.4$, then multiply by total pressure for $p_{\mathrm{A}} = 49.884\ \mathrm{kPa}$. Independently compare the supplied $135.0\ \mathrm{kPa}$ reading to ideal pressure and obtain $Z \approx 1.082512$. Finally use $M = 0.028\ \mathrm{kg/mol}$ in the RMS formula for approximately $516.93\ \mathrm{m/s}$. Pressure, composition, deviation and molecular speed are related quantities but answer different questions.

## Common mistakes and checks

Do not use Celsius as an absolute-temperature factor. Match litres or cubic metres to the gas constant $R$. Distinguish mole fraction $y_i$ from mass fraction $w_i$, partial pressure $p_i$ from total pressure $P$, and RMS speed $u_{\mathrm{rms}}$ from bulk flow. A sum of partial pressures should reproduce the ideal total ($\sum p_i = P$) under the specified mixture assumptions. A positive amount, temperature and volume should give a positive model pressure.

## Limits of this lesson

Gas amounts, species and pressure observations are synthetic. The lesson supplies no pressure-vessel setting, gas-handling procedure or measured material property. It develops introductory state and kinetic models rather than a complete real-gas equation of state. Practice checks selected calculations and conditions. Original content has substantial AI assistance; the package remains partial, unreviewed and formative-only.
