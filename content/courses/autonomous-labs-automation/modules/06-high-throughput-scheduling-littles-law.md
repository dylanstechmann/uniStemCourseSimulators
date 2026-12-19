# High-Throughput Scheduling & Throughput Theory: Little's Law, Gantt Makespan & Bottlenecks

**Course:** Autonomous Laboratories, Liquid Handling & Closed-Loop Experimentation (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic engineering reading with no physical actuation, safety certification, clinical, or regulatory compliance claims.

Designing an autonomous assay campaign requires balancing hardware utilization, reagent stability windows, and queue capacity. Naive single-plate serial execution leaves expensive instruments idle most of the day, whereas naive pipelining can overflow incubator capacities or violate reagent time constraints. Queueing conservation laws and deterministic Gantt scheduling bound steady-state throughput and finite-batch makespan rigorously.

## 1. Little's Law in Automated Workcells

For any stable workcell pipeline or station operating over a long observation window where long-run arrival rate equals departure throughput $\lambda$ (denoted $\lambda_{\text{arr}}$ in $\text{plates/s}$ or $\text{plates/h}$), Little's Law relates average work-in-process inventory $L$ ($L_{\text{wip}}$, plates in the system) to mean residence time $W$ ($W_{\text{res}}$):

$$L = \lambda\, W$$

Little's Law requires **no** assumption about service-time distributions or priority rules—only conservation of plates (every entering plate eventually exits without accumulation). Thus, if an incubator holds an average of $L_{\text{wip}} = 6$ active plates while the system processes plates every $T_{\text{cycle}} = 180\text{ s}$ ($\lambda = 20\text{ plates/h}$), the mean plate residence time inside that incubator must be $W_{\text{res}} = L_{\text{wip}} / \lambda = 6 \times 180 = 1080\text{ s}$ ($18.0\text{ min}$).

## 2. Non-Preemptive Flow-Shop Gantt Makespan

For a finite campaign of $N$ identical plates flowing in order through $m$ stages with stage times $(t_1, t_2, \dots, t_m)$ (absorbing robot transfer overhead into stage times) in a permutation flow shop without upstream blocking, the total completion time (**makespan**) $C_{\max}$ satisfies:

$$C_{\max} = \sum_{k=1}^{m} t_k + (N - 1)\, T_{\text{bn}}$$

where $T_{\text{bn}} = \max_k (t_k / c_k)$ is the effective bottleneck cycle interval once the pipeline fills. Wait-time-constrained assays (such as enzymatic kinetic reads requiring fixed $\Delta t_{\text{inc}} \pm \delta_{\text{tol}}$) impose **no-wait** or **time-window** constraints: a plate exiting the incubator cannot sit queued behind the reader without distorting biological readout time, forcing staggered start intervals $T_{\text{dispatch}} \ge T_{\text{bn}}$ that satisfy every timing tolerance window.

## First-Principles Derivation

### Sample-Path Proof of Little's Law and Bottleneck / Amdahl Throughput Bounds

Consider any workcell zone observed over $[0, T]$ that starts and ends empty ($L(0) = L(T) = 0$) while processing $N(T)$ plates. Let $L(t)$ be the instantaneous number of plates inside the zone at time $t$, and let $W_i = d_i - a_i$ be the exact residence time of plate $i$ between arrival $a_i$ and departure $d_i$. Integrating $L(t)$ over $[0, T]$ computes the total plate-seconds spent inside the workcell in two equivalent ways—vertically by summing $L(t)$ across time, or horizontally by summing each plate's rectangular duration $W_i$:

$$\int_{0}^{T} L(t)\,dt = \sum_{i=1}^{N(T)} W_i$$

Dividing both sides by total observation horizon $T$ and multiplying and dividing the right-hand side by $N(T)$ gives the exact finite-horizon identity:

$$\underbrace{\frac{1}{T}\int_{0}^{T} L(t)\,dt}_{\bar{L}_T} = \underbrace{\frac{N(T)}{T}}_{\lambda_T} \cdot \underbrace{\frac{1}{N(T)}\sum_{i=1}^{N(T)} W_i}_{\bar{W}_T}$$

Taking $T \to \infty$ for any stable system where boundary leftovers $o(T)$ vanish relative to $T$ proves $L = \lambda W$ with zero distributional assumptions.

Now bound steady-state throughput $\text{TH}$ across a serial workcell of $K$ stations where station $i$ has $c_i$ parallel slots and mean service time $t_i$. At station $i$, average busy slots cannot exceed hardware slot capacity $c_i$: by Little's Law applied to the service slots alone, $L_{\text{busy},i} = \text{TH} \cdot t_i \le c_i$, which yields the exact **bottleneck throughput ceiling**:

$$\text{TH} \le \min_{i=1,\dots,K}\!\left(\frac{c_i}{t_i}\right) = \frac{1}{T_{\text{bn}}}, \qquad T_{\text{bn}} = \max_{i=1,\dots,K}\!\left(\frac{t_i}{c_i}\right)$$

In plates per hour, $\text{TP}_{\max} = 3600 / T_{\text{bn}}$ when $t_i$ is in seconds. Notice the sharp distinction between **pipelined steady throughput** and **single-plate latency**:
- In steady pipelined flow, speeding up a non-bottleneck station ($t_j / c_j < T_{\text{bn}}$) produces **strictly zero** increase in $\text{TP}_{\max}$ because $\min_i(c_i / t_i)$ stays pinned at the binding station.
- For single-plate turnaround latency $T_0 = \sum_i t_i$ (or serial non-pipelined runs where fraction $f_j = t_j / T_0$ of latency sits in station $j$), accelerating station $j$ by hardware speedup factor $S_j$ obeys **Amdahl's Law**:
  $$S_{\text{latency}} = \frac{1}{(1 - f_j) + f_j / S_j} < \frac{1}{1 - f_j}$$
  meaning that even an infinitely fast liquid handler ($S_{\text{pip}} \to \infty$) cannot cut single-plate turnaround time below the unaccelerated incubation and reading fraction $(1 - f_{\text{pip}}) T_0$.

### Pollaczek–Khinchine M/G/1 Derivation: M/D/1 vs. M/M/1 Queue Wait Divergence

Deterministic Gantt charts hide the severe penalty of stochastic retries, variable tip changes, and asynchronous reagent replenishment. Model a single bottleneck server (such as an optical plate reader) with Poisson plate arrivals at rate $\lambda$, general independent service times $S$ with mean $\bar{S} = \mathbb{E}[S]$, variance $\sigma_S^2$, squared coefficient of variation $c_s^2 = \sigma_S^2 / \bar{S}^2$, and server utilization $\rho = \lambda \bar{S} < 1$.

When a plate arrives at random (by the PASTA property—Poisson Arrivals See Time Averages), its mean queueing wait $W_q$ before entering service equals the mean remaining service time $R$ of the plate currently inside the reader (if busy) plus the service times of all $L_q$ plates already waiting ahead of it:

$$W_q = R + L_q\,\bar{S}$$

Applying Little's Law to the waiting queue alone ($L_q = \lambda W_q$) and solving algebraically for $W_q$ gives:

$$W_q = R + \lambda \bar{S}\, W_q = R + \rho\, W_q \implies W_q = \frac{R}{1 - \rho}$$

To evaluate mean residual life $R$ from first principles, note that the probability a random arrival lands during a service interval of length $s$ is weighted proportionally to $s$ (inspection paradox). Averaging the triangular remaining-time area $\frac{1}{2} s^2$ across all $N(T)$ services over $[0, T]$ gives:

$$R = \lim_{T \to \infty} \frac{1}{T}\sum_{i=1}^{N(T)} \frac{1}{2} S_i^2 = \frac{\lambda\,\mathbb{E}[S^2]}{2} = \frac{\lambda\big(\bar{S}^2 + \sigma_S^2\big)}{2} = \frac{\rho\,\bar{S}(1 + c_s^2)}{2}$$

Substituting $R$ back yields the exact **Pollaczek–Khinchine M/G/1 queueing formula**:

$$W_q = \frac{\rho\,\bar{S}}{1 - \rho} \cdot \frac{1 + c_s^2}{2}, \qquad W = \bar{S} + W_q$$

Comparing the two canonical service-time limits reveals both the power of deterministic automation and the danger of high utilization:
- **Deterministic robot service (M/D/1, $\sigma_S = 0 \implies c_s^2 = 0$):**
  $$W_{q,\text{M/D/1}} = \frac{\rho\,\bar{S}}{2(1 - \rho)}$$
- **Memoryless exponential service (M/M/1, $c_s^2 = 1$):**
  $$W_{q,\text{M/M/1}} = \frac{\rho\,\bar{S}}{1 - \rho} = 2\, W_{q,\text{M/D/1}}$$

Eliminating service-time variability cuts queueing wait exactly in half, **yet both M/D/1 and M/M/1 still diverge hyperbolically as $(1 - \rho)^{-1}$ when $\rho \to 1$**. Raising bottleneck utilization from $\rho = 0.50$ to $\rho = 0.95$ multiplies mean queue wait by $19\times$, guaranteeing catastrophic misses on tight enzymatic assay time windows unless scheduling caps utilization below $\sim 0.80\text{–}0.85$ or replaces random arrivals with deterministic paced dispatch ($c_a^2 \approx 0$).

## Quantitative Scaling & Regime Comparison

| Utilization $\rho$ | M/D/1 Wait $W_q / \bar{S}$ ($c_s^2 = 0$) | M/M/1 Wait $W_q / \bar{S}$ ($c_s^2 = 1$) | Retry-Heavy M/G/1 ($c_s^2 = 2.0$) | Kinetic Time-Window Impact |
| ---: | ---: | ---: | ---: | --- |
| $0.50$ | $0.50$ | $1.00$ | $1.50$ | Comfortable slack; rare timing drift |
| $0.75$ | $1.50$ | $3.00$ | $4.50$ | Wait exceeds service time; needs buffer control |
| $0.85$ | $2.83$ | $5.67$ | $8.50$ | Tight assays breach $\pm 10\%$ incubation window |
| $0.90$ | $4.50$ | $9.00$ | $13.50$ | Severe queue buildup; throughput near saturation |
| $0.95$ | $9.50$ | $19.00$ | $28.50$ | $19\times$ wait blowup vs. $\rho = 0.50$; unstable assays |

## 3. Worked Numerical Example: Synthetic 3-Stage Assay Pipeline `SynthSched-06`

Consider synthetic workcell `SynthSched-06` running $N = 12$ identical plates sequentially through three stages:
- Stage 1 (Pipetting, $c_1 = 1$): $t_1 = 210\text{ s}$
- Stage 2 (Incubation, $c_2 = 5$ parallel slots): $t_2 = 1200\text{ s}$
- Stage 3 (Optical Reader, $c_3 = 1$): $t_3 = 150\text{ s}$

1. **Effective station cycle times:**
   - Pipetting: $210 / 1 = 210\text{ s/plate}$
   - Incubation: $1200 / 5 = 240\text{ s/plate}$
   - Optical reader: $150 / 1 = 150\text{ s/plate}$
2. **Bottleneck and steady-state throughput:** The incubator is the bottleneck with $T_{\text{bn}} = 240\text{ s/plate}$, giving $\text{TP}_{\max} = 3600 / 240 = 15.0\text{ plates/h}$.
3. **Pipeline makespan for $N = 12$ plates:**
   $$C_{\max} = (210 + 1200 + 150) + (12 - 1)(240) = 1560 + 2640 = 4200\text{ s} = 70.0\text{ min}$$
4. **Little's Law incubator check:** At steady throughput $\lambda = 1 / 240\text{ plates/s}$ and residence $W_{\text{inc}} = 1200\text{ s}$, average incubator occupancy is $L_{\text{wip}} = (1 / 240) \times 1200 = 5.0$ plates—matching full 5-slot saturation.

Notice that if random clog retries turn the $150\text{ s}$ optical reader into an M/M/1 queue operating at $\rho = 0.90$, mean wait surges to $W_q = (0.90 / 0.10) \times 150 = 1350\text{ s}$—longer than the entire $1200\text{ s}$ incubation step!

## Model Breakdown & Hardware Confounders

Little's Law, flow-shop Gantt, and M/G/1 queueing formulas diverge from physical schedules under five hardware confounders:
- **Paced deterministic arrivals ($c_a^2 \ll 1$):** Fixed-cadence schedulers yield Kingman G/G/1 wait $W_q \approx \frac{\rho\bar{S}}{1-\rho}\frac{c_a^2+c_s^2}{2}$, dropping queue wait near zero until a single retry breaks pacing.
- **Consumable replenishment bursts:** Tip-box swaps, reagent refills, and waste clears inject heavy-tailed pauses ($c_s^2 \gg 1$) that cause downstream plate pile-ups.
- **Finite-buffer blocking-after-service:** Full transfer hotels stall finished incubator plates inside the chamber, coupling reader slowdowns into over-incubation assay bias.
- **Shared gripper arm contention:** One robot arm serving every inter-station move couples supposedly independent station cycle times $t_k$.
- **Incubator door thermal transients:** Frequent carousel openings perturb chamber temperature and humidity, coupling scheduling cadence into reaction kinetics.

All scheduling equations and synthetic workcell parameters above are instructional analytical models only; they provide no physical scheduler firmware, equipment procurement claims, or operational validation.
