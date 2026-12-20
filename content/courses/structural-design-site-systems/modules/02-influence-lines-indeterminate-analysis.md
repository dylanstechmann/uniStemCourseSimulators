# Influence Lines and Indeterminate Beam/Frame Analysis

**Course:** Structural Design & Site Civil Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE stamping or municipal permit authority.

## 1. Müller-Breslau Influence Lines for Moving Loads

Whereas shear and bending-moment diagrams display internal force variation along a structure for fixed loads, an influence line plots how a single response quantity (support reaction $R_A$, internal shear $V_C$, or bending moment $M_C$) varies as a unit concentrated downward load $1$ traverses coordinate $x$. By the Müller-Breslau principle, the quantitative influence line for any force action equals the deflected structural shape produced when the restraint corresponding to that action is released and a unit positive displacement (or relative rotation) is imposed across the release. For a simply supported span $L$, releasing vertical support $A$ gives reaction influence ordinate $\eta_{R_A}(x) = 1 - x/L$, and under a multi-axle vehicle with axle loads $P_k$ at positions $x_k$ (or uniform lane load $w$ over segment $[a, b]$), total response superposes linearly:

$$R_A = \sum_{k} P_k\,\eta_{R_A}(x_k) + \int_a^b w\,\eta_{R_A}(x)\,dx.$$

## 2. Virtual Work Flexibility and Indeterminate Superposition

A structure with $r$ redundant reactions beyond static equilibrium requires $r$ geometric compatibility equations. Using the principle of virtual forces (unit-load method), flexural deflection or rotation at any release point of an Euler–Bernoulli beam or frame is:

$$\Delta = \int_0^L \frac{M(x)\,m(x)}{EI}\,dx,$$

where $M(x)$ is the real internal bending moment and $m(x)$ is the statically admissible virtual moment in equilibrium with a unit dummy force or couple applied along the desired displacement coordinate. For a uniform propped cantilever (fixed at $A$, roller at $B$, span $L$), releasing roller $B$ and enforcing zero net vertical displacement yields closed-form redundant reactions:

$$R_{B,w} = \frac{3}{8}\,wL \quad (\text{uniform load } w), \qquad R_{B,P} = \frac{5}{16}\,P \quad (\text{midspan point load } P).$$

Linearity permits direct superposition of $R_{B,w}$ and $R_{B,P}$ (and any prescribed support settlement $\Delta_s$) before solving fixed-end shear $V_A$ and moment $M_A$ by statics.

## 3. Slope-Deflection, Hardy Cross Moment Distribution, and Portal Frames

Displacement-based indeterminate methods express member end moments $M_{ij}$ directly in terms of joint rotations $\theta_i, \theta_j$ and member chord rotation $\psi_{ij} = \Delta_{ij}/L$:

$$M_{ij} = \frac{2EI}{L}\left(2\theta_i + \theta_j - 3\psi_{ij}\right) + \text{FEM}_{ij}.$$

For uniform gravity load $w$ on a prismatic fixed-fixed span, $\text{FEM}_{AB} = -wL^2/12$ and $\text{FEM}_{BA} = +wL^2/12$ (counterclockwise positive end-moment convention). Hardy Cross moment distribution solves joint equilibrium iteratively without matrix inversion: unbalanced joint moments distribute by relative stiffness $DF_{ij} = k_{ij} / \sum k_{im}$ and carry over to fixed far ends with factor $\text{COF} = +1/2$. When a far end is a true pin or exterior roller, replacing standard stiffness $k = I/L$ with modified stiffness $k_{\text{mod}} = 0.75(I/L)$ and modified fixed-end moment $\text{FEM}_{\text{mod}} = \text{FEM}_{ij} - 0.5\,\text{FEM}_{ji}$ (for uniform load, $-wL^2/8$) eliminates all subsequent carry-over back from the pin.

For regular multi-bay lateral frames, the approximate portal method assumes inflection points (zero bending moment) at column mid-heights and girder mid-spans; interior columns shared by two adjacent bays resist twice the horizontal shear of exterior columns.

## 4. First-Principles Derivation: Müller-Breslau Principle, Flexibility Compatibility, and Moment-Distribution Stiffness

### 4.1 Proof of the Müller-Breslau Principle via Virtual Work

Consider any linear-elastic structure carrying a unit downward concentrated load $1$ at coordinate $x$, producing an unknown generalized response $F_q$ (reaction, internal shear, or internal moment) at location $q$. Now cut or release the constraint associated with $F_q$ and impose a virtual compatible displacement field $\delta v(x)$ having generalized virtual displacement $\delta\Delta_q$ across the release (positive in the direction of $F_q$).

For a statically determinate structure, releasing one constraint creates a rigid-body mechanism with zero internal strain energy ($\delta U = 0$). Setting total virtual work of external forces to zero gives:

$$\delta W_{\text{ext}} = F_q\,\delta\Delta_q - 1 \cdot \delta v(x) = 0 \implies F_q = \frac{\delta v(x)}{\delta\Delta_q}.$$

Choosing a unit positive release displacement $\delta\Delta_q = 1$ yields $F_q = \delta v(x)$, proving that the influence line for a determinate structure is piecewise linear and identical to the mechanism displacement diagram.

For a statically indeterminate structure, the released configuration remains elastic and deforms under a real force $Q_q$ applied to impose unit displacement $\Delta_{qq} = 1$ at the release while the unit moving load at $x$ is absent. Applying Betti's reciprocal work theorem between System 1 (unit moving load at $x$ with reaction $F_q$ held at zero displacement $\Delta_q = 0$) and System 2 (force $Q_q$ producing $\Delta_{qq} = 1$ and transverse deflection $v_2(x)$ at $x$) gives:

$$F_q \cdot \Delta_{qq} - 1 \cdot v_2(x) = Q_q \cdot 0 \implies F_q = \frac{v_2(x)}{\Delta_{qq}} = v_2(x).$$

Thus Müller-Breslau holds identically for both determinate and indeterminate linear-elastic structures: determinate influence lines are straight-line segments, whereas indeterminate influence lines are smooth elastic deflection curves.

### 4.2 Force-Method (Flexibility) Compatibility Derivation with Support Settlement

For a degree-1 statically indeterminate propped cantilever of constant flexural rigidity $EI$ and length $L$ (fixed at $A$, $x = L$; roller at $B$, $x = 0$), choose the upward roller reaction $R_B$ as redundant $X_1$. Removing roller $B$ creates a primary determinate cantilever. Under downward uniform load $w$ alone, $M_0(x) = -\frac{1}{2} w x^2$; under unit upward redundant force $X_1 = 1$ at $B$, $m_1(x) = +x$. Evaluating the primary downward displacement $\delta_{B0}$ and unit flexibility coefficient $f_{BB}$ by virtual work yields:

$$\delta_{B0} = \int_0^L \frac{\left(-\frac{1}{2} w x^2\right)\left(-x\right)}{EI}\,dx = \frac{w L^4}{8 EI}, \qquad f_{BB} = \int_0^L \frac{x^2}{EI}\,dx = \frac{L^3}{3 EI}.$$

Similarly, for a downward midspan point load $P$ at $x = L/2$, $M_0(x) = 0$ on $[0, L/2]$ and $M_0(x) = -P(x - L/2)$ on $[L/2, L]$, giving:

$$\delta_{B0,P} = \int_{L/2}^{L} \frac{P\left(x - L/2\right) x}{EI}\,dx = \frac{P}{EI}\left[\frac{x^3}{3} - \frac{L x^2}{4}\right]_{L/2}^{L} = \frac{5 P L^3}{48 EI}.$$

If roller support $B$ settles downward by a known displacement $\Delta_s \ge 0$, geometric compatibility requires net downward tip deflection to equal $\Delta_s$:

$$\delta_{B0} - R_B f_{BB} = \Delta_s \implies R_B = \frac{\delta_{B0} - \Delta_s}{f_{BB}} = \frac{3}{8} w L + \frac{5}{16} P - \frac{3 EI \Delta_s}{L^3}.$$

Notice a fundamental structural distinction: uniform scaling of $EI$ cancels out of load-driven reactions ($\frac{3}{8} w L + \frac{5}{16} P$), whereas differential support settlement induces redundant forces directly proportional to member stiffness $EI/L^3$.

### 4.3 Derivation of Slope-Deflection Stiffness, Carry-Over Factor, and Modified Pin Stiffness

Consider a prismatic unloaded member $AB$ of length $L$ and rigidity $EI$ with no chord translation ($\psi_{AB} = 0$), rotated by $\theta_A$ at $A$ while end $B$ is clamped ($\theta_B = 0$). Applying counterclockwise end moments $M_{AB}$ and $M_{BA}$ yields internal moment $M(x) = -M_{AB} + \frac{M_{AB} + M_{BA}}{L}\,x$ (sagging positive). By the conjugate-beam or moment-area theorems, the end rotations satisfy:

$$\theta_A = \frac{L}{6 EI}\left(2 M_{AB} - M_{BA}\right), \qquad \theta_B = \frac{L}{6 EI}\left(2 M_{BA} - M_{AB}\right).$$

Enforcing $\theta_B = 0$ immediately proves the **carry-over factor**:

$$2 M_{BA} - M_{AB} = 0 \implies M_{BA} = +\frac{1}{2} M_{AB} \quad \left(\text{COF}_{AB} = +\frac{1}{2}\right).$$

Substituting $M_{BA} = \frac{1}{2} M_{AB}$ into the $\theta_A$ equation establishes the absolute rotational stiffness for a far-end-fixed member:

$$\theta_A = \frac{L}{6 EI}\left(\frac{3}{2} M_{AB}\right) = \frac{M_{AB} L}{4 EI} \implies K_{AB,\text{fixed}} = \frac{M_{AB}}{\theta_A} = \frac{4 EI}{L}.$$

When far end $B$ is instead a true frictionless pin ($M_{BA} = 0$, $\theta_B$ free), setting $M_{BA} = 0$ directly in the $\theta_A$ relation yields:

$$\theta_A = \frac{M_{AB} L}{3 EI} \implies K_{AB,\text{pin}} = \frac{3 EI}{L} = \frac{3}{4}\,K_{AB,\text{fixed}},$$

and balancing an initial clamped moment $\text{FEM}_{BA}$ to zero releases $-\text{FEM}_{BA}$ at $B$, carrying over $-\frac{1}{2}\text{FEM}_{BA}$ to $A$ to form $\text{FEM}_{AB,\text{mod}} = \text{FEM}_{AB} - \frac{1}{2}\text{FEM}_{BA}$.

## 5. Worked Example: Propped Cantilever with Settlement and Two-Span Continuous Beam

1. **Propped cantilever without settlement:** A uniform $L = 6.00\text{ m}$ beam (fixed at $A$, roller at $B$) carries $w = 18.0\text{ kN/m}$ plus midspan $P = 60.0\text{ kN}$. Superposing flexibility solutions gives $R_B = \frac{3}{8}(18.0)(6.00) + \frac{5}{16}(60.0) = 40.50 + 18.75 = 59.25\text{ kN}$.
2. **Propped cantilever with support settlement:** If an adjacent $L = 6.00\text{ m}$ beam ($EI = 22{,}500\text{ kN}\cdot\text{m}^2$) carrying $w = 22.0\text{ kN/m}$ experiences downward settlement $\Delta_s = 15.0\text{ mm} = 0.0150\text{ m}$ at $B$, compatibility gives $R_B = \frac{3}{8}(22.0)(6.00) - \frac{3(22{,}500)(0.0150)}{6.00^3} = 49.50 - 4.6875 = 44.81\text{ kN}$, shedding $4.69\text{ kN}$ back into the fixed support and raising fixed-end moment $|M_A|$.
3. **Moment distribution:** A continuous two-span beam ($AB = BC = 6.00\text{ m}$, constant $EI$, fixed at $A$, pinned at $C$) carries $w = 24.0\text{ kN/m}$. Using modified stiffness on $BC$, $k_{BA} = I/6$ and $k_{BC,\text{mod}} = 0.75(I/6)$, giving $DF_{BA} = 1 / 1.75 = 4/7$. With $\text{FEM}_{BA} = +72.0\text{ kN}\cdot\text{m}$ and $\text{FEM}_{BC,\text{mod}} = -108.0\text{ kN}\cdot\text{m}$, the unbalanced moment at $B$ is $-36.0\text{ kN}\cdot\text{m}$; balancing adds $(4/7)(+36.0) = +20.57\text{ kN}\cdot\text{m}$, yielding final $|M_{BA}| = 92.57\text{ kN}\cdot\text{m}$.

## 6. Quantitative Scaling & Regime Comparison Table

| Indeterminate Analysis Regime | Governing Mechanism / Assumption | Stiffness / Compatibility Scaling | Practical Diagnostic Signature |
| --- | --- | --- | --- |
| Determinate influence line | Single release creates rigid mechanism | Piecewise linear $\eta(x)$ | Load placement at kink or span end maximizes action |
| Indeterminate influence line | Release retains elastic continuity | Smooth cubic/quartic $\eta(x)$ | Alternating sign across adjacent spans dictates checkerboard loading |
| Force-loaded indeterminate beam | $\delta_{10} + X_1 f_{11} = 0$ (uniform $EI$) | Reactions independent of absolute $EI$ | Only relative span stiffness ratios $EI_1/EI_2$ alter moments |
| Support-settlement loading | $\delta_{10} - X_1 f_{11} = \Delta_s$ | Redundant force $\propto EI \Delta_s / L^3$ | Stiff short spans develop severe cracking under small differential settlements |
| Hardy Cross fixed vs. pinned far end | $\theta_B = 0$ vs. $M_{BA} = 0$ | $K_{\text{fixed}} = 4EI/L$ ($\text{COF} = 1/2$); $K_{\text{pin}} = 3EI/L$ ($\text{COF} = 0$) | Modified pin stiffness converges two-span joints in one balance cycle |
| Portal frame approximation | Inflection at member midpoints | $V_{\text{int}} = 2 V_{\text{ext}}$ (equal bays) | Accurate for low-rise regular frames; ignores axial column shortening |

## 7. Model Breakdown & Field Confounders

Linear-elastic Euler–Bernoulli flexibility and moment-distribution solutions lose accuracy under four field confounders:
1. **Non-prismatic haunches and cracked concrete stiffness:** Reinforced concrete beams crack over negative-moment supports while remaining stiffer near positive-moment midspans; applying uniform gross $EI_g$ overpredicts support moments and underpredicts positive midspan moments compared to cracked stiffness profiles.
2. **Shear deformation in deep beams and axial shortening in tall frames:** When span-to-depth ratio falls below $L/h \approx 5$, Timoshenko shear flexibility $\int \frac{V v}{G A_s}\,dx$ contributes measurably to deflection; in tall slender frames ($H/B > 4$), exterior-column axial deformation invalidates the portal method and shifts behavior toward cantilever overturning.
3. **Semi-rigid connections and inelastic plastic redistribution:** Real bolted steel beam-to-column joints exhibit finite rotational stiffness ($0 < K_{\text{conn}} < \infty$) between ideal pin and rigid clamp, while steel yielding or concrete hinge formation redistributes bending moments away from elastic ratios.
4. **Non-operational scope boundaries:** All beam spans, settlement cases, and continuous-frame calculations are synthetic analytical exercises; PE structural stamping, building-code compliance, and municipal permit approvals are explicitly excluded.
