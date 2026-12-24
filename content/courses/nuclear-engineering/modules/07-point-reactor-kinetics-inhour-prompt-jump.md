# Point Reactor Kinetics: Delayed Neutrons, the Inhour Equation, Prompt-Jump Approximation, and Reactivity Units

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Prompt vs. Delayed Neutrons and Reactivity Scales

If all fission neutrons were emitted instantaneously (promptly) within $10^{-14}\text{ s}$ of fission, the prompt neutron generation time $\Lambda \sim 10^{-5}\text{–}10^{-4}\text{ s}$ in a thermal core would cause a small excess multiplication $\Delta k = +0.001$ to drive an $e$-folding period of $\tau = \Lambda / \Delta k \approx 0.01\text{–}0.1\text{ s}$, leaving mechanical power regulation impossible. Fortunately, a small fraction $\beta$ (roughly $\beta \approx 0.0065$ for thermal ${}^{235}\text{U}$ fission, weighted by neutron importance into the effective delayed neutron fraction $\beta_{\text{eff}}$) emerges seconds to minutes later following beta decay of fission-product **precursors** (conventionally grouped into $M = 6$ families with half-lives spanning $0.2\text{ s}$ to $55.7\text{ s}$).

Define dimensionless **reactivity** $\rho$ from $k_{\text{eff}}$:

$$\rho = \frac{k_{\text{eff}} - 1}{k_{\text{eff}}}.$$

Reactivity is commonly expressed in two practical engineering scales:
- **pcm (per cent mille):** $1\text{ pcm} = 10^{-5}\ \Delta k/k$, so $\rho = 0.00325 = 325\text{ pcm}$.
- **Dollars and cents:** $\rho_{\text{dol}} = \rho / \beta_{\text{eff}}$. A reactivity insertion of $\rho = \beta_{\text{eff}}$ ($\rho_{\text{dol}} = 1.00$ dollar, or $100$ cents) is **prompt critical**: the core sustains a chain reaction on prompt neutrons alone without waiting for delayed precursors.

## 2. First-Principles Derivations

### 2.1 Adjoint-Weighted Reduction to Point Reactor Kinetics Equations (PRKE)

Start from the time-dependent neutron transport (or multi-group diffusion) balance for angular flux $\psi(\mathbf{r}, E, \boldsymbol{\Omega}, t)$ and $M$ precursor densities $c_i(\mathbf{r}, t)$:

$$\frac{1}{v}\frac{\partial \psi}{\partial t} = \left[(1 - \beta)\mathcal{F}_p - \mathcal{L}\right]\psi + \sum_{i=1}^{M} \frac{\chi_{d,i}(E)}{4\pi}\,\lambda_i c_i(\mathbf{r}, t), \qquad \frac{\partial c_i}{\partial t} = \beta_i \mathcal{F}\psi - \lambda_i c_i,$$

where $\mathcal{L}$ is the streaming, collision, and scattering loss operator, $\mathcal{F}$ is the total fission production operator, and $\chi_{d,i}(E)$ is the delayed emission spectrum ($\bar{E}_d \approx 0.4\text{ MeV}$, softer than the prompt fission spectrum $\bar{E}_p \approx 2.0\text{ MeV}$). Factor the flux into a time-dependent scalar amplitude $n(t)$ and a slowly varying shape function $\Psi(\mathbf{r}, E, \boldsymbol{\Omega}, t)$ normalized against the reference critical **adjoint flux** (neutron importance) $\psi_0^\dagger$, which satisfies $\left(\mathcal{L}_0^\dagger - \mathcal{F}_0^\dagger\right)\psi_0^\dagger = 0$:

$$\psi(\mathbf{r}, E, \boldsymbol{\Omega}, t) = n(t)\,\Psi(\mathbf{r}, E, \boldsymbol{\Omega}, t), \qquad \left\langle \psi_0^\dagger, \frac{1}{v}\Psi \right\rangle = \text{const}.$$

Multiplying the transport balance by $\psi_0^\dagger$, integrating over all phase space (inner product $\langle \cdot, \cdot \rangle$), and holding $\Psi \approx \psi_0$ fixed yields the exact **Point Reactor Kinetics Equations (PRKE)**:

$$\frac{dn(t)}{dt} = \frac{\rho(t) - \beta_{\text{eff}}}{\Lambda}\,n(t) + \sum_{i=1}^{M} \lambda_i C_i(t),$$
$$\frac{dC_i(t)}{dt} = \frac{\beta_i}{\Lambda}\,n(t) - \lambda_i C_i(t), \qquad i = 1, \dots, M.$$

Here the integral kinetic parameters are defined rigorously through adjoint weighting:

$$\Lambda = \frac{\left\langle \psi_0^\dagger, v^{-1}\Psi \right\rangle}{\left\langle \psi_0^\dagger, \mathcal{F}\Psi \right\rangle}, \qquad \beta_i = \frac{\left\langle \psi_0^\dagger, \mathcal{F}_{d,i}\Psi \right\rangle}{\left\langle \psi_0^\dagger, \mathcal{F}\Psi \right\rangle}, \qquad \beta_{\text{eff}} = \sum_{i=1}^{M} \beta_i, \qquad \rho(t) = \frac{\left\langle \psi_0^\dagger, (\mathcal{F} - \mathcal{L})\Psi \right\rangle}{\left\langle \psi_0^\dagger, \mathcal{F}\Psi \right\rangle}.$$

Because delayed neutrons are born at lower kinetic energy than prompt neutrons, they experience less fast leakage in compact thermal cores, making their adjoint importance higher and yielding $\beta_{\text{eff}} > \beta$ (often by $5\text{–}15\%$).

### 2.2 Laplace-Transform Inhour Equation (1-Group and 6-Group Precursors)

Consider a step reactivity insertion $\rho(t) = \rho_0$ applied at $t = 0$ from steady critical equilibrium ($n(0) = n_0$, $C_i(0) = \frac{\beta_i}{\lambda_i \Lambda} n_0$). Taking the unilateral Laplace transform ($\tilde{n}(s) = \int_0^\infty n(t) e^{-st}\,dt$, $\tilde{C}_i(s) = \int_0^\infty C_i(t) e^{-st}\,dt$) converts the $M + 1$ coupled ODEs into linear algebra:

$$(s + \lambda_i)\tilde{C}_i(s) - \frac{\beta_i}{\lambda_i \Lambda} n_0 = \frac{\beta_i}{\Lambda}\tilde{n}(s) \quad \Longrightarrow \quad \tilde{C}_i(s) = \frac{\beta_i}{\Lambda(s + \lambda_i)}\left(\tilde{n}(s) + \frac{n_0}{\lambda_i}\right).$$

Substituting $\tilde{C}_i(s)$ into the transformed neutron equation $s\tilde{n}(s) - n_0 = \frac{\rho_0 - \beta_{\text{eff}}}{\Lambda}\tilde{n}(s) + \sum_{i=1}^M \lambda_i \tilde{C}_i(s)$ and simplifying $\frac{\lambda_i}{s + \lambda_i} - 1 = \frac{-s}{s + \lambda_i}$ isolates $\tilde{n}(s)$ explicitly:

$$\tilde{n}(s) = n_0\,\frac{\Lambda + \sum_{i=1}^{M} \dfrac{\beta_i}{s + \lambda_i}}{s\Lambda + \sum_{i=1}^{M} \dfrac{s\beta_i}{s + \lambda_i} - \rho_0}.$$

The time response $n(t) = \sum_{j=0}^{M} A_j e^{\omega_j t}$ is governed by the poles $s = \omega_j$ where the denominator vanishes, proving the multi-group **inhour equation** (for $M = 6$ or general $M$):

$$\rho_0 = \omega\Lambda + \sum_{i=1}^{M} \frac{\omega\beta_i}{\omega + \lambda_i}.$$

Plotting the right-hand side $f(\omega)$ reveals vertical asymptotes at $\omega = -\lambda_i$ with strictly positive derivative $f'(\omega) = \Lambda + \sum_i \frac{\beta_i \lambda_i}{(\omega + \lambda_i)^2} > 0$ on every continuous branch. Therefore, the degree-$(M + 1)$ polynomial has $M + 1$ strictly real, simple, interlaced roots:

$$\omega_M < -\lambda_M < \cdots < \omega_1 < -\lambda_1 < \omega_0.$$

- When $\rho_0 > 0$, the algebraic leading root $\omega_0 > 0$ dominates asymptotically, defining the **stable reactor period** $T = 1/\omega_0$.
- When $\rho_0 < 0$, all $M + 1$ roots are negative and $\omega_0 \in (-\lambda_1, 0)$ is bounded by the slowest precursor decay constant $\lambda_1 \approx 0.0124\text{ s}^{-1}$ ($T \approx -80\text{ s}$), proving that subcritical power cannot drop faster than the longest-lived precursor tail!
- In the small-reactivity limit ($|\omega_0| \ll \lambda_i$), expanding $\frac{\omega}{\omega + \lambda_i} \approx \frac{\omega}{\lambda_i}$ yields:
  $$\rho_0 \approx \omega_0\left(\Lambda + \sum_{i=1}^{M} \frac{\beta_i}{\lambda_i}\right) = \omega_0\left(\Lambda + \frac{\beta_{\text{eff}}}{\bar{\lambda}}\right), \qquad \bar{\lambda} \equiv \frac{\beta_{\text{eff}}}{\sum_{i=1}^{M} (\beta_i / \lambda_i)},$$
  where the flux-weighted one-group decay constant $\bar{\lambda}$ is dominated by the longest-lived (smallest $\lambda_i$) precursor groups.

### 2.3 One-Group Quadratic Solution, Prompt-Jump Approximation, and Prompt-Critical Breakdown

Collapsing precursors to one effective group ($\beta_{\text{eff}}, \bar{\lambda}$) turns the inhour equation into a quadratic:

$$\Lambda \omega^2 + \left(\beta_{\text{eff}} - \rho_0 + \bar{\lambda}\Lambda\right)\omega - \bar{\lambda}\rho_0 = 0.$$

Evaluating the exact Laplace residues for a sub-prompt-critical step ($\rho_0 < \beta_{\text{eff}}$) with $\bar{\lambda}\Lambda \ll |\beta_{\text{eff}} - \rho_0|$ separates the two roots by orders of magnitude:

$$\omega_0 \approx \frac{\bar{\lambda}\rho_0}{\beta_{\text{eff}} - \rho_0} \quad \text{(slow delayed mode)}, \qquad \omega_1 \approx -\frac{\beta_{\text{eff}} - \rho_0}{\Lambda} \quad \text{(fast prompt transient)},$$

yielding the two-exponential closed-form response:

$$n(t) \approx n_0\left[\frac{\beta_{\text{eff}}}{\beta_{\text{eff}} - \rho_0}\,\exp\!\left(\frac{\bar{\lambda}\rho_0}{\beta_{\text{eff}} - \rho_0}\,t\right) - \frac{\rho_0}{\beta_{\text{eff}} - \rho_0}\,\exp\!\left(-\frac{\beta_{\text{eff}} - \rho_0}{\Lambda}\,t\right)\right].$$

Over a tiny prompt relaxation interval $t \sim 5\Lambda / (\beta_{\text{eff}} - \rho_0)$ (milliseconds in a thermal core), the second exponential decays to zero while the first remains near unity, producing the **prompt-jump approximation**:

$$n(0^+) = n_0\,\frac{\beta_{\text{eff}}}{\beta_{\text{eff}} - \rho_0} = n_0\,\frac{1}{1 - \rho_{\text{dol}}}.$$

Equivalently, setting $\Lambda dn/dt \approx 0$ directly in the PRKE while holding $C(0^+) \approx C(0)$ recovers the exact same algebraic jump. However, as $\rho_0 \to \beta_{\text{eff}}^-$, the denominator $(\beta_{\text{eff}} - \rho_0)$ vanishes: the prompt-jump formula diverges unphysically! Returning to the exact quadratic at **prompt critical** ($\rho_0 = \beta_{\text{eff}}$) gives $\Lambda \omega^2 + \bar{\lambda}\Lambda\omega - \bar{\lambda}\beta_{\text{eff}} = 0$, whose exact positive root is finite:

$$\omega_0(\rho_0 = \beta_{\text{eff}}) \approx \sqrt{\frac{\bar{\lambda}\beta_{\text{eff}}}{\Lambda}},$$

and for **prompt supercritical** insertions ($\rho_0 > \beta_{\text{eff}}$), the prompt generation time $\Lambda$ controls the excursion directly: $\omega_0 \approx (\rho_0 - \beta_{\text{eff}}) / \Lambda$, dropping the period from tens of seconds down to milliseconds.

## 3. Quantitative Scaling & Regime Comparison

| Kinetics Regime | Reactivity Scale ($\rho_{\text{dol}} = \rho/\beta_{\text{eff}}$) | Governing Asymptotic Inverse Period $\omega_0$ | Prompt Jump $n(0^+)/n_0$ | Physical Character & Validity |
| --- | --- | --- | --- | --- |
| Deep subcritical step | $\rho_{\text{dol}} \ll -1$ | $\omega_0 \to -\lambda_1$ ($T \approx -80\text{ s}$) | $(1 + |\rho_{\text{dol}}|)^{-1} \ll 1$ | Immediate prompt drop; decay rate floor set by slowest precursor |
| Small positive step | $0 < \rho_{\text{dol}} \ll 1$ | $\omega_0 \approx \dfrac{\bar{\lambda}\rho_0}{\beta_{\text{eff}} - \rho_0}$ | $1 + \rho_{\text{dol}} + \mathcal{O}(\rho_{\text{dol}}^2)$ | Delayed-neutron dominated; prompt-jump accuracy $< 1\%$ |
| High sub-prompt step | $0.5 \lesssim \rho_{\text{dol}} < 0.95$ | Exact quadratic/6-group inhour required | Large ($2\text{–}20\times$); $\Lambda$ finite | Rapid rise; 1-group overpredicts period vs. 6-group early transients |
| Prompt critical | $\rho_{\text{dol}} = 1.00$ ($\rho = \beta_{\text{eff}}$) | $\omega_0 \approx \sqrt{\bar{\lambda}\beta_{\text{eff}}/\Lambda}$ | Singular (prompt-jump invalid) | Rapid divergence; prompt-jump approximation breaks down completely |
| Prompt supercritical | $\rho_{\text{dol}} > 1.00$ | $\omega_0 \approx (\rho_0 - \beta_{\text{eff}})/\Lambda$ | None (immediate prompt growth) | Millisecond excursions; arrested physically only by prompt feedback |

## 4. Worked Example: Reactivity Units, Inhour Period, and Prompt Jump

Consider a synthetic thermal core with effective delayed fraction $\beta_{\text{eff}} = 0.00650$ ($650\text{ pcm}$), one-group effective precursor decay constant $\bar{\lambda} = 0.0800\text{ s}^{-1}$, and prompt generation time $\Lambda = 5.00 \times 10^{-5}\text{ s}$ operating at steady power $P_0 = 100.0\text{ MW}$ when a step reactivity takes $k_{\text{eff}}$ from $1.00000$ to $1.00130$:

1. **Reactivity in pcm and dollars:**
   $$\rho_0 = \frac{1.00130 - 1}{1.00130} = 1.2983 \times 10^{-3} = 129.8\text{ pcm}, \qquad \rho_{\text{dol}} = \frac{1.2983 \times 10^{-3}}{0.00650} = 0.1997 \approx 0.200\text{ dollars}.$$
2. **Prompt-jump power immediately after insertion:**
   $$P(0^+) = 100.0 \times \frac{0.00650}{0.00650 - 0.0012983} = 100.0 \times 1.2496 = 125.0\text{ MW}.$$
3. **Exact one-group inhour asymptotic $\omega_0$ and period $T$:**
   Solving $\Lambda \omega^2 + (\beta_{\text{eff}} - \rho_0 + \bar{\lambda}\Lambda)\omega - \bar{\lambda}\rho_0 = 0$:
   $$5.00 \times 10^{-5}\omega^2 + (0.0052057)\omega - 1.0386 \times 10^{-4} = 0.$$
   Taking the positive quadratic root gives $\omega_0 = 0.01991\text{ s}^{-1}$, so the asymptotic period is $T = 1 / 0.01991 = 50.22\text{ s}$. Comparing against the $\Lambda \to 0$ prompt-jump period $\frac{\beta_{\text{eff}} - \rho_0}{\bar{\lambda}\rho_0} = \frac{0.0052017}{1.0386 \times 10^{-4}} = 50.08\text{ s}$ confirms $< 0.3\%$ discrepancy because $\rho_0 \ll \beta_{\text{eff}}$.

## 5. Model Breakdown & Engineering Confounders

- **Spatial flux tilt and loosely coupled cores:** Point kinetics freezes the spatial shape $\Psi(\mathbf{r}, E, \boldsymbol{\Omega}) = \psi_0$, which breaks down in physically large cores ($R \gg M$) during localized absorber perturbations or axial/azimuthal xenon tilts, requiring space-time multi-group kinetics (improved quasistatic or nodal kinetics).
- **Fuel-isotope dependence of $\beta_{\text{eff}}$:** Delayed neutron yield drops sharply from $\beta \approx 0.0065$ in ${}^{235}\text{U}$ to $\beta \approx 0.0021$ in ${}^{239}\text{Pu}$ and $\approx 0.0027$ in ${}^{233}\text{U}$. As plutonium accumulates over burnup, a fixed pcm reactivity step represents a significantly larger fraction of a dollar!
- **One-group vs. six-group transient distortion:** While $\bar{\lambda} = \beta_{\text{eff}} / \sum_i (\beta_i/\lambda_i)$ matches the exact six-group inhour slope as $\rho_0 \to 0$, a single precursor group mispredicts intermediate transients ($0.1\text{–}30\text{ s}$) and negative-step tails where fast and slow precursor families separate.
- **External neutron sources and photoneutrons:** Near shutdown ($n \to 0$), spontaneous fission and $(\alpha, n)$ or $(\gamma, n)$ photoneutron sources add a $+S_{\text{ext}}$ term to the PRKE, maintaining a finite subcritical multiplication equilibrium $n_{\text{eq}} = \Lambda S_{\text{ext}} / |\rho_0|$.

All numerical parameters above are synthetic pedagogical models; operational startup procedures, absorber maneuver schedules, and licensing analyses remain strictly excluded from this course.
