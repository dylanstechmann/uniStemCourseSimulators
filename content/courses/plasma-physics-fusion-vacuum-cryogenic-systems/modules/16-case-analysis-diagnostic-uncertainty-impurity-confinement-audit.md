# Case Analysis: Diagnostic Uncertainty, Impurity Dilution vs. Confinement Loss & Operational/Safety Scope Boundaries

## Learning aims

During a burning-plasma tokamak shot, suppose the automated feedback heating controller suddenly commands an extra **$+42.6\ \mathrm{MW}$ of auxiliary heating power**—pushing $P_{\mathrm{aux}}$ from nominal `R_TOK_1` baseline $33.44\ \mathrm{MW}$ up to **$76.03\ \mathrm{MW}$** solely to hold core stored thermal energy $W_{\mathrm{th}} = 171.84\ \mathrm{MJ}$ ($n_{20} = 1.80$, $T = 14.0\ \mathrm{keV}$) constant! An inexperienced analyst inspecting only the scalar heating trace $P_{\mathrm{aux}}(t)$ faces an acute diagnostic trap: **two physically opposite machine failures explain that exact $+42.6\ \mathrm{MW}$ surge identically!** Under **Model M1 (Core Energy-Confinement Degradation)**, the plasma stays completely clean ($Z_{\mathrm{eff}} = 1.50$) while a resistive tearing island or turbulence transition degrades $\tau_E$ from $1.18\ \mathrm{s}$ down to $0.9130\ \mathrm{s}$, dumping $+42.6\ \mathrm{MW}$ of extra conductive exhaust directly onto the divertor tiles ($q_{\mathrm{div}}$ jumps $+29.3\%$!). Under **Model M2 (Low-$Z$ Impurity Influx & Fuel Dilution)**, core confinement stays perfectly healthy ($\tau_E = 1.18\ \mathrm{s}$) while wall contamination lifts $Z_{\mathrm{eff}}$ from $1.50$ to $2.20$, slashing D–T fusion power by $-28.7\%$ ($629.95 \to 449.21\ \mathrm{MW}$) and boosting bremsstrahlung by $+46.7\%$! Acting on the wrong diagnosis wastes months fixing the wrong subsystem! This capstone case formalizes **sensitivity Jacobian rank deficiency**, computes exact **discrimination Signal-to-Noise Ratios ($\mathrm{SNR}_{\mathrm{disc}}$)** for orthogonal $14.1\ \mathrm{MeV}$ neutron and bremsstrahlung diagnostics, bounds safe operating margins prior to diagnostic resolution, and performs a rigorous **non-operational safety and scope audit**.

## Structural degeneracy of scalar auxiliary heating power ($P_{\mathrm{aux}}$)

Calibrate both competing physical hypotheses identically to the `R_TOK_1` plasma geometry ($V_p = 141.87\ \mathrm{m^3}$, $n_{20} = 1.80$, $T = 14.0\ \mathrm{keV}$, $W_{\mathrm{th}} = 171.84\ \mathrm{MJ}$, $A_{\mathrm{div}} = 12.0\ \mathrm{m^2}$, $f_{\mathrm{rad,div}} = 0.60$) during the observed $P_{\mathrm{aux}} = 76.03\ \mathrm{MW}$ upset:

| Diagnostic observable | Nominal `R_TOK_1` | **Model M1** ($\tau_E$ loss, clean $Z_{\mathrm{eff}}=1.50$) | **Model M2** (Impurity $Z_{\mathrm{eff}}=2.20$, healthy $\tau_E=1.18\ \mathrm{s}$) | Separates M1 vs. M2? |
|---|---:|---:|---:|---|
| Auxiliary heating $P_{\mathrm{aux}}$ ($\mathrm{MW}$) | $33.44$ | **$76.03$** | **$76.03$** | **No** ($\Delta = 0$, degenerate!) |
| Energy confinement time $\tau_E$ ($\mathrm{s}$) | $1.180$ | $0.9130$ | $1.180$ | Latent unknown |
| Effective charge $Z_{\mathrm{eff}}$ | $1.50$ | $1.50$ | $2.20$ | Latent unknown |
| $14.1\ \mathrm{MeV}$ fusion power $P_{\mathrm{fus}}$ ($\mathrm{MW}$) | $629.95$ | **$629.95$** | **$449.21$** | **Yes** ($\Delta = 180.74\ \mathrm{MW}$!) |
| Bremsstrahlung loss $P_{\mathrm{Br}}$ ($\mathrm{MW}$) | $13.80$ | **$13.80$** | **$20.24$** | **Yes** ($\Delta = 6.44\ \mathrm{MW}$!) |
| Divertor heat flux $q_{\mathrm{div}}$ ($\mathrm{MW/m^2}$) | $4.854$ | **$6.274$** | **$4.854$** | **Yes** (M1 hits divertor harder!) |
| Burning plasma gain $Q_{\mathrm{fus}}$ | $18.84$ | **$8.285$** | **$5.908$** | **Yes** (M2 wrecks plant $Q$!) |

Inspect the engineering danger of confusing M1 and M2! If you misdiagnose M1 as M2 and spend downtime re-baking the vacuum vessel, the resistive $2/1$ tearing island continues hammering your divertor at $q_{\mathrm{div}} = 6.274\ \mathrm{MW/m^2}$; conversely, if you misdiagnose M2 as M1 and tweak magnetic shaping to chase confinement while wall impurities keep pouring in, fusion power stays stuck $-28.7\%$ lower at $449.2\ \mathrm{MW}$ ($Q = 5.91$, $f_{\mathrm{recirc}} = 73.5\%$)!

## Derivation: sensitivity Jacobian rank deficiency and orthogonal diagnostic SNR

Let the unknown plasma fault state vector be $\boldsymbol{\theta} = (\tau_E, Z_{\mathrm{eff}})^T$ ($p = 2$ unknowns). Local **structural identifiability** requires the $m \times 2$ sensitivity Jacobian matrix $J_{ij} = \partial y_i / \partial \theta_j$ of the observed diagnostic vector $\mathbf{y} = (y_1, \dots, y_m)^T$ to have **full column rank** ($\operatorname{rank}(\mathbf{J}) = 2$).

### 1. Proof of rank deficiency from scalar $P_{\mathrm{aux}}$ alone ($m = 1$)

With only a single observable $y_1 = P_{\mathrm{aux}}(\tau_E, Z_{\mathrm{eff}}) = W_{\mathrm{th}}/\tau_E + P_{\mathrm{Br}}(Z_{\mathrm{eff}}) - 0.20\,P_{\mathrm{fus}}(Z_{\mathrm{eff}})$, the sensitivity Jacobian is a $1 \times 2$ row vector:

$$
\mathbf{J}_1 = \begin{bmatrix} -\dfrac{W_{\mathrm{th}}}{\tau_E^2} & \dfrac{\partial P_{\mathrm{Br}}}{\partial Z_{\mathrm{eff}}} - 0.20\,\dfrac{\partial P_{\mathrm{fus}}}{\partial Z_{\mathrm{eff}}} \end{bmatrix}, \qquad \operatorname{rank}(\mathbf{J}_1) = 1 < 2.
$$

Because $1 < 2$, $\mathbf{J}_1$ possesses a continuous 1D null-space contour along $dP_{\mathrm{aux}} = 0$: **infinitely many combinations of $(\tau_E, Z_{\mathrm{eff}})$ produce the exact same $P_{\mathrm{aux}} = 76.03\ \mathrm{MW}$!** Repeating steady-state shots or reducing RF power-meter noise never fixes structural rank deficiency—you MUST add an **orthogonal diagnostic channel** whose row in $\mathbf{J}$ is linearly independent of $\mathbf{J}_1$!

### 2. Lifting Jacobian rank to 2 with orthogonal neutron or bremsstrahlung diagnostics

Add either a **$14.1\ \mathrm{MeV}$ D–T neutron flux monitor** measuring $y_2 = P_{\mathrm{fus}}(Z_{\mathrm{eff}})$ (completely independent of $\tau_E$ at fixed $n_e, T$, so $\partial P_{\mathrm{fus}}/\partial \tau_E = 0$!) OR **visible/soft-X-ray bremsstrahlung spectroscopy** measuring $y_2 = P_{\mathrm{Br}}(Z_{\mathrm{eff}})$ (also zero sensitivity to $\tau_E$ at fixed $n_e, T$!). The augmented $2 \times 2$ Jacobian becomes upper triangular with strictly nonzero determinant:

$$
\mathbf{J}_2 = \begin{bmatrix} -\dfrac{W_{\mathrm{th}}}{\tau_E^2} & \dfrac{\partial P_{\mathrm{aux}}}{\partial Z_{\mathrm{eff}}} \\[6pt] 0 & \dfrac{\partial y_2}{\partial Z_{\mathrm{eff}}} \end{bmatrix}, \qquad \det(\mathbf{J}_2) = -\frac{W_{\mathrm{th}}}{\tau_E^2}\,\frac{\partial y_2}{\partial Z_{\mathrm{eff}}} \neq 0 \quad \implies \quad \operatorname{rank}(\mathbf{J}_2) = 2!
$$

### 3. Practical identifiability via discrimination Signal-to-Noise Ratio ($\mathrm{SNR}_{\mathrm{disc}}$)

Even when structural rank equals $2$, noisy detectors can still blur M1 and M2 together in practice. For diagnostic channel $y$ carrying standard calibration uncertainty $\sigma_y$, practical hypothesis separation demands exceeding the $3\sigma$ engineering decision bar:

$$
\mathrm{SNR}_{\mathrm{disc}}(y) = \frac{\left|y_{\mathrm{M2}} - y_{\mathrm{M1}}\right|}{\sigma_y} \ge 3.0.
$$

## Fully worked example

Execute the complete identifiability, diagnostic-SNR, and conservative-bounding audit on the `R_TOK_1` $P_{\mathrm{aux}} = 76.03\ \mathrm{MW}$ upset ($W_{\mathrm{th}} = 171.84\ \mathrm{MJ}$, nominal $P_{\mathrm{fus},0} = 629.95\ \mathrm{MW}$, $P_{\alpha,0} = 125.99\ \mathrm{MW}$, $P_{\mathrm{Br},0} = 13.80\ \mathrm{MW}$, $A_{\mathrm{div}} = 12.0\ \mathrm{m^2}$, $f_{\mathrm{rad,div}} = 0.60$).

1. **Deriving Model M1's degraded confinement time $\tau_{E,\mathrm{M1}}$ at clean $Z_{\mathrm{eff}} = 1.50$:**
   - Solving $P_{\mathrm{aux}} = P_{\mathrm{trans,M1}} + P_{\mathrm{Br},0} - P_{\alpha,0}$ for transport power gives

$$
P_{\mathrm{trans,M1}} = 76.032 + 125.990 - 13.802 = 188.22\ \mathrm{MW}.
$$

   - Corresponding degraded energy confinement time and divertor heat flux:

$$
\tau_{E,\mathrm{M1}} = \frac{W_{\mathrm{th}}}{P_{\mathrm{trans,M1}}} = \frac{171.844}{188.220} = 0.9130\ \mathrm{s}\ (-22.6\%\text{ drop}), \qquad q_{\mathrm{div,M1}} = \frac{0.40 \times 188.22}{12.0} = 6.274\ \mathrm{MW/m^2}.
$$

   *(Check variant: if a milder upset lifted $P_{\mathrm{aux}}$ only to $60.00\ \mathrm{MW}$ at clean $Z_{\mathrm{eff}} = 1.50$, then $P_{\mathrm{trans}} = 60.00 + 125.99 - 13.80 = 172.19\ \mathrm{MW}$, giving $\tau_E = 171.844 / 172.188 = 0.9980\ \mathrm{s}$.)*

2. **Orthogonal $14.1\ \mathrm{MeV}$ neutron-monitor discrimination SNR ($\sigma_N = 25.0\ \mathrm{MW}$):**
   - Model M1 predicts $P_{\mathrm{fus,M1}} = 629.95\ \mathrm{MW}$; Model M2 ($Z_{\mathrm{eff}} = 2.20$) predicts $P_{\mathrm{fus,M2}} = 449.21\ \mathrm{MW}$.

$$
\mathrm{SNR}_{\mathrm{neutron}} = \frac{|629.95 - 449.21|}{25.0} = \frac{180.74}{25.0} = 7.230\sigma \gg 3.0\sigma!
$$

   A calibrated $14.1\ \mathrm{MeV}$ neutron flux monitor resolves M1 versus M2 decisively in a single shot!

3. **Orthogonal visible/soft-X-ray bremsstrahlung discrimination SNR ($\sigma_{\mathrm{Br}} = 1.20\ \mathrm{MW}$):**
   - Model M1 predicts $P_{\mathrm{Br,M1}} = 13.802\ \mathrm{MW}$; Model M2 predicts $P_{\mathrm{Br,M2}} = 20.244\ \mathrm{MW}$.

$$
\mathrm{SNR}_{\mathrm{Br}} = \frac{|20.244 - 13.802|}{1.20} = \frac{6.441}{1.20} = 5.368\sigma > 3.0\sigma!
$$

   Running BOTH orthogonal probes simultaneously not only resolves M1 versus M2 cleanly, it also catches **mixed third hypotheses**—such as high-$Z$ tungsten line radiation (where core $P_{\mathrm{rad}}$ explodes far above bremsstrahlung while $Z_{\mathrm{eff}}$ and neutron yield barely move, exactly as seen in Virtual Lab row `LB5`!) or simultaneous tearing-island confinement loss plus impurity influx!

4. **Conservative engineering bounds prior to diagnostic resolution:**
   Before orthogonal neutron and bremsstrahlung measurements settle the fault, an honest systems engineer must protect **worst-case envelopes across both hypotheses simultaneously**: budget divertor cooling for M1's higher thermal exhaust ($q_{\mathrm{div}} = 6.274\ \mathrm{MW/m^2}$) AND budget plant recirculating power margin for M2's harsher gain collapse ($Q_{\mathrm{fus}} = 5.908$, $f_{\mathrm{recirc}} = 73.5\%$), rather than optimistically cherry-picking whichever hypothesis yields the rosier margin!

## Decision discipline and non-operational safety & scope audit

Clearing $7.23\sigma$ on a neutron detector proves only that one simplified binary model beats its rival under the stated constant-$(n_e, T)$ assumption; real burning-plasma diagnostics must also check radial profile peaking (Thomson scattering), edge neutral recycling, Mirnov magnetic-coil tearing signatures, and vacuum RGA leak spectra (Modules 11 and 13) to avoid false attribution.

Conclude every plasma, magnetic-confinement, vacuum, and cryogenic engineering audit with a clear **non-operational safety and scope verification**: this entire course package (`plasma-physics-fusion-vacuum-cryogenic-systems`, `version: 0.2.0`) is a personal hobby and learning open-source STEM project developed with substantial AI assistance using exclusively unclassified `synthetic-original` models and datasets (`maturity: partial`, `review: unreviewed`, `mode: formative-only`). It contains **no nuclear or fusion reactor licensing (NRC or international regulatory basis), no tritium-handling or radiological-safety procedures, no weapons or proliferation content, no ASME BPVC pressure-vessel or vacuum-vessel mechanical certification or stamping, no high-voltage, RF-radiation, strong-magnetic-field, or liquid-cryogen oxygen-deficiency hazard (ODH)/quench-venting operational safety authorization, no Professional Engineer (PE) design stamp, no university academic credit, and no HR credentialing**.
