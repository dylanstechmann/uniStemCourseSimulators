# Real-Time Scheduling II: EDF, Priority Inversion, PIP, and Priority Ceiling Protocols

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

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

## 4. Worked Example: Synthetic Mutex-Contended System `SyncRTOS-9`

Consider three periodic RM tasks sharing two mutexes $M_1$ and $M_2$ under Immediate Ceiling PCP:
- $\tau_1$ ($T_1 = 5.0\text{ ms}$, $C_1 = 1.0\text{ ms}$, highest priority $P_1 = 3$): uses $M_1$ for $0.40\text{ ms}$.
- $\tau_2$ ($T_2 = 10.0\text{ ms}$, $C_2 = 2.0\text{ ms}$, middle priority $P_2 = 2$): uses $M_2$ for $0.50\text{ ms}$ (does *not* use $M_1$).
- $\tau_3$ ($T_3 = 20.0\text{ ms}$, $C_3 = 6.0\text{ ms}$, lowest priority $P_3 = 1$): uses $M_1$ for $1.20\text{ ms}$ and $M_2$ for $0.80\text{ ms}$ separately.

1. **Resource ceilings:** $\text{ceil}(M_1) = \max(P_1, P_3) = 3$ (priority of $\tau_1$), and $\text{ceil}(M_2) = \max(P_2, P_3) = 2$ (priority of $\tau_2$).
2. **Blocking bounds $B_i$:**
   - For $\tau_1$ ($P_1 = 3$): only $M_1$ has $\text{ceil}(M_1) \ge 3$, held by $\tau_3 \in \text{lp}(1)$ for $1.20\text{ ms}$, so $B_1 = 1.20\text{ ms} \implies R_1 = 1.0 + 1.20 = 2.20\text{ ms} \le 5.0\text{ ms}$.
   - For $\tau_2$ ($P_2 = 2$): both $M_1$ ($\text{ceil} = 3 \ge 2$) and $M_2$ ($\text{ceil} = 2 \ge 2$) have ceilings $\ge P_2$! Under PCP, $\tau_2$ blocks at most once: $B_2 = \max(1.20, 0.80) = 1.20\text{ ms}$ (even though $\tau_2$ does not use $M_1$, it suffers push-through blocking while $\tau_3$ executes inside $M_1$ at ceiling $3$).
     Wait—check $R_2$: $R_2^{(0)} = 2.0 + 1.20 = 3.20 \implies 3.20 + \lceil 3.20/5 \rceil (1.0) = 4.20 \implies 3.20 + \lceil 4.20/5 \rceil (1.0) = 4.20\text{ ms} \le 10.0\text{ ms}$.
   - For $\tau_3$ ($P_3 = 1$): no lower-priority tasks exist, so $B_3 = 0.0\text{ ms}$.
     $R_3^{(0)} = 6.0 \implies 6.0 + 2(1.0) + 1(2.0) = 10.0 \implies 6.0 + 2(1.0) + 1(2.0) = 10.0\text{ ms} \le 20.0\text{ ms}$.
3. **EDF processor-demand example:** If two constrained-deadline tasks have $(C_a=2.0, D_a=4.0, T_a=6.0)$ and $(C_b=3.0, D_b=7.0, T_b=10.0)$, at test point $t = 7.0\text{ ms}$:
   $$h(7.0) = \left\lfloor \frac{7 + 6 - 4}{6} \right\rfloor (2.0) + \left\lfloor \frac{7 + 10 - 7}{10} \right\rfloor (3.0) = 1(2.0) + 1(3.0) = 5.0\text{ ms} \le 7.0\text{ ms}.$$

## 5. Model Assumptions and Non-Operational Boundaries

Single-core PCP guarantees assume non-suspending critical sections (a task must not sleep/block on I/O while holding a mutex) and negligible priority-elevation overhead. Real multi-core RTOS synchronization requires partitioned or multiprocessor SRP variants. No certified RTOS configuration is implied.
