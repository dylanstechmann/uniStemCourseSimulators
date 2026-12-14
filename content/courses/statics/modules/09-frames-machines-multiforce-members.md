# Frames and Machines: Multi-Force Members, Internal Pin Reactions, and Mechanical Advantage

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Multi-Force Members vs. Two-Force Bars

Unlike trusses—where every bar carries pure axial load between two end pins—**frames** (stationary load-bearing structures) and **machines** (articulated mechanisms transmitting and amplifying force) contain at least one **multi-force member**. Any member loaded at three or more points, loaded along its span between pins, or subjected to an applied couple sustains internal shear and bending moment in addition to axial force. Consequently, forces at its pins do **not** align with the straight line connecting the pins.

## 2. Dismemberment and Newton's Third Law at Internal Pins

Solving a determinate frame or machine requires dismembering the assembly at internal pins and drawing separate free-body diagrams for each component (plus any two-force links identified beforehand):
- **Internal pin sign reversal:** If member 1 exerts $(C_x, C_y)$ on member 2 at shared pin $C$, then by Newton's third law member 2 must exert $(-C_x, -C_y)$ on member 1. Drawing opposing arrows on the separated FBDs prevents sign errors.
- **External load applied directly on a pin:** When an external load $\mathbf{P}$ acts directly at an internal hinge connecting two or more members, isolate the pin itself as a particle or assign $\mathbf{P}$ consistently to one chosen member—never include $\mathbf{P}$ on both members.

Each planar multi-force member supplies three independent equilibrium equations ($\sum F_x = 0, \sum F_y = 0, \sum M_P = 0$). Writing global system equilibrium first often determines external support reactions immediately before dismembering.

## 3. Mechanical Advantage in Hand Tools and Toggle Mechanisms

In machines such as pliers, tongs, crimpers, and toggle clamps, an operator applies input force $F_{\text{in}}$ at lever radius $r_{\text{in}}$ from the pivot pin while the jaws exert output clamping force $F_{\text{out}}$ at shorter radius $r_{\text{out}}$. Neglecting pivot friction, moment equilibrium about the hinge yields the ideal mechanical advantage:

$$\text{MA} = \frac{F_{\text{out}}}{F_{\text{in}}} = \frac{r_{\text{in}}}{r_{\text{out}}}.$$

## 4. Worked Example: Synthetic Toggle Clamp and Pin Reaction

Consider a hand-operated symmetric clamp pivoting about central pin $O$. An operator squeezes each handle perpendicularly with $F_{\text{in}} = 90.0\text{ N}$ at distance $r_{\text{in}} = 240\text{ mm}$ from pin $O$, clamping a rigid block between flat jaws located at $r_{\text{out}} = 40.0\text{ mm}$ on the opposite side of $O$:

1. **Isolate the upper jaw-handle lever:** Forces acting on it are $F_{\text{in}} = 90.0\text{ N}$ (pushing handle down at $+0.240\text{ m}$), normal clamping reaction $F_{\text{jaw}}$ (pushing jaw up at $-0.040\text{ m}$), and pivot pin force $O_y$ at $O$.
2. **Moment balance about pivot $O$ ($\sum M_O = 0$):**
   $$F_{\text{jaw}}(0.040) - 90.0(0.240) = 0 \implies F_{\text{jaw}} = 90.0\left(\frac{240}{40.0}\right) = 540.0\text{ N}\ (\text{MA} = 6.0).$$
3. **Pivot pin reaction ($\sum F_y = 0$):** With the upper handle pressed downward ($90.0\text{ N}$) and the workpiece pushing upward on the upper jaw ($540.0\text{ N}$), vertical equilibrium requires $O_y = 540.0 - 90.0 = 450.0\text{ N}$ downward on the upper lever. Notice how pin $O$ sustains $450.0\text{ N}$—five times the hand force—which must be checked in downstream component design (`mechanical-design`).

## 5. Model Assumptions and Scope Boundaries

Frame and machine statics assumes rigid links, zero pin-bearing friction, and static equilibrium at the instantaneous geometry. Tool strength, pin shear stress, and fatigue sizing belong to `mechanics-of-materials` and `mechanical-design`; nothing here constitutes commercial equipment certification or PE approval.
