# Energy-Storage Elements: Capacitors, Inductors, Continuity, and Stored Energy

**Course:** Electrical Circuits I (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no operational, certification, or safety-authorization claims.

## 1. Differential and Integral Constitutive Laws

Resistors dissipate energy instantaneously; **capacitors** store energy in electric fields ($q = C v$) and **inductors** store energy in magnetic fields ($\lambda = L i$). Under the passive sign convention for linear, time-invariant elements:

- **Capacitor:** $i_C(t) = C\frac{dv_C}{dt}$, and integrating from $t_0$ to $t$ gives
  $$v_C(t) = v_C(t_0) + \frac{1}{C}\int_{t_0}^{t} i_C(\tau)\,d\tau, \qquad w_C(t) = \frac{1}{2} C\,v_C^2(t).$$
- **Inductor:** $v_L(t) = L\frac{di_L}{dt}$, and integrating from $t_0$ to $t$ gives
  $$i_L(t) = i_L(t_0) + \frac{1}{L}\int_{t_0}^{t} v_L(\tau)\,d\tau, \qquad w_L(t) = \frac{1}{2} L\,i_L^2(t).$$

## 2. Continuity Conditions and DC Steady State

Because delivering finite energy changes requires finite power ($p = dw/dt$) over nonzero time, physical circuits with bounded current and voltage exclude instantaneous impulses:
1. **Capacitor voltage continuity:** $v_C(0^+) = v_C(0^-)$ whenever $i_C(t)$ remains finite.
2. **Inductor current continuity:** $i_L(0^+) = i_L(0^-)$ whenever $v_L(t)$ remains finite.

Note that $i_C$ and $v_L$ *can* jump discontinuously at $t = 0^+$; only the state variables ($v_C$ and $i_L$) must remain continuous unless a topological loop of capacitors/voltage sources or cutset of inductors/current sources forces an impulse redistribution.

In **DC steady state** (all constant excitations after transients decay), $dv_C/dt = 0$ and $di_L/dt = 0$: an ideal capacitor behaves as an **open circuit** ($i_C = 0$) and an ideal inductor behaves as a **short circuit** ($v_L = 0$).

## 3. Equivalent Capacitance and Inductance Combinations

- **Capacitors:** Parallel capacitors share identical voltage and add charge, so $C_{\text{eq}} = \sum C_k$. Series capacitors share identical charge, so $1/C_{\text{eq}} = \sum (1/C_k)$ (note: initial voltages must be tracked carefully if unequal).
- **Inductors (uncoupled):** Series inductors share identical current and add flux linkage, so $L_{\text{eq}} = \sum L_k$. Parallel inductors share identical voltage, so $1/L_{\text{eq}} = \sum (1/L_k)$.

## 4. Worked Example: DC Steady-State Energy and Switched Continuity

In a synthetic circuit, a $12.0\text{ V}$ DC source in series with $R_1 = 4.00\ \Omega$ feeds node $A$. Between node $A$ and ground sit a parallel branch of $R_2 = 8.00\ \Omega$ in series with an inductor $L = 20.0\text{ mH}$, and a separate branch containing a capacitor $C = 50.0\ \mu\text{F}$.

1. **DC steady state ($t = 0^-$):** The inductor acts as a short ($v_L = 0$) and the capacitor acts as an open ($i_C = 0$). Thus $R_1$ and $R_2$ form a divider:
   $$v_A(0^-) = v_C(0^-) = 12.0\,\frac{8.00}{4.00 + 8.00} = 8.00\text{ V}, \qquad i_L(0^-) = \frac{8.00}{8.00} = 1.00\text{ A}.$$
2. **Stored energy at $t = 0^-$:**
   $$w_C = \frac{1}{2}(50.0\times 10^{-6})(8.00)^2 = 1.60\times 10^{-3}\text{ J} = 1.60\text{ mJ},$$
   $$w_L = \frac{1}{2}(20.0\times 10^{-3})(1.00)^2 = 1.00\times 10^{-2}\text{ J} = 10.0\text{ mJ}.$$
3. **Instantaneous jump if the $12.0\text{ V}$ source switches off ($0\text{ V}$) at $t = 0^+$:** Continuity fixes $v_C(0^+) = 8.00\text{ V}$ and $i_L(0^+) = 1.00\text{ A}$. Immediately at $t = 0^+$, the $R_1 = 4.00\ \Omega$ branch draws $8.00 / 4.00 = 2.00\text{ A}$ out of node $A$, while $L$ pushes $1.00\text{ A}$ toward ground, so KCL forces $i_C(0^+) = -(2.00 + 1.00) = -3.00\text{ A}$ (capacitor current jumps instantaneously!).

## 5. Model Assumptions and Scope Boundaries

Ideal elements ignore capacitor equivalent series resistance (ESR), dielectric leakage, inductor winding resistance, magnetic core saturation, and mutual inductive coupling between adjacent coils.
