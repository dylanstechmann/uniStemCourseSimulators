# Nodal networks, port tests and power

## Learning objectives

1. Solve a two-node resistive network using consistent current references.
2. Determine a port equivalent with a test-source calculation.
3. Check power conservation and distinguish power matching from voltage measurement.

## Write the topology before the arithmetic

A node equation describes connections, not the visual placement of components on a page. Select one return node as zero potential ($V_{\mathrm{ref}} = 0$) and assign each other node a voltage. For a resistor $R$ between nodes $a$ and $b$, the reference current from $a$ to $b$ is $I_{a \to b} = (V_a - V_b)/R$. A negative result means current flows opposite that reference; it does not break charge conservation.

Construct a synthetic network: an ideal $V_s = 6\,\mathrm{V}$ source feeds an $R_1 = 1\,\mathrm{k\Omega}$ resistor into node $a$. A resistor $R_2 = 2\,\mathrm{k\Omega}$ connects $a$ to return. A second resistor $R_3 = 1\,\mathrm{k\Omega}$ connects $a$ to node $b$, and a third resistor $R_4 = 1\,\mathrm{k\Omega}$ connects $b$ to return. No additional external load is present initially. All resistances are ideal, constant and positive; the source voltage is defined relative to the same return.

Applying KCL (sum of currents leaving each node equals zero) at nodes $a$ and $b$ produces a $2 \times 2$ conductance system:

$$
\begin{aligned}
\text{Node } a: &\qquad \frac{V_a - 6}{1000} + \frac{V_a}{2000} + \frac{V_a - V_b}{1000} = 0, \\
\text{Node } b: &\qquad \frac{V_b - V_a}{1000} + \frac{V_b}{1000} = 0, \\
\begin{pmatrix} 2.5\,\mathrm{mS} & -1.0\,\mathrm{mS} \\ -1.0\,\mathrm{mS} & 2.0\,\mathrm{mS} \end{pmatrix}
\begin{pmatrix} V_a \\ V_b \end{pmatrix} &= \begin{pmatrix} 6.0\,\mathrm{mA} \\ 0 \end{pmatrix}.
\end{aligned}
$$

From node $b$, $(V_a - V_b)/1000 = V_b/1000$, hence $V_b = V_a/2$. Substituting $V_b = V_a/2$ into node $a$ solves the network without misapplying an unloaded voltage divider:

$$
\begin{aligned}
\frac{6 - V_a}{1000} &= \frac{V_a}{2000} + \frac{V_a - V_a/2}{1000} = \frac{V_a}{2000} + \frac{V_a}{2000} = \frac{V_a}{1000}, \\
2 V_a &= 6\,\mathrm{V} \implies V_a = 3\,\mathrm{V}, \qquad V_b = \frac{V_a}{2} = 1.5\,\mathrm{V}.
\end{aligned}
$$

Solving the simultaneous equations avoids calling the first resistor and one downstream resistor a simple divider while ignoring the remaining branch.

The [OpenStax Kirchhoff section](https://openstax.org/books/university-physics-volume-2/pages/10-3-kirchhoffs-rules) is a link-only reference for node and loop balances. The network, values and examples here are original constructions. No source problem, diagram or worked solution was copied. Current references can be chosen freely, provided the equations use their signs consistently.

## Power checks reveal missing branches

The source current is $I_s = (6 - 3)/1000 = 3\,\mathrm{mA}$, so the ideal source delivers $P_s = V_s I_s = (6\,\mathrm{V})(3\,\mathrm{mA}) = 18\,\mathrm{mW}$. Checking each passive branch power independently confirms Tellegen's conservation ledger ($\sum P_{\mathrm{absorbed}} = 0$):

$$
\begin{aligned}
P_{R_1} &= \frac{(6\,\mathrm{V} - 3\,\mathrm{V})^2}{1000\,\Omega} = 9.00\,\mathrm{mW}, &
P_{R_2} &= \frac{(3\,\mathrm{V})^2}{2000\,\Omega} = 4.50\,\mathrm{mW}, \\
P_{R_3} &= \frac{(3\,\mathrm{V} - 1.5\,\mathrm{V})^2}{1000\,\Omega} = 2.25\,\mathrm{mW}, &
P_{R_4} &= \frac{(1.5\,\mathrm{V})^2}{1000\,\Omega} = 2.25\,\mathrm{mW}, \\
\sum_{k=1}^{4} P_{R_k} &= 9.00 + 4.50 + 2.25 + 2.25 = 18.00\,\mathrm{mW} = P_s.
\end{aligned}
$$

This ledger is an independent consistency check on the nodal solution. If resistor powers exceeded delivered source power in the declared passive network, investigate omitted sources, units or signs. The passive convention assigns positive absorbed power when current enters an element's positive-voltage terminal. An ideal source delivering power then has negative absorbed power ($-18\,\mathrm{mW}$) in that same convention.

## A port is a boundary

Treat node $b$ and return as an output port where an extra external load may be attached. The open-circuit port voltage is $V_{\mathrm{th}} = V_b = 1.5\,\mathrm{V}$ even though the internal $1\,\mathrm{k\Omega}$ $b$-to-return resistor ($R_4$) remains present. “Open circuit” means the external port branch is absent, not that every resistor touching $b$ is removed. Changing that internal branch changes the network being characterized.

To find the resistance seen at the port, mathematically suppress the independent ideal voltage source by replacing it with a short to return. Then node $a$ reaches return through $1\,\mathrm{k\Omega}$ in parallel with $2\,\mathrm{k\Omega}$, and node $b$ sees that series route in parallel with the internal $1\,\mathrm{k\Omega}$ resistor:

$$
\begin{aligned}
R_a &= 1\,\mathrm{k\Omega} \parallel 2\,\mathrm{k\Omega} = \frac{(1\,\mathrm{k\Omega})(2\,\mathrm{k\Omega})}{1\,\mathrm{k\Omega} + 2\,\mathrm{k\Omega}} = \frac{2}{3}\,\mathrm{k\Omega} \approx 666.667\,\Omega, \\
R_{\mathrm{th}} &= \left(1\,\mathrm{k\Omega} + \frac{2}{3}\,\mathrm{k\Omega}\right) \parallel 1\,\mathrm{k\Omega} = \frac{(5/3)\cdot 1}{5/3 + 1}\,\mathrm{k\Omega} = \frac{5}{8}\,\mathrm{k\Omega} = 625\,\Omega.
\end{aligned}
$$

A mathematical test voltage $V_{\mathrm{test}} = 1\,\mathrm{V}$ applied at $b$ (with the independent $6\,\mathrm{V}$ source suppressed) provides an independent route to this value via KCL at node $a$ and the port current entering $b$:

$$
\begin{aligned}
\text{Node } a: &\qquad \frac{V_a}{1000} + \frac{V_a}{2000} + \frac{V_a - 1}{1000} = 0 \implies 2.5\,V_a = 1.0 \implies V_a = 0.4\,\mathrm{V}, \\
I_{\mathrm{test}} &= \frac{1\,\mathrm{V}}{1000\,\Omega} + \frac{1\,\mathrm{V} - 0.4\,\mathrm{V}}{1000\,\Omega} = 1.0\,\mathrm{mA} + 0.6\,\mathrm{mA} = 1.6\,\mathrm{mA}, \\
R_{\mathrm{th}} &= \frac{V_{\mathrm{test}}}{I_{\mathrm{test}}} = \frac{1\,\mathrm{V}}{1.6\,\mathrm{mA}} = 625\,\Omega.
\end{aligned}
$$

This checks the equivalent using actual branch currents rather than relying only on reduction rules.

## Load and source respond together

Connecting an external load $R_L = 1\,\mathrm{k\Omega}$ across port $b$ predicts the loaded port voltage from the Thévenin pair, and a direct loaded nodal solution confirms the exact same voltage while showing that internal node $a$ also shifts:

$$
\begin{aligned}
V_L &= V_{\mathrm{th}}\,\frac{R_L}{R_{\mathrm{th}} + R_L} = 1.5\,\mathrm{V}\cdot\frac{1000\,\Omega}{625\,\Omega + 1000\,\Omega} = \frac{12}{13}\,\mathrm{V} \approx 0.923077\,\mathrm{V}, \\
\text{Loaded nodal check:} &\qquad V_{a,\mathrm{loaded}} = \frac{36}{13}\,\mathrm{V} \approx 2.769231\,\mathrm{V} \ne 3\,\mathrm{V}.
\end{aligned}
$$

The Thevenin model preserves selected terminal voltage/current behavior; it does not claim every internal current equals the equivalent source's current. A direct loaded nodal solution can check the port prediction separately.

For a positive real source resistance $R_{\mathrm{th}}$ and variable positive resistive load $R_L$, differentiating the delivered load power $P_L(R_L)$ locates the maximum-power matching point:

$$
\begin{aligned}
P_L(R_L) &= \frac{V_{\mathrm{th}}^2 R_L}{(R_{\mathrm{th}} + R_L)^2}, \qquad \frac{dP_L}{dR_L} = V_{\mathrm{th}}^2\,\frac{R_{\mathrm{th}} - R_L}{(R_{\mathrm{th}} + R_L)^3} = 0 \implies R_L = R_{\mathrm{th}}, \\
\left.V_L\right|_{R_L = R_{\mathrm{th}}} &= \frac{V_{\mathrm{th}}}{2} = 0.75\,\mathrm{V}, \qquad P_{\max} = \frac{V_{\mathrm{th}}^2}{4 R_{\mathrm{th}}} = \frac{(1.5\,\mathrm{V})^2}{4(625\,\Omega)} = 0.90\,\mathrm{mW}.
\end{aligned}
$$

Here that matched condition gives load voltage $0.75\,\mathrm{V}$ and power $0.90\,\mathrm{mW}$, throwing away half the open-circuit voltage. By contrast, a voltage-measurement objective usually seeks small loading, with $R_L \gg R_{\mathrm{th}}$ so that $V_L \to V_{\mathrm{th}}$ while $P_L \to 0$. Maximum-power matching and accurate unloaded-voltage observation are different objectives.

## Dependent sources need a test

Suppress only independent sources when finding an equivalent resistance by the usual method. A dependent source expresses a circuit relation and must remain active in the mathematical port test ($R_{\mathrm{th}} = V_{\mathrm{test}}/I_{\mathrm{test}}$). Removing it would erase the response being measured. Some active networks can produce negative incremental resistance ($R_{\mathrm{th}} < 0$) or require frequency-dependent equivalents $Z_{\mathrm{th}}(j\omega)$, so passive matching assumptions cannot be transferred automatically.

A useful check is to state the port, source type, operating point and linear domain together. A constant Thevenin pair can be valid for this fixed resistive construction while failing for a nonlinear sensor over a wide range. The equivalent's utility comes from its declared boundary and conditions rather than proving one unique physical realization.

## Worked example

Solve node $b$ in terms of $a$ ($V_b = V_a/2$), substitute into $a$'s current balance and recover $V_a = 3\,\mathrm{V}$ and $V_b = 1.5\,\mathrm{V}$. Use branch powers to verify $18\,\mathrm{mW}$ source delivery. Suppress only the independent source, apply a mathematical $1\,\mathrm{V}$ port test and calculate $I_{\mathrm{test}} = 1.6\,\mathrm{mA}$ for $R_{\mathrm{th}} = 625\,\Omega$. Predict the added $1\,\mathrm{k\Omega}$ load voltage ($12/13 \approx 0.923077\,\mathrm{V}$) and distinguish that measurement-loading calculation from maximum-power matching ($0.75\,\mathrm{V}$, $0.90\,\mathrm{mW}$).

## Common mistakes

Do not remove an internal resistor when declaring an external port open, ignore a branch in a divider or suppress dependent sources arbitrarily. Do not treat maximum delivered power as minimum voltage-loading error. Keep current references, power conventions and the chosen port explicit.

## Limits of this lesson

All networks and values are synthetic. Ideal sources and constant resistances establish no real sensor or equipment operating condition. No apparatus procedure is provided. Original instruction has substantial AI assistance. Qualified review, accessibility review and measured workload remain absent; the package stays partial, unreviewed and formative-only.
