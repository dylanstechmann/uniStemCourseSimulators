# Multi-reaction kinetics, selectivity and nonisothermal coupling

**Course:** Chemical Engineering Foundations (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading using generic fictional species $A$, $B$, and $S$ with no reactor sizing, cooling hardware, or plant setpoint claims.

## 1. Coupled Networks, Reversibility, and Thermal Feedback

Industrial reaction engineering rarely involves a single isothermal irreversible step. Reactants partition across **series** ($A \to B \to S$) and **parallel** ($A \to B$, $A \to S$) networks, face **thermodynamic equilibrium ceilings** ($A \rightleftharpoons B$), and release or absorb reaction enthalpy $\Delta H_{\text{rxn}}$ that feeds back nonlinearly into Arrhenius kinetics $k(T) = k_0 \exp\!\left(-E_a / (R_g T)\right)$. Analyzing these couplings analytically exposes exact selectivity optima, thermodynamic caps, and thermal ignition/extinction boundaries before numerical simulation.

## 2. First-Principles Derivation

### A. Series Intermediate Optimization: Ideal PFR versus Ideal CSTR

Consider isothermal, constant-density, first-order irreversible series kinetics $A \xrightarrow{k_1} B \xrightarrow{k_2} S$ fed with pure $A$ ($C_{A0} > 0$, $C_{B0} = C_{S0} = 0$) and rate ratio $\kappa \equiv k_2 / k_1$.

In an **ideal PFR** (or batch reactor), the sequential species ODEs are

$$\frac{\mathrm{d}C_A}{\mathrm{d}\tau} = -k_1 C_A \implies C_A(\tau) = C_{A0}\,e^{-k_1 \tau},$$

$$\frac{\mathrm{d}C_B}{\mathrm{d}\tau} + k_2 C_B = k_1 C_A = k_1 C_{A0}\,e^{-k_1 \tau}.$$

Multiplying by integrating factor $e^{k_2 \tau}$ and integrating from $C_B(0) = 0$ gives for $k_1 \ne k_2$:

$$\frac{C_B(\tau)}{C_{A0}} = \frac{k_1}{k_2 - k_1}\left(e^{-k_1 \tau} - e^{-k_2 \tau}\right) = \frac{1}{\kappa - 1}\left(e^{-k_1\tau} - e^{-\kappa k_1\tau}\right).$$

Setting $\mathrm{d}C_B / \mathrm{d}\tau = 0$ requires $k_1 e^{-k_1\tau_{\text{opt}}} = k_2 e^{-k_2\tau_{\text{opt}}}$, yielding the exact PFR peak time and **maximum PFR intermediate yield**:

$$\tau_{\text{opt,PFR}} = \frac{\ln(k_2 / k_1)}{k_2 - k_1} = \frac{\ln\kappa}{k_1(\kappa - 1)}, \qquad Y_{B,\max}^{\text{PFR}} = \frac{C_{B,\max}^{\text{PFR}}}{C_{A0}} = \kappa^{\frac{\kappa}{1 - \kappa}}.$$

(In the equal-rate limit $\kappa \to 1$, $\tau_{\text{opt,PFR}} = 1/k_1$ and $Y_{B,\max}^{\text{PFR}} = e^{-1} \approx 36.79\%$.)

Now contrast the **ideal steady CSTR** under identical kinetics. Algebraic balances give $C_A = \frac{C_{A0}}{1 + k_1\tau}$ and $C_B = \frac{k_1\tau C_A}{1 + k_2\tau}$:

$$\frac{C_B(\tau)}{C_{A0}} = \frac{k_1 \tau}{(1 + k_1 \tau)(1 + k_2 \tau)}.$$

Differentiating with respect to $\tau$ and setting $\mathrm{d}C_B/\mathrm{d}\tau = 0$ requires $(1 + k_1\tau)(1 + k_2\tau) - \tau[k_1(1 + k_2\tau) + k_2(1 + k_1\tau)] = 1 - k_1 k_2 \tau^2 = 0$, proving the exact **CSTR optimal space time and peak intermediate yield**:

$$\tau_{\text{opt,CSTR}} = \frac{1}{\sqrt{k_1 k_2}}, \qquad Y_{B,\max}^{\text{CSTR}} = \frac{C_{B,\max}^{\text{CSTR}}}{C_{A0}} = \frac{1}{\left(1 + \sqrt{k_2 / k_1}\right)^2} = \frac{1}{\left(1 + \sqrt{\kappa}\right)^2}.$$

Because backmixing simultaneously dilutes $A$ (slowing $B$ formation) while holding already-formed $B$ inside the vessel to over-react into $S$, $Y_{B,\max}^{\text{CSTR}} < Y_{B,\max}^{\text{PFR}}$ strictly for every $\kappa > 0$ (for example, at $\kappa = 1$, CSTR peaks at $25\%$ versus PFR $36.79\%$).

### B. Parallel Order & Thermal Selectivity, plus Reversible Equilibrium Ceilings

For parallel steps $A \xrightarrow{k_B} B$ ($r_B = k_B C_A^a$) and $A \xrightarrow{k_S} S$ ($r_S = k_S C_A^s$) with Arrhenius activation energies $E_B$ and $E_S$, point selectivity obeys

$$S_{B/S} = \frac{r_B}{r_S} = \frac{k_{B,0}}{k_{S,0}}\,\exp\!\left(-\frac{E_B - E_S}{R_g T}\right) C_A^{\,a - s}, \qquad \frac{\partial \ln S_{B/S}}{\partial T} = \frac{E_B - E_S}{R_g T^2}.$$

Higher $C_A$ (PFR/batch) favors $B$ when $a > s$; lower $C_A$ (CSTR/side-feeding) favors $B$ when $a < s$. Independently, higher temperature favors the pathway with **higher activation energy** ($E_B > E_S$ favors higher $T$; $E_B < E_S$ favors lower $T$).

For an elementary first-order reversible reaction $A \underset{k_r}{\overset{k_f}{\rightleftharpoons}} B$ fed with pure $A$ ($C_{B0} = 0$) and equilibrium constant $K_{\text{eq}}(T) = k_f(T)/k_r(T)$, net consumption rate is $r_A = k_f C_{A0}\left[1 - \left(1 + K_{\text{eq}}^{-1}\right)X\right]$. Setting $r_A = 0$ defines the **equilibrium conversion ceiling**, while van 't Hoff's law governs its thermal shift:

$$X_{\text{eq}}(T) = \frac{K_{\text{eq}}(T)}{1 + K_{\text{eq}}(T)}, \qquad \frac{\mathrm{d}\ln K_{\text{eq}}}{\mathrm{d}T} = \frac{\Delta H_{\text{rxn}}^\circ}{R_g T^2}.$$

For an exothermic reversible reaction ($\Delta H_{\text{rxn}}^\circ < 0$), raising $T$ speeds forward rate $k_f(T)$ exponentially while depressing $K_{\text{eq}}(T)$ and $X_{\text{eq}}(T)$, producing an optimal declining-temperature progression rather than a single highest temperature.

### C. Nonisothermal CSTR Energy Balance and Saddle-Node Multiplicity

For a steady constant-$\rho c_p$ CSTR with feed $(T_{\text{in}}, C_{A,\text{in}}, F_{A0} = Q C_{A,\text{in}})$ and cooling jacket conductance $U A$ at coolant temperature $T_{\text{cool}}$, the steady energy balance equates **reaction heat generation** $\dot{Q}_{\text{gen}}(T)$ to **total heat removal** $\dot{Q}_{\text{rem}}(T)$:

$$\dot{Q}_{\text{gen}}(T) = (-\Delta H_{\text{rxn}})\,F_{A0}\,X(T), \qquad \dot{Q}_{\text{rem}}(T) = \rho c_p Q\,(T - T_{\text{in}}) + U A\,(T - T_{\text{cool}}).$$

In the **adiabatic limit** ($U A = 0$), dividing by $\rho c_p Q$ yields the exact linear **adiabatic operating line**:

$$T = T_{\text{in}} + \Delta T_{\text{ad}}\,X, \qquad \Delta T_{\text{ad}} = \frac{(-\Delta H_{\text{rxn}})\,C_{A,\text{in}}}{\rho c_p}.$$

In a cooled CSTR with first-order Arrhenius kinetics $X(T) = \frac{k(T)\tau}{1 + k(T)\tau}$, $\dot{Q}_{\text{gen}}(T)$ traces an S-shaped (sigmoidal) curve rising from $0$ at low $T$ to plateau $(-\Delta H_{\text{rxn}})F_{A0}$ at high $T$, whereas $\dot{Q}_{\text{rem}}(T) = (\rho c_p Q + U A)(T - T_c^*)$ is a straight line with slope $m_{\text{rem}} = \rho c_p Q + U A$ and weighted baseline $T_c^* = (\rho c_p Q T_{\text{in}} + U A T_{\text{cool}})/m_{\text{rem}}$. Steady states satisfy $\dot{Q}_{\text{gen}}(T_s) = \dot{Q}_{\text{rem}}(T_s)$; local **thermal stability** against small temperature perturbations requires heat removal to rise faster than heat generation:

$$\left.\frac{\mathrm{d}\dot{Q}_{\text{rem}}}{\mathrm{d}T}\right|_{T_s} > \left.\frac{\mathrm{d}\dot{Q}_{\text{gen}}}{\mathrm{d}T}\right|_{T_s}.$$

Whenever $m_{\text{rem}}$ is gentler than the inflection slope of $\dot{Q}_{\text{gen}}(T)$, three steady states can coexist: a stable lower quenched branch, an **unstable middle saddle** (where $\mathrm{d}\dot{Q}_{\text{gen}}/\mathrm{d}T > m_{\text{rem}}$), and a stable upper ignited branch. **Ignition** and **extinction** occur precisely at **saddle-node tangency** ($\dot{Q}_{\text{gen}} = \dot{Q}_{\text{rem}}$ AND $\mathrm{d}\dot{Q}_{\text{gen}}/\mathrm{d}T = m_{\text{rem}}$), where tiny drifts in $T_{\text{in}}$, $\tau$, or $U A$ trigger discontinuous temperature jumps.

## 3. Quantitative Scaling and Regime Comparison

| Kinetic / Thermal Regime | Dimensionless Parameters | Governing Law / Optimum | Reactor / Trajectory Implication | Primary Modeling Pitfall |
| --- | --- | --- | --- | --- |
| Series $A \to B \to S$ in PFR | $\kappa = k_2/k_1$, $\mathrm{Da}_1 = k_1\tau$ | $\tau_{\text{opt}} = \frac{\ln\kappa}{k_1(\kappa - 1)}$; $Y_{B,\max} = \kappa^{\kappa/(1-\kappa)}$ | Narrow residence-time spread maximizes intermediate $B$ | Guessing $\tau_{\text{opt}} = 1/(k_1 + k_2)$ |
| Series $A \to B \to S$ in CSTR | $\kappa = k_2/k_1$ | $\tau_{\text{opt}} = (k_1 k_2)^{-1/2}$; $Y_{B,\max} = (1 + \sqrt{\kappa})^{-2}$ | Strictly lower peak $B$ than PFR due to backmixing | Applying PFR peak yield formula to a CSTR |
| Parallel order competition | $a - s$, $(E_B - E_S)/(R_g T)$ | $S_{B/S} \propto C_A^{a - s}\exp[-(E_B - E_S)/(R_g T)]$ | PFR favors $a > s$; CSTR favors $a < s$ | Optimizing conversion $X$ while ignoring $S_{B/S}$ |
| Exothermic reversible $A \rightleftharpoons B$ | $K_{\text{eq}}(T)$, $\Delta H_{\text{rxn}}^\circ < 0$ | $X_{\text{eq}} = \frac{K_{\text{eq}}}{1 + K_{\text{eq}}}$; $K_{\text{eq}}$ falls with $T$ | High $T$ accelerates rate but lowers equilibrium cap | Confusing unconverted fraction $1/(1+K_{\text{eq}})$ with $X_{\text{eq}}$ |
| Nonisothermal CSTR multiplicity | $\Delta T_{\text{ad}}$, $\beta_c = \frac{UA}{\rho c_p Q}$, $\frac{E_a}{R_g T}$ | Tangency: $\dot{Q}_{\text{gen}} = \dot{Q}_{\text{rem}}$, $\dot{Q}_{\text{gen}}' = m_{\text{rem}}$ | Hysteresis between quenched and ignited branches | Treating adiabatic $\Delta T_{\text{ad}}$ alone as runaway safety proof |

## 4. Worked Examples

### Example A: Series PFR versus CSTR Peak Yield, Equilibrium Cap, and Adiabatic Exit

1. **Series kinetics ($\kappa = k_2/k_1 = 0.10/0.40 = 0.25$):**
   - **PFR:** $\tau_{\text{opt,PFR}} = \ln(0.10/0.40)/(0.10 - 0.40) = \ln(4)/0.30 \approx 4.620981\text{ min}$, giving peak yield $Y_{B,\max}^{\text{PFR}} = 0.25^{0.25/0.75} = 0.25^{1/3} \approx 62.9961\%$.
   - **CSTR:** $\tau_{\text{opt,CSTR}} = 1/\sqrt{0.40 \times 0.10} = 5.0\text{ min}$, giving peak intermediate yield:
     $$Y_{B,\max}^{\text{CSTR}} = \frac{1}{\left(1 + \sqrt{0.25}\right)^2} \times 100 = \frac{1}{(1.50)^2} \times 100 = \frac{400}{9} \approx 44.4444\%.$$
     Backmixing sacrifices $18.55$ percentage points of peak intermediate yield even at optimal CSTR space time!
2. **Reversible ceiling:** With synthetic $K_{\text{eq}} = 3.0$, $X_{\text{eq}} = 3.0/(1 + 3.0) \times 100 = 75\%$ (unconverted fraction is $25\%$).
3. **Adiabatic exit:** With $T_{\text{in}} = 320\text{ K}$, $(-\Delta H_{\text{rxn}}) = 60\text{ kJ/mol}$, $C_{A,\text{in}} = 2.0\text{ mol/L}$, $\rho c_p = 4.0\text{ kJ/(L}\cdot\text{K)}$, and $X = 0.70$, $\Delta T_{\text{ad}} = 60(2.0)/4.0 = 30\text{ K}$ and $T = 320 + 30(0.70) = 341\text{ K}$.

## 5. Model Breakdown, Failure Modes, and Non-Operational Scope

Coupled multi-reaction and thermal models break down under five physical confounders:
1. **Dynamic oscillatory instability (Hopf bifurcation):** Satisfying static slope stability $\mathrm{d}\dot{Q}_{\text{rem}}/\mathrm{d}T > \mathrm{d}\dot{Q}_{\text{gen}}/\mathrm{d}T$ is necessary but not sufficient for dynamic stability; coupled mass–energy eigenvalues can still cross into sustained limit-cycle oscillations.
2. **Side-reaction thermal runaway:** An unmodeled high-$E_a$ decomposition pathway negligible at nominal $T$ can dominate heat generation abruptly upon ignition.
3. **Intraparticle transport selectivity distortion:** In porous catalysts, pore-diffusion resistance forces internal $C_A$ gradients and internal hot spots that degrade series intermediate $B$ yield far below intrinsic kinetics.
4. **Variable heat capacity and phase vaporization:** Boiling of a volatile liquid absorbs latent heat and alters liquid holdup, invalidating constant-$\rho c_p$ single-phase operating lines.
5. **Catalyst deactivation:** Fouling or sintering causes $k_1(t), k_2(t)$ to drift slowly over time, moving a steady state silently toward an extinction boundary.

This original module belongs to an explicitly partial university-level survey. It is unreviewed and formative-only. All species A, B and S, rate constants and thermal scenarios are synthetic and fictional. Arithmetic closure is not proof of safe or feasible operation, missing values remain unknown, and no source prose, figure, table, code or dataset is imported. No real production recipe, hazardous condition, plant operating target, controller setting, line or pump sizing, equipment rating, relief sizing, or safety/release approval is supplied.
