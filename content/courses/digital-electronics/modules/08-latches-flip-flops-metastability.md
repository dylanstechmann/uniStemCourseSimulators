# Bistable Storage, SR/D Latches, Edge-Triggered Flip-Flops, and Metastability

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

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

When an asynchronous external signal violates the $[-t_{su}, +t_h]$ aperture window—or when a latch captures a marginal voltage near $V_M$—the internal cross-coupled pair lingers at an intermediate metastable voltage before resolving exponentially as $\Delta V(t) = \Delta V_0 e^{t / \tau}$. The probability that a flip-flop sampled by clock frequency $f_c$ with asynchronous data transition rate $f_d$ fails to resolve within available settling time $t_r$ decays exponentially with $t_r / \tau$, yielding the classic **MTBF** equation:

$$\text{MTBF} = \frac{\exp(t_r / \tau)}{T_0\,f_c\,f_d},$$

where $T_0$ is the effective aperture time constant (typically proportional to $t_{su} + t_h$) and $\tau$ is the inverter regeneration time constant ($\tau \propto C_{\text{node}}/g_m$). Notice that $\text{MTBF}$ can never reach infinity for an asynchronous boundary, yet increasing $t_r$ by even a few $\tau$ multiplies $\text{MTBF}$ by orders of magnitude.

## 4. First-Principles Derivation

### A. Cross-Coupled Inverter Small-Signal Positive-Feedback ODE

Model a CMOS bistable storage cell in its hold phase as two identical cross-coupled inverters with internal node voltages $V_1(t)$ and $V_2(t)$ perturbed slightly around the unstable metastable equilibrium $(V_M, V_M)$: write $v_1(t) = V_1(t) - V_M$ and $v_2(t) = V_2(t) - V_M$. In the linear high-gain region around $V_M$, each inverter acts as an inverting transconductance stage $-g_m$ driving its own output conductance $G_o = g_{dsn} + g_{dsp}$ in parallel with total node capacitance $C$ (sum of drain diffusion, gate load of the opposite inverter, and interconnect capacitance). Applying KCL at both internal nodes gives the coupled linear ODE system:

$$C\,\frac{dv_1}{dt} = -g_m\,v_2 - G_o\,v_1, \qquad C\,\frac{dv_2}{dt} = -g_m\,v_1 - G_o\,v_2.$$

Decouple the system by changing to **common-mode** ($v_c = \frac{1}{2}(v_1 + v_2)$) and **differential-mode** ($v_d = v_1 - v_2$) coordinates. Adding and subtracting the two KCL equations yields two completely independent first-order ODEs:

$$C\,\frac{dv_c}{dt} = -(g_m + G_o)\,v_c, \qquad C\,\frac{dv_d}{dt} = +(g_m - G_o)\,v_d = +\frac{v_d}{\tau}, \qquad \tau \equiv \frac{C}{g_m - G_o}.$$

Because a regenerative CMOS inverter guarantees small-signal DC gain $|A_v| = g_m / G_o \gg 1$, we have $g_m - G_o > 0$ (and $\tau \approx C / g_m > 0$). Solving both ODEs from initial state $(v_c(0), v_d(0))$ immediately after the sampling switch closes gives:

$$v_c(t) = v_c(0)\,\exp\!\left(-\frac{g_m + G_o}{C}\,t\right), \qquad v_d(t) = v_d(0)\,\exp\!\left(+\frac{t}{\tau}\right).$$

The common-mode error decays rapidly back toward $V_M$, whereas the differential voltage $v_d(t)$ grows **exponentially** with time constant $\tau$ until saturating at the valid rails $\pm V_{\text{rail}}$ (where $|v_d| \approx V_{DD}$). Conversely, for the flip-flop to resolve safely to a valid logic rail within allotted resolution time $t_{\text{res}}$, the initial differential offset captured at the clock edge must satisfy:

$$|v_d(0)| \ge V_{\text{rail}}\,\exp\!\left(-\frac{t_{\text{res}}}{\tau}\right).$$

### B. Metastability Failure Rate and Exact MTBF Derivation

Suppose an asynchronous input transitions at mean rate $f_d$ with uniform random phase across the sampling clock period $T_c = 1 / f_c$. When a data transition crosses the flip-flop switching threshold $V_M$ at slew rate $S = |dV_D/dt|$ inside the linear sampling aperture, an offset $\Delta t$ from the exact metastable arrival instant produces initial differential voltage $|v_d(0)| \approx \alpha_s S\,|\Delta t|$. Therefore, the flip-flop remains unresolved after time $t_{\text{res}}$ if and only if the data edge lands within a critical unresolved timing window of width:

$$\Delta t_{\text{fail}}(t_{\text{res}}) = \frac{2 V_{\text{rail}}}{\alpha_s S}\,\exp\!\left(-\frac{t_{\text{res}}}{\tau}\right) \equiv T_0\,\exp\!\left(-\frac{t_{\text{res}}}{\tau}\right),$$

where $T_0$ is the flip-flop's effective aperture constant (measured experimentally by extrapolating $\ln(\text{MTBF})$ back to $t_{\text{res}} = 0$). Because each asynchronous transition has uniform arrival probability density $1 / T_c = f_c$ across the clock cycle, the probability that any single data transition lands inside $\Delta t_{\text{fail}}$ is:

$$P_{\text{fail}|\text{edge}} = \frac{\Delta t_{\text{fail}}(t_{\text{res}})}{T_c} = f_c\,T_0\,\exp\!\left(-\frac{t_{\text{res}}}{\tau}\right).$$

Multiplying by the asynchronous data transition rate $f_d$ yields the expected metastability failure rate $\lambda_{\text{fail}}$, and inverting $\lambda_{\text{fail}}$ yields the exact **Mean Time Between Failures**:

$$\lambda_{\text{fail}} = f_d\,P_{\text{fail}|\text{edge}} = T_0\,f_c\,f_d\,\exp\!\left(-\frac{t_{\text{res}}}{\tau}\right) \implies \text{MTBF} = \frac{1}{\lambda_{\text{fail}}} = \frac{\exp(t_{\text{res}} / \tau)}{T_0\,f_c\,f_d}.$$

Inverting for the minimum resolution time needed to meet a reliability target $\text{MTBF}_{\text{req}}$ shows logarithmic scaling in the target lifetime and linear scaling in $\tau$:

$$t_{\text{res},\min} = \tau\,\ln\!\bigl(\text{MTBF}_{\text{req}}\,T_0\,f_c\,f_d\bigr).$$

### C. Master–Slave Edge-Triggered Flip-Flop Internal Timing Derivation

A standard static CMOS positive-edge-triggered D flip-flop cascades a master latch (transparent when $\text{CLK} = 0$) and a slave latch (transparent when $\text{CLK} = 1$) separated by transmission gates $\text{TG}_1$ (master input), $\text{TG}_2$ (master feedback), $\text{TG}_3$ (slave input), and $\text{TG}_4$ (slave feedback), with local clock inverter delay $t_{\text{inv,clk}}$ generating $\overline{\text{CLK}}$:
- **Setup time ($t_{su}$):** Prior to the rising edge of $\text{CLK}$ that closes $\text{TG}_1$ and opens $\text{TG}_2$, data $D$ must propagate through $\text{TG}_1$ and both master inverters so the master feedback loop agrees before closing: $t_{su} \approx t_{\text{TG1}} + 2\,t_{\text{inv,M}}$.
- **Clock-to-Q delay ($t_{c\text{-}q}$):** Once $\text{CLK}$ rises, $\text{TG}_3$ opens and propagates the already-settled master output through the slave output inverter: $t_{c\text{-}q} \approx t_{\text{TG3}} + t_{\text{inv,S}}$.
- **Hold time ($t_h$) and clock-overlap race:** Ideally, closing $\text{TG}_1$ instantly at the rising edge gives $t_h \le 0$. Physically, however, the PMOS half of $\text{TG}_1$ is driven by $\text{CLK}$ while the NMOS half is driven by $\overline{\text{CLK}}$ (delayed by $t_{\text{inv,clk}}$), keeping $\text{TG}_1$ partially conducting for up to $t_{\text{inv,clk}}$ after $\text{CLK}$ rises! Consequently, $D$ must remain stable until $\text{TG}_1$ fully shuts off ($t_h \approx t_{\text{inv,clk}} - t_{\text{TG1,path}}$), and if internal $\text{CLK}/\overline{\text{CLK}}$ overlap exceeds $t_{\text{TG1}} + t_{\text{inv,M}}$, a new input edge can shoot straight through both latches simultaneously (internal hold race-through).

## 5. Quantitative Scaling & Regime Comparison

| Sequential Storage Architecture | Triggering Mode | Aperture / Race Exposure | Resolution Latency | Relative Area (Transistors) | Appropriate Design Regime |
| --- | --- | --- | --- | --- | --- |
| NOR / NAND SR latch | Asynchronous level | Forbidden `S=R=1` race | Unclocked | $8$ | Debouncing, custom async set/reset primitives |
| Gated D latch | Level-sensitive transparent | Transparent glitches; allows time borrowing | $1$ phase | $10\text{–}12$ | High-speed custom pipelines, clock-gating ICG cells |
| Master–slave D flip-flop | Positive/negative edge-triggered | $[ -t_{su}, +t_h ]$ aperture | $1$ cycle ($t_{c\text{-}q}$) | $20\text{–}24$ | Standard synchronous RTL registers |
| Single-flop async sampler | Edge-triggered on async input | High failure rate if logic follows | $t_r = T_c - t_{\text{logic}} - t_{su}$ | $1$ flop | Unsafe for asynchronous external inputs |
| $2$-flop zero-logic synchronizer | Two cascaded flops on `CLK` | Exponentially suppressed by $e^{(T_c - t_{su})/\tau}$ | $1\text{–}2$ dest cycles | $2$ flops (dedicated) | Standard single-bit CDC & external button/sensor inputs |
| $3$-flop synchronizer | Three cascaded flops on `CLK` | Multiplies MTBF by extra $e^{(T_c - t_{su})/\tau}$ | $2\text{–}3$ dest cycles | $3$ flops (dedicated) | High-$f_c$ ($> 500\text{ MHz}$) CDC where 1 cycle gives small $t_r/\tau$ |

## 6. Worked Example: Aperture Window and Single-Flop MTBF Calculation

Evaluate a synthetic D flip-flop sampling an asynchronous external pushbutton/sensor line ($f_d = 5.0\text{ MHz} = 5.0 \times 10^6\text{ Hz}$) at clock frequency $f_c = 200\text{ MHz}$ ($T_c = 5.00\text{ ns}$), given $t_{su} = 0.25\text{ ns}$, $t_h = 0.15\text{ ns}$, $T_0 = 0.12\text{ ns} = 1.2 \times 10^{-10}\text{ s}$, $\tau = 0.18\text{ ns}$, and downstream combinational logic consuming $1.80\text{ ns}$ before the next register's $0.25\text{ ns}$ setup:
1. **Sampling aperture width:** $t_{\text{ap}} = t_{su} + t_h = 0.25 + 0.15 = 0.40\text{ ns}$.
2. **Available resolution time:** $t_r = T_c - t_{\text{logic}} - t_{su,\text{next}} = 5.00 - 1.80 - 0.25 = 2.95\text{ ns}$, so $t_r / \tau = 2.95 / 0.18 = 16.389$.
3. **MTBF evaluation:**
   $$\text{MTBF} = \frac{e^{16.389}}{(1.2 \times 10^{-10})(2.0 \times 10^8)(5.0 \times 10^6)} = \frac{1.311 \times 10^7}{1.20 \times 10^5} = 109.3\text{ s} \; (< 2\text{ minutes!}).$$
   Removing the $1.80\text{ ns}$ combinational logic between the first synchronizer flop and the second flop raises $t_r$ to $5.00 - 0.25 = 4.75\text{ ns}$ ($t_r / \tau = 26.389$), multiplying $\text{MTBF}$ by $e^{10} \approx 22{,}026\times$ to $2.41 \times 10^6\text{ s}$ ($27.9\text{ days}$)—motivating multi-flop zero-logic synchronizers in Week 13.

## 7. Model Breakdown & Silicon/Board Confounders

1. **Near-Threshold Supply Scaling Exploding $\tau$:** Because $\tau = C / (g_m - G_o)$ and MOSFET transconductance $g_m \propto (V_{DD} - V_t)$ shrinks sharply as $V_{DD}$ drops toward $V_t$ (and collapses exponentially in subthreshold), even a $2\times$ increase in $\tau$ halves the exponent $t_{\text{res}}/\tau$—slashing MTBF from millennia down to seconds unless synchronizer flops receive dedicated high-drive sizing or additional pipeline stages.
2. **Output Capacitance Loading on the First Synchronizer Flop:** Routing the $Q$ node of the first synchronizer flip-flop across long FPGA interconnect or fanning it out to multiple loads adds directly to internal/output capacitance $C$ (if poorly isolated) and consumes precious routing delay out of $t_{\text{res}}$, silently invalidating datasheet MTBF projections unless placement constraints (`ASYNC_REG`) pack both synchronizer flops side-by-side.
3. **Temperature Degradation of Mobility and Regeneration Speed:** Hot silicon lowers carrier mobility $\mu \propto T^{-1.5}$, reducing $g_m$ and lengthening $\tau$ precisely at the slow-slow high-temperature corner where synchronous setup slack is already tightest.
4. **Input-Transition-Rate Bursts vs. Uniform Arrival Assumption:** The exponential MTBF law assumes uniform random phase and stationary rate $f_d$. Correlated periodic near-synchronous clocks (plesiochronous drift) can repeatedly beat across the aperture window in clustered bursts, causing failures far faster than an averaged $f_d$ calculation predicts.

The exponential MTBF formula assumes uniform asynchronous arrival probability across the clock period and fixed temperature/supply $\tau$; near-threshold supply scaling increases $\tau$ sharply and degrades MTBF. Silicon soft-error upsets (SEUs), foundry PDK characterization, safety-critical hardware certification (DO-254 / IEC 61508), and clinical device claims are outside this synthetic module.
