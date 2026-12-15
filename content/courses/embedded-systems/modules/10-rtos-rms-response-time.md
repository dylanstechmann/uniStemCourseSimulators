# Real-Time Scheduling I: Cyclic Executives, Rate Monotonic (RMS), and Response-Time Analysis

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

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

## 4. Worked Example: Synthetic 3-Task RMS Liu–Layland Check and Exact RTA

Consider three independent periodic tasks on a single MCU core with zero blocking and $D_i = T_i$:
- $\tau_1$: $C_1 = 0.60\text{ ms}$, $T_1 = 2.00\text{ ms}$ ($u_1 = 0.300$)
- $\tau_2$: $C_2 = 1.20\text{ ms}$, $T_2 = 5.00\text{ ms}$ ($u_2 = 0.240$)
- $\tau_3$: $C_3 = 2.60\text{ ms}$, $T_3 = 10.00\text{ ms}$ ($u_3 = 0.260$)

1. **Utilization vs. Liu–Layland Bound:** $U = 0.300 + 0.240 + 0.260 = 0.8000$. Because $0.8000 > U_{\text{LL}}(3) = 0.77976$, the Liu–Layland test is **inconclusive** (not a proof of failure!).
2. **Exact RTA for $\tau_1$ and $\tau_2$:** $R_1 = 0.60 \le 2.00$; for $\tau_2$, $R_2^{(0)} = 1.20 \to 1.20 + \lceil 1.2/2 \rceil(0.60) = 1.80 \to 1.20 + \lceil 1.8/2 \rceil(0.60) = 1.80\text{ ms} \le 5.00\text{ ms}$.
3. **Exact RTA for $\tau_3$:**
   - $R_3^{(0)} = 2.60\text{ ms}$
   - $R_3^{(1)} = 2.60 + \lceil 2.60/2 \rceil(0.60) + \lceil 2.60/5 \rceil(1.20) = 2.60 + 2(0.60) + 1(1.20) = 5.00\text{ ms}$
   - $R_3^{(2)} = 2.60 + \lceil 5.00/2 \rceil(0.60) + \lceil 5.00/5 \rceil(1.20) = 2.60 + 3(0.60) + 1(1.20) = 5.60\text{ ms}$
   - $R_3^{(3)} = 2.60 + \lceil 5.60/2 \rceil(0.60) + \lceil 5.60/5 \rceil(1.20) = 2.60 + 3(0.60) + 2(1.20) = 6.80\text{ ms}$
   - $R_3^{(4)} = 2.60 + \lceil 6.80/2 \rceil(0.60) + \lceil 6.80/5 \rceil(1.20) = 2.60 + 4(0.60) + 2(1.20) = 7.40\text{ ms}$
   - $R_3^{(5)} = 2.60 + \lceil 7.40/2 \rceil(0.60) + \lceil 7.40/5 \rceil(1.20) = 2.60 + 4(0.60) + 2(1.20) = 7.40\text{ ms}$ (converged!).
   Since $R_3 = 7.40\text{ ms} \le 10.00\text{ ms}$, the task set is **provably schedulable** despite exceeding $U_{\text{LL}}(3)$.

## 5. Model Assumptions and Scope Boundaries

Standard RTA assumes single-core fixed priorities, zero task self-suspension, and that RTOS context-switch/tick overheads are folded into $C_i$ (or added explicitly as tick-ISR interference). Automotive/avionics timing certification requires independent trace validation beyond algebraic RTA.
