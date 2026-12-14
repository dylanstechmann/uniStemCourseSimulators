# Point Reactor Kinetics: Delayed Neutrons, the Inhour Equation, Prompt-Jump Approximation, and Reactivity Units

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Prompt vs. Delayed Neutrons and Reactivity Scales

If all fission neutrons were emitted instantaneously (promptly) within $10^{-14}\text{ s}$ of fission, the mean neutron generation time $\Lambda \sim 10^{-5}\text{–}10^{-4}\text{ s}$ in a thermal core would cause a tiny excess reactivity $\Delta k = +0.001$ to drive an $e$-folding period of $\tau = \Lambda / \Delta k \approx 0.01\text{–}0.1\text{ s}$, leaving mechanical control infeasible. Fortunately, a small fraction $\beta$ (typically $\beta \approx 0.0065$ for thermal ${}^{235}\text{U}$ fission, weighted into effective delayed neutron fraction $\beta_{\text{eff}}$) emerges seconds to minutes later following beta decay of fission-product **precursors**.

Define dimensionless **reactivity** $\rho$ from $k_{\text{eff}}$:

$$\rho = \frac{k_{\text{eff}} - 1}{k_{\text{eff}}}.$$

Reactivity is commonly expressed in two practical units:
- **pcm (per cent mille):** $1\text{ pcm} = 10^{-5}\ \Delta k/k$, so $\rho = 0.00325 = 325\text{ pcm}$.
- **Dollars ($\$$) and cents:** $\rho_{\$} = \rho / \beta_{\text{eff}}$. A reactivity insertion of $\rho = \beta_{\text{eff}}$ ($\rho_{\$} = \$1.00$) is **prompt critical**: the core is critical on prompt neutrons alone without waiting for delayed precursors!

## 2. The Point Kinetics Equations and the Inhour Equation

Collapsing spatial flux shape into a time-dependent amplitude $n(t)$ (normalized proportional to core thermal power $P(t)$) coupled to $M$ delayed-neutron precursor groups (fractions $\beta_i$, decay constants $\lambda_i$, with $\sum_{i=1}^M \beta_i = \beta_{\text{eff}}$) gives the **point reactor kinetics equations**:

$$\frac{dn(t)}{dt} = \frac{\rho(t) - \beta_{\text{eff}}}{\Lambda}\,n(t) + \sum_{i=1}^M \lambda_i\,C_i(t),$$
$$\frac{dC_i(t)}{dt} = \frac{\beta_i}{\Lambda}\,n(t) - \lambda_i\,C_i(t), \qquad i = 1, \dots, M.$$

Here $\Lambda = \ell / k_{\text{eff}}$ is the prompt neutron generation time ($\ell$ is prompt neutron lifetime). For a constant step reactivity $\rho_0 \neq 0$, substituting exponential solutions $n(t) \propto e^{\omega t}$ and $C_i(t) \propto e^{\omega t}$ yields the algebraic **inhour equation** relating asymptotic inverse period $\omega = 1/T$ ($\text{s}^{-1}$) to $\rho_0$:

$$\rho_0 = \omega\Lambda + \sum_{i=1}^M \frac{\omega\,\beta_i}{\omega + \lambda_i}.$$

For $M$ precursor groups, the inhour equation is a polynomial of degree $M + 1$ with $M + 1$ real roots $\omega_0 > \omega_1 > \dots > \omega_M$:
- When $\rho_0 > 0$, exactly one root $\omega_0 > 0$ is positive and governs the **asymptotic stable reactor period** $T = 1/\omega_0$, while the $M$ negative roots decay rapidly as prompt/precursor transients.
- When $\rho_0 < 0$, all $M + 1$ roots are negative; the least negative root $\omega_0 \in (-\lambda_{\text{min}}, 0)$ bounds the slowest shutdown decay rate, meaning core power cannot drop faster than the longest-lived precursor half-life ($T \approx -80\text{ s}$ for classic delayed groups).

Using a one-effective-group precursor model ($\beta_{\text{eff}}, \bar{\lambda}$, where $\bar{\lambda}^{-1} = \frac{1}{\beta_{\text{eff}}}\sum_i \beta_i/\lambda_i$) simplifies the inhour relation to a quadratic:

$$\rho_0 = \omega\Lambda + \frac{\omega\,\beta_{\text{eff}}}{\omega + \bar{\lambda}}.$$

For small positive reactivity ($\rho_0 \ll \beta_{\text{eff}}$ and $\omega\Lambda \ll \rho_0$), solving directly gives the delayed-dominated asymptotic period $T = \frac{\beta_{\text{eff}} - \rho_0}{\bar{\lambda}\,\rho_0}$ (or $T \approx \frac{\beta_{\text{eff}}}{\bar{\lambda}\,\rho_0}$ when $\rho_0 \ll \beta_{\text{eff}}$). Conversely, well above prompt critical ($\rho_0 > \beta_{\text{eff}}$), $\omega \approx (\rho_0 - \beta_{\text{eff}}) / \Lambda$, driven by the tiny prompt generation time $\Lambda$.

## 3. The Prompt-Jump Approximation

When a sub-prompt-critical step reactivity ($\rho_0 < \beta_{\text{eff}}$) is inserted at $t = 0$ from steady equilibrium ($n(0) = n_0$, $C_i(0) = \frac{\beta_i}{\lambda_i\Lambda} n_0$), neutron density jumps almost instantaneously over a timescale $\sim \Lambda / (\beta_{\text{eff}} - \rho_0)$ while precursor concentrations $C_i(t)$ have not yet had time to change ($C_i(0^+) \approx C_i(0)$). Setting $dn/dt \approx 0$ immediately after the prompt transient ($t = 0^+$) yields the **prompt-jump approximation**:

$$n(0^+) = n_0\,\frac{\beta_{\text{eff}}}{\beta_{\text{eff}} - \rho_0} = n_0\,\frac{1}{1 - \rho_{\$}}.$$

After this rapid prompt jump, the one-group delayed solution evolves smoothly on precursor timescales as $n(t) \approx n(0^+) \exp\!\left(\frac{\bar{\lambda}\,\rho_0}{\beta_{\text{eff}} - \rho_0}\,t\right)$. For negative steps ($\rho_0 < 0$), $n(0^+)/n_0 = \beta_{\text{eff}} / (\beta_{\text{eff}} + |\rho_0|) < 1$, describing the immediate prompt drop before delayed tails decay.

## 4. Worked Example: Reactivity Units, Inhour Period, and Prompt Jump

Consider a synthetic thermal core with effective delayed fraction $\beta_{\text{eff}} = 0.00650$ ($650\text{ pcm}$), one-group effective precursor decay constant $\bar{\lambda} = 0.0800\text{ s}^{-1}$, and prompt generation time $\Lambda = 5.00 \times 10^{-5}\text{ s}$ operating at steady power $P_0 = 100.0\text{ MW}$ when a step reactivity takes $k_{\text{eff}}$ from $1.00000$ to $1.00130$:

1. **Reactivity in pcm and dollars:**
   $$\rho_0 = \frac{1.00130 - 1}{1.00130} = 1.2983 \times 10^{-3} = 129.8\text{ pcm}, \qquad \rho_{\$} = \frac{1.2983 \times 10^{-3}}{0.00650} = \$0.1997 \approx \$0.200.$$
2. **Prompt-jump power immediately after insertion:**
   $$P(0^+) = 100.0 \times \frac{0.00650}{0.00650 - 0.0012983} = 100.0 \times 1.2496 = 125.0\text{ MW}.$$
3. **Exact one-group inhour asymptotic $\omega_0$ and period $T$:**
   Solving $\Lambda \omega^2 + (\beta_{\text{eff}} - \rho_0 + \bar{\lambda}\Lambda)\omega - \bar{\lambda}\rho_0 = 0$:
   $$5.00 \times 10^{-5}\omega^2 + (0.0052057)\omega - 1.0386 \times 10^{-4} = 0.$$
   Taking the positive quadratic root gives $\omega_0 = 0.01991\text{ s}^{-1}$, so the asymptotic period is $T = 1 / 0.01991 = 50.22\text{ s}$. Comparing against the $\Lambda \to 0$ prompt-jump period $\frac{\beta_{\text{eff}} - \rho_0}{\bar{\lambda}\rho_0} = \frac{0.0052017}{1.0386 \times 10^{-4}} = 50.08\text{ s}$ confirms $< 0.3\%$ discrepancy because $\rho_0 \ll \beta_{\text{eff}}$.

## 5. Model Assumptions and Scope Boundaries

Point kinetics assumes a fixed fundamental spatial flux shape (separating $n(t)\psi_0(\mathbf{r})$), which breaks down in large loosely coupled cores experiencing asymmetric local perturbations or xenon spatial oscillations. The prompt-jump formula becomes singular and invalid as $\rho_0 \to \beta_{\text{eff}}$. All numerical parameters are synthetic pedagogical models; operational reactor startup, control-rod maneuvers, scram margins, and licensing calculations are excluded from this course.
