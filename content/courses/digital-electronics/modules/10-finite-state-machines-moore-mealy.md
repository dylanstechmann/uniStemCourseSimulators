# Finite-State Machines: Moore vs. Mealy Synthesis, Encoding, and Hazard-Free Outputs

**Course:** Digital Logic and Computer Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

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

## 4. First-Principles Derivation

### A. Formal 6-Tuple Moore–Mealy Equivalence and State-Count Bounds

Formally define a synchronous finite-state machine as a $6$-tuple:

$$M = (S,\; \Sigma,\; \Omega,\; \delta,\; \lambda,\; s_0),$$

where $S$ is the finite state set ($|S| = N$), $\Sigma$ is the finite input alphabet, $\Omega$ is the finite output alphabet, $s_0 \in S$ is the initial reset state, and $\delta: S \times \Sigma \to S$ is the next-state transition function. The two canonical architectures differ exclusively in the domain of the output map $\lambda$:

$$\lambda_{\text{Moore}}: S \to \Omega, \qquad \lambda_{\text{Mealy}}: S \times \Sigma \to \Omega.$$

**Equivalence & Splitting Theorem:** Every Moore machine $M_{\text{Moore}}$ converts directly into a behaviorally equivalent Mealy machine with identical state count $|S_{\text{Mealy}}| = |S_{\text{Moore}}|$ simply by ignoring the input argument, $\lambda_{\text{Mealy}}(s, x) \equiv \lambda_{\text{Moore}}(s)$ (or advancing outputs one cycle earlier via $\lambda_{\text{Mealy}}(s, x) = \lambda_{\text{Moore}}(\delta(s, x))$). Conversely, converting an $N$-state Mealy machine into an equivalent Moore machine requires separating every state $s \in S_{\text{Mealy}}$ into one Moore state $(s, y)$ for each distinct output symbol $y \in \Omega$ emitted along transitions *entering* $s$:

$$S_{\text{Moore}} \subseteq S_{\text{Mealy}} \times \Omega \implies |S_{\text{Mealy}}| \le |S_{\text{Moore}}| \le |\Omega|\,|S_{\text{Mealy}}|.$$

More sharply, if state $s_j$ has $k_j \le |\Omega|$ distinct output values across its incoming arcs (with $k_j \ge 1$ for reachable states), the split Moore realization uses $\sum_{j=1}^{N} k_j$ states before minimization, incurring a mandatory $+1$ clock-cycle latency shift on input-triggered assertions because $\lambda_{\text{Moore}}$ only updates after the next rising clock edge latches the transition into $(s_j, y)$.

### B. State-Minimization Partition Refinement (Equivalence Classes $\Pi_k$)

Define the extended transition function $\hat{\delta}(s, w)$ inductively over finite input strings $w \in \Sigma^*$ ($\hat{\delta}(s, \varepsilon) = s$, $\hat{\delta}(s, wx) = \delta(\hat{\delta}(s, w), x)$). Two states $s_a, s_b \in S$ are **$k$-equivalent** ($s_a \equiv_k s_b$) if they emit identical outputs across all input strings of length at most $k$. For a Moore machine, equivalence refines inductively across partitions $\Pi_0, \Pi_1, \dots$ of $S$:

$$\begin{aligned}
s_a \equiv_0 s_b &\iff \lambda(s_a) = \lambda(s_b), \\
s_a \equiv_{k+1} s_b &\iff (s_a \equiv_k s_b) \;\land\; \forall x \in \Sigma:\; \delta(s_a, x) \equiv_k \delta(s_b, x).
\end{aligned}$$

*Termination and Uniqueness Proof:* At each step, $\Pi_{k+1}$ refines $\Pi_k$, so the block count satisfies $1 \le |\Pi_0| \le |\Pi_1| \le \dots \le |S|$. Once $\Pi_{k+1} = \Pi_k$, induction guarantees $\Pi_{k+m} = \Pi_k$ for all $m \ge 1$ (no future string of any length can distinguish two states in the same block). Because strict refinement increases $|\Pi_k|$ by at least $1$ each step and $|\Pi_k|$ cannot exceed $|S|$, stabilization is guaranteed in at most $|S| - 1$ iterations (and Hopcroft's splitter-queue algorithm computes the coarsest stable partition $\Pi^*$ in $O(|\Sigma|\,|S|\log|S|)$ time). Contracting each equivalence class $[s] \in \Pi^*$ into a single quotient state yields the unique minimal reachable FSM up to state relabeling (Myhill–Nerode isomorphism).

### C. Binary vs. One-Hot Flip-Flop Count and Combinational-Cone Area-Speed Scaling

Let an $N$-state FSM have average in-degree $d_{\text{in}}$ (number of predecessor states transitioning into a typical state $s_j$) and $m$ binary control inputs ($|\Sigma| = 2^m$). Contrast register overhead, illegal-code exposure, and next-state combinational fan-in between minimal binary and one-hot encodings:

$$\begin{aligned}
R_{\text{bin}} &= \lceil \log_2 N \rceil, & U_{\text{bin}} &= 2^{\lceil \log_2 N \rceil} - N, & \text{Fan-in}_{\text{bin}} &\le \lceil \log_2 N \rceil + m, \\
R_{\text{OH}} &= N, & U_{\text{OH}} &= 2^N - N, & \text{Fan-in}_{\text{OH}}(s_j) &\approx d_{\text{in}}(j) + m_j.
\end{aligned}$$

In minimal binary encoding, each next-state flip-flop $D_r$ is a Boolean function of all $R_{\text{bin}}$ current-state bits plus inputs, causing combinational cone depth on $K$-input LUTs or fan-in-$k$ CMOS gates to grow logarithmically as $O(\log_K(\log_2 N + m))$. In one-hot encoding, state $s_j$ is represented by a dedicated flip-flop $Q_j$, so its next-state equation reduces directly to the sum of its incoming transition arcs:

$$D_j = \sum_{i \to j} Q_i \cdot C_{ij}(X),$$

where $C_{ij}(X)$ is the branch guard from predecessor $s_i$ to $s_j$. Whenever $d_{\text{in}}(j)$ is small ($2\text{–}4$ incoming arcs, typical of protocol controllers), each $D_j$ fits inside a single $4$- or $6$-LUT regardless of $N$, achieving constant $O(1)$ next-state logic depth and maximizing $f_{\max}$—while switching exactly $2$ state flip-flops per transition (Hamming distance $2$ between distinct one-hot words) rather than up to $\lceil \log_2 N \rceil$ simultaneous toggles in arbitrary binary encodings.

## 5. Quantitative Scaling & Regime Comparison

| FSM Architecture / Encoding ($N$ states) | Flip-Flops $R$ | Illegal Codes $U$ | Next-State Logic Depth | Output Latency & Glitch Immunity | Target Silicon / FPGA Regime |
| --- | --- | --- | --- | --- | --- |
| Minimal binary + Moore | $\lceil \log_2 N \rceil$ | $2^R - N$ | $O(\log(\log_2 N + m))$ | $+1$ cycle; glitch-free if outputs registered | Area-minimal ASICs with large $N > 32$ |
| Gray-coded + Moore | $\lceil \log_2 N \rceil$ | $2^R - N$ | Moderate; cyclic adjacencies | $d_H = 1$ sequential steps; low power | Linear/cyclic sequence controllers |
| One-hot + Moore | $N$ | $2^N - N$ | $O(\log d_{\text{in}}) \approx O(1)$ | Direct state-bit outputs; high $f_{\max}$ | FPGA fabrics ($N \le 32$, abundant flops + LUTs) |
| Minimal binary + Unregistered Mealy | $\lceil \log_2 N \rceil$ | $2^R - N$ | Compact state count | $0$-cycle response; passes input glitches! | Strictly synchronized internal sub-blocks only |
| Registered Mealy (lookahead output FF) | $\lceil \log_2 N \rceil + |\text{out}|$ | $2^R - N$ | Computes $Y[t+1]$ ahead | $1$-cycle aligned; completely glitch-free | High-speed interface controllers (SPI/DMA/bus) |

## 6. Worked Example: Sequence Detector Synthesis (Moore vs. Mealy & Encoding)

Design an overlapping serial sequence detector asserting $Y = 1$ whenever input stream $X$ ends in `101`:
1. **State count comparison:** A **Mealy** detector requires $3$ states (`S0` = idle, `S1` = saw `1`, `S2` = saw `10`), asserting $Y = 1$ in `S2` whenever $X = 1$ and transitioning immediately back to `S1` (because the trailing `1` starts the next overlapping `101`). A **Moore** detector requires $4$ states (`S0`, `S1`, `S2`, and `S3` = saw `101` with $Y = 1$), delaying output assertion until the clock edge enters `S3`.
2. **Binary vs. one-hot hardware:** For an $11$-state protocol controller, minimal binary encoding uses $\lceil \log_2 11 \rceil = 4$ flip-flops, leaving $2^4 - 11 = 5$ unused recovery states; one-hot encoding uses $11$ flip-flops, leaving $2^{11} - 11 = 2037$ illegal states requiring an explicit safe-reset default clause.
3. **Moore timing check:** If next-state logic has $t_{pd,\delta} = 1.80\text{ ns}$, output decode $t_{pd,\lambda} = 0.90\text{ ns}$, $t_{pcq} = 0.35\text{ ns}$, and $t_{su} = 0.25\text{ ns}$, internal state loop limits $T_{\text{clk},\min} = 0.35 + 1.80 + 0.25 = 2.40\text{ ns}$ ($416.7\text{ MHz}$), whereas an external path reading $Y$ sees $0.35 + 0.90 = 1.25\text{ ns}$ before external routing.

## 7. Model Breakdown & Silicon/Board Confounders

1. **Unsynchronized Inputs Causing Multi-Bit FSM State Fork:** Feeding a raw asynchronous external signal directly into an FSM's next-state logic allows different state flip-flops to see opposite logic levels across the same rising clock edge due to unequal routing delays—forking a one-hot machine into a zero-hot (`0000`) or dual-hot (`0110`) illegal state permanently unless every asynchronous input passes through a dedicated synchronizer first.
2. **Synthesis Optimizers Deleting `default` Safe-Recovery Clauses:** Many RTL synthesis tools detect that an enumerated state vector can never legally leave its declared states under ideal reset and aggressively optimize away the `default: next_state = IDLE;` branch (treating all $U$ unused codes as don't-cares!) unless safe-FSM synthesis attributes (`fsm_safe_state`) explicitly preserve recovery logic.
3. **Cascaded Mealy Combinational Loops:** Connecting Module A's unregistered Mealy output (`req`) to Module B's unregistered Mealy input (`ack`) while feeding `ack` back to Module A creates a zero-register combinational feedback loop that either oscillates uncontrollably or defeats static timing analysis completely.
4. **Output Decoding Glitches in Unregistered Binary Moore FSMs:** Even though a Moore output depends solely on registered state bits $S[t]$, transitioning between two states with $d_H > 1$ (e.g., `01` $\to$ `10`) lets slight clock-to-Q skew momentarily visit `00` or `11`, producing a combinational glitch on $\lambda(S[t])$ unless outputs are registered or directly driven by one-hot/Gray state bits.

State-table synthesis assumes glitch-free synchronous inputs already synchronized to `CLK` (see Week 13 for asynchronous inputs). Formal temporal-logic equivalence proofs (LTL/CTL), foundry synthesis sign-off, safety-critical hardware certification (DO-254 / IEC 61508), and clinical device claims are outside this synthetic module.
