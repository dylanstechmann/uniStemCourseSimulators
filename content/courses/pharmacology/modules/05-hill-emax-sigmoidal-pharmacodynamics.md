# Hill/Emax Sigmoidal Pharmacodynamics and Joint Effect Models

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Sigmoidal Hill-Emax Function and Slope Sensitivity

Empirical and mechanistic concentration-effect curves frequently deviate from rectangular hyperbolas because of cooperative multi-site binding, thresholded signaling cascades, or ultrasensitive phosphorylation switches. The four-parameter Hill-$E_{\max}$ model captures this behavior through baseline $E_0$, maximal span $E_{\max}$, midpoint $\text{EC}_{50}$, and dimensionless Hill coefficient $n_H > 0$:

$$E([C]) = E_0 + \frac{E_{\max}\,[C]^{n_H}}{\text{EC}_{50}^{n_H} + [C]^{n_H}}.$$

Normalized fractional effect $f([C]) = (E([C]) - E_0)/E_{\max} = [C]^{n_H}/(\text{EC}_{50}^{n_H} + [C]^{n_H})$ transforms cleanly under the logit relation $\ln\!\left(\frac{f}{1 - f}\right) = n_H \ln([C]/\text{EC}_{50})$. Solving for the concentration span between $10\%$ and $90\%$ fractional effect yields:

$$\frac{\text{EC}_{90}}{\text{EC}_{10}} = 81^{1/n_H}.$$

For a classic Langmuir hyperbola ($n_H = 1$), spanning $10\%$ to $90\%$ effect requires an $81$-fold change in concentration. Raising cooperativity to $n_H = 2$ compresses that span to $\sqrt{81} = 9$-fold, and $n_H = 4$ creates a steep switch spanning only $3$-fold.

## 2. Joint Action: Bliss Independence vs. Loewe Additivity

When two agents $A$ and $B$ act simultaneously in a synthetic assay, two distinct null models define non-interaction:

1. **Bliss Independence (probabilistic independent sites):** If agents act through statistically independent mechanisms yielding individual fractional effects $f_A, f_B \in [0, 1]$, the surviving non-effect fraction is $(1 - f_A)(1 - f_B)$, giving predicted combined effect:
   $$f_{AB,\text{Bliss}} = f_A + f_B - f_A f_B.$$
2. **Loewe Additivity (concentration-equivalent isobole):** If agents act interchangeably on the same target pathway, linear isoboles define the Combination Index ($CI$) at a given effect level $x$:
   $$CI = \frac{[A]}{\text{EC}_{x,A}} + \frac{[B]}{\text{EC}_{x,B}}.$$
   Here $CI < 1$ denotes synergy, $CI = 1$ denotes strict Loewe additivity, and $CI > 1$ denotes antagonism. Notice that for steep Hill curves ($n_H > 1$), sham combinations of a compound with itself satisfy Loewe additivity ($CI = 1$) while often appearing synergistic under Bliss independence.

## 3. Worked Example: Hill Span and Combination Index Audit

Suppose a synthetic assay follows $E([C]) = 15.0 + \frac{80.0\,[C]^{2.0}}{25.0^{2.0} + [C]^{2.0}}$. At $[C] = 50.0\text{ nM}$:

$$E(50.0) = 15.0 + 80.0\,\frac{2500}{625 + 2500} = 15.0 + 80.0(0.80) = 79.0\text{ units}.$$

Because $n_H = 2.0$, the $\text{EC}_{90}/\text{EC}_{10}$ span is $81^{1/2} = 9.0$. Now consider combining agent $A$ ($\text{EC}_{50,A} = 40.0\text{ nM}$, individual $f_A = 0.30$ at $20.0\text{ nM}$) with agent $B$ ($\text{EC}_{50,B} = 100.0\text{ nM}$, individual $f_B = 0.40$ at $25.0\text{ nM}$). Bliss predicts $f_{AB,\text{Bliss}} = 0.30 + 0.40 - (0.30)(0.40) = 0.58$, while the Loewe $50\%$-isobole evaluates $CI = 20.0/40.0 + 25.0/100.0 = 0.75 < 1.0$ if the mixture achieves $50\%$ effect.

## 4. Model Assumptions and Scope Boundaries

The Hill coefficient is an empirical phenomenological steepness parameter rather than a literal count of physical binding sites whenever $n_H$ exceeds unity. Bliss and Loewe models assume monotone, well-defined single-agent baselines and make no claims about clinical combination regimens.
