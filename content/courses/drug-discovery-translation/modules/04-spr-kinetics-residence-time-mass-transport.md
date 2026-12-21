# Biophysical Target Engagement: SPR Kinetics, Residence Time, and Mass-Transport Limits

**Course:** Drug Discovery and Translational Science (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading for educational and preclinical modeling only, with no clinical trial, regulatory submission or FDA/EMA approval, prescribing, medical-advice, commercialization, or human dosing claims.

## 1. Reversible Bimolecular Binding and SPR Sensorgrams

Surface plasmon resonance (SPR) measures real-time refractive-index shifts proportional to mass accumulation as a flowing analyte ligand $L$ (bulk concentration $C$) binds an immobilized macromolecular target $R$ on a dextran-coated gold sensor chip without fluorescent labels. Under pseudo-first-order well-mixed flow where continuous microfluidic replenishment holds bulk concentration $C$ constant, the 1:1 Langmuir binding rate equation in response units ($\text{RU}$) is

$$\frac{dR}{dt} = k_{\text{on}}\,C\,(R_{\max} - R) - k_{\text{off}}\,R,$$

where $k_{\text{on}}$ is the bimolecular association rate constant ($\text{M}^{-1}\text{s}^{-1}$), $k_{\text{off}}$ is the unimolecular dissociation rate constant ($\text{s}^{-1}$), and $R_{\max}$ is the theoretical maximal binding response at complete surface saturation. At equilibrium ($dR/dt = 0$), kinetic rates link directly to the thermodynamic dissociation constant $K_D$, drug–target residence time $\tau$, and dissociation half-life $t_{1/2,\text{diss}}$:

$$K_D = \frac{k_{\text{off}}}{k_{\text{on}}} \quad [\text{M}], \qquad \tau = \frac{1}{k_{\text{off}}} \quad [\text{s}], \qquad t_{1/2,\text{diss}} = \frac{\ln 2}{k_{\text{off}}}.$$

Two scaffolds can exhibit identical equilibrium affinity $K_D = 10\text{ nM}$ while differing by two orders of magnitude in kinetic durability: a fast-on/fast-off binder ($k_{\text{on}} = 10^7\text{ M}^{-1}\text{s}^{-1}$, $k_{\text{off}} = 0.10\text{ s}^{-1}$, $\tau = 10\text{ s}$) versus a slow-off binder ($k_{\text{on}} = 10^5\text{ M}^{-1}\text{s}^{-1}$, $k_{\text{off}} = 10^{-3}\text{ s}^{-1}$, $\tau = 1000\text{ s}$).

## 2. First-Principles Derivation: 1:1 ODE Integration, Two-Compartment Mass Transport, and Induced-Fit Divergence

### 2.1 Exact Integration of Association and Dissociation Sensorgrams

Rewriting the 1:1 kinetic ODE in standard first-order linear form yields

$$\frac{dR}{dt} + (k_{\text{on}} C + k_{\text{off}})\,R = k_{\text{on}} C\,R_{\max}.$$

Define the observed pseudo-first-order relaxation rate $k_{\text{obs}} = k_{\text{on}} C + k_{\text{off}}$. Multiplying both sides by the integrating factor $e^{k_{\text{obs}} t}$ produces the exact differential $\frac{d}{dt}\!\left(R\,e^{k_{\text{obs}} t}\right) = k_{\text{on}} C\,R_{\max}\,e^{k_{\text{obs}} t}$. Integrating from the baseline initial condition $R(0) = 0$ over $[0, t]$ gives

$$R(t) = \frac{k_{\text{on}} C\,R_{\max}}{k_{\text{on}} C + k_{\text{off}}}\left(1 - e^{-k_{\text{obs}} t}\right) = R_{\text{eq}}\left(1 - e^{-k_{\text{obs}} t}\right),$$

where dividing numerator and denominator of the plateau amplitude by $k_{\text{on}}$ recovers the equilibrium Langmuir isotherm:

$$R_{\text{eq}}(C) = \frac{R_{\max} C}{K_D + C}, \qquad k_{\text{obs}}(C) = k_{\text{on}} C + k_{\text{off}}.$$

Notice two critical consequences:
1. Plotting $k_{\text{obs}}(C)$ versus concentration $C$ yields a straight line with slope $k_{\text{on}}$ and vertical intercept $k_{\text{off}}$, breaking the equilibrium ratio degeneracy $K_D = k_{\text{off}}/k_{\text{on}}$.
2. Switching flow at $t = t_0$ to analyte-free running buffer ($C = 0$) sets the forcing term to zero ($dR/dt = -k_{\text{off}} R$), integrating to pure single-exponential dissociation independent of $C$ and $R_{\max}$:

$$R(t) = R_0\,e^{-k_{\text{off}}(t - t_0)}.$$

### 2.2 Quasi-Steady-State Derivation of Mass-Transport Limitation and Rebinding

When immobilized receptor capacity $R_{\max}$ is too dense or flow velocity is too low, rapid surface binding depletes ligand inside the thin unstirred hydrodynamic boundary layer adjacent to the chip, making the local surface concentration $C_s$ differ from bulk concentration $C$. Modeling convective–diffusive transfer across the boundary layer with transport coefficient $k_m$ ($\text{RU}\cdot\text{M}^{-1}\cdot\text{s}^{-1}$) couples bulk-to-surface flux to net binding rate:

$$\frac{dR}{dt} = k_m (C - C_s) = k_{\text{on}} C_s (R_{\max} - R) - k_{\text{off}} R.$$

Under the quasi-steady-state boundary-layer approximation, solve the right-hand algebraic equality explicitly for $C_s$:

$$k_m C + k_{\text{off}} R = C_s\big(k_m + k_{\text{on}}(R_{\max} - R)\big) \implies C_s = \frac{k_m C + k_{\text{off}} R}{k_m + k_{\text{on}}(R_{\max} - R)}.$$

Substituting $C_s$ back into $dR/dt = k_m (C - C_s)$ yields a remarkably clean exact kinetic expression:

$$\frac{dR}{dt} = \frac{k_{\text{on}} C (R_{\max} - R) - k_{\text{off}} R}{1 + \dfrac{k_{\text{on}}(R_{\max} - R)}{k_m}}.$$

Define the dimensionless Damköhler-like mass-transport limitation ratio at fractional occupancy $R / R_{\max}$:

$$\text{MTL}(R) = \frac{k_{\text{on}}\,(R_{\max} - R)}{k_m}, \qquad \text{MTL}_0 = \frac{k_{\text{on}}\,R_{\max}}{k_m}.$$

This derivation reveals three pivotal physical insights:
1. **Symmetric rate suppression during rebinding:** During buffer washout ($C = 0$), dissociated analyte molecules escape to bulk with probability $\frac{1}{1 + \text{MTL}(R)}$ and rebind vacant surface sites with probability $\frac{\text{MTL}(R)}{1 + \text{MTL}(R)}$, depressing the apparent dissociation rate to
   $$k_{\text{off,app}}(R) = \frac{k_{\text{off}}}{1 + k_{\text{on}}(R_{\max} - R)/k_m}.$$
   Similarly, apparent association slows by the exact same factor $1/(1 + \text{MTL}(R))$. Consequently, mild mass transport preserves the thermodynamic ratio $K_{D,\text{app}} = k_{\text{off,app}}/k_{\text{on,app}} = K_D$ while corrupting BOTH individual rates and inflating apparent residence time $\tau_{\text{app}} = \tau\,(1 + \text{MTL})$!
2. **Non-exponential curvature:** Because $(R_{\max} - R)$ grows as analyte dissociates, rebinding intensifies as the surface empties, turning single-exponential decay into biphasic slow-tailing dissociation—and turning early association into a linear transport-limited ramp $dR/dt \approx k_m C$.
3. **Lévêque flow-rate scaling vs. immobilization density:** For laminar Poiseuille flow through a rectangular microfluidic channel of height $h$, width $w$, length $L$, and volumetric flow rate $u$, boundary-layer transport scales as $k_m \propto D^{2/3} (u / (h^2 w L))^{1/3}$. Because $k_m$ scales only as $u^{1/3}$, doubling flow rate boosts $k_m$ by merely $2^{1/3} \approx 1.26\times$, whereas cutting immobilized ligand density $R_{\max}$ fourfold cuts $\text{MTL}_0$ directly by $4\times$. Lowering $R_{\max}$ is therefore the primary experimental lever for eliminating rebinding.

### 2.3 Kinetic vs. Equilibrium $K_D$ Reconciliation and Two-State Induced Fit

Every global 1:1 SPR kinetic fit must be checked against steady-state plateau responses $R_{\text{eq}}(C)$ fitted to the Langmuir isotherm. Agreement within a factor of $2$ between $K_{D,\text{kin}} = k_{\text{off}}/k_{\text{on}}$ and $K_{D,\text{eq}}$ supports a simple 1:1 mechanism. By contrast, consider a two-state conformational induced-fit mechanism:

$$R + L \underset{k_{\text{off},1}}{\overset{k_{\text{on},1}}{\rightleftharpoons}} RL \underset{k_{-2}}{\overset{k_2}{\rightleftharpoons}} RL^*.$$

At true thermodynamic equilibrium, setting both step fluxes to zero gives $[RL] = \frac{[R][L]}{K_{D,1}}$ and $[RL^*] = \frac{k_2}{k_{-2}}[RL]$, so total bound complex $[RL] + [RL^*] = \frac{[R][L]}{K_{D,1}}\left(1 + \frac{k_2}{k_{-2}}\right)$. The overall equilibrium dissociation constant is therefore strictly tighter than the initial encounter complex:

$$K_{D,\text{eq}} = \frac{K_{D,1}}{1 + k_2 / k_{-2}} = \frac{k_{\text{off},1}}{k_{\text{on},1}}\cdot\frac{k_{-2}}{k_2 + k_{-2}} < K_{D,1}.$$

Fitting a naive 1:1 model to an induced-fit sensorgram produces systematic residuals, injection-time-dependent dissociation rates (longer contact times populate more $RL^*$ and dissociate more slowly), and $>2\times$ divergence between $K_{D,\text{kin}}$ and $K_{D,\text{eq}}$.

## 3. Quantitative Scaling and Regime Comparison

The table below contrasts SPR binding regimes across transport ratios and mechanistic complexity (assuming $k_{\text{on}} = 4.0 \times 10^5\text{ M}^{-1}\text{s}^{-1}$, $k_{\text{off}} = 2.0 \times 10^{-3}\text{ s}^{-1}$, $K_D = 5.0\text{ nM}$).

| SPR experimental regime | $\text{MTL}_0 = k_{\text{on}} R_{\max}/k_m$ | Apparent $k_{\text{off,app}} / k_{\text{off}}$ near $R \to 0$ | Sensorgram shape | Flow-rate test ($u \to 8u$, $k_m \to 2k_m$) | $K_{D,\text{kin}} / K_{D,\text{eq}}$ check | Diagnostic action |
| --- | ---: | ---: | --- | --- | ---: | --- |
| Intrinsic kinetic control | $\le 0.10$ | $0.91\text{–}1.00$ | Clean single exponential | Invariant sensorgrams | $0.5\text{–}2.0$ | Accept 1:1 global kinetic parameters |
| Moderate transport bias | $0.50\text{–}1.50$ | $0.40\text{–}0.67$ | Slightly flattened association | Faster rates at higher $u$ | $\approx 1.0$ (bias cancels) | Lower $R_{\max}$ $5\text{–}10\times$; raise flow rate |
| Severe mass-transport limit | $\ge 5.0$ | $\le 0.17$ | Linear ramp association; biphasic tail | Rates double as $k_m$ doubles | Unreliable kinetic fit | Redesign low-$R_{\max}$ chip or add soluble competitor in washout |
| Two-state induced fit | $\le 0.10$ | Biphasic decay | Contact-time-dependent washout | Flow-rate invariant | $>2\times$ divergence | Vary injection duration; fit two-state model |
| Slow-off floor ($\tau > 10^4\text{ s}$) | $\le 0.10$ | Accurate only if $t_{\text{diss}}$ long | $<5\%$ decay in $500\text{ s}$ | Flow-rate invariant | $K_{D,\text{eq}}$ not reached | Extend washout $>1\text{ h}$ or use kinetic titration / ITC |

## 4. Worked Example: Synthetic SPR Sensorgram and Transport Check

A synthetic small molecule binds an immobilized kinase domain ($R_{\max} = 40.0\text{ RU}$) with intrinsic association rate $k_{\text{on}} = 4.00 \times 10^5\text{ M}^{-1}\text{s}^{-1}$ and dissociation rate $k_{\text{off}} = 2.00 \times 10^{-3}\text{ s}^{-1}$:
1. **Thermodynamic $K_D$, residence time, and dissociation half-life:**
   $$K_D = \frac{2.00 \times 10^{-3}\text{ s}^{-1}}{4.00 \times 10^5\text{ M}^{-1}\text{s}^{-1}} = 5.00 \times 10^{-9}\text{ M} = 5.00\text{ nM}, \qquad \tau = \frac{1}{2.00 \times 10^{-3}} = 500\text{ s}, \qquad t_{1/2,\text{diss}} = 346.6\text{ s}.$$
2. **Observed association rate and equilibrium fraction at $C = 25.0\text{ nM}$:**
   $$k_{\text{obs}} = (4.00 \times 10^5)(2.50 \times 10^{-8}) + 2.00 \times 10^{-3} = 0.0100 + 0.0020 = 0.0120\text{ s}^{-1},$$
   with steady-state plateau $R_{\text{eq}} = 40.0 \times \frac{25.0}{5.00 + 25.0} = 33.33\text{ RU}$ ($83.3\%$ saturation).
3. **Mass-transport ratio check:** With $k_m = 2.00 \times 10^8\text{ RU}\cdot\text{M}^{-1}\cdot\text{s}^{-1}$,
   $$\text{MTL}_0 = \frac{k_{\text{on}}\,R_{\max}}{k_m} = \frac{4.00 \times 10^5 \times 40.0}{2.00 \times 10^8} = 0.080 \ll 1,$$
   confirming negligible mass-transport distortion ($k_{\text{off,app}} / k_{\text{off}} = 1 / 1.08 = 0.926$ even at empty surface). If the surface had been over-immobilized at $R_{\max} = 1{,}000\text{ RU}$, $\text{MTL}_0$ would jump to $2.00$, suppressing apparent dissociation near empty surfaces to $k_{\text{off,app}} = 2.00 \times 10^{-3} / (1 + 2.00) = 6.67 \times 10^{-4}\text{ s}^{-1}$ and falsely tripling apparent residence time from $500\text{ s}$ to $1{,}500\text{ s}$.

## 5. Model Breakdown and Experimental Confounders

1. **Surface immobilization heterogeneity:** Random amine coupling attaches protein lysine residues in multiple orientations, creating a distribution of obstructed and unobstructed sites that mimics two-state kinetics even for simple 1:1 ligands. Site-directed capture (e.g., AviTag–streptavidin or His-tag capture) restores homogeneous surface kinetics.
2. **Bulk refractive-index DMSO mismatch and excluded-volume effect:** Because $1\%$ DMSO shifts bulk SPR signal by $\sim 1{,}200\text{ RU}$ while a small molecule ($400\text{ Da}$) bound to a $40\text{ kDa}$ target generates only $10\text{–}40\text{ RU}$, even a $0.05\%$ solvent mismatch overwhelms binding unless double-referenced (subtracting both an unmodified reference channel and buffer-blank injections) and solvent-corrected.
3. **Analyte aggregation or bivalent avidity:** Self-associated analyte dimers or bivalent antibodies bridge two adjacent immobilized targets, creating artificially slow macroscopic $k_{\text{off}}$ that disappears when assay orientation is inverted (immobilizing the bivalent species and flowing monovalent target).
4. **Censored slow-off precision limit:** When $k_{\text{off}} t_{\text{diss}} < 0.05$ (less than $5\%$ signal decay over the observation window), baseline drift and $k_{\text{off}}$ become practically non-identifiable; instruments should never claim picomolar $K_D$ from a $300\text{ s}$ flat line without extended washout or orthogonal competition validation.

## 6. Model Assumptions and Scope Boundaries

Single-exponential 1:1 SPR analysis assumes homogeneous surface orientation, complete surface regeneration without target denaturation, negligible nonspecific dextran-matrix partitioning, and constant bulk concentration under laminar flow. Biophysical residence times measured in simplified buffer do not incorporate cellular protein turnover, intracellular partitioning, or whole-organism clearance. All numerical constants are synthetic educational models and strictly exclude clinical trials, regulatory submissions, prescribing, medical advice, commercialization, and human dosing claims.
