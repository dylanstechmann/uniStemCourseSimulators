# Quantitative Host-Pathogen ODE Dynamics: Clearance Thresholds and Within-Host $R_0$

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Coupled Target-Cell and Immune-Effector Differential Equations

Dynamic host-pathogen interactions couple resource limitation (depletion of susceptible target cells $T$) with active immune clearance by effectors $E$. The canonical Perelson–Nowak within-host ODE system tracks susceptible targets $T(t)$, productively infected cells $I(t)$, free pathogen load $V(t)$, and immune effector pressure $E(t)$:

$$\frac{dT}{dt} = -\beta T V, \qquad \frac{dI}{dt} = \beta T V - (\delta + k_E E) I, \qquad \frac{dV}{dt} = p I - c V,$$

where $\beta$ is infectivity rate, $\delta$ is basal infected-cell death rate, $k_E$ is per-effector clearance constant, $p$ is virion production rate per infected cell, and $c$ is free-pathogen clearance rate. Linearizing around the pathogen-free equilibrium $(T_0, 0, 0)$ at slowly varying effector level $E$ yields the **within-host effective reproduction number**:

$$R_{\text{eff}}(E) = \frac{\beta T_0 p}{c (\delta + k_E E)}, \qquad R_0 = R_{\text{eff}}(0) = \frac{\beta T_0 p}{c \delta}.$$

Each infected cell lives an average duration $1/(\delta + k_E E)$ and buds $p/(\delta + k_E E)$ virions, each surviving $1/c$ and infecting $\beta T_0$ target cells per unit time. Expansion requires $R_{\text{eff}} > 1$.

## 2. Critical Effector Threshold ($E_{\text{crit}}$) and Exponential Growth/Decay

Setting $R_{\text{eff}}(E_{\text{crit}}) = 1$ isolates the minimum immune effector density needed to arrest exponential pathogen expansion:

$$E_{\text{crit}} = \frac{1}{k_E} \left(\frac{\beta T_0 p}{c} - \delta\right).$$

If $\beta T_0 p/c \le \delta$, infection is intrinsically abortive ($R_0 \le 1$) even at $E = 0$. Whenever $R_0 > 1$, holding $E > E_{\text{crit}}$ drives $R_{\text{eff}} < 1$.

## 3. Quasi-Steady-State Pathogen Scaling and Antibody Neutralization

When free virions clear much faster than infected cells ($c \gg \delta + k_E E$), $dV/dt \approx 0$ yields $V(t) \approx (p/c) I(t)$, collapsing early infected-cell dynamics to:

$$\frac{dI}{dt} \approx \left[\frac{\beta T_0 p}{c} - (\delta + k_E E)\right] I = (\delta + k_E E)\left(R_{\text{eff}} - 1\right) I.$$

Neutralizing antibodies reduce infectivity $\beta \to \beta(1 - \theta_{\text{Ab}})$ or raise clearance $c \to c + k_{\text{neut}}[\text{Ab}]$, coupling multiplicatively with cellular killing $k_E E$ to reduce $E_{\text{crit}}$.

## 4. First-Principles Derivation: Next-Generation $R_0$, Chronic Equilibrium Eigenvalues, and CTL Exhaustion Threshold

### 4.1 Next-Generation Matrix Derivation of $R_0$ and Exact Early-Growth Eigenvalue

Around the infection-free steady state $(T_0, 0, 0)$ with effective infected-cell clearance $\delta_{\text{eff}} = \delta + k_E E$, the linearized infected subsystem $(I, V)^T$ splits into new-infection production matrix $\mathbf{F}$ and transition/clearance matrix $\mathbf{V}$:

$$\frac{d}{dt}\begin{pmatrix} I \\ V \end{pmatrix} = \mathbf{J}_{\text{inf}} \begin{pmatrix} I \\ V \end{pmatrix} = (\mathbf{F} - \mathbf{V}) \begin{pmatrix} I \\ V \end{pmatrix}, \qquad \mathbf{F} = \begin{pmatrix} 0 & \beta T_0 \\ 0 & 0 \end{pmatrix}, \qquad \mathbf{V} = \begin{pmatrix} \delta_{\text{eff}} & 0 \\ -p & c \end{pmatrix}.$$

Inverting $\mathbf{V}$ gives $\mathbf{V}^{-1} = \frac{1}{c \delta_{\text{eff}}} \begin{pmatrix} c & 0 \\ p & \delta_{\text{eff}} \end{pmatrix}$, yielding the Next-Generation Matrix:

$$\mathbf{F}\mathbf{V}^{-1} = \begin{pmatrix} \frac{\beta T_0 p}{c \delta_{\text{eff}}} & \frac{\beta T_0}{c} \\ 0 & 0 \end{pmatrix} \implies R_{\text{eff}} = \rho\!\left(\mathbf{F}\mathbf{V}^{-1}\right) = \frac{\beta T_0 p}{c (\delta + k_E E)}.$$

Crucially, while $R_{\text{eff}} = 1$ sets the *exact* stability boundary, the **exact exponential growth rate** $\lambda_+$ during early infection comes from the dominant eigenvalue of $\mathbf{J}_{\text{inf}} = \mathbf{F} - \mathbf{V}$ ($\det(\mathbf{J}_{\text{inf}} - \lambda \mathbf{I}) = (\lambda + \delta_{\text{eff}})(\lambda + c) - \beta T_0 p = 0$):

$$\lambda_+ = \frac{-(\delta_{\text{eff}} + c) + \sqrt{(\delta_{\text{eff}} - c)^2 + 4 \beta T_0 p}}{2}.$$

Notice that $\lambda_+ > 0 \iff \beta T_0 p > c \delta_{\text{eff}} \iff R_{\text{eff}} > 1$. Expanding $\lambda_+$ for $c \gg \delta_{\text{eff}}$ recovers the QSS growth rate $\lambda_{\text{QSS}} = \frac{\beta T_0 p}{c} - \delta_{\text{eff}} = \delta_{\text{eff}}(R_{\text{eff}} - 1)$. Whenever $c$ is finite, however, $\lambda_+ < \lambda_{\text{QSS}}$ strictly because virions spend nonzero transit time $1/c$ in the extracellular compartment before initiating the next infected generation.

### 4.2 Acute Target-Limited Clearance vs. Chronic Equilibrium Eigenvalues

Now incorporate homeostatic target-cell replenishment at source rate $s$ and natural turnover $d_T$ ($T_0 = s/d_T$, holding $E$ fixed so $\delta_{\text{eff}} = \delta + k_E E$):

$$\frac{dT}{dt} = s - d_T T - \beta T V, \qquad \frac{dI}{dt} = \beta T V - \delta_{\text{eff}} I, \qquad \frac{dV}{dt} = p I - c V.$$

Without replenishment ($s = d_T = 0$), target depletion drives $T(t)$ below $T_{\text{crit}} = T_0/R_{\text{eff}}$, causing $dI/dt < 0$ and monotonic **acute clearance** after a single viral peak (where viral load reaches maximum when $T(t_{\text{peak}}) = T_0/R_{\text{eff}}$). With continuous target replenishment ($s > 0$) and $R_{\text{eff}} > 1$, setting all derivatives to zero yields a positive **chronic endemic equilibrium** $(T^*, I^*, V^*)$ via a transcritical bifurcation at $R_{\text{eff}} = 1$:

$$T^* = \frac{c \delta_{\text{eff}}}{\beta p} = \frac{T_0}{R_{\text{eff}}}, \qquad I^* = \frac{d_T T_0}{\delta_{\text{eff}}}\left(1 - \frac{1}{R_{\text{eff}}}\right), \qquad V^* = \frac{p}{c} I^*.$$

In the fast-virion reduction ($V \approx (p/c) I$, $\tilde{\beta} = \beta p/c$), the $2 \times 2$ Jacobian of $(T, I)$ at the chronic set-point $(T^*, I^*)$ simplifies cleanly using $\tilde{\beta} T^* = \delta_{\text{eff}}$ and $\tilde{\beta} I^* = d_T (R_{\text{eff}} - 1)$:

$$\mathbf{J}^* = \begin{pmatrix} -d_T R_{\text{eff}} & -\delta_{\text{eff}} \\ d_T (R_{\text{eff}} - 1) & 0 \end{pmatrix}, \qquad \text{Tr}(\mathbf{J}^*) = -d_T R_{\text{eff}} < 0, \qquad \det(\mathbf{J}^*) = d_T \delta_{\text{eff}} (R_{\text{eff}} - 1) > 0.$$

Because $\text{Tr}(\mathbf{J}^*) < 0$ and $\det(\mathbf{J}^*) > 0$ for all $R_{\text{eff}} > 1$, the chronic set-point is locally asymptotically stable. Moreover, whenever $4 \det(\mathbf{J}^*) > \text{Tr}(\mathbf{J}^*)^2$—that is, $4 \delta_{\text{eff}}(R_{\text{eff}} - 1) > d_T R_{\text{eff}}^2$ (typically satisfied because infected cells turn over much faster than healthy targets, $\delta_{\text{eff}} \gg d_T$)—the eigenvalues are complex conjugate, producing characteristic damped post-peak oscillations converging onto the chronic viral set-point $V^*$.

### 4.3 Dynamic CTL Proliferation vs. Antigen-Driven Exhaustion Threshold

Finally, allow cytotoxic effectors $E(t)$ to expand upon antigen stimulation (saturating Michaelis-Menten rate $\rho_E I/(K_E + I)$), turn over at rate $d_E$, and undergo inhibitory-receptor (PD-1/TIM-3) **CTL exhaustion** at high persistent antigen load ($\kappa_{\text{exh}} I^2/(I^2 + K_{\text{exh}}^2)$ with $K_{\text{exh}} > K_E$):

$$\frac{dE}{dt} = \sigma_E + \left(\frac{\rho_E I}{K_E + I} - d_E - \frac{\kappa_{\text{exh}} I^2}{I^2 + K_{\text{exh}}^2}\right) E.$$

Examine the per-capita effector growth rate $g_E(I)$ inside parentheses. At low-to-moderate infected load ($K_E \lesssim I \ll K_{\text{exh}}$), proliferation outpaces turnover ($\rho_E > d_E$), driving $E$ above $E_{\text{crit}}$ to clear infection. However, if rapid pathogen replication pushes $I$ past the **CTL exhaustion threshold** $I_{\text{exh}}$ where $\frac{\rho_E I_{\text{exh}}}{K_E + I_{\text{exh}}} = d_E + \frac{\kappa_{\text{exh}} I_{\text{exh}}^2}{I_{\text{exh}}^2 + K_{\text{exh}}^2}$ (which exists whenever $\kappa_{\text{exh}} > \rho_E - d_E$), net effector growth turns negative ($g_E(I) < 0$), collapsing $E \to \sigma_E / (d_E + \kappa_{\text{exh}}) < E_{\text{crit}}$ and locking the host into a high-load chronic exhausted state.

## 5. Worked Example: Synthetic Host-Pathogen System `SynthHost-12`

Consider synthetic within-host model `SynthHost-12` with $\beta T_0 p / c = 2.80\text{ day}^{-1}$, $\delta = 0.40\text{ day}^{-1}$, and $k_E = 0.040\text{ (cell}\cdot\text{day)}^{-1}$.

1. **Basal $R_0$ and critical effector density:** $R_0 = 2.80/0.40 = 7.00$, and $E_{\text{crit}} = (2.80 - 0.40)/0.040 = 60.0\text{ cells}$.
2. **Effective $R_{\text{eff}}$ at $E = 80.0$:** $R_{\text{eff}}(80) = 2.80/(0.40 + 3.20) = 0.7778 < 1$ (safety margin $E/E_{\text{crit}} = 1.333$).
3. **Neutralization coupling:** Halving $\beta T_0 p / c$ to $1.40\text{ day}^{-1}$ cuts $E_{\text{crit}}$ from $60.0$ down to $(1.40 - 0.40)/0.040 = 25.0\text{ cells}$.
4. **Exact vs. QSS early growth check:** If $c = 5.0\text{ day}^{-1}$ ($\beta T_0 p = 14.0\text{ day}^{-2}$) and $E = 0$ ($\delta = 0.40\text{ day}^{-1}$), QSS predicts $\lambda_{\text{QSS}} = 2.80 - 0.40 = 2.40\text{ day}^{-1}$, whereas the exact $2 \times 2$ Jacobian yields $\lambda_+ = \frac{-5.40 + \sqrt{4.60^2 + 56.0}}{2} = \frac{-5.40 + 8.784}{2} = 1.692\text{ day}^{-1}$.

## 6. Quantitative Scaling & Regime Comparison Table

| Host-Pathogen Regime | Governing Criterion | Key Scaling Result | Dynamical Trajectory |
| --- | --- | --- | --- |
| Abortive / suppressed infection | $R_{\text{eff}} < 1$ ($E > E_{\text{crit}}$) | $\lambda_+ < 0$ | Monotonic exponential extinction of infected cells |
| Fast-virion early growth | $R_{\text{eff}} > 1$, $c \gg \delta_{\text{eff}}$ | $\lambda_+ \approx \delta_{\text{eff}}(R_{\text{eff}} - 1)$ | Exponential rise; QSS accurately links $V \propto I$ |
| Finite-clearance early growth | $R_{\text{eff}} > 1$, finite $c$ | $\lambda_+ = \frac{-(\delta_{\text{eff}}+c)+\sqrt{(\delta_{\text{eff}}-c)^2+4\beta T_0 p}}{2}$ | Virion transit delay lowers $\lambda_+$ below $\lambda_{\text{QSS}}$ |
| Target-limited acute clearance | $s = 0$, $R_{\text{eff}} > 1$ | Peak at $T(t_{\text{peak}}) = T_0/R_{\text{eff}}$ | Single acute spike followed by target-exhaustion clearance |
| Chronic endemic set-point | $s > 0$, $R_{\text{eff}} > 1$ | $T^* = T_0/R_{\text{eff}}$, $I^* = \frac{d_T T_0}{\delta_{\text{eff}}}(1 - 1/R_{\text{eff}})$ | Damped oscillations settling to persistent viral set-point |
| CTL exhaustion collapse | $I > I_{\text{exh}}$ ($\kappa_{\text{exh}} > \rho_E - d_E$) | $g_E(I) < 0 \implies E < E_{\text{crit}}$ | Bistable switch from acute clearance to chronic persistence |

## 7. Model Breakdown & Experimental Confounders

Well-mixed target-cell ODEs incur four major structural confounders:
1. **Intracellular eclipse phase ($L$ compartment):** Newly infected cells require an eclipse delay $\tau_E \sim 6\text{–}12\text{ h}$ before budding virions; omitting the eclipse compartment systematically causes fitted $R_0$ from early viral-load slope $\lambda_+$ to be underestimated unless adjusted by the generation-time factor $(1 + \lambda_+ \tau_E)$.
2. **Type I interferon bystander protection:** Infected cells secrete IFN-$\alpha/\beta$ that converts nearby susceptible targets into refractory antiviral states ($T \to R_{\text{IFN}}$), halting viral expansion before true target depletion occurs—creating non-identifiability between target depletion and innate refractory transition in viral-load-only fits.
3. **Parameter non-identifiability from $V(t)$ alone:** Measuring only free viral load $V(t)$ cannot separately identify $\beta$, $p$, and $T_0$ (only their product $\beta T_0 p$ appears in the observable dynamics) without independent measurements of infected-cell count or single-cell burst size.
4. **Non-operational scope boundaries:** All parameters (`SynthHost-12`) are synthetic teaching values; this reading supplies no clinical viral-load prognostics, vaccine efficacy predictions, or human dosing calculations.
