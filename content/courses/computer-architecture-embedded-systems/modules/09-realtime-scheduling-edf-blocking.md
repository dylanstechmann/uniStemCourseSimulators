# Real-Time Scheduling II: EDF, Priority Inversion, PIP, and Priority Ceiling Protocols

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. Earliest Deadline First (EDF) and Processor Demand Analysis

Unlike fixed-priority Rate Monotonic scheduling, **Earliest Deadline First (EDF)** assigns dynamic priorities at runtime: among all ready jobs, the job with the smallest *absolute deadline* $d_i = r_i + D_i$ executes next. Liu and Layland proved that on a single preemptive processor, EDF is **optimal** across all dynamic and static policies—if *any* schedule can meet all deadlines, EDF can.

For independent implicit-deadline tasks ($D_i = T_i$), EDF is schedulable if and only if total utilization satisfies:

$$U = \sum_{i=1}^{n} \frac{C_i}{T_i} \le 1.00,$$

recovering the full CPU margin above $69.3\%$ without requiring harmonic periods.

When relative deadlines are constrained ($D_i < T_i$), $U \le 1.0$ is no longer sufficient. Exact EDF schedulability requires the **processor demand bound function** $h(t)$ over every synchronous busy interval $t > 0$:

$$h(t) = \sum_{i=1}^{n} \left\lfloor \frac{t + T_i - D_i}{T_i} \right\rfloor C_i \le t \qquad \forall\, t \in \{d_{i,k} \le L^*\},$$

where candidate deadlines $d_{i,k} = k T_i + D_i$ ($k \ge 0$) need only be checked up to the synchronous busy period (or $\min(H, \max_i D_i / (1 - U))$ when $U < 1$).

**Overload behavior trade-off:** Under transient overload ($U > 1.0$), fixed-priority RM degrades predictably—high-priority tasks continue meeting deadlines while lowest-priority tasks shed load. Under EDF overload, shifting absolute deadlines causes a **domino effect** in which almost every task misses deadlines in succession.

## 2. Shared Resources and Unbounded Priority Inversion

Real embedded tasks share SPI buses, DMA rings, and sensor state tables guarded by non-preemptible mutexes. If a high-priority task $\tau_H$ blocks waiting on a mutex $S$ held by a low-priority task $\tau_L$, a medium-priority CPU-bound task $\tau_M$ ($P_H > P_M > P_L$) can repeatedly preempt $\tau_L$, preventing $\tau_L$ from releasing $S$. This **unbounded priority inversion** delays $\tau_H$ by the entire cumulative execution of $\tau_M$ rather than just $\tau_L$'s short critical section!

## 3. Priority Inheritance (PIP) vs. Priority Ceiling Protocol (PCP)

Two classic RTOS locking protocols restore bounded blocking:
1. **Priority Inheritance Protocol (PIP):** When $\tau_H$ blocks on mutex $S$ held by $\tau_L$, $\tau_L$ temporarily inherits $\tau_H$'s priority ($P_L \leftarrow P_H$) until releasing $S$, preventing preemption by $\tau_M$. However, PIP suffers two flaws: (a) **chained blocking**—if $\tau_H$ needs $m$ distinct locks held by different lower-priority tasks, it can block up to $m$ times—and (b) **mutual deadlock** remains possible if two tasks acquire locks in opposite orders.
2. **Priority Ceiling Protocol (PCP) / Stack Resource Policy (SRP):** Each mutex $S_k$ is assigned a static **priority ceiling** $\text{ceil}(S_k) = \max\{P_j \mid \tau_j \text{ uses } S_k\}$. Under Immediate Ceiling PCP (ICPP, also called Highest Locker Priority), whenever a task acquires $S_k$, its active priority immediately elevates to $\text{ceil}(S_k)$. Consequently:
   - Any higher-priority task $\tau_i$ can experience **at most one blocking critical section** from *all* lower-priority tasks combined (**single-blocking property**)!
   - **Deadlock is impossible** under single-core execution because a task cannot be preempted while holding a resource by any task that could contend for that ceiling.

The worst-case blocking time $B_i$ experienced by task $\tau_i$ under PCP is simply the longest critical section $\delta_{j,k}$ executed by any lower-priority task $\tau_j \in \text{lp}(i)$ on a resource $S_k$ with ceiling $\text{ceil}(S_k) \ge P_i$:

$$B_i = \max\left\{\delta_{j,k} \;\middle|\; \tau_j \in \text{lp}(i),\; \text{ceil}(S_k) \ge P_i\right\}.$$

Incorporating $B_i$ into Exact Response-Time Analysis (Module 8) gives the augmented RM+PCP recurrence:

$$R_i = C_i + B_i + \sum_{j \in \text{hp}(i)} \left\lceil \frac{R_i}{T_j} \right\rceil C_j, \qquad R_i^{(0)} = C_i + B_i.$$

## 4. First-Principles Derivation

### A. EDF Processor Demand Bound Function $\mathrm{dbf}(t)$ and Finite Check Horizon

Consider $n$ periodic/sporadic tasks with constrained deadlines $D_i \le T_i$ scheduled under preemptive EDF. Suppose a deadline miss occurs at some time $t_2$, and let $t_1 < t_2$ be the start of the continuous busy interval containing $t_2$ during which only jobs with absolute deadlines $\le t_2$ execute. Setting $t = t_2 - t_1$, the maximum number of jobs of $\tau_i$ that can both be released at or after $t_1$ and have their absolute deadline at or before $t_2$ is attained by releasing $\tau_i$ at $t_1$: jobs $k = 0, 1, \dots, m - 1$ have deadlines $k T_i + D_i \le t$, giving $m = \max\!\left(0,\; \lfloor (t - D_i) / T_i \rfloor + 1\right) = \max\!\left(0,\; \lfloor (t + T_i - D_i) / T_i \rfloor\right)$. Summing execution demand across all $n$ tasks defines Baruah's **processor demand bound function**:

$$\mathrm{dbf}(t) = \sum_{i=1}^{n} \max\!\left(0,\; \left\lfloor \frac{t + T_i - D_i}{T_i} \right\rfloor\right) C_i.$$

A task set is EDF-schedulable if and only if $\mathrm{dbf}(t) \le t$ for every $t > 0$. Because $\mathrm{dbf}(t)$ is a step function jumping only at absolute deadlines $d_{i,k} = k T_i + D_i$, we only need to test candidate deadlines up to an upper horizon $L^*$. Using the linear over-approximation $\lfloor (t + T_i - D_i)/T_i \rfloor \le (t + T_i - D_i)/T_i$, any violation $\mathrm{dbf}(t) > t$ when $U < 1$ implies:

$$t < \mathrm{dbf}(t) \le \sum_{i=1}^{n} \frac{t + T_i - D_i}{T_i} C_i = U t + \sum_{i=1}^{n} (T_i - D_i) U_i \implies t < \frac{1}{1 - U} \sum_{i=1}^{n} (T_i - D_i) U_i \le \frac{U}{1 - U} \max_{i} (T_i - D_i).$$

Thus testing candidate deadlines $d_{i,k} \le L^* = \min\!\left(H,\; \frac{1}{1 - U} \sum_{i=1}^{n} (T_i - D_i) U_i\right)$ (where $H = \mathrm{lcm}(T_1, \dots, T_n)$) is exact and finite whenever $U < 1$.

### B. PIP Chained-Blocking Bound vs. PCP Single-Blocking and Deadlock-Freedom Proof

Suppose task $\tau_i$ accesses $m_i$ distinct mutexes shared with $n_{\mathrm{lp}}$ lower-priority tasks. Under **Priority Inheritance Protocol (PIP)**, $\tau_i$ can be blocked once per lower-priority task and once per shared mutex—yielding worst-case chained blocking up to $\min(n_{\mathrm{lp}}, m_i)$ critical sections:

$$B_i^{\mathrm{PIP}} \le \min\!\left(\sum_{\tau_j \in \mathrm{lp}(i)} \max_{S_k \text{ blocks } i} \delta_{j,k},\; \sum_{S_k \text{ blocks } i} \max_{\tau_j \in \mathrm{lp}(i)} \delta_{j,k}\right).$$

Under **Immediate Ceiling PCP (ICPP)**, every resource $S_k$ carries ceiling $\mathrm{ceil}(S_k) = \max\{P_r \mid \tau_r \text{ uses } S_k\}$, and acquiring $S_k$ immediately elevates the holder's active priority to $\mathrm{ceil}(S_k)$. **Proof of single-blocking:** Suppose $\tau_i$ is released at $t_0$. At most *one* lower-priority task $\tau_L \in \mathrm{lp}(i)$ can already hold a resource with $\mathrm{ceil}(S_k) \ge P_i$ at $t_0$—because if $\tau_L$ held $S_k$, its elevated priority $\mathrm{ceil}(S_k) \ge P_i > P_{L'}$ prevented any other lower-priority task $\tau_{L'}$ from preempting it to lock another resource! Once $\tau_L$ releases $S_k$, its priority drops back below $P_i$, so $\tau_i$ preempts immediately and never blocks again on any lower-priority task:

$$B_i^{\mathrm{PCP}} = \max\left\{\delta_{j,k} \;\middle|\; \tau_j \in \mathrm{lp}(i),\; \mathrm{ceil}(S_k) \ge P_i\right\}.$$

**Proof of deadlock freedom:** A cycle of tasks waiting on locks requires at least two tasks to hold locks concurrently while requesting each other's lock. Under ICPP, if $\tau_A$ holds $S_1$ and is preempted by $\tau_B$, then $P_B > \mathrm{ceil}(S_1)$, which by definition of ceiling implies $\tau_B$ never requests $S_1$! Hence no circular wait can ever form.

### C. Baker's Stack Resource Policy (SRP) for EDF and Shared Stacks

Baker's **Stack Resource Policy (SRP)** generalizes ICPP to dynamic-priority EDF by assigning each task a static **preemption level** inversely ordered by relative deadline ($\pi_i > \pi_j \iff D_i < D_j$) and each resource a static ceiling $\mathrm{ceil}(S_k) = \max\{\pi_r \mid \tau_r \text{ uses } S_k\}$. A newly released job $\tau_i$ can preempt the running job **only if** its preemption level strictly exceeds the current system ceiling $\Pi = \max\{\mathrm{ceil}(S_k) \mid S_k \text{ currently locked}\}$. Because a job never starts until all resources it may need are free, (1) single-blocking extends directly to EDF ($\mathrm{dbf}(t) + B(t) \le t$, where $B(t) = \max\{\delta_{j,k} \mid D_j > t \wedge \mathrm{ceil}(S_k) \ge \pi_{\min}(t)\}$), and (2) jobs never block mid-execution, allowing all tasks to safely share a **single runtime execution stack**!

### D. Quantitative Scaling & Regime Comparison

| Scheduling / Locking Policy | Exact Schedulability / Blocking Bound | Deadlock / Overload Behavior | Stack & Runtime Overhead |
| --- | --- | --- | --- |
| Implicit EDF ($D_i = T_i$) | $U = \sum C_i / T_i \le 1.00$ | Domino misses under $U > 1$ overload | Dynamic deadline queue |
| Constrained EDF ($D_i < T_i$) | $\mathrm{dbf}(t) \le t\;\forall d_{i,k} \le L^*$ | Tighter than $U \le 1$ when $D_i \ll T_i$ | Exact demand test up to $L^*$ |
| RM + PIP | Chained blocking up to $\min(n_{\mathrm{lp}}, m_i)$ sections | Mutual lock-order deadlock possible | Dynamic inheritance chains |
| RM + ICPP / EDF + SRP | Single blocking $B_i = \max\{\delta_{j,k}\}$ | Provably deadlock-free (non-suspending) | SRP allows single shared stack |

## 5. Worked Example: Synthetic Mutex-Contended System `SyncRTOS-9`

Consider three periodic RM tasks sharing two mutexes $M_1$ and $M_2$ under Immediate Ceiling PCP:
- $\tau_1$ ($T_1 = 5.0\text{ ms}$, $C_1 = 1.0\text{ ms}$, highest priority $P_1 = 3$): uses $M_1$ for $0.40\text{ ms}$.
- $\tau_2$ ($T_2 = 10.0\text{ ms}$, $C_2 = 2.0\text{ ms}$, middle priority $P_2 = 2$): uses $M_2$ for $0.50\text{ ms}$ (does *not* use $M_1$).
- $\tau_3$ ($T_3 = 20.0\text{ ms}$, $C_3 = 6.0\text{ ms}$, lowest priority $P_3 = 1$): uses $M_1$ for $1.20\text{ ms}$ and $M_2$ for $0.80\text{ ms}$ separately.

1. **Resource ceilings:** $\text{ceil}(M_1) = \max(P_1, P_3) = 3$ (priority of $\tau_1$), and $\text{ceil}(M_2) = \max(P_2, P_3) = 2$ (priority of $\tau_2$).
2. **Blocking bounds $B_i$:**
   - For $\tau_1$ ($P_1 = 3$): only $M_1$ has $\text{ceil}(M_1) \ge 3$, held by $\tau_3 \in \text{lp}(1)$ for $1.20\text{ ms}$, so $B_1 = 1.20\text{ ms} \implies R_1 = 1.0 + 1.20 = 2.20\text{ ms} \le 5.0\text{ ms}$.
   - For $\tau_2$ ($P_2 = 2$): both $M_1$ ($\text{ceil} = 3 \ge 2$) and $M_2$ ($\text{ceil} = 2 \ge 2$) have ceilings $\ge P_2$! Under PCP, $\tau_2$ blocks at most once: $B_2 = \max(1.20, 0.80) = 1.20\text{ ms}$ (even though $\tau_2$ does not use $M_1$, it suffers push-through blocking while $\tau_3$ executes inside $M_1$ at ceiling $3$).
     Check $R_2$: $R_2^{(0)} = 2.0 + 1.20 = 3.20 \implies 3.20 + \lceil 3.20/5 \rceil (1.0) = 4.20 \implies 3.20 + \lceil 4.20/5 \rceil (1.0) = 4.20\text{ ms} \le 10.0\text{ ms}$.
   - For $\tau_3$ ($P_3 = 1$): no lower-priority tasks exist, so $B_3 = 0.0\text{ ms}$.
     $R_3^{(0)} = 6.0 \implies 6.0 + 2(1.0) + 1(2.0) = 10.0 \implies 6.0 + 2(1.0) + 1(2.0) = 10.0\text{ ms} \le 20.0\text{ ms}$.
3. **EDF processor-demand example:** If two constrained-deadline tasks have $(C_a=2.0, D_a=4.0, T_a=6.0)$ and $(C_b=3.0, D_b=7.0, T_b=10.0)$, at test point $t = 7.0\text{ ms}$:
   $$h(7.0) = \left\lfloor \frac{7 + 6 - 4}{6} \right\rfloor (2.0) + \left\lfloor \frac{7 + 10 - 7}{10} \right\rfloor (3.0) = 1(2.0) + 1(3.0) = 5.0\text{ ms} \le 7.0\text{ ms}.$$

## 6. Model Breakdown & Microarchitectural Confounders

Single-core ICPP and SRP guarantees break immediately if firmware violates the **non-suspending critical section** rule: calling `sleep()`, waiting on a blocking SPI/I2C semaphore, or triggering a page fault while holding a ceiling mutex allows lower-priority tasks to resume and re-introduces chained blocking and deadlock. On **multi-core** SoCs, elevating a task's priority on Core 0 cannot prevent a task on Core 1 from spinning on or contending for the same global lock, requiring Multiprocessor PCP (MPCP) or MSRP spin-blocking bounds. Additionally, EDF runtime overhead scales with priority-queue updates and can suffer catastrophic overload dominoes unless guarded by Constant Bandwidth Servers (CBS). No certified RTOS configuration or functional-safety claim (no ISO 26262, DO-178C, IEC 61508, or clinical claim) is implied.
