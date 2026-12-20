# Two-Port Networks: $Z$, $Y$, $h$, and $ABCD$ Parameters, Reciprocity, and Interconnections

**Course:** Electrical Circuits II (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. The Four Canonical Two-Port Representations

A linear two-port network (containing no independent internal sources and obeying the **port condition** that current entering the upper terminal equals current leaving the lower terminal at each port) exposes four terminal phasor variables: $(\mathbf{V}_1, \mathbf{I}_1)$ at port 1 and $(\mathbf{V}_2, \mathbf{I}_2)$ at port 2. Under standard symmetric port convention both $\mathbf{I}_1$ and $\mathbf{I}_2$ enter their upper terminals, **except** in transmission $[ABCD]$ parameters where the output current $\mathbf{I}_2' \triangleq -\mathbf{I}_2$ leaves port 2 to feed a cascaded load naturally:

1. **Open-Circuit Impedance $[Z]$:**
   $$\begin{bmatrix} V_1 \\ V_2 \end{bmatrix} = \begin{bmatrix} z_{11} & z_{12} \\ z_{21} & z_{22} \end{bmatrix}\begin{bmatrix} I_1 \\ I_2 \end{bmatrix}, \qquad z_{ij} = \left.\frac{V_i}{I_j}\right|_{I_k = 0 \ (k \neq j)}.$$
2. **Short-Circuit Admittance $[Y]$:**
   $$\begin{bmatrix} I_1 \\ I_2 \end{bmatrix} = \begin{bmatrix} y_{11} & y_{12} \\ y_{21} & y_{22} \end{bmatrix}\begin{bmatrix} V_1 \\ V_2 \end{bmatrix}, \qquad y_{ij} = \left.\frac{I_i}{V_j}\right|_{V_k = 0 \ (k \neq j)}.$$
3. **Hybrid $[h]$ (natural for BJT / small-signal transistor models):**
   $$\begin{bmatrix} V_1 \\ I_2 \end{bmatrix} = \begin{bmatrix} h_{11} & h_{12} \\ h_{21} & h_{22} \end{bmatrix}\begin{bmatrix} I_1 \\ V_2 \end{bmatrix}, \qquad h_{11} = \left.\frac{V_1}{I_1}\right|_{V_2=0},\ h_{12} = \left.\frac{V_1}{V_2}\right|_{I_1=0},\ h_{21} = \left.\frac{I_2}{I_1}\right|_{V_2=0},\ h_{22} = \left.\frac{I_2}{V_2}\right|_{I_1=0}.$$
4. **Transmission / Chain $[ABCD]$ (natural for cascaded blocks, with $I_2' = -I_2$ leaving port 2):**
   $$\begin{bmatrix} V_1 \\ I_1 \end{bmatrix} = \begin{bmatrix} A & B \\ C & D \end{bmatrix}\begin{bmatrix} V_2 \\ I_2' \end{bmatrix}, \qquad A = \left.\frac{V_1}{V_2}\right|_{I_2'=0},\ B = \left.\frac{V_1}{I_2'}\right|_{V_2=0},\ C = \left.\frac{I_1}{V_2}\right|_{I_2'=0},\ D = \left.\frac{I_1}{I_2'}\right|_{V_2=0}.$$

Not every two-port possesses all four matrices: an ideal transformer ($V_1 = V_2/n$, $I_1 = n I_2'$) has $[ABCD] = \begin{bmatrix} 1/n & 0 \\ 0 & n \end{bmatrix}$ and $[h] = \begin{bmatrix} 0 & 1/n \\ -1/n & 0 \end{bmatrix}$, yet neither $[Z]$ nor $[Y]$ exists because $I_1$ and $I_2$ (and $V_1$ and $V_2$) cannot be varied independently! Similarly, a lone series impedance $Z_s$ has no $[Z]$ matrix (only $[Y]$ and $[ABCD] = \begin{bmatrix} 1 & Z_s \\ 0 & 1 \end{bmatrix}$), while a lone shunt admittance $Y_p$ has no $[Y]$ matrix (only $[Z]$ and $[ABCD] = \begin{bmatrix} 1 & 0 \\ Y_p & 1 \end{bmatrix}$).

## 2. First-Principles Derivation: Parameter Conversions, Reciprocity Proof, Cascade Multiplication, and Image Impedance

### 2.1 Exact Algebraic Conversion Identities Among $[Z]$, $[Y]$, $[h]$, and $[ABCD]$

All four representations describe the identical 2-dimensional linear subspace of $\mathbb{C}^4$; converting between them requires only elementary elimination:
- **$[Z] \leftrightarrow [Y]$:** Whenever $\Delta_z \triangleq z_{11}z_{22} - z_{12}z_{21} \neq 0$, inverting $[Z]$ directly yields
  $$[Y] = [Z]^{-1} = \frac{1}{\Delta_z}\begin{bmatrix} z_{22} & -z_{12} \\ -z_{21} & z_{11} \end{bmatrix}, \qquad [Z] = [Y]^{-1} = \frac{1}{\Delta_y}\begin{bmatrix} y_{22} & -y_{12} \\ -y_{21} & y_{11} \end{bmatrix}.$$
- **$[Y] \to [h]$:** Solve $I_1 = y_{11}V_1 + y_{12}V_2$ for $V_1 = \frac{1}{y_{11}}I_1 - \frac{y_{12}}{y_{11}}V_2$, then substitute into $I_2 = y_{21}V_1 + y_{22}V_2$ to obtain
  $$h_{11} = \frac{1}{y_{11}}, \qquad h_{12} = -\frac{y_{12}}{y_{11}}, \qquad h_{21} = \frac{y_{21}}{y_{11}}, \qquad h_{22} = \frac{\Delta_y}{y_{11}} \qquad \left(\Delta_h = \frac{y_{22}}{y_{11}}\right).$$
- **$[Z] \leftrightarrow [ABCD]$:** Rewrite $V_2 = z_{21}I_1 - z_{22}I_2'$ to isolate $I_1 = \frac{1}{z_{21}}V_2 + \frac{z_{22}}{z_{21}}I_2'$, then substitute $I_1$ into $V_1 = z_{11}I_1 - z_{12}I_2'$:
  $$V_1 = \frac{z_{11}}{z_{21}}V_2 + \frac{z_{11}z_{22} - z_{12}z_{21}}{z_{21}}I_2' \implies \begin{bmatrix} A & B \\ C & D \end{bmatrix} = \frac{1}{z_{21}}\begin{bmatrix} z_{11} & \Delta_z \\ 1 & z_{22} \end{bmatrix}.$$
  Inverting these four equations (provided $C \neq 0$, with $\Delta_T \triangleq AD - BC$) recovers $[Z]$ directly from $[ABCD]$:
  $$z_{11} = \frac{A}{C}, \qquad z_{12} = \frac{AD - BC}{C} = \frac{\Delta_T}{C}, \qquad z_{21} = \frac{1}{C}, \qquad z_{22} = \frac{D}{C}.$$

### 2.2 Tellegen Proof of Reciprocity ($z_{12} = z_{21}$, $AD - BC = 1$) and Electrical Symmetry ($A = D$)

Consider a passive LTI two-port constructed strictly from linear bilateral elements ($R, L, C$, ideal transformers, and symmetric mutual inductance $M_{12} = M_{21}$, with *no* dependent sources). Apply two arbitrary independent excitations $(a)$ and $(b)$ at the identical frequency $\omega$, generating internal branch phasors $(\mathbf{V}_b^{(a)}, \mathbf{I}_b^{(a)})$ and $(\mathbf{V}_b^{(b)}, \mathbf{I}_b^{(b)})$ plus external port phasors $(V_1^{(a)}, I_1^{(a)}, V_2^{(a)}, I_2^{(a)})$ and $(V_1^{(b)}, I_1^{(b)}, V_2^{(b)}, I_2^{(b)})$.

Because both states share the identical graph topology, Tellegen's theorem ($\mathbf{V}_{\mathrm{all}}^T \mathbf{I}_{\mathrm{all}} = 0$ without conjugation!) holds across mixed states $(a)$ and $(b)$—separating port branches (active sign convention entering the box) from internal passive branches:

$$V_1^{(a)} I_1^{(b)} + V_2^{(a)} I_2^{(b)} = \bigl(\mathbf{V}_b^{(a)}\bigr)^T \mathbf{I}_b^{(b)}, \qquad V_1^{(b)} I_1^{(a)} + V_2^{(b)} I_2^{(a)} = \bigl(\mathbf{V}_b^{(b)}\bigr)^T \mathbf{I}_b^{(a)}.$$

Since the internal branch impedance matrix $\mathbf{Z}_b$ is symmetric ($\mathbf{Z}_b^T = \mathbf{Z}_b$), the two right-hand sides are identically equal:

$$\bigl(\mathbf{V}_b^{(a)}\bigr)^T \mathbf{I}_b^{(b)} = \bigl(\mathbf{I}_b^{(a)}\bigr)^T \mathbf{Z}_b^T \mathbf{I}_b^{(b)} = \bigl(\mathbf{I}_b^{(a)}\bigr)^T \mathbf{Z}_b \mathbf{I}_b^{(b)} = \bigl(\mathbf{I}_b^{(a)}\bigr)^T \mathbf{V}_b^{(b)}.$$

Equating the left-hand sides proves the **Lorentz–Tellegen Two-Port Reciprocity Identity**:

$$V_1^{(a)} I_1^{(b)} + V_2^{(a)} I_2^{(b)} = V_1^{(b)} I_1^{(a)} + V_2^{(b)} I_2^{(a)}.$$

Choose state $(a)$ as open-circuit port 1 excitation ($I_1^{(a)} = 1$, $I_2^{(a)} = 0 \implies V_2^{(a)} = z_{21}$) and state $(b)$ as open-circuit port 2 excitation ($I_1^{(b)} = 0$, $I_2^{(b)} = 1 \implies V_1^{(b)} = z_{12}$). Substituting into the identity immediately proves **$z_{12} = z_{21}$**! Applying the conversion identities from §2.1 translates reciprocity into all four matrices simultaneously:

$$z_{12} = z_{21} \iff y_{12} = y_{21} \iff h_{12} = -h_{21} \iff \det[ABCD] = AD - BC = \frac{z_{12}}{z_{21}} = 1.$$

Furthermore, a two-port exhibits **electrical symmetry** (ports 1 and 2 can be swapped identically without changing terminal behavior) if and only if $z_{11} = z_{22} \iff y_{11} = y_{22} \iff \Delta_h = 1 \iff A = D$.

### 2.3 Cascade Matrix Multiplication, Terminated Performance, and Image Impedance

When two-port block $1$ connects in **cascade** ahead of block $2$, port-2 output terminals of block $1$ tie directly to port-1 input terminals of block $2$, enforcing $V_{2,1} = V_{1,2}$ and $I_{2,1}' = I_{1,2}$:

$$\begin{bmatrix} V_{1,1} \\ I_{1,1} \end{bmatrix} = [ABCD]_1 \begin{bmatrix} V_{2,1} \\ I_{2,1}' \end{bmatrix} = [ABCD]_1 \begin{bmatrix} V_{1,2} \\ I_{1,2} \end{bmatrix} = \bigl([ABCD]_1\,[ABCD]_2\bigr)\begin{bmatrix} V_{2,2} \\ I_{2,2}' \end{bmatrix}.$$

Thus $[ABCD]_{\mathrm{tot}} = [ABCD]_1\,[ABCD]_2$—and because $2 \times 2$ matrix multiplication does **not** commute in general, reversing the order of two asymmetric blocks alters $[ABCD]_{\mathrm{tot}}$ (while preserving $\det([ABCD]_1 [ABCD]_2) = \det_1 \cdot \det_2$, proving that cascading reciprocal blocks always yields a reciprocal network, whereas inserting *any* active non-reciprocal stage breaks $AD - BC = 1$!). By contrast, valid series–series interconnections sum $[Z]_{\mathrm{tot}} = [Z]_a + [Z]_b$ and parallel–parallel interconnections sum $[Y]_{\mathrm{tot}} = [Y]_a + [Y]_b$.

Terminating port 2 in load $Z_L$ ($V_2 = Z_L I_2'$) and driving port 1 from Thévenin source $(V_s, Z_s)$ ($V_s = V_1 + Z_s I_1$) yields exact **input impedance** (a Möbius transformation of $Z_L$) and **loaded voltage gain**:

$$Z_{\mathrm{in}} = \frac{V_1}{I_1} = \frac{A Z_L + B}{C Z_L + D}, \qquad \frac{V_2}{V_s} = \frac{Z_L}{Z_s(C Z_L + D) + (A Z_L + B)}.$$

Finally, ask which simultaneous terminations $(Z_{I1}, Z_{I2})$ make port 1 look like $Z_{I1}$ when port 2 is loaded by $Z_{I2}$ *and* make port 2 look like $Z_{I2}$ when port 1 is loaded by $Z_{I1}$ (backward matrix $[ABCD]_{\mathrm{rev}} = \Delta_T^{-1}\begin{bmatrix} D & B \\ C & A \end{bmatrix}$). Solving $Z_{I1} = \frac{A Z_{I2} + B}{C Z_{I2} + D}$ and $Z_{I2} = \frac{D Z_{I1} + B}{C Z_{I1} + A}$ simultaneously yields the exact **image impedances** (and for a symmetric section $A = D$, the unique **characteristic impedance** $Z_0$):

$$Z_{I1} = \sqrt{\frac{AB}{CD}}, \qquad Z_{I2} = \sqrt{\frac{BD}{AC}}, \qquad Z_0 = \sqrt{\frac{B}{C}} \quad (\text{when } A = D).$$

## 3. Quantitative Scaling & Regime Comparison Table

| Two-Port Representation | Natural Interconnection | Reciprocity Condition | Symmetry Condition | Canonical Non-Existence Example |
| --- | --- | --- | --- | --- |
| Open-circuit $[Z]$ | Series–series ($[Z]_a + [Z]_b$) | $z_{12} = z_{21}$ | $z_{11} = z_{22}$ | Ideal transformer; lone series impedance $Z_s$ |
| Short-circuit $[Y]$ | Parallel–parallel ($[Y]_a + [Y]_b$) | $y_{12} = y_{21}$ | $y_{11} = y_{22}$ | Ideal transformer; lone shunt admittance $Y_p$ |
| Hybrid $[h]$ | Series-in / parallel-out ($[h]_a + [h]_b$) | $h_{12} = -h_{21}$ | $\Delta_h = h_{11}h_{22} - h_{12}h_{21} = 1$ | Zero short-circuit input admittance ($y_{11} = 0$) |
| Chain $[ABCD]$ | Cascade ($[ABCD]_1\,[ABCD]_2$, ordered!) | $AD - BC = 1$ | $A = D$ | Zero forward transmission ($z_{21} = 0$, open path) |
| Active unilateral stage ($z_{12} = 0$) | Cascade ($[ABCD]_1\,[ABCD]_2$) | **Violated:** $AD - BC = 0 \neq 1$ | Generally asymmetric | $Z_{\mathrm{in}}$ becomes independent of load $Z_L$ |

## 4. Worked Example: Asymmetric Resistive T-Network Conversion and Termination

Consider a synthetic resistive T-network with series left arm $R_a = 10.0\ \Omega$, series right arm $R_b = 20.0\ \Omega$, and shunt stem $R_c = 30.0\ \Omega$.

1. **$[Z]$ and $[ABCD]$ matrices:** By inspection under open-circuit port tests:
   $$[Z] = \begin{bmatrix} R_a + R_c & R_c \\ R_c & R_b + R_c \end{bmatrix} = \begin{bmatrix} 40.0 & 30.0 \\ 30.0 & 50.0 \end{bmatrix}\ \Omega, \qquad \Delta_z = 40(50) - 30^2 = 1100\ \Omega^2.$$
   Converting to $[ABCD]$ gives $A = 40/30 = 1.3333$, $B = 1100/30 = 36.667\ \Omega$, $C = 1/30 = 0.03333\text{ S}$, and $D = 50/30 = 1.6667$, checking reciprocity $AD - BC = \frac{2000 - 1100}{900} = 1.000$ (and asymmetry $A \neq D$ because $R_a \neq R_b$).
2. **Terminated $Z_{\mathrm{in}}$ and $V_2/V_s$ for $R_s = 20.0\ \Omega$, $R_L = 60.0\ \Omega$:**
   $$Z_{\mathrm{in}} = \frac{1.3333(60) + 36.667}{0.03333(60) + 1.6667} = \frac{116.667}{3.6667} = 31.818\ \Omega, \qquad \frac{V_2}{V_s} = \frac{60.0}{20.0(3.6667) + 116.667} = \frac{60.0}{190.0} = 0.31579.$$
   Direct circuit check: $10 + 30 \parallel (20 + 60) = 10 + 2400/110 = 31.818\ \Omega$, confirming exact agreement. Its asymmetric image impedances are $Z_{I1} = \sqrt{AB/(CD)} = 29.66\ \Omega$ and $Z_{I2} = \sqrt{BD/(AC)} = 37.08\ \Omega$.

## 5. Model Breakdown & Bench Confounders

1. **Violation of the Brune Port-Condition Test in Series/Parallel Interconnections:** Adding $[Z]_a + [Z]_b$ in series–series or $[Y]_a + [Y]_b$ in parallel–parallel fails whenever connecting two blocks shorts out a lower shunt branch through a shared reference wire, causing circulating ground-loop currents ($I_{1,\mathrm{top}} \neq I_{1,\mathrm{bot}}$); checking the Brune zero-voltage-loop test (or inserting an ideal $1:1$ isolation transformer) is mandatory before adding matrices.
2. **Instability Under Open/Short Port Tests at High Frequency:** Measuring $[Z]$ requires open-circuit terminations and $[Y]$ requires dead shorts; active RF transistors and wide-bandwidth op-amp blocks frequently oscillate when terminated in pure opens or shorts, which is why microwave practice switches to matched $50\ \Omega$ scattering ($S$) parameters instead.
3. **Common-Mode Coupling Breaking Two-Port Idealization:** Real balanced cables and instrumentation amplifiers carry a third common-mode ground return path; treating a three-terminal or differential stage as an isolated two-port hides common-mode-to-differential conversion and ground-bounce crosstalk.
4. **Cascade Order Errors on Asymmetric Networks:** Multiplying $[ABCD]_b [ABCD]_a$ in reverse order preserves the determinant $\det_a \det_b$ (so reciprocity checks still pass!) while producing the wrong input impedance and loaded transfer gain whenever either block is asymmetric ($A \neq D$).

All two-port matrices and network terminations in this module are original synthetic teaching models carrying no RF compliance, telecommunications certification, or clinical instrumentation claims.
