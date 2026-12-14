# Two-Port Networks: $Z$, $Y$, $h$, and $ABCD$ Parameters, Reciprocity, and Interconnections

**Course:** Electrical Circuits II (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational utility-grid, clinical-device, or licensing claims.

## 1. The Four Canonical Two-Port Representations

A linear two-port network (containing no independent sources internally and satisfying port current equality at both terminal pairs) exposes four port variables: $(V_1, I_1)$ at port 1 and $(V_2, I_2)$ at port 2 (with both $I_1$ and $I_2$ entering the upper terminals under standard symmetric port convention, **except** in $ABCD$ transmission matrices where $I_2'$ leaves port 2). Depending on which two variables are chosen as independent inputs, four $2\times 2$ parameter matrices arise:

1. **Open-Circuit Impedance $[Z]$:**
   $$\begin{bmatrix} V_1 \\ V_2 \end{bmatrix} = \begin{bmatrix} z_{11} & z_{12} \\ z_{21} & z_{22} \end{bmatrix}\begin{bmatrix} I_1 \\ I_2 \end{bmatrix}, \qquad z_{ij} = \frac{V_i}{I_j}\bigg|_{I_k = 0 \ (k\neq j)}.$$
2. **Short-Circuit Admittance $[Y]$:**
   $$\begin{bmatrix} I_1 \\ I_2 \end{bmatrix} = \begin{bmatrix} y_{11} & y_{12} \\ y_{21} & y_{22} \end{bmatrix}\begin{bmatrix} V_1 \\ V_2 \end{bmatrix}, \qquad [Y] = [Z]^{-1} \quad (\text{when } \Delta_z = z_{11}z_{22} - z_{12}z_{21} \neq 0).$$
3. **Hybrid $[h]$ (natural for transistor/BJT small-signal models):**
   $$\begin{bmatrix} V_1 \\ I_2 \end{bmatrix} = \begin{bmatrix} h_{11} & h_{12} \\ h_{21} & h_{22} \end{bmatrix}\begin{bmatrix} I_1 \\ V_2 \end{bmatrix}, \qquad h_{11} = \frac{1}{y_{11}},\ h_{12} = -\frac{y_{12}}{y_{11}},\ h_{21} = \frac{y_{21}}{y_{11}},\ h_{22} = \frac{\Delta_y}{y_{11}}.$$
4. **Transmission $[ABCD]$ (natural for cascaded blocks, with $I_2' = -I_2$ leaving port 2):**
   $$\begin{bmatrix} V_1 \\ I_1 \end{bmatrix} = \begin{bmatrix} A & B \\ C & D \end{bmatrix}\begin{bmatrix} V_2 \\ I_2' \end{bmatrix}, \qquad A = \frac{z_{11}}{z_{21}},\ B = \frac{\Delta_z}{z_{21}},\ C = \frac{1}{z_{21}},\ D = \frac{z_{22}}{z_{21}}.$$

Not every two-port possesses all matrices: an ideal transformer has $[ABCD] = \begin{bmatrix} 1/n & 0 \\ 0 & n \end{bmatrix}$ and $[h]$, yet neither $[Z]$ nor $[Y]$ exists because port voltages and currents are algebraically locked!

## 2. Reciprocity, Symmetry, Interconnections, and Terminated Performance

For any passive LTI two-port built solely from $R, L, C$, and mutual inductance (no dependent sources):
- **Reciprocity:** $z_{12} = z_{21}$, $y_{12} = y_{21}$, $h_{12} = -h_{21}$, and $\det[ABCD] = AD - BC = 1$.
- **Electrical symmetry:** $z_{11} = z_{22}$, $y_{11} = y_{22}$, $\Delta_h = 1$, and $A = D$.

Two-port matrices make complex multi-stage interconnections effortless (provided port-current validity holds without circulating ground-loop currents):
- **Series–series connection:** $[Z]_{\text{tot}} = [Z]_a + [Z]_b$.
- **Parallel–parallel connection:** $[Y]_{\text{tot}} = [Y]_a + [Y]_b$.
- **Cascade connection:** $[ABCD]_{\text{tot}} = [ABCD]_a\,[ABCD]_b$ (order matters!).

When a two-port is driven by source $(V_s, Z_s)$ at port 1 and terminated in load $Z_L$ at port 2 ($V_2 = Z_L I_2'$), its exact **input impedance** and **loaded voltage gain** follow immediately from $[ABCD]$:

$$Z_{\text{in}} = \frac{A Z_L + B}{C Z_L + D}, \qquad \frac{V_2}{V_s} = \frac{Z_L}{Z_s(C Z_L + D) + (A Z_L + B)}.$$

## 3. Worked Example: Asymmetric Resistive T-Network Conversion and Termination

Consider a synthetic resistive T-network with series left arm $R_a = 10.0\ \Omega$, series right arm $R_b = 20.0\ \Omega$, and shunt stem $R_c = 30.0\ \Omega$.

1. **$[Z]$ and $[ABCD]$ matrices:** By inspection under open-circuit port tests:
   $$[Z] = \begin{bmatrix} R_a + R_c & R_c \\ R_c & R_b + R_c \end{bmatrix} = \begin{bmatrix} 40.0 & 30.0 \\ 30.0 & 50.0 \end{bmatrix}\ \Omega, \qquad \Delta_z = 40(50) - 30^2 = 1100\ \Omega^2.$$
   Converting to $[ABCD]$ gives $A = 40/30 = 1.3333$, $B = 1100/30 = 36.667\ \Omega$, $C = 1/30 = 0.03333\text{ S}$, and $D = 50/30 = 1.6667$, checking reciprocity $AD - BC = \frac{2000 - 1100}{900} = 1.000$.
2. **Terminated $Z_{\text{in}}$ and $V_2/V_s$ for $R_s = 20.0\ \Omega$, $R_L = 60.0\ \Omega$:**
   $$Z_{\text{in}} = \frac{1.3333(60) + 36.667}{0.03333(60) + 1.6667} = \frac{116.667}{3.6667} = 31.818\ \Omega, \qquad \frac{V_2}{V_s} = \frac{60.0}{20.0(3.6667) + 116.667} = \frac{60.0}{190.0} = 0.31579.$$
   Direct circuit check: $10 + 30 \parallel (20 + 60) = 10 + 2400/110 = 31.818\ \Omega$, confirming exact agreement.

## 4. Model Assumptions and Scope Boundaries

Adding $[Z]$ or $[Y]$ matrices in series/parallel requires verifying the Brune port-condition test (no common-ground shorting of lower arms); otherwise an ideal 1:1 isolation transformer is conceptually required. Distributed RF $S$-parameters at microwave wavelengths lie outside this lumped two-port module.
