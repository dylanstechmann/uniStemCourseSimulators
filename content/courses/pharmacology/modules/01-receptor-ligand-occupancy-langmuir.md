# Receptor-Ligand Occupancy, Law of Mass Action, and Ligand Depletion

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Reversible Bimolecular Binding and the Langmuir Isotherm

At the molecular level, pharmacological target engagement begins with reversible association between a free ligand $L$ and a macromolecular receptor $R$:

$$R + L \underset{k_{\text{off}}}{\overset{k_{\text{on}}}{\rightleftharpoons}} RL, \qquad K_d = \frac{k_{\text{off}}}{k_{\text{on}}} = \frac{[R][L]}{[RL]}.$$

Here $k_{\text{on}}$ carries units of $\text{M}^{-1}\text{s}^{-1}$, $k_{\text{off}}$ carries units of $\text{s}^{-1}$, and the equilibrium dissociation constant $K_d$ carries molar concentration units. Conserving total receptor sites $[R]_T = [R] + [RL]$ yields the hyperbolic Clark-Langmuir occupancy isotherm:

$$\theta = \frac{[RL]}{[R]_T} = \frac{[L]}{K_d + [L]}, \qquad B([L]) = \frac{B_{\max}\,[L]}{K_d + [L]},$$

where $B_{\max}$ represents total receptor binding capacity in concentration or site-density units. When $[L] = K_d$, fractional occupancy equals exactly $\theta = 0.50$. Across a standard 100-fold concentration window spanning $0.1 K_d$ to $10 K_d$, equilibrium occupancy climbs smoothly from $9.09\%$ to $90.91\%$, demonstrating why logarithmic concentration axes are ubiquitous in binding assays.

## 2. Linearization Limits and Nonspecific Binding Correction

Historically, investigators transformed hyperbolic binding curves into Scatchard coordinates by plotting $B/[L]$ against $B$:

$$\frac{B}{[L]} = \frac{B_{\max}}{K_d} - \frac{B}{K_d}.$$

Although algebraically exact for noiseless single-site data, Scatchard regression violates ordinary least-squares assumptions because $B$ appears in both axes with correlated experimental noise, distorting estimates of $K_d$ and $B_{\max}$. Modern quantitative analysis fits nonlinear isotherms directly while subtracting linear nonspecific partitioning $B_{\text{NS}} = k_{\text{NS}}[L]$ measured in the presence of saturating unlabeled competitor:

$$B_{\text{total}}([L]) = \frac{B_{\max}\,[L]}{K_d + [L]} + k_{\text{NS}}\,[L].$$

## 3. Exact Quadratic Mass Balance Under Ligand Depletion

The standard isotherm assumes free ligand equals total added ligand ($[L] \approx [L]_T$), which requires $[R]_T \ll K_d$. In high-affinity synthetic receptor suspensions where $[R]_T$ approaches or exceeds $K_d$, bound complex $[RL]$ depletes the free pool ($[L] = [L]_T - [RL]$). Substituting both conservation laws into $K_d [RL] = ([R]_T - [RL])([L]_T - [RL])$ produces a quadratic equation:

$$[RL]^2 - ([L]_T + [R]_T + K_d)[RL] + [L]_T [R]_T = 0.$$

Selecting the physically admissible root ($0 \le [RL] \le \min([L]_T, [R]_T)$) gives:

$$[RL] = \frac{([L]_T + [R]_T + K_d) - \sqrt{([L]_T + [R]_T + K_d)^2 - 4[L]_T[R]_T}}{2}.$$

Ignoring ligand depletion when $[R]_T \ge 0.2 K_d$ causes apparent $\text{EC}_{50}$ or $\text{IC}_{50}$ values to shift upward by roughly $[R]_T / 2$, falsely underestimating intrinsic ligand affinity.

## 4. Worked Example: Specific Binding and Depletion Correction

Consider an in-vitro receptor suspension with $K_d = 4.0\text{ nM}$ and $B_{\max} = 100.0\text{ nM}$. At free ligand $[L] = 12.0\text{ nM}$, fractional occupancy is $\theta = 12.0 / (4.0 + 12.0) = 0.75$, giving specific binding $B = 75.0\text{ nM}$. If total measured binding is $81.0\text{ nM}$ with $k_{\text{NS}} = 0.50$, nonspecific binding accounts for $0.50 \times 12.0 = 6.0\text{ nM}$.

Now evaluate total ligand $[L]_T = 6.0\text{ nM}$ in a dense preparation with $[R]_T = 6.0\text{ nM}$ and $K_d = 2.0\text{ nM}$. The sum term is $S = 6.0 + 6.0 + 2.0 = 14.0\text{ nM}$, and the discriminant is $14.0^2 - 4(6.0)(6.0) = 196 - 144 = 52.0\text{ nM}^2$. Thus:

$$[RL] = \frac{14.0 - \sqrt{52.0}}{2} = \frac{14.0 - 7.2111}{2} = 3.3944\text{ nM}.$$

Naive substitution $[L]_T/(K_d+[L]_T)$ would predict $6.0(6.0/8.0) = 4.50\text{ nM}$, overpredicting complex formation by $32.6\%$.

## 5. Model Assumptions and Scope Boundaries

Mass-action equations assume homogeneous, non-cooperative binding sites at thermal equilibrium without irreversible covalent capture or receptor internalization. All concentrations and receptor suspensions analyzed here are synthetic mathematical benchmarks for biophysical binding theory; no clinical diagnostic cutoffs or therapeutic administrations are implied.
