# Thermal-Hydraulic Margins & Decay-Heat Removal

Thermal-hydraulic integration asks whether heat can be moved from the fuel to a sink without violating a declared screen. The capstone does not attempt a licensed safety analysis. It builds a small set of transparent margins: surface heat flux, coolant temperature rise, critical-heat-flux proxy, and decay-heat removal. Each margin is tied to the same geometry and power ledger used in the previous modules.

## Heat flux and coolant rise

For a fuel pin with linear heat rate $q'$ and diameter $D$, the azimuthally averaged surface heat flux is

$$q''=\frac{q'}{\pi D}.$$

This is an average, not a hot-spot value. A real pin has axial and radial peaking, spacer-grid effects, and a nonuniform circumferential temperature. The capstone uses the average because it wants the student to see the unit conversion and the coupling to coolant flow, not to hide the problem inside a peaking factor.

The coolant enthalpy rise for a single-phase channel is

$$\Delta T=\frac{P_{\text{channel}}}{\dot m c_p}.$$

If the channel receives a fraction of the total core power, $P_{\text{channel}}$ is that fraction. If the flow is shared among parallel channels, the channel mass flow is the total flow divided by the number of equivalent channels only when the channels are hydraulically identical. Parallel channels with different resistance can have very different flow, which is exactly the kind of non-uniformity the screening model omits.

A critical-heat-flux proxy compares an estimated CHF to the local heat flux,

$$\mathrm{DNBR}=\frac{q''_{\text{CHF}}}{q''_{\text{local}}}.$$

The capstone's proxy is deliberately simple: a reference CHF, a linear quality penalty, a mass-flux correction, and a declared factor. It is not a licensed CHF correlation. Its purpose is to show that a margin is a ratio of two uncertain quantities, and that a small change in either can flip a pass/fail decision.

## Decay heat after shutdown

After shutdown, fission stops but radioactive decay continues. A common screening model for decay heat is the Way-Wigner approximation. For infinite irradiation,

$$\frac{P(t)}{P_0}\approx0.0622\,t^{-0.2},$$

with $t$ in seconds after shutdown. The infinite-irradiation form overpredicts decay heat shortly after shutdown for a core that operated for a finite time. A finite-irradiation correction subtracts the contribution from the time before the irradiation began:

$$\frac{P(t)}{P_0}\approx0.0622\left[t^{-0.2}-(t+T_{\text{irr}})^{-0.2}\right],$$

where $T_{\text{irr}}$ is the irradiation time in seconds. This is still an approximation. It does not resolve individual fission products, and it is not a substitute for a decay-heat standard.

The integrated shutdown energy over an interval $[t_1,t_2]$ follows by integrating the power:

$$E=\int_{t_1}^{t_2}P(t)\,dt.$$

For the finite-irradiation form, the integral of $t^{-0.2}$ is $t^{0.8}/0.8$. The result is an algebraic expression that can be evaluated without a numerical solver. The capstone uses it to compare a one-day cooling budget with a seven-day budget. The difference is often large, which is why a single "decay heat fraction" without a time label is not a useful input.

## Margin stacking

A thermal margin is rarely a single number. The centerline temperature depends on the coolant temperature, the film coefficient, the cladding conductivity, the gap conductance, and the fuel conductivity. Each contribution is a temperature rise in series. If one contribution dominates, improving the others has little effect. The integration study should therefore report the rise contributions, not just the final temperature.

The same logic applies to decay-heat removal. A passive loop has a buoyancy head, a loop resistance, and a heat exchanger. The mass flow is not an independent input; it is a result of the balance between buoyancy and friction. A screening estimate can use a lumped resistance model, but it must say that the flow is model-derived and that the loop is assumed to be single-phase and free of gas binding.

## Derivation

Start with steady-state energy conservation for a coolant channel. Enthalpy in plus heat added equals enthalpy out:

$$\dot m c_p T_{\text{in}}+P_{\text{channel}}=\dot m c_p T_{\text{out}}.$$

Rearranging gives the temperature rise. The derivation assumes constant $c_p$, no phase change, no axial conduction, and no heat loss. If the channel is part of a parallel bundle, the same equation applies to each channel with its own mass flow. The total flow is the sum of the channel flows, not the product of the total flow and an assumed distribution.

For decay heat, start with the empirical Way-Wigner scaling $P/P_0=0.0622t^{-0.2}$ for infinite irradiation. For finite irradiation, superpose the decay from the start of irradiation with a negative contribution from the time before the start:

$$P(t)\propto t^{-0.2}-(t+T_{\text{irr}})^{-0.2}.$$

The constant 0.0622 is a fitted coefficient, not a derived physical constant. The integration of $t^{-0.2}$ uses the power rule, giving $t^{0.8}/0.8$. The definite integral is the difference of the antiderivative at the two endpoints.

## Fully worked example

A synthetic channel has a linear heat rate of 18 kW/m and a pin diameter of 9.5 mm. The average surface heat flux is

$$q''=\frac{18000}{\pi\times0.0095}=6.03\times10^5\ \text{W/m}^2.$$

The channel receives 50 kW and carries 0.35 kg/s of coolant with $c_p=5.5$ kJ/(kg·K). The temperature rise is

$$\Delta T=\frac{50000}{0.35\times5500}=25.97\ \text{K}.$$

If the inlet is 290 °C, the bulk outlet is 315.97 °C. A CHF proxy of 2.0 MW/m² gives a DNBR of $2.0/0.603=3.32$. That is a screening margin, not a safety conclusion.

For decay heat, take $P_0=3000$ MWt, $T_{\text{irr}}=365$ days, and $t=1$ day after shutdown. Convert both times to seconds: $t=86400$ s and $T_{\text{irr}}=3.1536\times10^7$ s. Then

$$t^{-0.2}=86400^{-0.2}=0.10297,$$

$$(t+T_{\text{irr}})^{-0.2}=(3.16224\times10^7)^{-0.2}=0.03162.$$

The decay-heat fraction is $0.0622(0.10297-0.03162)=0.004438$, so the decay power is about 13.31 MWt. The one-day integrated energy is obtained from the antiderivative; it is a useful check on a numerical integral but is not reproduced here as a single rounded number because the interval endpoints matter.

## Limits and review questions

The screen ignores axial peaking, hot channels, fouling, and two-phase effects. The decay-heat model ignores the actual fission-product inventory and the shutdown history before the declared interval. The CHF proxy is not a licensed correlation. The passive-loop estimate is not a safety qualification. These limits should appear in the memo next to the numbers, not in a footnote.

A reviewer should ask whether the reported heat flux is an average or a peak, whether the coolant flow is total or per channel, whether the decay-heat time origin is shutdown or the start of the cooling window, and whether the margin is defined against a declared screen or against a regulatory limit. The capstone accepts only the first kind of margin. A claim that a synthetic candidate is safe because it passes a teaching threshold is a category error.

## References

Link-only references and comparators; no source prose, figures, problems or data are imported:

- `nsic-doe-thermodynamics-heat-transfer` — DOE Fundamentals Handbook — Thermodynamics, Heat Transfer, and Fluid Flow, Volume 1, U.S. Department of Energy. https://www.energy.gov/sites/default/files/2026-04/DOE-HDBK-1012-92_VOL1.pdf
- `nsic-nrc-reactor-concepts` — NRC Students — Nuclear Reactor Concepts, U.S. Nuclear Regulatory Commission. https://www.nrc.gov/reading-rm/basic-ref/students.html
- `nsic-iaea-nuclear-energy` — IAEA — What is Nuclear Energy? The Fundamentals of Nuclear Power, International Atomic Energy Agency. https://www.iaea.org/newscenter/news/what-is-nuclear-energy-the-fundamentals-of-nuclear-power
