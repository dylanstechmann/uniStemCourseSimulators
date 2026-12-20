# Real-Time Scheduling II: EDF Schedulability, Sporadic Servers, and Priority Inheritance/Ceiling

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Earliest Deadline First (EDF) and Processor Demand Analysis

Unlike fixed-priority RMS, **Earliest Deadline First (EDF)** assigns dynamic priority at every instant to the ready job with the earliest absolute deadline. For $n$ independent periodic or sporadic tasks with implicit deadlines ($D_i = T_i$) and zero blocking, EDF is **necessary and sufficient** up to $100\%$ utilization:

$$U = \sum_{i=1}^n \frac{C_i}{T_i} \le 1.$$

When constrained deadlines $D_i < T_i$ exist, $U \le 1$ is no longer sufficient: EDF requires checking the **Processor Demand Function** $h(L) = \sum_{i=1}^n \max\!\left(0,\, \left\lfloor \frac{L - D_i}{T_i} \right\rfloor + 1\right) C_i \le L$ at every absolute deadline $L \le L^*$ in the synchronous busy period. While EDF extracts up to $\sim 30\%$ more utilization than RMS, under transient overload EDF suffers unpredictable "domino" deadline misses across arbitrary tasks, whereas RMS sheds only the lowest-priority tasks deterministically.

## 2. Priority Inversion, Priority Inheritance, and Priority Ceiling Protocols

Real tasks share mutexes (`SPI` bus locks, telemetry queues). With a naive non-priority-aware binary semaphore, a high-priority task $\tau_H$ waiting on a mutex held by a low-priority task $\tau_L$ can be indefinitely delayed by medium-priority tasks $\tau_M$ that preempt $\tau_L$—**unbounded priority inversion**.

Two real-time mutex protocols bound blocking time $B_i$:
1. **Priority Inheritance Protocol (PIP):** Whenever $\tau_H$ blocks on a mutex held by $\tau_L$, $\tau_L$ temporarily inherits $\tau_H$'s priority until releasing the mutex. PIP eliminates medium-priority interference, *but* still allows **chained blocking** (if $\tau_H$ needs $K$ mutexes held by lower-priority tasks) and does **not** prevent deadlock under crossed lock orders.
2. **Immediate Priority Ceiling Protocol (IPCP / Stack Resource Policy):** Each mutex $m$ is assigned a static **priority ceiling** $\text{ceil}(m)$ equal to the highest priority of any task that can ever lock $m$. Upon locking $m$, a task immediately raises its active priority to $\text{ceil}(m)$. Under IPCP, any task $\tau_i$ can be blocked **at most once** across its entire execution by a single critical section of a lower-priority task holding a mutex with $\text{ceil}(m) \ge P_i$:
   $$B_i^{\text{IPCP}} = \max_{\substack{j \in lp(i),\; m \in \text{res}(j) \\ \text{ceil}(m) \ge P_i}} C_{j,m},$$
   and deadlocks are mathematically impossible because a task cannot be preempted while holding a shared ceiling-elevated resource by any task sharing that resource. With blocking included, RMS RTA becomes $R_i = C_i + B_i + \sum_{j \in hp(i)} \lceil R_i / T_j \rceil C_j$.

## 3. RTOS Task Stack Sizing Under Nested Preemption

Each RTOS task requires a private stack sized for its worst-case call chain $S_{\text{call},i}$ plus one full hardware+software task context frame $S_{\text{ctx}}$ (e.g., `64` bytes integer or `200` bytes with FPU). If ISRs share a dedicated **Main Stack (`MSP`)** separate from task **Process Stacks (`PSP`)** (as on Cortex-M), ISR nesting adds only to `MSP`, NOT to every task's `PSP`. On flat single-stack architectures without `MSP`/`PSP` separation, every task stack must add the sum of worst-case stack depths across all $M$ distinct preempting ISR priority levels.

## 4. First-Principles Derivation

### A. Proof of EDF Optimality for Implicit Deadlines ($D_i = T_i$)

**Theorem (Liu–Layland EDF Optimality):** *A set of $n$ independent, preemptable, implicit-deadline ($D_i = T_i$) periodic tasks is schedulable by EDF if and only if $U = \sum_{i=1}^n C_i / T_i \le 1$.*

**Proof (Necessity):** Over one hyperperiod $H = \text{lcm}(T_1, \dots, T_n)$, total required execution time is $\sum_{i=1}^n (H / T_i) C_i = H \cdot U$. If $U > 1$, total demand exceeds available processor time $H$, making a deadline miss unavoidable under *any* scheduler.

**Proof (Sufficiency by Contradiction):** Suppose $U \le 1$, yet EDF misses a deadline; let $t_2 > 0$ be the earliest instant at which a deadline miss occurs. Scan backward from $t_2$ to find the latest instant $t_1 < t_2$ such that the processor is **not** executing a job with absolute deadline $\le t_2$ immediately before $t_1$ (either the CPU was idle just prior to $t_1$, or it was executing a job whose deadline strictly exceeded $t_2$; if no such instant exists, set $t_1 = 0$).

By construction of EDF:
1. Throughout the entire continuous interval $[t_1, t_2]$, the CPU is $100\%$ busy executing **only** jobs with release time $r \ge t_1$ and absolute deadline $d \le t_2$ (no job released before $t_1$ with deadline $\le t_2$ could have remaining work at $t_1$, otherwise EDF would have run it immediately before $t_1$).
2. For each task $\tau_i$, every job both released on or after $t_1$ and due on or before $t_2$ fits completely inside the window of length $L = t_2 - t_1$; since $D_i = T_i$, at most $\left\lfloor (t_2 - t_1) / T_i \right\rfloor$ complete jobs of $\tau_i$ satisfy both constraints.
3. Because a deadline is missed at $t_2$, total computational demand $W(t_1, t_2)$ of those jobs strictly exceeds the interval length $t_2 - t_1$:

$$t_2 - t_1 < W(t_1, t_2) \le \sum_{i=1}^{n} \left\lfloor \frac{t_2 - t_1}{T_i} \right\rfloor C_i \le \sum_{i=1}^{n} \frac{t_2 - t_1}{T_i} C_i = (t_2 - t_1) \sum_{i=1}^{n} \frac{C_i}{T_i} = (t_2 - t_1)\,U.$$

Dividing by $t_2 - t_1 > 0$ yields $1 < U$, contradicting $U \le 1$. Thus EDF achieves $100\%$ theoretical utilization for implicit-deadline task sets.

### B. Processor Demand Bound Function $\mathrm{dbf}(t)$ and Finite Test Horizon ($D_i < T_i$)

When tasks carry **constrained deadlines** ($D_i < T_i$), a task released at $t_1 = 0$ has its first deadline at $D_i < T_i$, so the number of complete jobs of $\tau_i$ released in $[0, t]$ with absolute deadline $\le t$ is $\max\!\left(0,\, \left\lfloor (t - D_i) / T_i \right\rfloor + 1\right)$. Summing over all $n$ tasks defines Baruah's **Processor Demand Bound Function**:

$$\mathrm{dbf}(t) = \sum_{i=1}^{n} \max\!\left(0,\; \left\lfloor \frac{t - D_i}{T_i} \right\rfloor + 1\right) C_i.$$

Repeating the busy-period backward scan from any missed deadline proves that an EDF task set with $D_i \le T_i$ is schedulable **if and only if** $\mathrm{dbf}(t) \le t$ for every $t > 0$. Because $\mathrm{dbf}(t)$ is a step function that jumps exclusively at absolute deadlines $t = k T_i + D_i$, we only need to check those discrete deadlines—and when $U < 1$, we can bound the maximum possible failure time $L^*$ tightly in three lines using $\lfloor x \rfloor \le x$:

$$\mathrm{dbf}(t) \le \sum_{i=1}^{n} \left(\frac{t - D_i}{T_i} + 1\right) C_i = \sum_{i=1}^{n} \frac{t + T_i - D_i}{T_i} C_i = t\,U + \sum_{i=1}^{n} (T_i - D_i) U_i.$$

If a deadline miss occurs at instant $t$, then $t < \mathrm{dbf}(t) \le t\,U + \sum_{i=1}^n (T_i - D_i) U_i$. Rearranging terms yields Baruah's closed-form **finite EDF test horizon**:

$$t < L^* = \frac{\sum_{i=1}^{n} (T_i - D_i) U_i}{1 - U}.$$

Whenever $U < 1$, testing $\mathrm{dbf}(t) \le t$ only at absolute deadlines $t \in \mathcal{D}$ with $t \le \min(H, L^*)$ is both necessary and sufficient—often avoiding exponential hyperperiods $H$ entirely!

### C. Priority Inheritance Chained Blocking vs. IPCP Single-Blocking and Deadlock-Freedom Proof

Consider $n$ fixed-priority tasks sharing $M$ non-preemptable mutexes. Under naive semaphores, a medium-priority task $\tau_M$ ($P_H > P_M > P_L$) preempts $\tau_L$ while $\tau_L$ holds a mutex awaited by $\tau_H$, injecting $\tau_M$'s entire execution (and repeated periodic releases) into $\tau_H$'s wait time—**unbounded priority inversion**.

Under **Priority Inheritance (PIP)**, $\tau_L$ inherits $P_H$ so $\tau_M$ cannot preempt it; however, if $\tau_H$ requires $K$ distinct mutexes $m_1, \dots, m_K$ held respectively by $K$ lower-priority tasks, $\tau_H$ can block sequentially once per mutex (and once per lower-priority task), bounding PIP blocking only by:

$$B_i^{\text{PIP}} = \min\!\left(\sum_{j \in lp(i)} \max_{m \in \text{shared}(i,j)} C_{j,m},\; \sum_{m \in \text{shared}(i)} \max_{j \in lp(i)} C_{j,m}\right),$$

and crossed lock acquisition ($\tau_1$: lock $A \to B$; $\tau_2$: lock $B \to A$) can still deadlock!

Under the **Immediate Priority Ceiling Protocol (IPCP)**, locking mutex $m$ raises the holder's active priority immediately to $\text{ceil}(m) = \max\{P_k : \tau_k \text{ uses } m\}$.
- **Single-Blocking Proof:** Suppose task $\tau_i$ arrives at time $t_0$. For a lower-priority task $\tau_j$ ($P_j < P_i$) to delay $\tau_i$, $\tau_j$ must *already* hold some mutex $m$ with $\text{ceil}(m) \ge P_i$ at $t_0$ (preventing $\tau_i$ from preempting $\tau_j$). The moment $\tau_j$ releases $m$, its active priority drops below $P_i$, so $\tau_i$ immediately preempts and runs. While $\tau_i$ is running, no lower-priority task can execute to acquire any mutex, and because $\tau_i$'s active priority is already at least every ceiling $\text{ceil}(m')$ of any mutex $m'$ that $\tau_i$ uses, no lower-priority task could hold $m'$ simultaneously! Thus $\tau_i$ can be blocked **at most once** before it starts executing, proving $B_i^{\text{IPCP}} = \max_{j \in lp(i),\, \text{ceil}(m) \ge P_i} C_{j,m}$.
- **Deadlock-Freedom Proof:** A deadlock requires a circular wait where task $\tau_a$ holds mutex $m_1$ and blocks awaiting $m_2$ held by $\tau_b$. Under IPCP, if $\tau_b$ acquired $m_2$ first, its active priority jumped to $\text{ceil}(m_2) \ge P_a$ (since $\tau_a$ also uses $m_2$), making it mathematically impossible for $\tau_a$ to preempt $\tau_b$ and acquire $m_1$ before $\tau_b$ releases $m_2$—eliminating circular wait unconditionally!

## 5. Quantitative Scaling & Regime Comparison

| RTOS Policy / Synchronization Protocol | Max Utilization / Bound | Worst-Case Blocking $B_i$ | Deadlock Prevention | Overload / Stack Trade-Off |
| --- | --- | --- | --- | --- |
| RMS + naive binary semaphore | Unbounded failure | Unbounded ($\tau_M$ preemption) | None | Catastrophic priority inversion (Mars Pathfinder bug) |
| RMS + Priority Inheritance (PIP) | Exact RTA with $B_i^{\text{PIP}}$ | Chained across $K$ shared locks | None (crossed locks deadlock) | Predictable overload shedding of lowest-priority tasks |
| RMS + Immediate Ceiling (IPCP) | Exact RTA with $B_i^{\text{IPCP}}$ | Single longest lock ($\text{ceil} \ge P_i$) | Provably deadlock-free | No lock wait queue needed; supports single-stack SRP |
| EDF ($D_i = T_i$, independent) | $U \le 1.00$ (exact optimal) | $0$ (or SRP single-blocking) | SRP deadlock-free | Domino deadline misses across arbitrary tasks if $U > 1$ |
| EDF ($D_i < T_i$, constrained) | $\mathrm{dbf}(t) \le t \;\forall t \le L^*$ | Must add SRP blocking $B(t)$ | SRP deadlock-free | Requires deadline-sweep verification up to horizon $L^*$ |

## 6. Worked Example: Synthetic IPCP Blocking Bound and RMS RTA Check

Consider three tasks ($\tau_1$ highest, $\tau_3$ lowest) sharing two mutexes $M_A$ and $M_B$:
- $\tau_1$ ($T_1 = 4.0\text{ ms}, C_1 = 0.80\text{ ms}$) locks $M_A$ for $0.15\text{ ms}$.
- $\tau_2$ ($T_2 = 8.0\text{ ms}, C_2 = 1.80\text{ ms}$) locks $M_B$ for $0.50\text{ ms}$ (does not use $M_A$).
- $\tau_3$ ($T_3 = 20.0\text{ ms}, C_3 = 4.00\text{ ms}$) locks $M_A$ for $0.45\text{ ms}$ and separately locks $M_B$ for $0.60\text{ ms}$.

1. **Priority Ceilings:** $\text{ceil}(M_A) = P_1$ (shared by $\tau_1, \tau_3$); $\text{ceil}(M_B) = P_2$ (shared by $\tau_2, \tau_3$).
2. **Blocking Bounds under IPCP:** $\tau_1$ can be blocked at most once by a lower-priority critical section whose ceiling $\ge P_1$, namely $\tau_3$ holding $M_A$, so $B_1 = 0.45\text{ ms}$. Notice $\tau_2$ can be blocked by $\tau_3$ holding *either* $M_A$ ($\text{ceil}(M_A) = P_1 \ge P_2$) or $M_B$ ($\text{ceil}(M_B) = P_2 \ge P_2$), so $B_2 = \max(0.45, 0.60) = 0.60\text{ ms}$ (single-blocking property!).
3. **Worst-Case Response Time of $\tau_2$:** $R_2^{(0)} = C_2 + B_2 = 1.80 + 0.60 = 2.40\text{ ms} \to 2.40 + \lceil 2.40 / 4.0 \rceil(0.80) = 3.20 \to 2.40 + \lceil 3.20 / 4.0 \rceil(0.80) = 3.20\text{ ms} \le 8.0\text{ ms}$.

## 7. Model Breakdown & Hardware/Timing Confounders

1. **Self-Suspension While Holding an IPCP Mutex:** If a task holding an IPCP-elevated lock calls a blocking I/O wait (`vTaskDelay` or `xQueueReceive`), it yields the CPU while still retaining the lock—destroying both the single-blocking theorem and deadlock freedom! IPCP requires critical sections to remain strictly non-blocking.
2. **FreeRTOS Priority Inheritance Disinheritance Lag on Nested Locks:** Simplified RTOS kernels (such as classic FreeRTOS mutexes) sometimes delay lowering a task's inherited priority until *all* mutexes held by that task are released rather than stepping down incrementally per lock, extending blocking on intermediate-priority tasks beyond textbook PIP bounds.
3. **EDF Kernel Queue Overhead and Timer-Tick Resolution:** Unlike fixed-priority bitmaps (`CLZ` in $O(1)$ hardware cycles), dynamic EDF must maintain a priority queue sorted by absolute deadline ($O(\log n)$) and quantizes job releases/deadlines to the RTOS tick unless tickless high-resolution compare timers are used.
4. **Silent `PSP` Stack Overflow Corrupting Adjacent TCBs:** Overlooking FPU context frames (`+136 B`), recursive `printf` calls, or ISR-to-task stack separation on flat-stack MCUs causes a task's stack to silently overwrite an adjacent Task Control Block (`TCB`), manifesting as random scheduling crashes hours into execution unless MPU stack-guard regions are enabled.

IPCP, PIP, and EDF proofs above assume single-core non-self-suspending tasks; multi-core spinlock protocols and safety-certified RTOS kernel qualification (ISO 26262 / DO-178C / FDA) are explicitly outside course scope.
