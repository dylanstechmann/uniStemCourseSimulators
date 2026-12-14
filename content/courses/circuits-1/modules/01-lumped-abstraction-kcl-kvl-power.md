# Lumped-Circuit Abstraction, Reference Directions, KCL, KVL, and Power Conservation

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. The Lumped-Matter Discipline and Electromagnetic Bounds

Classical circuit theory is a specialized asymptotic limit of Maxwell's equations. Rather than solving partial differential equations for vector electric and magnetic fields across arbitrary three-dimensional conductors, the **lumped-matter discipline** isolates physical electromagnetic phenomena into idealized two-terminal or multi-terminal components connected by perfectly conducting wires of zero resistance and zero net charge storage. This abstraction holds strictly when the physical spatial extent $d_{\text{max}}$ of the network is much smaller than the shortest electromagnetic wavelength $\lambda = c / f$ associated with the fastest signal variation, i.e., $d_{\text{max}} \ll \lambda$, and when time-varying magnetic flux is confined inside discrete inductive elements rather than threading external wire loops.

Under these assumptions, every branch carries a well-defined scalar current $i(t)$ independent of position along the wire, and every node possesses a single scalar electrostatic potential $v_k(t)$ relative to a chosen reference datum. When high-frequency transients push $d_{\text{max}}$ toward $\lambda / 10$, lumped analysis breaks down and distributed transmission-line or full-wave electromagnetic models become mandatory.

## 2. Passive Sign Convention, KCL, and KVL

To eliminate ambiguity in algebraic signs, circuit analysis adopts the **passive sign convention (PSC)**: for any two-terminal element, the reference arrow for branch current $i$ enters the terminal marked with the $+$ reference polarity of branch voltage $v$. Under PSC, instantaneous electrical power absorbed by the element is

$$p(t) = v(t)\,i(t).$$

If $p(t) > 0$, the element absorbs net energy from the rest of the network (for example, a resistor converting electrical energy into heat, or a capacitor storing electrostatic energy while charging). If $p(t) < 0$, the element delivers net energy to the network, acting as an active source.

Two topological conservation laws govern all lumped networks regardless of whether the branch constitutive laws ($v$–$i$ relations) are linear or nonlinear:
1. **Kirchhoff's Current Law (KCL):** Because net charge cannot accumulate inside a lumped node, the algebraic sum of currents leaving (or entering) any closed Gaussian surface enclosing a node or supernode equals zero at every instant:
   $$\sum_{k \in \text{node}} i_k(t) = 0.$$
2. **Kirchhoff's Voltage Law (KVL):** Because the lumped electric field outside inductors is conservative ($\oint \mathbf{E}\cdot d\mathbf{l} = 0$), the algebraic sum of branch voltage drops around any closed loop equals zero at every instant:
   $$\sum_{k \in \text{loop}} v_k(t) = 0.$$

In a connected graph with $N$ nodes and $B$ branches, exactly $N - 1$ node-pair KCL equations are linearly independent, and the remaining $B - (N - 1)$ fundamental loop KVL equations are linearly independent, giving $B$ topological constraints alongside $B$ element constitutive equations.

## 3. Tellegen's Theorem and Power Conservation Check

A direct algebraic consequence of KCL and KVL (orthogonal incidence matrices $\mathbf{A}\mathbf{i} = \mathbf{0}$ and $\mathbf{v} = \mathbf{A}^T \mathbf{e}$) is **Tellegen's theorem**: for any complete lumped network under PSC, the sum of instantaneous powers across all $B$ branches identically vanishes:

$$\sum_{b=1}^{B} v_b(t)\,i_b(t) = \mathbf{v}^T \mathbf{i} = \mathbf{e}^T \mathbf{A}\mathbf{i} = 0.$$

Equivalently, total power delivered by active branches equals total power absorbed by passive branches. Checking $\sum p_b = 0$ provides an independent conservation audit on every manual or numerical circuit solution.

## 4. Worked Example: Single-Loop Conservation Audit

Consider a synthetic single-loop DC circuit with four series elements traversed clockwise: an independent voltage source $V_s = 24.0\text{ V}$ (polarity $+$ at top), resistor $R_1 = 4.00\ \Omega$, resistor $R_2 = 6.00\ \Omega$, and a dependent voltage source $V_d = 2.00\,i_x$ opposing clockwise current $i_x$ (so $v_d = +2.00\,i_x$ under PSC for clockwise current).

1. **Apply KVL clockwise:**
   $$-24.0 + 4.00\,i_x + 6.00\,i_x + 2.00\,i_x = 0 \implies 12.0\,i_x = 24.0 \implies i_x = 2.00\text{ A}.$$
2. **Evaluate branch voltages and PSC powers:**
   - Independent source (current enters $-$ terminal): $p_s = -(24.0)(2.00) = -48.0\text{ W}$ (delivers $48.0\text{ W}$).
   - Resistor $R_1$: $v_1 = (4.00)(2.00) = 8.00\text{ V}$, $p_1 = (8.00)(2.00) = +16.0\text{ W}$.
   - Resistor $R_2$: $v_2 = (6.00)(2.00) = 12.0\text{ V}$, $p_2 = (12.0)(2.00) = +24.0\text{ W}$.
   - Dependent source: $v_d = 2.00(2.00) = 4.00\text{ V}$, $p_d = +(4.00)(2.00) = +8.00\text{ W}$ (absorbs $8.00\text{ W}$).
3. **Tellegen power check:** $\sum p_b = -48.0 + 16.0 + 24.0 + 8.00 = 0.00\text{ W}$, confirming exact energy balance.

## 5. Model Assumptions and Scope Boundaries

All elements above are idealized linear, time-invariant lumped abstractions at fixed ambient temperature. Real wiring resistance, stray inductance, thermal resistor drift, and electromagnetic radiation at high $di/dt$ are excluded, and no mains power wiring, UL/IEC compliance, or hardware build authorization is implied.
