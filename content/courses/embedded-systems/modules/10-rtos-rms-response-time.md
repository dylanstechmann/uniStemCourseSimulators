# Real-Time Scheduling I: Cyclic Executives, Rate Monotonic (RMS), and Response-Time Analysis

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Cyclic Executives vs. Preemptive Fixed-Priority Scheduling

Simple firmware often runs a non-preemptive **cyclic executive** (superloop + timer tick) using a major cycle $H = \text{lcm}(T_1, \dots, T_n)$ subdivided into minor frames $F$. A valid minor frame must divide $H$, fit all assigned slice execution times, and satisfy $2F - \gcd(F, T_i) \le D_i$ for every task. When tasks span wide period ratios (e.g., $1\text{ ms}$ motor control alongside $700\text{ ms}$ telemetry), splitting long tasks into deterministic state-machine slices becomes brittle—motivating a preemptive Real-Time Operating System (RTOS).

## 2. Rate Monotonic Scheduling (RMS) and the Liu–Layland Bound

Under **Rate Monotonic Scheduling (RMS)** for $n$ independent, periodic, implicit-deadline ($D_i = T_i$) tasks on a single CPU, fixed priorities are assigned strictly in order of shortest period ($T_1 < T_2 < \dots < T_n \implies P_1 > P_2 > \dots > P_n$). Total processor utilization is $U = \sum_{i=1}^n \frac{C_i}{T_i}$. Liu and Layland (1973) proved that any such task set is guaranteed schedulable under RMS if:

$$U = \sum_{i=1}^n \frac{C_i}{T_i} \le U_{\text{LL}}(n) = n\left(2^{1/n} - 1\right).$$

For $n = 1, 2, 3, 4, \infty$, $U_{\text{LL}}(n)$ evaluates to $1.0000$, $0.82843$, $0.77976$, $0.75683$, and $\ln(2) \approx 0.69315$. Crucially, $U \le U_{\text{LL}}(n)$ is a **sufficient** condition, not necessary:
- If $U > 1$, the task set is strictly **infeasible** under any single-core scheduler.
- If $U_{\text{LL}}(n) < U \le 1$, RMS *may still be schedulable* (especially when periods are harmonic, where RMS achieves $100\%$ utilization!), so an exact test is required.

## 3. Critical Instant Theorem and Exact Response-Time Analysis (RTA)

The **Critical Instant Theorem** states that a task $\tau_i$ experiences its longest possible response time $R_i$ when released simultaneously with all higher-priority tasks $hp(i) = \{1, \dots, i-1\}$. Counting worst-case preemption cycles from each higher-priority task $j \in hp(i)$ during window $R_i$ produces the exact fixed-point **Response-Time Analysis (RTA)** recurrence:

$$R_i^{(k+1)} = C_i + \sum_{j \in hp(i)} \left\lceil \frac{R_i^{(k)}}{T_j} \right\rceil C_j, \qquad R_i^{(0)} = C_i.$$

Because the right-hand side is monotonically non-decreasing, iterating from $R_i^{(0)} = C_i$ either converges to the exact worst-case response time $R_i$ (schedulable iff $R_i \le D_i$) or exceeds $D_i$ (proving deadline miss). Unlike the Liu–Layland bound, RTA handles arbitrary deadlines ($D_i \le T_i$), release jitter, and RTOS context-switch overhead cleanly.

## 4. First-Principles Derivation

### A. Proof of the Liu–Layland RMS Utilization Bound ($U_{\text{LL}}(n) \to \ln 2$)

Seek the **least upper bound** $U_{\text{LL}}(n)$: the minimum processor utilization among all $n$-task implicit-deadline sets that *fully utilize* the processor under RMS (meaning increasing any $C_i$ by $\varepsilon > 0$ causes a deadline miss). By the Critical Instant Theorem, release all $n$ tasks simultaneously at $t = 0$ with $T_1 < T_2 < \dots < T_n$. First, note that any task set with $T_n \ge 2 T_1$ can be transformed into one with $T_n < 2 T_1$ (by doubling $T_1$ and transferring execution time to $C_n$) while strictly *decreasing* total utilization $U$; hence the worst-case least upper bound satisfies $T_1 < T_2 < \dots < T_n < 2 T_1$.

In the critical window $[0, T_n]$, every task $\tau_i$ ($i < n$) releases **twice**: once at $t = 0$ and once at $t = T_i < T_n$, while $\tau_n$ releases once at $t = 0$ and must finish at $t = T_n$. Fully utilizing $[0, T_n]$ without idle time sets each higher-priority execution time equal to the gap before the next release, $C_i = T_{i+1} - T_i$ for $i = 1, \dots, n-1$, so the second release of $\tau_i$ completes just inside $[0, T_n]$; the remaining processor time for $\tau_n$ is:

$$C_n = T_n - 2\sum_{i=1}^{n-1} C_i = T_n - 2(T_n - T_1) = 2 T_1 - T_n.$$

Define adjacent period ratios $g_i = T_{i+1} / T_i > 1$ for $i = 1, \dots, n-1$, so $T_n / T_1 = \prod_{i=1}^{n-1} g_i < 2$. Substituting $C_i / T_i = g_i - 1$ (for $i < n$) and $C_n / T_n = 2(T_1 / T_n) - 1 = 2 / \prod_{i=1}^{n-1} g_i - 1$ writes total utilization purely as a function of the $(n-1)$ ratios:

$$U(g_1, \dots, g_{n-1}) = \sum_{i=1}^{n-1} (g_i - 1) + \frac{2}{\prod_{j=1}^{n-1} g_j} - 1.$$

Differentiating with respect to each $g_k$ and setting $\partial U / \partial g_k = 0$ to find the minimum gives:

$$\frac{\partial U}{\partial g_k} = 1 - \frac{2}{g_k \prod_{j=1}^{n-1} g_j} = 0 \quad \Longrightarrow \quad g_k \prod_{j=1}^{n-1} g_j = 2 \quad \forall k \in \{1, \dots, n-1\}.$$

Because the product $\prod_{j=1}^{n-1} g_j$ is identical for every $k$, all ratios must be equal: $g_1 = g_2 = \dots = g_{n-1} = g$, giving $g^n = 2 \implies g = 2^{1/n}$. Substituting back proves the exact Liu–Layland least upper bound:

$$U_{\text{LL}}(n) = (n - 1)\left(2^{1/n} - 1\right) + \frac{2}{2^{(n-1)/n}} - 1 = n\left(2^{1/n} - 1\right).$$

Taking the large-task limit via $x = 1/n \to 0^+$ and L'Hôpital's rule yields:

$$\lim_{n \to \infty} n\left(2^{1/n} - 1\right) = \lim_{x \to 0^+} \frac{2^x - 1}{x} = \left.\frac{d}{dx}\left(e^{x \ln 2}\right)\right|_{x=0} = \ln 2 \approx 0.69315.$$

### B. The Hyperbolic Bound (Bini–Buttazzo–Buttazzo)

Returning to the critical-instant full-utilization identity above, note that $U_i = g_i - 1 \implies g_i = 1 + U_i$ for $i = 1, \dots, n-1$, while $1 + U_n = 2 / \prod_{i=1}^{n-1} g_i = 2 / \prod_{i=1}^{n-1} (1 + U_i)$. Multiplying across reveals that the exact boundary surface in utilization space $(U_1, \dots, U_n)$ is **not** a flat hyperplane $\sum U_i = U_{\text{LL}}(n)$, but a strictly convex hyperbola:

$$\prod_{i=1}^{n} \left(1 + U_i\right) \le 2.$$

By the AM–GM inequality, $\left(\prod_{i=1}^n (1 + U_i)\right)^{1/n} \le 1 + \frac{1}{n}\sum_{i=1}^n U_i$, with equality **only** when every task has identical utilization ($U_1 = \dots = U_n$). Consequently, whenever task utilizations are unequal (the norm in real firmware, where one fast control loop dominates CPU share), the Hyperbolic Bound strictly dominates Liu–Layland while retaining $O(n)$ computational complexity: if $U \le U_{\text{LL}}(n)$, then $\prod(1 + U_i) \le 2$ automatically holds, yet many sets with $U > U_{\text{LL}}(n)$ still satisfy $\prod(1 + U_i) \le 2$!

### C. Exact Joseph–Pandya Response-Time Analysis (RTA) Fixed-Point Proof

For general periods (harmonic or non-harmonic) and constrained deadlines $D_i \le T_i$, define the cumulative higher-priority workload demand function on $[0, t]$ from the critical instant:

$$W_i(t) = C_i + \sum_{j \in hp(i)} \left\lceil \frac{t}{T_j} \right\rceil C_j.$$

Task $\tau_i$ completes at the **earliest** instant $t > 0$ where cumulative processor supply ($t$) matches cumulative demand $W_i(t)$, i.e., the least fixed point $R_i = \min\{t > 0 : W_i(t) = t\}$. Because $\lceil t / T_j \rceil$ is monotonically non-decreasing and left-continuous in $t$, the operator $W_i(\cdot)$ is monotone: $t_1 \le t_2 \implies W_i(t_1) \le W_i(t_2)$. Starting from the lower bound $R_i^{(0)} = C_i \le R_i$, induction on the recurrence

$$R_i^{(k+1)} = W_i\!\left(R_i^{(k)}\right) = C_i + \sum_{j \in hp(i)} \left\lceil \frac{R_i^{(k)}}{T_j} \right\rceil C_j$$

shows $R_i^{(0)} \le R_i^{(1)} \le \dots \le R_i$. Every strict step $R_i^{(k+1)} > R_i^{(k)}$ adds at least one full higher-priority execution quantum $\min_{j \in hp(i)} C_j > 0$. Therefore, within finitely many iterations, either $R_i^{(k+1)} = R_i^{(k)} \le D_i$ (proving exact schedulability at the least fixed point $R_i$) or $R_i^{(k+1)} > D_i$ (proving a deadline miss at the critical instant). Note that when $D_i < T_i$, **Deadline Monotonic (DM)** priority assignment ($D_1 < D_2 < \dots < D_n$) replaces RMS as the optimal fixed-priority ordering, while the exact same RTA recurrence applies verbatim!

## 5. Quantitative Scaling & Regime Comparison

| Fixed-Priority Schedulability Test | Complexity | Exactness | Max Guaranteed $U$ ($n \to \infty$) | When to Use in Embedded Firmware |
| --- | --- | --- | --- | --- |
| Liu–Layland bound $\sum U_i \le n(2^{1/n}-1)$ | $O(n)$ | Sufficient only ($D_i = T_i$) | $\ln 2 \approx 69.3\%$ | Rapid initial screening on equal-load task sets |
| Hyperbolic bound $\prod (1 + U_i) \le 2$ | $O(n)$ | Sufficient only ($D_i = T_i$) | Up to $\sim 78\text{–}95\%$ for skewed $U_i$ | Tighter $O(n)$ online admission test without iteration |
| Harmonic RMS ($T_{i+1} / T_i \in \mathbb{Z}^+$) | $O(n)$ | Necessary & sufficient ($D_i = T_i$) | $100\%$ | Control systems with power-of-2 / integer-multiple timer ticks |
| Joseph–Pandya exact RTA fixed point | Pseudo-polynomial | Necessary & sufficient ($D_i \le T_i$) | Up to $100\%$ (task-dependent) | Mandatory final proof whenever $U > U_{\text{LL}}(n)$ or $D_i < T_i$ |
| Non-preemptive cyclic executive | NP-hard packing | Constructive schedule | Lower due to frame fragmentation | Ultra-small MCUs without RTOS; brittle to code growth |

## 6. Worked Example: Synthetic 3-Task RMS Liu–Layland Check and Exact RTA

Consider three independent periodic tasks on a single MCU core with zero blocking and $D_i = T_i$:
- $\tau_1$: $C_1 = 0.60\text{ ms}$, $T_1 = 2.00\text{ ms}$ ($u_1 = 0.300$)
- $\tau_2$: $C_2 = 1.20\text{ ms}$, $T_2 = 5.00\text{ ms}$ ($u_2 = 0.240$)
- $\tau_3$: $C_3 = 2.60\text{ ms}$, $T_3 = 10.00\text{ ms}$ ($u_3 = 0.260$)

1. **Utilization vs. Liu–Layland & Hyperbolic Bounds:** $U = 0.300 + 0.240 + 0.260 = 0.8000 > U_{\text{LL}}(3) = 0.77976$, and $\prod(1 + U_i) = (1.30)(1.24)(1.26) = 2.031 > 2$, so both sufficient tests are **inconclusive** (not a proof of failure!).
2. **Exact RTA for $\tau_1$ and $\tau_2$:** $R_1 = 0.60 \le 2.00$; for $\tau_2$, $R_2^{(0)} = 1.20 \to 1.20 + \lceil 1.2/2 \rceil(0.60) = 1.80 \to 1.20 + \lceil 1.8/2 \rceil(0.60) = 1.80\text{ ms} \le 5.00\text{ ms}$.
3. **Exact RTA for $\tau_3$:**
   - $R_3^{(0)} = 2.60\text{ ms}$
   - $R_3^{(1)} = 2.60 + \lceil 2.60/2 \rceil(0.60) + \lceil 2.60/5 \rceil(1.20) = 2.60 + 2(0.60) + 1(1.20) = 5.00\text{ ms}$
   - $R_3^{(2)} = 2.60 + \lceil 5.00/2 \rceil(0.60) + \lceil 5.00/5 \rceil(1.20) = 2.60 + 3(0.60) + 1(1.20) = 5.60\text{ ms}$
   - $R_3^{(3)} = 2.60 + \lceil 5.60/2 \rceil(0.60) + \lceil 5.60/5 \rceil(1.20) = 2.60 + 3(0.60) + 2(1.20) = 6.80\text{ ms}$
   - $R_3^{(4)} = 2.60 + \lceil 6.80/2 \rceil(0.60) + \lceil 6.80/5 \rceil(1.20) = 2.60 + 4(0.60) + 2(1.20) = 7.40\text{ ms}$
   - $R_3^{(5)} = 2.60 + \lceil 7.40/2 \rceil(0.60) + \lceil 7.40/5 \rceil(1.20) = 2.60 + 4(0.60) + 2(1.20) = 7.40\text{ ms}$ (converged!).
   Since $R_3 = 7.40\text{ ms} \le 10.00\text{ ms}$, the task set is **provably schedulable** despite exceeding $U_{\text{LL}}(3)$.

## 7. Model Breakdown & Hardware/Timing Confounders

1. **RTOS Tick ISR, Context-Switch, and Cache-Related Preemption Delay (CRPD):** Classic RTA assumes zero preemption overhead, yet every task switch saves/restores registers (`PendSV`), walks the ready list, and evicts hot cache lines of the preempted task. Failing to inflate $C_j$ by $2\,t_{\text{ctx}} + t_{\text{crpd}}$ and add a highest-priority `SysTick` task ($C_{\text{tick}}, T_{\text{tick}}$) underpredicts $R_i$ on high-rate kernels.
2. **Release Jitter ($J_j$) and Back-to-Back Burst Preemption:** If a higher-priority task $\tau_j$ is triggered by a jittery communication queue or delayed timer tick with release jitter $J_j$, two consecutive jobs can arrive as close as $T_j - J_j$, requiring the jitter-corrected RTA interference term $\lceil (R_i + J_j) / T_j \rceil C_j$.
3. **Self-Suspension Breaking the Critical Instant Theorem:** When a higher-priority task blocks mid-execution on a slow SPI/I2C poll or `vTaskDelay`, it splits into deferred execution bursts that can cause *worse* interference on lower-priority tasks than synchronous critical-instant release—invalidating standard RTA unless suspension time is added to $J_j$.
4. **Optimistic WCET Measurement vs. True Worst-Case Paths:** Measuring $C_i$ with bench-top GPIO toggles captures average branch/cache behavior rather than worst-case data-dependent loops, flash wait-state stalls, or rare error-recovery paths, causing field deadline misses even when algebraic RTA shows comfortable margin.

Standard RTA models above are synthetic single-core instructional derivations; multicore interference certification and automotive/avionics timing qualification (ISO 26262 / DO-178C) require independent trace and static-WCET verification outside course scope.
