# High-Throughput Scheduling & Throughput Theory: Little's Law, Gantt Makespan & Bottlenecks

Designing an autonomous assay campaign requires balancing hardware utilization, reagent stability windows, and queue capacity. Naive single-plate serial execution leaves expensive instruments idle most of the day, whereas naive pipelining can overflow incubator capacities or violate reagent time constraints. Queueing conservation laws and deterministic Gantt scheduling bound steady-state throughput and finite-batch makespan rigorously.

## 1. Little's Law in Automated Workcells

For any stable workcell pipeline or station operating over a long observation window where long-run arrival rate equals departure throughput $\lambda_{\text{arr}}$ (in $\text{plates/s}$ or $\text{plates/h}$), Little's Law relates average work-in-process inventory $L_{\text{wip}}$ (plates in the system) to mean residence time $W_{\text{res}}$:

$$L_{\text{wip}} = \lambda_{\text{arr}}\, W_{\text{res}}$$

Little's Law requires **no** assumption about service-time distributions or priority rules—only conservation of plates (every entering plate eventually exits without accumulation). Thus, if an incubator holds an average of $L_{\text{wip}} = 6$ active plates while the system processes plates every $T_{\text{cycle}} = 180\text{ s}$ ($\lambda_{\text{arr}} = 20\text{ plates/h}$), the mean plate residence time inside that incubator must be $W_{\text{res}} = L_{\text{wip}} / \lambda_{\text{arr}} = 6 \times 180 = 1080\text{ s}$ ($18.0\text{ min}$).

## 2. Bottleneck Cycle Time & Pipelined Throughput

Consider a serial multi-stage assay pipeline with $K$ stations: Stage $k$ has single-plate processing time $t_k$ and parallel slot capacity $c_k$ (for instance, $c_{\text{pipette}} = 1$, $c_{\text{reader}} = 1$, and $c_{\text{inc}} = N_{\text{slots}}$ for an incubator holding $N_{\text{slots}}$ plates concurrently). The effective cycle time per plate at station $k$ is $t_k / c_k$.

In steady-state pipelined operation, the **bottleneck cycle time** $T_{\text{bn}}$ is the slowest effective station interval:

$$T_{\text{bn}} = \max_{k} \left(\frac{t_k}{c_k}\right), \qquad \text{TP}_{\max} = \frac{3600}{T_{\text{bn}}} \quad [\text{plates/h}]$$

Adding faster liquid-handling motors ($t_{\text{pipette}}$ reduction) yields **zero** steady-state throughput gain if the incubator ($t_{\text{inc}} / N_{\text{slots}}$) or plate reader ($t_{\text{reader}}$) remains the binding bottleneck. Conversely, doubling incubator slots halves $t_{\text{inc}} / N_{\text{slots}}$ until another station becomes bottlenecked.

## 3. Non-Preemptive Flow-Shop Gantt Makespan

For a finite campaign of $N$ identical plates flowing in order through $m$ stages with stage times $(t_1, t_2, \dots, t_m)$ (ignoring robot transfer overhead or absorbing it into stage times) in a permutation flow shop without idle buffers blocking upstream stages, the total completion time (**makespan**) $C_{\max}$ satisfies:

$$C_{\max} = \sum_{k=1}^{m} t_k + (N - 1)\, T_{\text{bn}}$$

when $c_k = 1$ at bottleneck or with parallel incubator modeled as effective cycle $T_{\text{bn}} = \max(t_{\text{pipette}}, t_{\text{reader}}, t_{\text{inc}} / N_{\text{slots}})$ once the pipeline fills. Wait-time-constrained assays (such as enzymatic kinetic reads requiring fixed $\Delta t_{\text{inc}} \pm \delta_{\text{tol}}$) impose **no-wait** or **time-window** constraints: a plate exiting the incubator cannot sit queued behind the reader without distorting biological readout time, forcing staggered start intervals $T_{\text{dispatch}} \ge T_{\text{bn}}$ that satisfy every timing tolerance window.

## 4. Worked Numerical Example: Synthetic 3-Stage Assay Pipeline `SynthSched-06`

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
4. **Little's Law incubator check:** At steady throughput $\lambda_{\text{arr}} = 1 / 240\text{ plates/s}$ and residence $W_{\text{inc}} = 1200\text{ s}$, average incubator occupancy is $L_{\text{wip}} = (1 / 240) \times 1200 = 5.0$ plates—matching full 5-slot saturation.

## 5. Model Boundaries

Deterministic Gantt makespans neglect stochastic clog retries, tip-box replenishment pauses, and plate-lid de-capping contention. When stochastic variance is non-zero, Kingman's approximation predicts queue wait explosion as utilization $\rho = \lambda_{\text{arr}} T_{\text{bn}} \to 1$.
