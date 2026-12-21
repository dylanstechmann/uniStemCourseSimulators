# Chromatography Thermodynamics & Plate Theory: Langmuir Isotherms and Van Deemter Dispersion

**Course:** Biotherapeutic Manufacturing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or operational purification claims.

## 1. Single-Component and Competitive Langmuir Adsorption

Preparative bioprocess chromatography (affinity capture, ion-exchange, and hydrophobic-interaction polishing) operates in nonlinear overload regimes where stationary-phase binding sites saturate. The Langmuir isotherm relates equilibrium bound concentration $q$ [$\text{g/L}$ resin] to mobile-phase concentration $C$ [$\text{g/L}$]:

$$q(C) = \frac{q_{\max}\,K_L\,C}{1 + K_L\,C}.$$

Here $q_{\max}$ is maximum monolayer binding capacity and $K_L$ [$\text{L/g}$] is the adsorption affinity constant. In the dilute Henry limit ($K_L C \ll 1$), $q \approx (q_{\max} K_L) C$; at high feed load ($K_L C \gg 1$), $q \to q_{\max}$. When $m$ solutes compete for the same ligand pool (such as monoclonal antibody monomer and product-related aggregates), competitive Langmuir coupling suppresses individual uptake:

$$q_i(C_1, \dots, C_m) = \frac{q_{\max,i}\,K_{L,i}\,C_i}{1 + \sum_{j=1}^m K_{L,j}\,C_j}.$$

Because a concave-downward ($dq/dC$ decreasing) favorable isotherm propagates high-concentration waves faster than low-concentration waves, frontal loading develops a self-sharpening **shock front**, whereas desorption develops a **diffuse tail**.

## 2. Van Deemter Plate Height and Optimal Velocity

Finite mass transfer and axial dispersion broaden chromatographic bands. The Van Deemter equation expresses height equivalent to a theoretical plate $H$ (HETP, in $\text{cm}$) as a function of linear velocity $u$ [$\text{cm/h}$]:

$$H(u) = A + \frac{B}{u} + C\,u,$$

where $A$ represents eddy dispersion across packed-bed channels, $B/u$ represents longitudinal molecular diffusion, and $C u$ represents mobile/stationary mass-transfer resistance (which dominates for slowly diffusing macromolecules such as $150\text{ kDa}$ antibodies). Minimizing $H(u)$ with $dH/du = 0$ yields the optimal velocity $u_{\text{opt}}$, minimum plate height $H_{\min}$, and column plate count $N$ for bed height $L$:

$$u_{\text{opt}} = \sqrt{\frac{B}{C}}, \qquad H_{\min} = A + 2\sqrt{B C}, \qquad N = \frac{L}{H}.$$

## 3. Purnell Chromatographic Resolution

When separating two closely eluting species with selectivity $\alpha = k'_2 / k'_1 > 1$ and retention factor $k'_2$, resolution $R_s$ improves with $\sqrt{N}$:

$$R_s = \frac{\sqrt{N}}{4}\,\left(\frac{\alpha - 1}{\alpha}\right)\,\left(\frac{k'_2}{1 + k'_2}\right).$$

## 4. First-Principles Derivation: Langmuir Kinetics, Equilibrium-Dispersive Wave PDE, Van Deemter Minimum, and Resolution

### 4.1 Kinetic Langmuir Derivation and Equilibrium-Dispersive Column PDE

Suppose a resin contains a fixed volumetric density of uniform, independent binding sites with maximum monolayer capacity $q_{\max}$. Reversible binding between mobile-phase protein $C$ and unoccupied sites $(q_{\max} - q)$ obeys elementary mass-action kinetics with association rate $k_a$ and dissociation rate $k_d$:

$$\frac{dq}{dt} = k_a\,C\,(q_{\max} - q) - k_d\,q.$$

At equilibrium ($dq/dt = 0$), defining affinity constant $K_L \equiv k_a / k_d = \exp(-\Delta G^\circ_{\text{ads}} / R T)$ gives $q = q_{\max} K_L C / (1 + K_L C)$. Extending to $m$ competing solutes sharing the free-site pool $\theta_{\text{free}} = 1 - \sum_{j=1}^m (q_j / q_{\max,j})$ yields $q_i / q_{\max,i} = K_{L,i} C_i\,\theta_{\text{free}}$, which sums to $\theta_{\text{free}} = \left(1 + \sum_j K_{L,j} C_j\right)^{-1}$ and proves the competitive Langmuir equation.

Now write a differential solute mass balance across an axial slice $[z, z + dz]$ of a packed column with interstitial void fraction $\varepsilon$, superficial velocity $u_s$ (interstitial velocity $u = u_s/\varepsilon$), and axial dispersion coefficient $D_{\text{ax}}$. Using bed-volume-normalized bound concentration $q$ [g bound per L total column volume; note that solid-volume convention $q_s$ writes $q = (1 - \varepsilon)q_s$]:

$$\varepsilon\,\frac{\partial C}{\partial t} + \frac{\partial q}{\partial t} + u_s\,\frac{\partial C}{\partial z} = \varepsilon\,D_{\text{ax}}\,\frac{\partial^2 C}{\partial z^2}.$$

In the ideal local-equilibrium limit ($D_{\text{ax}} \to 0$, $q = q(C)$), applying the chain rule $\partial_t q = q'(C)\,\partial_t C$ transforms the conservation law into a quasilinear hyperbolic wave equation:

$$\left[\varepsilon + q'(C)\right]\frac{\partial C}{\partial t} + u_s\,\frac{\partial C}{\partial z} = 0 \implies u_{\text{wave}}(C) = \left.\frac{dz}{dt}\right|_C = \frac{u_s}{\varepsilon + q'(C)}.$$

For the favorable Langmuir isotherm, $q'(C) = \frac{q_{\max} K_L}{(1 + K_L C)^2}$ is strictly decreasing ($q''(C) < 0$), so high concentrations travel **faster** than low concentrations. During step loading ($0 \to C_0$), high-concentration fluid overtakes the leading edge and collapses into a self-sharpening **shock wave** governed by the Rankine–Hugoniot jump balance across the discontinuity:

$$u_{\text{shock}} = \frac{u_s\,(C_0 - 0)}{\varepsilon(C_0 - 0) + \left(q(C_0) - 0\right)} = \frac{u_s}{\varepsilon + q(C_0)/C_0}.$$

Conversely, during step desorption ($C_0 \to 0$), the low-concentration tail creeps at the slower Henry velocity $u_{\text{wave}}(0) = u_s / (\varepsilon + q_{\max} K_L)$, stretching elution into a broad diffuse tail.

### 4.2 Variance-Additivity Derivation and Minimization of the Van Deemter Equation

In linear dilute elution ($q = K_H C$, retention factor $k' = K_H / \varepsilon$), an impulse band travels down column length $L$ with Gaussian spatial variance $\sigma_z^2$. Defining plate height $H \equiv \sigma_z^2 / L$, statistical independence of three broadening mechanisms makes spatial variances strictly additive:
1. **Eddy multipath dispersion ($\sigma_A^2$):** Random flow splits around packed beads of diameter $d_p$ generate variance proportional to traveled distance and particle size ($\sigma_A^2 = 2\lambda d_p L \implies H_A = A = 2\lambda d_p$), independent of velocity.
2. **Longitudinal molecular diffusion ($\sigma_B^2$):** Axial Brownian spreading over mobile-phase transit time $t_m = L/u$ adds $\sigma_B^2 = 2\gamma D_m t_m = (2\gamma D_m / u)\,L$, giving $H_B = B/u$ where $\gamma$ is tortuosity.
3. **Finite interphase mass-transfer lag ($\sigma_C^2$):** Slow radial pore diffusion across bead radius $d_p/2$ (effective pore diffusivity $D_p$) lags local equilibrium by characteristic time $\tau_{\text{mt}} \propto d_p^2 / D_p$, creating variance proportional to $u^2 \tau_{\text{mt}} t_m \propto (d_p^2 / D_p) u L$:
   $$H(u) = A + \frac{B}{u} + C\,u, \qquad C \propto \frac{k'}{(1 + k')^2}\,\frac{d_p^2}{D_p}.$$

Applying first- and second-derivative calculus with respect to positive velocity $u > 0$:

$$\frac{dH}{du} = -\frac{B}{u^2} + C = 0 \implies u_{\text{opt}} = \sqrt{\frac{B}{C}}, \qquad \frac{d^2 H}{du^2} = \frac{2B}{u^3} > 0.$$

Strict positivity of $d^2 H / du^2$ confirms a unique global minimum $H_{\min} = A + \frac{B}{\sqrt{B/C}} + C\sqrt{B/C} = A + 2\sqrt{BC}$. Because $150\text{ kDa}$ monoclonal antibodies have tiny molecular diffusivity ($D_m \sim 4 \times 10^{-11}\text{ m}^2/\text{s}$, $100\times$ smaller than small molecules), $C$ is large while $B$ is tiny; preparative runs therefore operate in the mass-transfer-limited regime $u \gg u_{\text{opt}}$ where $H \approx A + Cu \propto d_p^2 u / D_p$.

### 4.3 Derivation of Purnell Chromatographic Resolution

For two Gaussian peaks eluting at retention times $t_{R,1} = t_0(1 + k'_1)$ and $t_{R,2} = t_0(1 + k'_2)$ with baseline widths $w_i = 4\sigma_{t,i} = 4 t_{R,i}/\sqrt{N}$, resolution $R_s \equiv \frac{t_{R,2} - t_{R,1}}{(w_1 + w_2)/2}$ for closely spaced peaks ($w_1 \approx w_2 \approx 4 t_{R,2}/\sqrt{N}$) simplifies algebraically:

$$R_s = \frac{t_0(k'_2 - k'_1)}{4\,t_0(1 + k'_2)/\sqrt{N}} = \frac{\sqrt{N}}{4}\left(\frac{k'_2 - k'_1}{k'_2}\right)\left(\frac{k'_2}{1 + k'_2}\right) = \frac{\sqrt{N}}{4}\left(\frac{\alpha - 1}{\alpha}\right)\left(\frac{k'_2}{1 + k'_2}\right).$$

Because $R_s$ grows only as $\sqrt{N} = \sqrt{L/H}$, doubling column length raises resolution by just $41\%$ while doubling pressure drop and run time; tuning buffer pH or salt to increase selectivity $\alpha$ from $1.05$ to $1.15$ nearly **triples** resolution without enlarging the column.

## 5. Worked Example: Synthetic Affinity Resin Equilibrium and Dispersion

Consider a synthetic affinity resin with bed-volume capacity $q_{\max} = 90.0\text{ g/L}$, $K_L = 0.500\text{ L/g}$, interstitial porosity $\varepsilon = 0.36$, bed height $L = 20.0\text{ cm}$, and Van Deemter parameters $A = 0.025\text{ cm}$, $B = 1.60\text{ cm}^2/\text{h}$, and $C = 0.0025\text{ h}$:

1. **Single-component capacity and shock speed at $C = 3.00\text{ g/L}$:** $q = \frac{90.0 \times 0.500 \times 3.00}{1 + 0.500 \times 3.00} = \frac{135.0}{2.50} = 54.00\text{ g/L}$ ($q/C = 18.0$). At $u_s = 180\text{ cm/h}$, the loading shock advances at $u_{\text{shock}} = \frac{180}{0.36 + 18.0} = 9.80\text{ cm/h}$, whereas the dilute elution tail ($q'(0) = 45.0$) moves at only $3.97\text{ cm/h}$ ($2.47\times$ slower).
2. **Competitive displacement:** If a competing impurity at $C_2 = 1.00\text{ g/L}$ ($K_{L,2} = 0.900\text{ L/g}$) co-adsorbs, the denominator rises to $2.50 + 0.900 = 3.40$, dropping $q_1$ to $135.0/3.40 = 39.71\text{ g/L}$.
3. **Van Deemter optimum:** $u_{\text{opt}} = \sqrt{1.60 / 0.0025} = 25.30\text{ cm/h}$, giving $H_{\min} = 0.025 + 2\sqrt{0.0040} = 0.1515\text{ cm}$ ($1.515\text{ mm}$) and $N = 20.0 / 0.1515 = 132.0$ plates.

## 6. Quantitative Scaling & Regime Comparison Table

| Chromatographic Regime | Controlling Parameter / Criterion | Exact Scaling Law | Separation Consequence |
| --- | --- | --- | --- |
| Dilute linear Henry | $K_L C \ll 1$ | $q \approx (q_{\max} K_L) C$, symmetric peaks | Analytical SEC/IEX; peak retention independent of load |
| Nonlinear Langmuir overload | $K_L C \gtrsim 1$, $q''(C) < 0$ | $u_{\text{shock}} = \frac{u_s}{\varepsilon + q(C_0)/C_0}$ | Sharp loading front; diffuse trailing elution tail |
| Competitive multi-species | $\sum_j K_{L,j} C_j \gtrsim 1$ | $q_i \propto (1 + \sum_j K_{L,j} C_j)^{-1}$ | Stronger-binding aggregates displace monomer ("roll-up") |
| Longitudinal diffusion ($B$) | Very low velocity ($u \ll u_{\text{opt}}$) | $H \approx B/u \propto D_m / u$ | Negligible for $150\text{ kDa}$ mAbs at practical flow rates |
| Mass-transfer limited ($C$) | Preparative $u \gg u_{\text{opt}}$ | $H \approx A + C u \propto d_p^2 u / D_p$ | Smaller beads sharpen bands but inflate $\Delta P \propto d_p^{-2}$ |
| Selectivity vs. efficiency | Purnell $R_s$ levers | $R_s \propto \sqrt{L/H}\cdot(\alpha - 1)/\alpha$ | Buffer-chemistry $\alpha$ tuning outperforms lengthening beds |

## 7. Model Breakdown & Process Confounders

Simple single-site Langmuir and Van Deemter plate models break down under four bioprocess confounders:
1. **Steric mass-action (SMA) salt-coupled ion exchange:** Charged proteins bind multiple ionic ligands simultaneously (characteristic charge $\nu_p \approx 4\text{–}10$) while sterically shielding adjacent ligands ($\sigma_{\text{steric}}$); binding affinity $K_{\text{eff}} \propto C_{\text{salt}}^{-\nu_p}$ depends nonlinearly on mobile-phase conductivity, which single-parameter $K_L$ cannot capture during salt gradients.
2. **Bead-size exclusion and pore hindrance:** Large aggregates ($\ge 300\text{ kDa}$) and viral particles experience restricted steric access into narrow resin pores, reducing accessible capacity $q_{\max,\text{agg}}$ and effective pore diffusivity $D_{p,\text{agg}}$ relative to monomer.
3. **Column packing asymmetry and wall channeling:** Non-uniform bed compression, header distribution dead zones, and resin fines create skewed asymmetric peaks (tailing factor $A_s \neq 1$) whose empirical plate count $N$ degrades far below ideal Van Deemter predictions.
4. **Non-operational scope boundaries:** All resin capacities, affinity constants, and plate heights are synthetic pedagogical models; no commercial resin qualification, lifetime validation, or regulatory CMC filing claims are implied.
