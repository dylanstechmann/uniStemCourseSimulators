# Real-Time Fixed-Priority Scheduling: Rate-Monotonic Analysis (Liu–Layland Bound & Exact Response-Time Recurrence)

## Learning aims

In desktop operating systems, schedulers optimize average throughput and interactive fairness. In real-time embedded firmware and autonomous laboratory control systems, **correctness depends not only on computing the right numerical value, but on delivering it before a hard deadline**. A liquid-handling gantry controller that computes an exact trajectory $1\ \mathrm{ms}$ too late can crash a pipette tip into a microplate regardless of its high average throughput.

In this module you will formalize periodic real-time task sets $\tau_i = (C_i, T_i, D_i)$, prove why **Rate-Monotonic Scheduling (RMS)** is optimal among fixed-priority policies for implicit deadlines ($D_i = T_i$), apply both the **Liu–Layland utilization bound** and the sharper **Bini–Buttazzo–Buttazzo hyperbolic bound**, execute the **Joseph–Pandya exact Worst-Case Response Time (WCRT)** fixed-point recurrence at the critical instant, and distinguish sufficient utilization screening from exact schedulability analysis.

## Periodic task model and Rate-Monotonic priority assignment

Consider $n$ independent, preemptive periodic tasks sharing a single CPU core, where each task $\tau_i$ is specified by its Worst-Case Execution Time $C_i$, release period $T_i$, and relative deadline $D_i$. Its processor utilization is $u_i = C_i / T_i$, and total system utilization is:

$$
U = \sum_{i=1}^{n} \frac{C_i}{T_i}.
$$

Under **Rate-Monotonic Scheduling (RMS)**, priorities are fixed statically in strictly decreasing order of task rate (shortest period $T_i$ receives highest priority). Liu and Layland (1973) established two foundational results under implicit deadlines ($D_i = T_i$), zero context-switch overhead, and task independence:

1. **Critical Instant Theorem:** The worst-case response time of any task $\tau_i$ occurs when it is released simultaneously with **all** higher-priority tasks $\tau_j \in \mathrm{hp}(i)$ (the *critical instant*).
2. **RMS Optimality:** If *any* static fixed-priority assignment can schedule a given implicit-deadline task set, then RMS can schedule it. (When constrained deadlines $D_i < T_i$ occur, **Deadline-Monotonic Scheduling (DMS)**—assigning highest priority to shortest $D_i$—replaces RMS as the optimal fixed-priority policy.)

## Derivation: Liu–Layland bound, hyperbolic bound, and exact WCRT recurrence

### 1. Liu–Layland sufficient utilization bound

Maximizing processor utilization over worst-case non-harmonic period ratios yields the famous **Liu–Layland sufficient condition** for $n$ tasks:

$$
U = \sum_{i=1}^{n} \frac{C_i}{T_i} \le U_{\mathrm{LL}}(n) = n\bigl(2^{1/n} - 1\bigr).
$$

As $n \to \infty$, applying L'Hôpital's rule gives $\lim_{n \to \infty} n(2^{1/n} - 1) = \ln 2 \approx 0.69315$ ($69.31\%$). Crucially, $U \le U_{\mathrm{LL}}(n)$ is **sufficient but NOT necessary**: task sets with $U_{\mathrm{LL}}(n) < U \le 100\%$ are very often schedulable—in particular, **harmonic period sets** (where every period divides all larger periods, such as $4, 8, 16\ \mathrm{ms}$) remain schedulable under RMS all the way up to $U = 100\%$!

### 2. Hyperbolic bound (Bini, Buttazzo & Buttazzo)

A tighter closed-form sufficient test that strictly dominates Liu–Layland without requiring iteration is the **hyperbolic bound**:

$$
\prod_{i=1}^{n} \bigl(1 + u_i\bigr) \le 2.
$$

Whenever a task set has uneven utilizations, the hyperbolic bound certifies schedulability for many sets that exceed $U_{\mathrm{LL}}(n)$ while preserving $O(n)$ complexity.

### 3. Exact Response-Time Analysis (RTA) fixed-point recurrence

To decide schedulability **exactly** (necessary and sufficient for fixed priorities at the critical instant), Joseph and Pandya formulated the worst-case response time $R_i$ of task $\tau_i$ as its own execution $C_i$ plus all interference from higher-priority tasks $\tau_j \in \mathrm{hp}(i)$ released during $[0, R_i)$:

$$
R_i = C_i + \sum_{j \in \mathrm{hp}(i)} \left\lceil \frac{R_i}{T_j} \right\rceil C_j.
$$

Because $\lceil R_i / T_j \rceil$ is non-decreasing and piecewise constant, we solve for the least fixed point iteratively starting at $R_i^{(0)} = C_i$:

$$
R_i^{(k+1)} = C_i + \sum_{j \in \mathrm{hp}(i)} \left\lceil \frac{R_i^{(k)}}{T_j} \right\rceil C_j.
$$

The iteration terminates in finite steps under two mutually exclusive outcomes:
- **Converged with $R_i^{(k+1)} = R_i^{(k)} \le D_i$:** Task $\tau_i$ is **guaranteed schedulable** with exact worst-case response time $R_i$.
- **$R_i^{(k+1)} > D_i$:** Task $\tau_i$ **misses its deadline** at the critical instant (unschedulable under this fixed-priority ordering).

## Fully worked example

Verify five Rate-Monotonic scheduling calculations matching Module 7 practice items:

1. **Total periodic utilization:**
   For $\tau_1 = (1.0, 4.0)\ \mathrm{ms}$, $\tau_2 = (1.5, 6.0)\ \mathrm{ms}$, $\tau_3 = (3.0, 12.0)\ \mathrm{ms}$:
   $$
   U = \left(\frac{1.0}{4.0} + \frac{1.5}{6.0} + \frac{3.0}{12.0}\right) \times 100\% = (0.25 + 0.25 + 0.25) \times 100\% = 75.0\%.
   $$
   (For $\tau_1 = (1.0, 5.0)$, $\tau_2 = (2.0, 10.0)$, $\tau_3 = (4.0, 20.0)\ \mathrm{ms}$, $U = (0.20 + 0.20 + 0.20) \times 100\% = 60.0\%$.)

2. **Liu–Layland utilization ceiling for $n = 3$ and $n = 4$:**
   $$
   U_{\mathrm{LL}}(3) = 3\bigl(2^{1/3} - 1\bigr) \times 100\% = 77.976\%, \qquad U_{\mathrm{LL}}(4) = 4\bigl(2^{1/4} - 1\bigr) \times 100\% = 75.683\%.
   $$

3. **Exact RTA proving schedulability above the Liu–Layland bound:**
   Consider $\tau_1 = (1.0, 4.0)$, $\tau_2 = (2.0, 6.0)$, $\tau_3 = (2.5, 10.0)\ \mathrm{ms}$. Total utilization is $U = 25.0\% + 33.33\% + 25.0\% = 83.33\% > 77.98\%$, so Liu–Layland is inconclusive. Iterating RTA for $\tau_3$:
   $$
   R_3^{(0)} = 2.5, \qquad R_3^{(1)} = 2.5 + \lceil 2.5/4 \rceil(1.0) + \lceil 2.5/6 \rceil(2.0) = 5.5\ \mathrm{ms},
   $$
   $$
   R_3^{(2)} = 2.5 + 2(1.0) + 1(2.0) = 6.5\ \mathrm{ms}, \qquad R_3^{(3)} = 2.5 + 2(1.0) + 2(2.0) = 8.5\ \mathrm{ms},
   $$
   $$
   R_3^{(4)} = 2.5 + 3(1.0) + 2(2.0) = 9.5\ \mathrm{ms}, \qquad R_3^{(5)} = 2.5 + 3(1.0) + 2(2.0) = 9.5\ \mathrm{ms}.
   $$
   Since $R_3 = 9.50\ \mathrm{ms} \le D_3 = 10.0\ \mathrm{ms}$, the task set is **provably schedulable**!

4. **Hyperbolic bound certification:**
   For $u_1 = 0.25, u_2 = 0.25, u_3 = 0.28$ ($U = 78.0\% > U_{\mathrm{LL}}(3)$):
   $$
   (1 + 0.25)(1 + 0.25)(1 + 0.28) = 1.25 \times 1.25 \times 1.28 = 2.000 \le 2.
   $$

5. **Exact RTA detecting an RMS deadline miss below $100\%$ utilization:**
   For $\tau_1 = (1.5, 5.0)$, $\tau_2 = (2.5, 8.0)$, $\tau_3 = (3.0, 10.0)\ \mathrm{ms}$ ($U = 91.25\%$):
   $$
   R_3^{(0)} = 3.0 \to R_3^{(1)} = 7.0 \to R_3^{(2)} = 8.5 \to R_3^{(3)} = 11.0 \to R_3^{(4)} = 12.5 \to R_3^{(5)} = 12.5\ \mathrm{ms}.
   $$
   Because $R_3 = 12.5\ \mathrm{ms} > D_3 = 10.0\ \mathrm{ms}$, $\tau_3$ misses its deadline under RMS even though total CPU load is under $100\%$. Meanwhile, in our Module 7 response-time sweep across high-priority load steps $U_h = 20\%, 40\%, 60\%$, empirical replicate means rise nonlinearly through $(20, 4.5)$, $(40, 6.0)$, and $(60, 9.0)\ \mathrm{ms}$.

## Regimes, failure modes, and model limitations

- **Shared-resource blocking breaks independence:** Classic RMS/RTA assumes zero mutex contention; Module 9 incorporates blocking time $B_i$ and Priority Ceiling Protocols to restore soundness.
- **Self-suspension violates the Critical Instant Theorem:** If a real-time task blocks mid-execution on synchronous I/O or a remote RPC, it can defer its own interference and cause worse interference on lower-priority tasks than simultaneous release predicts.
- **Multiprocessor scheduling anomalies:** Global fixed-priority scheduling on $m$ cores suffers from Dhall's effect (a task set with tiny utilization can still miss deadlines globally), so practical real-time Linux/RTOS systems normally **partition** hard real-time tasks statically onto dedicated CPU cores (`isolcpus` + `SCHED_FIFO`) and run single-core RTA per core.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
