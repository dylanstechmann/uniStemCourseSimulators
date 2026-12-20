# Real-Time Scheduling I: Rate Monotonic Liu-Layland and Exact Response-Time Analysis

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Periodic Real-Time Task Model and Processor Utilization

In hard real-time firmware, missing a single deadline constitutes a timing failure regardless of average throughput. Each independent periodic task $\tau_i$ ($i = 1, \dots, n$) is characterized by three parameters:
- **Worst-case execution time $C_i$:** Static WCET bound (module 7) per job release.
- **Period (or minimum inter-arrival time) $T_i$:** Time between successive releases of $\tau_i$.
- **Relative deadline $D_i$:** Maximum allowed elapsed time from release to completion; in the implicit-deadline model, $D_i = T_i$.

Total processor utilization $U$ sums the fractional CPU demand of all $n$ tasks:

$$U = \sum_{i=1}^{n} \frac{C_i}{T_i}.$$

Clearly $U \le 1.0$ is a **necessary** condition for single-core schedulability—any periodic task set with $U > 1.0$ accumulates unbounded backlog and misses deadlines under *every* scheduling policy.

## 2. Rate Monotonic Priority Assignment and Liu-Layland Bound

Under **Rate Monotonic (RM)** fixed-priority preemptive scheduling (with implicit deadlines $D_i = T_i$), priorities are assigned strictly in inverse order of period: **shorter period receives higher static priority** ($T_1 \le T_2 \le \dots \le T_n \implies P_1 \ge P_2 \ge \dots \ge P_n$). Liu and Layland proved that RM is optimal among all fixed-priority assignments for independent implicit-deadline tasks.

Furthermore, a set of $n$ independent periodic tasks is **guaranteed** RM-schedulable if its total utilization satisfies the **Liu-Layland sufficient bound**:

$$U \le U_{\text{LL}}(n) = n\left(2^{1/n} - 1\right).$$

Evaluating $U_{\text{LL}}(n)$ gives:
- $n = 1 \implies 1.0000$
- $n = 2 \implies 0.8284$
- $n = 3 \implies 0.7798$
- $n = 4 \implies 0.7568$
- $n \to \infty \implies \ln(2) \approx 0.6931$.

**Critical logic rule:** Because $U \le U_{\text{LL}}(n)$ is *sufficient but not necessary*, exceeding $U_{\text{LL}}(n)$ (while keeping $U \le 1.0$) does **not** prove unschedulability—it is **inconclusive**! For example, any **harmonic** task set where every larger period is an integer multiple of all smaller periods ($T_2 = k_1 T_1$, $T_3 = k_2 T_2$) remains RM-schedulable all the way up to $U = 1.00$.

## 3. Critical Instant Theorem and Exact Response-Time Analysis (RTA)

When $U_{\text{LL}}(n) < U \le 1.0$ (or when constrained deadlines $D_i \le T_i$ require **Deadline Monotonic** priority order), **Exact Response-Time Analysis (RTA)** provides a necessary and sufficient test.

By Liu and Layland's **Critical Instant Theorem**, the worst-case response time $R_i$ of task $\tau_i$ occurs when $\tau_i$ is released simultaneously with *all* higher-priority tasks $\text{hp}(i)$ at $t = 0$. During an interval of length $R_i$, each higher-priority task $\tau_j \in \text{hp}(i)$ can preempt $\tau_i$ at most $\lceil R_i / T_j \rceil$ times, contributing interference $\lceil R_i / T_j \rceil C_j$. Exact worst-case response time $R_i$ is the smallest positive fixed point of:

$$R_i = C_i + \sum_{j \in \text{hp}(i)} \left\lceil \frac{R_i}{T_j} \right\rceil C_j,$$

solved iteratively starting from $R_i^{(0)} = C_i$ (or $R_i^{(0)} = \sum_{j \le i} C_j$):

$$R_i^{(k+1)} = C_i + \sum_{j \in \text{hp}(i)} \left\lceil \frac{R_i^{(k)}}{T_j} \right\rceil C_j.$$

Iteration stops when either $R_i^{(k+1)} = R_i^{(k)}$ (converged; schedulable iff $R_i \le D_i$) or $R_i^{(k+1)} > D_i$ (deadline miss confirmed; abort early).

## 4. First-Principles Derivation

### A. Derivation of the Liu–Layland Bound $n(2^{1/n} - 1)$

Consider $n$ independent implicit-deadline tasks ordered by increasing period $T_1 \le T_2 \le \dots \le T_n$ in the worst-case "fully utilizing" configuration where $T_n < 2 T_1$ (larger period ratios can always be folded without decreasing the least upper bound). Release all $n$ tasks synchronously at $t = 0$ (Critical Instant). Every higher-priority task $\tau_i$ ($i < n$) executes either once or twice inside $[0, T_n]$; to minimize total utilization while fully saturating the processor across $[0, T_n]$ so that $\tau_n$ finishes right at $T_n$, each $\tau_i$ completes its second release just before the next period boundary, setting $C_i = T_{i+1} - T_i$ for $i = 1, \dots, n - 1$ and filling the remainder of $[0, T_n]$ with $C_n = 2 T_1 - T_n$. Define period ratios $r_i = T_{i+1} / T_i \ge 1$ for $i = 1, \dots, n - 1$, noting that $\prod_{i=1}^{n-1} r_i = T_n / T_1 \le 2$. Total utilization becomes:

$$U = \sum_{i=1}^{n-1} \frac{T_{i+1} - T_i}{T_i} + \frac{2 T_1 - T_n}{T_n} = \sum_{i=1}^{n-1} (r_i - 1) + \frac{2}{\prod_{i=1}^{n-1} r_i} - 1 = \sum_{i=1}^{n-1} r_i + \frac{2}{\prod_{i=1}^{n-1} r_i} - n.$$

Differentiating with respect to each ratio $r_k$ and setting $\partial U / \partial r_k = 0$:

$$\frac{\partial U}{\partial r_k} = 1 - \frac{2}{r_k \prod_{i=1}^{n-1} r_i} = 0 \implies r_k \prod_{i=1}^{n-1} r_i = 2 \quad \forall k \in \{1, \dots, n - 1\}.$$

By symmetry all $r_k$ are equal: $r_1 = r_2 = \dots = r_{n-1} = r$, so $r^n = 2 \implies r = 2^{1/n}$. Substituting $r = 2^{1/n}$ into $U$ gives the exact **Liu–Layland least upper bound** and its asymptotic limit:

$$U_{\mathrm{LL}}(n) = (n - 1) 2^{1/n} + \frac{2}{2^{(n-1)/n}} - n = n\left(2^{1/n} - 1\right), \qquad \lim_{n \to \infty} n\left(2^{1/n} - 1\right) = \ln 2 \approx 0.69315.$$

### B. Bini–Buttazzo Hyperbolic Bound

Notice that in the critical-utilization proof above, each task's utilization satisfies $U_i = r_i - 1$ for $i = 1, \dots, n - 1$ and $U_n = 2 / \prod_{i=1}^{n-1} r_i - 1$. Rearranging gives $U_i + 1 = r_i$ for $i < n$ and $U_n + 1 = 2 / \prod_{i=1}^{n-1} r_i$. Multiplying all $n$ factors together cancels every $r_i$ identically:

$$\prod_{i=1}^{n} \left(U_i + 1\right) = \left(\prod_{i=1}^{n-1} r_i\right) \cdot \frac{2}{\prod_{i=1}^{n-1} r_i} = 2.$$

Bini, Buttazzo, and Buttazzo proved that this exact boundary generalizes to a strictly tighter $O(n)$ sufficient schedulability test—the **Hyperbolic Bound**:

$$\prod_{i=1}^{n} \left(U_i + 1\right) \le 2.$$

Because the AM–GM inequality implies $\prod_{i=1}^{n} (U_i + 1) \le (1 + U/n)^n$, whenever $U \le n(2^{1/n} - 1)$ we automatically have $\prod(U_i + 1) \le 2$, with strict improvement whenever task utilizations are unequal! Thus the Hyperbolic Bound strictly dominates Liu–Layland in $O(n)$ time while retaining the same simple closed form.

### C. Joseph–Pandya Exact RTA Fixed-Point Convergence Proof

Define the response-time workload operator on the closed interval $[C_i, \infty)$:

$$W_i(t) = C_i + \sum_{j \in \mathrm{hp}(i)} \left\lceil \frac{t}{T_j} \right\rceil C_j.$$

Observe two properties of $W_i(t)$: (1) **$W_i$ is monotonically non-decreasing** ($t_1 \le t_2 \implies W_i(t_1) \le W_i(t_2)$) because $\lceil t / T_j \rceil$ is non-decreasing and $C_j > 0$; (2) starting from $R_i^{(0)} = C_i$, we have $R_i^{(1)} = W_i(C_i) \ge C_i = R_i^{(0)}$. By mathematical induction, if $R_i^{(k)} \ge R_i^{(k-1)}$, monotonicity gives $R_i^{(k+1)} = W_i(R_i^{(k)}) \ge W_i(R_i^{(k-1)}) = R_i^{(k)}$. Therefore $\{R_i^{(k)}\}$ is a monotonically non-decreasing sequence. Moreover, let $R_i^*$ be the *smallest* true fixed point ($W_i(R_i^*) = R_i^*$). Since $R_i^{(0)} = C_i \le R_i^*$, induction gives $R_i^{(k)} \le W_i(R_i^*) = R_i^*$ for every $k$, so the iteration can **never overshoot $R_i^*$**. Finally, because $W_i(t)$ only jumps at integer multiples of $T_j$ (finitely many discontinuities inside $[C_i, D_i]$), the sequence either reaches $R_i^{(k+1)} = R_i^{(k)} = R_i^* \le D_i$ in finitely many steps or strictly crosses $D_i$—proving exact termination and necessity/sufficiency.

### D. Quantitative Scaling & Regime Comparison

| RM Schedulability Test | Condition | Complexity | Completeness / Tightness |
| --- | --- | --- | --- |
| Total utilization check | $U = \sum C_i / T_i \le 1$ | $O(n)$ | Necessary only (detects overload) |
| Liu–Layland bound | $U \le n(2^{1/n} - 1) \to \ln 2$ | $O(n)$ | Sufficient only; worst-case for near-equal $U_i$ |
| Bini–Buttazzo Hyperbolic | $\prod_{i=1}^n (U_i + 1) \le 2$ | $O(n)$ | Sufficient only; strictly dominates Liu–Layland |
| Exact Joseph–Pandya RTA | $R_i = C_i + \sum_{j \in \mathrm{hp}(i)} \lceil R_i / T_j \rceil C_j \le D_i$ | Pseudo-polynomial | Necessary and sufficient (supports $D_i \le T_i$) |

## 5. Worked Example: Synthetic Task Set `RTOS-Set-8`

Analyze three independent implicit-deadline tasks under RM scheduling:
- $\tau_1$: $C_1 = 1.50\text{ ms}$, $T_1 = D_1 = 5.0\text{ ms}$ (highest priority)
- $\tau_2$: $C_2 = 2.50\text{ ms}$, $T_2 = D_2 = 12.0\text{ ms}$ (middle priority)
- $\tau_3$: $C_3 = 6.50\text{ ms}$, $T_3 = D_3 = 20.0\text{ ms}$ (lowest priority)

1. **Utilization vs. Liu-Layland bound:**
   $$U = \frac{1.50}{5.0} + \frac{2.50}{12.0} + \frac{6.50}{20.0} = 0.3000 + 0.2083 + 0.3250 = 0.8333.$$
   For $n = 3$, $U_{\text{LL}}(3) = 3(2^{1/3} - 1) = 0.7798$. Because $0.7798 < 0.8333 \le 1.0$, the Liu-Layland test is **inconclusive**!
2. **Exact RTA for $\tau_1$ and $\tau_2$:**
   - $R_1 = C_1 = 1.50\text{ ms} \le 5.0\text{ ms}$.
   - For $\tau_2$: $R_2^{(0)} = 2.50 \implies R_2^{(1)} = 2.50 + \lceil 2.50/5 \rceil (1.50) = 4.00 \implies R_2^{(2)} = 2.50 + \lceil 4.00/5 \rceil (1.50) = 4.00\text{ ms} \le 12.0\text{ ms}$.
3. **Exact RTA for $\tau_3$:**
   - $R_3^{(0)} = 6.50\text{ ms}$.
   - $R_3^{(1)} = 6.50 + \lceil 6.50 / 5 \rceil (1.50) + \lceil 6.50 / 12 \rceil (2.50) = 6.50 + 2(1.50) + 1(2.50) = 12.00\text{ ms}$.
   - $R_3^{(2)} = 6.50 + \lceil 12.00 / 5 \rceil (1.50) + \lceil 12.00 / 12 \rceil (2.50) = 6.50 + 3(1.50) + 1(2.50) = 13.50\text{ ms}$.
   - $R_3^{(3)} = 6.50 + \lceil 13.50 / 5 \rceil (1.50) + \lceil 13.50 / 12 \rceil (2.50) = 6.50 + 3(1.50) + 2(2.50) = 16.00\text{ ms}$.
   - $R_3^{(4)} = 6.50 + \lceil 16.00 / 5 \rceil (1.50) + \lceil 16.00 / 12 \rceil (2.50) = 6.50 + 4(1.50) + 2(2.50) = 17.50\text{ ms}$.
   - $R_3^{(5)} = 6.50 + \lceil 17.50 / 5 \rceil (1.50) + \lceil 17.50 / 12 \rceil (2.50) = 6.50 + 4(1.50) + 2(2.50) = 17.50\text{ ms}$ (converged!).
   Because $R_3 = 17.50\text{ ms} \le D_3 = 20.0\text{ ms}$, the full task set is **RM-schedulable** with $2.50\text{ ms}$ of slack despite exceeding $U_{\text{LL}}(3)$.

## 6. Model Breakdown & Microarchitectural Confounders

Classical RM and RTA break down when real firmware violates task independence or ideal preemption: **release jitter $J_j$** from asynchronous peripherals shifts interference to $\lceil (R_i + J_j) / T_j \rceil C_j$ (allowing back-to-back bursty arrivals), **RTOS tick-timer quantization** rounds wakeups to coarse tick intervals, **context-switch and CRPD overheads** inflate every preemption from $C_j$ to $C_j + 2 C_{\mathrm{ctx}} + \gamma_{i,j}$, and **self-suspension** (sleeping on blocking I/O mid-job) invalidates the Critical Instant Theorem by creating deferred-execution release spikes. All task sets are synthetic analytical examples; no RTOS kernel deployment or functional-safety certification claim (no ISO 26262, DO-178C, IEC 61508, or clinical claim) is implied.
