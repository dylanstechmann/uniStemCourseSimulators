# Biophysical Target Engagement: SPR Kinetics, Residence Time, and Mass-Transport Limits

**Course:** Drug Discovery and Translational Science (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical trial, regulatory approval, commercialization, or human dosing claims.

## 1. Reversible Bimolecular Binding and SPR Sensorgrams

Surface plasmon resonance (SPR) measures real-time mass accumulation of a flowing analyte ligand $L$ (concentration $C$) binding to an immobilized macromolecular target $R$ on a sensor chip without fluorescent labels. Under pseudo-first-order conditions where continuous flow holds bulk concentration $C$ constant, the 1:1 Langmuir binding rate equation in response units ($\text{RU}$) is

$$\frac{dR}{dt} = k_{\text{on}}\,C\,(R_{\max} - R) - k_{\text{off}}\,R,$$

where $k_{\text{on}}$ is the association rate constant ($\text{M}^{-1}\text{s}^{-1}$), $k_{\text{off}}$ is the dissociation rate constant ($\text{s}^{-1}$), and $R_{\max}$ is the surface binding capacity. Integrating from $R(0) = 0$ during the association phase yields

$$R(t) = R_{\text{eq}}\left(1 - e^{-k_{\text{obs}} t}\right), \qquad k_{\text{obs}} = k_{\text{on}} C + k_{\text{off}}, \qquad R_{\text{eq}} = \frac{R_{\max} C}{K_D + C}.$$

Switching the flow to analyte-free buffer ($C = 0$) initiates pure single-exponential dissociation:

$$R(t) = R_0\,e^{-k_{\text{off}}(t - t_0)}.$$

At equilibrium, setting $dR/dt = 0$ links kinetic rates to the thermodynamic dissociation constant $K_D$ and the drug–target residence time $\tau$:

$$K_D = \frac{k_{\text{off}}}{k_{\text{on}}} \quad [\text{M}], \qquad \tau = \frac{1}{k_{\text{off}}} \quad [\text{s}], \qquad t_{1/2,\text{diss}} = \frac{\ln 2}{k_{\text{off}}}.$$

Two compounds can exhibit identical equilibrium $K_D = 10\text{ nM}$ while possessing wildly different kinetics: a fast-on/fast-off binder ($k_{\text{on}} = 10^7\text{ M}^{-1}\text{s}^{-1}$, $k_{\text{off}} = 0.10\text{ s}^{-1}$, $\tau = 10\text{ s}$) versus a slow-off binder ($k_{\text{on}} = 10^5\text{ M}^{-1}\text{s}^{-1}$, $k_{\text{off}} = 10^{-3}\text{ s}^{-1}$, $\tau = 1000\text{ s}$).

## 2. Mass-Transport Limitation and Rebinding Artifacts

When immobilized receptor density $R_{\max}$ is too high or flow rate is too slow, ligand depletion in the unstirred boundary layer near the sensor surface violates the well-mixed assumption. Introducing a convective–diffusive mass-transport coefficient $k_m$ ($\text{RU}\cdot\text{M}^{-1}\cdot\text{s}^{-1}$) yields a two-compartment approximation for the surface concentration $C_s$:

$$k_m (C - C_s) = k_{\text{on}} C_s (R_{\max} - R) - k_{\text{off}} R.$$

The dimensionless Damköhler-like kinetic ratio comparing intrinsic binding flux to boundary-layer supply is

$$\text{MTL ratio} = \frac{k_{\text{on}}\,(R_{\max} - R)}{k_m}.$$

When $k_{\text{on}} R_{\max} \ll k_m$, surface concentration equals bulk concentration ($C_s \approx C$) and intrinsic kinetics are measured cleanly. When $k_{\text{on}} R_{\max} \gtrsim k_m$, dissociated ligand rebinds to neighboring vacant sites before diffusing into bulk flow, artificially depressing apparent $k_{\text{on}}$ and $k_{\text{off}}$ by the factor $(1 + k_{\text{on}}(R_{\max} - R)/k_m)^{-1}$. Crucially, while both apparent rates drop proportionally under weak mass transport, severe transport limitation distorts sensorgram curvature from exponential to linear association and biphasic dissociation. Lowering immobilization density $R_{\max}$ and increasing flow velocity $u$ (since $k_m \propto u^{1/3}$ in laminar slit flow) restores intrinsic kinetic control.

## 3. Kinetic vs. Equilibrium $K_D$ Reconciliation

Every global 1:1 SPR kinetic fit should be reconciled against steady-state plateau responses $R_{\text{eq}}(C)$ fitted to the Langmuir isotherm $R_{\text{eq}} = R_{\max} C / (K_{D,\text{eq}} + C)$. Agreement within a factor of $2$ between $K_{D,\text{kin}} = k_{\text{off}}/k_{\text{on}}$ and $K_{D,\text{eq}}$ supports a simple 1:1 mechanism, whereas divergence signals conformational induced fit ($E + L \rightleftharpoons EL \rightleftharpoons EL^*$), immobilized-protein heterogeneity, or non-specific chip matrix partitioning.

## 4. Worked Example: Synthetic SPR Sensorgram and Transport Check

A synthetic small molecule binds an immobilized kinase domain ($R_{\max} = 40.0\text{ RU}$) with intrinsic association rate $k_{\text{on}} = 4.00 \times 10^5\text{ M}^{-1}\text{s}^{-1}$ and dissociation rate $k_{\text{off}} = 2.00 \times 10^{-3}\text{ s}^{-1}$:
1. **Thermodynamic $K_D$ and residence time:**
   $$K_D = \frac{2.00 \times 10^{-3}\text{ s}^{-1}}{4.00 \times 10^5\text{ M}^{-1}\text{s}^{-1}} = 5.00 \times 10^{-9}\text{ M} = 5.00\text{ nM}, \qquad \tau = \frac{1}{2.00 \times 10^{-3}} = 500\text{ s}.$$
2. **Observed rate at $C = 25.0\text{ nM}$:**
   $$k_{\text{obs}} = (4.00 \times 10^5)(2.50 \times 10^{-8}) + 2.00 \times 10^{-3} = 0.0100 + 0.0020 = 0.0120\text{ s}^{-1}.$$
3. **Mass-transport ratio check:** With $k_m = 2.00 \times 10^8\text{ RU}\cdot\text{M}^{-1}\cdot\text{s}^{-1}$,
   $$\frac{k_{\text{on}} R_{\max}}{k_m} = \frac{4.00 \times 10^5 \times 40.0}{2.00 \times 10^8} = 0.080 \ll 1,$$
   confirming negligible mass-transport distortion. If the surface had been over-immobilized at $R_{\max} = 1{,}000\text{ RU}$, the ratio would jump to $2.00$, suppressing apparent dissociation by $1/(1 + 2.00) = 1/3$ near empty surfaces.

## 5. Model Assumptions and Scope Boundaries

Single-exponential SPR analysis assumes homogeneous covalent or capture immobilization, complete surface regeneration between cycles without target denaturation, and negligible bulk refractive-index DMSO mismatch after solvent correction. Biophysical residence times measured in simplified buffer do not account for cellular turnover, target resynthesis, or whole-body clearance. All numerical constants are synthetic and exclude clinical, regulatory, and dosing claims.
