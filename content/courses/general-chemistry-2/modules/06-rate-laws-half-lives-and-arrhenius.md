# Rate laws in practice: integrated forms, half-lives, Arrhenius temperature dependence and how to tell the order

Reactions that matter in biology and in the lab, from drug and reagent breakdown to protein unfolding and the slow chemical damage that accumulates in long-lived molecules, are described by rate laws. This lesson uses the integrated rate laws to predict how much remains after a time, shows how to determine reaction order from data, and uses the Arrhenius equation to extract an activation energy and predict rates at other temperatures, including why cold storage works.

## Learning objectives

By the end of this lesson, you should be able to:

1. Use integrated first- and second-order rate laws to compute remaining concentration and half-life.
2. Determine reaction order from concentration-time data by choosing the transformation that gives a straight line.
3. Calculate an activation energy from rate constants at two temperatures and predict a rate constant at a third temperature.

## Integrated rate laws

For a **first-order** reaction in reactant $\mathrm{A}$, separating variables and integrating from $[\mathrm{A}]_0$ at $t = 0$ to $[\mathrm{A}]_t$ at time $t$ yields exponential decay and a concentration-independent half-life:

$$
\begin{aligned}
-\frac{\mathrm{d}[\mathrm{A}]}{\mathrm{d}t} &= k[\mathrm{A}]
  \implies \ln\!\left(\frac{[\mathrm{A}]_t}{[\mathrm{A}]_0}\right) = -k t
  \iff [\mathrm{A}]_t = [\mathrm{A}]_0\,e^{-k t}, \\[6pt]
t_{1/2} &= \frac{\ln 2}{k}
         = \frac{\ln 2}{0.0231\ \mathrm{min^{-1}}} \approx 30.0\ \mathrm{min}, \\[4pt]
\frac{[\mathrm{A}]_{60}}{[\mathrm{A}]_0} &= e^{-(0.0231\ \mathrm{min^{-1}})(60\ \mathrm{min})} = 0.250 \quad (25.0\% \text{ remains}).
\end{aligned}
$$

Every half-life halves what remains. With $k = 0.0231\ \mathrm{min^{-1}}$, $t_{1/2} = 30.0\ \mathrm{min}$, and after $60\ \mathrm{minutes}$ ($2$ half-lives) $25.0\%$ remains.

For a **second-order** reaction in one reactant $\mathrm{B}$, integrating $[\mathrm{B}]^{-2}\,\mathrm{d}[\mathrm{B}] = -k\,\mathrm{d}t$ yields a linear reciprocal law whose half-life depends inversely on the starting concentration:

$$
\begin{aligned}
-\frac{\mathrm{d}[\mathrm{B}]}{\mathrm{d}t} &= k[\mathrm{B}]^2
  \implies \frac{1}{[\mathrm{B}]_t} - \frac{1}{[\mathrm{B}]_0} = k t
  \iff [\mathrm{B}]_t = \frac{[\mathrm{B}]_0}{1 + k[\mathrm{B}]_0 t}, \\[6pt]
t_{1/2} &= \frac{1}{k[\mathrm{B}]_0}
         = \frac{1}{(0.5\ \mathrm{L\ mol^{-1}\ s^{-1}})(0.02\ \mathrm{mol\ L^{-1}})} = 100\ \mathrm{s}.
\end{aligned}
$$

At lower concentration the reaction slows more, so each successive half-life doubles. With $k = 0.5\ \mathrm{L\ mol^{-1}\ s^{-1}}$ and $[\mathrm{B}]_0 = 0.02\ \mathrm{M}$, $t_{1/2} = 100\ \mathrm{s}$.

A **zero-order** process has a constant rate independent of reactant concentration, so concentration falls linearly until depletion:

$$
-\frac{\mathrm{d}[\mathrm{A}]}{\mathrm{d}t} = k
  \implies [\mathrm{A}]_t = [\mathrm{A}]_0 - k t, \qquad t_{1/2} = \frac{[\mathrm{A}]_0}{2k}.
$$

Enzyme-catalyzed reactions at saturating substrate ($[\mathrm{S}] \gg K_m$) behave this way, which is why the concentration curve in such cases is a straight line until the substrate falls toward $K_m$.

## Finding the order from data

**Synthetic data** for the decomposition of a compound $\mathrm{A}$ (concentration in $\mathrm{mM}$):

| $t\ (\mathrm{min})$ | $[\mathrm{A}]\ (\mathrm{mM})$ |
|---:|---:|
| 0 | 1.0 |
| 10 | 0.794 |
| 20 | 0.63 |
| 40 | 0.397 |
| 60 | 0.25 |

Plot three transformations against time $t$: $[\mathrm{A}]_t$ (zero order, slope $-k$), $\ln[\mathrm{A}]_t$ (first order, slope $-k$), and $1/[\mathrm{A}]_t$ (second order, slope $+k$). The transformation that gives a straight line identifies the order, and its slope gives $k$:

$$
\begin{aligned}
\text{Zero order:}\quad & [\mathrm{A}]_t = [\mathrm{A}]_0 - k t, \\[4pt]
\text{First order:}\quad & \ln[\mathrm{A}]_t = \ln[\mathrm{A}]_0 - k t, \qquad
  \frac{\ln(0.794) - \ln(1.0)}{10\ \mathrm{min}} = \frac{-0.2307}{10\ \mathrm{min}} \approx -0.0231\ \mathrm{min^{-1}}, \\[4pt]
\text{Second order:}\quad & \frac{1}{[\mathrm{A}]_t} = \frac{1}{[\mathrm{A}]_0} + k t.
\end{aligned}
$$

Here $\ln[\mathrm{A}]_t$ falls by $0.0231$ per minute at every interval: $\ln(0.794) - \ln(1.0) = -0.2307$ over $10\ \mathrm{min}$, and the same per-minute slope holds for each later interval to rounding. The constant half-life is a quick check: about $30\ \mathrm{minutes}$ from $1.00$ to $0.50\ \mathrm{mM}$, as from $0.50$ to $0.25\ \mathrm{mM}$ would be. Data that span less than one half-life can look straight in all three plots, so a test of order needs the reaction followed far enough.

## Temperature and the Arrhenius equation

Rate constants usually rise steeply with absolute temperature $T$ (in kelvin):

$$
k(T) = A\,e^{-E_a / (R T)}
  \implies \ln\!\left(\frac{k_2}{k_1}\right) = \frac{E_a}{R}\left(\frac{1}{T_1} - \frac{1}{T_2}\right).
$$

**Synthetic measurements:** $k_1 = 1.0 \times 10^{-3}\ \mathrm{s^{-1}}$ at $25\ ^\circ\mathrm{C}$ ($T_1 = 298.15\ \mathrm{K}$) and $k_2 = 2.6 \times 10^{-3}\ \mathrm{s^{-1}}$ at $37\ ^\circ\mathrm{C}$ ($T_2 = 310.15\ \mathrm{K}$). Solving for the activation energy $E_a$ and the biological $Q_{10}$ temperature factor:

$$
\begin{aligned}
E_a &= \frac{R \ln(k_2 / k_1)}{\dfrac{1}{T_1} - \dfrac{1}{T_2}}
     = \frac{\left(8.314\ \mathrm{J\ mol^{-1}\ K^{-1}}\right)\ln(2.6)}{\dfrac{1}{298.15\ \mathrm{K}} - \dfrac{1}{310.15\ \mathrm{K}}}
     \approx 61{,}200\ \mathrm{J\ mol^{-1}} = 61.2\ \mathrm{kJ\ mol^{-1}}, \\[6pt]
Q_{10} &= \left(\frac{k_2}{k_1}\right)^{10/(T_2 - T_1)} = (2.6)^{10/12} \approx 2.22.
\end{aligned}
$$

Here $Q_{10}$ is the factor by which a rate rises for a $10\ ^\circ\mathrm{C}$ increase over the stated temperature window. $Q_{10}$ is not a constant; for a fixed $E_a$ it changes with the temperature range.

## Using Ea to predict storage

With $E_a = 61.2\ \mathrm{kJ\ mol^{-1}} = 61.2 \times 10^3\ \mathrm{J\ mol^{-1}}$ known, the rate constant at a cold-storage temperature $T_3 = 4\ ^\circ\mathrm{C} = 277.15\ \mathrm{K}$ follows from the two-temperature Arrhenius ratio:

$$
\begin{aligned}
k(277.15\ \mathrm{K})
  &= \left(1.0 \times 10^{-3}\ \mathrm{s^{-1}}\right)
     \exp\!\left[-\frac{61.2 \times 10^3\ \mathrm{J\ mol^{-1}}}{8.314\ \mathrm{J\ mol^{-1}\ K^{-1}}}
     \left(\frac{1}{277.15\ \mathrm{K}} - \frac{1}{298.15\ \mathrm{K}}\right)\right]
   \approx 1.54 \times 10^{-4}\ \mathrm{s^{-1}}, \\[6pt]
t_{1/2}(25\ ^\circ\mathrm{C}) &= \frac{\ln 2}{1.0 \times 10^{-3}\ \mathrm{s^{-1}}} \approx 693\ \mathrm{s} \approx 11.6\ \mathrm{min}, \qquad
t_{1/2}(4\ ^\circ\mathrm{C}) = \frac{\ln 2}{1.54 \times 10^{-4}\ \mathrm{s^{-1}}} \approx 4500\ \mathrm{s} \approx 75\ \mathrm{min}.
\end{aligned}
$$

The first-order half-life rises from $11.6\ \mathrm{min}$ at $25\ ^\circ\mathrm{C}$ to $75\ \mathrm{min}$ at $4\ ^\circ\mathrm{C}$. This is the logic of refrigerating reagents and of accelerated stability testing at high temperature. Both depend on the mechanism staying the same across the temperature range; a process with a different pathway at high temperature, such as protein unfolding, invalidates the extrapolation.

## Common mistakes

- Using Celsius instead of kelvin in the Arrhenius equation, which gives a meaningless activation energy.
- Assuming every half-life is $\ln 2 / k$; only first-order reactions have a constant half-life.
- Fitting order from data that cover only a small fraction of the reaction, where every model looks straight.
- Treating $Q_{10}$ as a property of the reaction rather than of the reaction over a stated temperature range.

## Worked example

**Problem.** A reagent loses $20\%$ of its activity in $30\ \mathrm{days}$ at $25\ ^\circ\mathrm{C}$ by first-order decay. How long until it has lost $50\%$, and what would change at a higher temperature?

$$
\begin{aligned}
\text{Step 1 (rate constant):}\quad
0.80 &= e^{-30k} \implies k = -\frac{\ln(0.80)}{30\ \mathrm{days}} \approx 0.00744\ \mathrm{day^{-1}}, \\[6pt]
\text{Step 2 (half-life):}\quad
t_{1/2} &= \frac{\ln 2}{k} = \frac{\ln 2}{0.00744\ \mathrm{day^{-1}}} \approx 93\ \mathrm{days}, \\[6pt]
\text{Step 3 (temperature scaling):}\quad
t_{1/2}(37\ ^\circ\mathrm{C}) &\approx \frac{93\ \mathrm{days}}{2.6} \approx 36\ \mathrm{days} \qquad \left(\text{for } E_a \approx 61\ \mathrm{kJ\ mol^{-1}}\right).
\end{aligned}
$$

**Step 1: rate constant.** $0.80 = e^{-30k}$, so $k = -\ln(0.80)/30 = 0.00744$ per day.

**Step 2: half-life.** $\ln 2 / 0.00744 = 93\ \mathrm{days}$.

**Step 3: temperature.** With $E_a$ of about $61\ \mathrm{kJ/mol}$ from the measurement above, warming from $25\ ^\circ\mathrm{C}$ to $37\ ^\circ\mathrm{C}$ would multiply $k$ by $2.6$, cutting the half-life to about $36\ \mathrm{days}$. The answer depends on $E_a$, so a measured value for the specific compound is needed.

## Limits of this lesson

All rate constants and data are synthetic. Real reactions may follow mixed or changing order, and Arrhenius behavior can fail when mechanisms change with temperature.
