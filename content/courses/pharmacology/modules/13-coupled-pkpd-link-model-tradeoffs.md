# Coupled Effect-Compartment ($k_{e0}$) and Multi-Constraint Screening Trade-Offs

**Course:** Pharmacology (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic quantitative reading with no therapeutic, clinical, or regulatory claims.

## 1. Sheiner Effect-Compartment Link Model

When a pharmacodynamic response tracks a remote effect biophase rather than instantaneous central-chamber concentration $C_p(t)$, Sheiner's link model couples a vanishingly small effect compartment ($C_e(t)$) via equilibration rate constant $k_{e0}$ [$\text{h}^{-1}$]:

$$\frac{dC_e}{dt} = k_{e0}\left(C_p(t) - C_e(t)\right).$$

For a monoexponential central impulse $C_p(t) = C_0 e^{-k_e t}$ with $k_{e0} \neq k_e$ and $C_e(0) = 0$, integrating gives:

$$C_e(t) = C_0\,\frac{k_{e0}}{k_{e0} - k_e}\left(e^{-k_e t} - e^{-k_{e0} t}\right), \qquad t_{\text{peak},e} = \frac{\ln(k_{e0}/k_e)}{k_{e0} - k_e}.$$

Notice that $t_{\text{peak},e}$ shortens as $k_{e0}$ increases, and $\int_0^\infty C_e(t)\,dt = \int_0^\infty C_p(t)\,dt = C_0/k_e$ regardless of $k_{e0}$.

## 2. Coupled Multi-Constraint Candidate Screening

Preliminary synthetic ligand-chamber screening requires balancing five coupled algebraic quantities simultaneously: unbound steady-state concentration $C_{u,\text{ss}} = f_u R_0 / CL$, target engagement $\theta_{\text{target}} = C_{u,\text{ss}}/(K_{d,\text{target}} + C_{u,\text{ss}})$, off-target engagement $\theta_{\text{off}} = C_{u,\text{ss}}/(K_{d,\text{off}} + C_{u,\text{ss}})$, static reversible DDI ratio $\text{AUCR}$, and chamber half-life $t_{1/2} = \ln(2) V_d / CL$.

Because $C_{u,\text{ss}}$ drives both $\theta_{\text{target}}$ and $\theta_{\text{off}}$ upward monotonically, raising inflow $R_0$ or $f_u$ cannot improve target selectivity once $K_{d,\text{off}}/K_{d,\text{target}}$ is too narrow. Conversely, lowering $f_m$ or $[I]_u/K_i$ decouples DDI liability without shifting $\theta_{\text{target}}$, and adjusting $V_d$ tunes $t_{1/2}$ without altering $C_{u,\text{ss}}$.

## 3. Worked Example: Effect Peak and Coupled Selectivity Margin

Suppose a synthetic central chamber clears with $k_e = 0.30\text{ h}^{-1}$ and links to an effect biophase with $k_{e0} = 1.20\text{ h}^{-1}$. The effect-site concentration peaks at:

$$t_{\text{peak},e} = \frac{\ln(1.20 / 0.30)}{1.20 - 0.30} = \frac{\ln(4)}{0.90} = 1.540\text{ h}.$$

Now evaluate a steady-state synthetic candidate with $R_0 = 80.0\text{ nmol/h}$, $CL = 4.0\text{ L/h}$, $f_u = 0.25$, $K_{d,\text{target}} = 1.00\text{ nM}$, and $K_{d,\text{off}} = 95.0\text{ nM}$. Unbound exposure is $C_{u,\text{ss}} = 0.25(80.0/4.0) = 5.0\text{ nM}$, yielding $\theta_{\text{target}} = 5.0/(1.0 + 5.0) = 0.833$ and $\theta_{\text{off}} = 5.0/(95.0 + 5.0) = 0.050$ ($16.7$-fold occupancy selectivity).

## 4. Model Assumptions and Scope Boundaries

The Sheiner link model assumes negligible mass flux into the effect biophase so central kinetics remains unperturbed, and multi-constraint algebraic screening assumes linear, unsaturated unbound partitioning. All systems represent abstract synthetic benchmarks with zero therapeutic, clinical, or regulatory claims.
