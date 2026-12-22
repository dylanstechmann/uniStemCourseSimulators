# Kirchhoff balances, Thevenin models and source loading

## Learning objectives

1. Apply node-current and loop-voltage balances with declared reference directions.
2. Calculate a resistive Thevenin equivalent and finite-input attenuation.
3. Distinguish delivered power, calibrated voltage and the limits of an equivalent source model.

## Currents need a reference direction

Kirchhoff's current law (KCL) expresses charge conservation at a lumped node, and Kirchhoff's voltage law (KVL) expresses conservative potential balance around a closed loop:

$$
\sum_{k \in \text{node}} I_k = 0, \qquad \sum_{k \in \text{loop}} \Delta V_k = 0.
$$

Choose reference current arrows before writing branch equations. A negative numerical solution means actual current flows opposite the chosen arrow; it does not violate conservation. For an ideal resistor $R$ between nodes at potentials $V_a$ and $V_b$, the branch current directed from $a$ to $b$ is $I_{ab} = (V_a - V_b)/R$.

Consider a synthetic source with open-circuit voltage $V_s = 3.0\,\mathrm{V}$ and series resistance $R_s = 200\,\mathrm{k}\Omega$ connected to an instrument input resistance $R_{\mathrm{in}} = 1.0\,\mathrm{M}\Omega$. Solving the single-loop balance and checking power conservation across every element gives

$$
\begin{aligned}
I &= \frac{V_s}{R_s + R_{\mathrm{in}}} = \frac{3.0\,\mathrm{V}}{200\,\mathrm{k}\Omega + 1000\,\mathrm{k}\Omega} = 2.5\,\mu\mathrm{A}, \\
V_{\mathrm{in}} &= I R_{\mathrm{in}} = 2.5\,\mathrm{V}, \qquad V_{R_s} = I R_s = 0.5\,\mathrm{V}, \\
P_{\mathrm{in}} &= \frac{V_{\mathrm{in}}^2}{R_{\mathrm{in}}} = 6.25\,\mu\mathrm{W}, \qquad P_{R_s} = I^2 R_s = 1.25\,\mu\mathrm{W}, \\
P_{\mathrm{src}} &= V_s I = 7.50\,\mu\mathrm{W} = P_{\mathrm{in}} + P_{R_s}.
\end{aligned}
$$

The input load changes the circuit state; a voltmeter with finite resistance cannot be assumed to reveal the unloaded $3.0\,\mathrm{V}$ source simply because its display shows many digits. The power ledger checks current and voltage balances independently and keeps load dissipation ($6.25\,\mu\mathrm{W}$) separate from internal source dissipation ($1.25\,\mu\mathrm{W}$) and total ideal source power ($7.50\,\mu\mathrm{W}$).

## A divider and a node equation

For a separate constructed network, connect an ideal $V_0 = 6.0\,\mathrm{V}$ source through $R_1 = 200\,\mathrm{k}\Omega$ to an output node, with $R_2 = 100\,\mathrm{k}\Omega$ from that node to the reference return. Without an added load, the unloaded divider potential is $V_{\mathrm{oc}} = 6.0 \times \frac{100}{200 + 100} = 2.0\,\mathrm{V}$. The original text connection map below describes topology, not physical wire placement or an equipment procedure.

```text
6 V source -- R1 -- node -- R2 -- return
                    |
                    RL
                    |
                  return
```

Description: R1 connects the ideal source's positive node to the output node. R2 connects the output node to return. An optional RL also connects output to return, in parallel with R2. Source voltage is defined relative to that same return. Line lengths are schematic; no resistor shape or spatial distance is a physical value.

When $R_L = 100\,\mathrm{k}\Omega$ is connected, KCL at the output node equates incoming current through $R_1$ to the sum of outgoing currents through $R_2$ and $R_L$:

$$
\begin{aligned}
\frac{V_0 - V}{R_1} &= \frac{V}{R_2} + \frac{V}{R_L}, \\
\frac{6.0 - V}{200\,\mathrm{k}\Omega} &= \frac{V}{100\,\mathrm{k}\Omega} + \frac{V}{100\,\mathrm{k}\Omega} = \frac{2V}{100\,\mathrm{k}\Omega}, \\
6.0 - V &= 4V \implies V = \frac{6.0}{5} = 1.2\,\mathrm{V}.
\end{aligned}
$$

The added branch draws extra current through $R_1$, increasing the upstream voltage drop and lowering the node voltage from $2.0\,\mathrm{V}$ to $1.2\,\mathrm{V}$. Computing the original divider first and treating its $2.0\,\mathrm{V}$ output as an ideal stiff source misses that feedback.

## Thevenin is a port description

Any linear resistive one-port network behaves at its terminals like a single open-circuit voltage $V_{\mathrm{th}}$ in series with an output resistance $R_{\mathrm{th}}$. Suppressing the independent ideal voltage source mathematically replaces it by a short ($0\,\mathrm{V}$), placing $R_1$ and $R_2$ in parallel as seen from the output port:

$$
\begin{aligned}
V_{\mathrm{th}} &= V_0\,\frac{R_2}{R_1 + R_2} = (6.0\,\mathrm{V})\,\frac{100\,\mathrm{k}\Omega}{200\,\mathrm{k}\Omega + 100\,\mathrm{k}\Omega} = 2.0\,\mathrm{V}, \\
R_{\mathrm{th}} &= \left(\frac{1}{R_1} + \frac{1}{R_2}\right)^{-1} = \frac{R_1 R_2}{R_1 + R_2} = \frac{(200\,\mathrm{k}\Omega)(100\,\mathrm{k}\Omega)}{300\,\mathrm{k}\Omega} = \frac{200}{3}\,\mathrm{k}\Omega \approx 66.6667\,\mathrm{k}\Omega, \\
I_{\mathrm{sc}} &= \frac{V_{\mathrm{th}}}{R_{\mathrm{th}}} = \frac{2.0\,\mathrm{V}}{(200/3)\,\mathrm{k}\Omega} = 30\,\mu\mathrm{A}.
\end{aligned}
$$

Their series sum $R_1 + R_2$ would describe a completely different connection. Reconnecting $R_L = 100\,\mathrm{k}\Omega$ to the Thevenin equivalent directly predicts the loaded port voltage:

$$
V_{\mathrm{load}} = V_{\mathrm{th}}\,\frac{R_L}{R_{\mathrm{th}} + R_L} = (2.0\,\mathrm{V})\,\frac{100\,\mathrm{k}\Omega}{(200/3)\,\mathrm{k}\Omega + 100\,\mathrm{k}\Omega} = (2.0\,\mathrm{V})\,\frac{3}{5} = 1.2\,\mathrm{V},
$$

matching the direct KCL solution exactly. Terminal equivalence does not claim that internal branch currents or internal power dissipation match between the original network and its Thevenin reduction.

Suppressing an independent source is a mathematical calculation step, not an instruction to short real apparatus. Networks with dependent sources require applying a test voltage or test current at the port to determine $R_{\mathrm{th}}$. Nonlinear or reactive networks may need a small-signal local or frequency-dependent equivalent rather than one constant real resistance. Always state the domain in which a port model holds.

## Loading can resemble a source change

The preserved course case asks why a high-impedance electrode signal shrinks when a digitizer is attached. A finite input resistance $R_{\mathrm{in}}$ and nonzero source resistance $R_s$ can explain attenuation without any change in the underlying generator. That is a candidate electrical model, not proof that every observed biological signal loss has that cause: the source itself can change, and reactive electrode behavior can require more than a DC divider.

Within the stated resistive model, increasing $R_{\mathrm{in}}$ reduces loading. A known dummy source with controlled impedance can test predicted attenuation independently of an actual biological generator. The forthcoming lab supplies mathematical equivalents of such independent checks; it does not prescribe electrode attachment, stimulation, human measurement, or real hardware modification.

A reporting gain calibration also differs from a loading correction. Separating the physical divider attenuation from an affine instrument readout $y = b + g V_{\mathrm{load}}$ gives

$$
y = b + g\,V_{\mathrm{load}} = b + g\left(\frac{R_{\mathrm{in}}}{R_s + R_{\mathrm{in}}}\right)V_s.
$$

Inverting $y \mapsto (y - b)/g$ recovers the loaded node voltage $V_{\mathrm{load}}$, not the open-circuit source $V_s$, unless $R_s$ and $R_{\mathrm{in}}$ are also characterized. Keep physical circuit transfer and reporting calibration strictly separate.

## Worked example

For the $3.0\,\mathrm{V}$ series source, sum $R_s + R_{\mathrm{in}} = 1.2\,\mathrm{M}\Omega$ to find $I = 2.5\,\mu\mathrm{A}$, load voltage $V_{\mathrm{in}} = 2.5\,\mathrm{V}$, and resistor powers $6.25\,\mu\mathrm{W}$ and $1.25\,\mu\mathrm{W}$ summing to $7.50\,\mu\mathrm{W}$. For the separate $6.0\,\mathrm{V}$ divider, solve the open-circuit node ($V_{\mathrm{th}} = 2.0\,\mathrm{V}$) and parallel port resistance ($R_{\mathrm{th}} = 66.6667\,\mathrm{k}\Omega$) after suppressing the ideal source. Attach $R_L = 100\,\mathrm{k}\Omega$ using both KCL and the Thevenin divider and verify both yield $V_{\mathrm{load}} = 1.2\,\mathrm{V}$.

## Common mistakes

Do not assume every voltage reading is open-circuit voltage. Do not suppress a dependent source as though it were independent, add parallel resistances directly, or interpret a negative reference current as broken conservation. Calibrated reporting does not eliminate physical loading automatically.

## Limits of this lesson

All networks, voltages, and resistances are synthetic and idealized. The text connection map includes a verbal description but no assistive-technology review. No human-subject procedure or device validation is supplied. Original instruction has substantial AI assistance; qualified review and measured workload remain absent. The package stays partial, unreviewed and formative-only.
