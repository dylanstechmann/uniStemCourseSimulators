# Deadlock Coffman Conditions, Resource-Allocation Graphs, Lock Ordering & Livelock Triage

## Learning aims

Synchronization locks prevent data races, yet acquiring multiple locks carelessly introduces an equally lethal failure mode: **deadlock**, where a set of threads permanently blocks waiting for resources held by other members of the same set. Even worse, naive attempts to avoid deadlock by spinning on non-blocking `trylock()` retries can trigger **livelock**, where threads remain actively runnable—burning 100% CPU—yet make zero forward progress.

In this module you will formalize the four **Coffman necessary conditions** for deadlock, distinguish cycle necessity versus sufficiency in single-instance versus multi-instance **Resource-Allocation Graphs (RAGs)**, execute **Banker's algorithm** safe-state checks, design **global lock-ordering hierarchies** that eliminate circular wait mathematically, calculate **randomized backoff collision probabilities** for livelock triage, and evaluate why timeouts are recovery detectors rather than preventive guarantees.

## Coffman conditions and Resource-Allocation Graphs

A system can enter deadlock if and only if all four **Coffman conditions** hold simultaneously:

1. **Mutual Exclusion:** At least one resource is held in a non-shareable mode (only one thread may hold a mutex or hardware bus at a time).
2. **Hold and Wait:** A thread holds at least one allocated resource while blocking to acquire additional resources currently held by other threads.
3. **No Preemption:** Held resources cannot be forcibly revoked by the OS; they are released only voluntarily by the holding thread.
4. **Circular Wait:** There exists a closed cycle of waiting threads $T_0 \to T_1 \to \dots \to T_{m-1} \to T_0$ such that each $T_i$ waits for a resource held by $T_{(i+1) \bmod m}$.

We model resource ownership using a bipartite directed **Resource-Allocation Graph (RAG)** containing thread vertices and resource vertices, with request edges $T_i \to R_j$ and assignment edges $R_j \to T_i$:

- **Single-instance resources (standard mutexes):** A directed cycle in the RAG is **both necessary and sufficient** for deadlock.
- **Multi-instance resources (counting semaphores, identical bus channels, DMA streams):** A directed cycle is **necessary, but NOT sufficient** for deadlock! An external thread outside the cycle may hold another instance of a resource class in the cycle, finish its work, release that instance, and dissolve the wait chain.

## Derivation: lock-ordering combinatorics, Banker's safety, and livelock backoff

### 1. Pairwise AB–BA deadlock exposure and global lock ordering

Given $k$ distinct mutexes $L_1, L_2, \dots, L_k$ in a subsystem, any unordered pair $\{L_a, L_b\}$ can form a two-thread AB–BA deadlock if Thread 1 acquires $L_a$ then $L_b$ while Thread 2 acquires $L_b$ then $L_a$. The number of distinct unordered lock pairs grows quadratically as:

$$
N_{\mathrm{pairs}}(k) = \binom{k}{2} = \frac{k\,(k - 1)}{2}.
$$

Enforcing a **strict global lock hierarchy** assigns every mutex a unique rank $\mathrm{id}(L)$ and mandates that any thread holding lock $L_a$ may only acquire lock $L_b$ if $\mathrm{id}(L_a) < \mathrm{id}(L_b)$. Proof that Circular Wait becomes impossible: any cycle $T_0 \to L_{i_1} \to T_1 \to \dots \to L_{i_m} \to T_0$ would imply $\mathrm{id}(L_{i_1}) < \mathrm{id}(L_{i_2}) < \dots < \mathrm{id}(L_{i_m}) < \mathrm{id}(L_{i_1})$, a contradiction!

### 2. Banker's safe-state vector check

For multi-instance resources where threads declare maximum resource claims $C_i$ in advance, Dijkstra's **Banker's algorithm** tracks total system inventory $\mathbf{E}$, per-thread current allocation $\mathbf{A}_i$, available vector $\mathbf{V} = \mathbf{E} - \sum_i \mathbf{A}_i$, and remaining need $\mathbf{N}_i = \mathbf{C}_i - \mathbf{A}_i$. A state is **safe** if there exists a completion sequence in which every thread $T_i$ satisfies $\mathbf{N}_i \le \mathbf{V}_{\mathrm{work}}$ componentwise; when $T_i$ finishes, it releases its allocation back into the work pool:

$$
\mathbf{V}_{\mathrm{work}}' = \mathbf{V}_{\mathrm{work}} + \mathbf{A}_i.
$$

If granting a request would move the system into an unsafe state (no valid completion sequence exists), Banker's algorithm defers the request even though sufficient resources are momentarily free.

### 3. Livelock backoff collision probability and timeout cost

Suppose two threads attempt to avoid hold-and-wait by acquiring $L_1$, calling non-blocking `trylock(L_2)`, and releasing $L_1$ upon failure before retrying. If both threads retry immediately in lockstep, they enter **symmetric livelock** indefinitely. Breaking symmetry requires **randomized exponential backoff**: if two colliding threads each pick uniformly and independently from $W$ discrete backoff slots, the probability that both select the same slot and collide again on the next attempt is:

$$
P_{\mathrm{coll}}(W) = \frac{1}{W}.
$$

Doubling $W$ on each collision drives repeated-collision probability exponentially toward zero, although unlike strict lock ordering it yields probabilistic rather than deterministic worst-case latency. Similarly, relying on lock timeouts $T_{\mathrm{to}}$ inside a control loop of period $T_{\mathrm{ctrl}}$ cannot prevent missed control deadlines; the number of lost control frames before timeout recovery even begins is:

$$
N_{\mathrm{missed}} = \frac{T_{\mathrm{to}}}{T_{\mathrm{ctrl}}}.
$$

## Fully worked example

Verify four deadlock and livelock calculations matching Module 6 practice items:

1. **Banker's algorithm safe-state release:**
   Total resources $\mathbf{E} = (10, 8, 6)$, total allocated $\sum \mathbf{A} = (7, 5, 4)$ gives available vector $\mathbf{V} = (3, 3, 2)$. Thread $T_1$ holds $\mathbf{A}_1 = (2, 1, 1)$ with max claim $\mathbf{C}_1 = (5, 4, 3)$, so remaining need $\mathbf{N}_1 = (3, 3, 2) \le \mathbf{V}$. Once $T_1$ finishes and releases $\mathbf{A}_1$, available Resource 0 updates to:
   $$
   V_0' = 3 + 2 = 5.0\ \mathrm{units}.
   $$
   (With $\mathbf{E} = (12, 9, 7)$, $\sum \mathbf{A} = (8, 6, 5) \implies \mathbf{V} = (4, 3, 2)$, and $T_1$ holding $(3, 2, 1)$, releasing $T_1$ updates $V_0' = 4 + 3 = 7.0\ \mathrm{units}$.)

2. **Unordered pairwise AB–BA exposure:**
   For $k = 5$ distinct subsystem mutexes without a global lock hierarchy:
   $$
   N_{\mathrm{pairs}}(5) = \frac{5 \times 4}{2} = 10.0\ \mathrm{pairs}.
   $$

3. **Randomized backoff collision probability:**
   Two contending workers independently pick one of $W = 8$ discrete backoff slots:
   $$
   P_{\mathrm{coll}}(8) = \frac{1}{8} \times 100\% = 12.5\%.
   $$

4. **Missed control frames during deadlock timeout:**
   With deadlock timeout $T_{\mathrm{to}} = 50.0\ \mathrm{ms}$ on a $T_{\mathrm{ctrl}} = 5.00\ \mathrm{ms}$ control loop:
   $$
   N_{\mathrm{missed}} = \frac{50.0}{5.00} = 10.0\ \mathrm{control\ cycles}.
   $$

## Regimes, failure modes, and model limitations

- **Dynamic lock-order inversions across callbacks:** Global lock hierarchies are easy to audit within one file, yet frequently break when a library invokes a user-supplied callback while holding an internal mutex. Runtime lock-order validators (such as Linux `lockdep` or ThreadSanitizer lock-inversion checks) build the dynamic lock-acquisition graph during testing to catch latent AB–BA cycles before they ever hang in the field.
- **Banker's algorithm assumptions:** Banker's algorithm requires static resource counts and known a priori maximum claims per thread, making it impractical for dynamic general-purpose OS kernels—though still useful for fixed-resource laboratory equipment brokers.
- **Starvation without deadlock:** Even a deadlock-free system can suffer **starvation** when an unfair spinlock or high-rate high-priority stream perpetually denies a lower-priority thread access to a resource.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
