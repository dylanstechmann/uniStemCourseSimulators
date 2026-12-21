# BSC Laminar Airflow, HEPA Penetration, and Aseptic Aerosol Dilution Dynamics

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative instructional reading using synthetic pedagogical models; provides no wet-lab culture recipe, bench standard operating procedure (SOP), biosafety cabinet (BSC) commissioning test, facility certification, GMP cleanroom qualification, or clinical cell-manufacturing authorization.

## 1. Conceptual Overview: Aseptic Containment as a Transport Problem

A Class II biosafety cabinet (BSC) separates open cell-culture vessels from ambient room air through two coupled aerodynamic barriers: a unidirectional curtain of high-efficiency particulate air (HEPA)-filtered downflow sweeping the work deck and an inward front-sash air curtain preventing aerosol escape. Good cabinet habits—keeping tall items away from rear grilles, moving slowly, and never crossing hands over uncapped vessels—stem directly from fluid-mechanical and particulate-transport laws.

This reading derives four governing pillars of synthetic BSC transport modeling: (1) channel hydraulic diameter and laminar Reynolds similarity, (2) series HEPA filtration cascades with gasket bypass leaks, (3) Stokes settling and relaxation of airborne droplets, and (4) well-mixed aerosol purge dynamics. All numbers represent idealized paper-and-data teaching models rather than certified cabinet test procedures.

## 2. First-Principles Derivation: Hydraulic Diameter, Reynolds Similarity, and Sash Continuity

### 2.1 Wall-Shear Force Balance and Hydraulic Diameter

Consider steady, fully developed incompressible airflow through an internal rectangular cabinet duct or downflow channel of cross-sectional area $A_{\text{cross}}$, wetted perimeter $P_{\text{wet}}$, and axial length $L$. Balancing the net axial pressure force across the cross-section against the mean viscous wall shear stress $\bar{\tau}_w$ acting around the wetted perimeter gives

$$\Delta P \, A_{\text{cross}} = \bar{\tau}_w \, P_{\text{wet}} \, L \implies \frac{\Delta P}{L} = \bar{\tau}_w \, \frac{P_{\text{wet}}}{A_{\text{cross}}}.$$

In a circular pipe of diameter $D$, the geometric ratio is $A_{\text{cross}} / P_{\text{wet}} = (\pi D^2 / 4) / (\pi D) = D / 4$. Defining the **hydraulic diameter** $D_h$ so that a non-circular duct shares the identical area-to-perimeter force ratio yields

$$D_h = \frac{4 A_{\text{cross}}}{P_{\text{wet}}}.$$

For a rectangular work-zone gap of width $W$ and depth $H$, $D_h = \frac{2 W H}{W + H}$; when $H \ll W$, $D_h \approx 2 H$.

### 2.2 Inertial-to-Viscous Scaling and the Channel Reynolds Number

In steady incompressible Navier–Stokes momentum transport without body-force gradients,

$$\rho (\mathbf{u} \cdot \nabla) \mathbf{u} = -\nabla p + \mu \nabla^2 \mathbf{u},$$

scaling velocity by $v$ and length by $D_h$ compares inertial stress ($\rho v^2 / D_h$) against viscous stress ($\mu v / D_h^2$) to define the dimensionless **Reynolds number**:

$$Re = \frac{\text{inertial momentum flux}}{\text{viscous shear diffusion}} = \frac{\rho v^2 / D_h}{\mu v / D_h^2} = \frac{\rho \, v \, D_h}{\mu}.$$

At $20\text{ }^\circ\text{C}$ and $1.00\text{ atm}$, dry air has $\rho = 1.20\text{ kg/m}^3$ and dynamic viscosity $\mu = 1.81 \times 10^{-5}\text{ Pa}\cdot\text{s}$ (kinematic viscosity $\nu = \mu / \rho = 1.51 \times 10^{-5}\text{ m}^2/\text{s}$). In smooth internal channels, small velocity perturbations are damped by viscosity whenever $Re < 2100$, maintaining laminar streamlines that carry suspended particulates straight toward the front and rear grilles without lateral cross-stream eddies.

### 2.3 Incompressible Continuity at the Front Sash

Because air Mach numbers inside a BSC stay below $10^{-2}$, airflow behaves as incompressible ($\nabla \cdot \mathbf{u} = 0$). Matching inward exhaust draw $Q_{\text{exh}}$ across front sash area $A_{\text{sash}} = W_{\text{sash}} h_{\text{sash}}$ enforces steady continuity:

$$Q_{\text{exh}} = \iint_{A_{\text{sash}}} u_{\text{in}} \, dA = v_{\text{in}} A_{\text{sash}} \implies v_{\text{in}} = \frac{Q_{\text{exh}}}{A_{\text{sash}}}.$$

At fixed $Q_{\text{exh}}$, doubling $A_{\text{sash}}$ halves $v_{\text{in}}$, letting room drafts or arm sweeps breach the front curtain.

## 3. First-Principles Derivation: Series HEPA Penetration and Gasket Bypass Leaks

HEPA fibrous mats capture suspended particles via three size-dependent mechanisms: inertial impaction (large particles whose momentum crosses curved streamlines), direct interception (medium particles passing within one radius of a fiber), and Brownian diffusion (sub-$0.1\text{ }\mu\text{m}$ aerosols oscillating randomly into fibers). Because impaction rises at large diameters and diffusion rises at small diameters, total capture efficiency hits a minimum near the **most penetrating particle size** (MPPS, $\sim 0.2\text{–}0.3\text{ }\mu\text{m}$).

Let stage $i$ exhibit fractional collection efficiency $\eta_i$ at MPPS, so its single-pass transmission (penetration) probability is $P_i = 1 - \eta_i$. For $n$ intact independent filter stages in series carrying total particle flux $J_0$, the particle concentration surviving stage $1$ is $C_1 = (1 - \eta_1) C_0$, surviving stage $2$ is $C_2 = (1 - \eta_2) C_1$, and by induction across all $n$ stages:

$$P_{\text{tot}} = \frac{C_n}{C_0} = \prod_{i=1}^{n} (1 - \eta_i).$$

Now suppose an imperfect perimeter gasket or pinhole lets a small volumetric bypass fraction $f_{\text{leak}} = Q_{\text{leak}} / Q_{\text{tot}}$ pass unfiltered around the entire cascade while the remaining fraction $(1 - f_{\text{leak}})$ traverses the intact media. Conserving particle flux across the recombined downstream stream ($Q_{\text{tot}} C_{\text{out}} = Q_{\text{leak}} C_0 + (Q_{\text{tot}} - Q_{\text{leak}}) P_{\text{tot}} C_0$) yields the exact effective penetration and **log-reduction value** ($\text{LRV}$):

$$P_{\text{eff}} = f_{\text{leak}} + (1 - f_{\text{leak}}) P_{\text{tot}}, \qquad \text{LRV} = -\log_{10}(P_{\text{eff}}).$$

The mathematical consequence is stark: intact filter stages multiply small numbers ($3 \times 10^{-4} \times 3 \times 10^{-4} = 9.0 \times 10^{-8}$, or $\text{LRV} = 7.05$), whereas a bypass leak adds directly. Even a $0.020\%$ ($2.0 \times 10^{-4}$) seal leak raises $P_{\text{eff}}$ to $2.001 \times 10^{-4}$, collapsing $\text{LRV}$ from $7.05$ to $3.70$—more than three orders of magnitude of protection lost despite pristine filter paper.

## 4. First-Principles Derivation: Stokes Droplet Settling and Aerosol Purge ODEs

### 4.1 Terminal Settling Velocity and Particle Relaxation Time

Consider a rigid spherical droplet of diameter $d_p$ and density $\rho_p$ falling through still air ($\rho_a$, $\mu$). Balancing gravity $F_g = \frac{\pi}{6} d_p^3 \rho_p g$, buoyancy $F_b = \frac{\pi}{6} d_p^3 \rho_a g$, and Stokes drag $F_d = 3 \pi \mu d_p v$ ($Re_p = \rho_a v d_p / \mu \ll 1$) gives

$$\frac{\pi}{6} d_p^3 \rho_p \frac{dv}{dt} = \frac{\pi}{6} d_p^3 (\rho_p - \rho_a) g - 3 \pi \mu d_p v.$$

Dividing by particle mass $m_p = \frac{\pi}{6} d_p^3 \rho_p$ exposes the **aerodynamic relaxation time** $\tau_p$ and steady terminal settling speed $v_s$ (when $dv/dt = 0$):

$$\tau_p = \frac{\rho_p d_p^2}{18 \mu}, \qquad v_s = \frac{d_p^2 (\rho_p - \rho_a) g}{18 \mu} = \tau_p g \left(1 - \frac{\rho_a}{\rho_p}\right).$$

Because $\rho_a \ll \rho_p$ for liquid droplets in air, $v_s \approx \tau_p g$ scales quadratically with diameter ($d_p^2$). Comparing $\tau_p$ to the convective flow transit time around an obstacle of width $L_{\text{obs}}$ defines the dimensionless **Stokes number** $St = \tau_p v / L_{\text{obs}}$. When $St \ll 1$, droplets track curved airflow streamlines faithfully; when $St \gtrsim 1$, heavy splash droplets detach from streamlines and impact horizontal open vessels directly underneath.

### 4.2 Well-Mixed Aerosol Purge Dynamics with Optional Source Term

Model a local cabinet enclosure of internal volume $V$ purged continuously by clean air at volumetric rate $Q$ (air-change rate $k = Q / V$, mean residence time $\tau = V / Q$) while an ongoing aerosol source emits particles at rate $\dot{S}$ ($\text{particles/s}$). Mass conservation over the perfectly mixed control volume yields the linear first-order ODE

$$V \frac{dC}{dt} = \dot{S} - Q C(t) \implies \frac{dC}{dt} + \frac{1}{\tau} C(t) = \frac{\dot{S}}{V}.$$

Multiplying through by the integrating factor $e^{t/\tau}$ turns the left-hand side into an exact derivative:

$$\frac{d}{dt}\!\left(C(t)\,e^{t/\tau}\right) = \frac{\dot{S}}{V}\,e^{t/\tau}.$$

Integrating from $t = 0$ (where $C(0) = C_0$) to time $t$ and multiplying by $e^{-t/\tau}$ gives the general transient solution:

$$C(t) = \frac{\dot{S}}{Q} + \left(C_0 - \frac{\dot{S}}{Q}\right) e^{-t/\tau}.$$

Two limiting cases govern aseptic clearance analysis:
1. **Impulsive burst ($\dot{S} = 0$):** Concentration decays exponentially, $C(t) = C_0 e^{-(Q/V)t}$, so fractional residual $f = C(t) / C_0$ takes $t_f = \tau \ln(1/f)$. Hence $99\%$ ($2$-log) clearance takes $t_{99} = \tau \ln(100) \approx 4.605\,\tau$, and $99.9\%$ ($3$-log) clearance takes $t_{99.9} = \tau \ln(1000) \approx 6.908\,\tau = 1.5\,t_{99}$.
2. **Continuous source ($t \gg \tau$):** Concentration plateaus at $C_\infty = \dot{S} / Q$, independent of volume $V$—raising purge flow $Q$ lowers steady-state exposure whereas increasing $V$ only slows the transient approach.

## 5. Quantitative Scaling and Regime Comparison

The table below evaluates Stokes settling kinetics across aqueous droplets ($\rho_p = 1050\text{ kg/m}^3$, $\rho_a = 1.20\text{ kg/m}^3$, $\mu = 1.81 \times 10^{-5}\text{ Pa}\cdot\text{s}$, $g = 9.81\text{ m/s}^2$) moving inside a $v = 0.35\text{ m/s}$ downflow curtain over a $0.50\text{ m}$ vertical workspace drop ($t_{\text{drop}} = 1.43\text{ s}$).

| Droplet diameter $d_p$ ($\mu\text{m}$) | Relaxation time $\tau_p$ ($\text{s}$) | Stokes speed $v_s$ ($\text{mm/s}$) | Particle $Re_p$ | Vertical gravity drift in $1.43\text{ s}$ | Dominant transport regime |
| --- | --- | --- | --- | --- | --- |
| $0.30$ | $2.90 \times 10^{-7}$ | $0.00284$ | $5.6 \times 10^{-8}$ | $0.004\text{ mm}$ | MPPS; slip-enhanced; fully air-entrained |
| $1.0$ | $3.22 \times 10^{-6}$ | $0.0316$ | $2.1 \times 10^{-6}$ | $0.045\text{ mm}$ | Fine bioaerosol; tracks streamlines tightly |
| $5.0$ | $8.06 \times 10^{-5}$ | $0.7895$ | $2.6 \times 10^{-4}$ | $1.13\text{ mm}$ | Respirable droplet; negligible settling vs. downflow |
| $20$ | $1.29 \times 10^{-3}$ | $12.63$ | $1.67 \times 10^{-2}$ | $18.1\text{ mm}$ | Coarse spray; noticeable gravitational fall |
| $50$ | $8.06 \times 10^{-3}$ | $78.95$ | $0.261$ | $113\text{ mm}$ | Ballistic splash; rapid fallout onto open vessels |

Notice how a $10$-fold diameter jump from $5.0\text{ }\mu\text{m}$ to $50\text{ }\mu\text{m}$ amplifies settling speed $100$-fold (from $0.7895\text{ mm/s}$ to $78.95\text{ mm/s}$), shifting behavior from streamline-entrained mist to rapid gravitational deposition.

## 6. Worked Example: Synthetic Cabinet Flow, Bypass Leak, and Clearance Audit

Consider a synthetic Class II workspace channel with $D_h = 0.080\text{ m}$, downflow $v = 0.35\text{ m/s}$, $\rho = 1.20\text{ kg/m}^3$, and $\mu = 1.81 \times 10^{-5}\text{ Pa}\cdot\text{s}$:
1. **Channel Reynolds number:** $Re = \frac{1.20 \times 0.35 \times 0.080}{1.81 \times 10^{-5}} = 1856.4 < 2100$, confirming a laminar channel baseline prior to bluff-body wakes.
2. **Intact vs. leaking HEPA cascade:** Two intact $99.97\%$ stages ($\eta = 0.9997$) give $P_{\text{tot}} = (3.0 \times 10^{-4})^2 = 9.00 \times 10^{-8}$ ($\text{LRV} = 7.05$). If a $0.020\%$ gasket bypass leak ($f_{\text{leak}} = 2.0 \times 10^{-4}$) circumvents the stages, $P_{\text{eff}} = 2.0 \times 10^{-4} + (1 - 2.0 \times 10^{-4})(9.00 \times 10^{-8}) = 2.001 \times 10^{-4}$, dropping $\text{LRV}$ to $3.70$.
3. **Stokes settling:** A $5.0\text{ }\mu\text{m}$ aqueous droplet ($\rho_p = 1050\text{ kg/m}^3$) settles at $v_s = \frac{(5.0 \times 10^{-6})^2(1050 - 1.20)(9.81)}{18(1.81 \times 10^{-5})} = 7.895 \times 10^{-4}\text{ m/s} = 0.7895\text{ mm/s}$, over $400$ times slower than the $350\text{ mm/s}$ downflow.
4. **Sash inflow and purge clearance:** For exhaust $Q_{\text{exh}} = 0.180\text{ m}^3/\text{s}$ across $A_{\text{sash}} = 0.360\text{ m}^2$, $v_{\text{in}} = 0.500\text{ m/s}$. In a local enclosure of $V = 0.45\text{ m}^3$ purged at $Q = 0.090\text{ m}^3/\text{s}$, $\tau = 5.0\text{ s}$, so $t_{99} = 5.0\ln(100) = 23.03\text{ s}$ and $t_{99.9} = 5.0\ln(1000) = 34.54\text{ s}$.

## 7. Model Breakdown and Experimental Confounders

First-principles transport equations define necessary bounds, not sufficient guarantees of physical sterility:
- **Bluff-body wake turbulence:** Even when undisturbed channel $Re < 2100$, tall media bottles, pipette-tip boxes, or moving forearms generate local cylinder Reynolds numbers $Re_{\text{obs}} > 50$, shedding Kármán vortex streets that draw particles horizontally across adjacent open flasks.
- **Cunningham slip and inertial drag limits:** Below $d_p \approx 1\text{ }\mu\text{m}$, the air mean free path ($\lambda_{\text{mfp}} \approx 68\text{ nm}$) becomes comparable to particle size, introducing slip correction $C_c > 1$ that increases actual settling slightly above Stokes predictions. Above $d_p \approx 80\text{ }\mu\text{m}$ ($Re_p \gtrsim 1$), non-linear Schiller–Naumann form drag reduces terminal velocity below the quadratic Stokes formula.
- **Droplet evaporation coupling:** Small aqueous droplets evaporate rapidly in sub-saturated air, shrinking $d_p(t)$ into smaller residual droplet nuclei that stay airborne far longer than initial splash diameter predicts.
- **Dead zones and non-ideal mixing:** Recirculation pockets behind bench clutter violate the well-mixed CSTR assumption, creating multi-exponential residence-time tails that extend true $99\%$ clearance well beyond $4.605\,\tau$.
- **Scope boundary:** All parameters and flow calculations above are strictly synthetic paper-and-data educational exercises. They do not constitute wet-lab culture recipes, bench SOPs, NSF/ANSI 49 cabinet certification tests, institutional biosafety approval, GMP cleanroom release, or clinical cell-manufacturing guidance.
