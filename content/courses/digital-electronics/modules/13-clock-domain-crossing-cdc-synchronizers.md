# Clock-Domain Crossing (CDC): Multi-Flop Synchronizers, Gray Pointers, and Async FIFOs

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Why Multi-Bit Buses Fail Across Asynchronous Clocks

When a source register clocked by $\text{CLK}_A$ feeds a destination register clocked by an unrelated asynchronous clock $\text{CLK}_B$, any rising edge of $\text{CLK}_B$ can coincide with the source data transition aperture. Sending a raw multi-bit binary bus directly into parallel destination flip-flops fails for two distinct reasons:
1. **Metastability divergence:** Each flip-flop independently resolves near $V_M$ over a random interval; if any combinational logic sits before synchronization or if different destination bits sample slightly skewed wire delays, the captured word can represent an invalid intermediate state (e.g., `0111` $\to$ `1000` capturing `1111` or `0000`).
2. **Divergent fan-out:** Splitting one unsynchronized signal to two destination flops allows one flop to resolve `0` while the other resolves `1`, corrupting FSM state invariants.

## 2. Multi-Flop Synchronizers and MTBF Scaling

To safely cross a single-bit control signal (registered in $\text{CLK}_A$ with zero combinational logic after the source flop), cascade $N \ge 2$ flip-flops clocked by $\text{CLK}_B$ with **zero combinational logic** between stages. The first flop (`sync_1`) absorbs the asynchronous aperture hit and resolves across nearly a full destination period $t_r = T_B - t_{su} - t_{\text{route}}$ before `sync_2` samples it. For $N = 2$, MTBF scales exponentially with $t_r / \tau$:

$$\text{MTBF}_2 = \frac{\exp(t_r / \tau)}{T_0\,f_B\,f_d}.$$

For ultra-high-frequency clocks where a single period $T_B$ yields insufficient $t_r / \tau$, adding a third flip-flop (`N = 3`) doubles total available settling time to $2\,t_r$ (more accurately multiplying MTBF by $\exp(t_{r,2}/\tau)$), lifting reliability from hours to millennia at the cost of one extra cycle of latency. Note that even a 2-flop synchronizer can miss narrow pulses shorter than $T_B + t_{su} + t_h$ unless widened or latched by a handshake.

## 3. Gray-Coded Pointers and Asynchronous FIFO Depth Sizing

Streaming multi-bit data between $\text{CLK}_A$ (write rate $f_w$) and $\text{CLK}_B$ (read rate $f_r$) relies on an **asynchronous FIFO** whose write and read pointers cross clock domains via two-flop synchronizers *only* after conversion to **Gray code**. Because consecutive Gray pointer values differ in exactly one bit ($d_H = 1$), an asynchronous capture during a pointer increment can only latch *either* the old pointer *or* the new pointer—never a bogus far-away count! Using an extra $(k+1)$-th MSB differentiates full ($w_{\text{ptr}} = \{\overline{r_{\text{MSB}}}, r_{k-1..0}\}$ in Gray reflection) from empty ($w_{\text{ptr}} = r_{\text{ptr}}$) for a $2^k$-entry memory.

To absorb a back-to-back burst of $B$ write words arriving at burst rate $f_w$ (say every $1$ write cycle, or fraction $u_w$ of cycles) while the consumer drains at average rate $f_r \cdot u_r < f_w \cdot u_w$, minimum FIFO depth must hold the excess accumulation over burst duration $T_{\text{burst}} = B / (f_w u_w)$:

$$D_{\min} \ge B - \left\lfloor \frac{B}{f_w u_w} \cdot f_r u_r \right\rfloor \quad \text{(rounded up to next } 2^k \text{ for binary/Gray pointer wrapping)}.$$

For infrequent multi-bit control transfers, a closed-loop **4-phase Req/Ack handshake** synchronizes `req` into $\text{CLK}_B$ ($N_B$ flops) and `ack` back into $\text{CLK}_A$ ($N_A$ flops), guaranteeing data stability until acknowledgement at a maximum transfer rate bounded by $2(N_A T_A + N_B T_B)$ round-trip latency.

## 4. Worked Example: Two-Flop vs. Three-Flop MTBF and Async FIFO Depth

Evaluate a synthetic CDC bridge between a $125\text{ MHz}$ sensor domain and a $200\text{ MHz}$ ($T_B = 5.00\text{ ns}$) receiver with $T_0 = 0.10\text{ ns}$, $\tau = 0.18\text{ ns}$, $t_{su} = 0.20\text{ ns}$, and data toggle rate $f_d = 20\text{ MHz}$ ($1\text{ yr} = 3.1536 \times 10^7\text{ s}$):
1. **2-flop vs. 3-flop MTBF:** With $t_r = 5.00 - 0.20 = 4.80\text{ ns}$ ($t_r/\tau = 26.667$), a 2-flop synchronizer yields:
   $$\text{MTBF}_2 = \frac{e^{26.667}}{(10^{-10})(2.0 \times 10^8)(2.0 \times 10^7)} = \frac{3.813 \times 10^{11}}{4.0 \times 10^5} = 9.53 \times 10^5\text{ s} \approx 11.0\text{ days}.$$
   Adding a third stage with $t_{r,2} = 4.80\text{ ns}$ multiplies MTBF by $e^{26.667} = 3.813 \times 10^{11}$, raising $\text{MTBF}_3$ to $3.63 \times 10^{17}\text{ s} \approx 1.15 \times 10^{10}\text{ yr}$.
2. **Async FIFO burst depth:** If bursts of $B = 80$ words write continuously at $f_w = 100\text{ MHz}$ ($T_{\text{burst}} = 800\text{ ns}$) while reads drain continuously at $f_r = 60\text{ MHz}$, the reader drains $\lfloor 800\text{ ns} \times 0.060\text{ word/ns} \rfloor = 48$ words during the burst, requiring at least $D_{\min} = 80 - 48 = 32$ entries (a $32$-deep, $5$-bit Gray-pointer FIFO; if pointer-sync latency delays initial read start by $2$ read cycles, add $2$ extra margin slots, rounding up to $64$).

## 5. Model Assumptions and Scope Boundaries

Gray pointer safety assumes strictly sequential $+1$ pointer increments and uniform routing skew under one clock cycle across pointer bits. Multi-clock PLL phase alignment and formal CDC static structural linting belong to downstream EDA tools.
