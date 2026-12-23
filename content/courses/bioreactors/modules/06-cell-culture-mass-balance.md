# Writing a cell-culture mass balance: substrate use, product accumulation and when a batch runs out

Every culture is a small chemical plant: cells take in glucose and other nutrients, make more cells and secrete products such as lactate. Before choosing a feeding schedule, a medium change interval or a perfusion rate, it pays to write the mass balance. This lesson writes balances for cells, glucose and lactate in a batch culture, integrates them with an exponentially growing population, predicts when glucose runs out, and extends the balance to a continuously perfused vessel.

## Learning objectives

By the end of this lesson, you should be able to:

1. Write mass balances for cells, a consumed substrate and a secreted product in a batch culture using specific rates.
2. Integrate the substrate balance for an exponentially growing population to predict substrate remaining, product formed and the time of exhaustion.
3. Extend the balance to a perfused vessel with dilution, and evaluate the assumptions behind constant specific rates and yields.

## Balances in words and symbols

For any species in a well-mixed vessel, conservation of mass states:

$$
\text{accumulation} = \text{in} - \text{out} + \text{generation} - \text{consumption}.
$$

In a closed, constant-volume batch, nothing flows in or out, so for viable cell density $X$, glucose concentration $G$, and lactate concentration $P$:

$$
\begin{aligned}
\frac{\mathrm{d}X}{\mathrm{d}t} &= \mu X && \text{(growth at specific rate }\mu\text{)}, \\[4pt]
\frac{\mathrm{d}G}{\mathrm{d}t} &= -q_G X && \text{(glucose consumption at specific rate }q_G\text{)}, \\[4pt]
\frac{\mathrm{d}P}{\mathrm{d}t} &= q_P X && \text{(lactate secretion at specific rate }q_P\text{)}.
\end{aligned}
$$

Specific rates are defined per cell per unit time, linking growth and metabolism through constant apparent yield ratios $Y_{X/G} = \mu / q_G$ and $Y_{P/G} = q_P / q_G$. Writing balances this way separates biology ($\mu, q_G, q_P$) from bookkeeping (volume, flows, cell number).

## Integrating with exponential growth

With constant specific growth rate $\mu$, the cell density grows as $X(t) = X_0 e^{\mu t}$. Integrating the glucose balance over $[0, t]$ defines the integral of viable cell density ($\mathrm{IVCD}$) and gives the cumulative glucose consumed $\Delta G(t) = G_0 - G(t)$:

$$
\begin{aligned}
\mathrm{IVCD}(t) &= \int_0^t X(\tau)\,\mathrm{d}\tau
                  = X_0 \int_0^t e^{\mu \tau}\,\mathrm{d}\tau
                  = \frac{X_0}{\mu}\left(e^{\mu t} - 1\right), \\[6pt]
\Delta G(t) &= G_0 - G(t)
             = q_G \int_0^t X(\tau)\,\mathrm{d}\tau
             = \frac{q_G X_0}{\mu}\left(e^{\mu t} - 1\right).
\end{aligned}
$$

**Synthetic culture:** $X_0 = 5.0 \times 10^5\ \mathrm{cells/mL}$, $\mu = 0.03\ \mathrm{h^{-1}}$ (doubling about every $\ln 2 / 0.03 \approx 23\ \mathrm{h}$), $q_G = 2.0 \times 10^{-10}\ \mathrm{mmol/(cell\cdot h)}$, and $G_0 = 25\ \mathrm{mM}$. Evaluating at $t = 48\ \mathrm{h}$ with the explicit $1000\ \mathrm{mL/L}$ conversion factor (a common source of thousandfold errors):

$$
\begin{aligned}
X(48\ \mathrm{h}) &= (5.0 \times 10^5)\,e^{0.03 \times 48}
                   = (5.0 \times 10^5)\,e^{1.44}
                   \approx 2.11 \times 10^6\ \mathrm{cells/mL}, \\[4pt]
\mathrm{IVCD}(48\ \mathrm{h}) &= \frac{5.0 \times 10^5}{0.03}\left(e^{1.44} - 1\right)
                               \approx 5.368 \times 10^7\ \mathrm{cell\cdot h/mL}, \\[4pt]
\Delta G(48\ \mathrm{h}) &= \left(2.0 \times 10^{-10}\ \mathrm{mmol\,cell^{-1}\,h^{-1}}\right)
                            \left(5.368 \times 10^7\ \mathrm{cell\cdot h\,mL^{-1}}\right)
                            \left(1000\ \mathrm{mL\,L^{-1}}\right)
                          \approx 10.74\ \mathrm{mM}, \\[4pt]
G(48\ \mathrm{h}) &= 25 - 10.74 = 14.26\ \mathrm{mM}.
\end{aligned}
$$

If lactate is made at $Y_{P/G} = 1.6\ \mathrm{mol\ lactate/mol\ glucose\ consumed}$ (a synthetic yield; the theoretical maximum from glycolysis alone is $2\ \mathrm{mol/mol}$), lactate reaches

$$
P(48\ \mathrm{h}) = Y_{P/G}\,\Delta G(48\ \mathrm{h}) = 1.6 \times 10.74\ \mathrm{mM} \approx 17.2\ \mathrm{mM},
$$

enough to acidify a weakly buffered medium (see the buffers lesson in general chemistry 2).

## When does the glucose run out?

Setting $\Delta G(t_{\mathrm{exhaust}}) = G_0$ and solving for $t_{\mathrm{exhaust}}$ (with $X_0$ in $\mathrm{cells/mL}$ converted to $\mathrm{cells/L}$ via $1000\,X_0$):

$$
\begin{aligned}
\frac{q_G (1000\,X_0)}{\mu}\left(e^{\mu t_{\mathrm{exhaust}}} - 1\right) &= G_0
  \implies e^{\mu t_{\mathrm{exhaust}}} = 1 + \frac{G_0\,\mu}{1000\,q_G X_0}, \\[6pt]
t_{\mathrm{exhaust}} &= \frac{1}{\mu}\ln\!\left(1 + \frac{G_0\,\mu}{1000\,q_G X_0}\right) \\[4pt]
                     &= \frac{1}{0.03}\ln\!\left(1 + \frac{25 \times 0.03}{2.0 \times 10^{-10} \times 5.0 \times 10^5 \times 1000}\right)
                      = \frac{\ln(1 + 7.5)}{0.03} \approx 71\ \mathrm{h}.
\end{aligned}
$$

Because consumption scales with the growing population, most of the glucose is used near the end: over any final doubling interval $[t - t_d,\, t]$ where $X(t - t_d) = \tfrac{1}{2}X(t)$, the glucose used in that last doubling alone is

$$
\Delta G_{\text{last doubling}}
  = \frac{q_G}{\mu}\left(X(t) - \tfrac{1}{2}X(t)\right)
  = \frac{q_G X(t)}{2\mu}
  > \frac{q_G}{\mu}\left(\tfrac{1}{2}X(t) - X_0\right)
  = \Delta G_{\text{all prior doublings}},
$$

so the culture consumes at least as much in its last doubling as in all previous ones combined. This is why cultures can look comfortable one day and be starved the next.

## Perfused vessels

If fresh medium at concentration $G_{\mathrm{in}}$ flows in and spent medium flows out at the same volumetric rate $F$, with dilution rate $D = F/V$, the constant-volume glucose balance gains inflow and outflow terms:

$$
\begin{aligned}
\frac{\mathrm{d}G}{\mathrm{d}t} &= D(G_{\mathrm{in}} - G) - q_G X, \\[6pt]
\frac{\mathrm{d}G}{\mathrm{d}t} = 0 &\implies G_{\mathrm{ss}} = G_{\mathrm{in}} - \frac{q_G X}{D}, \qquad
  G_{\mathrm{ss}} > 0 \iff D > D_{\min} = \frac{q_G X}{G_{\mathrm{in}}}.
\end{aligned}
$$

For a perfusion rate of $0.5\ \mathrm{vessel\ volumes\ per\ day}$ ($D = 0.5 / 24 \approx 0.0208\ \mathrm{h^{-1}}$) and a retained density of $X = 5.0 \times 10^6\ \mathrm{cells/mL}$ ($5.0 \times 10^9\ \mathrm{cells/L}$):

$$
\begin{aligned}
G_{\mathrm{ss}} &= 25 - \frac{(2.0 \times 10^{-10})(5.0 \times 10^6 \times 1000)}{0.0208}
                 = 25 - 48.0 = -23.0\ \mathrm{mM}\quad (\text{infeasible}), \\[6pt]
D_{\min} &= \frac{(2.0 \times 10^{-10})(5.0 \times 10^9)}{25}
          = 0.040\ \mathrm{h^{-1}} \approx 0.96\ \mathrm{vessel\ volumes/day}.
\end{aligned}
$$

The negative formal steady state means $0.5\ \mathrm{volumes/day}$ cannot support that density; at least $D_{\min} = 0.040\ \mathrm{h^{-1}}$ (about $0.96\ \mathrm{volumes/day}$) is required to keep glucose above zero. Cells must also be retained in the vessel for this to be a perfusion rather than a washout.

## Assumptions to check

Specific rates are rarely constant. Cells often consume glucose faster and make more lactate when glucose is plentiful and switch to consuming lactate when glucose is low. Growth slows as nutrients fall or waste rises, so exponential growth is an approximation for the early culture. Yields depend on cell type, oxygen and pH. A balance with constant rates is a planning estimate to be checked against measured concentrations.

## Common mistakes

- Mixing per-mL cell densities with per-L concentrations without the factor of $1{,}000$.
- Using the final cell density times time ($X(t)\,t$) instead of the integral of cell density $\mathrm{IVCD}(t)$.
- Treating a lactate yield above $2\ \mathrm{mol/mol}$ as plausible from glucose alone.
- Forgetting that perfusion needs cell retention.

## Worked example

**Problem.** Starting density is doubled to $X_0 = 1.0 \times 10^6\ \mathrm{cells/mL}$ with everything else unchanged. When does glucose run out?

$$
\begin{aligned}
\text{Step 1:}\quad
  t_{\mathrm{exhaust}} &= \frac{1}{0.03}\ln\!\left(1 + \frac{25 \times 0.03}{2.0 \times 10^{-10} \times 1.0 \times 10^6 \times 1000}\right), \\[6pt]
\text{Step 2:}\quad
  1 + \frac{0.75}{0.20} &= 1 + 3.75 = 4.75
  \implies t_{\mathrm{exhaust}} = \frac{\ln(4.75)}{0.03} \approx 52\ \mathrm{h}, \\[6pt]
\text{Step 3:}\quad
  \Delta t &= 71\ \mathrm{h} - 52\ \mathrm{h} = 19\ \mathrm{h} \approx t_d.
\end{aligned}
$$

Doubling the seed shortens the batch by about one doubling time ($19\ \mathrm{h}$ here, approaching $t_d = 23\ \mathrm{h}$ when $G_0\mu \gg 1000\,q_G X_0$), not by half. Exponential bookkeeping rewards writing the balance rather than guessing.

## Limits of this lesson

All rates and concentrations are synthetic. The balances assume a well-mixed vessel, constant specific rates and no cell death; real cultures need measured rates.
