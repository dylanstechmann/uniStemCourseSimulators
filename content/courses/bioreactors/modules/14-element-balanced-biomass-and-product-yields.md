# Element-balanced biomass and product yields

Monod kinetics tells how a modeled specific growth rate changes with a limiting-substrate concentration. It does not by itself say how substrate atoms are divided among new biomass, a product, carbon dioxide, and water. A stoichiometric equation supplies that accounting for a declared reaction model. This original exercise uses a synthetic biomass formula and synthetic product; it describes no real cell line or production pathway.

## Learning objectives

By the end of this lesson, you should be able to:

1. Solve unknown stoichiometric coefficients using separate carbon, hydrogen, oxygen, and nitrogen balances.
2. Calculate biomass and product yields from a balanced reaction and verify carbon recovery.
3. Explain how a stoichiometric yield model differs from Monod kinetics and what the stipulated equation cannot establish.

## Set up the declared reaction

Use one mole of glucose, $\mathrm{C_6H_{12}O_6}$, as the basis. Let $X = \mathrm{CH_{1.8}O_{0.5}N_{0.2}}$ be a stipulated empirical biomass unit containing one carbon-mole ($1\ \mathrm{C\text{-}mol}$), and let $P = \mathrm{C_2H_6O}$ be a purely symbolic product. Suppose the synthetic model allocates $2\ \mathrm{C\text{-}mol}$ to biomass, $1\ \mathrm{mol}$ ($2\ \mathrm{C\text{-}mol}$) to product, and the remaining carbon to carbon dioxide:

$$
\mathrm{C_6H_{12}O_6} + a\,\mathrm{NH_3} + b\,\mathrm{O_2}
  \longrightarrow
  2\,\mathrm{CH_{1.8}O_{0.5}N_{0.2}} + 1\,\mathrm{C_2H_6O} + c\,\mathrm{CO_2} + d\,\mathrm{H_2O}.
$$

Treat the displayed formulas and coefficients as exact for this bookkeeping exercise. Balance one element at a time; do not infer the coefficients from a growth-rate equation.

## Balance each element

Because four unknown stoichiometric coefficients $(a, b, c, d)$ enter linearly in the four elemental conservation equations ($\mathrm{C, N, H, O}$), the balance forms a triangular $4 \times 4$ linear system:

$$
\begin{aligned}
\text{Carbon (C):}&\quad 6 = 2(1) + 1(2) + c
  \implies c = 6 - 4 = 2\ \mathrm{mol\ CO_2}, \\[4pt]
\text{Nitrogen (N):}&\quad a = 2(0.2)
  \implies a = 0.4\ \mathrm{mol\ NH_3}, \\[4pt]
\text{Hydrogen (H):}&\quad 12 + 3a = 2(1.8) + 1(6) + 2d
  \implies 13.2 = 9.6 + 2d
  \implies d = \frac{3.6}{2} = 1.8\ \mathrm{mol\ H_2O}, \\[4pt]
\text{Oxygen (O):}&\quad 6 + 2b = 2(0.5) + 1(1) + 2c + d
  \implies 6 + 2b = 1.0 + 1.0 + 4.0 + 1.8 = 7.8
  \implies b = \frac{1.8}{2} = 0.9\ \mathrm{mol\ O_2}.
\end{aligned}
$$

Substituting $(a, b, c, d) = (0.4,\, 0.9,\, 2,\, 1.8)$ yields the closed synthetic reaction equation:

$$
\mathrm{C_6H_{12}O_6} + 0.4\,\mathrm{NH_3} + 0.9\,\mathrm{O_2}
  \longrightarrow
  2\,X + 1\,P + 2\,\mathrm{CO_2} + 1.8\,\mathrm{H_2O}.
$$

Check all four elemental totals independently on both sides, together with the degree-of-reduction ($\gamma$) electron balance (assigning $\gamma_{\mathrm{C}} = +4$, $\gamma_{\mathrm{H}} = +1$, $\gamma_{\mathrm{O}} = -2$, $\gamma_{\mathrm{N}} = -3$ relative to $\mathrm{NH_3}$, $\mathrm{CO_2}$, and $\mathrm{H_2O}$):

$$
\begin{aligned}
\text{Atom totals (LHS = RHS):}\quad
  \mathrm{C}&: 6 = 2 + 2 + 2, \qquad
  \mathrm{H}: 12 + 1.2 = 13.2 = 3.6 + 6 + 3.6, \\[4pt]
  \mathrm{O}&: 6 + 1.8 = 7.8 = 1.0 + 1.0 + 4.0 + 1.8, \qquad
  \mathrm{N}: 0.4 = 0.4, \\[6pt]
\text{Degree of reduction:}\quad
  \gamma_{\mathrm{glc}} &= 6(4) + 12(1) + 6(-2) = 24, \qquad
  \gamma_X = 4 + 1.8 - 2(0.5) - 3(0.2) = 4.2, \\[4pt]
  \gamma_P &= 2(4) + 6(1) - 2 = 12, \qquad
  \gamma_{\mathrm{O_2}} = -4, \\[4pt]
\text{Electron balance:}\quad
  \gamma_{\mathrm{glc}} + b\,\gamma_{\mathrm{O_2}} &= 24 + 0.9(-4) = 20.4
  = 2(4.2) + 1(12) = 2\gamma_X + \gamma_P.
\end{aligned}
$$

Each elemental balance—and the degree-of-reduction balance—closes exactly.

## Convert coefficients to yields

For every mole of glucose consumed under this fixed equation, the modeled stoichiometric yields, respiratory quotient ($\mathrm{RQ}$), and carbon recovery ($R_{\mathrm{C}}$) are

$$
\begin{aligned}
Y_{X/S} &= 2\ \mathrm{C\text{-}mol\ biomass / mol\ glucose}, \qquad
Y_{P/S} = 1\ \mathrm{mol\ } P / \mathrm{mol\ glucose}, \\[4pt]
Y_{\mathrm{O_2}/S} &= 0.9\ \mathrm{mol\ O_2\ consumed / mol\ glucose}, \qquad
\mathrm{RQ} = \frac{c}{b} = \frac{2}{0.9} \approx 2.22\ \mathrm{mol\ CO_2 / mol\ O_2}, \\[6pt]
R_{\mathrm{C}} &= \frac{2\ \mathrm{C\text{-}mol\ in\ }X + 2\ \mathrm{C\text{-}mol\ in\ }P + 2\ \mathrm{mol\ C\ in\ CO_2}}{6\ \mathrm{C\text{-}mol\ in\ glucose}}
                = \frac{6}{6} = 1.00\ (100\%).
\end{aligned}
$$

For a stipulated reaction extent $\xi = 10\ \mathrm{mmol}$ of glucose consumed, linear scaling of the unchanged stoichiometric vector $\Delta n_i = \nu_i \xi$ gives:

$$
\begin{aligned}
\Delta n_X &= 20\ \mathrm{C\text{-}mmol}, &
\Delta n_P &= 10\ \mathrm{mmol}, &
\Delta n_{\mathrm{CO_2}} &= 20\ \mathrm{mmol}, \\[4pt]
\Delta n_{\mathrm{O_2}} &= -9\ \mathrm{mmol}\ (\text{consumed}), &
\Delta n_{\mathrm{NH_3}} &= -4\ \mathrm{mmol}\ (\text{consumed}), &
\Delta n_{\mathrm{H_2O}} &= 18\ \mathrm{mmol}\ (\text{formed}).
\end{aligned}
$$

This is a stoichiometric calculation under an unchanged equation, not a forecast of an operating culture.

## What this model does and does not say

Monod kinetics models a rate as a function of substrate concentration. The balanced reaction encodes a particular distribution of atoms and an implied yield. A complete process model would also need rates, maintenance, additional nutrients and products, gas transfer, accumulation, and condition-dependent physiology. A closed elemental balance is a necessary accounting check; it does not identify a biochemical pathway, prove that the product forms, or establish a real biomass composition or yield.

All formulas and values here are synthetic. The biomass formula is a stipulated surrogate, $P$ is only a formula label, and no process, cell line, feed, or operating condition is recommended. MIT OCW 10.442 Spring 2005 is an undergraduate comparator whose calendar assigns sessions 11–12 to stoichiometry of growth and product formation. This single worked sequence addresses only a narrow part of that course.
