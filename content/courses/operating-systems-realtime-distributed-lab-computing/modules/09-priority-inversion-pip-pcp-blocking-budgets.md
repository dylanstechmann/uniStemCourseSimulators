# Priority Inversion, Priority Inheritance, Priority Ceiling Protocol & Blocking-Time Budgets

## Learning aims

Classic Rate-Monotonic Analysis assumes periodic tasks are completely independent. Real autonomous laboratory controllers violate that assumption immediately: a high-priority actuator controller, a medium-priority diagnostic telemetry daemon, and a low-priority calibration writer often share bus descriptors, calibration tables, or hardware SPI/I2C locks. When a high-priority task blocks waiting for a mutex held by a low-priority task, **priority inversion** occurs—and if medium-priority tasks preempt the low-priority lock holder indefinitely, **unbounded priority inversion** can trigger watchdog resets (famously exemplified by the 1997 Mars Pathfinder spacecraft bus-management anomaly).

In this module you will dissect unbounded priority inversion, contrast the **Priority Inheritance Protocol (PIP)** against the **Immediate Priority Ceiling Protocol (IPCP / POSIX `PTHREAD_PRIO_PROTECT`)**, quantify **chained blocking** versus single-critical-section blocking bounds, incorporate worst-case blocking time $B_i$ into the modified Liu–Layland and **Joseph–Pandya exact RTA** equations, and identify when lock-free SPSC queues eliminate blocking completely.

## Unbounded priority inversion and the Mars Pathfinder mechanism

Consider three tasks with fixed priorities ranked $P(\tau_H) > P(\tau_M) > P(\tau_L)$, where $\tau_H$ and $\tau_L$ share a non-preemptive mutex $M$ while $\tau_M$ never touches $M$:

1. At $t_0$, low-priority $\tau_L$ acquires mutex $M$ with remaining critical-section execution time $c_L$.
2. At $t_1$, high-priority $\tau_H$ wakes up, preempts $\tau_L$, and attempts to lock $M$. Because $M$ is held, $\tau_H$ blocks.
3. At $t_2$, medium-priority tasks $\tau_{M,1}, \tau_{M,2}, \dots, \tau_{M,r}$ become ready. Because $P(\tau_M) > P(\tau_L)$, they preempt $\tau_L$ for durations $c_{M,1}, \dots, c_{M,r}$ while $\tau_H$ remains stranded waiting for $M$!

The total delay suffered by $\tau_H$ before entering its critical section swells to:

$$
B_{\mathrm{unbounded}} = c_L + \sum_{k=1}^{r} c_{M,k}.
$$

Even though $c_L$ might be only $0.40\ \mathrm{ms}$, an arbitrary cascade of medium-priority jobs can inflate $\tau_H$'s wait by an order of magnitude—destroying the predictability of fixed-priority scheduling.

## Derivation: PIP, IPCP, single-blocking theorem, and blocking-aware RTA

### 1. Priority Inheritance Protocol (PIP)

Under **Priority Inheritance (`PTHREAD_PRIO_INHERIT`)**, whenever a high-priority task $\tau_H$ blocks on a mutex held by a lower-priority task $\tau_L$, the scheduler temporarily elevates $\tau_L$'s active priority to $\max(P(\tau_L), P(\tau_H))$ (transitively along any wait chain) until $\tau_L$ unlocks $M$. This completely prevents medium-priority tasks $\tau_M$ from preempting $\tau_L$.

However, basic PIP retains **two major weaknesses**:
- **Chained blocking:** If $\tau_H$ requires $m$ distinct locks $S_1, S_2, \dots, S_m$ currently held by lower-priority tasks with critical sections $c_1, c_2, \dots, c_m$, $\tau_H$ can be forced to wait sequentially for **all** $m$ critical sections:
  $$
  B_H^{\mathrm{PIP}} = \sum_{k=1}^{m} c_k.
  $$
- **Deadlock vulnerability:** PIP does **not** break Circular Wait; two tasks locking $S_1$ then $S_2$ versus $S_2$ then $S_1$ still deadlock cleanly!

### 2. Immediate Priority Ceiling Protocol (IPCP)

Assign every mutex $S_k$ a static **priority ceiling** $C(S_k)$ equal to the highest base priority among all tasks that may ever lock $S_k$:

$$
C(S_k) = \max\bigl\{\,P(\tau_j) : \tau_j \text{ uses } S_k\,\bigr\}.
$$

Under the **Immediate Priority Ceiling Protocol (IPCP)**—also called the Highest Locker Priority protocol or POSIX `PTHREAD_PRIO_PROTECT`—the instant *any* task acquires $S_k$, its active priority is raised immediately to $C(S_k)$ (before any contention even happens!). Sha, Rajkumar, and Lehoczky proved two remarkable theorems for IPCP on a single core:

1. **Single-Blocking Bound:** A task $\tau_i$ can be blocked by lower-priority tasks for at most **one** outermost critical section among locks whose ceiling satisfies $C(S_k) \ge P(\tau_i)$:
   $$
   B_i^{\mathrm{IPCP}} = \max\bigl\{\,c_{l,k} : P(\tau_l) < P(\tau_i) \text{ and } C(S_k) \ge P(\tau_i)\,\bigr\}.
   $$
   Crucially, locks shared exclusively among strictly lower-priority tasks ($C(S_k) < P(\tau_i)$) can **never** block $\tau_i$, because elevating their holder never reaches $P(\tau_i)$!
2. **Deadlock Immunity:** Because a task holding a lock immediately runs at the ceiling of all potential contenders for that lock, no second task able to contend for it can preempt and grab a reverse lock. Circular wait and chained blocking are both eliminated simultaneously!

### 3. Modified Liu–Layland and exact RTA with blocking budgets

Once each task's worst-case blocking time $B_i$ is bounded (note that the lowest-priority task always has $B_n = 0$ because no lower-priority task exists), both schedulability tests incorporate $B_i$ directly. For task $\tau_i$ in priority order $1, \dots, n$, the modified sufficient Liu–Layland test checks:

$$
\sum_{j=1}^{i} \frac{C_j}{T_j} + \frac{B_i}{T_i} \le U_{\mathrm{LL}}(i) = i\bigl(2^{1/i} - 1\bigr),
$$

showing that blocking time $B_i$ acts as an effective utilization penalty $\Delta U_{\mathrm{block},i} = B_i / T_i$. For exact schedulability, blocking enters the **Joseph–Pandya response-time recurrence** as an additive worst-case offset starting at $R_i^{(0)} = C_i + B_i$:

$$
R_i^{(k+1)} = C_i + B_i + \sum_{j \in \mathrm{hp}(i)} \left\lceil \frac{R_i^{(k)}}{T_j} \right\rceil C_j.
$$

Notice how $B_i$ can push $R_i$ across a higher-priority period boundary $T_j$, triggering an *extra* preemption $\lceil R_i / T_j \rceil$ and amplifying total latency beyond $B_i$ alone!

## Fully worked example

Verify five priority-inversion and blocking-budget calculations matching Module 9 practice items:

1. **Blocking-aware exact RTA for $\tau_2$:**
   Given $\tau_1 = (C_1=1.2, T_1=5.0)\ \mathrm{ms}$ (higher priority) and $\tau_2 = (C_2=2.0, T_2=8.0, B_2=0.8)\ \mathrm{ms}$:
   $$
   R_2^{(0)} = 2.0 + 0.8 = 2.8\ \mathrm{ms},
   $$
   $$
   R_2^{(1)} = 2.8 + \left\lceil \frac{2.8}{5.0} \right\rceil (1.2) = 2.8 + 1.2 = 4.0\ \mathrm{ms}, \qquad R_2^{(2)} = 2.8 + \left\lceil \frac{4.0}{5.0} \right\rceil (1.2) = 4.0\ \mathrm{ms}.
   $$
   (In the alternate set $\tau_1 = (1.5, 6.0)\ \mathrm{ms}$ and $\tau_2 = (2.5, 10.0, B_2=1.0)\ \mathrm{ms}$, $R_2^{(0)} = 3.5 \to R_2^{(1)} = 3.5 + 1.5 = 5.0 \to R_2^{(2)} = 5.0\ \mathrm{ms}$.)

2. **Unbounded priority inversion delay:**
   Task $\tau_H$ waits on mutex $M$ held by $\tau_L$ ($0.40\ \mathrm{ms}$ remaining) while three medium-priority tasks preempt $\tau_L$ for $1.80, 2.20$, and $1.60\ \mathrm{ms}$:
   $$
   B_{\mathrm{unbounded}} = 0.40 + 1.80 + 2.20 + 1.60 = 6.00\ \mathrm{ms}.
   $$

3. **IPCP single-blocking ceiling filter:**
   Priorities are $\tau_H$ (level 3, highest), $\tau_M$ (level 2), $\tau_L$ (level 1). Lock $S_A$ (ceiling 3) is held by $\tau_L$ for $0.45\ \mathrm{ms}$; lock $S_B$ (ceiling 3) is held by $\tau_M$ for $0.65\ \mathrm{ms}$; lock $S_C$ (ceiling 2) is held by $\tau_L$ for $1.20\ \mathrm{ms}$. Because $C(S_C) = 2 < 3$, $S_C$ cannot block $\tau_H$:
   $$
   B_H^{\mathrm{IPCP}} = \max\{0.45,\; 0.65\} = 0.65\ \mathrm{ms}.
   $$

4. **Modified Liu–Layland blocking utilization penalty:**
   Blocking $B_2 = 1.20\ \mathrm{ms}$ on a task of period $T_2 = 8.00\ \mathrm{ms}$ imposes an equivalent utilization penalty:
   $$
   \Delta U_{\mathrm{block},2} = \frac{1.20}{8.00} \times 100\% = 15.0\%.
   $$

5. **PIP chained blocking versus IPCP reduction:**
   If $\tau_H$ needs two locks held by lower-priority tasks for $0.70\ \mathrm{ms}$ and $0.80\ \mathrm{ms}$, PIP chained blocking totals $0.70 + 0.80 = 1.50\ \mathrm{ms}$, whereas IPCP caps blocking at $\max(0.70, 0.80) = 0.80\ \mathrm{ms}$—saving:
   $$
   \Delta B = 1.50 - 0.80 = 0.70\ \mathrm{ms}.
   $$

## Regimes, failure modes, and model limitations

- **Self-suspension inside an IPCP critical section breaks single-blocking:** If a task holding an IPCP lock calls blocking disk or network I/O, it yields the CPU while retaining the lock, allowing another task to run and destroying both deadlock immunity and single-blocking bounds. Critical sections must stay strictly CPU-bound and short.
- **Multiprocessor priority ceilings:** Single-core IPCP relies on immediate priority elevation preventing preemption on the same core; on multi-core hosts, remote cores can still spin or block concurrently unless real-time locks use Multiprocessor Priority Ceiling Protocol (MPCP) or core-partitioned lock-free SPSC rings.
- **Best defense against blocking is zero locks:** Whenever an ISR or fast control loop communicates unidirectionally with a logger or planner, replacing a shared mutex with a wait-free SPSC ring buffer (Module 5) drives $B_i \to 0$ directly.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
