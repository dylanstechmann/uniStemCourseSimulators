# Force history, survival and rupture distributions

A constant-force off-rate does not directly give the rupture-force distribution during a force ramp. The bond experiences changing hazard as force rises, and survival depends on the whole prior history. This original foundation integrates a stipulated single-bond law, derives a force density and distinguishes its mode from its median. All rates and force scales are invented mathematical inputs, not measurements of a receptor, material or cell.

## Begin with survival under a declared history

Assume one initially intact bond, irreversible rupture, and no rebinding or competing dissociation pathway. Stipulate the exponential slip-bond off-rate

$$
k(F) = k_0 \exp\!\left(\frac{F}{F_b}\right), \qquad k_0 > 0\;(\mathrm{s}^{-1}), \qquad F_b > 0\;(\mathrm{pN}).
$$

Under any prescribed nonnegative force history $F(t)$ for $t \ge 0$, the survival probability $S(t)$ (the probability the bond remains intact up to time $t$) satisfies the first-order kinetic ODE

$$
\frac{dS}{dt} = -k\bigl(F(t)\bigr)\,S(t), \qquad S(0) = 1.
$$

Separating variables and integrating from $0$ to $t$ defines the dimensionless **cumulative hazard** $H(t)$ and exact survival function:

$$
H(t) = \int_0^t k\bigl(F(s)\bigr)\,ds, \qquad S(t) = \exp\bigl(-H(t)\bigr).
$$

An instantaneous off-rate $k(F)$ has dimensions of inverse time ($\mathrm{s}^{-1}$); it is not a probability, and its product with a finite time need not be bounded by one. Under constant force $F(t) = F_c$, $H(t) = k(F_c)\,t$ and survival decays exponentially in time; that shortcut fails whenever force changes substantially during the bond's lifetime.

A Bell-type single-barrier interpretation sometimes writes $F_b = k_B T / x^\ddagger$ (equivalently $k_B T / x_b$) under its chosen barrier-distance assumption. Here $F_b$ itself is a supplied model coefficient. Selecting this law does not describe catch bonds, load-sharing bond clusters, or an empirically identified energy landscape merely because its parameters are positive.

## Convert a linear ramp into a force law

For a constant loading rate $r > 0$, prescribe $F(t) = r t$ so $t = F / r$ and $dt = dF / r$. Changing variables in the hazard integral from time $s$ to force $u = r s$ gives the exact cumulative hazard and survivor as functions of force $F \ge 0$:

$$
H(F) = \int_0^F \frac{k_0}{r}\,e^{u/F_b}\,du = \frac{k_0 F_b}{r}\left(e^{F/F_b} - 1\right), \qquad S(F) = e^{-H(F)}.
$$

Because rupture is monotonic in $F$ along the ramp, the cumulative distribution function of rupture force is $1 - S(F)$, and differentiating yields the **rupture-force probability density** $p_F(F)$:

$$
p_F(F) = -\frac{dS}{dF} = \frac{k(F)}{r}\,S(F) = \frac{k_0}{r}\exp\!\left(\frac{F}{F_b} - \frac{k_0 F_b}{r}\left(e^{F/F_b} - 1\right)\right).
$$

The factor $1/r$ arises from the time-to-force Jacobian $dt/dF = 1/r$. Integrating $p_F(F)$ over $F \in [0, \infty)$ returns exactly $S(0) - \lim_{F \to \infty} S(F) = 1 - 0 = 1$ in this unbounded ideal ramp; a finite observation horizon $F_{\max}$ leaves a surviving, right-censored fraction $S(F_{\max}) > 0$.

## Mode and quantile answer different questions

To find the most probable rupture force (the **mode**), differentiate $\ln p_F(F) = \ln(k_0/r) + F/F_b - H(F)$ with respect to $F$:

$$
\frac{d}{dF}\ln p_F(F) = \frac{1}{F_b} - \frac{k(F)}{r}, \qquad \frac{d^2}{dF^2}\ln p_F(F) = -\frac{k(F)}{r F_b} < 0.
$$

Because $\ln p_F$ is strictly concave everywhere on $[0, \infty)$, any stationary point $k(F) = r / F_b$ is the unique global maximum. Solving $k_0 e^{F/F_b} = r / F_b$ yields an eligible **interior mode** whenever $r > k_0 F_b$:

$$
F_{\mathrm{mode}} = F_b \ln\!\left(\frac{r}{k_0 F_b}\right) \qquad (r > k_0 F_b).
$$

If instead $r \le k_0 F_b$, then $\frac{d}{dF}\ln p_F(F) \le 0$ for all $F \ge 0$, so the density decreases monotonically from zero and its maximum lies at the boundary $F_{\mathrm{mode}} = 0$; a negative algebraic value of $F_b \ln(r / (k_0 F_b))$ is **not** a physical negative rupture force.

For any cumulative probability **quantile** $q \in (0, 1)$, solve $S(F_q) = 1 - q$, equivalently $H(F_q) = -\ln(1 - q)$:

$$
\frac{k_0 F_b}{r}\left(e^{F_q/F_b} - 1\right) = -\ln(1 - q) \implies F_q = F_b \ln\!\left(1 + \frac{r}{k_0 F_b}\bigl(-\ln(1 - q)\bigr)\right).
$$

Setting $q = 1/2$ gives the **median** $F_{0.5} = F_b \ln\!\left(1 + \frac{r \ln 2}{k_0 F_b}\right)$. Because the rupture-force distribution is asymmetric (skewed), the density peak $F_{\mathrm{mode}}$ and the $50\%$ cumulative split $F_{0.5}$ need not coincide, and neither is an observed guarantee for any single bond realization.

## Worked and distinct rehearsal

**Worked example.** Choose $k_0 = 0.1\;\mathrm{s}^{-1}$, $F_b = 2\;\mathrm{pN}$, and $r = 1\;\mathrm{pN/s}$. The dimensionless ratio is $k_0 F_b / r = 0.2$ (so $r / (k_0 F_b) = 5 > 1$, guaranteeing an interior mode):

$$
\begin{aligned}
F_{\mathrm{mode}} &= 2\ln 5 \approx 3.2188758\;\mathrm{pN}, \\
F_{0.5} &= 2\ln\!\left(1 + 5\ln 2\right) \approx 2.9928680\;\mathrm{pN}.
\end{aligned}
$$

Here $F_{\mathrm{mode}} > F_{0.5}$: these distinct summaries arise from the same specified distribution.

**Distinct rehearsal.** Now set $k_0 = 0.2\;\mathrm{s}^{-1}$, $F_b = 3\;\mathrm{pN}$, and $r = 1.2\;\mathrm{pN/s}$, so $r / (k_0 F_b) = 2$. At $F = 3\;\mathrm{pN}$ ($F/F_b = 1$):

$$
\begin{aligned}
H(3\;\mathrm{pN}) &= \frac{e - 1}{2} \approx 0.85914091, \qquad S(3\;\mathrm{pN}) = e^{-H(3)} \approx 0.42352577, \\
F_{\mathrm{mode}} &= 3\ln 2 \approx 2.0794415\;\mathrm{pN}, \qquad F_{0.5} = 3\ln(1 + 2\ln 2) \approx 2.6092251\;\mathrm{pN}.
\end{aligned}
$$

Notice that here $F_{\mathrm{mode}} < F_{0.5}$: the ordering between mode and median reverses relative to the worked example and is not a universal rule.

Doubling only the rehearsal loading rate to $r = 2.4\;\mathrm{pN/s}$ ($r / (k_0 F_b) = 4$) shifts both summaries upward:

$$
F_{\mathrm{mode}} = 3\ln 4 \approx 4.1588831\;\mathrm{pN}, \qquad F_{0.5} = 3\ln(1 + 4\ln 2) \approx 3.9832843\;\mathrm{pN}.
$$

At the original rate ($r = 1.2\;\mathrm{pN/s}$), the $90\text{th}$ percentile ($q = 0.90$, $-\ln(0.10) = \ln 10$) is

$$
F_{0.90} = 3\ln(1 + 2\ln 10) \approx 5.1710683\;\mathrm{pN}.
$$

For a separate slow rate $r = 0.3\;\mathrm{pN/s}$, $r < k_0 F_b = 0.6\;\mathrm{pN/s}$, so the log-density derivative is negative at $F = 0$ and the true mode sits at the boundary $F_{\mathrm{mode}} = 0$.

## Verify history and identification

Compare the closed-form integrated hazard $S(F) = e^{-H(F)}$ against direct numerical ODE integration (such as Runge–Kutta) of $dS/dt = -k(r t)\,S$ and verify convergence under time-step refinement. Generate synthetic rupture forces by inverse-transform sampling ($F_i = F_{U_i}$ with $U_i \sim \mathrm{Uniform}(0, 1)$) and compare empirical survival and quantiles against the exact curves, accounting for finite-sample uncertainty. Numerical agreement verifies the implementation under the stipulated model, not an empirical bond law.

Across eligible interior-mode loading rates ($r > k_0 F_b$), plotting $F_{\mathrm{mode}}$ against $\ln r$ yields a straight line whose slope identifies $F_b$ (the Evans–Ritchie dynamic force spectroscopy signature):

$$
\frac{\partial F_{\mathrm{mode}}}{\partial (\ln r)} = F_b \qquad (r > k_0 F_b).
$$

Measuring one mode at a single loading rate leaves $(k_0, F_b)$ confounded along a curve, and a slow boundary-mode regime ($r \le k_0 F_b$) cannot be fitted as though every mode obeyed the interior logarithmic law. Instrument retraction rate also need not equal the per-bond loading rate when linker compliance or parallel load sharing modifies the force history $F(t)$.

[MIT OCW 20.310J Spring 2015 calendar](https://ocw.mit.edu/courses/20-310j-molecular-cellular-and-tissue-biomechanics-spring-2015/pages/calendar/) lecture 5 supplies link-only mechanochemical-rate scope. Classical bibliographic credit: G. I. Bell, *Models for the specific adhesion of cells to cells* (1978), [PMID 347575](https://pubmed.ncbi.nlm.nih.gov/347575/), DOI 10.1126/science.347575. Metadata was verified through NCBI; full paper text was not examined. The selected law and calculations here are self-contained original AI-assisted instruction, with no source prose, figure, problem or data imported. General bond kinetics, empirical identification and qualified review remain open; the course stays partial and unreviewed.
