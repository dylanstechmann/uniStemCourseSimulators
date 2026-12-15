# Finite-State Machines: Moore vs. Mealy Synthesis, Encoding, and Hazard-Free Outputs

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Moore vs. Mealy State-Machine Architectures

A synchronous finite-state machine (FSM) updates an $R$-bit state register $S[t]$ on every rising clock edge via next-state combinational logic $S[t+1] = \delta(S[t], X[t])$. Two canonical output conventions determine latency, state count, and glitch exposure:
- **Moore FSM:** Output depends strictly on the current state: $Y[t] = \lambda(S[t])$. Because $Y$ changes only after clock-to-Q propagation of $S[t]$, inputs $X[t]$ cannot feed combinational glitches straight to outputs, and cascaded Moore machines form no combinational loops across modules. Reacting to an input change takes at least one full clock cycle.
- **Mealy FSM:** Output depends on both current state and current inputs: $Y[t] = \lambda(S[t], X[t])$. Mealy machines respond within the *same* cycle as an input edge and frequently require fewer states than an equivalent Moore machine, but asynchronous or bouncy changes on $X[t]$ propagate combinationally to $Y[t]$ and tighten downstream setup paths ($t_{\text{in}\to\text{out}} + t_{\text{downstream}}$). Passing Mealy outputs through an output flip-flop (**registered Mealy**) recovers glitch immunity while keeping Mealy state compactness.

## 2. State Encoding: Binary, Gray, and One-Hot Trade-Offs

Encoding $N_{\text{states}}$ states into $R$ flip-flops trades register area against next-state combinational depth:
- **Minimal binary encoding:** Uses $R = \lceil \log_2 N_{\text{states}} \rceil$ flip-flops, leaving $2^R - N_{\text{states}}$ unused codes. Next-state logic depends on up to $R$ state bits plus inputs.
- **Gray encoding:** Also uses $R = \lceil \log_2 N_{\text{states}} \rceil$ flip-flops, ordered so adjacent transitions flip only one bit ($d_H = 1$), minimizing switching power and combinational output decoding glitches on counter-like sequences.
- **One-hot encoding:** Assigns one flip-flop per state ($R = N_{\text{states}}$) with exactly one bit equal to `1`. Although register count scales as $O(N_{\text{states}})$, next-state and output logic simplify to tiny 2-to-4-input OR/AND terms—matching FPGA architectures rich in flip-flops and $K$-input LUTs and yielding higher $f_{\max}$.

Unused bit patterns ($2^R - N_{\text{states}}$ states in binary, or $2^N - N$ illegal codes in one-hot) pose a lockup hazard if single-event upsets or power-on noise land the register outside valid states; defensive RTL synthesizes explicit `default` transitions back to a safe `IDLE` or `RESET` state.

## 3. State Minimization and Equivalent-State Partitioning

Two states $S_a, S_b$ are equivalent if they produce identical output sequences for every finite input sequence. Partition-refinement (Moore reduction) starts by grouping states with identical outputs (0-equivalent), then iteratively splits groups whose next-state targets for any input $X$ fall into different equivalence classes until partitions stabilize.

## 4. Worked Example: Sequence Detector Synthesis (Moore vs. Mealy & Encoding)

Design an overlapping serial sequence detector asserting $Y = 1$ whenever input stream $X$ ends in `101`:
1. **State count comparison:** A **Mealy** detector requires $3$ states (`S0` = idle, `S1` = saw `1`, `S2` = saw `10`), asserting $Y = 1$ in `S2` whenever $X = 1$ and transitioning immediately back to `S1` (because the trailing `1` starts the next overlapping `101`). A **Moore** detector requires $4$ states (`S0`, `S1`, `S2`, and `S3` = saw `101` with $Y = 1$), delaying output assertion until the clock edge enters `S3`.
2. **Binary vs. one-hot hardware:** For an $11$-state protocol controller, minimal binary encoding uses $\lceil \log_2 11 \rceil = 4$ flip-flops, leaving $2^4 - 11 = 5$ unused recovery states; one-hot encoding uses $11$ flip-flops, leaving $2^{11} - 11 = 2037$ illegal states requiring an explicit safe-reset default clause.
3. **Moore timing check:** If next-state logic has $t_{pd,\delta} = 1.80\text{ ns}$, output decode $t_{pd,\lambda} = 0.90\text{ ns}$, $t_{pcq} = 0.35\text{ ns}$, and $t_{su} = 0.25\text{ ns}$, internal state loop limits $T_{\text{clk},\min} = 0.35 + 1.80 + 0.25 = 2.40\text{ ns}$ ($416.7\text{ MHz}$), whereas an external path reading $Y$ sees $0.35 + 0.90 = 1.25\text{ ns}$ before external routing.

## 5. Model Assumptions and Scope Boundaries

State-table synthesis assumes glitch-free synchronous inputs already synchronized to `CLK` (see Week 13 for asynchronous inputs). Formal temporal-logic equivalence proofs (LTL/CTL) are outside this module.
