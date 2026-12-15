# Steel Tension, Compression Buckling, and Bolted/Welded Connections

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or weld fabrication sign-off.

## 1. Tension Members: Yielding vs. Shear-Lag Fracture

Axial steel tension members must satisfy both ductile gross-section yielding ($\phi_t = 0.90$) and brittle net-section fracture across bolt holes ($\phi_t = 0.75$):

$$\phi_t P_{n,\text{yield}} = 0.90\,F_y\,A_g, \qquad \phi_t P_{n,\text{rupture}} = 0.75\,F_u\,U\,A_n,$$

where $A_g$ is gross area, $A_n$ is net area deducting bolt holes, and shear-lag factor $U \le 1.0$ accounts for non-uniform stress concentration when load enters only part of the cross section (such as a single angle leg bolted to a gusset). Block shear rupture along combined tension and shear planes provides an additional end-connection limit state.

## 2. AISC Euler–Johnson Flexural Column Buckling

Real hot-rolled steel columns exhibit thermal residual stresses from uneven mill cooling plus small initial out-of-straightness. Consequently, intermediate-slenderness columns yield prematurely in compressed flange tips before reaching ideal elastic Euler buckling stress $F_e = \frac{\pi^2 E}{(KL/r)^2}$. Using governing effective slenderness ratio $KL/r$ (comparing strong and weak axes $K_x L_x / r_x$ vs. $K_y L_y / r_y$), the inelastic-to-elastic transition threshold occurs at $KL/r = 4.71\sqrt{E/F_y}$ (or $F_y / F_e = 2.25$):

$$F_{cr} = \begin{cases} \left(0.658^{F_y / F_e}\right) F_y, & \dfrac{KL}{r} \le 4.71\sqrt{\dfrac{E}{F_y}}\quad (\text{inelastic}), \\[8pt] 0.877\,F_e, & \dfrac{KL}{r} > 4.71\sqrt{\dfrac{E}{F_y}}\quad (\text{elastic}), \end{cases} \qquad \phi_c P_n = 0.90\,F_{cr}\,A_g.$$

Notice that in the elastic buckling regime, raising steel yield grade $F_y$ does not increase column capacity $0.877 F_e A_g$ because stability is governed solely by elastic modulus $E$ and geometry $KL/r$.

## 3. Bolted Shear-Bearing vs. Slip-Critical Joints and Fillet Welds

For high-strength bolted joints ($\phi = 0.75$), bearing-type connections check bolt shear across $m$ shear planes ($R_n = m\,F_{nv}\,A_b$) against plate bolt-hole bearing and tear-out ($R_n = \min(1.2 L_c t F_u,\, 2.4 d t F_u)$). Where cyclic load reversal, fatigue, or oversized holes demand zero service-load joint slip, slip-critical connections rely on pretensioned clamping friction rather than bolt-shank bearing.

Fillet welds of leg size $w$ fail in shear across the minimum $45^\circ$ effective throat thickness $t_e = 0.707\,w$. For electrode tensile strength $F_{\text{EXX}}$, design shear capacity over total weld length $L_w$ ($\phi_w = 0.75$) is:

$$\phi_w R_n = 0.75\,(0.60\,F_{\text{EXX}})\,(0.707\,w\,L_w).$$

## 4. Worked Example: Column Buckling Regimes and Fillet Weld Sizing

Consider steel with $F_y = 345\text{ MPa}$, $E = 200{,}000\text{ MPa}$ (transition $4.71\sqrt{200{,}000/345} = 113.4$), and section area $A_g = 9200\text{ mm}^2$:
1. **Inelastic column ($KL/r = 72.0 \le 113.4$):** $F_e = \pi^2(200{,}000)/72.0^2 = 380.77\text{ MPa}$, $F_{cr} = (0.658^{345/380.77})(345) = 236.22\text{ MPa}$, giving $\phi_c P_n = 0.90(236.22)(9200)\times 10^{-3} = 1955.9\text{ kN}$.
2. **Elastic column ($KL/r = 135.0 > 113.4$):** $F_e = \pi^2(200{,}000)/135.0^2 = 108.31\text{ MPa}$, $F_{cr} = 0.877(108.31) = 94.99\text{ MPa}$, giving $\phi_c P_n = 786.5\text{ kN}$.
3. **Fillet weld length:** Transferring $P_u = 540.0\text{ kN}$ via $w = 8.00\text{ mm}$ E70 welds ($F_{\text{EXX}} = 480\text{ MPa}$) yields unit resistance $0.75(288)(5.656) = 1221.7\text{ N/mm}$ and required length $L_w = 540{,}000 / 1221.7 = 442.0\text{ mm}$.

## 5. Model Assumptions and Scope Boundaries

Flexural buckling equations assume compact non-slender elements without local flange/web buckling or torsional-flexural warping, and concentric axial loading without second-order bending moment interaction. Real weld procedures, bolt pretension inspection, and member fabrication require certified shop standards beyond this synthetic package.
