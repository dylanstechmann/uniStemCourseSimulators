# Continuous and perfused culture: chemostat steady states, washout and cell-specific perfusion

A batch culture ends when its nutrients run out. A continuous culture avoids that by feeding fresh medium and removing culture at the same rate, so that a steady state is reached in which growth exactly replaces what is removed. The two design questions are how fast a culture can be fed before the cells wash out of the vessel, and what feed rate gives the most output. The same arithmetic applies, with a twist, to the perfusion cultures that retain the cells and remove only spent medium, which is the setting of the package's case. This lesson derives the steady states of a chemostat from Monod kinetics, finds the washout rate and the rate of maximum productivity, and then states the corresponding rule for perfusion. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute the steady-state nutrient and cell concentrations of a chemostat and the washout dilution rate.
2. Find the dilution rate that maximizes cell output and compare operating points.
3. Compute cell-specific perfusion rates and evaluate what they require of a perfused culture.

## The chemostat

Fresh sterile medium with nutrient concentration $S_0$ enters a constant-volume, well-mixed vessel of volume $V$ at volumetric flow $F$, and culture leaves at the same flow $F$. Defining the **dilution rate** $D = F/V$ ($\mathrm{h^{-1}}$) and the mean residence time $\tau = 1/D$ ($\mathrm{h}$), the unsteady biomass and substrate balances are

$$
\begin{aligned}
\frac{\mathrm{d}X}{\mathrm{d}t} &= \bigl(\mu(S) - D\bigr) X, \\[6pt]
\frac{\mathrm{d}S}{\mathrm{d}t} &= D(S_0 - S) - \frac{\mu(S)}{Y}\,X.
\end{aligned}
$$

At a nontrivial steady state ($X_{\mathrm{ss}} > 0$, $\mathrm{d}X/\mathrm{d}t = \mathrm{d}S/\mathrm{d}t = 0$), specific growth rate must match dilution rate ($\mu(S_{\mathrm{ss}}) = D$). Substituting the Monod law $\mu(S_{\mathrm{ss}}) = \mu_{\max} S_{\mathrm{ss}} / (K_s + S_{\mathrm{ss}}) = D$ and solving for $S_{\mathrm{ss}}$ and $X_{\mathrm{ss}}$ gives:

$$
\begin{aligned}
\frac{\mu_{\max} S_{\mathrm{ss}}}{K_s + S_{\mathrm{ss}}} = D
  &\implies S_{\mathrm{ss}} = \frac{D K_s}{\mu_{\max} - D}, \\[6pt]
D(S_0 - S_{\mathrm{ss}}) = \frac{D}{Y}\,X_{\mathrm{ss}}
  &\implies X_{\mathrm{ss}} = Y\,(S_0 - S_{\mathrm{ss}})
                           = Y\!\left(S_0 - \frac{D K_s}{\mu_{\max} - D}\right).
\end{aligned}
$$

**Synthetic values:** $\mu_{\max} = 0.04\ \mathrm{h^{-1}}$, $K_s = 0.5\ \mathrm{mM}$, $S_0 = 20\ \mathrm{mM}$, and $Y = 1.5 \times 10^5\ \mathrm{cells/mL}$ per $\mathrm{mM}$. Comparing two dilution rates ($D = 0.02\ \mathrm{h^{-1}}$, residence time $\tau = 50\ \mathrm{h}$, and $D = 0.03\ \mathrm{h^{-1}}$, residence time $\tau = 33.3\ \mathrm{h}$):

$$
\begin{aligned}
D = 0.02\ \mathrm{h^{-1}}:\quad
  S_{\mathrm{ss}} &= \frac{0.02 \times 0.5}{0.04 - 0.02} = 0.50\ \mathrm{mM}, &
  X_{\mathrm{ss}} &= (1.5 \times 10^5)(20 - 0.50) = 2.925 \times 10^6\ \mathrm{cells/mL}, \\[6pt]
D = 0.03\ \mathrm{h^{-1}}:\quad
  S_{\mathrm{ss}} &= \frac{0.03 \times 0.5}{0.04 - 0.03} = 1.50\ \mathrm{mM}, &
  X_{\mathrm{ss}} &= (1.5 \times 10^5)(20 - 1.50) = 2.775 \times 10^6\ \mathrm{cells/mL}.
\end{aligned}
$$

Notice that raising $D$ increases the residual nutrient $S_{\mathrm{ss}}$ and lowers the steady-state cell density $X_{\mathrm{ss}}$.

## Washout

A positive steady state ($X_{\mathrm{ss}} > 0$) exists only while $S_{\mathrm{ss}} < S_0$, i.e., while $D$ stays below the maximum growth rate supported by the feed concentration $S_0$. Setting $S_{\mathrm{ss}} = S_0$ gives the **critical (washout) dilution rate** $D_{\mathrm{crit}}$:

$$
D_{\mathrm{crit}}
  = \mu(S_0)
  = \frac{\mu_{\max} S_0}{K_s + S_0}
  = \frac{0.04 \times 20}{0.5 + 20}
  \approx 0.0390\ \mathrm{h^{-1}}.
$$

Whenever $D \ge D_{\mathrm{crit}}$, $\mu(S) - D < 0$ for every $S \le S_0$, so cells are removed faster than they can divide even at the full feed concentration and the culture **washes out** toward $(X, S) = (0, S_0)$. Because $S_0$ is finite, $D_{\mathrm{crit}} < \mu_{\max}$. A chemostat is therefore always operated below $D_{\mathrm{crit}}$ with a safety margin, since a disturbance that lowers $\mu$ temporarily can push the culture past washout.

## Output and the best dilution rate

The volumetric biomass output (productivity) is $P_X(D) = D X_{\mathrm{ss}}(D)$. Raising $D$ increases the flow factor $D$ while lowering $X_{\mathrm{ss}}$, creating an interior maximum. Differentiating $P_X(D)$ with respect to $D$ and setting the derivative to zero yields the optimal dilution rate $D_{\mathrm{opt}}$:

$$
\begin{aligned}
P_X(D) &= D X_{\mathrm{ss}}(D)
        = Y\!\left(D S_0 - \frac{D^2 K_s}{\mu_{\max} - D}\right), \\[6pt]
\frac{\mathrm{d}P_X}{\mathrm{d}D} = 0
  &\iff S_0 - K_s\,\frac{2D(\mu_{\max} - D) + D^2}{(\mu_{\max} - D)^2} = 0
   \iff \frac{K_s + S_0}{K_s} = \frac{\mu_{\max}^2}{(\mu_{\max} - D)^2}, \\[6pt]
D_{\mathrm{opt}} &= \mu_{\max}\!\left(1 - \sqrt{\frac{K_s}{K_s + S_0}}\right)
                  = 0.04\left(1 - \sqrt{\frac{0.5}{20.5}}\right)
                  \approx 0.0338\ \mathrm{h^{-1}}.
\end{aligned}
$$

Evaluating volumetric output across the three operating points:

$$
\begin{aligned}
D = 0.02\ \mathrm{h^{-1}}:\quad P_X &= (0.02)(2.925 \times 10^6) = 5.85 \times 10^4\ \mathrm{cells/(mL\cdot h)}, \\[4pt]
D = 0.03\ \mathrm{h^{-1}}:\quad P_X &= (0.03)(2.775 \times 10^6) = 8.32 \times 10^4\ \mathrm{cells/(mL\cdot h)}, \\[4pt]
D = D_{\mathrm{opt}} \approx 0.0338\ \mathrm{h^{-1}}:\quad
  S_{\mathrm{ss}} &\approx 2.70\ \mathrm{mM}, \quad
  X_{\mathrm{ss}} \approx 2.595 \times 10^6\ \mathrm{cells/mL}, \quad
  P_X \approx 8.76 \times 10^4\ \mathrm{cells/(mL\cdot h)}.
\end{aligned}
$$

Operating right at $D_{\mathrm{opt}}$ is rarely wise in practice, because $D_{\mathrm{opt}} = 0.0338\ \mathrm{h^{-1}}$ sits close to the washout cliff ($D_{\mathrm{crit}} = 0.0390\ \mathrm{h^{-1}}$), and commercial processes usually optimize secreted product rather than biomass flux alone.

## Perfusion with cell retention

In a perfusion culture a membrane, filter, or settling device returns cells to the vessel while spent medium leaves, so ideal complete retention decouples hydraulic dilution $D$ from viable-cell export. Finite leakage, bleed, and death still require a viable balance; the [retention/maintenance reading](retention-maintenance-and-viable-balances.md) develops that distinction with invented normalized inputs.

One nutrient-supply metric is the **cell-specific perfusion rate ($\mathrm{CSPR}$)**: the volume of fresh medium fed per cell per day. Balancing daily medium supply against specific cellular substrate consumption defines the minimum sustainable $\mathrm{CSPR}$:

$$
\begin{aligned}
\mathrm{CSPR} &= \frac{D \times 24\ \mathrm{h/day}}{X_v}, \\[6pt]
\mathrm{CSPR}_{\min} &= \frac{q_S \times 24\ \mathrm{h/day}}{S_{\mathrm{in}} - S_{\min}}.
\end{aligned}
$$

Evaluating both at a synthetic perfusion rate $D = 0.04\ \mathrm{h^{-1}}$ and $X_v = 5.0 \times 10^6\ \mathrm{cells/mL}$, versus a glucose uptake $q_G = 2.0 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)}$ with $20\ \mathrm{mM} = 20 \times 10^{-3}\ \mathrm{mmol/mL}$ usable glucose from a $25\ \mathrm{mM}$ feed (leaving $5\ \mathrm{mM}$):

$$
\begin{aligned}
\mathrm{CSPR} &= \frac{0.04 \times 24}{5.0 \times 10^6}\ \mathrm{mL/(cell\cdot day)}
                 \times 10^9\ \frac{\mathrm{pL}}{\mathrm{mL}}
               = 192\ \mathrm{pL/(cell\cdot day)}, \\[6pt]
\mathrm{CSPR}_{\min} &= \frac{2.0 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)}}{20 \times 10^{-3}\ \mathrm{mmol/mL}}
                        \times 24\ \frac{\mathrm{h}}{\mathrm{day}}
                        \times 10^9\ \frac{\mathrm{pL}}{\mathrm{mL}}
                      = 240\ \mathrm{pL/(cell\cdot day)}.
\end{aligned}
$$

A perfusion rate below $\mathrm{CSPR}_{\min} = 240\ \mathrm{pL/(cell\cdot day)}$ starves the culture of glucose (so $192\ \mathrm{pL/(cell\cdot day)}$ is insufficient here); one far above it wastes medium. Retention devices can fail (a filter fouls, cells leak or die in the loop), so finite retention efficiency adds a viable-cell loss term. Actual depletion depends on growth, death, bleed, and leakage rather than hydraulic dilution alone.

## Common mistakes

- Setting $D$ above $D_{\mathrm{crit}}$ and expecting a steady state.
- Using $\mu_{\max}$ instead of $D_{\mathrm{crit}}$ as the washout limit.
- Reading $X_{\mathrm{ss}}$ as increasing with $D$, when it falls.
- Optimizing the cell output $D X_{\mathrm{ss}}$ without a margin from washout.
- Confusing the dilution rate ($\mathrm{h^{-1}}$) with a volumetric flow ($\mathrm{mL/h}$).
- Assuming that a perfusion device retains every cell.

## Worked example

**Problem.** A synthetic chemostat has $\mu_{\max} = 0.05\ \mathrm{h^{-1}}$, $K_s = 1.0\ \mathrm{mM}$, $S_0 = 10\ \mathrm{mM}$, and $Y = 1.0 \times 10^5\ \mathrm{cells/mL}$ per $\mathrm{mM}$. Find $D_{\mathrm{crit}}$ and, at $D = 0.03\ \mathrm{h^{-1}}$, $S_{\mathrm{ss}}$, $X_{\mathrm{ss}}$, the output $D X_{\mathrm{ss}}$, and the residence time $\tau$.

$$
\begin{aligned}
\text{Step 1 (washout):}\quad
  D_{\mathrm{crit}} &= \frac{0.05 \times 10}{1.0 + 10} \approx 0.0455\ \mathrm{h^{-1}} > 0.03\ \mathrm{h^{-1}}, \\[6pt]
\text{Step 2 (nutrient):}\quad
  S_{\mathrm{ss}} &= \frac{0.03 \times 1.0}{0.05 - 0.03} = 1.50\ \mathrm{mM}, \\[6pt]
\text{Step 3 (cells and output):}\quad
  X_{\mathrm{ss}} &= (1.0 \times 10^5)(10 - 1.50) = 0.850 \times 10^6\ \mathrm{cells/mL}, \\[4pt]
  D X_{\mathrm{ss}} &= (0.03)(0.850 \times 10^6) = 2.55 \times 10^4\ \mathrm{cells/(mL\cdot h)}, \\[6pt]
\text{Step 4 (residence time):}\quad
  \tau &= \frac{1}{D} = \frac{1}{0.03\ \mathrm{h^{-1}}} \approx 33.3\ \mathrm{h}.
\end{aligned}
$$

## Limits of this lesson

All numbers are synthetic. The chemostat model assumes perfect mixing, one limiting nutrient, constant yield and no cell death or maintenance. Real continuous cultures of animal cells have by-product inhibition and slow transients, and a perfused culture's steady state depends on the retention device. Nothing here is a protocol or a statement about any real cell line.
