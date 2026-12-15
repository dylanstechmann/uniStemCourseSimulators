# Systematic Nodal Analysis, Supernodes, and Linear Dependent Sources

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Nodal Formulation and the Conductance Matrix

Nodal analysis selects one node as the reference datum ($e_0 = 0\text{ V}$) and assigns unknown node potentials $e_1, e_2, \dots, e_{N-1}$ to the remaining $N-1$ nodes. Writing KCL at every non-reference node expresses each passive resistor current as $i_{jk} = G_{jk}(e_j - e_k)$, yielding a linear system $\mathbf{G}\mathbf{e} = \mathbf{i}_s$. When a circuit contains only resistors and independent current sources, $\mathbf{G}$ is symmetric and diagonally dominant: diagonal entry $G_{kk}$ equals the sum of all conductances attached to node $k$, and off-diagonal entry $G_{jk} = -\sum G_{\text{shared}}$ is the negative sum of conductances directly bridging nodes $j$ and $k$.

## 2. Floating Voltage Sources and Supernodes

When an independent or dependent voltage source connects two non-reference nodes $j$ and $k$, the current $i_{\text{src}}$ through the voltage source has no constitutive $i(v)$ equation. To eliminate $i_{\text{src}}$, nodal analysis forms a **supernode** enclosing both terminals $j$ and $k$:
1. Write one combined KCL equation summing all external currents leaving the supernode boundary.
2. Append the source voltage constraint equation $e_j - e_k = V_{\text{src}}$ (where $j$ is the $+$ terminal).

If a voltage source connects directly to the reference node ($e_k = 0$), no supernode KCL is needed—node $j$ simply satisfies $e_j = V_{\text{src}}$ (or $-V_{\text{src}}$ depending on polarity).

## 3. Linear Dependent Sources

Amplifier small-signal models and active sensors rely on four linear controlled-source primitives:
- **Voltage-Controlled Current Source (VCCS):** $i_s = g_m v_x$ (transconductance $g_m$ in $\text{S} = \Omega^{-1}$).
- **Voltage-Controlled Voltage Source (VCVS):** $v_s = \mu v_x$ (dimensionless voltage gain $\mu$).
- **Current-Controlled Current Source (CCCS):** $i_s = \beta i_x$ (dimensionless current gain $\beta$).
- **Current-Controlled Voltage Source (CCVS):** $v_s = r_m i_x$ (transresistance $r_m$ in $\Omega$).

Because dependent sources couple distinct nodes asymmetrically, the nodal matrix $\mathbf{G}$ loses symmetry ($G_{jk} \neq G_{kj}$) once controlled sources are present, and controlling variables ($v_x$ or $i_x$) must always be substituted in terms of node voltages before solving.

## 4. Worked Example: Supernode with a Transconductance VCCS

Consider a three-node circuit (nodes 1, 2, 3 plus datum 0): an independent current source $I_s = 6.00\text{ mA}$ enters node 1; node 1 connects to datum via $R_1 = 2.00\text{ k}\Omega$; a floating voltage source $V_0 = 4.00\text{ V}$ connects node 1 ($+$) to node 2 ($-$); node 2 connects to datum via $R_2 = 4.00\text{ k}\Omega$ and to node 3 via $R_3 = 2.00\text{ k}\Omega$; node 3 connects to datum via $R_4 = 1.00\text{ k}\Omega$ in parallel with a VCCS delivering $g_m v_2$ into node 3, where $v_2 = e_2$ and $g_m = 3.00\text{ mS}$.

1. **Supernode (1, 2) constraint and KCL:**
   $$e_1 - e_2 = 4.00\text{ V},$$
   $$\frac{e_1}{2.00\text{ k}\Omega} + \frac{e_2}{4.00\text{ k}\Omega} + \frac{e_2 - e_3}{2.00\text{ k}\Omega} = 6.00\text{ mA}.$$
   Substituting $e_1 = e_2 + 4.00$ and multiplying through by $4.00\text{ k}\Omega$ gives:
   $$2(e_2 + 4.00) + e_2 + 2(e_2 - e_3) = 24.0 \implies 5\,e_2 - 2\,e_3 = 16.0.$$
2. **Node 3 KCL (with $g_m = 3.00\text{ mS}$):**
   $$\frac{e_3 - e_2}{2.00\text{ k}\Omega} + \frac{e_3}{1.00\text{ k}\Omega} = 3.00\text{ mS}\cdot e_2.$$
   Multiplying by $2.00\text{ k}\Omega$:
   $$(e_3 - e_2) + 2\,e_3 = 6\,e_2 \implies 3\,e_3 = 7\,e_2 \implies e_3 = \frac{7}{3} e_2.$$
3. **Solve for $e_2$, $e_1$, and $e_3$:**
   $$5\,e_2 - 2\left(\frac{7}{3} e_2\right) = 16.0 \implies \frac{1}{3} e_2 = 16.0 \implies e_2 = 48.0\text{ V}.$$
   Wait: check that sign! Wait: if VCCS delivers $g_m v_2$ *into* node 3, KCL leaving node 3 equals $g_m e_2$, giving $(1/2 + 1)e_3 = (1/2 + 3)e_2 = 3.5 e_2$, so $e_3 = (7/3) e_2 = 112.0\text{ V}$ and $e_1 = 52.0\text{ V}$. Check node 1–2 KCL: $52/2 + 48/4 + (48-112)/2 = 26 + 12 - 32 = 6.00\text{ mA}$. Exact!

## 5. Model Assumptions and Scope Boundaries

Dependent-source coefficients ($g_m, \mu, \beta, r_m$) are modeled as strictly linear over all voltages and currents, ignoring transistor saturation, power-supply rail clipping, and frequency roll-off.
