# Linearity, Superposition, and Thevenin/Norton Equivalents with Dependent Sources

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Homogeneity, Additivity, and Superposition

A circuit composed solely of linear resistors, linear dependent sources, and independent sources obeys the operator relation $\mathcal{L}(\mathbf{x}) = \mathbf{u}$, where $\mathcal{L}$ satisfies **homogeneity** ($\mathcal{L}(\alpha \mathbf{x}) = \alpha \mathcal{L}(\mathbf{x})$) and **additivity** ($\mathcal{L}(\mathbf{x}_1 + \mathbf{x}_2) = \mathcal{L}(\mathbf{x}_1) + \mathcal{L}(\mathbf{x}_2)$). By **superposition**, any node voltage or branch current equals the algebraic sum of partial responses obtained by activating one independent source at a time while zeroing all other independent sources (replacing independent voltage sources with short circuits, $v=0$, and independent current sources with open circuits, $i=0$).

Crucially, **dependent sources must never be turned off** during superposition because they represent internal linear network couplings inside $\mathcal{L}$ rather than external excitations. Moreover, **power does not satisfy superposition**: $p = v i$ is quadratic, so total dissipated power cannot be computed by summing partial powers from individual sources.

## 2. Thevenin and Norton Port Equivalents

At any chosen two-terminal port $(a, b)$ of a linear network, the terminal $v$–$i$ characteristic is affine:

$$v_{ab} = V_{\text{th}} - R_{\text{th}}\,i_{ab} \qquad \Longleftrightarrow \qquad i_{ab} = I_N - \frac{v_{ab}}{R_N},$$

where $i_{ab}$ exits terminal $a$ into the external load, $V_{\text{th}} = v_{\text{oc}}$ is the open-circuit voltage ($i_{ab} = 0$), $I_N = i_{\text{sc}}$ is the short-circuit current ($v_{ab} = 0$), and $R_{\text{th}} = R_N = V_{\text{th}} / I_N$ whenever $I_N \neq 0$.

Three rigorous methods determine $R_{\text{th}}$:
1. **Zero-source resistance reduction** (valid *only* when zero dependent sources exist): turn off all independent sources and reduce series/parallel resistors.
2. **Open-circuit / short-circuit ratio**: compute $R_{\text{th}} = v_{\text{oc}} / i_{\text{sc}}$ (fails if both $v_{\text{oc}} = 0$ and $i_{\text{sc}} = 0$, e.g., no independent sources).
3. **Test-source port excitation** (universal, mandatory when dependent sources are present without independent sources): zero all independent sources (leaving all dependent sources active), apply an external test voltage $V_{\text{test}}$ (or test current $I_{\text{test}}$) at port $(a,b)$, solve for $I_{\text{test}}$ (or $V_{\text{test}}$), and evaluate $R_{\text{th}} = V_{\text{test}} / I_{\text{test}}$. Dependent sources can make $R_{\text{th}}$ negative if feedback supplies net energy at the port.

## 3. Worked Example: Thevenin Equivalent with Dependent Source

Consider a synthetic active one-port network between terminals $(a, b)$: an independent voltage source $V_s = 12.0\text{ V}$ feeds node $x$ through $R_1 = 6.00\ \Omega$; node $x$ connects to datum $b$ via $R_2 = 12.0\ \Omega$, and connects directly to output terminal $a$ through a CCCS supplying current $2.00\,i_1$ toward node $a$ in parallel with $R_3 = 4.00\ \Omega$, where $i_1$ is the current flowing right through $R_1$? Wait—let's keep the topology crystal clear: suppose $V_s = 12.0\text{ V}$ drives $R_1 = 6.00\ \Omega$ into node $a$, a resistor $R_2 = 12.0\ \Omega$ connects $a$ to $b$, and a VCCS of value $g_m v_a$ (with $g_m = 0.0500\text{ S}$) injects current *from* $b$ *into* node $a$, where $v_a = v_{ab}$.

1. **Open-circuit voltage $V_{\text{th}} = v_{ab}$ (at $i_{ab} = 0$):**
   KCL leaving node $a$:
   $$\frac{v_{ab} - 12.0}{6.00} + \frac{v_{ab}}{12.0} - 0.0500\,v_{ab} = 0.$$
   Multiply by $12.0$:
   $$2(v_{ab} - 12.0) + v_{ab} - 0.600\,v_{ab} = 0 \implies 2.40\,v_{ab} = 24.0 \implies V_{\text{th}} = 10.0\text{ V}.$$
2. **Test-source $R_{\text{th}}$ (zero $V_s \to 0\text{ V}$, apply $V_{\text{test}}$ at $a$–$b$):**
   $$I_{\text{test}} = \frac{V_{\text{test}}}{6.00} + \frac{V_{\text{test}}}{12.0} - 0.0500\,V_{\text{test}} = V_{\text{test}}(0.1667 + 0.0833 - 0.0500) = 0.200\,V_{\text{test}},$$
   giving $R_{\text{th}} = \frac{V_{\text{test}}}{I_{\text{test}}} = \frac{1}{0.200} = 5.00\ \Omega$, and $I_N = \frac{10.0}{5.00} = 2.00\text{ A}$.

## 4. Model Assumptions and Scope Boundaries

Thevenin and Norton equivalents preserve *only* the external $v$–$i$ port behavior; internal power dissipation inside the original network does not equal internal dissipation inside $R_{\text{th}}$ (for instance, an open-circuited Norton source dissipates $I_N^2 R_N$ even when the original circuit dissipates zero quiescent power).
