# Enzyme kinetics from data: estimating Vmax and Km, turnover, and diagnosing inhibition

Enzymes set the pace of metabolism, and most drugs, many toxins and many regulatory signals act by changing enzyme rates. Kinetic parameters are how those effects are compared. This lesson builds the Michaelis–Menten description from a synthetic rate table, extracts turnover and catalytic efficiency, and shows how competitive and noncompetitive inhibitors leave different fingerprints on the apparent parameters.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute initial rates, turnover number and catalytic efficiency from Michaelis–Menten parameters.
2. Predict apparent $K_m$ and $V_{\max}$ for competitive and pure noncompetitive inhibition and use them to diagnose an inhibitor's mode.
3. Evaluate how linearized plots and assay conditions can distort parameter estimates.

## The rate law and its assumptions

For a single-substrate enzyme ($\mathrm{E} + \mathrm{S} \xrightleftharpoons[k_{-1}]{k_1} \mathrm{ES} \xrightarrow{k_{\mathrm{cat}}} \mathrm{E} + \mathrm{P}$) measured at initial rates, with substrate in large excess over enzyme ($[\mathrm{S}]_0 \gg [\mathrm{E}]_0$) and the enzyme–substrate complex at quasi-steady state ($d[\mathrm{ES}]/dt = 0$), the rate law is

$$
\begin{aligned}
v &= \frac{V_{\max}\,[\mathrm{S}]}{K_m + [\mathrm{S}]}, \qquad V_{\max} = k_{\mathrm{cat}}\,[\mathrm{E}]_0, \\
K_m &= \frac{k_{-1} + k_{\mathrm{cat}}}{k_1} = K_s + \frac{k_{\mathrm{cat}}}{k_1},
\end{aligned}
$$

where $V_{\max} = k_{\mathrm{cat}}[\mathrm{E}]_0$ is the rate when every enzyme active site is occupied and $K_m$ is the substrate concentration that gives half of $V_{\max}$. $K_m$ is not, in general, a dissociation constant: it approaches $K_s = k_{-1}/k_1$ only when catalysis is slow compared with substrate release ($k_{\mathrm{cat}} \ll k_{-1}$).

**Synthetic rate table** ($V_{\max} = 100\;\mu\mathrm{M/min}$, $K_m = 5\;\mu\mathrm{M}$, active enzyme $[\mathrm{E}]_0 = 0.01\;\mu\mathrm{M}$):

| $[\mathrm{S}]$ ($\mu\mathrm{M}$) | $v$ ($\mu\mathrm{M/min}$) |
|---|---|
| 1 | 16.7 |
| 2.5 | 33.3 |
| 5 | 50.0 |
| 10 | 66.7 |
| 20 | 80.0 |
| 50 | 90.9 |

Evaluating the fractional saturation $v / V_{\max} = ([\mathrm{S}]/K_m) / (1 + [\mathrm{S}]/K_m)$ at multiples of $K_m$ shows how slowly the hyperbola approaches its asymptote:

$$
\begin{aligned}
[\mathrm{S}] = K_m\;(5\;\mu\mathrm{M}): &\quad \frac{v}{V_{\max}} = \frac{1}{1 + 1} = 0.500 \;(50.0\%), \\
[\mathrm{S}] = 4 K_m\;(20\;\mu\mathrm{M}): &\quad \frac{v}{V_{\max}} = \frac{4}{1 + 4} = 0.800 \;(80.0\%), \\
[\mathrm{S}] = 10 K_m\;(50\;\mu\mathrm{M}): &\quad \frac{v}{V_{\max}} = \frac{10}{1 + 10} \approx 0.909 \;(90.9\%).
\end{aligned}
$$

At $[\mathrm{S}] = K_m$ the rate is exactly half of $V_{\max}$; at four times $K_m$ it is $80\%$ of $V_{\max}$; even at ten times $K_m$ it is still only about $91\%$. Saturation is approached slowly, which is why $V_{\max}$ is hard to estimate from data that stop at moderate concentrations.

## Turnover and efficiency

The turnover number $k_{\mathrm{cat}} = V_{\max}/[\mathrm{E}]_0$ is the number of substrate molecules converted per active site per unit time. With $V_{\max} = 100\;\mu\mathrm{M/min}$ and $[\mathrm{E}]_0 = 0.01\;\mu\mathrm{M}$, converting units consistently gives both $k_{\mathrm{cat}}$ and the catalytic efficiency $k_{\mathrm{cat}}/K_m$:

$$
\begin{aligned}
k_{\mathrm{cat}} &= \frac{V_{\max}}{[\mathrm{E}]_0} = \frac{100\;\mu\mathrm{M/min}}{0.01\;\mu\mathrm{M}} = 10{,}000\;\mathrm{min}^{-1} = \frac{10{,}000}{60}\;\mathrm{s}^{-1} \approx 166.7\;\mathrm{s}^{-1}, \\
\frac{k_{\mathrm{cat}}}{K_m} &= \frac{166.7\;\mathrm{s}^{-1}}{5\;\mu\mathrm{M}} = 33.3\;\mu\mathrm{M}^{-1}\mathrm{s}^{-1} = 3.3 \times 10^7\;\mathrm{M}^{-1}\mathrm{s}^{-1}.
\end{aligned}
$$

The ratio $k_{\mathrm{cat}}/K_m$ ($33.3\;\mu\mathrm{M}^{-1}\mathrm{s}^{-1} = 3.3 \times 10^7\;\mathrm{M}^{-1}\mathrm{s}^{-1}$) is the apparent second-order rate constant at low substrate ($v \approx (k_{\mathrm{cat}}/K_m)[\mathrm{E}]_0[\mathrm{S}]$). It governs which of two competing substrates an enzyme prefers, and it has an upper limit near the aqueous diffusion-encounter rate of about $10^8$ to $10^9\;\mathrm{M}^{-1}\mathrm{s}^{-1}$. Computing $k_{\mathrm{cat}}$ requires knowing the concentration of active enzyme $[\mathrm{E}]_0$, not only total protein.

## Inhibition modes and their fingerprints

Define the binding factors $\alpha = 1 + [\mathrm{I}]/K_I$ (for binding free enzyme $\mathrm{E}$) and $\alpha' = 1 + [\mathrm{I}]/K_I'$ (for binding $\mathrm{ES}$), where $K_I$ and $K_I'$ are the inhibitor dissociation constants:

$$
\begin{aligned}
\text{General mixed:} &\quad v = \frac{V_{\max}[\mathrm{S}]}{\alpha K_m + \alpha'[\mathrm{S}]}, \qquad V_{\max,\mathrm{app}} = \frac{V_{\max}}{\alpha'}, \qquad K_{m,\mathrm{app}} = \frac{\alpha}{\alpha'}\,K_m, \\
\text{Competitive }(\alpha' = 1): &\quad v = \frac{V_{\max}[\mathrm{S}]}{\alpha K_m + [\mathrm{S}]}, \qquad \mathrm{IC}_{50} = K_I\!\left(1 + \frac{[\mathrm{S}]}{K_m}\right), \\
\text{Pure noncompetitive }(\alpha' = \alpha): &\quad v = \frac{(V_{\max}/\alpha)[\mathrm{S}]}{K_m + [\mathrm{S}]}, \qquad \mathrm{IC}_{50} = K_I, \\
\text{Uncompetitive }(\alpha = 1): &\quad v = \frac{(V_{\max}/\alpha')[\mathrm{S}]}{(K_m/\alpha') + [\mathrm{S}]}.
\end{aligned}
$$

- **Competitive** inhibitors bind the free enzyme at the substrate site. Apparent $K_m$ rises to $\alpha K_m$; $V_{\max}$ is unchanged because enough substrate outcompetes the inhibitor.
- **Pure noncompetitive** inhibitors bind free enzyme and enzyme–substrate complex equally at another site. Apparent $V_{\max}$ falls to $V_{\max}/\alpha$; $K_m$ is unchanged.
- **Uncompetitive** inhibitors bind only the enzyme–substrate complex; both apparent $V_{\max}$ and apparent $K_m$ fall by $\alpha'$.
- **Mixed** inhibitors change both parameters by different factors ($\alpha \neq \alpha'$).

With $[\mathrm{I}] = 4\;\mu\mathrm{M}$ and $K_I = 2\;\mu\mathrm{M}$, we have $\alpha = 1 + 4/2 = 3$. At $[\mathrm{S}] = 20\;\mu\mathrm{M}$, comparing uninhibited, competitive, and pure noncompetitive rates gives

$$
\begin{aligned}
v_{\mathrm{uninh}} &= \frac{100 \times 20}{5 + 20} = 80.0\;\mu\mathrm{M/min}, \\
v_{\mathrm{comp}} &= \frac{100 \times 20}{(3 \times 5) + 20} = \frac{2000}{35} \approx 57.1\;\mu\mathrm{M/min} \qquad (K_{m,\mathrm{app}} = 15\;\mu\mathrm{M}), \\
v_{\mathrm{noncomp}} &= \frac{(100/3) \times 20}{5 + 20} = \frac{33.33 \times 20}{25} \approx 26.7\;\mu\mathrm{M/min} \qquad (V_{\max,\mathrm{app}} = 33.3\;\mu\mathrm{M/min}).
\end{aligned}
$$

The same $\alpha$ causes different losses depending on mode and substrate level, which—via the Cheng–Prusoff relation $\mathrm{IC}_{50} = K_I(1 + [\mathrm{S}]/K_m)$—is why an $\mathrm{IC}_{50}$ measured at one substrate concentration does not transfer to another for a competitive inhibitor.

## Estimating parameters honestly

Taking the reciprocal of the inhibited rate law yields the double-reciprocal (Lineweaver–Burk) equation and its first-order measurement-error propagation:

$$
\begin{aligned}
\frac{1}{v} &= \left(\frac{\alpha K_m}{V_{\max}}\right)\frac{1}{[\mathrm{S}]} + \frac{\alpha'}{V_{\max}}, \\
\sigma_{1/v} &\approx \left|\frac{d(1/v)}{dv}\right|\sigma_v = \frac{\sigma_v}{v^2}.
\end{aligned}
$$

Plotting $1/v$ against $1/[\mathrm{S}]$ yields a straight line with slope $\alpha K_m / V_{\max}$ and $y$-intercept $\alpha'/V_{\max}$ (uninhibited slope $K_m/V_{\max}$ and intercept $1/V_{\max}$). It is useful for showing inhibition patterns visually but poor for parameter estimation: because $\sigma_{1/v} \propto 1/v^2$, taking reciprocals strongly magnifies the errors of the lowest-rate points, which then dominate an unweighted linear fit. Nonlinear least-squares fitting of the hyperbola to untransformed data, with substrate concentrations spread around $K_m$ (from roughly $0.2\,K_m$ to $5\,K_m$ or higher), gives better estimates. Initial rates must actually be initial: if more than about $10\%$ of substrate is consumed, or product inhibits, the rates are underestimated.

## Common mistakes

- Treating $K_m$ as a plain dissociation constant, which holds only when catalysis is slow compared with substrate release.
- Reading $V_{\max}$ from data that stop at moderate substrate concentrations, where the rate is still well below saturation.
- Trusting the intercepts of an unweighted Lineweaver–Burk line, because taking reciprocals magnifies the error of the lowest-rate points.
- Using rates measured after more than about $10\%$ of the substrate is consumed, or with product inhibition, as if they were initial rates.
- Comparing inhibitors by $\mathrm{IC}_{50}$ values measured at different substrate concentrations, which is not valid for a competitive inhibitor.
- Computing $k_{\mathrm{cat}}$ from total protein instead of the concentration of active enzyme.

## Worked example

**Problem.** Two synthetic inhibitors each halve the rate at $[\mathrm{S}] = 5\;\mu\mathrm{M}$ (from $50$ to $25\;\mu\mathrm{M/min}$). Inhibitor $\mathrm{P}$ is competitive with $\alpha = 3$; inhibitor $\mathrm{Q}$ is pure noncompetitive with $\alpha = 2$. Which measurement would tell them apart?

**Step 1: check the low-substrate point ($[\mathrm{S}] = 5\;\mu\mathrm{M}$).**

$$
\begin{aligned}
v_{\mathrm{P}}(5\;\mu\mathrm{M}) &= \frac{100 \times 5}{(3 \times 5) + 5} = \frac{500}{20} = 25.0\;\mu\mathrm{M/min}, \\
v_{\mathrm{Q}}(5\;\mu\mathrm{M}) &= \frac{(100/2) \times 5}{5 + 5} = \frac{250}{10} = 25.0\;\mu\mathrm{M/min}.
\end{aligned}
$$

At this substrate level the two are indistinguishable.

**Step 2: go to high substrate ($[\mathrm{S}] = 50\;\mu\mathrm{M} = 10\,K_m$).**

$$
\begin{aligned}
v_{\mathrm{uninh}}(50\;\mu\mathrm{M}) &= \frac{100 \times 50}{5 + 50} \approx 90.9\;\mu\mathrm{M/min}, \\
v_{\mathrm{P}}(50\;\mu\mathrm{M}) &= \frac{100 \times 50}{15 + 50} = \frac{5000}{65} \approx 76.9\;\mu\mathrm{M/min}, \\
v_{\mathrm{Q}}(50\;\mu\mathrm{M}) &= \frac{50 \times 50}{5 + 50} = \frac{2500}{55} \approx 45.5\;\mu\mathrm{M/min}.
\end{aligned}
$$

With $\mathrm{P}$ the rate recovers to $76.9\;\mu\mathrm{M/min}$ because high substrate outcompetes the inhibitor; with $\mathrm{Q}$ it stays at $45.5\;\mu\mathrm{M/min}$ because half the enzyme remains effectively unavailable however much substrate is added.

**Step 3: conclude.** A single-concentration potency measurement cannot reveal mechanism. Rates across a range of substrate concentrations, fitted to the hyperbola with and without inhibitor, show which parameter the inhibitor changes.

## Limits of this lesson

All rates are synthetic. Real enzymes may show cooperativity, substrate inhibition, multiple substrates or tight-binding inhibitors where the simple equations fail.
