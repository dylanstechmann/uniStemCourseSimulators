# Cumulative Synthesis: Coupled Thermal-Fluid-Structural Verification Budget & Mesh-vs-Walltime Trade-Offs

## Learning aims

Treating CFD mesh spacing, conjugate heat transfer, thermo-elastic FEA stress, GCI verification, and sparse solver runtime as disconnected homework topics hides the brutal nonlinear trade-offs that govern real multiphysics engineering campaigns! Halving 3D grid spacing $h \to h/2$ does not merely cut second-order discretization error $4\times$—it explodes fine-mesh DOF count by **$8\times$** in 3D, multiplying an AMG-preconditioned solver's walltime by $8^{1.15} = 10.93\times$ and blowing up an unpreconditioned iterative or sparse-direct solver's walltime by **$8^{1.70} = 34.30\times$**! Conversely, inside a liquid-cooled channel, mild microchannel mineral fouling that cuts convective heat-transfer coefficient $h$ while heat flux $q''$ rises triggers a **two-link thermal-to-structural cascade**: coolant interface temperature $T_{\mathrm{int}}$ breaches subcooled boiling limits AND elevated mean solid temperature $\Delta T_{\mathrm{mean}}$ drives constrained biaxial thermal stress past the structural yield safety factor simultaneously!

This cumulative synthesis module derives the **3D mesh-refinement walltime scaling law** ($t_{\mathrm{wall}} \propto h^{-3\gamma}$), quantifies exact **multi-link screen flips** around Week 13 rehearsal workflow `R_MP_1` under both a **coupled cooling-fouling upset** and a **3D uniform mesh-refinement upset**, derives the exact minimum cooling restoration floor $h_{\min}$ needed to recover both `cht_thermal` and `thermo_structural` margins simultaneously, and delineates clearly what steady 1D/algebraic multiphysics synthesis establishes versus what demands full 3D nonlinear coupled simulation and licensed engineering review.

## Coupled multiphysics feedback architecture and mesh-versus-walltime Pareto frontier

Inspect the three primary system-level couplings tying together all five verification links (`cfd_numerics`, `cht_thermal`, `thermo_structural`, `vv_gci`, `compute_econ`) of the actively cooled multiphysics benchmark:

1. **3D mesh-refinement accuracy versus walltime explosion ($h \downarrow \implies \mathrm{GCI} \downarrow\downarrow,\ t_{\mathrm{wall}} \uparrow\uparrow\uparrow$):**
   In $d = 3$ spatial dimensions, uniform grid refinement by linear ratio $r_g = h_0 / h > 1$ scales total degrees of freedom cubically ($N_{\mathrm{DOF}} = N_0\,r_g^3$). Feeding $N_{\mathrm{DOF}}$ into the solver complexity law $t_{\mathrm{wall}} \propto N_{\mathrm{DOF}}^\gamma$ (with constant node count and efficiency) yields the unforgiving **3D refinement walltime multiplier**:

$$
\frac{t_{\mathrm{wall}}(h_0 / r_g)}{t_{\mathrm{wall}}(h_0)} = \left(r_g^3\right)^{\gamma} = r_g^{3\gamma}, \qquad \frac{\mathrm{GCI}(h_0 / r_g)}{\mathrm{GCI}(h_0)} = r_g^{-p}.
$$

   Compare two solver technologies when halving 3D mesh spacing ($r_g = 2$, $8\times$ DOFs) to reduce second-order GCI error by $4\times$:
   - **AMG-preconditioned Krylov solver ($\gamma = 1.15$):** Walltime rises by $2^{3 \times 1.15} = 8^{1.15} = 10.928\times$—steep, yet tractable with targeted local mesh adaptation or extra MPI nodes!
   - **Unpreconditioned CG / sparse direct LU ($\gamma = 1.70$):** Walltime explodes by $2^{3 \times 1.70} = 8^{1.70} = 34.297\times$—more than **$3.1\times$ worse** than AMG on just a single $2\times$ mesh halving! Trying to verify a 3D multiphysics grid triplet ($h, h/2, h/4$) without AMG preconditioning quickly crosses from hours into weeks!

2. **CHT-to-structural thermal-stress cascade ($h \downarrow, q'' \uparrow \implies T_{\mathrm{int}}, T_{\max} \uparrow \implies \sigma_{\mathrm{vM}} \uparrow \implies \mathrm{SF}_y \downarrow$):**
   Because solid thermo-elastic membrane stress $\sigma_{\mathrm{th,m}} = 0.40\,E\alpha\Delta T_{\mathrm{mean}}/(1-\nu)$ scales linearly with wall temperature rise above reference $T_{\mathrm{ref}}$, degradation in Link 2 (`cht_thermal`) propagates directly into Link 3 (`thermo_structural`)! Worse still, in real cold plates, wall-resolved CFD errors from a sloppy near-wall mesh ($y^+ \in (5, 30)$ buffer layer, Link 1!) bias predicted $h$ by $\pm 20$–$35\%$, which corrupts $T_{\mathrm{int}}$ and injects hidden thermo-elastic stress bias downstream!

3. **Element order versus DOF count Pareto dominance (Q8 vs. locked Q4):**
   Notice why `P_MP_2` (quadratic Q8 elements on a clean AMG open-source stack) beats BOTH `P_MP_1` (cheap locked linear Q4) and `P_MP_4` (verified physics on an unpreconditioned proprietary solver)! Upgrading from Q4 to Q8 eliminates shear locking completely while increasing convergence rate from $O(h)$ to $O(h^2)$ in stress—achieving $\mathrm{GCI} < 0.5\%$ with far fewer DOFs than brute-force uniform Q4 refinement!

## Derivation: exact upset screen-flip equations and thermal-structural restoration floor

Starting from nominal all-pass rehearsal workflow `R_MP_1` ($q'' = 240.0\ \mathrm{kW/m^2}$, $h = 5000.0\ \mathrm{W/(m^2\cdot K)}$, $t_w = 4.0\ \mathrm{mm}$, $k_s = 120.0\ \mathrm{W/(m\cdot K)}$, $T_b = 305.0\ \mathrm{K}$, $T_{\mathrm{ref}} = 295.0\ \mathrm{K}$, $E = 110{,}000\ \mathrm{MPa}$, $\nu = 0.34$, $\alpha = 17.0\ \mathrm{ppm/K}$, $p_c = 1.20\ \mathrm{MPa}$, $L_s = 24.0\ \mathrm{mm}$, $\sigma_y = 210.0\ \mathrm{MPa}$, $T_{\mathrm{int}} = 353.00\ \mathrm{K}$, $T_{\max} = 361.00\ \mathrm{K}$, $\sigma_{\mathrm{vM}} = 103.20\ \mathrm{MPa}$, $\mathrm{SF}_y = 2.035$, $N_{\mathrm{DOF}} = 1.20\ \mathrm{M}$, $\gamma = 1.15$, $t_{\mathrm{wall}} = 2.176\ \mathrm{h}$, $\mathrm{LCPS} = 64.89\ \mathrm{CU/case}$):

### 1. Minimum convective restoration coefficient ($h_{\min}$) under heat-flux & fouling upset

Suppose channel fouling and power surge drive heat flux up to $q''_{\mathrm{up}}$ (in $\mathrm{W/m^2}$) while cutting convection to $h'$. Enforcing the subcooled coolant boiling ceiling $T_{\mathrm{int}} = T_b + q''_{\mathrm{up}}/h \le T_{\mathrm{int,max}}$ ($365.0\ \mathrm{K}$) and the solid alloy peak ceiling $T_{\max} = T_b + q''_{\mathrm{up}}(1/h + t_w/k_s) \le T_{\max,\mathrm{cap}}$ ($420.0\ \mathrm{K}$) yields two explicit convective floors:

$$
h_{\min,\mathrm{int}} = \frac{q''_{\mathrm{up}}}{T_{\mathrm{int,max}} - T_b}, \qquad h_{\min,\mathrm{solid}} = \frac{q''_{\mathrm{up}}}{\left(T_{\max,\mathrm{cap}} - T_b\right) - q''_{\mathrm{up}}\,t_w / k_s}, \qquad h_{\min} = \max\!\left(h_{\min,\mathrm{int}},\ h_{\min,\mathrm{solid}}\right).
$$

Checking whether restoring $h = h_{\min}$ simultaneously restores Link 3's structural safety factor $\mathrm{SF}_y = \sigma_y / \sigma_{\mathrm{vM}}(h_{\min}) \ge 1.50$ determines immediately whether cooling restoration alone suffices or whether wall thickness / alloy yield strength must ALSO be redesigned!

### 2. Fine-mesh budget ceiling ($N_{\mathrm{DOF},\max}$) under fixed overnight walltime

Inverting the parallel walltime law $t_{\mathrm{wall}} = t_{\mathrm{ref}}\,N_{\mathrm{DOF}}^\gamma / (60 N_{\mathrm{nodes}} \eta_{\mathrm{par}}) \le t_{\max}$ exposes the hard DOF ceiling achievable within an overnight $t_{\max} = 8.00\ \mathrm{h}$ window:

$$
N_{\mathrm{DOF},\max} = \left(\frac{60.0\,N_{\mathrm{nodes}}\,\eta_{\mathrm{par}}\,t_{\max}}{t_{\mathrm{ref}}}\right)^{1/\gamma}.
$$

Notice how sensitive $N_{\mathrm{DOF},\max}$ is to solver exponent $\gamma$: at $N_{\mathrm{nodes}} = 2$, $\eta_{\mathrm{par}} = 0.85$, $t_{\mathrm{ref}} = 180\ \mathrm{min}$, and $t_{\max} = 8.00\ \mathrm{h}$, the ratio inside parentheses equals $4.5333$, giving $N_{\mathrm{DOF},\max} = 4.5333^{1/1.15} = 3.72\ \mathrm{M}$ DOFs under AMG versus just $4.5333^{1/1.70} = 2.44\ \mathrm{M}$ DOFs under an unpreconditioned solver!

## Fully worked example

Quantify the 3D refinement walltime factor and both coupled multi-link upsets directly on rehearsal workflow **R_MP_1**.

1. **3D uniform mesh-halving walltime multiplier ($r_g = 2$, $8\times$ DOFs):**
   - With AMG preconditioning ($\gamma = 1.15$):

$$
\frac{t_{\mathrm{wall}}(h/2)}{t_{\mathrm{wall}}(h)} = 8^{1.15} = 10.928\ \text{fold!}
$$

   - With an unpreconditioned solver ($\gamma = 1.70$): $8^{1.70} = 34.297\ \text{fold}$ ($3.14\times$ slower than AMG!).
   - Applying this $8\times$ 3D refinement directly to `R_MP_1` ($N_{\mathrm{DOF}}: 1.20 \to 9.60\ \mathrm{M}$ on the same $2$-node AMG cluster) drives walltime from $2.176\ \mathrm{h}$ up to $t_{\mathrm{wall}}' = 2.176 \times 10.928 = 23.784\ \mathrm{h} > 8.00\ \mathrm{h}$, pushing per-run energy to $C_{\mathrm{run}}' = 190.27\ \mathrm{CU/case}$ and total cost to $\mathrm{LCPS}' = 47.48 + 190.27 = 237.75\ \mathrm{CU/case} > 120.0$ (**`compute_econ` FAIL**)! Rather than refining uniformly everywhere in 3D, use targeted local mesh grading around high-gradient fillets and boundary layers!

2. **Coupled heat-flux and channel-fouling upset on `R_MP_1` ($q'' = 280.0\ \mathrm{kW/m^2}$, $h = 2400.0\ \mathrm{W/(m^2\cdot K)}$):**
   - **Link 2 (`cht_thermal`):**
     - $T_{\mathrm{int}}' = 305.0 + 280{,}000 / 2400 = 305.0 + 116.67 = 421.67\ \mathrm{K} > 365.0\ \mathrm{K}$!
     - $T_{\max}' = 421.67 + 280{,}000(0.004)/120 = 421.67 + 9.33 = 431.00\ \mathrm{K} > 420.0\ \mathrm{K}$ (**`cht_thermal` FAIL**!).
     - $\Delta T_{\mathrm{grad}}' = 9.333\ \mathrm{K}$, $\Delta T_{\mathrm{mean}}' = 426.33 - 295.0 = 131.33\ \mathrm{K}$ (more than double nominal $62.0\ \mathrm{K}$!).
   - **Link 3 (`thermo_structural`):**
     - $\sigma_{\mathrm{th,m}}' = 0.40(110{,}000)(17.0 \times 10^{-6})(131.33)/0.66 = 148.84\ \mathrm{MPa}$.
     - $\sigma_{\mathrm{th,b}}' = 110{,}000(17.0 \times 10^{-6})(9.333)/(2 \times 0.66) = 13.22\ \mathrm{MPa}$.
     - $\sigma_p = 21.60\ \mathrm{MPa}$ (unchanged).
     - Combined peak stress and safety factor:

$$
\sigma_{\mathrm{vM}}' = 148.84 + 13.22 + 21.60 = 183.67\ \mathrm{MPa}, \qquad \mathrm{SF}_y' = \frac{210.0}{183.67} = 1.143 < 1.50\ (\textbf{thermo\_structural FAIL!}).
$$

   *(Check milder fouling variant: if $q'' = 280.0\ \mathrm{kW/m^2}$ and $h = 3200.0\ \mathrm{W/(m^2\cdot K)}$, then $T_{\mathrm{int}} = 392.50\ \mathrm{K}$, $T_{\max} = 401.83\ \mathrm{K}$, $\Delta T_{\mathrm{mean}} = 102.17\ \mathrm{K}$, $\sigma_{\mathrm{vM}} = 115.79 + 13.22 + 21.60 = 150.61\ \mathrm{MPa}$, and $\mathrm{SF}_y = 210.0 / 150.61 = 1.394 < 1.50$—still failing BOTH links!)*

3. **Exact cooling restoration floor ($h_{\min}$) at $q'' = 280.0\ \mathrm{kW/m^2}$:**
   - Interface boiling ceiling ($T_{\mathrm{int}} \le 365.0\ \mathrm{K}$):

$$
h_{\min,\mathrm{int}} = \frac{280{,}000}{365.0 - 305.0} = \frac{280{,}000}{60.0} = 4666.7\ \mathrm{W/(m^2\cdot K)}.
$$

   - Solid temperature ceiling ($T_{\max} \le 420.0\ \mathrm{K}$): $h_{\min,\mathrm{solid}} = 280{,}000 / (115.0 - 9.333) = 2649.8\ \mathrm{W/(m^2\cdot K)}$—strictly less demanding than $h_{\min,\mathrm{int}}$!
   - Auditing Link 3 right at $h = 4666.7\ \mathrm{W/(m^2\cdot K)}$ gives $T_{\mathrm{int}} = 365.00\ \mathrm{K}$, $T_{\max} = 374.33\ \mathrm{K}$, $\Delta T_{\mathrm{mean}} = 74.67\ \mathrm{K}$, $\sigma_{\mathrm{vM}} = 84.62 + 13.22 + 21.60 = 119.44\ \mathrm{MPa}$, and $\mathrm{SF}_y = 210.0 / 119.44 = 1.758 \ge 1.50$—confirming that restoring coolant flow to $h \ge 4667\ \mathrm{W/(m^2\cdot K)}$ clears BOTH thermal and structural screens simultaneously!

## Regimes, assumptions, and non-operational scope boundaries

This steady 1D/algebraic multiphysics synthesis proves conservation closure, 3D refinement walltime scaling, and coupled fouling screen-flip thresholds—nothing beyond that scope. It does **not** resolve 3D turbulent horseshoe vortices at manifold bends, subcooled nucleate boiling two-phase dryout, cyclic thermal-fatigue ratcheting (Coffin–Manson low-cycle fatigue), brazed-joint fracture mechanics, or transient start-up thermal shock. Every synthesis calculation in this personal hobby and learning open-source STEM module is strictly `synthetic-original` AI-assisted educational analysis (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no Professional Engineer (PE) structural or thermal design stamp, no ASME BPVC Section VIII or nuclear component qualification, no FAA/EASA flight-hardware certification, no university academic credit, and no HR credentialing**.
