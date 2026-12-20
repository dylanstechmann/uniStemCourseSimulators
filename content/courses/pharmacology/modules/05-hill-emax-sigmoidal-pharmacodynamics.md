# Hill/$E_{\max}$ Sigmoidal Pharmacodynamics and Joint Effect Models

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Sigmoidal Hill–$E_{\max}$ Curves Beyond Simple Hyperbolas

Empirical and mechanistic concentration-effect curves frequently depart from simple Langmuir hyperbolas ($n_H = 1$) because of cooperative multi-subunit ligand binding, multistep phosphorylation cascades, zero-order ultrasensitivity, or downstream receptor-transducer thresholds. The four-parameter **Hill–$E_{\max}$ model** captures these continuous sigmoidal transitions through baseline output $E_0$, maximal stimulatory span $E_{\max}$, half-maximal potency $\text{EC}_{50}$, and dimensionless Hill steepness coefficient $n_H > 0$:

$$E(C) = E_0 + \frac{E_{\max}\,C^{n_H}}{\text{EC}_{50}^{n_H} + C^{n_H}}.$$

Normalized fractional effect $f(C) = \frac{E(C) - E_0}{E_{\max}} = \frac{C^{n_H}}{\text{EC}_{50}^{n_H} + C^{n_H}}$ maps concentration monotonically from $0$ to $1$. Unlike a binding site count, $n_H$ in whole-pathway pharmacodynamics is a phenomenological sensitivity exponent: values $n_H > 1$ produce switch-like steep curves, whereas $0 < n_H < 1$ produce shallow graded curves spanning many orders of magnitude in concentration.

## 2. First-Principles Derivation: Hill–$E_{\max}$ Curve, Inflection Slope, Dynamic Window, and $I_{\max}$ Form

### 2.1 Cooperative Binding Foundation and Logit Linearization

Consider an idealized oligomeric target $R$ binding $n_H$ molecules of ligand $C$ in a single fully concerted reaction $R + n_H C \rightleftharpoons R C_{n_H}$ with macroscopic dissociation constant $K_{\text{app}} = [R] C^{n_H} / [R C_{n_H}]$. Enforcing conservation $[R]_T = [R] + [R C_{n_H}]$ gives fractional saturation:

$$f(C) = \frac{[R C_{n_H}]}{[R]_T} = \frac{C^{n_H}}{K_{\text{app}} + C^{n_H}} = \frac{C^{n_H}}{\text{EC}_{50}^{n_H} + C^{n_H}}, \qquad \text{EC}_{50} \equiv K_{\text{app}}^{1/n_H}.$$

Solving for the ratio of activated to unactivated fractions yields the **Hill–logit transformation**:

$$\frac{f(C)}{1 - f(C)} = \left(\frac{C}{\text{EC}_{50}}\right)^{n_H} \implies \ln\!\left(\frac{f}{1 - f}\right) = n_H \ln C - n_H \ln \text{EC}_{50}.$$

In base-$10$ logarithms, $\log_{10}\!\left(\frac{f}{1 - f}\right) = n_H \log_{10}(C / \text{EC}_{50})$ is strictly linear with slope $n_H$ and horizontal intercept $\log_{10} \text{EC}_{50}$.

### 2.2 Exact Log-Concentration Slope at $\text{EC}_{50}$

To evaluate the local sensitivity on a logarithmic concentration axis, introduce $x = \ln C$ (so $C = e^x$ and $\frac{d}{dx} = C \frac{d}{dC}$). Differentiating $E(C) = E_0 + E_{\max}\,f(C)$ with respect to $x = \ln C$ gives:

$$\frac{dE}{d(\ln C)} = C\,\frac{dE}{dC} = E_{\max}\,\frac{n_H C^{n_H}(\text{EC}_{50}^{n_H} + C^{n_H}) - C^{n_H}(n_H C^{n_H})}{(\text{EC}_{50}^{n_H} + C^{n_H})^2} = n_H E_{\max}\,\frac{\text{EC}_{50}^{n_H} C^{n_H}}{(\text{EC}_{50}^{n_H} + C^{n_H})^2}.$$

Recognizing $\frac{C^{n_H}}{\text{EC}_{50}^{n_H} + C^{n_H}} = f$ and $\frac{\text{EC}_{50}^{n_H}}{\text{EC}_{50}^{n_H} + C^{n_H}} = 1 - f$, this simplifies cleanly to the logistic differential identity:

$$\frac{dE}{d(\ln C)} = n_H E_{\max}\,f(1 - f).$$

Differentiating a second time with respect to $\ln C$ locates the exact inflection point:

$$\frac{d^2 E}{d(\ln C)^2} = n_H E_{\max}\,(1 - 2f)\,\frac{df}{d(\ln C)} = n_H^2 E_{\max}\,f(1 - f)(1 - 2f).$$

Setting $\frac{d^2 E}{d(\ln C)^2} = 0$ on $f \in (0, 1)$ gives $f = 1/2$ (i.e., $C = \text{EC}_{50}$), proving that $\text{EC}_{50}$ is the unique inflection point of the semi-log concentration-response curve. Substituting $f = 1/2$ yields the exact maximal log-concentration slopes:

$$\left.\frac{dE}{d(\ln C)}\right|_{C=\text{EC}_{50}} = \frac{n_H E_{\max}}{4}, \qquad \left.\frac{dE}{d(\log_{10} C)}\right|_{C=\text{EC}_{50}} = \frac{\ln(10)\,n_H E_{\max}}{4} \approx 0.5756\,n_H E_{\max}.$$

In linear concentration coordinates, by contrast, $\frac{dE}{dC} = \frac{n_H E_{\max}}{C} f(1 - f)$ is maximized at $C = \text{EC}_{50}\left(\frac{n_H - 1}{n_H + 1}\right)^{1/n_H}$ for $n_H > 1$ (and at $C = 0$ for $n_H \le 1$), demonstrating why semi-log plots symmetrize sigmoidal response transitions.

### 2.3 Exact $10\%$–$90\%$ Dynamic Window Width ($81^{1/n_H}$)

Define $\text{EC}_{10}$ and $\text{EC}_{90}$ by $f(\text{EC}_{10}) = 0.10$ and $f(\text{EC}_{90}) = 0.90$. Evaluating the logit equation at both levels gives:

$$\ln\!\left(\frac{0.90}{0.10}\right) = \ln(9) = n_H \ln\!\left(\frac{\text{EC}_{90}}{\text{EC}_{50}}\right), \qquad \ln\!\left(\frac{0.10}{0.90}\right) = -\ln(9) = n_H \ln\!\left(\frac{\text{EC}_{10}}{\text{EC}_{50}}\right).$$

Subtracting the second equation from the first cancels $\text{EC}_{50}$ identically:

$$n_H \ln\!\left(\frac{\text{EC}_{90}}{\text{EC}_{10}}\right) = \ln(9) - \ln\!\left(\frac{1}{9}\right) = \ln(81) \implies \frac{\text{EC}_{90}}{\text{EC}_{10}} = 81^{1/n_H}.$$

In log-decade width, the $10\%$–$90\%$ window spans $\Delta \log_{10} C = \frac{\log_{10}(81)}{n_H} \approx \frac{1.9085}{n_H}$ decades. Raising $n_H$ from $1$ to $2$ narrows the concentration window from $81$-fold to $9$-fold; at $n_H = 4$, the entire response transitions across only a $3$-fold concentration span ($\approx 0.48$ decades), creating an almost binary threshold switch.

### 2.4 Baseline-Corrected Inhibitory $I_{\max}$ Transformation

Many pharmacological effectors depress an active baseline signal $E_0 > 0$ rather than stimulating from rest. Replacing $+E_{\max}$ with $-I_{\max}$ produces the inhibitory Hill–$I_{\max}$ model:

$$E(C) = E_0 - \frac{I_{\max}\,C^{n_H}}{\text{IC}_{50}^{n_H} + C^{n_H}} = E_0\!\left(1 - \frac{f_{\max}\,C^{n_H}}{\text{IC}_{50}^{n_H} + C^{n_H}}\right), \qquad f_{\max} = \frac{I_{\max}}{E_0} \in (0, 1].$$

Here $E_{\min} = E_0 - I_{\max} = E_0(1 - f_{\max})$ is the asymptotic floor as $C \to \infty$ (non-negative whenever $I_{\max} \le E_0$). Notice a critical distinction between **full inhibition** ($I_{\max} = E_0, E_{\min} = 0$) and **partial inhibition** ($I_{\max} < E_0, E_{\min} > 0$):
- At $C = \text{IC}_{50}$, response equals the midpoint between baseline and floor, $E(\text{IC}_{50}) = E_0 - \frac{1}{2}I_{\max} = \frac{E_0 + E_{\min}}{2}$, *not* $0.5\,E_0$ unless inhibition is complete ($f_{\max} = 1$).
- Defining normalized residual activity $u(C) = \frac{E(C) - E_{\min}}{E_0 - E_{\min}} = \frac{\text{IC}_{50}^{n_H}}{\text{IC}_{50}^{n_H} + C^{n_H}}$ maps the inhibitory curve directly onto the stimulatory logit form with reversed sign:
  $$\ln\!\left(\frac{u}{1 - u}\right) = -n_H \ln\!\left(\frac{C}{\text{IC}_{50}}\right), \qquad \left.\frac{dE}{d(\ln C)}\right|_{C=\text{IC}_{50}} = -\frac{n_H I_{\max}}{4}.$$
  Consequently, both the relative $\text{IC}_{90}/\text{IC}_{10} = 81^{1/n_H}$ span and the inflection-slope magnitude depend strictly on $I_{\max}$ and $n_H$.

### 2.5 Joint Action Models: Bliss Independence vs. Loewe Additivity

When two agents $A$ and $B$ act concurrently in a synthetic assay, two incompatible null hypotheses define non-interaction:
1. **Bliss Independence (statistically independent sites):** If agents act through independent pathways with fractional effects $f_A, f_B \in [0, 1]$, the probability that neither pathway triggers is $(1 - f_A)(1 - f_B)$, predicting:
   $$f_{AB,\text{Bliss}} = 1 - (1 - f_A)(1 - f_B) = f_A + f_B - f_A f_B.$$
2. **Loewe Additivity (concentration-equivalent isobole):** If $A$ and $B$ substitute linearly for one another at a shared site, the Combination Index ($\text{CI}$) at target effect level $x$ obeys:
   $$\text{CI} = \frac{C_A}{\text{EC}_{x,A}} + \frac{C_B}{\text{EC}_{x,B}},$$
   where $\text{CI} < 1$ signals synergy, $\text{CI} = 1$ signals strict Loewe additivity, and $\text{CI} > 1$ signals antagonism. Crucially, testing a sham mixture of an agent with itself ($A = B$ at $C_A = C_B = \frac{1}{2}\text{EC}_{50}$) always yields $\text{CI} = 1$, yet for steep Hill slopes ($n_H > 1$) individual $f(\frac{1}{2}\text{EC}_{50}) = \frac{1}{1 + 2^{n_H}} < 0.25$ makes $f_{AB,\text{Bliss}} < 0.50$, falsely flagging self-combination as "Bliss synergy"!

## 3. Quantitative Scaling & Regime Comparison

| Steepness Regime ($n_H$) | Dynamic Window $\text{EC}_{90}/\text{EC}_{10}$ | Log-Decade Width $\log_{10}(\text{EC}_{90}/\text{EC}_{10})$ | Inflection Slope $dE/d(\ln C)$ | Normalized Self-Combination Bliss Artifact at $\frac{1}{2}\text{EC}_{50} + \frac{1}{2}\text{EC}_{50}$ | Mechanistic Interpretation |
| --- | --- | --- | --- | --- | --- |
| Shallow graded ($n_H = 0.5$) | $6561$-fold | $3.82$ decades | $0.125\,E_{\max}$ | $f_{\text{Bliss}} = 0.657 > 0.50$ (apparent antagonism) | Heterogeneous targets or negative cooperativity |
| Langmuir hyperbola ($n_H = 1.0$) | $81$-fold | $1.91$ decades | $0.250\,E_{\max}$ | $f_{\text{Bliss}} = 0.556 > 0.50$ | Single homogeneous non-cooperative binding site |
| Moderate cooperative ($n_H = 2.0$) | $9.0$-fold | $0.95$ decades | $0.500\,E_{\max}$ | $f_{\text{Bliss}} = 0.360 < 0.50$ (apparent synergy) | Cooperative dimer or two-step amplification cascade |
| Steep switch ($n_H = 4.0$) | $3.0$-fold | $0.48$ decades | $1.000\,E_{\max}$ | $f_{\text{Bliss}} = 0.114 < 0.50$ (strong false synergy) | Ultrasensitive multistep threshold or cooperative tetramer |
| Extreme threshold ($n_H = 8.0$) | $1.73$-fold | $0.24$ decades | $2.000\,E_{\max}$ | $f_{\text{Bliss}} = 0.0078 \ll 0.50$ | Near-stepwise all-or-none switching transition |

## 4. Worked Example: Hill Inflection Slope, Inhibitory Transform, and Combination Index

Suppose a synthetic stimulatory pathway follows $E(C) = 15.0 + \frac{80.0\,C^{2.0}}{25.0^{2.0} + C^{2.0}}$.

1. **Response, dynamic span, and inflection slope:** At $C = 50.0\text{ nM}$:
   $$E(50.0) = 15.0 + 80.0\,\frac{2500}{625 + 2500} = 15.0 + 80.0(0.80) = 79.0\text{ units}.$$
   With $n_H = 2.0$, the $10\%$–$90\%$ span is $\text{EC}_{90}/\text{EC}_{10} = 81^{1/2} = 9.0$ ($\text{EC}_{10} = 25.0/3 = 8.33\text{ nM}$, $\text{EC}_{90} = 25.0 \times 3 = 75.0\text{ nM}$), and the maximal semi-log inflection slope at $C = 25.0\text{ nM}$ is:
   $$\left.\frac{dE}{d(\ln C)}\right|_{\text{EC}_{50}} = \frac{2.0 \times 80.0}{4} = 40.0\text{ units per }\ln\text{-unit}.$$
2. **Baseline-corrected inhibitory check:** Consider a partial inhibitor with $E_0 = 100.0$ units, $I_{\max} = 60.0$ units ($E_{\min} = 40.0$ units), $\text{IC}_{50} = 10.0\text{ nM}$, and $n_H = 1.0$. At $C = 10.0\text{ nM}$, $E = 100.0 - 30.0 = 70.0$ units (not $50.0$ units); reaching absolute output $E = 50.0$ units requires $60.0 C / (10.0 + C) = 50.0 \implies C = 50.0\text{ nM}$ ($5\times \text{IC}_{50}$).
3. **Joint-effect comparison:** Combining agent $A$ ($\text{EC}_{50,A} = 40.0\text{ nM}$, $f_A = 0.30$ at $20.0\text{ nM}$) with agent $B$ ($\text{EC}_{50,B} = 100.0\text{ nM}$, $f_B = 0.40$ at $25.0\text{ nM}$) gives Bliss prediction $f_{AB,\text{Bliss}} = 0.30 + 0.40 - (0.30)(0.40) = 0.58$, while an observed $50\%$ mixture effect yields Loewe $\text{CI} = 20.0/40.0 + 25.0/100.0 = 0.75 < 1.0$.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Literal binding-site misinterpretation of $n_H$:** Because real multi-site macromolecules populate partially bound intermediates ($RL_1, RL_2, \dots$), physical cooperative binding satisfies $n_H \le N_{\text{sites}}$; conversely, signaling cascades can yield $n_H > 4$ even for a monomeric single-site receptor.
- **Unanchored upper plateau ($E_{\max}$) or baseline ($E_0$):** Sampling concentrations that stop below $3\,\text{EC}_{50}$ creates extreme collinearity between $E_{\max}$, $\text{EC}_{50}$, and $n_H$, inflating confidence intervals across all three parameters.
- **Non-monotonic (bell-shaped / hormetic) curves:** Secondary low-affinity inhibitory targets or toxicity at high $C$ bend responses downward at high concentrations, violating monotone four-parameter Hill assumptions.
- **Mismatched maximal asymptotes in Loewe isoboles:** Standard $\text{CI} = C_A/\text{EC}_{x,A} + C_B/\text{EC}_{x,B}$ is undefined whenever a partial agonist $B$ cannot reach target effect $x$ on its own, requiring generalized response-surface or HSA comparisons.

All models represent idealized synthetic concentration-effect equations and make no clinical combination or treatment claims.
