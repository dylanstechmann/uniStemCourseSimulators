# Coupled Neutronic, Thermal, and Shielding Multi-Constraint Trade-Offs

**Course:** Nuclear Engineering: Neutron Transport & Reactor Physics (partial version 0.3.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, licensing, enrichment, or clinical claims.

## 1. Why Single-Domain Optimization Fails in Nuclear Systems

Every subsystem analyzed earlier—criticality buckling, xenon poisoning, decay heat, radiation shielding, pin conduction, and structural dpa—imposes competing physical demands on the same geometric and material variables. Optimizing one metric in isolation routinely drives another domain across its feasibility boundary:
1. **Core compactness vs. thermal and damage limits:** Reducing core radius $R$ and height $H$ shrinks shield mass and capital volume, yet at fixed thermal power $P_{\text{th}}$, shrinking volume $V$ increases power density $q''' = P_{\text{th}} / V$, raising peak linear heat rate $q'_{\text{max}}$, fuel centerline temperature $T_{\text{max}}$, equilibrium xenon burnout flux $\phi_0$, and annual structural $\text{dpa/yr}$.
2. **Reflector and moderator thickness vs. leakage and peaking:** Increasing reflector savings $\delta$ reduces bare critical mass and fast-neutron leakage into the vessel wall, yet over-flattening or thermal-flux peaking at the core–reflector interface can elevate peripheral pin power and local cladding heat flux.
3. **Shield density vs. secondary radiation and mass:** Adding high-$Z$ material lowers gamma transmission $B(\mu x)e^{-\mu x}$ exponentially, while adding mass and failing to slow fast neutrons unless coupled with low-$A$ hydrogenous or borated layers; conversely, hydrogenous capture emits secondary $2.2\text{ MeV}$ photons requiring downstream gamma attenuation.

## 2. Dimensionless and Algebraic Coupling Across Domains

Consider a simplified cylindrical thermal core of radius $R$ and height $H$ ($N_{\text{pins}}$ fuel pins of pellet radius $R_f$, total core thermal power $P_{\text{th}}$, average thermal flux $\bar{\phi}_{\text{th}} = \frac{P_{\text{th}}}{E_R\,\Sigma_f\,V_{\text{fuel}}}$). Changing core power $P_{\text{th}}$ or core geometry simultaneously shifts five coupled state indicators:
- **Criticality margin:** $k_{\text{eff}} = \frac{k_\infty}{1 + M^2 B_g^2(R, H)}$, requiring $k_{\text{eff}} \ge 1.000$ (or bounded excess margin) to sustain steady operation plus poison/temperature defects.
- **Equilibrium xenon reactivity defect:** $|\rho_{X,\infty}| = \frac{(\gamma_I + \gamma_X)\,\sigma_{a,X}\,\bar{\phi}_{\text{th}}}{\nu\,(\lambda_X + \sigma_{a,X}\,\bar{\phi}_{\text{th}})}$, rising monotonically toward the saturation ceiling as flux increases.
- **Peak fuel centerline temperature:** $T_{\text{max}} = T_c(0) + F_z\,\frac{P_{\text{th}}}{N_{\text{pins}} H}\,\mathcal{R}_{\text{pin}}$, where $\mathcal{R}_{\text{pin}}$ is total series radial resistance ($\text{m}\cdot\text{K/W}$).
- **Shield broad-beam gamma transmission:** $T_\gamma = B(\mu x_{\text{sh}})\,e^{-\mu x_{\text{sh}}}$, requiring shield thickness $x_{\text{sh}}$ sufficient to suppress ex-core gamma flux below target attenuation.
- **Structural fast-neutron damage rate:** $\dot{D}_{\text{dpa}} = \bar{\sigma}_D\,\bar{\phi}_{\text{fast}}$, scaling linearly with fast flux at the core shroud/vessel boundary.

Notice the exact sensitivity trade-off: doubling $P_{\text{th}}$ at fixed pin count $N_{\text{pins}}$ and fixed geometry doubles $q'_{\text{max}}$, doubles $\Delta T_{\text{pin}}$ and $\Delta T_{\text{core}}$, doubles $\dot{D}_{\text{dpa}}$, and pushes $|\rho_{X,\infty}|$ closer to saturation, while leaving geometric buckling $B_g^2$ unchanged (aside from negative Doppler/moderator temperature feedback!). Conversely, increasing $N_{\text{pins}}$ inside the same outer core radius lowers $q'$ per pin without hurting $\Delta T_{\text{pin}}$, at the cost of altering fuel-to-moderator ratio (shifting $f$ and $p$).

## 3. Worked Example: Coupled Five-Constraint Trade-Off Evaluation

Suppose a synthetic concept operates at $P_{\text{th}} = 300\text{ MW}$ with $N_{\text{pins}} = 2.00 \times 10^4$ pins of height $H = 3.00\text{ m}$ ($F_z = 1.40$), series pin resistance $\mathcal{R}_{\text{pin}} = 0.0360\text{ m}\cdot\text{K/W}$, midplane coolant temperature $T_c(0) = 580\text{ K}$, $\nu = 2.43$, $\gamma_I + \gamma_X = 0.0665$, $\lambda_X = 2.11 \times 10^{-5}\text{ s}^{-1}$, $\sigma_{a,X} = 2.60 \times 10^{-18}\text{ cm}^2$, average thermal flux $\bar{\phi}_{\text{th}} = 2.00 \times 10^{13}\text{ cm}^{-2}\cdot\text{s}^{-1}$, shield $\mu = 0.420\text{ cm}^{-1}$ of thickness $x_{\text{sh}} = 20.0\text{ cm}$ with buildup $B = 5.50$, and boundary fast flux $\phi_{\text{fast}} = 1.50 \times 10^{14}\text{ cm}^{-2}\cdot\text{s}^{-1}$ with $\bar{\sigma}_D = 8.00 \times 10^{-22}\text{ cm}^2$:

1. **Thermal pin peak temperature:**
   $$q'_{\text{avg}} = \frac{3.00 \times 10^8}{2.00 \times 10^4 \times 3.00} = 5000\text{ W/m}, \qquad q'_{\text{max}} = 1.40 \times 5000 = 7000\text{ W/m},$$
   $$T_{\text{max}} = 580 + 7000 \times 0.0360 = 580 + 252 = 832\text{ K}.$$
2. **Equilibrium xenon defect:**
   $$|\rho_{X,\infty}| = \frac{0.0665 \times (2.60 \times 10^{-18})(2.00 \times 10^{13})}{2.43\,[2.11 \times 10^{-5} + (2.60 \times 10^{-18})(2.00 \times 10^{13})]} = \frac{3.458 \times 10^{-6}}{2.43 \times 7.31 \times 10^{-5}} = 0.01947 = 1947\text{ pcm}.$$
3. **Shield transmission:**
   $$T_\gamma = 5.50\,e^{-0.420 \times 20.0} = 5.50\,e^{-8.40} = 5.50 \times 2.249 \times 10^{-4} = 1.237 \times 10^{-3}.$$
4. **Annual structural dpa ($1\text{ yr} = 3.1536 \times 10^7\text{ s}$):**
   $$\dot{D}_{\text{dpa}} = 8.00 \times 10^{-22} \times 1.50 \times 10^{14} \times 3.1536 \times 10^7 = 3.784\text{ dpa/yr}.$$

If shield thickness is slightly thin ($T_\gamma = 1.237 \times 10^{-3} > 1.00 \times 10^{-3}$), increasing $x_{\text{sh}}$ from $20.0\text{ cm}$ to $21.0\text{ cm}$ drops $e^{-\mu x}$ by $e^{-0.420} = 0.657$, bringing $T_\gamma \approx 8.1 \times 10^{-4}$ without disturbing core neutronics or pin temperatures!

## 4. Model Assumptions and Scope Boundaries

Coupled algebraic screening assumes decoupled boundary conditions between core neutronics and ex-core shielding, uniform core-averaged fluxes, and linear temperature feedback. Real multi-physics core simulators iterate spatial 3D power, thermal-hydraulics, and depletion concurrently. All parameters above are synthetic pedagogical models; regulatory safety margins, reactor licensing, and operational control limits remain excluded.
