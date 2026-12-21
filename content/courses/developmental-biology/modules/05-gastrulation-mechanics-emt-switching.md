# Gastrulation Mechanics, Convergent Extension, Differential Adhesion, and EMT Bistability

**Course:** Developmental Biology (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, oncology, dosing, or wet-lab claims.

## 1. Area-Conserving Convergent Extension Kinematics

During chordate and vertebrate gastrulation, axial and paraxial mesoderm dramatically narrow along the mediolateral (ML) axis while elongating along the anteroposterior (AP) axis via **convergent extension**—driven by polarized mediolateral cell intercalation and planar cell polarity (Wnt/PCP) signaling. Treating a planar mesodermal sheet of initial AP length $L_0$, ML width $W_0$, and uniform thickness $h$ as incompressible and area-conserving ($L_0 W_0 = L_f W_f$), an elongation stretch ratio $\lambda_{\text{AP}} = L_f / L_0 > 1$ forces reciprocal mediolateral narrowing:

$$W_f = \frac{W_0}{\lambda_{\text{AP}}}, \qquad \varepsilon_{\text{AP}} = \ln\!\left(\frac{L_f}{L_0}\right), \qquad \varepsilon_{\text{ML}} = -\varepsilon_{\text{AP}}.$$

Under full 3D volume conservation ($L_0 W_0 h_0 = L_f W_f h_f$), $\lambda_{\text{AP}}\lambda_{\text{ML}}\lambda_h = 1$, distinguishing polarized convergent intercalation ($\lambda_{\text{ML}} < 1$ at fixed $h$) from isotropic sheet thinning (**epiboly**, where $\lambda_h < 1$ drives $\lambda_{\text{AP}} = \lambda_{\text{ML}} > 1$). Simultaneously, germ-layer sorting obeys Steinberg's **Differential Adhesion Hypothesis (DAH)** and **Differential Interfacial Tension Hypothesis (DITH)**: at each cell–cell junction, effective interfacial tension $\gamma_{\text{eff}} = 2\beta_{\text{cortex}} - J_{\text{adh}}$ pits actomyosin cortical tension $\beta_{\text{cortex}}$ against cadherin adhesion energy $J_{\text{adh}}$, so tissue $A$ engulfs tissue $B$ whenever $\sigma_A < \sigma_B$ and $\gamma_{AB} < \sigma_B - \sigma_A$.

## 2. First-Principles Derivation: EMT Tristable Circuit, Vertex-Model Energy, and Apical Buckling Curvature

### 2.1 Snail–miR-34 / ZEB–miR-200 Tristable EMT Toggle-Switch ODE

Ingression through the primitive streak and neural crest delamination rely on the **epithelial-to-mesenchymal transition (EMT)**, in which cells downregulate E-cadherin (*CDH1*) adherens junctions and acquire migratory polarity. Core developmental EMT networks wire two coupled double-negative feedback modules—**Snail ($S$) $\dashv\vdash$ miR-34 ($\mu_{34}$)** and **ZEB ($Z$) $\dashv\vdash$ miR-200 ($\mu_{200}$)**—augmented by **ZEB transcriptional self-activation** (Lu et al., 2013):

$$\frac{dS}{dt} = g_S\,H^-( \mu_{34} )\,H^+(I_{\text{ext}}) - k_S S, \qquad \frac{d\mu_{34}}{dt} = g_{34}\,H^-(S)\,H^-(Z) - k_{34}\mu_{34},$$

$$\frac{dZ}{dt} = g_Z\,H^+_{\text{self}}(Z)\,H^-( \mu_{200} )\,H^+(S) - k_Z Z, \qquad \frac{d\mu_{200}}{dt} = g_{200}\,H^-(Z)\,H^-(S) - k_{200}\mu_{200},$$

where shifted Hill functions $H^-(X) = \frac{1 + \lambda^- (X/K)^n}{1 + (X/K)^n}$ ($\lambda^- < 1$) and $H^+(X) = \frac{1 + \lambda^+ (X/K)^n}{1 + (X/K)^n}$ ($\lambda^+ > 1$) encode graded repression and activation under inductive FGF/TGF-$\beta$ input $I_{\text{ext}}$. Downstream junctional E-cadherin $E$ responds to Snail and ZEB via cooperative Hill repression:

$$\frac{dE}{dt} = \frac{k_E}{1 + (S / K_S)^{n_E}} - \gamma_E E.$$

Why does this coupled motif produce **tristability** rather than simple bistability? Projecting fast microRNA kinetics onto the slow $(Z, \mu_{200})$ nullclines shows:
1. **Pure mutual inhibition ($Z \dashv\vdash \mu_{200}$ without self-activation):** The two monotonic Hill nullclines intersect at most three times—yielding two stable attractors (**Epithelial** $E$: low $Z$, high $\mu_{200}$; **Mesenchymal** $M$: high $Z$, low $\mu_{200}$) separated by one unstable saddle.
2. **Adding ZEB auto-activation ($H^+_{\text{self}}(Z)$):** The $dZ/dt = 0$ nullcline folds into an S-shape with an intermediate plateau, creating **five intersections**—**three stable attractors** ($E$, intermediate **hybrid $E/M$** with co-expressed cadherins and motility, and full $M$) separated by two saddles.
3. **Sequential hysteresis:** As inductive signal $I_{\text{ext}}$ rises past the first saddle-node bifurcation $I_1$, cells jump from $E \to E/M$ (enabling collective sheet migration); pushing past $I_2 > I_1$ drives $E/M \to M$ (individual ingression). Reversing $I_{\text{ext}}$ exhibits wide hysteresis so cells remain mesenchymal even when $I_{\text{ext}}$ subsides below $I_1$.

### 2.2 Vertex-Model Apical-Constriction Energy Minimization and Tissue Rigidity

To connect junctional tension and adhesion directly to cell packing and gastrulation flow, model a confluent 2D epithelial monolayer as a polygonal tiling whose mechanical energy is:

$$E = \sum_{\alpha} \left[ K_A\left(A_\alpha - A_0\right)^2 + K_P\,P_\alpha^2 \right] + \sum_{\langle i, j\rangle} \Lambda_{ij}\,\ell_{ij},$$

where $A_\alpha$ and $P_\alpha$ are the apical area and perimeter of cell $\alpha$, $K_A$ is area elasticity (reflecting 3D cytoplasmic incompressibility), $K_P$ is actomyosin perimeter contractility, and $\Lambda_{ij}$ is line tension along edge $\langle i, j\rangle$ of length $\ell_{ij}$ (negative when cadherin adhesion outweighs cortical tension). Assuming uniform line tension $\Lambda$ and noting each interior edge is shared by two cells ($\sum_{\langle i,j\rangle} \ell_{ij} = \frac{1}{2}\sum_\alpha P_\alpha$), define per-cell effective line tension $\Lambda_{\text{eff}} = \Lambda / 2$ so the per-cell energy reads:

$$E_{\text{cell}}(A, P) = K_A\left(A - A_0\right)^2 + K_P\,P^2 + \Lambda_{\text{eff}}\,P.$$

Completing the square in $P$ isolates the **preferred target perimeter** $P_0$:

$$E_{\text{cell}}(A, P) = K_A\left(A - A_0\right)^2 + K_P\left(P - P_0\right)^2 - K_P P_0^2, \qquad P_0 = -\frac{\Lambda_{\text{eff}}}{2 K_P}.$$

Taking first variations yields equilibrium hydrostatic pressure $\Pi_\alpha = -\frac{\partial E}{\partial A_\alpha} = -2 K_A(A_\alpha - A_0)$ and cortical tension $T_\alpha = \frac{\partial E}{\partial P_\alpha} = 2 K_P(P_\alpha - P_0)$. Nondimensionalizing by $\sqrt{A_0}$ defines the **target shape index**:

$$p_0 = \frac{P_0}{\sqrt{A_0}} = -\frac{\Lambda_{\text{eff}}}{2 K_P \sqrt{A_0}}.$$

For a regular $n$-gon of unit area, the perimeter is $p_n = \sqrt{4 n \tan(\pi/n)}$—giving $p_6 = 3.722$ for a hexagon and $p_5 = 3.812$ for a pentagon. Bi et al. (2015) proved that disordered confluent vertex networks undergo a **density-independent rigidity (jamming) transition** at $p_0^* \approx 3.81$: when $p_0 < p_0^*$, cells cannot simultaneously achieve $A_0$ and $P_0$, producing a positive energy barrier against T1 neighbor-exchange transitions (solid-like epithelium); when $p_0 > p_0^*$, the T1 barrier vanishes and the sheet fluidizes to permit rapid convergent extension! Conversely, Shroom/RhoGEF-driven **apical constriction** increases actomyosin contractility ($K_P$ up or $\Lambda_{\text{eff}}$ positive), collapsing $P_0$ and driving $A_\alpha$ sharply downward.

### 2.3 Geometric Wedge Radius and Elastic Sheet Buckling Curvature

When apical constriction shrinks apical cell width to $w_a < w_b$ across constant epithelial height $h$, neighboring trapezoidal wedges tile a circular arc of midline radius $R_{\text{curve}}$ spanning angle $\Delta\theta$ per cell:

$$w_a = \left(R_{\text{curve}} - \frac{h}{2}\right)\Delta\theta, \qquad w_b = \left(R_{\text{curve}} + \frac{h}{2}\right)\Delta\theta.$$

Adding and subtracting both identities gives $w_a + w_b = 2 R_{\text{curve}}\Delta\theta$ and $w_b - w_a = h\,\Delta\theta$. Eliminating $\Delta\theta$ yields the exact **geometric wedge radius and invagination curvature**:

$$R_{\text{curve}} = \frac{h\,(w_a + w_b)}{2\,(w_b - w_a)}, \qquad \kappa_{\text{geom}} = \frac{1}{R_{\text{curve}}} = \frac{2\,(w_b - w_a)}{h\,(w_a + w_b)}.$$

As $w_a \to 0$, $R_{\text{curve}} \to h/2$ (tightest cylindrical folding). Mechanically, treating the epithelial monolayer as a thin elastic plate of effective Young's modulus $E_{\text{eff}}$, Poisson ratio $\nu$, and bending rigidity $B = \frac{E_{\text{eff}} h^3}{12(1 - \nu^2)}$, an active apical-minus-basal tension differential $\Delta T = T_a - T_b$ creates an internal bending moment per unit width $M_{\text{apical}} = \frac{h}{2}\Delta T$. Minimizing total bending energy $U_b = \frac{1}{2} B \kappa^2 - M_{\text{apical}}\kappa$ with respect to curvature $\kappa$ ($\frac{dU_b}{d\kappa} = 0$) gives the equilibrium buckling curvature:

$$\kappa_{\text{eq}} = \frac{M_{\text{apical}}}{B} = \frac{6\,(1 - \nu^2)\,\Delta T}{E_{\text{eff}}\,h^2}.$$

Thus thinner epithelia ($h$ smaller) or softer lateral membranes ($E_{\text{eff}}$ smaller) buckle dramatically more sharply for the same apical actomyosin tension $\Delta T$.

## 3. Quantitative Scaling & Regime Comparison Table

| Gastrulation Mechanical / Regulatory Regime | Control Parameter | Governing Relation | Transition Threshold | Morphogenetic Phenotype |
| --- | --- | --- | --- | --- |
| Convergent extension (2D incompressible) | Stretch ratio $\lambda_{\text{AP}} = L_f / L_0$ | $W_f = W_0 / \lambda_{\text{AP}}$, $\varepsilon_{\text{ML}} = -\ln\lambda_{\text{AP}}$ | $\lambda_{\text{AP}} > 1$, $\lambda_h \approx 1$ | Axis elongation & mediolateral narrowing |
| Vertex-model tissue fluidization | Target shape index $p_0 = P_0 / \sqrt{A_0}$ | $P_0 = -\Lambda_{\text{eff}} / (2 K_P)$ | $p_0^* \approx 3.81$ (solid-to-fluid) | Zero T1 barrier enables rapid intercalation |
| Apical wedge invagination | Wedge taper $(w_b - w_a)/(w_a + w_b)$ | $R_{\text{curve}} = \frac{h(w_a + w_b)}{2(w_b - w_a)}$ | $w_a \to 0 \implies R_{\text{curve}} \to h/2$ | Ventral furrow / neural tube folding |
| Elastic plate bending balance | Active moment $M_{\text{apical}} = \frac{h}{2}\Delta T$ | $\kappa_{\text{eq}} = \frac{6(1 - \nu^2)\Delta T}{E_{\text{eff}} h^2}$ | $\kappa_{\text{eq}} R_0 \gtrsim 1$ | Spontaneous furrow buckling |
| Snail–ZEB–miR-200 EMT circuit | Inductive signal $I_{\text{ext}}$ + ZEB auto-activation | Coupled tristable Hill ODEs | Saddle-nodes $I_1 < I_2$ ($E \to E/M \to M$) | Collective migration ($E/M$) vs. ingression ($M$) |

## 4. Worked Example: Synthetic Convergent Extension, Apical Wedge Folding, and Elastic Curvature

Consider synthetic dorsal mesodermal model `SynthGast-5A` initially measuring $L_0 = 200.0\ \mu\text{m}$ (AP) by $W_0 = 450.0\ \mu\text{m}$ (ML) at constant thickness $h = 30.0\ \mu\text{m}$:

1. **Area-conserving convergent extension:** Polarized intercalation elongates the sheet to $L_f = 500.0\ \mu\text{m}$ ($\lambda_{\text{AP}} = 2.50$). At constant thickness, final width and Hencky strain are:
   $$W_f = \frac{450.0}{2.50} = 180.0\ \mu\text{m}, \qquad \varepsilon_{\text{AP}} = \ln(2.50) = +0.9163.$$
2. **Geometric wedge radius and required elastic tension:** Adjacent neural-plate cells of height $h = 24.0\ \mu\text{m}$ constrict apically from $w_b = 8.00\ \mu\text{m}$ to $w_a = 2.00\ \mu\text{m}$:
   $$R_{\text{curve}} = \frac{24.0\,(2.00 + 8.00)}{2\,(8.00 - 2.00)} = 20.0\ \mu\text{m}, \qquad \kappa = \frac{1}{20.0} = 0.0500\ \mu\text{m}^{-1}.$$
   For an incompressible plate ($\nu = 0.50$, $E_{\text{eff}} = 1.00\text{ nN}/\mu\text{m}^2 = 1.00\text{ kPa}$), matching $\kappa_{\text{eq}} = 0.0500\ \mu\text{m}^{-1}$ requires active apical tension differential:
   $$\Delta T = \frac{E_{\text{eff}}\,h^2\,\kappa_{\text{eq}}}{6(1 - \nu^2)} = \frac{1.00 \times 24.0^2 \times 0.0500}{6 \times 0.75} = 6.40\text{ nN}/\mu\text{m}.$$
3. **E-cadherin repression fold-drop:** With $k_E / \gamma_E = 100.0\text{ units}$, $K_S = 20.0\text{ nM}$, and $n_E = 4$, elevating Snail from $S = 10.0\text{ nM}$ ($E = 94.12$) to $S = 40.0\text{ nM}$ ($E = 5.882$) causes a $16.0$-fold loss of E-cadherin.

## 5. Model Breakdown & Experimental Confounders

1. **Viscoelastic stress relaxation and tissue plasticity:** Purely elastic vertex and plate models neglect cytoskeletal turnover (timescale $\sim 1\text{–}5\text{ min}$), which dissipates elastic bending stress via plastic junction remodeling and converts sustained apical tension into permanent invagination folds.
2. **External mechanical boundary constraints:** Real gastrula invaginations push against pressurized blastocoel fluid, vitelline membranes, and stiff basement-membrane ECM, so actual furrow curvature can lag $\kappa_{\text{eq}}$ unless basal membrane softening accompanies apical constriction.
3. **Partial EMT heterogeneity and microRNA post-transcriptional buffering:** Single-cell trajectories through the $E/M$ hybrid state experience stochastic transcriptional noise and cell-cycle coupling that blur deterministic saddle-node thresholds across individual ingressing cells.
4. **Strict scope boundary:** All mechanical moduli, line tensions, strains, and EMT circuit parameters above are original synthetic developmental-biology teaching models; pathological oncology metastasis, clinical therapeutics, and wet-lab embryology procedures are strictly excluded.
