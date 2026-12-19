# Foundation Seepage, Underdrainage, and Utility Trenching

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no OSHA trenching authorization or dewatering permit compliance.

## 1. 2D Flow-Net Darcy Seepage and Exit Piping Safety

Excavations and retaining cutoff walls intersecting groundwater tables induce steady 2D saturated seepage governed by Laplace's equation ($\nabla^2 h = 0$) in isotropic homogeneous media. Graphical or numerical solutions construct orthogonal families of $N_f$ flow channels and $N_d$ equal head-loss equipotential drops across total head difference $\Delta H$. Total volumetric seepage flow $Q$ along cutoff wall length $L$ with hydraulic conductivity $k$ is:

$$q = k\,\Delta H\,\frac{N_f}{N_d}\quad [\text{m}^2/\text{s}], \qquad Q = q\,L\times 1000\quad [\text{L/s}].$$

Because each equipotential drop dissipates identical head $\Delta H / N_d$, the exit hydraulic gradient $i_e = \frac{\Delta H}{N_d\,l_{\text{exit}}}$ peaks immediately adjacent to the downstream face of the sheet pile where the final flow-net square has shortest exit length $l_{\text{exit}}$. When upward seepage drag balances submerged soil grain weight, effective intergranular stress drops to zero and sand boils (piping failure) initiate at critical gradient $i_c = (G_s - 1)/(1 + e)$, defining piping safety factor $FS_{\text{pipe}} = i_c / i_e$.

## 2. Terzaghi Granular Underdrain Filter Criteria

Subsurface foundation drains and retaining-wall heel collectors require graded granular filters that simultaneously stop base-soil fines from washing into perforated pipes (piping/retention stability) while providing ample pore space to prevent backpressure buildup (permeability criterion):

$$D_{15,\text{filter}} \le 5\,d_{85,\text{soil}} \quad (\text{retention}), \qquad D_{15,\text{filter}} \ge 5\,d_{15,\text{soil}} \quad (\text{permeability}).$$

## 3. Braced Trench Earth Pressures and Marston Conduit Arching

Unlike cantilevered retaining walls that tilt freely outward to mobilize a triangular Rankine wedge, braced utility trenches use rigid upper struts that restrain top movement and arch lateral earth stresses upward. The Terzaghi–Peck apparent pressure envelope for braced sand cuts of depth $H$ models a uniform rectangular pressure $p_a = 0.65\,K_a\,\gamma\,H$, allocating tributary strut loads across horizontal spacing $s_h$ and strut levels. Below backfill surface, narrow-trench rigid conduits experience Marston positive soil arching: upward shear friction mobilized along stationary native trench walls carries part of the settling soil prism weight, reducing conduit vertical load below $\gamma B_d H$.

## 4. Worked Example: Flow-Net Seepage, Piping, and Braced Trench Strut

1. **Seepage and piping:** A $40.0\text{ m}$ cutoff wall ($N_f = 4$, $N_d = 10$, $\Delta H = 5.20\text{ m}$, $k = 4.50\times 10^{-5}\text{ m/s}$, $l_{\text{exit}} = 1.80\text{ m}$, $G_s = 2.68$, $e = 0.68$) produces $Q = 4.50\times 10^{-5}(5.20)(0.4)(40.0)(1000) = 3.744\text{ L/s}$, $i_c = 1.68/1.68 = 1.000$, $i_e = 5.20/18.0 = 0.2889$, and $FS_{\text{pipe}} = 3.462$.
2. **Filter and trench:** Protecting soil with $d_{85} = 0.42\text{ mm}$ and $d_{15} = 0.060\text{ mm}$ bounds filter $D_{15} \in [0.30, 2.10]\text{ mm}$. A two-level braced sand trench ($H = 4.50\text{ m}$, $K_a = 0.333$, $\gamma = 18.8\text{ kN/m}^3$, $s_h = 3.00\text{ m}$) yields $p_a = 0.65(0.333)(18.8)(4.50) = 18.31\text{ kPa}$ and strut load $0.5(18.31)(4.50)(3.00) = 123.6\text{ kN}$.

## 5. Model Assumptions and Scope Boundaries

Isotropic Darcy flow nets break down in strongly stratified silt/clay lenses ($k_h \gg k_v$), requiring coordinate transformation $\tilde{x} = x\sqrt{k_v/k_h}$. Braced-cut apparent envelopes represent maximum measured strut bounds rather than exact instantaneous stresses. OSHA excavation sign-off and field dewatering permits remain strictly excluded.
