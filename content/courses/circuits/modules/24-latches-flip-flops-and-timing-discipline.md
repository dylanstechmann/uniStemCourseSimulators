# Memory elements and timing discipline

Combinational routes forget: outputs follow inputs with only gate delays in between. A measurement instrument cannot forget: a sample must persist until its successor is ready. This original reading adds one-bit storage elements, edge-triggered clocking and an explicit timing discipline to the combinational routes of the digital-abstraction lesson. All latches, registers, clocks and delays here are invented teaching parameters, not a component family, datasheet or hardware procedure.

## A NOR pair stores one bit

Cross-couple two $\mathrm{NOR}$ gates so each gate's output feeds the other's input. Name the outputs $Q$ and $\overline{Q}$, and drive the two remaining inputs with set $S$ and reset $R$. The coupled steady-state equations follow directly from the $\mathrm{NOR}$ definition:

$$
\begin{aligned}
Q^+ &= \overline{R + \overline{Q}}, \qquad \overline{Q}^+ = \overline{S + Q}, \\
(S, R) &= \begin{cases}
(1, 0) &\implies (Q^+, \overline{Q}^+) = (1, 0) \quad (\text{set}), \\
(0, 1) &\implies (Q^+, \overline{Q}^+) = (0, 1) \quad (\text{reset}), \\
(0, 0) &\implies (Q^+, \overline{Q}^+) = (Q, \overline{Q}) \quad (\text{hold}), \\
(1, 1) &\implies (Q^+, \overline{Q}^+) = (0, 0) \quad (\text{excluded: } Q^+ = \overline{Q}^+).
\end{cases}
\end{aligned}
$$

Thus $S = 1, R = 0$ forces $Q = 1$; $S = 0, R = 1$ forces $Q = 0$; and $S = R = 0$ releases both gates to hold whatever complementary state the cross-coupling already established. The fourth combination, $S = R = 1$, forces both outputs to $0$ simultaneously, breaking complementarity ($Q = \overline{Q} = 0$) so the stored bit is undefined; this single pair is excluded — one of the four input pairs. The exclusion is a property of the declared element, not a defect to be repaired by better $\mathrm{NOR}$ gates.

## From a transparent latch to an edge-triggered flip-flop

A gated $D$ latch adds a level-sensitive enable $E$, whereas a rising-edge-triggered $D$ flip-flop updates only at discrete clock edges $n \to n + 1$:

$$
\begin{aligned}
\text{Level-sensitive } D \text{ latch:} &\qquad Q(t) = \begin{cases} D(t), & E(t) = 1 \;\;(\text{transparent}), \\ Q_{\mathrm{prev}}, & E(t) = 0 \;\;(\text{hold}), \end{cases} \\
\text{Edge-triggered } D \text{ flip-flop:} &\qquad Q[n+1] = D[n] \quad \text{at rising clock edge } \uparrow\!\mathrm{CLK}.
\end{aligned}
$$

Transparency is convenient in isolated blocks but awkward for a route whose own output feeds back or feeds a neighbor, because during the asserted window ($E = 1$) changes race around the loop. An edge-triggered $D$ flip-flop closes that transparency window: $D$ is sampled only near the clock edge, and changes between edges wait for the next edge. The register behind a clocked converter follows this pattern — the comparator flags and codes of the earlier lessons are latched once per acquisition cycle rather than streamed continuously.

## A declared timing discipline

Stipulate a single clock of period $T = 20\,\mathrm{ns}$, a launching flip-flop with clock-to-$Q$ propagation delay $t_{cq} = 4\,\mathrm{ns}$, a combinational route of delay $t_{pd} = 8\,\mathrm{ns}$, and a capturing flip-flop requiring setup time $t_{su} = 5\,\mathrm{ns}$ before the next rising edge and hold time $t_h = 2\,\mathrm{ns}$ after the launching edge. Two inequalities govern whether the synchronous route is usable:

$$
\begin{aligned}
\text{Setup check:} &\qquad t_{cq} + t_{pd} + t_{su} \le T \iff \mathrm{slack}_{\mathrm{su}} = T - t_{cq} - t_{pd} - t_{su} \ge 0, \\
&\qquad \mathrm{slack}_{\mathrm{su}} = 20 - 4 - 8 - 5 = 3\,\mathrm{ns} \ge 0 \quad (T - t_{cq} - t_{pd} = 8\,\mathrm{ns} \ge 5\,\mathrm{ns}), \\
\text{Hold check:} &\qquad t_{cq} + t_{pd} \ge t_h \iff \mathrm{slack}_h = t_{cq} + t_{pd} - t_h \ge 0, \\
&\qquad \mathrm{slack}_h = 4 + 8 - 2 = 10\,\mathrm{ns} \ge 0 \quad (t_{cq} + t_{pd} = 12\,\mathrm{ns} \ge 2\,\mathrm{ns}).
\end{aligned}
$$

The setup inequality also yields the maximum combinational delay $t_{pd,\max}$ tolerable at this clock period before setup fails:

$$
t_{pd,\max} = T - t_{cq} - t_{su} = 20\,\mathrm{ns} - 4\,\mathrm{ns} - 5\,\mathrm{ns} = 11\,\mathrm{ns}.
$$

Both checks use stipulated constants, one clock domain and zero clock skew (with nonzero skew $t_{\mathrm{skew}}$, the setup and hold margins shift oppositely); they are teaching arithmetic, not a physical sign-off analysis.

## A shift register moves a serial route

Take a four-bit shift register initialized to $Q_3 Q_2 Q_1 Q_0 = 0000_2$, where serial input $D_{\mathrm{in}}$ enters at $Q_0$ and each rising clock edge shifts stored bits toward $Q_3$ (older bits moving to more significant positions). In bit-vector and integer form ($N = 8 Q_3 + 4 Q_2 + 2 Q_1 + Q_0$), the transition law is

$$
\begin{aligned}
Q_0[n+1] &= D_{\mathrm{in}}[n], \qquad Q_k[n+1] = Q_{k-1}[n] \;\;(k = 1, 2, 3), \\
N[n+1] &= \bigl(2 N[n] + D_{\mathrm{in}}[n]\bigr) \bmod 16.
\end{aligned}
$$

Presenting the four-bit serial sequence $D_{\mathrm{in}} = (1, 1, 0, 1)$ across four rising clock edges yields:

$$
\begin{aligned}
n = 1\;(D_{\mathrm{in}} = 1): &\qquad Q_3 Q_2 Q_1 Q_0 = 0001_2 = 1, \\
n = 2\;(D_{\mathrm{in}} = 1): &\qquad Q_3 Q_2 Q_1 Q_0 = 0011_2 = 3, \\
n = 3\;(D_{\mathrm{in}} = 0): &\qquad Q_3 Q_2 Q_1 Q_0 = 0110_2 = 6, \\
n = 4\;(D_{\mathrm{in}} = 1): &\qquad Q_3 Q_2 Q_1 Q_0 = 1101_2 = 13.
\end{aligned}
$$

Four clock edges are needed to load four bits, and the final state $1101_2$ ($13$) reads the first-presented bit as the most significant ($Q_3$). Serializing a trip vector onto a logging bus follows this exact pattern; declaring the bit order is what makes any decimal reading meaningful.

## A ripple counter wraps and divides

Cascading $k = 3$ toggle flip-flop stages, each clocked by the previous stage's falling output, steps through $2^k$ distinct states and divides the input clock frequency by $2^k$:

$$
\begin{aligned}
M &= 2^k = 2^3 = 8 \text{ distinct states } \{0, 1, \dots, 7\}, \\
f_{\mathrm{last}} &= \frac{f_{\mathrm{in}}}{2^k} = \frac{2000\,\mathrm{kHz}}{8} = 250\,\mathrm{kHz}, \\
N(13) &= 13 \bmod 8 = 5 \quad (101_2).
\end{aligned}
$$

The last stage completes one full cycle per eight input pulses, so a $2\,\mathrm{MHz}$ ($2000\,\mathrm{kHz}$) input yields a last-stage frequency of $250\,\mathrm{kHz}$, and thirteen pulses leave a count of $13 \bmod 8 = 5$. Because ripple stages do not switch simultaneously — later stages wait on earlier ones — intermediate states can be transiently wrong while transitions propagate; a synchronous counter avoids that skew, and this lesson stipulates only the modular wrap arithmetic, not a ripple delay-accumulation analysis.

## Metastability is a boundary, not a solved problem

An asynchronous instrument signal transitioning inside the capturing flip-flop's forbidden aperture window

$$
t_{\mathrm{edge}} - t_{su} < t_{\mathrm{data}} < t_{\mathrm{edge}} + t_h
$$

can violate setup or hold timing and drive the bistable node into a metastable state that resolves to an unpredictable level after an unbounded interval. A synchronizer chain of one or two flip-flops extends the available resolution time and reduces failure exposure, but does not eliminate metastability mathematically, and no failure probability is claimed here. The honest policy is explicit: synchronize asynchronous inputs before combinational routes, and declare the residual risk rather than pretending the sampling discipline removed it.

## Common mistakes

Do not apply the excluded latch input $(S, R) = (1, 1)$, confuse a transparent latch with an edge-triggered flip-flop, or check setup slack while forgetting hold slack. Do not treat ripple stages as simultaneous, read a shift register without its declared bit order, or call a synchronizer chain a metastability cure.

## Limits of this lesson

Every element, clock and delay is synthetic. Gate-level CMOS implementation, memory arrays, energy and power of logic, synthesis tool flows and laboratory validation remain outside this package. [MIT OCW 6.002 Circuits and Electronics, Spring 2007 calendar](https://ocw.mit.edu/courses/6-002-circuits-and-electronics-spring-2007/pages/calendar/) schedules digital memory and state in lecture L15 and digital memory arrays in recitation R15; it is a link-only scope comparator, and all tables, routes and timing arithmetic here are original and AI-assisted. The package remains partial, unreviewed and formative-only.
