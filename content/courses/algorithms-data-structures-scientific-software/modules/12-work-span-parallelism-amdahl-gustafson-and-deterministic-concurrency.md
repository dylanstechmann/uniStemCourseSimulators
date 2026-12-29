# Work–Span Parallelism, Amdahl / Gustafson Scaling, Lock-Free Invariants & Deterministic Concurrency

## Learning aims

Once a single core hits its Roofline compute ceiling (Module 11), scaling scientific software further requires **multi-core parallelism**. Yet throwing 16 threads at an autonomous-laboratory pipeline often delivers a dismal $2\times$ speedup—or even runs *slower* than 1 core! Two distinct culprits destroy parallel scaling: **algorithmic serialization** (a critical path or serial fraction that refuses to shrink as cores increase) and **synchronization hazards** (global mutex bottlenecks, silent **cache-line false sharing**, non-deterministic floating-point summation drift, and lock-free **ABA memory-reuse bugs**).

This module formalizes parallel algorithms independently of thread counts using the **Work–Span DAG model** ($T_1$, $T_\infty$, parallelism $\bar{P} = T_1 / T_\infty$, and **Brent's greedy-scheduler theorem**), derives **Amdahl's strong-scaling law** symbolically and numerically alongside **Gustafson's weak-scaling law**, analyzes **work-efficient Blelloch parallel prefix-sum (scan)** with $2 \log_2 n$ span, diagnoses **cache-line false sharing** and **Compare-And-Swap (CAS) ABA hazards**, and enforces **deterministic fixed-tree reductions** for bit-reproducible scientific computing.

## The Work–Span DAG model and Brent's scheduling theorem

Model any multithreaded computation as a **Directed Acyclic Graph (DAG)** whose vertices are unit-time instructions (or tasks of known duration) and whose directed edges represent strict happens-before dependencies (spawn, sync, or data dependency):

- **Work ($T_1$):** Total execution time on $1$ processor—the sum of all task durations across the entire DAG.
- **Span / Critical-path length ($T_\infty$):** Longest directed weighted path through the DAG—the fastest possible execution time even with **infinitely many processors**.
- **Parallelism ($\bar{P}$):** The average amount of work available per step along the critical path:

$$
\bar{P} = \frac{T_1}{T_\infty}.
$$

No scheduler can ever beat the two **fundamental lower bounds** on $P$-core makespan $T_P$:

$$
T_P \ge \frac{T_1}{P} \quad\text{(Work Law)}, \qquad T_P \ge T_\infty \quad\text{(Span Law)}.
$$

**Brent's Theorem** proves that any **greedy scheduler** (one that never leaves a core idle whenever a ready task exists—approximated closely in practice by randomized Cilk/Rayon work-stealing deques!) guarantees an airtight makespan upper bound:

$$
T_P \le \frac{T_1 - T_\infty}{P} + T_\infty.
$$

*Proof sketch:* Partition every time step of a greedy execution into *complete steps* (all $P$ cores busy) and *incomplete steps* (fewer than $P$ cores busy). Every incomplete step executes **all** currently ready tasks, shortening the remaining longest path in the DAG by at least $1$, so there are at most $T_\infty$ incomplete steps (each doing at least $1$ unit of work, totaling $\ge T_\infty$ work). The remaining at most $T_1 - T_\infty$ work runs across complete steps at rate $P$ per step, giving at most $(T_1 - T_\infty) / P$ complete steps! Adding both counts proves $T_P \le (T_1 - T_\infty)/P + T_\infty$—showing linear near-optimal speedup whenever $P \ll \bar{P} = T_1 / T_\infty$, and inevitable diminishing returns once $P$ approaches or exceeds $\bar{P}$!

## Derivation: Amdahl's Law, Gustafson's Law, Blelloch scan, and concurrency invariants

### 1. Strong scaling (Amdahl's Law) versus weak scaling (Gustafson's Law)

- **Amdahl's Law (strong scaling — fixed problem size):** Suppose a fixed scientific job spends serial fraction $(1 - f)$ in unparallelizable setup/synchronization and parallelizable fraction $f \in (0, 1)$ scaling perfectly across $P$ cores. Runtime drops from $1$ to $(1 - f) + f / P$, yielding speedup:

$$
S_{\mathrm{Amdahl}}(P) = \frac{1}{(1 - f) + f / P} = \frac{P}{P(1 - f) + f} \le \frac{1}{1 - f}.
$$

Even with $P = 1{,}000$ cores, a $20\%$ serial bottleneck ($f = 0.80$) caps speedup permanently below $5.0\times$!

- **Gustafson's Law (weak scaling — fixed wall-clock budget, problem scales with $P$):** In scientific simulations (larger 3D fluid grids or higher-resolution omics cohorts), researchers use extra cores to solve a **$P$-times larger parallel workload** in the *same* wall-clock time! If serial fraction $s$ stays fixed while parallel work scales linearly with $P$ ($1 - s$ per core), equivalent serial time is $s + P(1 - s)$, yielding scaled speedup:

$$
S_{\mathrm{Gustafson}}(P) = s + P(1 - s) = P - s(P - 1).
$$

Unlike Amdahl's flat asymptote, Gustafson scaled speedup grows linearly with slope $(1 - s)$ as problem size expands with hardware capacity!

### 2. Work-efficient Blelloch parallel prefix-sum (scan)

Prefix sums ($y_i = \sum_{j=0}^{i-1} x_j$) look inherently sequential ($y_i = y_{i-1} + x_{i-1}$), yet power parallel stream compaction, radix sort, and sparse CSR construction. **Blelloch's work-efficient scan** runs two balanced binary-tree sweeps over $n = 2^k$ elements:
1. **Up-sweep (reduce) phase:** Builds pairwise sums up a binary tree of height $\log_2 n$ in $\log_2 n$ parallel steps and $n - 1$ additions.
2. **Down-sweep phase:** Sets the root to $0$ and propagates exclusive prefix sums back down the tree in $\log_2 n$ parallel steps and $n - 1$ additions.

Total work stays strictly linear ($T_1 = \Theta(n)$ — work-efficient!), while total critical-path span collapses exponentially to **$T_\infty = 2 \log_2 n$** parallel steps, unlocking massive parallelism $\bar{P} = \Theta(n / \log n)$!

### 3. Lock-free CAS/ABA hazards, false sharing, and deterministic FP reductions

Correct concurrent scientific code must defeat three subtle hardware and memory-model traps:

- **False sharing across 64-byte cache lines:** Even when Thread 0 writes exclusively to `counts[0]` and Thread 1 writes exclusively to `counts[1]` (zero logical data race!), both 8-byte integers sit inside the **exact same 64-byte cache line**. Under MESI cache coherence, every write invalidates the other core's copy, bouncing the line back and forth across cores and turning parallel code $3\times$–$10\times$ slower than serial code! Padding per-thread accumulators to `alignas(64)` eliminates false sharing completely.
- **Lock-free Compare-And-Swap (CAS) and the ABA problem:** Atomic `CAS(&head, expected, new_val)` checks only bit-equality of the pointer address `head`. If Thread 1 reads `head = A` (with `A->next = B`), pauses while Thread 2 pops `A` and `B`, frees `A`, allocates a brand-new node recycled at the exact same address `A` (now pointing to `C`), and pushes `A` back, then Thread 1's `CAS(&head, A, B)` succeeds erroneously—corrupting the lock-free stack with freed pointer `B`! Tagged version counters (double-wide CAS storing `(pointer, generation_tag)`), **hazard pointers**, or **epoch-based reclamation** defeat ABA.
- **Floating-point non-associativity & deterministic reductions:** Because IEEE-754 floating-point addition is **non-associative** ($(a + b) + c \neq a + (b + c)$ due to rounding), atomic or dynamic work-stealing reductions accumulate values in race-dependent thread-arrival orders—producing different bit outputs on every run! Enforcing a **fixed deterministic binary reduction tree** (indexed by input position, independent of thread scheduling) guarantees bit-for-bit reproducibility across arbitrary core counts!

## Fully worked example

Evaluate five benchmark concurrency and parallel-scaling calculations matching our Module 12 practice bank:

1. **Brent's greedy-scheduler makespan bound ($T_1 = 96.0\ \mathrm{ms}$, $T_\infty = 16.0\ \mathrm{ms}$, $P = 8$ cores):**
   $$
   T_8 \le \frac{96.0 - 16.0}{8} + 16.0 = 10.0 + 16.0 = 26.0\ \mathrm{ms}.
   $$
   (For $T_1 = 120.0\ \mathrm{ms}$, $T_\infty = 12.0\ \mathrm{ms}$, and $P = 9$ cores, $T_9 \le 108.0 / 9 + 12.0 = 24.0\ \mathrm{ms}$.)

2. **Amdahl's Law speedup ($f = 0.800$, $P = 16$ cores):**
   $$
   S_{\mathrm{Amdahl}}(16) = \frac{1}{0.200 + 0.800 / 16} = \frac{1}{0.200 + 0.050} = \frac{1}{0.250} = 4.00\text{-fold}.
   $$
   (Symbolically, $S(P) = P / (P(1 - f) + f) = 1 / ((1 - f) + f / P)$.)

3. **Gustafson's weak-scaling speedup ($s = 0.050$, $P = 20$ cores):**
   $$
   S_{\mathrm{Gustafson}}(20) = 20 - 0.050(20 - 1) = 20 - 0.950 = 19.05\text{-fold}.
   $$

4. **Blelloch parallel prefix-sum span ($n = 1024$ elements):**
   With $\log_2(1024) = 10$:
   $$
   T_\infty = 2 \log_2(1024) = 20.0\text{ parallel steps}.
   $$

5. **Maximum asymptotic parallelism ($T_1 = 96.0\ \mathrm{ms}$, $T_\infty = 16.0\ \mathrm{ms}$):**
   $$
   \bar{P} = \frac{96.0}{16.0} = 6.00.
   $$

## Regimes and model breakdown

Three practical limits sit outside idealized work–span DAG bounds:

- **Memory bandwidth saturation across cores:** Adding 16 cores to a memory-bound kernel ($I < I^*$, Module 11) saturates shared DRAM channels by core 4, flattening speedup far below Brent's compute-only bound!
- **Weak memory ordering (ARM/RISC-V vs. x86 TSO):** Lock-free algorithms written without explicit `acquire`/`release` memory barriers can appear bug-free on x86-64 yet silently reorder loads/stores and corrupt state on ARM64 Apple Silicon or embedded laboratory SBCs.
- **Heisenbugs & non-safety-critical scope:** Data races often fire on $< 2\%$ of schedules (analyzed quantitatively in Module 17); this lesson teaches foundational concurrency invariants and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification.

All parallel schedules, synthetic timings, and worked examples in this lesson belong to an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, non-safety-critical, and confer NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 assurance and no academic credit.
