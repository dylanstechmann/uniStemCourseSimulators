# CD8+ Cytotoxic T-Cell and NK-Cell Effector Killing Dynamics

**Course:** Immunology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, diagnostic, dosing, or wet-lab protocol claims.

## 1. Cytotoxic Effector Architecture: CD8+ CTLs vs. Natural Killer (NK) Cells

Eliminating intracellular pathogens and stressed or transformed cells relies on two complementary cytotoxic lymphocyte lineages:
- **CD8+ cytotoxic T lymphocytes (CTLs):** Recognize specific foreign or altered peptides presented on MHC Class I via clonally rearranged $\alpha\beta$ TCRs.
- **Natural killer (NK) cells:** Innate lymphoid effectors integrating germline-encoded **activating receptors** (e.g., NKG2D recognizing stress ligands) against **inhibitory receptors** (KIRs and CD94/NKG2A recognizing intact host MHC Class I). Under the **missing-self hypothesis**, target cells that downregulate MHC Class I to evade CD8+ CTLs lose inhibitory signaling and become vulnerable to NK lysis.

Integrating fractional activating occupancy $\theta_{\text{act}}$ (weight $w_{\text{act}}$) against inhibitory MHC-I occupancy $\theta_{\text{MHC-I}}$ (weight $w_{\text{inh}}$) defines the net NK activation index:

$$A_{\text{NK}} = w_{\text{act}} \theta_{\text{act}} - w_{\text{inh}} \theta_{\text{MHC-I}}.$$

Lysis triggers when $A_{\text{NK}} > A_{\text{thresh}}$, defining the critical MHC-I loss threshold $\theta_{\text{MHC-I}}^* = (w_{\text{act}} \theta_{\text{act}} - A_{\text{thresh}}) / w_{\text{inh}}$.

## 2. Perforin/Granzyme Hit Kinetics and Target Clearance ODEs

Upon immunological synapse formation, CTLs and NK cells exocytose granules containing **perforin** (membrane/endosomal pores) and **granzymes** (serine proteases initiating Bid/caspase-3 apoptosis), complemented by FasL–Fas ligation. For $E$ effectors clearing $T(t)$ targets in a well-mixed compartment:
1. **Mass-action (effector-unsaturated) regime ($T \ll K_M$):** First-order exponential decay $dT/dt = -k_{\text{eff}} E T \implies T(t) = T_0 \exp(-k_{\text{eff}} E t)$.
2. **Serial-killing (target-saturated) Michaelis-Menten regime:** Finite synapse handling time caps per-effector velocity at $v_{\max} = 1/\tau_{\text{conjugate+detach}}$:
   $$\frac{dT}{dt} = -\frac{v_{\max} E T}{K_M + T} \quad \text{or} \quad -\frac{k_{\text{kill}} E T}{K_E + E + T}.$$
3. **Subcellular Poisson perforin-granzyme hit model:** Mean lethal granule hits $\lambda_{\text{hit}}$ delivered over contact duration $\tau_c$ yield survival $e^{-\lambda_{\text{hit}}}$ (single-hit) or $\sum_{j=0}^{k-1} e^{-\lambda_{\text{hit}}}\lambda_{\text{hit}}^j/j!$ (multi-hit synergy).

## 3. Kinetic Trade-Offs: E:T Ratios and Serial Killing Limits

Comparing two CTL populations at a single high target density $T_0 \gg K_M$ can hide large intrinsic search-rate differences because both saturate at $v_{\max} E$. Separating encounter rate from handling time requires varying both $T_0$ and the $E:T$ ratio across multiple timepoints.

## 4. First-Principles Derivation: Holling Type II Serial Killing, $E:T$ Saturation Limits, and NK Net Receptor Balance

### 4.1 Michaelis-Menten / Holling Type II Conjugation and Double-Saturation Derivation

Model effector-target killing as a two-stage reversible conjugation reaction analogous to enzyme catalysis (or predator-prey Holling Type II handling), where free effectors $E_{\text{free}}$ bind targets $T$ at search/adhesion rate $k_1$ to form a lytic conjugate $C$, dissociate non-productively at rate $k_{-1}$, or execute lethal granule delivery and detach at rate $k_2$:

$$E_{\text{free}} + T \underset{k_{-1}}{\overset{k_1}{\rightleftharpoons}} C \xrightarrow{k_2} E_{\text{free}} + T_{\text{lysed}}.$$

With total effector conservation $E = E_{\text{free}} + C$, conjugate density obeys:

$$\frac{dC}{dt} = k_1 (E - C) T - (k_{-1} + k_2) C.$$

Because synapse assembly/handling ($\sim 10\text{–}30\text{ min}$) is typically faster than bulk population depletion over multi-hour assays, applying the quasi-steady-state approximation $dC/dt \approx 0$ yields:

$$C = \frac{E T}{K_M + T}, \qquad K_M = \frac{k_{-1} + k_2}{k_1}, \qquad \frac{dT}{dt} = -k_2 C = -\frac{v_{\max} E T}{K_M + T},$$

where $v_{\max} = k_2 = 1/\tau_{\text{handle}}$ is the maximal serial-killing rate per CTL and $K_M$ is the half-saturation target density.

What if effectors are *also* abundant relative to targets ($E \gtrsim T$, high $E:T$ ratios where multiple CTLs compete for the same target cell)? Enforcing simultaneous target conservation $T = T_{\text{free}} + C$ (assuming 1:1 conjugates) gives $k_1 (E - C)(T - C) = (k_{-1} + k_2) C$. In the Borghans–de Boer / Beddington-DeAngelis total-QSSA approximation (dropping the small $C^2$ term when $C \ll E + T + K_M$), this yields the **double-saturation killing law**:

$$C \approx \frac{E T}{K_M + T + E}, \qquad \frac{dT}{dt} = -\frac{k_2 E T}{K_M + T + E}.$$

Look at the exact symmetry of $E$ and $T$ in the denominator:
- **Target-excess / low $E:T$ ($T \gg K_M, E$):** $-dT/dt \to k_2 E$, limited solely by per-CTL serial handling rate.
- **Effector-excess / high $E:T$ ($E \gg K_M, T$):** $-dT/dt \to k_2 T$, saturating at an effector-independent target-lysis ceiling $k_2$ because adding more CTLs cannot make an already-conjugated target die faster!
- **Dilute mass-action ($E, T \ll K_M$):** $-dT/dt \to (k_2/K_M) E T = k_{\text{eff}} E T$, recovering exact exponential clearance.

### 4.2 Exact Integrated Holling Type II Clearance Time Across Regimes

At fixed effector concentration $E$ in the single-saturation Holling Type II ODE $dT/dt = -v_{\max} E T / (K_M + T)$, separating variables and integrating from initial target density $T_0$ to final density $T(t)$ gives an exact implicit trajectory valid across *all* saturation regimes:

$$\int_{T_0}^{T(t)} \left(\frac{K_M}{T'} + 1\right) dT' = -v_{\max} E t \implies K_M \ln\!\left(\frac{T_0}{T(t)}\right) + \left(T_0 - T(t)\right) = v_{\max} E t.$$

This integrated clearance law cleanly decomposes total elapsed time $t$ into two physical budgets:
1. **Search-limited (mass-action) time:** $t_{\text{search}} = \frac{K_M}{v_{\max} E} \ln(T_0/T) = \frac{1}{k_{\text{eff}} E} \ln(T_0/T)$, dominating whenever $T_0 \ll K_M$.
2. **Handling-limited (serial-killing) time:** $t_{\text{handle}} = \frac{T_0 - T}{v_{\max} E}$, giving zero-order linear depletion $T(t) \approx T_0 - v_{\max} E t$ whenever $T_0 \gg K_M$.

### 4.3 NK Missing-Self Kinase–Phosphatase Integration Derivation

At the NK immunological synapse, activating receptors (NKG2D, NKp46) recruit Src/Syk kinases that phosphorylate signaling adaptor Vav1 ($P \to P^*$) at rate $k_{\text{act}}\theta_{\text{act}}$, while MHC-I-engaged inhibitory receptors (KIR/NKG2A) recruit SHP-1 phosphatase that dephosphorylates $P^*$ at rate $k_{\text{SHP}}\theta_{\text{MHC-I}}$ alongside basal phosphatase turnover $k_0$:

$$\frac{dP^*}{dt} = k_{\text{act}} \theta_{\text{act}} (P_T - P^*) - \left(k_0 + k_{\text{SHP}} \theta_{\text{MHC-I}}\right) P^*.$$

At steady state, the fractional phosphorylated signaling pool is $f^* = \frac{P^*}{P_T} = \frac{k_{\text{act}}\theta_{\text{act}}}{k_{\text{act}}\theta_{\text{act}} + k_0 + k_{\text{SHP}}\theta_{\text{MHC-I}}}$. Granule polarization and degranulation commit when $f^*$ exceeds a critical fraction $f_{\text{crit}} \in (0, 1)$. Rearranging $f^* > f_{\text{crit}}$ directly proves the linear weighted **missing-self inequality**:

$$(1 - f_{\text{crit}}) k_{\text{act}} \theta_{\text{act}} - f_{\text{crit}} k_{\text{SHP}} \theta_{\text{MHC-I}} > f_{\text{crit}} k_0 \iff w_{\text{act}} \theta_{\text{act}} - w_{\text{inh}} \theta_{\text{MHC-I}} > A_{\text{thresh}}.$$

Thus the phenomenological weights $w_{\text{act}} = (1 - f_{\text{crit}})k_{\text{act}}$, $w_{\text{inh}} = f_{\text{crit}} k_{\text{SHP}}$, and $A_{\text{thresh}} = f_{\text{crit}} k_0$ emerge directly from kinase-phosphatase balance at the NK synapse.

## 5. Worked Example: Synthetic CTL and NK Model `SynthKill-9`

Consider synthetic CD8+ effectors at $E = 2.0 \times 10^4\text{ cells/mL}$ clearing $T_0 = 1.0 \times 10^4\text{ targets/mL}$ in the mass-action regime ($k_{\text{eff}} = 1.50 \times 10^{-5}\text{ mL/(cell}\cdot\text{h)}$) over $t = 4.0\text{ h}$, plus an NK cell with $w_{\text{act}} = 1.00$, $\theta_{\text{act}} = 0.70$, $w_{\text{inh}} = 1.20$, and $A_{\text{thresh}} = 0.10$.

1. **Mass-action clearance:** $k_{\text{eff}} E = 0.300\text{ h}^{-1}$, leaving surviving fraction $e^{-1.20} = 0.3012$ ($69.9\%$ lysed).
2. **Serial-killing ceiling:** Synapse handling $\tau_{\text{conj}} + \tau_{\text{detach}} = 12.0 + 8.0 = 20.0\text{ min}$ yields $v_{\max} = 3.00\text{ targets/(effector}\cdot\text{h)}$.
3. **Integrated Holling Type II check:** With $K_M = v_{\max}/k_{\text{eff}} = 2.0 \times 10^5\text{ targets/mL}$, reducing $T_0 = 2.0 \times 10^5$ to $T = 5.0 \times 10^4$ at $E = 2.0 \times 10^4$ requires $t = [2.0 \times 10^5 \ln(4) + 1.5 \times 10^5]/(6.0 \times 10^4) = 4.621 + 2.500 = 7.12\text{ h}$.
4. **NK missing-self threshold:** Triggering $A_{\text{NK}} > 0.10$ requires $\theta_{\text{MHC-I}} < (0.70 - 0.10)/1.20 = 0.500$, flipping on when MHC-I drops from $0.80$ ($A_{\text{NK}} = -0.26$) to $0.30$ ($A_{\text{NK}} = +0.34$).

## 6. Quantitative Scaling & Regime Comparison Table

| Cytotoxic Kinetic Regime | Density / Receptor Criterion | Governing Law | Experimental Signature |
| --- | --- | --- | --- |
| Dilute mass-action killing | $E, T \ll K_M$ | $T(t) = T_0 e^{-k_{\text{eff}} E t}$ | Log-linear decay; proportional to $E \cdot t$ |
| Target-saturated serial killing | $T \gg K_M, E$ (low $E:T$) | $T(t) \approx T_0 - v_{\max} E t$ | Constant zero-order kill rate per CTL; masks $k_1$ |
| Effector-saturated killing | $E \gg K_M, T$ (high $E:T$) | $dT/dt \approx -k_2 T$ | Adding more CTLs yields diminishing lysis returns |
| Mixed Holling transition | $T \sim K_M$ | $K_M \ln(T_0/T) + (T_0 - T) = v_{\max} E t$ | Combined logarithmic search + linear handling budget |
| NK missing-self switch | $w_{\text{act}}\theta_{\text{act}} - w_{\text{inh}}\theta_{\text{MHC-I}} > A_{\text{thresh}}$ | $\theta_{\text{MHC-I}}^* = \frac{w_{\text{act}}\theta_{\text{act}} - A_{\text{thresh}}}{w_{\text{inh}}}$ | Sharp lysis onset upon viral MHC-I downregulation |

## 7. Model Breakdown & Experimental Confounders

Well-mixed Holling and NK-balance models fail under four experimental confounders:
1. **3D tissue search geometry and bystander crowding:** In dense lymphoid or stromal tissues, effector migration follows persistent random walks rather than well-mixed collision kinetics, while non-target bystander cells sterically impede conjugate formation ($K_M$ increases sharply with crowding).
2. **Additive sublethal hit memory and super-killers:** Live-cell imaging shows single CTLs vary dramatically in killing capacity (rare "super-killers" execute $> 5$ sequential kills while others stall), and targets accumulate sublethal membrane damage across sequential short encounters that violates memoryless single-hit kinetics.
3. **Granule depletion, effector exhaustion, and target growth:** Extended multi-day interactions deplete perforin/granzyme stores, upregulate inhibitory PD-1/TIM-3, and allow surviving targets to proliferate ($+r_T T$), creating apparent killing plateaus that standard closed-assay formulas misattribute to low $v_{\max}$.
4. **Non-operational scope boundaries:** All constants (`SynthKill-9`) are synthetic teaching values; no CAR-T or NK cellular therapy manufacturing, clinical dosing, or wet-lab cytotoxicity protocols are provided.
