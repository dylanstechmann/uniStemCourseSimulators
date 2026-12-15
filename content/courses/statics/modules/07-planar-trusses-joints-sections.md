# Planar Trusses: Method of Joints, Zero-Force Members, and Method of Sections

**Course:** Engineering Statics (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no PE structural certification, building-code compliance, or construction-approval claims.

## 1. Ideal Planar Truss Assumptions and Static Determinacy

An ideal planar truss is a triangulated framework of straight bars connected solely at their ends by **frictionless pins**, with all external loads and support reactions applied exclusively **at the joints**. Under these assumptions, every truss bar acts as a **two-force member** carrying pure axial tension ($T > 0$, pulling away from cut joints) or pure axial compression ($C$, pushing toward cut joints), with zero transverse shear or bending moment.

For a planar truss having $b$ bars, $r$ external support reactions, and $j$ pin joints, each joint provides two scalar force equations ($\sum F_x = 0, \sum F_y = 0$), yielding the static determinacy condition:

$$b + r = 2j.$$

When $b + r < 2j$, the truss is internally or externally unstable; when $b + r > 2j$, it is statically indeterminate. Even when $b + r = 2j$ holds, non-triangular rectangular panels or parallel/concurrent external reactions can render a truss geometrically unstable.

## 2. Method of Joints and Zero-Force Member Inspection

The **method of joints** isolates one pin at a time, starting at a joint with at most two unknown member forces. Before writing equations, inspect the unloaded joints for **zero-force members**:
- **Two-member unloaded joint:** If only two non-collinear bars meet at a pin with zero external load and zero support reaction, both bars carry zero force ($F_1 = F_2 = 0$).
- **Three-member unloaded joint:** If three bars meet at an unloaded, unsupported pin where two bars are collinear, the third non-collinear bar carries zero force, and the two collinear bars carry equal axial force.

Zero-force members transmit no load under that specific loading case, yet remain essential in real frames to brace compression chords against buckling or carry alternate live/wind load cases.

## 3. Method of Sections

When only one or two interior truss members are required, cutting a complete **section** across the truss (passing through at most three unknown bars) avoids solving dozens of intermediate joints. Isolating either the left or right free-body segment gives three rigid-body equilibrium equations ($\sum F_x = 0, \sum F_y = 0, \sum M_P = 0$). Placing the moment center $P$ at the intersection of two unknown bars isolates the third bar in a single scalar equation.

## 4. Worked Example: Synthetic Two-Bay Truss Joint and Section Check

Consider a symmetric $10.0\text{ m}$ planar truss with bottom nodes $A(0,0)$, $C(5.00, 0)$, $B(10.0, 0)\text{ m}$ and top apex $D(5.00, 3.75)\text{ m}$ (creating $3\text{–}4\text{–}5$ triangles with diagonal length $6.25\text{ m}$, $\sin\theta = 0.600$, $\cos\theta = 0.800$), supported by a pin at $A$ and roller at $B$, carrying $80.0\text{ kN}$ downward at bottom node $C$:

1. **Global support reactions:** By symmetry, $A_y = B_y = 40.0\text{ kN}$ and $A_x = 0$.
2. **Joint $A$ equilibrium:** Assume $F_{AD}$ in compression (pushing down-left toward $A$) and $F_{AC}$ in tension (pulling right). Vertical balance $\sum F_y = 40.0 - F_{AD}(0.600) = 0 \implies F_{AD} = 66.67\text{ kN}$ (compression). Horizontal balance $\sum F_x = F_{AC} - 66.67(0.800) = 0 \implies F_{AC} = 53.33\text{ kN}$ (tension).
3. **Joint $C$ check:** Vertical tie $CD$ balances the $80.0\text{ kN}$ downward load directly ($F_{CD} = 80.0\text{ kN}$ tension), while $F_{CB} = F_{AC} = 53.33\text{ kN}$ tension.

## 5. Model Assumptions and Scope Boundaries

Ideal truss analysis neglects gusset-plate bending rigidity, member self-weight distributed between nodes, and Euler column buckling of slender compression chords (`mechanics-of-materials`). All member forces here are synthetic rigid-body models and do not certify bridge or roof truss construction.
