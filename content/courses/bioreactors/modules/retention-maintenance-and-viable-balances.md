# Retention, maintenance and viable-state balances

The continuous-culture reading derives a constant-yield chemostat without death or maintenance. Retaining cells changes the loss term, but does not abolish every possible loss of viable biomass. This original extension separates hydraulic dilution, leakage, bleed, death and non-growth-associated substrate demand. All rates and concentrations below are invented normalized quantities. They are not specifications for a cell line or culture operation.

## Declare each boundary before writing concentrations

Let a constant-volume, well-mixed vessel receive cell-free feed at hydraulic dilution rate $D = F/V$. A fraction $b$ of the total liquid outlet leaves as a cell-containing bleed stream at viable concentration $X$, while the remaining fraction $1 - b$ passes through a cell-retention separator whose filtrate carries leakage concentration $\epsilon X$, with $0 \le b, \epsilon \le 1$. Summing the two outlet viable fluxes defines the effective viable-cell loss coefficient $L$:

$$
\begin{aligned}
\text{Total viable export rate per volume}
  &= (b D)\,X + \bigl((1 - b)D\bigr)\,(\epsilon X)
   = D\bigl[b + \epsilon(1 - b)\bigr]\,X, \\[6pt]
L &= D\bigl[b + \epsilon(1 - b)\bigr], \\[4pt]
\text{Limiting cases:}\quad
  (b = 0,\ \epsilon = 0) &\implies L = 0\ \text{(ideal retention)}, \qquad
  b = 1 \implies L = D\ \text{(chemostat)}.
\end{aligned}
$$

This definition counts the bleed within the total liquid flow $D$. Adding a second full $DX$ removal term would double-count part of the outlet. Concentration and total amount agree up to fixed volume $V$ in this constant-volume model, but that shortcut cannot be carried unchanged into the separate fed-batch reading with changing volume.

Use a gross viable-biomass production rate $\mu(S) = \mu_{\max} S / (K_S + S)$ and a first-order viable-death coefficient $k_d$. Stipulate a Pirt-type specific substrate consumption law separating growth-associated demand ($Y_G$) from non-growth-associated maintenance ($m$), and assemble the coupled differential balances (including an optional explicitly unretained dead-material inventory $Z$ with no lysis or recycling in the modeled window):

$$
\begin{aligned}
\mu(S) &= \frac{\mu_{\max} S}{K_S + S}, \qquad
q_S(S) = \frac{\mu(S)}{Y_G} + m, \\[6pt]
\frac{\mathrm{d}X}{\mathrm{d}t} &= \bigl(\mu(S) - k_d - L\bigr) X, \\[4pt]
\frac{\mathrm{d}S}{\mathrm{d}t} &= D(S_{\mathrm{in}} - S) - \left(\frac{\mu(S)}{Y_G} + m\right) X, \\[4pt]
\frac{\mathrm{d}Z}{\mathrm{d}t} &= k_d X - D Z \qquad (\text{optional unretained dead-material state}).
\end{aligned}
$$

The Pirt law $q_S = \mu/Y_G + m$ is a phenomenological teaching model, not a calibrated or universal description of cell maintenance. All terms must use a consistent viable-biomass and substrate basis. Death removes viability; it does not make mass disappear. Adding $Z' = k_d X - D Z$ creates a viable/dead inventory, not a complete elemental reaction network: substrate material not assigned to viable growth lies outside this simplified ledger, so do not claim a closed atom balance without supplying the missing product and gas states.

## Derive a positive steady state

At any positive steady state ($X_* > 0$), setting $X' = 0$ fixes the required gross specific growth rate $g = \mu_* = k_d + L$. Inverting the Monod law gives $S_*$, and setting $S' = 0$ then determines $X_*$:

$$
\begin{aligned}
\mu(S_*) &= k_d + L \equiv g, \\[6pt]
S_* &= \frac{K_S\,g}{\mu_{\max} - g}, \qquad
q_{S*} = \frac{g}{Y_G} + m, \qquad
X_* = \frac{D(S_{\mathrm{in}} - S_*)}{g/Y_G + m}, \\[6pt]
Z_* &= \frac{k_d X_*}{D} \qquad (\text{if the optional dead state is tracked}).
\end{aligned}
$$

Physical admissibility requires $g < \mu(S_{\mathrm{in}})$ (equivalently $S_* < S_{\mathrm{in}}$), a positive denominator $\mu_{\max} - g > 0$, and nonnegative states. A formal algebraic root with $S_* > S_{\mathrm{in}}$ and $X_* < 0$ is inadmissible. The washout equilibrium is $(X, S) = (0, S_{\mathrm{in}})$, whose viable-growth eigenvalue is $\lambda_X = \mu(S_{\mathrm{in}}) - k_d - L$. Cell retention modifies washout exclusively through $L$, whereas hydraulic replacement $D$ still enters the substrate balance directly.

Linearizing the two-state $(X, S)$ system at an admissible positive steady state $(X_*, S_*)$ (writing $\mu' = \mathrm{d}\mu/\mathrm{d}S|_{S_*} = \mu_{\max} K_S / (K_S + S_*)^2 > 0$) yields the Jacobian matrix and its Routh–Hurwitz invariants:

$$
\begin{aligned}
J &= \begin{pmatrix}
  \mu(S_*) - k_d - L & \mu' X_* \\[4pt]
  -q_{S*} & -D - \dfrac{\mu' X_*}{Y_G}
\end{pmatrix}
  = \begin{pmatrix}
  0 & \mu' X_* \\[4pt]
  -q_{S*} & -D - \dfrac{\mu' X_*}{Y_G}
\end{pmatrix}, \\[6pt]
\operatorname{tr}(J) &= -D - \frac{\mu' X_*}{Y_G} < 0, \qquad
\det(J) = q_{S*}\,\mu' X_* > 0.
\end{aligned}
$$

For positive $D, q_{S*}, X_*, \mu'$, the negative trace and positive determinant ensure both eigenvalues have strictly negative real parts, establishing local asymptotic stability for this fixed-parameter two-state system. Local stability does not establish stability of a delayed controller, a fouling retention device, or an inhibited growth law.

## A model boundary is not a numerical tolerance

The constant maintenance term $m > 0$ cannot be extrapolated to arbitrary nutrient depletion. Evaluating the exact differential equation for $S$ on the boundary $S = 0$ (where $\mu(0) = 0$) gives:

$$
\left.\frac{\mathrm{d}S}{\mathrm{d}t}\right|_{S=0}
  = D S_{\mathrm{in}} - m X < 0
  \iff X > \frac{D S_{\mathrm{in}}}{m}.
$$

Whenever $X > D S_{\mathrm{in}}/m$, the exact vector field points strictly into the negative-substrate half-plane ($S < 0$). For example, the rehearsal coefficients ($D = 0.25$, $S_{\mathrm{in}} = 2$, $m = 0.05$) with $X = 20$ give

$$
\left.\frac{\mathrm{d}S}{\mathrm{d}t}\right|_{S=0,\,X=20}
  = 0.25 \times 2 - 0.05 \times 20 = 0.50 - 1.00 = -0.5 < 0.
$$

This is an intrinsic model-domain failure, not an Euler time-step artifact. Restrict the constant-maintenance law to its declared positive-substrate window, halt integration at an explicit admissibility event boundary, or supply and justify a substrate-limited maintenance law ($m(S) \to 0$ as $S \to 0$). Clipping negative states after each numerical step silently violates conservation. Local stability of $(X_*, S_*)$ does not guarantee global nonnegative invariance of this simplified ODE.

## Worked retained-state ledger

Choose $D = 0.2$, $b = 0.1$, $\epsilon = 0.05$, $k_d = 0.011$, $\mu_{\max} = 0.2$, $K_S = 1$, $S_{\mathrm{in}} = 5$, $Y_G = 0.5$, and $m = 0.02$. Computing every steady state and closing the viable and substrate rate ledgers:

$$
\begin{aligned}
b + \epsilon(1 - b) &= 0.1 + 0.05(0.9) = 0.145 \implies L = 0.2(0.145) = 0.029, \\[4pt]
g &= k_d + L = 0.011 + 0.029 = 0.04, \qquad
S_* = \frac{1(0.04)}{0.2 - 0.04} = 0.25, \\[4pt]
q_{S*} &= \frac{0.04}{0.5} + 0.02 = 0.1, \qquad
X_* = \frac{0.2(5 - 0.25)}{0.1} = 9.5, \\[6pt]
\text{Viable ledger:}\quad
  g X_* &= 0.04(9.5) = 0.38 = \underbrace{0.029(9.5)}_{0.2755\ \text{(export)}} + \underbrace{0.011(9.5)}_{0.1045\ \text{(death)}}, \\[4pt]
\text{Substrate \& dead ledgers:}\quad
  D(S_{\mathrm{in}} - S_*) &= 0.2(5 - 0.25) = 0.95 = 0.1(9.5) = q_{S*} X_*, \qquad
  Z_* = \frac{0.1045}{0.2} = 0.5225.
\end{aligned}
$$

Every amount rate is on its declared basis; the numerical values have no direct human-cell interpretation.

## Distinct rehearsal and yield interpretation

Use $D = 0.25$, $b = 0.2$, $\epsilon = 0.1$, $k_d = 0.03$, $\mu_{\max} = 0.5$, $K_S = 0.4$, $S_{\mathrm{in}} = 2$, $Y_G = 0.4$, and $m = 0.05$. Evaluating in exact rationals:

$$
\begin{aligned}
b + \epsilon(1 - b) &= 0.2 + 0.1(0.8) = 0.28 \implies L = 0.25(0.28) = 0.07, \qquad g = 0.03 + 0.07 = 0.1, \\[4pt]
S_* &= \frac{0.4(0.1)}{0.5 - 0.1} = 0.1, \qquad
q_{S*} = \frac{0.1}{0.4} + 0.05 = 0.3, \qquad
X_* = \frac{0.25(2 - 0.1)}{0.3} = \frac{19}{12}, \\[6pt]
g X_* &= \frac{19}{120} = \underbrace{\frac{133}{1200}}_{\text{viable outlet}} + \underbrace{\frac{19}{400}}_{\text{death}}, \qquad
D(S_{\mathrm{in}} - S_*) = 0.475 = q_{S*} X_*, \qquad
Z_* = \frac{0.03(19/12)}{0.25} = 0.19.
\end{aligned}
$$

Contrasting the three distinct yield ratios clarifies why the numerator and system boundary must always be declared explicitly:

$$
Y_{\mathrm{export}} = \frac{L}{q_{S*}} = \frac{0.07}{0.3} = \frac{7}{30}
  < Y_{\mathrm{gross}} = \frac{g}{q_{S*}} = \frac{0.1}{0.3} = \frac{1}{3}
  < Y_G = 0.4.
$$

Which yield is meant depends on the numerator (exported viable biomass vs. gross viable production vs. growth-only stoichiometry) and boundary. A steady viable concentration ($X' = 0$) does not mean zero growth, zero death, or zero substrate consumption.

[MIT OCW 10.442 Spring 2005 calendar](https://ocw.mit.edu/courses/10-442-biochemical-engineering-spring-2005/pages/calendar/) supplies link-only scope for growth models, continuous culture and animal-cell culture. This narrower model does not reproduce the source's microbial/enzyme curriculum. All derivations, parameters and tasks are original and AI-assisted. Device dynamics, lysis/recycling, detailed metabolism and physiological validation remain deferred; the course remains partial and unreviewed.
