# Primary Harvest I: Disc-Stack Centrifugation and Sigma-Factor ($\Sigma$) Clarification Scaling

**Course:** Biotherapeutic Manufacturing (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or mechanical pressure-vessel design claims.

## 1. Stokes Settling and Centrifugal Acceleration

Primary harvest separates suspended whole cells and sub-micron debris from extracellular product broth. Under gravitational acceleration $g$, a rigid sphere of diameter $d_p$ and density difference $\Delta\rho = \rho_p - \rho_f$ in a Newtonian fluid of viscosity $\mu$ reaches terminal Stokes settling velocity:

$$v_g = \frac{\Delta\rho\,d_p^2\,g}{18\,\mu}.$$

Because mammalian cells ($d_p \approx 12\text{–}18\,\mu\text{m}$, $\Delta\rho \approx 40\text{–}70\text{ kg/m}^3$) settle slowly under $1g$, industrial continuous disc-stack centrifuges amplify acceleration by $\omega^2 r / g$ (thousands of $g$) while reducing settling distance to the narrow spacing between stacked conical discs.

## 2. Ambler Sigma Factor ($\Sigma$) and Grade-Efficiency Cutoff

In Ambler's equivalent-settling-area theory, a centrifuge operating at angular speed $\omega = 2\pi N_{\text{rpm}}/60$ with $N_{\text{disc}}$ conical discs of cone half-angle $\theta$ (measured from the rotation axis), inner radius $r_1$, and outer radius $r_2$ achieves the same clarification performance as a gravity settling tank of horizontal area $\Sigma$:

$$\Sigma = \frac{2\pi\,N_{\text{disc}}\,\omega^2\,(r_2^3 - r_1^3)}{3\,g\,\tan\theta} \quad [\text{m}^2].$$

Assuming uniform laminar plug flow between discs, a particle that enters at the midpoint of the channel reaches the upper disc wall and is captured with $50\%$ probability when its gravitational Stokes velocity satisfies the Ambler $50\%$-cut condition:

$$v_{g,50} = \frac{Q}{2\,\Sigma} \implies d_{50} = \sqrt{\frac{18\,\mu\,(Q / 2\Sigma)}{\Delta\rho\,g}},$$

where $Q$ is volumetric feed flow rate [$\text{m}^3/\text{s}$]. Notice that $Q / \Sigma$ carries dimensions of velocity [$\text{m/s}$, often reported in $\text{L}/(\text{m}^2\cdot\text{h})$] and acts as the fundamental dimensionless-equivalent clarification load parameter.

## 3. Scale-Up Similarity and Shear-Induced Lysis Trade-Offs

To preserve identical particle cutoff $d_{50}$ when transferring from a pilot centrifuge $(\Sigma_1, Q_1)$ to a production centrifuge $\Sigma_2$ operating on the same harvest fluid, flow rate scales proportionally to $\Sigma$:

$$\frac{Q_2}{\Sigma_2} = \frac{Q_1}{\Sigma_1} \implies Q_2 = Q_1\,\frac{\Sigma_2}{\Sigma_1}.$$

However, practical clarification faces an upper speed and shear constraint. Increasing $\omega$ raises $\Sigma \propto \omega^2$ and shrinks $d_{50}$, yet high rotational tip speeds in unhermetic feed zones generate intense hydrodynamic shear that ruptures fragile cells, releasing intracellular host cell proteins (HCP), genomic DNA, and sub-micron debris ($< 1\,\mu\text{m}$) that overwhelm downstream depth filters.

## 4. First-Principles Derivation: Disc-Stack Stokes Trajectories, Ambler $\Sigma$-Theory, and Cut-Size Scaling

### 4.1 Radial Centrifugal Force Balance in a Conical Disc Channel

Consider a spherical cell or debris particle of diameter $d_p$ and density $\rho_p$ suspended inside the liquid channel of perpendicular gap $a$ between two adjacent conical discs rotating at constant angular velocity $\omega$. Neglecting Coriolis lag relative to rigid-body fluid rotation, the particle experiences outward centrifugal force $F_c = \frac{\pi}{6} d_p^3 \rho_p \omega^2 r$, inward buoyancy force $F_b = \frac{\pi}{6} d_p^3 \rho_f \omega^2 r$, and creeping Stokes drag $F_d = 3\pi\mu d_p u_r$ ($\text{Re}_p = \rho_f u_r d_p / \mu \ll 1$). Because particle inertial relaxation time $\tau_p = \rho_p d_p^2 / (18\mu) \sim 10^{-5}\text{ s}$ is negligible compared to bowl residence time ($\sim 1\text{–}5\text{ s}$), the particle reaches quasi-steady radial drift velocity instantaneously:

$$\frac{\pi}{6} d_p^3 (\rho_p - \rho_f)\,\omega^2 r = 3\pi\mu d_p u_r \implies u_r(r) = \frac{\Delta\rho\,d_p^2\,\omega^2 r}{18\,\mu} = v_g\,\frac{\omega^2 r}{g}.$$

Define local orthogonal coordinates inside the conical gap: $x$ pointing inward/upward along the disc surface from outer edge $r_2$ toward inner exit $r_1$ (so $dr = -\sin\theta\,dx$), and $y \in [0, a]$ pointing normal to the lower disc toward the upper underside wall. Projecting the outward radial settling vector $u_r$ onto $(x, y)$ gives:

$$u_y = u_r\cos\theta = v_g\,\frac{\omega^2 r}{g}\cos\theta, \qquad u_{x,\text{slip}} = -u_r\sin\theta.$$

Meanwhile, clarified broth flows inward through $N_{\text{disc}}$ identical parallel channels of local annular cross-section $2\pi r a$. Under plug-flow approximation, the inward fluid velocity along the channel is $u_x(r) = \frac{Q}{2\pi r a N_{\text{disc}}}$, which vastly exceeds radial slip $u_r \sin\theta$ for micron-sized biologics.

### 4.2 Exact Integration of the Ambler $\Sigma$-Factor

Along a particle streamline inside the channel, normal displacement $dy$ relates to inward travel $dx$ by $\frac{dy}{dx} = \frac{u_y}{u_x}$. Substituting $dx = -dr / \sin\theta$ yields a separable differential equation in radius $r$:

$$dy = \frac{u_y}{u_x}\,dx = \frac{v_g\,(\omega^2 r / g)\cos\theta}{Q / (2\pi r a N_{\text{disc}})}\left(-\frac{dr}{\sin\theta}\right) = -\frac{2\pi\,a\,N_{\text{disc}}\,v_g\,\omega^2}{Q\,g\,\tan\theta}\,r^2\,dr.$$

For a particle entering uniformly across the gap at $r = r_2$, capture onto the underside of the upper disc occurs if it reaches $y = a$ before exiting at $r = r_1$. A particle entering at initial height $y_0$ is just captured at the inner exit if integrating $y$ from $y_0$ to $a$ as $r$ moves from $r_2$ to $r_1$ holds exactly:

$$a - y_0 = \frac{2\pi\,a\,N_{\text{disc}}\,v_g\,\omega^2}{Q\,g\,\tan\theta}\int_{r_1}^{r_2} r^2\,dr = \frac{2\pi\,a\,N_{\text{disc}}\,v_g\,\omega^2\,(r_2^3 - r_1^3)}{3\,Q\,g\,\tan\theta}.$$

Dividing both sides by channel spacing $a$ reveals a remarkable cancellation—the gap thickness $a$ drops out completely from the ideal plug-flow capture fraction $G(d_p) = (a - y_0)/a$! Defining the Ambler equivalent settling area $\Sigma$ as:

$$\Sigma \equiv \frac{2\pi\,N_{\text{disc}}\,\omega^2\,(r_2^3 - r_1^3)}{3\,g\,\tan\theta},$$

the ideal grade-efficiency curve takes the exact compact form:

$$G(d_p) = \min\!\left(1, \; \frac{v_g(d_p)\,\Sigma}{Q}\right).$$

Setting $G(d_{50}) = \frac{1}{2}$ (particles entering at midpoint $y_0 = a/2$ are captured with $50\%$ probability) proves Ambler's celebrated cutoff relation:

$$\frac{v_{g,50}\,\Sigma}{Q} = \frac{1}{2} \implies v_{g,50} = \frac{Q}{2\,\Sigma} \implies \frac{Q}{\Sigma} = 2\,v_{g,50} = \frac{\Delta\rho\,d_{50}^2\,g}{9\,\mu}.$$

In non-ideal industrial bowls, entrance turbulence and laminar parabolic velocity profiles reduce effective area by a machine-specific efficiency factor $\eta_c \in [0.40, 0.70]$ ($\Sigma_{\text{eff}} = \eta_c \Sigma$), shifting observed $Q/\Sigma$ proportionally without changing the $\omega^2 (r_2^3 - r_1^3)/\tan\theta$ geometric scaling.

### 4.3 Cut-Size Scale-Up Laws and Hindered-Settling / Shear Bounds

Solving $Q/\Sigma = \Delta\rho\,d_{50}^2\,g / (9\mu)$ explicitly for cutoff diameter $d_{50}$ exposes its exact parametric exponents across flow rate, rotational speed, bowl geometry, and broth properties:

$$d_{50} = \sqrt{\frac{9\,\mu\,Q}{\Delta\rho\,g\,\Sigma}} \propto \frac{1}{\omega}\sqrt{\frac{\mu\,Q\,\tan\theta}{\Delta\rho\,N_{\text{disc}}\,(r_2^3 - r_1^3)}}.$$

Comparing two operating states on the same bowl (fixed $N_{\text{disc}}, r_1, r_2, \theta$ and $\Delta\rho$) immediately gives the multi-variable scale-up transformation:

$$\frac{d_{50,2}}{d_{50,1}} = \frac{\omega_1}{\omega_2}\sqrt{\frac{Q_2\,\mu_2}{Q_1\,\mu_1}}.$$

Chilling harvest broth from $37\,^\circ\text{C}$ to $10\text{–}12\,^\circ\text{C}$ suppresses protease activity yet raises dynamic viscosity $\mu$ by $\sim 50\text{–}70\%$, which coarsens $d_{50}$ by $22\text{–}30\%$ unless feed flow $Q$ is cut proportionally! Furthermore, at high packed cell volume ($\phi > 0.05$), neighboring cells impede settling via the Richardson–Zaki hindered-settling factor $v_{\text{hind}} = v_g (1 - \phi)^{4.65}$, inflating effective $d_{50}$ by $(1 - \phi)^{-2.33}$. Finally, feed acceleration from stationary inlet pipe to bowl speed imparts specific mechanical shear energy scaling as $e_{\text{shear}} \propto v_{\text{tip}}^2 = (\omega r_{\text{feed}})^2$; because $\Sigma \propto \omega^2$, doubling $\omega$ cuts $d_{50}$ in half but quadruples feed-zone hydrodynamic energy dissipation, creating a sharp operational window bounded below by incomplete whole-cell capture and above by shear-induced lysis.

## 5. Worked Example: Synthetic Disc-Stack $\Sigma$ and Cutoff Diameter

Consider a synthetic disc-stack bowl with $N_{\text{disc}} = 60$ discs, bowl speed $5000\text{ rpm}$ ($\omega = 523.60\text{ rad/s}$), $r_1 = 0.070\text{ m}$, $r_2 = 0.180\text{ m}$, and cone half-angle $\theta = 38^\circ$ ($g = 9.80665\text{ m/s}^2$):

1. **Sigma factor:**
   $$\Sigma = \frac{2\pi (60) (523.60)^2 (0.180^3 - 0.070^3)}{3 (9.80665) \tan(38^\circ)} = \frac{1.0335 \times 10^8 \times 5.489 \times 10^{-3}}{22.986} = 24{,}680\text{ m}^2.$$
2. **Scaled feed rate:** If pilot clarification ($\Sigma_1 = 1500\text{ m}^2$) runs at $Q_1 = 150\text{ L/h}$ ($Q_1/\Sigma_1 = 0.100\text{ L}/(\text{m}^2\cdot\text{h})$), this bowl scales to $Q_2 = 150 \times (24{,}680 / 1500) = 2468\text{ L/h}$.
3. **50% cutoff diameter and Stokes validity check:** At $Q = 1200\text{ L/h} = 3.333 \times 10^{-4}\text{ m}^3/\text{s}$ with $\Delta\rho = 55\text{ kg/m}^3$ and $\mu = 1.20 \times 10^{-3}\text{ Pa}\cdot\text{s}$, $v_{g,50} = 6.753 \times 10^{-9}\text{ m/s}$ and $d_{50} = 0.520\,\mu\text{m}$. At outer radius $r_2$, centrifugal acceleration is $\omega^2 r_2 / g = 5032\,g$ (tip speed $94.25\text{ m/s}$), giving a $15\,\mu\text{m}$ intact cell radial drift $u_r = 0.0283\text{ m/s}$ and particle Reynolds number $\text{Re}_p = 0.355 < 1$ (confirming creeping Stokes drag holds across debris and whole cells).

## 6. Quantitative Scaling & Regime Comparison Table

| Clarification Regime | Controlling Parameter / Criterion | Exact Scaling Law | Downstream Harvest Impact |
| --- | --- | --- | --- |
| Ideal dilute Ambler cut | $\phi < 0.03$, $\text{Re}_p \ll 1$ | $d_{50} = \sqrt{9\mu Q / (\Delta\rho\,g\,\Sigma)}$ | Predictable $Q/\Sigma$ scale-up across bowl geometries |
| High-speed fine polish | High $\omega$, low $Q/\Sigma$ | $\Sigma \propto \omega^2$, $d_{50} \propto \omega^{-1}$ | Captures sub-micron debris until feed shear triggers lysis |
| Shear-induced cell rupture | Unhermetic inlet, high $\omega r_{\text{feed}}$ | $e_{\text{shear}} \propto (\omega r_{\text{feed}})^2$ | Liberates HCP, DNA, and $< 0.5\,\mu\text{m}$ haze clogging depth filters |
| High-solids hindered settling | $\phi \gtrsim 0.05\text{–}0.15$ | $v_{\text{hind}} = v_g (1 - \phi)^{4.65}$ | Effective $d_{50}$ widens; requires lower $Q/\Sigma$ or sludge shoots |
| Chilled broth harvest | Temperature drop, higher $\mu$ | $d_{50} \propto \mu^{1/2}$ | Slows settling; requires higher $\Sigma$ or reduced throughput |
| Non-ideal flow maldistribution | Entrance eddies, parabolic profile | $\Sigma_{\text{eff}} = \eta_c \Sigma$ ($\eta_c \approx 0.4\text{–}0.7$) | Bench-to-plant scaling must match $\eta_c$ or apply conservative factor |

## 7. Model Breakdown & Process Confounders

Ideal Ambler $\Sigma$-theory breaks down under four practical clarification confounders:
1. **Air entrainment and unhermetic feed-zone cavitation:** Open-inlet bowls accelerate liquid through air–liquid interfaces, creating high extensional shear that shears low-viability mammalian cells ($f_v < 80\%$); hermetic hydro-hermetic inlets eliminate air interfaces and cut centrate turbidity and HCP release substantially at identical $Q/\Sigma$.
2. **Intermittent bowl-discharge sludge loss:** Self-cleaning disc stacks eject accumulated cell paste periodically via bowl opening shoots; frequent partial or full discharges sacrifice extracellular product trapped in interstitial liquid (reducing harvest yield $Y_{\text{harv}}$ by $3\text{–}8\%$) and generate transient pressure/turbidity spikes in the centrate stream.
3. **Polydisperse, compressible biological floc and cell fragments:** Dead cell debris spans $0.1\text{–}5\,\mu\text{m}$ with lower effective $\Delta\rho$ than intact spheres and non-rigid deformability, causing real grade-efficiency curves to flatten compared to the sharp linear Ambler ramp $G(d_p) \propto d_p^2$.
4. **Non-operational scope boundaries:** All bowl geometries, $\Sigma$ areas, and cutoff diameters are synthetic pedagogical calculations; no pressure-vessel mechanical certifications, commercial harvest batch records, or regulatory filing validations are implied.
