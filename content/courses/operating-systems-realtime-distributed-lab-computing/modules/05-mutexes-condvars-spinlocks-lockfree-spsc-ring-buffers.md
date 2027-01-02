# Mutual Exclusion, Condition Variables, Spinlocks & Lock-Free Single-Producer/Single-Consumer Ring Buffers

## Learning aims

Once sibling threads share a process address space—or an interrupt service routine (ISR) exchanges sensor readings with a control thread—unsynchronized reads and writes produce **data races**, torn multi-word structs, and subtle non-deterministic state corruption. Operating systems and modern CPUs provide a spectrum of synchronization mechanisms ranging from blocking **sleep mutexes** and **condition variables** down to busy-waiting **spinlocks** and wait-free **Single-Producer/Single-Consumer (SPSC) ring buffers**.

In this module you will analyze atomic Read-Modify-Write primitives (`TAS`, `CAS`), derive the exact **spinlock versus sleep-mutex crossover threshold**, explain why POSIX **Mesa condition variables** require `while` loops rather than `if` checks, size **lock-free SPSC ring buffers** for bursty sensor streams with power-of-two capacity and backlog drain dynamics, and apply **acquire-release memory ordering** plus **64-byte cache-line padding** to eliminate multi-core false sharing.

## Blocking mutexes, condition variables, and spinlocks

Mutual exclusion requires that at most one thread execute inside a **critical section** modifying shared state at any instant. Hardware provides atomic instructions—such as Test-and-Set (`TAS`), Fetch-and-Add, or Compare-and-Swap (`CAS`)—that execute indivisibly across CPU cores by locking the relevant cache line in the hardware coherency protocol (MESI/MOESI).

On top of hardware atomics, operating systems build two locking strategies:

- **Spinlock:** A contending thread repeatedly polls the lock word in a tight loop until the holder releases it. Spinlocks avoid kernel sleep/wake overhead and are legal inside interrupt handlers (where sleeping is impossible), but on a **single-core CPU** spinning while a preempted lower-priority thread holds the lock causes immediate deadlock unless preemption/interrupts are disabled around the critical section.
- **Sleep mutex (blocking lock):** A contending thread transitions to the `BLOCKED` state and yields the CPU via the kernel scheduler (for example, Linux `futex`), waking only when the holder unlocks. Sleep mutexes conserve CPU cycles during long waits but pay two context switches (sleep + wake) on contention.

When a thread must wait for a logical state predicate (such as "queue is non-empty"), polling wastes CPU and holding a mutex while sleeping causes deadlock. **Condition variables** (`pthread_cond_wait`) atomically release the associated mutex and suspend the caller, re-acquiring the mutex before returning. Because POSIX implements **Mesa semantics** (the signaled thread becomes runnable rather than running instantaneously, and spurious OS wakeups are permitted), another thread can steal the condition before the woken thread re-acquires the lock. Correct code therefore **always** tests the predicate inside a `while (!predicate)` loop—never an `if` statement.

## Derivation: spinlock crossover, SPSC ring sizing, drain times, and cache-line padding

### 1. Spinlock versus sleep-mutex break-even hold time

Suppose blocking and subsequently waking a thread on a sleep mutex incurs one-way context-switch latency $t_{\mathrm{sw}}$ each direction, for a total round-trip penalty $2\,t_{\mathrm{sw}}$. A spinlock consumes CPU cycles equal to the remaining hold time $t_{\mathrm{hold}}$ of the current lock owner. On a multi-core processor, spinning outperforms blocking whenever the expected wait stays below the round-trip switch cost:

$$
t_{\mathrm{hold,crit}} = 2\,t_{\mathrm{sw}}.
$$

Adaptive mutexes combine both worlds: they spin briefly for a bounded fraction of $2\,t_{\mathrm{sw}}$ (only while the lock owner is actively running on another core) and fall back to kernel blocking if the lock does not clear.

### 2. Wait-free SPSC ring buffer sizing and backlog draining

For the ubiquitous laboratory pattern of one producer (such as an ADC ISR or camera grabber) feeding one consumer (such as a control filter or disk logger), a bounded **Single-Producer/Single-Consumer (SPSC) circular ring buffer** requires **zero mutexes and zero atomic CAS loops**! Only the producer ever writes `head`, and only the consumer ever writes `tail`. Using classic one-empty-slot full detection `(head + 1) & (N - 1) == tail`, a power-of-two array of $N = 2^k$ slots holds at most $N - 1$ live frames.

During a worst-case consumer blackout of duration $T_b$ (for example, while the consumer is preempted) with producer arrival rate $f_p$, the incoming burst deposits $B = f_p\,T_b$ frames. Avoiding overrun requires $N - 1 \ge B$, so the minimum power-of-two ring capacity is:

$$
N_{\min} = 2^{\lceil \log_2(B + 1) \rceil}.
$$

Once the consumer resumes at steady consumption rate $f_c > f_{p,\mathrm{steady}}$ while new samples continue arriving at $f_{p,\mathrm{steady}}$, the net backlog drain rate is $f_c - f_{p,\mathrm{steady}}$, and the time required to drain a queued burst of $B$ frames is:

$$
T_{\mathrm{drain}} = \frac{B}{f_c - f_{p,\mathrm{steady}}}.
$$

### 3. Acquire-release memory ordering and false-sharing elimination

Modern compilers and out-of-order CPUs (especially ARM and RISC-V weak memory models) freely reorder independent loads and stores. In a lock-free SPSC ring, if the CPU made the updated `head` index visible to the consumer *before* the payload bytes written into `buf[head]` reached memory, the consumer would read stale or half-written sensor telemetry! Correctness demands **release-acquire synchronization**:

1. **Producer:** Write payload to `buf[h]`, then execute `head.store(next_h, memory_order_release)`.
2. **Consumer:** Execute `h = head.load(memory_order_acquire)`, then read payload from `buf[t]`, then `tail.store(next_t, memory_order_release)`.

The `release` store guarantees all prior payload writes happen-before the matching `acquire` load on the consumer core. Equally critical for performance: if 8-byte `head` and 8-byte `tail` sit side by side inside the same 64-byte L1 cache line, every producer update invalidates the consumer's cache line and vice versa (**false sharing**). Aligning `head` and `tail` onto separate 64-byte cache lines (`alignas(64)`) increases metadata size from $16$ bytes to $128$ bytes while routinely cutting per-transfer latency by $5\times$–$10\times$.

## Fully worked example

Verify five concurrency and SPSC ring calculations matching Module 5 practice items:

1. **Spinlock vs. sleep-mutex break-even hold time:**
   With one-way context switch $t_{\mathrm{sw}} = 14.0\ \mu\mathrm{s}$, the two-way sleep-wake break-even threshold is:
   $$
   t_{\mathrm{hold,crit}} = 2 \times 14.0 = 28.0\ \mu\mathrm{s}.
   $$
   (At faster $t_{\mathrm{sw}} = 9.50\ \mu\mathrm{s}$, break-even drops to $2 \times 9.50 = 19.0\ \mu\mathrm{s}$.)

2. **Power-of-two SPSC ring buffer capacity:**
   A sensor ISR produces at $f_p = 20{,}000\ \mathrm{Hz}$ during a $T_b = 12.0\ \mathrm{ms}$ ($0.012\ \mathrm{s}$) consumer blackout:
   $$
   B = 20{,}000 \times 0.012 = 240\ \mathrm{samples}.
   $$
   Adding 1 sentinel slot needs $241$ slots; rounding up to the next power of two gives:
   $$
   N_{\min} = 2^{\lceil \log_2(241) \rceil} = 2^8 = 256.0\ \mathrm{slots}.
   $$

3. **SPSC backlog drain time:**
   Draining $B = 240$ queued frames while producer runs at $f_{p,\mathrm{steady}} = 4.00\ \mathrm{kHz}$ and consumer drains at $f_c = 16.0\ \mathrm{kHz}$ (net drain $12.0\ \mathrm{kHz} = 12.0\ \mathrm{frames/ms}$):
   $$
   T_{\mathrm{drain}} = \frac{240}{16.0 - 4.00} = \frac{240}{12.0} = 20.0\ \mathrm{ms}.
   $$

4. **Cache-line padding size for `head` and `tail`:**
   Placing 8-byte `head` on one 64-byte cache line and 8-byte `tail` on a distinct 64-byte cache line reserves:
   $$
   S_{\mathrm{padded}} = 2 \times 64 = 128.0\ \mathrm{bytes}.
   $$

5. **False-sharing elimination speedup audit:**
   Eliminating MESI ping-pong reduces mean per-transfer time from $0.240\ \mu\mathrm{s}$ (unpadded) to $0.030\ \mu\mathrm{s}$ (padded acquire-release):
   $$
   S_{\mathrm{pad}} = \frac{0.240}{0.030} = 8.00\text{-fold}.
   $$

## Regimes, failure modes, and model limitations

- **SPSC does NOT generalize blindly to MPSC/MPMC:** Adding a second producer breaks the single-writer invariant on `head`, immediately corrupting slots unless upgraded to CAS-based reservation (which reintroduces contention and potential ABA hazards).
- **Overrun policy in hard real-time sensors:** When an SPSC ring fills completely because the downstream disk logger stalled, a real-time ISR must **never** spin waiting for the consumer; it must drop either the newest or oldest frame, increment an atomic drop counter, and preserve control-loop timing.
- **Relaxed atomics subtle bugs:** Replacing `acquire`/`release` with `memory_order_relaxed` on x86-64 often appears to work in desktop testing because x86 enforces Total Store Order (TSO), only to fail catastrophically when cross-compiled to weakly ordered ARM/RISC-V laboratory controllers.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
