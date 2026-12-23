# Design of experiments: factorial designs, effects, interactions and replication

Process development changes many things at once: temperature, pH, dissolved-oxygen setpoint, feed. The obvious way to learn what matters, to change one factor at a time and keep the others fixed, is also the least efficient, and it cannot see interactions, where the effect of one factor depends on the level of another. A factorial design varies all the factors together in a planned pattern, so every run contributes to every estimate and the interactions can be computed from the same runs. This lesson works through a synthetic two-level design with three factors, computes the main effects and an interaction, uses replicates at the center to estimate noise and curvature, and says what half of a design costs in aliasing. All values are synthetic.

## Learning objectives

By the end of this lesson, you should be able to:

1. Compute main effects and interactions from a two-level factorial design.
2. Estimate the standard error of an effect and the curvature from center-point replicates.
3. Evaluate a design for aliasing, randomization and the unit of replication.

## The $2^3$ design

In a two-level factorial design with coded levels $x_A, x_B, x_C \in \{-1, +1\}$, all $N = 2^3 = 8$ corners support an orthogonal linear response model containing every main effect and interaction:

$$
y = \beta_0 + \beta_A x_A + \beta_B x_B + \beta_C x_C
    + \beta_{AB} x_A x_B + \beta_{AC} x_A x_C + \beta_{BC} x_B x_C
    + \beta_{ABC} x_A x_B x_C + \varepsilon.
$$

**Synthetic experiment:** three factors, each at a low ($-1$) and a high ($+1$) level, in all $8$ combinations ($2^3$): $A =$ temperature ($36.0\ ^\circ\mathrm{C}$ and $37.0\ ^\circ\mathrm{C}$), $B =$ pH setpoint ($6.9$ and $7.2$), and $C =$ dissolved-oxygen setpoint ($30\%$ and $60\%$ of air saturation). The response is the peak viable cell density (VCD). Each run is an independent culture.

| Run | A temperature | B pH setpoint | C DO setpoint | Peak VCD (10⁶ cells/mL) |
|---|---|---|---|---:|
| (1) | 36.0 °C | 6.9 | 30% | 3.1 |
| a | 37.0 °C | 6.9 | 30% | 3.9 |
| b | 36.0 °C | 7.2 | 30% | 3.3 |
| ab | 37.0 °C | 7.2 | 30% | 4.1 |
| c | 36.0 °C | 6.9 | 60% | 3.4 |
| ac | 37.0 °C | 6.9 | 60% | 4.6 |
| bc | 36.0 °C | 7.2 | 60% | 3.5 |
| abc | 37.0 °C | 7.2 | 60% | 5.0 |

## Main effects

The main effect $E_j = 2\hat{\beta}_j$ of factor $j$ is the mean response at its high level minus the mean at its low level, averaged over the other factors:

$$
\begin{aligned}
E_j &= \bar{y}_{j+} - \bar{y}_{j-}
     = \frac{1}{N/2}\sum_{i=1}^{N} x_{ij}\,y_i, \\[6pt]
E_A &= \frac{3.9 + 4.1 + 4.6 + 5.0}{4} - \frac{3.1 + 3.3 + 3.4 + 3.5}{4}
     = 4.400 - 3.325 = 1.075, \\[4pt]
E_B &= \frac{3.3 + 4.1 + 3.5 + 5.0}{4} - \frac{3.1 + 3.9 + 3.4 + 4.6}{4}
     = 3.975 - 3.750 = 0.225, \\[4pt]
E_C &= \frac{3.4 + 4.6 + 3.5 + 5.0}{4} - \frac{3.1 + 3.9 + 3.3 + 4.1}{4}
     = 4.125 - 3.600 = 0.525.
\end{aligned}
$$

Thus $A = 1.075 \times 10^6\ \mathrm{cells/mL}$, $B = 0.225$, and $C = 0.525$. Every run contributes to every effect, so each effect is a difference of two means of $4$ runs. Comparing the standard error of a factorial effect against a one-factor-at-a-time (OFAT) study with the same $8$ runs (a baseline and each of three factors changed, each in duplicate, giving $2$ runs per level):

$$
\mathrm{SE}_{\mathrm{fact}} = \sigma\sqrt{\frac{1}{4} + \frac{1}{4}} = \frac{\sigma}{\sqrt{2}} \approx 0.707\,\sigma,
\qquad
\mathrm{SE}_{\mathrm{OFAT}} = \sigma\sqrt{\frac{1}{2} + \frac{1}{2}} = \sigma = \sqrt{2}\,\mathrm{SE}_{\mathrm{fact}} \approx 1.414\,\mathrm{SE}_{\mathrm{fact}},
$$

and the OFAT study estimates no interactions at all.

## Interactions

A two-factor interaction $E_{AC} = 2\hat{\beta}_{AC}$ measures half the change in the simple effect of $A$ between the high and low levels of $C$:

$$
\begin{aligned}
\text{Simple effect of } A \text{ at } C+\ (60\%\ \mathrm{DO}):&\quad
  \frac{(4.6 - 3.4) + (5.0 - 3.5)}{2} = \frac{1.2 + 1.5}{2} = 1.35, \\[4pt]
\text{Simple effect of } A \text{ at } C-\ (30\%\ \mathrm{DO}):&\quad
  \frac{(3.9 - 3.1) + (4.1 - 3.3)}{2} = \frac{0.8 + 0.8}{2} = 0.80, \\[6pt]
E_{AC} &= \frac{1.35 - 0.80}{2} = 0.275.
\end{aligned}
$$

The warmer culture benefits more from the higher oxygen setpoint, which a one-factor-at-a-time study could not have revealed. By the same contrast formula, the other two-factor interactions are $AB = 0.075$ and $BC = 0.025$.

## Noise and curvature: center points

Three independent runs at the center of the design region ($x_A = x_B = x_C = 0$: $36.5\ ^\circ\mathrm{C}$, pH $7.05$, $45\%$ DO) give $y_c \in \{4.2,\, 4.0,\, 4.1\}$ ($n_c = 3$, $\nu = n_c - 1 = 2$ degrees of freedom), with center mean $\bar{y}_c = 4.10$ and sample standard deviation $s = 0.10$. Using $s$ to bound effect uncertainty and test pure quadratic curvature against the factorial corner mean $\bar{y}_f = 3.8625$ ($N_f = 8$):

$$
\begin{aligned}
\mathrm{SE}(\text{effect}) &= \frac{2s}{\sqrt{N_f}}
                            = \frac{2 \times 0.10}{\sqrt{8}}
                            \approx 0.0707, \\[4pt]
t_{0.025,\,2}\,\mathrm{SE}(\text{effect}) &= 4.303 \times 0.0707 \approx 0.30, \\[6pt]
\Delta_{\mathrm{curv}} &= \bar{y}_c - \bar{y}_f = 4.10 - 3.8625 = 0.2375, \\[4pt]
\mathrm{SE}(\Delta_{\mathrm{curv}}) &= s\sqrt{\frac{1}{N_f} + \frac{1}{n_c}}
                                     = 0.10\sqrt{\frac{1}{8} + \frac{1}{3}}
                                     \approx 0.0677, \qquad
t_{\mathrm{curv}} = \frac{0.2375}{0.0677} \approx 3.5.
\end{aligned}
$$

With a two-sided $t$ critical value of $4.303$ on $2$ degrees of freedom, an effect must exceed about $0.30$ to be called different from zero: $A$ ($1.075$) and $C$ ($0.525$) exceed this threshold, while $B$ ($0.225$) and $AC$ ($0.275$) do not—though with only $2$ degrees of freedom the test has low power and $AC$ cannot be dismissed. The center-point difference $\Delta_{\mathrm{curv}} = 0.2375$ is about $3.5$ standard errors, signaling quadratic curvature ($\sum \beta_{jj} \ne 0$). Because a two-level design is blind to curvature, a bent response means the optimum may lie inside the region and a response-surface design (such as a central composite design with axial points) is needed next.

## Fractions, aliasing, randomization and blocks

A full two-level design requires $2^k$ runs: $2^4 = 16$ for four factors and $2^5 = 32$ for five. A **half fraction** ($2^{k-1}$) cuts run count in half at the cost of **aliasing** (confounding). For a $2^{4-1}$ Resolution IV design generated by $D = ABC$, multiplying by $D$ gives the defining relation $I = ABCD$ (since $D^2 = I$), which determines every alias pair:

$$
I = ABCD
  \implies \left\{
  \begin{aligned}
  A &\equiv BCD, \quad B \equiv ACD, \quad C \equiv ABD, \quad D \equiv ABC, \\
  AB &\equiv CD, \quad AC \equiv BD, \quad AD \equiv BC.
  \end{aligned}
  \right.
$$

Each main effect is aliased with a three-factor interaction and two-factor interactions are aliased in pairs, which is workable only if three-factor interactions are negligible and follow-up fold-over runs resolve ambiguous pairs. Run order should be **randomized** to protect against drift in medium lots, seed trains, and instruments, and runs that cannot be executed simultaneously should be **blocked** (by day, operator, or seed batch) so block differences do not masquerade as factor effects. The unit of replication is the independent culture, so repeated samples of one vessel are not replicates, and the noise estimate must come from independent runs.

## Common mistakes

- Changing one factor at a time and concluding that the factors do not interact.
- Estimating noise from repeated samples of the same culture.
- Calling an effect real without comparing it with an estimate of noise.
- Running the experiments in standard order instead of a random order.
- Taking a half fraction without writing down what is aliased.
- Fitting a straight line through points that show curvature.

## Worked example

**Problem.** A synthetic $2^2$ design for a titer ($\mathrm{g/L}$) with $A =$ feed rate and $B =$ seed density gives $(1) = 2.0$, $a = 3.0$, $b = 2.6$, and $ab = 4.2$. Find the main effects and interaction, and the number of runs for a five-factor full design and its half fraction.

$$
\begin{aligned}
\text{Step 1 (effect of } A\text{):}\quad
  E_A &= \tfrac{1}{2}\bigl[(a - (1)) + (ab - b)\bigr]
       = \tfrac{1}{2}[(3.0 - 2.0) + (4.2 - 2.6)]
       = \tfrac{1}{2}[1.0 + 1.6] = 1.30\ \mathrm{g/L}, \\[6pt]
\text{Step 2 (effect of } B\text{):}\quad
  E_B &= \tfrac{1}{2}\bigl[(b - (1)) + (ab - a)\bigr]
       = \tfrac{1}{2}[(2.6 - 2.0) + (4.2 - 3.0)]
       = \tfrac{1}{2}[0.6 + 1.2] = 0.90\ \mathrm{g/L}, \\[6pt]
\text{Step 3 (interaction } AB\text{):}\quad
  E_{AB} &= \tfrac{1}{2}\bigl[(ab - b) - (a - (1))\bigr]
          = \tfrac{1}{2}[1.6 - 1.0] = 0.30\ \mathrm{g/L}, \\[6pt]
\text{Step 4 (run counts for } k = 5\text{):}\quad
  2^5 &= 32\ \text{(full design)}, \qquad
  2^{5-1} = 2^4 = 16\ \text{(half fraction)}.
\end{aligned}
$$

## Limits of this lesson

All numbers are synthetic. A two-level design assumes that the response is roughly linear across each range; estimating noise from three center runs is crude; and real process development uses more factors, constraints, several responses and a sequence of designs. The lesson is not a recipe for any process.
