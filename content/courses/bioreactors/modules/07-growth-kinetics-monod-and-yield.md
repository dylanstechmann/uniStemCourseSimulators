# Growth kinetics: Monod saturation, yield and what limits a batch

The growth of a culture on a plentiful nutrient is exponential, and for a first estimate of a doubling time that is enough. It is not enough to say how far a culture can grow in a batch, how its rate changes as the nutrient runs down, or when a different design is needed. This lesson adds two ideas to the exponential model: that the specific growth rate saturates with the concentration of a limiting nutrient (Monod kinetics), and that a nutrient supports a fixed amount of new biomass (the yield). Together they bound how much biomass a batch can make and how quickly. All values are synthetic and chosen for round numbers; they describe no particular cell line.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the specific growth rate from Monod kinetics and the nutrient level that gives a target fraction of the maximum rate.
2. Compute the yield-limited maximum cell density and the minimum time to reach it.
3. Evaluate what the single-nutrient Monod model and a constant yield leave out for animal cell culture.

## Monod kinetics

The specific growth rate $\mu$ ($\mathrm{h^{-1}}$) depends hyperbolically on the concentration $S$ of the single limiting nutrient according to the Monod equation:

$$
\begin{aligned}
\mu(S) &= \mu_{\max}\,\frac{S}{K_s + S}, \\[6pt]
\text{Asymptotic regimes:}\quad
  \mu(S) &\approx \frac{\mu_{\max}}{K_s}\,S \quad (S \ll K_s), \qquad
  \mu(S) \approx \mu_{\max} \quad (S \gg K_s),
\end{aligned}
$$

where $\mu_{\max}$ is the maximum specific growth rate at saturating $S$ and $K_s$ is the half-saturation constant—the substrate concentration at which $\mu(K_s) = \tfrac{1}{2}\mu_{\max}$. Inverting the Monod law for any target fraction $f = \mu/\mu_{\max} \in (0, 1)$ gives the required substrate concentration:

$$
f = \frac{S}{K_s + S}
  \iff f K_s + f S = S
  \iff S(f) = \frac{f}{1 - f}\,K_s.
$$

**Synthetic values:** $\mu_{\max} = 0.04\ \mathrm{h^{-1}}$ (a minimum doubling time of $t_{d,\min} = \ln 2 / 0.04 \approx 17.3\ \mathrm{h}$) and $K_s = 0.5\ \mathrm{mM}$ glucose. Evaluating at $S = 5\ \mathrm{mM}$ and solving for $f = 0.90$ ($90\%$ of maximum):

$$
\begin{aligned}
\mu(5\ \mathrm{mM}) &= 0.04 \times \frac{5}{0.5 + 5}
                     = 0.04 \times \frac{10}{11}
                     \approx 0.0364\ \mathrm{h^{-1}} \quad (91\%\ \text{of }\mu_{\max}), \\[4pt]
t_d(5\ \mathrm{mM}) &= \frac{\ln 2}{0.0364\ \mathrm{h^{-1}}} \approx 19.1\ \mathrm{h}, \\[6pt]
S(0.90) &= \frac{0.90}{1 - 0.90}\,K_s = 9 K_s = 9(0.5\ \mathrm{mM}) = 4.5\ \mathrm{mM}.
\end{aligned}
$$

The curve is steep at low $S$ and flat at high $S$: a culture fed well above $K_s$ grows at nearly its maximum rate, and its rate falls sharply only when the nutrient is almost gone.

## Yield and the maximum cell density

When substrate consumption builds biomass in a roughly fixed stoichiometric ratio, the **yield coefficient** $Y_{X/S}$ couples the batch differential balances for biomass and substrate:

$$
\begin{aligned}
\frac{\mathrm{d}X}{\mathrm{d}t} &= \mu(S)\,X, \qquad
\frac{\mathrm{d}S}{\mathrm{d}t} = -\frac{\mu(S)}{Y_{X/S}}\,X
  \implies \frac{\mathrm{d}X}{\mathrm{d}S} = -Y_{X/S}, \\[6pt]
X(S) &= X_0 + Y_{X/S}\,(S_0 - S)
  \implies X_{\max} = X_0 + Y_{X/S}\,(S_0 - S_{\min}),
\end{aligned}
$$

where $X_0$ and $S_0$ are the starting cell density and substrate concentration, and $S_{\min}$ is the residual concentration at which growth stops. With a synthetic yield $Y_{X/S} = 1.5 \times 10^5\ \mathrm{cells/mL}$ per $\mathrm{mM}$ of glucose consumed, $X_0 = 2.0 \times 10^5\ \mathrm{cells/mL}$, $S_0 = 20\ \mathrm{mM}$, and $S_{\min} = 1\ \mathrm{mM}$:

$$
\begin{aligned}
X_{\max} &= 2.0 \times 10^5 + (1.5 \times 10^5)(20 - 1)
          = 2.0 \times 10^5 + 2.85 \times 10^6
          = 3.05 \times 10^6\ \mathrm{cells/mL}, \\[4pt]
\frac{X_{\max}}{X_0} &= \frac{3.05 \times 10^6}{2.0 \times 10^5} = 15.25\text{-fold increase}, \\[6pt]
t_{\min} &= \frac{1}{\mu_{\max}}\ln\!\left(\frac{X_{\max}}{X_0}\right)
          = \frac{\ln(15.25)}{0.04\ \mathrm{h^{-1}}}
          \approx 68.1\ \mathrm{h}.
\end{aligned}
$$

Because $\mu(S) < \mu_{\max}$ at every finite concentration—and slows further near exhaustion—integrating the exact coupled Monod batch trajectory proves that $t_{\min} = 68.1\ \mathrm{h}$ is strictly a lower bound (and real cultures also include a lag phase):

$$
\begin{aligned}
\frac{\mathrm{d}X}{\mathrm{d}t} &= \mu_{\max}\,\frac{S_0 - (X - X_0)/Y_{X/S}}{K_s + S_0 - (X - X_0)/Y_{X/S}}\,X < \mu_{\max} X, \\[6pt]
t_{\mathrm{exact}} &= \frac{1}{\mu_{\max}} \int_{X_0}^{X_{\max}} \left(1 + \frac{K_s}{S_0 - (X - X_0)/Y_{X/S}}\right)\frac{\mathrm{d}X}{X}
                    > \frac{1}{\mu_{\max}}\ln\!\left(\frac{X_{\max}}{X_0}\right) = t_{\min}.
\end{aligned}
$$

Doubling the starting glucose to $S_0 = 40\ \mathrm{mM}$ raises the yield-limited ceiling to $X_{\max} = 2.0 \times 10^5 + (1.5 \times 10^5)(39) = 6.05 \times 10^6\ \mathrm{cells/mL}$ (about double), but the culture reaches it only if nothing else stops growth first; lactate and ammonia accumulation are common reasons that it does not.

## The shape of a batch

A batch passes through a **lag** phase while cells adapt, an **exponential** phase near $\mu_{\max}$, a **deceleration** phase as nutrients fall or products accumulate, a **stationary** phase, and a **decline** phase. The yield-limited $X_{\max}$ is the density at which the nutrient would be gone. In animal cell culture, growth often stops earlier for another reason: lactate and ammonia accumulate, pH falls, oxygen runs short, or a second nutrient (such as glutamine) runs out. Then $X_{\max}$ is an upper bound, not a prediction, and the single-nutrient, constant-yield model cannot say which factor limits.

Furthermore, cells consume substrate for non-growth maintenance even when $\mu$ is small. In the Pirt maintenance model, total specific uptake splits into growth-associated and maintenance terms, causing the observed yield $Y_{\mathrm{obs}} = \mu / q_S$ to decline whenever growth slows:

$$
q_S = \frac{\mu}{Y_{X/S}^{\mathrm{true}}} + m_S
  \implies Y_{\mathrm{obs}}(\mu) = \frac{\mu}{q_S} = \frac{Y_{X/S}^{\mathrm{true}}}{1 + m_S Y_{X/S}^{\mathrm{true}} / \mu} < Y_{X/S}^{\mathrm{true}}.
$$

That is why a batch curve is measured, not purely computed, and why the Monod–yield model's primary value is clarifying how rates and limits scale.

## Common mistakes

- Treating the growth rate $\mu$ as proportional to the nutrient concentration $S$ at all concentrations.
- Using a doubling time measured at saturating nutrient ($S \gg K_s$) for a culture near depletion.
- Taking $X_{\max}$ from the yield as a prediction when another factor stops growth first.
- Forgetting the cells already present ($X_0$) when computing the final density.
- Mixing $\mathrm{mM}$ and $\mathrm{mol/L}$, or $\mathrm{cells/mL}$ and $\mathrm{cells/L}$, in the yield.
- Counting the lag phase as part of the exponential growth time.

## Worked example

**Problem.** A synthetic culture has $\mu_{\max} = 0.05\ \mathrm{h^{-1}}$, $K_s = 1.0\ \mathrm{mM}$, $Y_{X/S} = 1.0 \times 10^5\ \mathrm{cells/mL}$ per $\mathrm{mM}$, $S_0 = 10\ \mathrm{mM}$, $X_0 = 3.0 \times 10^5\ \mathrm{cells/mL}$, and stops growing at $S_{\min} = 0.5\ \mathrm{mM}$. Find $\mu$ at $2\ \mathrm{mM}$, the nutrient level for $80\%$ of $\mu_{\max}$, the maximum density, and the minimum time.

$$
\begin{aligned}
\text{Step 1 (growth rate at } 2\ \mathrm{mM}\text{):}\quad
  \mu &= 0.05 \times \frac{2}{1.0 + 2} = \frac{0.10}{3.0} \approx 0.0333\ \mathrm{h^{-1}}, \\[6pt]
\text{Step 2 (80\% of maximum):}\quad
  S &= \frac{0.8}{1 - 0.8}\,K_s = 4 K_s = 4(1.0\ \mathrm{mM}) = 4.0\ \mathrm{mM}, \\[6pt]
\text{Step 3 (maximum density):}\quad
  X_{\max} &= 3.0 \times 10^5 + (1.0 \times 10^5)(10 - 0.5)
            = 1.25 \times 10^6\ \mathrm{cells/mL}, \\[6pt]
\text{Step 4 (minimum time):}\quad
  t_{\min} &= \frac{1}{0.05}\ln\!\left(\frac{1.25 \times 10^6}{3.0 \times 10^5}\right)
            = \frac{\ln(4.167)}{0.05} \approx 28.5\ \mathrm{h}.
\end{aligned}
$$

The minimum time of $28.5\ \mathrm{h}$ assumes growth remains at the maximum rate $\mu_{\max}$ throughout and is therefore a lower bound.

## Limits of this lesson

All numbers are synthetic. Monod kinetics describes growth on a single limiting nutrient with a constant yield; animal cells have several nutrients, inhibitory products and changing yields, and the curve is usually measured. The lesson says nothing about any real cell line or process.
