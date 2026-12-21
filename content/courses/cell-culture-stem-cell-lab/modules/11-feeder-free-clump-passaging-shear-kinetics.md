# Feeder-Free Clump Sizing, Trituration Shear, and Post-Passage Attachment Kinetics

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.2.0; unreviewed and formative-only). **Status:** original quantitative instructional reading using synthetic pedagogical models; provides no wet-lab culture recipe, enzymatic or non-enzymatic dissociation SOP, GMP passaging procedure, or clinical cell-manufacturing standard.

## 1. Conceptual Overview: Controlling Mechanical Fragmentation Without Single-Cell Stress

Feeder-free human pluripotent stem-cell (hPSC) maintenance frequently transfers cells as multicellular clumps rather than dissociated single cells because intact E-cadherin cell–cell junctions suppress dissociation-induced anoikis. During gentle non-enzymatic passaging, lifted colony sheets are broken into smaller aggregates by aspirating and dispensing suspension through a pipette tip (**trituration**). Pushing too gently leaves oversized aggregates that suffer central oxygen depletion (Week 5), whereas pushing too forcefully or through an overly narrow orifice shatters clumps into vulnerable single cells.

This reading derives from first principles (1) Hagen–Poiseuille wall shear stress $\tau_{\text{tip}}$ and tip Reynolds number $Re_{\text{tip}}$ inside cylindrical pipette orifices, (2) cubic volumetric cell-packing scaling and Jensen's inequality bias in polydisperse clump suspensions, (3) clump suspension allocation mass balances, and (4) first-order post-passage attachment kinetics and characteristic settling times $t_{90}$.

## 2. First-Principles Derivation: Cylindrical Poiseuille Pipette-Tip Shear and Laminar Breakdown

### 2.1 Axisymmetric Navier–Stokes Momentum Balance

Model steady, fully developed, incompressible laminar flow of culture medium (density $\rho$, viscosity $\mu$) driven by constant axial pressure gradient $dP / dz < 0$ through a straight cylindrical pipette orifice of inner radius $r_{\text{tip}}$. In cylindrical coordinates $(r, \theta, z)$ with axial velocity $u_z(r)$ depending only on radial coordinate $r$, the Navier–Stokes axial momentum equation simplifies to

$$\frac{\mu}{r}\frac{d}{dr}\!\left(r\frac{du_z}{dr}\right) = \frac{dP}{dz}.$$

Multiplying by $r / \mu$ and integrating once yields

$$r\frac{du_z}{dr} = \frac{r^2}{2\mu}\frac{dP}{dz} + c_1 \implies \frac{du_z}{dr} = \frac{r}{2\mu}\frac{dP}{dz} + \frac{c_1}{r}.$$

Symmetry and finite velocity gradient along the centerline ($r = 0$) require $c_1 = 0$. Integrating a second time and enforcing the no-slip boundary condition $u_z(r_{\text{tip}}) = 0$ produces the parabolic Hagen–Poiseuille velocity profile:

$$u_z(r) = \frac{1}{4\mu}\left(-\frac{dP}{dz}\right)\left(r_{\text{tip}}^2 - r^2\right).$$

### 2.2 Volumetric Flow Rate, Wall Shear Stress, and Tip Reynolds Number

Integrating $u_z(r)$ across the circular cross-section yields total volumetric flow rate $Q$:

$$Q = \int_0^{r_{\text{tip}}} 2\pi r \, u_z(r)\,dr = \frac{\pi}{2\mu}\left(-\frac{dP}{dz}\right)\left[\frac{r_{\text{tip}}^2 r^2}{2} - \frac{r^4}{4}\right]_0^{r_{\text{tip}}} = \frac{\pi r_{\text{tip}}^4}{8\mu}\left(-\frac{dP}{dz}\right).$$

Evaluating the shear rate at the inner wall, $\dot{\gamma}_w = \left|\frac{du_z}{dr}\right|_{r = r_{\text{tip}}} = \frac{r_{\text{tip}}}{2\mu}\left(-\frac{dP}{dz}\right)$, and substituting $-\frac{dP}{dz} = \frac{8\mu Q}{\pi r_{\text{tip}}^4}$ produces the **Poiseuille pipette-tip wall shear stress**:

$$\dot{\gamma}_w = \frac{4 Q}{\pi r_{\text{tip}}^3}, \qquad \tau_{\text{tip}} = \mu \dot{\gamma}_w = \frac{4\,\mu\,Q}{\pi\,r_{\text{tip}}^3}.$$

Because $\tau_{\text{tip}} \propto r_{\text{tip}}^{-3}$, halving orifice radius (for example, switching from a $r_{\text{tip}} = 0.50\text{ mm}$ wide-bore tip to a $r_{\text{tip}} = 0.25\text{ mm}$ narrow tip at unchanged dispense rate $Q$) multiplies wall shear stress by $2^3 = 8$-fold!

Crucially, Poiseuille flow holds only while the **tip Reynolds number** remains laminar ($Re_{\text{tip}} < 2100$). Expressing mean velocity as $\bar{u} = Q / (\pi r_{\text{tip}}^2)$ and orifice diameter as $d_{\text{tip}} = 2 r_{\text{tip}}$ gives

$$Re_{\text{tip}} = \frac{\rho \, \bar{u} \, d_{\text{tip}}}{\mu} = \frac{2\,\rho\,Q}{\pi\,\mu\,r_{\text{tip}}}.$$

When rapid pipetting through narrow tips drives $Re_{\text{tip}} > 2100$, turbulent boundary-layer velocity gradients steepen dramatically above the parabolic laminar profile, meaning $\tau_{\text{tip}}$ acts strictly as a **lower bound** on actual fragmentation shear.

## 3. First-Principles Derivation: Cubic Clump Packing and Suspension Allocation

Approximate a detached hPSC clump as an idealized sphere of diameter $d_{\text{clump}}$ assembled from spherical cells of diameter $d_{\text{cell}}$ occupying random close-packing solid volume fraction $\phi_{\text{pack}} \approx 0.64$. Comparing total cellular volume $N_{\text{cells/clump}} \cdot \frac{\pi}{6} d_{\text{cell}}^3$ against occupied clump volume $\phi_{\text{pack}} \cdot \frac{\pi}{6} d_{\text{clump}}^3$ cancels $\pi / 6$ identically and gives cubic size scaling:

$$N_{\text{cells/clump}} = \phi_{\text{pack}}\left(\frac{d_{\text{clump}}}{d_{\text{cell}}}\right)^3.$$

In a well-mixed clump suspension of total volume $V_{\text{susp}}$ and clump number concentration $C_{\text{clump}}$ ($\text{clumps/mL}$), conservation of clump objects determines the number of destination wells $n_{\text{wells}}$ that can be seeded at target clump density $K_{\text{target}}$ ($\text{clumps/well}$):

$$n_{\text{wells}} = \frac{V_{\text{susp}}\,C_{\text{clump}}}{K_{\text{target}}}, \qquad N_{\text{cells/well}} = K_{\text{target}}\,N_{\text{cells/clump}}.$$

Notice the sharp sensitivity of seeded cell biomass to trituration uniformity: increasing mean clump diameter by just $50\%$ ($1.5\times$) at fixed clump count $K_{\text{target}}$ multiplies seeded cell number per well by $1.5^3 = 3.375\times$. Furthermore, for any polydisperse clump size distribution $d$, **Jensen's inequality** for the strictly convex function $g(d) = d^3$ guarantees $E[d^3] > (E[d])^3$, so plugging mean diameter into the cubic formula systematically **underestimates** true total cells seeded per well.

## 4. First-Principles Derivation: First-Order Attachment Kinetics and Size Window

Following transfer onto an ECM-coated substrate at $t = 0$, suppose a maximum fraction $f_\infty \in (0, 1]$ of seeded viable clumps is competent to adhere, and unattached competent clumps bind irreversibly to the matrix at constant first-order capture rate $k_{\text{att}}$ ($\text{h}^{-1}$):

$$\frac{df_{\text{att}}}{dt} = k_{\text{att}}\left(f_\infty - f_{\text{att}}(t)\right), \qquad f_{\text{att}}(0) = 0.$$

Separating variables, $\frac{df_{\text{att}}}{f_\infty - f_{\text{att}}} = k_{\text{att}}\,dt$, integrating from $0$ to $t$, and exponentiating gives

$$-\ln\!\left(\frac{f_\infty - f_{\text{att}}(t)}{f_\infty}\right) = k_{\text{att}}\,t \implies f_{\text{att}}(t) = f_\infty\left(1 - e^{-k_{\text{att}}\,t}\right).$$

Inverting for the time $t_\gamma$ required to reach a fraction $\gamma = f_{\text{att}} / f_\infty \in (0, 1)$ of the asymptotic plateau yields

$$t_\gamma = \frac{-\ln(1 - \gamma)}{k_{\text{att}}}.$$

In particular, reaching $50\%$ of plateau takes $t_{50} = \ln(2) / k_{\text{att}}$, whereas reaching $90\%$ of plateau requires $t_{90} = \ln(10) / k_{\text{att}} = \log_2(10)\,t_{50} \approx 3.322\,t_{50}$. Disturbing, tilting, or feeding plates well before $t_{90}$ washes away viable suspended clumps and depresses effective plating efficiency $\eta_{\text{attach}}$, mimicking a prolonged apparent lag phase in downstream growth ledgers (Week 3). Combining attachment survival with Week 5 oxygen reaction–diffusion bounds establishes a bounded physical clump-diameter window $[d_{\min,\text{survival}},\,2 R_{\max}]$: large enough to preserve E-cadherin survival junctions above single-cell dissociation apoptosis yet small enough to avoid central hypoxia above $2 R_{\max}$ (typically keeping aggregates well below $\sim 350\text{ }\mu\text{m}$ in diameter under baseline normoxic consumption).

## 5. Quantitative Scaling and Regime Comparison

The table below evaluates Poiseuille wall shear stress $\tau_{\text{tip}}$, mean orifice velocity $\bar{u}$, and tip Reynolds number $Re_{\text{tip}}$ across pipette orifice radii at fixed volumetric dispense rate $Q = 1.50\text{ mL/s} = 1.50 \times 10^{-6}\text{ m}^3/\text{s}$ ($\mu = 8.00 \times 10^{-4}\text{ Pa}\cdot\text{s}$, $\rho = 1000\text{ kg/m}^3$).

| Orifice radius $r_{\text{tip}}$ ($\text{mm}$) | Mean speed $\bar{u}$ ($\text{m/s}$) | Poiseuille shear $\tau_{\text{tip}}$ ($\text{Pa}$) | Tip Reynolds $Re_{\text{tip}}$ | Relative shear vs. $0.50\text{ mm}$ | Flow and fragmentation regime |
| --- | --- | --- | --- | --- | --- |
| $0.75$ | $0.849$ | $3.62$ | $1592$ | $0.30\times$ | Laminar; gentle large-clump transfer |
| $0.50$ | $1.91$ | $12.22$ | $2387$ | $1.00\times$ | Transition onset; moderate clump sizing |
| $0.40$ | $2.98$ | $23.87$ | $2984$ | $1.95\times$ | Transitional; brisk trituration shear |
| $0.25$ | $7.64$ | $97.78$ | $4775$ | $8.00\times$ | Turbulent; rapid fracture toward single cells |
| $0.20$ | $11.94$ | $190.99$ | $5968$ | $15.6\times$ | Strongly turbulent; severe shear lysis risk |

Notice the dual lesson of this table: halving tip radius from $0.50\text{ mm}$ to $0.25\text{ mm}$ not only multiplies Poiseuille laminar shear $8$-fold ($12.22\text{ Pa} \to 97.78\text{ Pa}$) but also drives $Re_{\text{tip}}$ deep into turbulence ($4775$), where actual wall shear exceeds the laminar prediction even further.

## 6. Worked Example: Tip Shear, Clump Packing, Allocation, and Attachment $t_{90}$

1. **Tip wall shear:** For $\mu = 8.00 \times 10^{-4}\text{ Pa}\cdot\text{s}$, $Q = 1.50 \times 10^{-6}\text{ m}^3/\text{s}$ ($1.50\text{ mL/s}$), and $r_{\text{tip}} = 4.00 \times 10^{-4}\text{ m}$, $\tau_{\text{tip}} = \frac{4(8.00 \times 10^{-4})(1.50 \times 10^{-6})}{\pi(4.00 \times 10^{-4})^3} = 23.87\text{ Pa}$.
2. **Clump occupancy and allocation:** With $d_{\text{clump}} = 120\text{ }\mu\text{m}$, $d_{\text{cell}} = 15.0\text{ }\mu\text{m}$, and $\phi_{\text{pack}} = 0.64$, $N_{\text{cells/clump}} = 0.64(120/15)^3 = 0.64(512) = 327.7$ cells/clump. A suspension of $V_{\text{susp}} = 12.0\text{ mL}$ at $C_{\text{clump}} = 130\text{ clumps/mL}$ allocates $n_{\text{wells}} = (12.0 \times 130) / 260 = 6.0$ wells at $260\text{ clumps/well}$.
3. **Attachment kinetics and $t_{90}$ inversion:** With $f_\infty = 0.90$ and $k_{\text{att}} = 0.25\text{ h}^{-1}$, at $t = 4.0\text{ h}$, $f_{\text{att}}(4.0) = 0.90(1 - e^{-1.0}) = 56.89\%$. Conversely, if a separate synthetic experiment observes $f_\infty = 0.90$ and $f_{\text{att}}(2.0\text{ h}) = 0.45$ ($50\%$ of plateau, so $t_{50} = 2.0\text{ h}$ and $k_{\text{att}} = \ln(2)/2.0 = 0.3466\text{ h}^{-1}$), reaching $90\%$ of plateau ($f_{\text{att}} = 0.81$) requires $t_{90} = \ln(10) / k_{\text{att}} = 2.0 \log_2(10) = 6.64\text{ h}$.

## 7. Model Breakdown and Experimental Confounders

Simple cylindrical-flow and spherical-packing equations diverge from bench trituration in several predictable ways:
- **Conical entrance flow and extensional strain:** Real pipette tips taper smoothly rather than forming long constant-radius cylinders; hydrodynamic entrance length $L_e \approx 0.06\,Re_{\text{tip}}\,d_{\text{tip}}$ exceeds tip length at high $Q$, while converging walls add strong extensional strain ($\dot{\varepsilon} = \partial u_z / \partial z$) that stretches and tears clumps along the centerline even where shear rate $\dot{\gamma} = 0$.
- **Cumulative multi-pass fatigue:** Triturating $N_{\text{pass}}$ times repeatedly subjects surviving fragments to cumulative mechanical exposure; two gentle passes do not equal ten passes at the same $Q$.
- **Non-spherical flat colony sheets:** Newly detached hPSC colonies start as flat 2D epithelial disks rather than compact 3D spheres, experiencing hydrodynamic folding and bending torque until rounding up.
- **Rapid clump settling inside barrels:** Because $120\text{ }\mu\text{m}$ clumps settle roughly $64\times$ faster than $15\text{ }\mu\text{m}$ single cells under Stokes drag ($d^2$ scaling), sequential aliquots dispensed from one pipette tip deliver uneven clump counts across wells unless gently remixed.
- **Scope boundary:** All tip geometries, shear stresses, and attachment constants are synthetic conceptual parameters. Nothing here constitutes a wet-lab passaging recipe, dissociation reagent SOP, GMP bioprocess protocol, or clinical cell-manufacturing procedure.
