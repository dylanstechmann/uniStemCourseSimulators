# Shallow Foundation Bearing Capacity and 1D Consolidation Settlement

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or geotechnical site certification.

## 1. Terzaghi Bearing Capacity and Groundwater Table Corrections

Shallow spread footings transfer column loads into near-surface soil strata without triggering general shear failure. For a square footing of width $B$ embedded at depth $D_f$ on soil with effective cohesion $c'$ and Terzaghi bearing factors $(N_c, N_q, N_\gamma)$ governed by effective internal friction angle $\phi'$, ultimate bearing pressure is:

$$q_u = 1.3\,c'\,N_c + \bar{q}\,N_q + 0.4\,\gamma_{\text{eff}}\,B\,N_\gamma, \qquad q_{\text{all}} = \frac{q_u}{FS}, \qquad Q_{\text{all}} = q_{\text{all}}\,B^2.$$

Groundwater elevation strongly alters both overburden surcharge $\bar{q}$ and shear-wedge unit weight $\gamma_{\text{eff}}$. Whenever soil lies below the water table, buoyant submerged unit weight $\gamma' = \gamma_{\text{sat}} - \gamma_w$ ($\gamma_w = 9.81\text{ kN/m}^3$) replaces $\gamma_{\text{sat}}$. Specifically, when the water table sits at the footing base ($z_w = D_f$), dry unit weight $\gamma_{\text{dry}}$ governs overburden $\bar{q} = \gamma_{\text{dry}} D_f$ while submerged $\gamma_{\text{eff}} = \gamma'$ governs the $0.4 \gamma_{\text{eff}} B N_\gamma$ failure wedge, cutting the self-weight wedge term roughly in half.

## 2. Footing Eccentricity and Kern Limits

When a footing resists both vertical force $V$ and overturning moment $M$, resultant eccentricity $e = M/V$ shifts contact pressure toward the toe. Because soil cannot sustain tension, keeping $e \le B/6$ (inside the middle-third kern) preserves full compressive contact with trapezoidal edge stresses:

$$q_{\max,\min} = \frac{V}{B L}\left(1 \pm \frac{6e}{B}\right).$$

Once $e > B/6$ (still $< B/2$), the heel lifts off and contact narrows to a triangular wedge of length $3(B/2 - e)$, amplifying peak toe stress to $q_{\max} = \frac{2V}{3 L (B/2 - e)}$.

## 3. Two-Branch 1D Consolidation and Terzaghi Time Rate

Saturated fine-grained clays expel pore water gradually under sustained effective stress increment $\Delta\sigma'$. Depending on preconsolidation pressure $\sigma'_p = \text{OCR}\,\sigma'_0$, the $e$-$\log\sigma'$ curve traverses a stiff recompression slope $C_r$ up to $\sigma'_p$ and a softer virgin compression slope $C_c$ above $\sigma'_p$. When $\sigma'_0 < \sigma'_p < \sigma'_0 + \Delta\sigma'$, total 1D primary consolidation settlement in a stratum of thickness $H_0$ and initial void ratio $e_0$ sums both branches:

$$\Delta H = \frac{H_0}{1 + e_0}\left[C_r \log_{10}\!\left(\frac{\sigma'_p}{\sigma'_0}\right) + C_c \log_{10}\!\left(\frac{\sigma'_0 + \Delta\sigma'}{\sigma'_p}\right)\right].$$

Whereas $C_r, C_c, e_0, H_0$ govern final settlement magnitude $\Delta H$, vertical consolidation coefficient $c_v$ and maximum drainage path length $H_{dr}$ control consolidation rate via dimensionless time factor $T_v = c_v t / H_{dr}^2$. Converting a double-drained clay layer ($H_{dr} = H_0/2$) to single drainage ($H_{dr} = H_0$) quadruples consolidation time $t_{50}$.

## 4. First-Principles Derivation: Meyerhof Effective Width, Boussinesq Stress Bulb, and Coupled Elastic + Terzaghi Consolidation

### 4.1 Prandtl–Reissner Plastic Bearing Factors and Meyerhof Effective Width

For a smooth strip footing on weightless cohesive-frictional soil ($c', \phi'$), Prandtl–Reissner slip-line plasticity partitions the failure mass into an active wedge beneath the footing, a logarithmic-spiral radial shear zone rotating through angle $\pi/2$ (radius $r(\theta) = r_0 e^{\theta\tan\phi'}$), and a passive Rankine zone supporting overburden $\bar{q}$. Integrating moment equilibrium around the spiral pole across the $\pi/2$ sector amplifies passive lateral stress by $e^{\pi\tan\phi'}$, establishing the exact closed-form bearing factors:

$$N_q = e^{\pi\tan\phi'}\tan^2\!\left(45^\circ + \frac{\phi'}{2}\right), \qquad N_c = \left(N_q - 1\right)\cot\phi'.$$

Adding soil self-weight within the log-spiral wedge supplies the third term $\frac{1}{2}\gamma B N_\gamma$ (modified by shape factor $0.8$ to $0.4 \gamma B N_\gamma$ for a square footing in Terzaghi's formulation).

When vertical load $Q$ acts at one-way eccentricity $e_B = M_B / Q$ from the footing centerline, contact pressure redistributes asymmetrically toward the loaded edge. **Meyerhof's effective-width method** replaces the full rectangular footprint $B \times L$ by a smaller concentric effective rectangle of width $B'$ centered directly under the line of action of $Q$. Equating the edge distance of the eccentric load ($B/2 - e_B$) to half the reduced symmetric footing width ($B'/2$) directly proves:

$$\frac{B'}{2} = \frac{B}{2} - e_B \implies B' = B - 2 e_B, \qquad A' = B' L',$$

where $L' = L - 2 e_L$ for biaxial eccentricity. Ultimate bearing stress $q_u(B')$ is evaluated using $B'$ in the self-weight term ($0.5 \gamma B' N_\gamma$ or $0.4 \gamma B' N_\gamma$) and multiplied by reduced area $A'$, so eccentricity penalizes ultimate load capacity quadratically in sand: $Q_u \propto q_u(B')\,B' L$.

### 4.2 Boussinesq Elastic Vertical Stress Bulb Beneath Footings

In a homogeneous, isotropic, linear-elastic half-space ($z \ge 0$) loaded at the origin by a vertical surface point force $P$, solving Navier's elasticity equilibrium equations with traction-free surface boundary conditions yields Boussinesq's vertical normal stress increment at radial distance $r$ and depth $z$:

$$\Delta\sigma_z(r, z) = \frac{3 P}{2\pi z^2}\left[1 + \left(\frac{r}{z}\right)^2\right]^{-5/2}.$$

Integrating this Green's function over a flexible circular footing of radius $R$ carrying uniform contact stress $q_0$ ($dP = q_0 \cdot 2\pi r\,dr$) yields the exact centerline vertical stress increment via substitution $u = 1 + (r/z)^2$, $du = (2 r / z^2)\,dr$:

$$\Delta\sigma_z(0, z) = \int_0^R \frac{3 q_0}{2\pi z^2}\left[1 + \left(\frac{r}{z}\right)^2\right]^{-5/2} 2\pi r\,dr = \frac{3 q_0}{2}\int_1^{1 + (R/z)^2} u^{-5/2}\,du = q_0\left\{1 - \left[1 + \left(\frac{R}{z}\right)^2\right]^{-3/2}\right\}.$$

Thus the centerline Boussinesq influence factor $I_z = \Delta\sigma_z / q_0$ decays as $\frac{3}{2}(R/z)^2$ at large depth ($z \gg R$), falling below $10\%$ of contact stress at depth $z \approx 3.8 R \approx 2 B$ (the classical "pressure bulb" zone of significant compression). By contrast, the approximate 2:1 stress-spread rule $\Delta\sigma_{z,2:1} = \frac{q_0 B L}{(B + z)(L + z)}$ averages stress across the horizontal footprint and underpredicts peak centerline stress at shallow depth ($z < B$) while matching area-averaged clay stresses at intermediate depths.

### 4.3 Coupled Immediate Elastic Settlement and 1D Terzaghi Consolidation PDE

Total shallow-foundation settlement sums immediate undrained/elastic distortion $S_e$ and time-dependent primary consolidation $S_c(t)$:

$$S_{\text{tot}}(t) = S_e + U(t)\,\Delta H, \qquad S_e = q_0 B\,\frac{1 - \nu^2}{E_s}\,I_s,$$

where $E_s, \nu$ are soil elastic modulus and Poisson's ratio and $I_s$ is the footing shape-rigidity influence factor. In a saturated clay layer, applying $\Delta\sigma_z$ instantaneously generates equal initial excess pore-water pressure $u(z, 0) = u_0 = \Delta\sigma_z$. Combining 1D vertical Darcy flux $v_z = -\frac{k}{\gamma_w}\frac{\partial u}{\partial z}$ with mass continuity ($\frac{\partial v_z}{\partial z} = -\frac{\partial \varepsilon_v}{\partial t} = -m_v \frac{\partial \sigma'_v}{\partial t} = +m_v \frac{\partial u}{\partial t}$, since total stress stays constant so $\partial\sigma'_v/\partial t = -\partial u/\partial t$) derives Terzaghi's 1D consolidation diffusion PDE:

$$\frac{\partial u}{\partial t} = c_v \frac{\partial^2 u}{\partial z^2}, \qquad c_v = \frac{k}{m_v \gamma_w}.$$

For a double-drained stratum of thickness $2 H_{dr}$ ($u(0,t) = u(2 H_{dr}, t) = 0$) with uniform initial $u_0$, separation of variables $u(z, t) = \sum_{n=0}^{\infty} A_n \sin\!\left(\frac{M_n z}{H_{dr}}\right) e^{-M_n^2 T_v}$ with $M_n = \frac{\pi}{2}(2n + 1)$ and $T_v = c_v t / H_{dr}^2$ integrates across layer depth to the exact average degree of consolidation:

$$U(T_v) = 1 - \sum_{n=0}^{\infty} \frac{2}{M_n^2}\,e^{-M_n^2 T_v}.$$

At early times ($T_v \le 0.28$, $U \le 60\%$), the top and bottom drainage boundaries act as semi-infinite diffusion fronts whose similarity solution gives $U \approx \sqrt{4 T_v / \pi}$ (exact to $<1\%$, producing $T_v = 0.197$ at $U = 50\%$); at late times ($U > 60\%$), the $n = 0$ mode dominates, yielding exponential decay $1 - U \approx \frac{8}{\pi^2} e^{-(\pi^2/4) T_v}$.

## 5. Worked Example: Submerged Footing, Boussinesq Stress Bulb, and Consolidation Settlement

1. **Bearing capacity:** A $B = 2.60\text{ m}$ square footing ($D_f = 1.20\text{ m}$) with water table at $z_w = D_f$ ($\gamma_{\text{dry}} = 17.5\text{ kN/m}^3$, $\gamma_{\text{sat}} = 19.2\text{ kN/m}^3$, $c' = 15.0\text{ kPa}$, $N_c = 25.13$, $N_q = 12.72$, $N_\gamma = 9.70$) has $\bar{q} = 21.0\text{ kPa}$, $\gamma' = 9.39\text{ kN/m}^3$, and $q_u = 490.04 + 267.12 + 94.73 = 851.88\text{ kPa}$, giving $Q_{\text{all}} = (851.88/3.0)(2.60)^2 = 1919.6\text{ kN}$.
2. **OC-to-NC consolidation and $t_{50}$:** A $4.00\text{ m}$ clay layer ($e_0 = 0.90$, $C_r = 0.045$, $C_c = 0.30$, $\sigma'_0 = 100\text{ kPa}$, $\sigma'_p = 130\text{ kPa}$, $\Delta\sigma' = 70\text{ kPa}$) settles $\Delta H = \frac{4000}{1.90}\left[0.045\log_{10}(1.30) + 0.30\log_{10}(170/130)\right] = 84.53\text{ mm}$. With double drainage $H_{dr} = 2.00\text{ m}$ and $c_v = 2.50\text{ m}^2/\text{yr}$, $t_{50} = 0.197(4.00)/2.50 \times 365 = 115.0\text{ days}$.
3. **Boussinesq stress bulb coupled to NC clay:** Beneath a flexible circular storage tank of radius $R = 3.00\text{ m}$ applying $q_0 = 160.0\text{ kPa}$, the exact Boussinesq influence factor at depth $z = 4.00\text{ m}$ ($R/z = 0.75$) is $I_z = 1 - \left[1 + 0.75^2\right]^{-3/2} = 1 - 0.512 = 0.488$, delivering $\Delta\sigma_z = 78.08\text{ kPa}$ to an underlying $3.00\text{ m}$ normally consolidated clay stratum ($e_0 = 0.85$, $C_c = 0.28$, $\sigma'_0 = 90.0\text{ kPa}$) and producing primary settlement $\Delta H = \frac{3000}{1.85}(0.28)\log_{10}\!\left(\frac{168.08}{90.0}\right) = 123.2\text{ mm}$.

## 6. Quantitative Scaling & Regime Comparison Table

| Foundation / Soil Regime | Governing Parameter | Analytical Scaling Law | Geotechnical Consequence |
| --- | --- | --- | --- |
| Drained sand bearing ($c' = 0$) | Friction angle $\phi'$, width $B$ | $N_q = e^{\pi\tan\phi'}\tan^2(45^\circ+\phi'/2)$; $q_u \propto B$ | Widening $B$ raises $q_u$ linearly; rising groundwater halves $\gamma'$ wedge term |
| Eccentric footing (kern vs. Meyerhof) | $e_B / B$ ratio | $B' = B - 2 e_B$; lift-off if $e_B > B/6$ | Eccentricity shrinks both effective bearing area and self-weight shear wedge |
| Boussinesq pressure bulb | Depth ratio $z / R$ | $I_z = 1 - [1 + (R/z)^2]^{-3/2} \sim \frac{3}{2}(R/z)^2$ | Wide mats project significant stress much deeper into soft clays than narrow footings |
| OC vs. NC clay settlement | $\text{OCR} = \sigma'_p / \sigma'_0$ | $C_r \approx (0.1\text{–}0.2) C_c$ | Exceeding $\sigma'_p$ triggers a $5\times$–$10\times$ jump in incremental compressibility |
| Early vs. late consolidation rate | $T_v = c_v t / H_{dr}^2$ | $U \approx \sqrt{4T_v/\pi}$ ($U \le 60\%$), $t \propto H_{dr}^2$ | Sand seams cutting $H_{dr}$ in half accelerate consolidation by $4\times$ |
| Elastic vs. consolidation settlement | Soil permeability $k$ & drainage | $S_e \propto q_0 B / E_s$ (instant); $S_c(t) \propto U(T_v)\Delta H$ | Sands settle during construction; soft clays settle over months to decades |

## 7. Model Breakdown & Field Confounders

Terzaghi bearing capacity, Boussinesq elasticity, and 1D consolidation equations break down under four field confounders:
1. **Local/punching shear and layered soil stiffness:** Loose sands ($D_r < 35\%$) and soft clays compress plastically prior to full general-shear log-spiral mobilization, requiring reduced strength parameters; stiff crust layers overlying soft clay spread Boussinesq stress more widely than homogeneous elasticity predicts (Burmister layered effect), whereas soft soil over shallow rock concentrates vertical stress.
2. **3D radial drainage and horizontal smear lenses:** Natural varved clays often exhibit $k_h \gg k_v$ ($3\times$–$10\times$), accelerating field consolidation well beyond 1D vertical $c_v$ laboratory predictions unless horizontal radial drainage (Barron theory) is modeled.
3. **Sample disturbance and secondary creep compression ($C_\alpha$):** Tube-sampling disturbance rounds the laboratory $e$-$\log\sigma'$ yield knee, lowering apparent $\sigma'_p$ and $C_c$, while organic or plastic clays continue settling linearly in $\log t$ after excess pore pressure dissipates.
4. **Non-operational scope boundaries:** All bearing factors, footing footprints, and clay consolidation curves above are synthetic instructional models; PE structural/geotechnical stamping, field boring sign-offs, and municipal building-permit approvals are strictly excluded.
