# BSC Laminar Airflow, HEPA Penetration, and Aseptic Aerosol Dilution Dynamics

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no biosafety certification, cabinet commissioning protocol, or regulatory authorization.

## 1. Laminar Downflow Regimes and Reynolds Similarity

A Class II biosafety cabinet (BSC) separates open cell-culture vessels from ambient laboratory air using a directional curtain of HEPA-filtered downflow coupled to an inward front-sash air barrier. Rather than treating aseptic workspace stability as an empirical checklist alone, fluid mechanics predicts when parallel streamlines remain intact and when wake turbulence mixes contaminated room air into open vessels.

For an internal downflow duct or gap of characteristic hydraulic diameter $D_h = 4A_{\text{cross}}/P_{\text{wet}}$, air density $\rho = 1.20\text{ kg/m}^3$, dynamic viscosity $\mu = 1.81 \times 10^{-5}\text{ Pa}\cdot\text{s}$ at $20\text{ }^\circ\text{C}$, and mean velocity $v$, the dimensionless Reynolds number compares inertial momentum transport to viscous damping:

$$Re = \frac{\rho\,v\,D_h}{\mu}.$$

When $Re < 2100$ in smooth internal channels, viscous shear suppresses transverse eddies so parallel downflow streamlines sweep airborne particles downward toward the grille without cross-stream lateral mixing. When obstructions (tall bottle racks, rapid arm sweeps, or blocked grilles) create bluff-body wakes, local separation eddies appear around objects even when the undisturbed approach Reynolds number is low. Meanwhile, continuity across the front sash opening of area $A_{\text{sash}}$ requires that inward exhaust flow $Q_{\text{exh}}$ sustain a mean face inflow velocity

$$v_{\text{in}} = \frac{Q_{\text{exh}}}{A_{\text{sash}}}.$$

## 2. HEPA Penetration Probability and Stokes Particle Settling

High-efficiency particulate air (HEPA) media arrest airborne droplets and bioaerosols via interception, inertial impaction, and Brownian diffusion. If a single filter stage exhibits fractional collection efficiency $\eta$ at its most penetrating particle size ($\sim 0.3\text{ }\mu\text{m}$), its single-pass penetration probability is $P_1 = 1 - \eta$. For $n$ independent stages arranged in series without bypass leaks, cumulative penetration multiplies as

$$P_{\text{tot}} = \prod_{i=1}^{n} (1 - \eta_i).$$

Notice how sensitive series protection is to seal integrity: a tiny bypass leak fraction $f_{\text{leak}}$ adds directly ($P_{\text{eff}} \approx f_{\text{leak}} + (1 - f_{\text{leak}})P_{\text{tot}}$), dominating an intact $10^{-8}$ filter cascade.

Inside the cabinet, suspended spherical droplets of diameter $d_p$ and density $\rho_p$ experience gravitational settling balanced by Stokes viscous drag ($Re_p \ll 1$) at terminal speed

$$v_s = \frac{d_p^2\,(\rho_p - \rho_a)\,g}{18\,\mu}.$$

Because $v_s$ scales with $d_p^2$, a $1\text{ }\mu\text{m}$ aerosol droplet ($v_s \approx 0.03\text{ mm/s}$) remains entrained in a $0.35\text{ m/s}$ air stream indefinitely, whereas a $50\text{ }\mu\text{m}$ splash droplet ($v_s \approx 79\text{ mm/s}$) settles rapidly onto horizontal surfaces below open caps—explaining why uncapped flasks should never be crossed from above.

## 3. Well-Mixed Aerosol Purge Dynamics

Suppose an accidental micro-aerosol burst releases $N_0$ particles into a local enclosure volume $V$ purged continuously by clean volumetric airflow $Q$ (corresponding to air-change rate $k = Q/V$ and mean residence time $\tau = V/Q$). Under ideal instantaneous mixing with zero ongoing generation, conservation of airborne particle concentration $C(t)$ gives

$$V\frac{dC}{dt} = -Q\,C(t) \implies C(t) = C_0\,e^{-(Q/V)t}.$$

The time required to achieve $99\%$ ($2$-log) clearance is therefore $t_{99} = \tau\ln(100) \approx 4.605\,\tau$, and $99.9\%$ ($3$-log) clearance requires $t_{99.9} = \tau\ln(1000) \approx 6.908\,\tau$. In real cabinets, stagnant dead zones behind equipment violate perfect mixing and lengthen local decay tails beyond the ideal residence-time bound.

## 4. Worked Example: Synthetic Cabinet Flow and Clearance Audit

Consider a synthetic Class II workspace channel with $D_h = 0.080\text{ m}$, downflow $v = 0.35\text{ m/s}$, $\rho = 1.20\text{ kg/m}^3$, and $\mu = 1.81 \times 10^{-5}\text{ Pa}\cdot\text{s}$:
1. **Channel Reynolds number:** $Re = \frac{1.20 \times 0.35 \times 0.080}{1.81 \times 10^{-5}} = 1856.4 < 2100$, confirming a laminar channel baseline prior to bluff-body disturbances.
2. **Series HEPA penetration:** Two intact $99.97\%$ stages ($\eta = 0.9997$) yield $P_{\text{tot}} = (3.0 \times 10^{-4})^2 = 9.00 \times 10^{-8}$.
3. **Stokes settling:** A $5.0\text{ }\mu\text{m}$ aqueous droplet ($\rho_p = 1050\text{ kg/m}^3$) settles at $v_s = \frac{(5.0 \times 10^{-6})^2(1050 - 1.20)(9.81)}{18(1.81 \times 10^{-5})} = 7.89 \times 10^{-4}\text{ m/s} = 0.789\text{ mm/s}$, far smaller than the $350\text{ mm/s}$ downflow.
4. **Purge time:** For $V = 0.45\text{ m}^3$ and $Q = 0.090\text{ m}^3/\text{s}$, $\tau = 5.0\text{ s}$ and $t_{99} = 5.0\ln(100) = 23.03\text{ s}$.

## 5. Model Assumptions and Scope Boundaries

Stokes drag assumes rigid non-evaporating spheres with negligible slip correction; sub-micron droplets experience Cunningham slip enhancement. Well-mixed decay ignores spatial recirculation pockets and wake shedding around pipettes or flasks. All cabinet parameters above are synthetic pedagogical models and do not provide facility certification, NSF/ANSI 49 commissioning tests, biosafety authorization, or clinical cleanroom release.
