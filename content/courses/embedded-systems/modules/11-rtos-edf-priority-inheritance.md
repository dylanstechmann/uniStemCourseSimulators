# Real-Time Scheduling II: EDF Schedulability, Sporadic Servers, and Priority Inheritance/Ceiling

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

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

## 4. Worked Example: Synthetic IPCP Blocking Bound and RMS RTA Check

Consider three tasks ($\tau_1$ highest, $\tau_3$ lowest) sharing two mutexes $M_A$ and $M_B$:
- $\tau_1$ ($T_1 = 4.0\text{ ms}, C_1 = 0.80\text{ ms}$) locks $M_A$ for $0.15\text{ ms}$.
- $\tau_2$ ($T_2 = 8.0\text{ ms}, C_2 = 1.80\text{ ms}$) locks $M_B$ for $0.50\text{ ms}$ (does not use $M_A$).
- $\tau_3$ ($T_3 = 20.0\text{ ms}, C_3 = 4.00\text{ ms}$) locks $M_A$ for $0.45\text{ ms}$ and separately locks $M_B$ for $0.60\text{ ms}$.

1. **Priority Ceilings:** $\text{ceil}(M_A) = P_1$ (shared by $\tau_1, \tau_3$); $\text{ceil}(M_B) = P_2$ (shared by $\tau_2, \tau_3$).
2. **Blocking Bounds under IPCP:** $\tau_1$ can be blocked at most once by a lower-priority critical section whose ceiling $\ge P_1$, namely $\tau_3$ holding $M_A$, so $B_1 = 0.45\text{ ms}$. Notice $\tau_2$ can be blocked by $\tau_3$ holding *either* $M_A$ ($\text{ceil}(M_A) = P_1 \ge P_2$) or $M_B$ ($\text{ceil}(M_B) = P_2 \ge P_2$), so $B_2 = \max(0.45, 0.60) = 0.60\text{ ms}$ (single-blocking property!).
3. **Worst-Case Response Time of $\tau_2$:** $R_2^{(0)} = C_2 + B_2 = 1.80 + 0.60 = 2.40\text{ ms} \to 2.40 + \lceil 2.40 / 4.0 \rceil(0.80) = 3.20 \to 2.40 + \lceil 3.20 / 4.0 \rceil(0.80) = 3.20\text{ ms} \le 8.0\text{ ms}$.

## 5. Model Assumptions and Scope Boundaries

IPCP assumes single-core non-self-suspending tasks that never call blocking OS waits (`vTaskDelay`) while holding a mutex. Multi-core spinlock contention and safety-certified RTOS kernel qualification are out of scope.
