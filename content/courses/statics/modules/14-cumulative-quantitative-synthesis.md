# Cumulative Quantitative Synthesis: Coupled Rigid-Body Reactions, Internal Moments, and Stability

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. End-to-End Multi-Subsystem Equilibrium Closure

Real mechanical and structural assemblies couple external rigid-body reactions, cable or truss tensions, internal beam shear and bending moments, and frictional anchor stability across connected bodies. A disciplined end-to-end solution workflow checks closure at every interface:
1. **Global external free-body diagram:** Isolate the full assembly to solve determinate external support reactions ($\sum \mathbf{F} = \mathbf{0}, \sum \mathbf{M} = \mathbf{0}$) or identify external tie tensions directly by placing the moment center at a multi-unknown pin.
2. **Internal axial, shear, and bending-moment propagation:** Cut the member at critical joints or overhangs and project pin reactions onto local member unit vectors $(\hat{\mathbf{u}}_{\parallel}, \hat{\mathbf{u}}_{\perp})$ to separate axial compression/tension from transverse shear and bending moment.
3. **Frictional and overturning interface audit:** Transfer cable or brace reactions onto anchor blocks and check both sliding resistance ($\text{SF}_{\text{slip}} = \mu_s N / F_{\text{horiz}}$) and overturning stability ($\text{SF}_{\text{OT}} = W b / (F_{\text{horiz}} h)$).

## 2. Dimensional Homogeneity and Leverage Sensitivity

Before trusting any numerical output, verify dimensional homogeneity on every equation:
- Every moment balance term must carry dimensions of force times length ($[M L^2 T^{-2}]$, $\text{N}\cdot\text{m}$ or $\text{kN}\cdot\text{m}$).
- Dimensionless factors such as $\eta_{\text{slip}}$ and $\text{SF}_{\text{OT}}$ must cancel all force and length units cleanly—omitting a lever height $h_o$ in an overturning ratio immediately leaves stray units of meters.
- Inspect geometric leverage sensitivity: moving an anchor cable attachment closer to a pivot pin shrinks its moment arm $r_{\perp}$, scaling cable tension inversely as $1/r_{\perp}$ and propagating higher horizontal demand directly into the anchor friction margin.

## 3. Worked Example: Integrated Jib Boom and Ballast Anchor Audit

Consider a $5.00\text{ m}$ rigid jib boom pinned at $A(0,0)$ and inclined along a $4$-horizontal to $3$-vertical slope to tip $B(4.00, 3.00)\text{ m}$, supporting a $1500\text{ N}$ vertical downward load at $B$. A horizontal tie cable attaches at midpoint $C(2.00, 1.50)\text{ m}$ and pulls left to an anchor block:

1. **Cable tension and pin reaction:** Summing moments about pin $A$ gives $T_{CD}(1.50) = 1500(4.00) \implies T_{CD} = 4000\text{ N}$. Force balance yields $A_x = 4000\text{ N}$ right and $A_y = 1500\text{ N}$ up, so $|R_A| = \sqrt{4000^2 + 1500^2} = 4272\text{ N}$.
2. **Internal axial force and bending moment in boom:** Projecting $(A_x, A_y)$ onto unit boom vector $\hat{\mathbf{u}}_{AB} = (0.80, 0.60)$ gives axial compression $P_{AC} = 4000(0.80) + 1500(0.60) = 4100\text{ N}$ in lower segment $AC$. Isolating upper overhang $CB$ (horizontal lever $2.00\text{ m}$) yields internal bending moment $M_C = 1500(2.00) = 3000\text{ N}\cdot\text{m}$ at the cable attachment.
3. **Anchor block slip check:** If the anchor block weighs $9000\text{ N}$ with $\mu_s = 0.55$, maximum friction is $4950\text{ N}$ and $\text{SF}_{\text{slip}} = 4950 / 4000 = 1.238$. Moving the tie closer to $A$ (to $y_C = 0.75\text{ m}$) would double $T_{CD}$ to $8000\text{ N}$ and cause immediate anchor slip.

## 4. Model Assumptions and Scope Boundaries

Multi-subsystem rigid-body equilibrium ignores elastic boom deflection, indeterminate cable pre-stress, and dynamic hoist shock factors (`mechanics-of-materials` and `dynamics`). Passing static equilibrium checks never authorizes crane rigging deployment or constitutes PE structural certification.
