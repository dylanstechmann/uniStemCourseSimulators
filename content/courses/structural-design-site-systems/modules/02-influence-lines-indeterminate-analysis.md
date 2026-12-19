# Influence Lines and Indeterminate Beam/Frame Analysis

**Course:** Structural Design & Site Civil Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or municipal permit authority.

## 1. Muller-Breslau Influence Lines for Moving Loads

Whereas shear and bending-moment diagrams display internal force variation along a structure for fixed loads, an influence line plots how a single response quantity (support reaction $R_A$, internal shear $V_C$, or bending moment $M_C$) varies as a unit concentrated load $1$ traverses position $x$. By the Muller-Breslau principle—derived from Betti's reciprocal work theorem and virtual displacements—the quantitative influence line for any force action equals the deflected structural shape produced when the restraint corresponding to that action is released and a unit positive displacement (or rotation) is imposed across the release. For a simply supported span $L$, releasing vertical support $A$ gives reaction influence ordinate $\eta_{R_A}(x) = 1 - x/L$. Under a multi-axle truck with axle loads $P_k$ at positions $x_k$, total response equals $R_A = \sum P_k\,\eta_{R_A}(x_k)$.

## 2. Virtual Work Flexibility and Indeterminate Superposition

A structure with $r$ redundant reactions beyond static equilibrium requires $r$ geometric compatibility equations. Using the unit-load virtual work method, flexural deflection or rotation at any release point is:

$$\Delta = \int_0^L \frac{M(x)\,m(x)}{EI}\,dx,$$

where $M(x)$ is the real internal moment and $m(x)$ is the virtual internal moment in equilibrium with a unit dummy load at the desired displacement coordinate. For a uniform propped cantilever (fixed at $A$, roller at $B$, span $L$), releasing roller $B$ and enforcing $\Delta_B = 0$ yields classic closed-form redundant reactions:

$$R_{B,w} = \frac{3}{8}\,wL \quad (\text{uniform load } w), \qquad R_{B,P} = \frac{5}{16}\,P \quad (\text{midspan point load } P).$$

Linearity permits direct superposition of $R_{B,w}$ and $R_{B,P}$ before solving fixed-end shear $V_A$ and moment $M_A$ by statics.

## 3. Slope-Deflection, Hardy Cross Moment Distribution, and Portal Frames

Displacement-based indeterminate methods express member end moments $M_{ij}$ directly in terms of joint rotations $\theta_i, \theta_j$ and member chord rotation $\psi_{ij} = \Delta_{ij}/L$:

$$M_{ij} = \frac{2EI}{L}\left(2\theta_i + \theta_j - 3\psi_{ij}\right) + \text{FEM}_{ij}.$$

For uniform gravity load $w$ on a prismatic fixed-fixed span, $\text{FEM}_{AB} = -wL^2/12$ and $\text{FEM}_{BA} = +wL^2/12$ (counterclockwise positive sign convention). Hardy Cross moment distribution solves joint equilibrium iteratively without inverting stiffness matrices: unbalanced joint moments distribute by relative stiffness $DF_{ij} = k_{ij} / \sum k_{im}$ and carry over to fixed far ends with factor $\text{COF} = +1/2$. When a far end is a true pin or exterior roller, replacing standard $k = I/L$ with modified stiffness $k_{\text{mod}} = 0.75(I/L)$ and modified $\text{FEM}_{\text{mod}} = \text{FEM}_{ij} - 0.5\,\text{FEM}_{ji}$ (for uniform load, $-wL^2/8$) eliminates all subsequent carry-over back from the pin.

For regular multi-bay lateral frames, the approximate portal method assumes inflection points (zero moment) at member mid-heights and mid-spans; adjacent bays share interior columns so each interior column carries twice the horizontal shear of an exterior column.

## 4. Worked Example: Propped Cantilever and Two-Span Continuous Beam

1. **Propped cantilever:** A uniform $L = 6.00\text{ m}$ beam (fixed at $A$, roller at $B$) carries $w = 18.0\text{ kN/m}$ plus midspan $P = 60.0\text{ kN}$. Superposing flexibility solutions gives $R_B = \frac{3}{8}(18.0)(6.00) + \frac{5}{16}(60.0) = 40.50 + 18.75 = 59.25\text{ kN}$.
2. **Moment distribution:** A continuous two-span beam ($AB = BC = 6.00\text{ m}$, constant $EI$, fixed at $A$, pinned at $C$) carries $w = 24.0\text{ kN/m}$. Using modified stiffness on $BC$, $k_{BA} = I/6$, $k_{BC,\text{mod}} = 0.75(I/6)$, giving $DF_{BA} = 1 / 1.75 = 4/7$. With $\text{FEM}_{BA} = +72.0\text{ kN}\cdot\text{m}$ and $\text{FEM}_{BC,\text{mod}} = -108.0\text{ kN}\cdot\text{m}$, the unbalanced moment at $B$ is $-36.0\text{ kN}\cdot\text{m}$, so balancing adds $(4/7)(+36.0) = +20.57\text{ kN}\cdot\text{m}$, yielding final $|M_{BA}| = 92.57\text{ kN}\cdot\text{m}$.

## 5. Model Assumptions and Scope Boundaries

Virtual work, slope-deflection, and moment distribution assume small rotations, linear-elastic constant $EI$, and negligible shear or axial deformations. Uniformly scaling $EI$ across all members leaves force-loaded reactions unchanged, whereas support settlements scale linearly with $EI$. All examples are synthetic analytical exercises with no PE or code approval.
