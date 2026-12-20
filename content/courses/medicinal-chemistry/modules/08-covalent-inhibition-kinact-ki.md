# Targeted Covalent Inhibition: Two-Step $k_{\text{inact}}/K_I$ Kinetics and Warhead Selectivity

**Course:** Medicinal Chemistry (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, synthesis-recipe, or dosing claims.

## 1. Two-Step Covalent Mechanism and Warhead Selectivity

Targeted covalent inhibitors (TCIs) combine a selective noncovalent recognition scaffold with a mildly electrophilic warhead (such as an acrylamide, vinyl sulfonamide, chloroacetamide, or nitrile) geometrically aligned to react with a nonconserved nucleophilic pocket residue—most commonly cysteine or catalytic serine. Unlike indiscriminate alkylators, a well-designed TCI achieves high potency primarily through nanomolar noncovalent binding ($K_I$) paired with a modest intrinsic chemical reactivity toward biological thiols such as glutathione (GSH).

Irreversible covalent inactivation proceeds through two coupled kinetic steps:

$$E + I \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} E\cdot I \overset{k_{\text{inact}}}{\longrightarrow} E\text{–}I^*,$$

where $K_I$ governs noncovalent engagement and $k_{\text{inact}}$ ($\text{s}^{-1}$) is the maximal first-order rate of covalent bond formation inside the pre-formed $E\cdot I$ complex. Because covalent inactivation accumulates irreversibly over time, single-timepoint $\text{IC}_{50}(t)$ values drift steadily downward with pre-incubation duration and cannot be compared across different protocols. Instead, the second-order inactivation efficiency **$k_{\text{inact}}/K_I$** ($\text{M}^{-1}\text{s}^{-1}$) and the **covalent thiol selectivity index** $S_{\text{cov}} = (k_{\text{inact}}/K_I) / k_{\text{GSH}}$ provide rigorous, time-independent design metrics. Introducing a finite reverse bond-cleavage rate ($k_{-2} > 0$, as in $\alpha$-cyanoacrylamides or nitriles) creates **reversible-covalent** inhibitors whose target residence time can be tuned precisely without permanent off-target adduct accumulation.

## 2. First-Principles Derivations

### 2.1 Hyperbolic $k_{\text{obs}}([I])$, $k_{\text{inact}}/K_I$, and Continuous Progress-Curve Integration

Consider excess inhibitor ($[I] \gg [E]_T$) so $[I]$ remains constant during inactivation. Defining total un-inactivated (active) enzyme as $[E]_{\text{act}}\!(t) = [E]\!(t) + [EI]\!(t)$ and applying the quasi-steady-state approximation (QSSA) to the reversible intermediate $E\cdot I$ (assuming $E + I \rightleftharpoons E\cdot I$ relaxes rapidly relative to irreversible depletion of $[E]_{\text{act}}$):

$$\frac{d[EI]}{dt} = k_1 [E][I] - (k_{-1} + k_{\text{inact}})[EI] \approx 0 \implies \frac{[E][I]}{[EI]} = \frac{k_{-1} + k_{\text{inact}}}{k_1} \equiv K_I.$$

Note that $K_I = K_i + k_{\text{inact}}/k_1$ equals the true equilibrium dissociation constant $K_i = k_{-1}/k_1$ only in the rapid-equilibrium limit ($k_{\text{inact}} \ll k_{-1}$); whenever chemical inactivation competes with dissociation ($k_{\text{inact}} \gtrsim k_{-1}$), $K_I$ strictly exceeds $K_i$. Expressing $[EI]$ as a fraction of remaining active enzyme gives:

$$[EI]\!(t) = [E]_{\text{act}}\!(t)\,\frac{[I]}{K_I + [I]}.$$

Because irreversible bond formation depletes active enzyme at rate $d[E]_{\text{act}}/dt = -k_{\text{inact}}[EI]$, substituting $[EI]\!(t)$ yields an exact first-order exponential decay:

$$\frac{d[E]_{\text{act}}}{dt} = -\left(\frac{k_{\text{inact}}\,[I]}{K_I + [I]}\right)[E]_{\text{act}} \equiv -k_{\text{obs}}([I])\,[E]_{\text{act}},$$

$$[E]_{\text{act}}(t) = [E]_0\,e^{-k_{\text{obs}} t}, \qquad k_{\text{obs}}([I]) = \frac{k_{\text{inact}}\,[I]}{K_I + [I]}, \qquad t_{1/2,\text{inact}} = \frac{\ln 2}{k_{\text{obs}}}.$$

In a continuous substrate-turnover assay with competing substrate $[S]$ (where $E + S \rightleftharpoons ES$ competes with $E + I \rightleftharpoons EI$), substrate shifts the apparent binding constant exactly as in Cheng–Prusoff: $K_I^{\text{app}} = K_I(1 + [S]/K_m)$. Because instantaneous product-formation velocity decays as $v(t) = d[P]/dt = v_i e^{-k_{\text{obs}} t}$, integrating from $0$ to $t$ yields the classic **exponential progress curve**:

$$[P]\!(t) = \int_0^t v_i\,e^{-k_{\text{obs}} \tau}\,d\tau = \frac{v_i}{k_{\text{obs}}}\left(1 - e^{-k_{\text{obs}} t}\right),$$

which plateaus at final product yield $[P]_\infty = v_i / k_{\text{obs}}$. Fitting $[P]\!(t)$ across a range of $[I]$ extracts $k_{\text{obs}}([I])$, and nonlinear hyperbolic regression of $k_{\text{obs}}$ versus $[I]$ isolates $k_{\text{inact}}$ (horizontal asymptote) and $K_I$ (half-saturating concentration). In the dilute limit $[I] \ll K_I$, $k_{\text{obs}} \approx \left(\frac{k_{\text{inact}}}{K_I}\right)[I]$, proving that the **second-order inactivation efficiency** equals:

$$\frac{k_{\text{inact}}}{K_I} = \frac{k_1\,k_{\text{inact}}}{k_{-1} + k_{\text{inact}}}.$$

### 2.2 Exact Time-Dependent $\text{IC}_{50}(t)$ Relation

Suppose a pre-incubation assay incubates enzyme with irreversible inhibitor for duration $t$ (without competing substrate) before measuring residual activity $v(t)/v_0 = [E]_{\text{act}}(t)/[E]_0 = e^{-k_{\text{obs}}([I])\,t}$. Setting residual activity to $50\%$ at $[I] = \text{IC}_{50}(t)$ requires:

$$e^{-k_{\text{obs}}(\text{IC}_{50})\,t} = \frac{1}{2} \implies k_{\text{obs}}(\text{IC}_{50}) = \frac{k_{\text{inact}}\,\text{IC}_{50}(t)}{K_I + \text{IC}_{50}(t)} = \frac{\ln 2}{t}.$$

Solving algebraically for $\text{IC}_{50}(t)$ yields the exact **hyperbolic time-dependent $\text{IC}_{50}$ equation**:

$$\text{IC}_{50}(t) = \frac{K_I\,\ln 2}{k_{\text{inact}}\,t - \ln 2} \qquad \left(\text{valid for } t > \frac{\ln 2}{k_{\text{inact}}}\right).$$

This exact derivation reveals two critical pitfalls obscured by the dilute approximation $\text{IC}_{50}(t) \approx \frac{\ln 2}{(k_{\text{inact}}/K_I)\,t}$:
1. If pre-incubation time is shorter than the saturating inactivation half-life ($t \le \ln(2)/k_{\text{inact}}$), even infinitely high $[I]$ cannot inactivate $50\%$ of enzyme covalently during $t$, so covalent $\text{IC}_{50}(t)$ diverges (any measured $50\%$ drop reflects pure noncovalent binding $K_i$ instead).
2. In the long-time regime ($k_{\text{inact}} t \gg \ln 2$), $\text{IC}_{50}(t)$ shrinks as $1/t$ until hitting the stoichiometric Morrison floor $[E]_T / 2$, erasing any ability to distinguish a fast-reacting weak binder from a selective nanomolar TCI using a single timepoint.

### 2.3 Reversible-Covalent Kinetics and Tunable Residence Time

In **reversible-covalent inhibition**, covalent bond formation is reversible with off-rate $k_{-2}$:

$$E + I \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} E\cdot I \underset{k_{-2}}{\overset{k_2}{\rightleftharpoons}} E\text{–}I^*.$$

Under rapid noncovalent equilibration ($[EI] = [E][I]/K_i$ with $K_i = k_{-1}/k_1$), the fractional equilibrium occupancy in the covalent state satisfies $[E\text{–}I^*]/[EI] = k_2 / k_{-2}$, yielding an overall **thermodynamic dissociation constant** $K_i^*$:

$$K_i^* = \frac{[E][I]}{[EI] + [E\text{–}I^*]} = \frac{K_i}{1 + k_2 / k_{-2}}.$$

Forming the covalent bond boosts apparent equilibrium potency by $(1 + k_2 / k_{-2})$. Tracking approach to equilibrium after rapid mixing gives a nonzero $y$-intercept in the $k_{\text{obs}}([I])$ plot:

$$k_{\text{obs}}([I]) = k_{-2} + \frac{k_2\,[I]}{K_i + [I]}.$$

Unlike irreversible TCIs (whose $k_{\text{obs}}([I])$ passes through the origin), a nonzero $y$-intercept $k_{-2} > 0$ directly confirms reversibility. Upon rapid washout ($[I] \to 0$), complex dissociation follows an effective residence time $\tau_{\text{rev}} \approx \frac{1}{k_{-2}}\left(1 + \frac{k_2}{k_{-1}}\right)$ and half-life $t_{1/2,\text{off}} = \ln(2)\,\tau_{\text{rev}}$. Tuning electron-withdrawing substituents on an $\alpha$-cyanoacrylamide modulates $k_{-2}$ across four orders of magnitude (minutes to days) without creating permanent haptenated off-target adducts.

## 3. Quantitative Scaling & Regime Comparison

| Covalent Kinetic Regime | Control Parameter | Governing Law | Diagnostic Experimental Signature |
| --- | --- | --- | --- |
| Dilute irreversible ($[I] \ll K_I$) | $[I] / K_I \ll 1$ | $k_{\text{obs}} \approx (k_{\text{inact}}/K_I)[I]$ | Linear $k_{\text{obs}}$ vs. $[I]$; $k_{\text{inact}}$ and $K_I$ individually unidentifiable |
| Saturating irreversible ($[I] \gtrsim K_I$) | $[I] / K_I \sim 0.3\text{–}5$ | $k_{\text{obs}} = \dfrac{k_{\text{inact}}[I]}{K_I + [I]}$ | Hyperbolic curvature separates $k_{\text{inact}}$ from $K_I$; passes through $(0, 0)$ |
| Short pre-incubation ($k_{\text{inact}} t \lesssim \ln 2$) | $k_{\text{inact}} t \le 0.693$ | Covalent $\text{IC}_{50}(t)$ undefined | Observed $\text{IC}_{50}$ reflects noncovalent $K_i$ rather than $k_{\text{inact}}/K_I$ |
| Long pre-incubation ($k_{\text{inact}} t \gg \ln 2$) | $k_{\text{inact}} t \gg 1$ | $\text{IC}_{50}(t) \approx \dfrac{\ln 2}{(k_{\text{inact}}/K_I)\,t}$ | $\text{IC}_{50}$ collapses inversely with $t$ until hitting $[E]_T / 2$ floor |
| Reversible-covalent tuning | $k_{-2} > 0$, $k_2 / k_{-2} \gg 1$ | $k_{\text{obs}} = k_{-2} + \dfrac{k_2 [I]}{K_i + [I]}$ | Positive $y$-intercept $k_{-2}$; jump-dilution restores enzyme activity |
| High thiol selectivity | $S_{\text{cov}} = \dfrac{k_{\text{inact}}/K_I}{k_{\text{GSH}}} > 10^4$ | Low $k_{\text{GSH}}$ + nanomolar $K_I$ | Potent target labeling with minimal nonspecific GSH consumption |

## 4. Worked Example: $k_{\text{obs}}$, Exact $\text{IC}_{50}(t)$, and Thiol Selectivity

Suppose a cysteine-targeting covalent analog has $K_I = 150\text{ nM}$ ($1.50 \times 10^{-7}\text{ M}$), $k_{\text{inact}} = 3.60 \times 10^{-3}\text{ s}^{-1}$, and intrinsic buffer thiol reactivity $k_{\text{GSH}} = 0.240\text{ M}^{-1}\text{s}^{-1}$:

1. **Second-order covalent efficiency and GSH selectivity:**
   $$\frac{k_{\text{inact}}}{K_I} = \frac{3.60 \times 10^{-3}}{1.50 \times 10^{-7}} = 2.40 \times 10^4\text{ M}^{-1}\text{s}^{-1}, \qquad S_{\text{cov}} = \frac{2.40 \times 10^4}{0.240} = 1.00 \times 10^5.$$
2. **Pseudo-first-order rate and inactivation half-life at $[I] = 75.0\text{ nM}$:**
   $$k_{\text{obs}} = \frac{(3.60 \times 10^{-3})(75.0)}{150 + 75.0} = 1.20 \times 10^{-3}\text{ s}^{-1}, \qquad t_{1/2,\text{inact}} = \frac{\ln 2}{1.20 \times 10^{-3}} = 577.6\text{ s}\;(9.63\text{ min}).$$
3. **Exact vs. approximate $\text{IC}_{50}(t)$ at $t = 600\text{ s}$ ($10.0\text{ min}$):**
   Since $k_{\text{inact}} t = (3.60 \times 10^{-3})(600) = 2.160 > \ln 2$:
   $$\text{IC}_{50}^{\text{exact}}(600\text{ s}) = \frac{150 \times 0.69315}{2.160 - 0.69315} = \frac{103.97}{1.46685} = 70.88\text{ nM}.$$
   By contrast, the dilute approximation $\ln(2) / [(k_{\text{inact}}/K_I)t] = 48.14\text{ nM}$ underestimates $\text{IC}_{50}(600\text{ s})$ by $32\%$ because $70.9\text{ nM}$ is already nearly half of $K_I$, where saturation is pronounced.

## 5. Model Breakdown & Experimental Confounders

- **Inhibitor depletion via enzyme stoichiometry or buffer instability:** Both hyperbolic $k_{\text{obs}}$ fitting and exponential progress curves require $[I] \gg [E]_T$ and chemical stability of the warhead over the assay window. If $[I] \lesssim 5\,[E]_T$ or if the warhead hydrolyzes/reacts with assay DTT or $\beta$-mercaptoethanol reducing agents, effective $[I]\!(t)$ decays mid-run and biases $k_{\text{obs}}$ downward; replacing millimolar DTT with non-thiol TCEP avoids warhead scavenging.
- **Substrate depletion and non-exponential progress curves:** In continuous assays, if substrate consumption drops $[S]$ significantly before inactivation completes, velocity curves bend downward even without covalent reaction, falsely inflating $k_{\text{obs}}$ unless matched no-inhibitor controls are co-fit.
- **Unresolved linear $k_{\text{obs}}$ when $K_I$ exceeds solubility:** If poor solubility or assay cytotoxicity prevents testing $[I] \ge K_I$, $k_{\text{obs}}([I])$ stays linear and yields only the ratio $k_{\text{inact}}/K_I$, leaving $k_{\text{inact}}$ and $K_I$ individually collinear.
- **Target resynthesis and covalent resistance mutations:** In cellular contexts, durable target suppression is capped by de novo protein resynthesis rate $k_{\text{syn}}$, and a single point mutation of the nucleophilic cysteine (e.g., $\text{Cys} \to \text{Ser}$) abolishes $k_{\text{inact}}$ while leaving only weak noncovalent $K_i$.

All models are synthetic biochemical kinetics excluding clinical safety, in vivo pharmacology, regulatory claims, or synthetic warhead preparation.
