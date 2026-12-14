# Real-Time Scheduling I: Rate Monotonic Liu-Layland and Exact Response-Time Analysis

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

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

## 4. Worked Example: Synthetic Task Set `RTOS-Set-8`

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

## 5. Model Assumptions and Non-Operational Boundaries

Classical RM and RTA assume zero OS context-switch overhead, zero release jitter, fully preemptible jobs, and no shared blocking resources (added in Module 9). All task sets are synthetic analytical examples; no RTOS kernel deployment or safety certification claim is implied.
