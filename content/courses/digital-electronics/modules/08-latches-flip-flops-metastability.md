# Bistable Storage, SR/D Latches, Edge-Triggered Flip-Flops, and Metastability

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Bistable Equilibrium, Cross-Coupled Latches, and Transparency

Memory elements store state through positive feedback. Two cross-coupled CMOS inverters create a voltage transfer loop with three equilibrium points: two stable rails (`Q=0`, `Q=1`) and one unstable **metastable equilibrium** at $V_Q = V_{\overline{Q}} = V_M$ where loop gain exceeds unity. Any infinitesimal noise perturbation near $V_M$ grows exponentially with regeneration time constant $\tau$ toward one of the two valid logic rails.

Adding control inputs yields two classical latches:
- **NOR SR Latch:** $S=1, R=0$ sets $Q=1$; $S=0, R=1$ resets $Q=0$; $S=R=0$ holds state; $S=R=1$ forces $Q=\overline{Q}=0$ and produces an indeterminate race if both drop simultaneously, so $S=R=1$ is forbidden.
- **Gated D Latch:** Eliminates the forbidden input by driving $S = E \cdot D$ and $R = E \cdot \overline{D}$. While $E = 1$ (active-high), the latch is **transparent** ($Q = D$ after $t_{pd,DQ}$); when $E = 0$, $Q$ holds its value sampled at the falling edge of $E$.

Because transparent latches pass combinational glitches and allow outputs to race back through feedback loops within a single high clock phase, general synchronous RTL uses **edge-triggered D flip-flops** built from two back-to-back latches clocked on complementary phases (leader–follower / master–slave).

## 2. Flip-Flop Aperture Window: Setup, Hold, and Clock-to-Q

An ideal positive-edge-triggered D flip-flop samples $D$ instantaneously at the rising edge of $\text{CLK}$. Physically, the input transmission gate must charge internal master storage nodes before closing and isolate them while the slave updates, defining a forbidden **sampling aperture** around every active clock edge:
- **Setup time ($t_{su}$):** Minimum interval *before* the rising clock edge during which $D$ must remain stable.
- **Hold time ($t_h$):** Minimum interval *after* the rising clock edge during which $D$ must remain stable.
- **Clock-to-Q delays ($t_{ccq}, t_{pcq}$):** Contamination (minimum) and propagation (maximum) delays from the rising clock edge to output $Q$ switching.

## 3. Metastability Resolution and Mean Time Between Failures (MTBF)

When an asynchronous external signal violates the $[ -t_{su}, +t_h ]$ aperture window—or when a latch captures a marginal voltage near $V_M$—the internal cross-coupled pair lingers at an intermediate metastable voltage before resolving exponentially as $\Delta V(t) = \Delta V_0 e^{t / \tau}$. The probability that a flip-flop sampled by clock frequency $f_c$ with asynchronous data transition rate $f_d$ fails to resolve within available settling time $t_r$ decays exponentially with $t_r / \tau$, yielding the classic **MTBF** equation:

$$\text{MTBF} = \frac{\exp(t_r / \tau)}{T_0\,f_c\,f_d},$$

where $T_0$ is the effective aperture time constant (typically proportional to $t_{su} + t_h$) and $\tau$ is the inverter regeneration time constant ($\tau \propto C_{\text{node}}/g_m$). Notice that $\text{MTBF}$ can never reach infinity for an asynchronous boundary, yet increasing $t_r$ by even a few $\tau$ multiplies $\text{MTBF}$ by orders of magnitude.

## 4. Worked Example: Aperture Window and Single-Flop MTBF Calculation

Evaluate a synthetic D flip-flop sampling an asynchronous external pushbutton/sensor line ($f_d = 5.0\text{ MHz} = 5.0 \times 10^6\text{ Hz}$) at clock frequency $f_c = 200\text{ MHz}$ ($T_c = 5.00\text{ ns}$), given $t_{su} = 0.25\text{ ns}$, $t_h = 0.15\text{ ns}$, $T_0 = 0.12\text{ ns} = 1.2 \times 10^{-10}\text{ s}$, $\tau = 0.18\text{ ns}$, and downstream combinational logic consuming $1.80\text{ ns}$ before the next register's $0.25\text{ ns}$ setup:
1. **Sampling aperture width:** $t_{\text{ap}} = t_{su} + t_h = 0.25 + 0.15 = 0.40\text{ ns}$.
2. **Available resolution time:** $t_r = T_c - t_{\text{logic}} - t_{su,\text{next}} = 5.00 - 1.80 - 0.25 = 2.95\text{ ns}$, so $t_r / \tau = 2.95 / 0.18 = 16.389$.
3. **MTBF evaluation:**
   $$\text{MTBF} = \frac{e^{16.389}}{(1.2 \times 10^{-10})(2.0 \times 10^8)(5.0 \times 10^6)} = \frac{1.311 \times 10^7}{1.20 \times 10^5} = 109.3\text{ s} \; (< 2\text{ minutes!}).$$
   Removing the $1.80\text{ ns}$ combinational logic between the first synchronizer flop and the second flop raises $t_r$ to $5.00 - 0.25 = 4.75\text{ ns}$ ($t_r / \tau = 26.389$), multiplying $\text{MTBF}$ by $e^{10} \approx 22{,}026\times$ to $2.41 \times 10^6\text{ s}$ ($27.9\text{ days}$)—motivating multi-flop zero-logic synchronizers in Week 13.

## 5. Model Assumptions and Scope Boundaries

The exponential MTBF formula assumes uniform asynchronous arrival probability across the clock period and fixed temperature/supply $\tau$; near-threshold supply scaling increases $\tau$ sharply and degrades MTBF. Silicon soft-error upsets (SEUs) from alpha/neutron hits are outside this module.
