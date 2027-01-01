# Dynamic Scheduling (EDF), Sporadic Servers & Overload Degradation Modes

## Learning aims

Module 7 showed that a periodic task set with $U = 91.25\%$ can miss deadlines under static fixed-priority Rate-Monotonic Scheduling simply because its periods are non-harmonic. Can a dynamic-priority scheduler recover that stranded CPU capacity? **Earliest Deadline First (EDF)** achieves $100\%$ single-core utilization for implicit-deadline task sets, yet carries a notorious operational hazard: under transient overload ($U > 100\%$), unguarded EDF can suffer a **domino effect** in which *every* task misses its deadline simultaneously.

In this module you will apply the **EDF utilization theorem** and **Processor Demand Criterion (`dbf`)** for constrained deadlines, calculate periodic **hyperperiods**, design **Sporadic Server** and **Constant Bandwidth Server (CBS)** reservations (as implemented in Linux `SCHED_DEADLINE`) to isolate aperiodic bursts, and contrast RMS graceful degradation against EDF overload cascades.

## Earliest Deadline First (EDF) and processor demand

Under **Earliest Deadline First (EDF)**, whenever the scheduler makes a dispatching decision, it runs the ready job whose **absolute deadline** $d_{i,k} = r_{i,k} + D_i$ is earliest. Priorities are dynamic: a long-period task initially sits behind a short-period task, yet as its absolute deadline approaches, it automatically overtakes newly released short-period jobs.

Liu and Layland proved that on a single preemptive processor with implicit deadlines ($D_i = T_i$), zero context-switch cost, and independent tasks, a task set is schedulable under EDF **if and only if**:

$$
U = \sum_{i=1}^{n} \frac{C_i}{T_i} \le 1.
$$

Thus EDF is strictly optimal on a uniprocessor: if any schedule exists (even clairvoyant), EDF finds one. The available CPU headroom left for additional periodic or server-isolated workloads is simply:

$$
U_{\mathrm{headroom}} = 1 - \sum_{i=1}^{n} \frac{C_i}{T_i}.
$$

## Derivation: Processor Demand Criterion, hyperperiods, CBS budgets, and overload

### 1. Constrained deadlines ($D_i < T_i$): Demand Bound Function (`dbf`)

When tasks have constrained deadlines ($D_i < T_i$), $U \le 1$ is necessary but **no longer sufficient**! Baruah, Mok, and Rosier established the exact **Processor Demand Criterion**: starting at synchronous release $t = 0$, the cumulative execution time required by all jobs with both release time and absolute deadline inside $[0, t]$ is the **Demand Bound Function**:

$$
\mathrm{dbf}(t) = \sum_{i=1}^{n} \max\!\left(0,\; \left\lfloor \frac{t - D_i}{T_i} \right\rfloor + 1\right) C_i.
$$

A constrained-deadline task set is EDF-schedulable if and only if $\mathrm{dbf}(t) \le t$ for every deadline testing point $t > 0$ up to the busy-period bound (bounded above by the **hyperperiod**, the least common multiple of all task periods):

$$
H = \mathrm{lcm}(T_1, T_2, \dots, T_n).
$$

### 2. Sporadic and Constant Bandwidth Servers (CBS)

Autonomous laboratory systems constantly receive **aperiodic** or **sporadic** events—operator emergency commands, vision anomaly triggers, or ad-hoc calibration queries. Running them at high fixed priority can starve periodic control loops; running them at background priority gives unbounded response times.

A **Constant Bandwidth Server (CBS)** wraps an aperiodic workload inside a virtual periodic reservation characterized by maximum execution budget $Q_s$ and replenishment period $T_s$, reserving bandwidth:

$$
U_s = \frac{Q_s}{T_s} \implies Q_s = U_s\,T_s.
$$

Whenever the server exhausts its budget $Q_s$, the kernel **postpones** the server's EDF deadline by $T_s$ ($d_s \leftarrow d_s + T_s$) and replenishes $Q_s$, guaranteeing mathematically that the aperiodic stream can never consume more than fraction $U_s$ of the CPU—a property known as **temporal isolation**. As long as $\sum u_i + U_s \le 1$, periodic hard real-time tasks remain 100% insulated even if an aperiodic parser enters an infinite loop!

### 3. Transient overload: RMS shedding versus EDF domino cascades

Suppose an unexpected sensor burst pushes total demand across an interval $W$ to $C_{\mathrm{req}} > W$ (excess demand $\Delta C = C_{\mathrm{req}} - W > 0$, utilization $U > 100\%$).
- **Under fixed-priority RMS:** High-priority control loops continue meeting 100% of their deadlines so long as their cumulative subset utilization stays schedulable; only the lowest-priority tasks miss deadlines (**graceful criticality shedding**).
- **Under raw unguarded EDF:** The scheduler continues executing a job whose deadline is imminent even when that job is already doomed to miss or barely finish, pushing the next job past its deadline, which in turn pushes the next job—creating a **domino cascade** in which *zero* tasks meet deadlines! Real-time EDF deployments therefore always pair EDF with strict **admission control** and **CBS budget enforcement** (or trigger a mixed-criticality mode switch that drops low-criticality jobs before $U$ exceeds $100\%$).

## Fully worked example

Verify five dynamic-scheduling calculations matching Module 8 practice items:

1. **EDF remaining utilization headroom:**
   Recall Module 7's RMS-unschedulable set $\tau_1 = (1.5, 5.0)$, $\tau_2 = (2.5, 8.0)$, $\tau_3 = (3.0, 10.0)\ \mathrm{ms}$ ($U = 30.0\% + 31.25\% + 30.0\% = 91.25\%$). Under EDF ($U_{\max} = 100\%$), it is completely schedulable with remaining bandwidth headroom:
   $$
   U_{\mathrm{headroom}} = 100.0\% - 91.25\% = 8.75\%.
   $$
   (For $\tau_1 = (1.0, 4.0)$, $\tau_2 = (3.0, 10.0)$, $\tau_3 = (4.5, 15.0)\ \mathrm{ms}$ with $U = 85.0\%$, headroom is $100.0\% - 85.0\% = 15.0\%$.)

2. **Demand Bound Function (`dbf`) at $t = 10.0\ \mathrm{ms}$:**
   Given constrained tasks $\tau_1 = (C_1=2.0, D_1=4.0, T_1=6.0)\ \mathrm{ms}$ and $\tau_2 = (C_2=3.0, D_2=7.0, T_2=10.0)\ \mathrm{ms}$:
   $$
   \mathrm{dbf}(10.0) = \left(\left\lfloor \frac{10.0 - 4.0}{6.0} \right\rfloor + 1\right)(2.0) + \left(\left\lfloor \frac{10.0 - 7.0}{10.0} \right\rfloor + 1\right)(3.0) = 2(2.0) + 1(3.0) = 7.00\ \mathrm{ms} \le 10.0\ \mathrm{ms}.
   $$

3. **Constant Bandwidth Server execution budget:**
   An operator command server with $T_s = 25.0\ \mathrm{ms}$ and bandwidth ceiling $U_s = 12.0\%$ receives per-period budget:
   $$
   Q_s = 0.120 \times 25.0 = 3.00\ \mathrm{ms}.
   $$

4. **Task-set hyperperiod:**
   For periods $T_1 = 4\ \mathrm{ms}, T_2 = 6\ \mathrm{ms}, T_3 = 15\ \mathrm{ms}$:
   $$
   H = \mathrm{lcm}(4, 6, 15) = 60.0\ \mathrm{ms}.
   $$

5. **Overload excess work audit:**
   When a vision burst demands $9.00\ \mathrm{ms}$ of compute inside an $8.00\ \mathrm{ms}$ window ($U = 112.5\%$), excess unschedulable work is:
   $$
   \Delta C = 9.00 - 8.00 = 1.00\ \mathrm{ms}.
   $$
   Without CBS budget throttling or criticality shedding, raw EDF risks cascading that $1.00\ \mathrm{ms}$ overrun into safety-critical control deadlines.

## Regimes, failure modes, and model limitations

- **Global multiprocessor EDF non-optimality:** Just like RMS, global EDF on $m$ cores cannot guarantee $100\%$ utilization (its worst-case density bound drops toward $1 + (m - 1) u_{\max}$); practical Linux `SCHED_DEADLINE` deployments partition hard-RT tasks or cap total cluster utilization below $m - (m - 1) u_{\max}$.
- **Timer resolution and tick jitter:** Dynamic deadline enforcement requires high-resolution one-shot hardware timers (`hrtimers`); coarse 1 ms periodic ticks quantize CBS budget exhaustion and introduce systematic overrun leakage.
- **Shared-resource blocking under EDF:** When EDF tasks share mutexes, the **Stack Resource Policy (SRP)** extends priority ceilings to dynamic preemption levels, bounding blocking to at most one lower-level critical section.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
