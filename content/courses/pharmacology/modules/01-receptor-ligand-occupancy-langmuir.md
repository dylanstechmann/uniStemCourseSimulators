# Receptor-Ligand Occupancy, Law of Mass Action, and Ligand Depletion

**Course:** Pharmacology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Reversible Bimolecular Binding and the Langmuir Isotherm

At the molecular level, pharmacological target engagement begins with reversible bimolecular association between a free ligand $L$ and a macromolecular receptor $R$ inside a well-mixed aqueous medium:

$$R + L \underset{k_{\text{off}}}{\overset{k_{\text{on}}}{\rightleftharpoons}} RL, \qquad K_d = \frac{k_{\text{off}}}{k_{\text{on}}} = \frac{[R][L]}{[RL]}.$$

Here $k_{\text{on}}$ is the second-order association rate constant (units $\text{M}^{-1}\text{s}^{-1}$ or $\text{nM}^{-1}\text{h}^{-1}$), $k_{\text{off}}$ is the first-order dissociation rate constant (units $\text{s}^{-1}$ or $\text{h}^{-1}$), and the equilibrium dissociation constant $K_d$ carries molar concentration units. The reciprocal dissociation rate $\tau_R = 1/k_{\text{off}}$ defines the mean receptor-ligand **residence time**, whereas thermodynamic binding free energy links directly to $K_d$ via $\Delta G^\circ = RT \ln(K_d / C^\circ)$ at standard reference concentration $C^\circ = 1\text{ M}$.

Conserving total receptor binding sites $[R]_T = [R] + [RL]$ yields the hyperbolic Clark–Langmuir occupancy isotherm:

$$\theta = \frac{[RL]}{[R]_T} = \frac{[L]}{K_d + [L]}, \qquad B = \frac{B_{\max}\,[L]}{K_d + [L]},$$

where $B_{\max}$ denotes total specific receptor binding capacity in concentration or site-density units. When free ligand equals the dissociation constant ($[L] = K_d$), fractional occupancy is exactly $\theta = 0.50$. Spanning $10\%$ to $90\%$ occupancy requires increasing $[L]$ from $K_d/9$ to $9 K_d$—an $81$-fold concentration window (almost two orders of magnitude)—which explains why binding isotherms are universally plotted against $\log_{10}[L]$ to produce symmetric sigmoidal curves centered at $\log_{10} K_d$.

## 2. First-Principles Derivation: Mass-Action Kinetics, Relaxation Rate, and Regression Error Propagation

### 2.1 Mass Action to the Langmuir–Hill Occupancy Isotherm

Write the instantaneous rate of complex formation from bimolecular collision and unimolecular dissociation:

$$\frac{d[RL]}{dt} = k_{\text{on}}[R][L] - k_{\text{off}}[RL].$$

At chemical equilibrium, $d[RL]/dt = 0$, giving $k_{\text{on}}[R][L] = k_{\text{off}}[RL]$ and therefore $[R] = \frac{k_{\text{off}}}{k_{\text{on}}}\frac{[RL]}{[L]} = K_d \frac{[RL]}{[L]}$. Substituting this expression into total site conservation $[R]_T = [R] + [RL]$ yields:

$$[R]_T = [RL]\!\left(1 + \frac{K_d}{[L]}\right) = [RL]\,\frac{[L] + K_d}{[L]} \implies \theta = \frac{[RL]}{[R]_T} = \frac{[L]}{K_d + [L]}.$$

When an oligomeric receptor binds $n$ ligand molecules in a single concerted step ($R + n L \rightleftharpoons RL_n$ with overall dissociation constant $K_d^n = [R][L]^n / [RL_n]$), site conservation $[R]_T = [R] + [RL_n]$ generalizes the isotherm immediately to the cooperative Langmuir–Hill form:

$$\theta = \frac{[L]^n}{K_d^n + [L]^n}, \qquad \frac{\theta}{1 - \theta} = \left(\frac{[L]}{K_d}\right)^n.$$

Taking logarithms recovers the linear Hill diagnostic $\ln\!\left(\frac{\theta}{1 - \theta}\right) = n \ln[L] - n \ln K_d$, whose slope equals $n = 1$ for independent identical sites and departs from unity whenever cooperativity or binding-site heterogeneity is present.

### 2.2 Pseudo-First-Order Association and Dissociation Relaxation Rate

Before equilibrium is reached, binding dynamics obey a linear first-order ordinary differential equation whenever free ligand is held in large excess over receptor ($[L] \approx [L]_0 \gg [R]_T$). Substituting $[R] = [R]_T - [RL]$ into the kinetic rate law separates $[RL]$ cleanly:

$$\frac{d[RL]}{dt} = k_{\text{on}}[L]_0\left([R]_T - [RL]\right) - k_{\text{off}}[RL] = k_{\text{on}}[L]_0[R]_T - \left(k_{\text{on}}[L]_0 + k_{\text{off}}\right)[RL].$$

Define the **observed pseudo-first-order relaxation rate constant**:

$$k_{\text{obs}} = k_{\text{on}}[L]_0 + k_{\text{off}}.$$

Multiplying through by the integrating factor $e^{k_{\text{obs}} t}$ and integrating from initial condition $[RL] = 0$ at $t = 0$ produces:

$$\frac{d}{dt}\!\left([RL]\,e^{k_{\text{obs}} t}\right) = k_{\text{on}}[L]_0[R]_T\,e^{k_{\text{obs}} t} \implies [RL] = \frac{k_{\text{on}}[L]_0[R]_T}{k_{\text{on}}[L]_0 + k_{\text{off}}}\left(1 - e^{-k_{\text{obs}} t}\right).$$

Dividing numerator and denominator of the prefactor by $k_{\text{on}}$ confirms that the steady-state asymptote matches the equilibrium Langmuir value $[RL]_{\text{eq}} = [R]_T [L]_0 / (K_d + [L]_0)$:

$$[RL] = [RL]_{\text{eq}}\left(1 - e^{-k_{\text{obs}} t}\right), \qquad t_{1/2,\text{obs}} = \frac{\ln(2)}{k_{\text{obs}}} = \frac{\ln(2)}{k_{\text{on}}[L]_0 + k_{\text{off}}}.$$

Two non-intuitive kinetic consequences follow immediately from $k_{\text{obs}} = k_{\text{on}}[L]_0 + k_{\text{off}}$:
1. **Concentration-dependent equilibration speed:** Because $k_{\text{obs}}$ grows linearly with $[L]_0$, high-concentration wells equilibrate rapidly whereas dilute wells ($[L]_0 \ll K_d$) relax slowly at the floor rate $k_{\text{obs}} \to k_{\text{off}}$. Equilibrating a low-concentration well to $97\%$ completion requires roughly $5\,\ln(2)/k_{\text{off}} \approx 3.5\,\tau_R$.
2. **Direct kinetic separation of $k_{\text{on}}$ and $k_{\text{off}}$:** Measuring $k_{\text{obs}}$ across multiple ligand concentrations $[L]_0$ yields a straight line with slope $k_{\text{on}}$ and vertical intercept $k_{\text{off}}$. Upon infinite dilution or addition of saturating unlabeled competitor ($[L]_0 \to 0$ for labeled probe), the reverse decay follows pure mono-exponential dissociation $[RL] = [RL]_0 e^{-k_{\text{off}} t}$, providing an orthogonal check of $k_{\text{off}}$.

### 2.3 Exact Quadratic Mass Balance Under Ligand Depletion

When receptor concentration $[R]_T$ is no longer negligible relative to $K_d$, binding appreciably depletes the free ligand pool so that $[L] = [L]_T - [RL]$. Inserting both conservation equations into $K_d [RL] = ([R]_T - [RL])([L]_T - [RL])$ expands into a quadratic equation in $[RL]$:

$$[RL]^2 - \left([L]_T + [R]_T + K_d\right)[RL] + [L]_T [R]_T = 0.$$

Let $S = [L]_T + [R]_T + K_d$. Because $([L]_T + [R]_T + K_d)^2 - 4[L]_T[R]_T = ([L]_T - [R]_T)^2 + 2K_d([L]_T + [R]_T) + K_d^2 > 0$, both roots are strictly real and positive, and the larger root exceeds $\max([L]_T, [R]_T)$. Selecting the unique physically admissible root ($0 \le [RL] \le \min([L]_T, [R]_T)$) yields the Morrison–tight-binding solution:

$$[RL] = \frac{S - \sqrt{S^2 - 4[L]_T[R]_T}}{2}.$$

Evaluating half-maximal binding ($[RL] = [R]_T / 2$) directly from the conservation law gives $K_d ([R]_T/2) = ([R]_T/2)([L]_{T,50} - [R]_T/2)$, which simplifies exactly to:

$$[L]_{T,50} = K_d + \frac{[R]_T}{2}.$$

Hence, substituting total ligand $[L]_T$ for free ligand $[L]$ shifts the apparent midpoint upward by exactly $[R]_T/2$. Whenever $[R]_T \ge 0.2\,K_d$, naive fitting overestimates $K_d$ by at least $10\%$; in the extreme stoichiometric titration limit ($[R]_T \gg K_d$), binding rises linearly with $[L]_T$ until saturation at $[L]_T = [R]_T$, erasing sensitivity to $K_d$ altogether.

### 2.4 Scatchard/Rosenthal Linearization vs. Nonlinear Regression Error Propagation

Historically, investigators linearized the Langmuir hyperbola into Scatchard (Rosenthal) coordinates by rearranging $B(K_d + [L]) = B_{\max}[L]$ into:

$$\frac{B}{[L]} = \frac{B_{\max}}{K_d} - \frac{B}{K_d},$$

with slope $-1/K_d$ and horizontal intercept $B_{\max}$. Although algebraically exact for noiseless data, ordinary least-squares (OLS) regression in Scatchard coordinates fails statistically for two fundamental reasons. Suppose observed specific binding carries additive, homoscedastic measurement noise $B_{\text{meas}} = B + \varepsilon$ with $\mathbb{E}[\varepsilon] = 0$ and $\text{Var}(\varepsilon) = \sigma_\varepsilon^2$, while $[L]$ is fixed. Then the transformed axes $x = B_{\text{meas}}$ and $y = B_{\text{meas}}/[L]$ have:

$$\text{Cov}(x, y) = \frac{\sigma_\varepsilon^2}{[L]} > 0, \qquad \text{Var}(y) = \frac{\sigma_\varepsilon^2}{[L]^2}.$$

First, measurement error enters *both* predictor $x$ and response $y$ with positive covariance, violating the Gauss–Markov requirement of an error-free regressor and introducing slope bias. Second, $\text{Var}(y)$ inflates quadratically as $[L] \to 0$, giving the noisiest low-concentration measurements disproportionate leverage over the fitted line. Direct nonlinear least-squares regression avoids both distortions by minimizing residuals in the raw measurement space while jointly estimating linear nonspecific partitioning $B_{\text{NS}} = k_{\text{NS}}[L]$:

$$B_{\text{total}} = \frac{B_{\max}\,[L]}{K_d + [L]} + k_{\text{NS}}\,[L], \qquad \min_{B_{\max}, K_d, k_{\text{NS}}} \sum_{i=1}^{N} \left(B_{\text{meas},i} - \frac{B_{\max}[L]_i}{K_d + [L]_i} - k_{\text{NS}}[L]_i\right)^2.$$

## 3. Quantitative Scaling & Regime Comparison

| Regime / Diagnostic | Governing Condition | Dominant Quantitative Behavior | Practical Assay / Estimation Signature |
| --- | --- | --- | --- |
| Linear low-occupancy regime | $[L] \ll K_d$ | $\theta \approx [L]/K_d$, $k_{\text{obs}} \approx k_{\text{off}}$ | Signal scales linearly with $[L]$; slowest equilibration time ($\sim 3.5/k_{\text{off}}$) |
| Midpoint dynamic window | $K_d/9 \le [L] \le 9 K_d$ | $\theta \in [0.10, 0.90]$ ($81$-fold span) | Maximum Fisher information for $K_d$; $k_{\text{obs}} = 2 k_{\text{off}}$ at $[L] = K_d$ |
| Saturation plateau | $[L] \gg K_d$ | $\theta \to 1$, $B_{\text{spec}} \to B_{\max}$ | Anchors $B_{\max}$, but $B_{\text{NS}} = k_{\text{NS}}[L]$ can swamp specific signal |
| Tight-binding depletion | $[R]_T \gtrsim 0.2 K_d$ | $[L]_{T,50} = K_d + [R]_T / 2$ | Naive Langmuir overestimates $K_d$; requires Morrison quadratic fit |
| Stoichiometric titration | $[R]_T \gg K_d$ | $[RL] \approx \min([L]_T, [R]_T)$ | Sharp kink at $[L]_T = [R]_T$ identifies $[R]_T$ but leaves $K_d$ unidentifiable |
| Scatchard OLS transform | $y = B/[L]$ vs. $x = B$ | $\text{Var}(y) = \sigma_\varepsilon^2/[L]^2$, $\text{Cov}(x,y) > 0$ | Correlated axis noise and low-$[L]$ leverage bias $K_d$ and $B_{\max}$ |

## 4. Worked Example: Specific Binding, Kinetic Equilibration, and Depletion Correction

Consider a synthetic in-vitro receptor suspension with $K_d = 4.0\text{ nM}$ and $B_{\max} = 100.0\text{ nM}$, having $k_{\text{on}} = 0.050\text{ nM}^{-1}\text{h}^{-1}$ and $k_{\text{off}} = 0.20\text{ h}^{-1}$ (verifying $k_{\text{off}}/k_{\text{on}} = 0.20 / 0.050 = 4.0\text{ nM}$).

1. **Equilibrium occupancy and nonspecific subtraction:** At buffered free ligand $[L] = 12.0\text{ nM}$, fractional occupancy is $\theta = 12.0 / (4.0 + 12.0) = 0.75$, giving specific binding $B = 75.0\text{ nM}$. If total measured binding is $81.0\text{ nM}$ with nonspecific partitioning slope $k_{\text{NS}} = 0.50$, nonspecific binding accounts for $0.50 \times 12.0 = 6.0\text{ nM}$ ($B_{\text{spec}} = 81.0 - 6.0 = 75.0\text{ nM}$).
2. **Kinetic relaxation timescale:** At $[L]_0 = 12.0\text{ nM}$, the observed relaxation rate is $k_{\text{obs}} = 0.050(12.0) + 0.20 = 0.80\text{ h}^{-1}$, corresponding to $t_{1/2,\text{obs}} = \ln(2)/0.80 = 0.866\text{ h}$. In contrast, at $[L]_0 = 0.40\text{ nM}$ ($0.1 K_d$), $k_{\text{obs}}$ drops to $0.050(0.40) + 0.20 = 0.22\text{ h}^{-1}$ ($t_{1/2,\text{obs}} = 3.15\text{ h}$), requiring nearly $4\times$ longer incubation to reach equilibrium.
3. **Ligand depletion correction:** Now evaluate total ligand $[L]_T = 6.0\text{ nM}$ in a dense preparation with $[R]_T = 6.0\text{ nM}$ and $K_d = 2.0\text{ nM}$. The sum term is $S = 6.0 + 6.0 + 2.0 = 14.0\text{ nM}$, and the discriminant is $14.0^2 - 4(6.0)(6.0) = 196 - 144 = 52.0\text{ nM}^2$. Thus:

$$[RL] = \frac{14.0 - \sqrt{52.0}}{2} = \frac{14.0 - 7.2111}{2} = 3.3944\text{ nM}.$$

Naive substitution $[L]_T/(K_d+[L]_T)$ would predict $6.0(6.0/8.0) = 4.50\text{ nM}$, overpredicting complex formation by $32.6\%$, while exact half-maximal total ligand shifts from $2.0\text{ nM}$ to $K_d + [R]_T/2 = 5.0\text{ nM}$.

## 5. Model Breakdown, Experimental Confounders, and Scope Boundaries

### Model Breakdown & Experimental Confounders
- **Insufficient equilibration at low $[L]$:** Terminating an assay after a fixed incubation window calibrated to high $[L]$ under-equilibrates low-$[L]$ wells (where $k_{\text{obs}} \approx k_{\text{off}}$), producing artificially steep Hill slopes ($n > 1$) and right-shifted apparent $K_d$.
- **Receptor heterogeneity and negative cooperativity:** Mixing two distinct non-interacting binding sites ($K_{d,1} \neq K_{d,2}$) generates concave-up Scatchard curves and flattened isotherms ($n_H < 1$) that cannot be separated from negative homotropic cooperativity using equilibrium binding curves alone.
- **Unaccounted ligand adsorption and depletion:** Nonspecific sticking of hydrophobic ligands to assay vessels lowers true free $[L]$ even when $[R]_T \ll K_d$, distorting both $K_d$ and apparent $k_{\text{on}}$.
- **Two-step induced fit or conformational selection:** If initial encounter complex $RL^*$ isomerizes slowly to tight complex $RL$, observed relaxation traces become bi-exponential and $k_{\text{obs}}$ saturates hyperbolically rather than rising linearly with $[L]_0$.

All concentrations, kinetic constants, and receptor suspensions analyzed here are synthetic mathematical benchmarks for biophysical binding theory; no clinical diagnostic cutoffs, wet-lab assay protocols, or therapeutic administrations are implied.
