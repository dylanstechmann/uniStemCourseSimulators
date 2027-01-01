# Processes, POSIX Threads, Stack Sizing & Cooperative vs Preemptive Concurrency

## Learning aims

Concurrent laboratory software must juggle dozens of simultaneous responsibilities: sampling ADCs, running closed-loop PID/MPC controllers, streaming microscopy images, logging telemetry, and serving remote operator status queries. Operating systems expose two core execution abstractions—**processes** and **threads**—and two fundamentally different scheduling disciplines—**cooperative** and **preemptive** concurrency. Picking the wrong abstraction or undersizing a thread stack leads to subtle, catastrophic failures such as silent stack corruption of an adjacent Thread Control Block (TCB) or a single synchronous file flush freezing an entire cooperative actuator reactor.

In this module you will contrast process isolation against POSIX thread sharing, compute resident RAM budgets and worst-case call-stack sizes (including nested interrupt frames and safety margins), analyze MMU/MPU **guard pages**, compare process versus thread creation latencies, and quantify worst-case wakeup delays under cooperative versus preemptive scheduling.

## Processes versus POSIX threads

A **process** is the operating system's unit of resource ownership and hardware fault isolation: it owns a private virtual address space (page table), file-descriptor table, signal dispositions, and security credentials. A **thread** (such as a POSIX `pthread` or RTOS task) is the unit of CPU execution inside a process:

- **Shared across sibling threads:** Code (`text`), static/global data (`data`/`bss`), dynamic heap, open file descriptors, and virtual memory mappings.
- **Private to each thread:** Architectural register file (including program counter and stack pointer), Thread-Local Storage (`TLS`), scheduling priority/affinity metadata in the Thread Control Block (TCB), and a dedicated **call stack**.

Because creating a thread (`pthread_create`) reuses the parent's existing page table and file table—allocating only a TCB and stack region—it runs an order of magnitude faster than `fork()`, and threads can exchange pointers in zero-copy shared memory without kernel IPC. The price of sharing an address space is **zero hardware fault containment between sibling threads**: a stray pointer or stack overflow in a telemetry parser can silently corrupt the control thread's setpoint globals.

## Derivation: stack sizing, guard pages, and cooperative blocking bounds

### 1. Worst-case call-stack budget

On desktop systems with huge virtual memory, threads default to multi-megabyte stacks (often 8 MiB on Linux) backed lazily by demand-zero pages. On embedded RTOS microcontrollers or memory-locked (`mlockall`) real-time controllers, every kilobyte of resident stack must be budgeted statically up front. Let $d_1, d_2, \dots, d_k$ denote the frame sizes (in bytes) along the deepest static call chain (accounting for compiler register spills and local buffers), let $d_{\mathrm{ISR}}$ denote the worst-case nested interrupt or signal frame pushed onto the thread stack (when no separate interrupt stack exists), and let $m_s$ be a multiplicative safety margin (for example, $25\%$). The required stack allocation is:

$$
S_{\mathrm{req}} = (1 + m_s)\left(\sum_{j=1}^{k} d_j + d_{\mathrm{ISR}}\right).
$$

Across $N$ memory-locked worker threads each assigned resident stack size $S_{\mathrm{thread}}$ plus a shared static TCB/control pool $M_{\mathrm{pool}}$, total resident stack RAM is:

$$
M_{\mathrm{res}} = N\,S_{\mathrm{thread}} + M_{\mathrm{pool}}.
$$

Note that on MMU-equipped hosts, placing one unmapped $4\ \mathrm{KiB}$ **guard page** immediately below each stack adds $4\ \mathrm{KiB}$ of *virtual* address span per thread while consuming **zero** physical DRAM frames; if a stack ever overflows, the very first store past the boundary triggers an immediate hardware page fault (`SIGSEGV`) instead of silently overwriting adjacent memory.

### 2. Thread high-water mark utilization

Empirical stack auditing initializes each thread stack with a known sentinel pattern (such as `0xA5A5A5A5`) at startup and scans upward after stress runs to find the deepest overwritten address $S_{\mathrm{peak}}$. Stack utilization is:

$$
u_{\mathrm{stack}} = \frac{S_{\mathrm{peak}}}{S_{\mathrm{alloc}}} \times 100\%.
$$

Real-time engineering checklists typically flag any thread exceeding $75\%$–$80\%$ high-water utilization, because empirical runs rarely align the deepest call chain with worst-case nested interrupts simultaneously.

### 3. Cooperative versus preemptive worst-case latency

In **cooperative concurrency** (coroutines, `async`/`await` event loops, non-preemptive fiber schedulers), a running task retains the CPU until it explicitly executes a `yield` or awaits non-blocking I/O. Context switches are cheap (pure user-space register saves, no kernel trap, no data races across non-yielding code sections). However, if $m$ cooperative tasks execute non-preemptive work slices $w_1, w_2, \dots, w_m$ in round-robin order, an urgent command arriving immediately after the worst-case burst begins can wait up to the entire sum of non-preemptive slices:

$$
W_{\mathrm{coop,max}} = \sum_{i=1}^{m} w_i.
$$

Worse, if any single coroutine accidentally invokes a blocking synchronous syscall (such as `fsync()`, DNS lookup, or a slow matrix factorization without yielding), **every** task on that executor freezes completely. **Preemptive concurrency** eliminates non-cooperative starvation by using hardware timer and device interrupts to suspend lower-priority threads immediately when a higher-priority task becomes ready—at the cost of explicit synchronization (mutexes, atomics, lock-free queues) covered in Modules 5 and 6.

## Fully worked example

Verify five process, thread, and stack-sizing calculations matching Module 4 practice items:

1. **Resident RAM budget for $N = 12$ pinned RTOS threads:**
   Each thread has $S_{\mathrm{thread}} = 24.0\ \mathrm{KiB}$ resident stack (guard page occupies virtual space only) plus $M_{\mathrm{pool}} = 16.0\ \mathrm{KiB}$ shared TCB pool:
   $$
   M_{\mathrm{res}} = 12 \times 24.0 + 16.0 = 288.0 + 16.0 = 304.0\ \mathrm{KiB}.
   $$
   (With $N = 16$ threads at $20.0\ \mathrm{KiB}$ stack and $32.0\ \mathrm{KiB}$ pool, $M_{\mathrm{res}} = 16 \times 20.0 + 32.0 = 352.0\ \mathrm{KiB}$.)

2. **Worst-case static call-stack allocation:**
   Six nested call frames consume $256 + 384 + 512 + 320 + 448 + 192 = 2112$ bytes; adding one $288$-byte nested ISR frame gives $2400$ bytes, and applying a $25.0\%$ safety margin yields:
   $$
   S_{\mathrm{req}} = 1.25 \times 2400 = 3000.0\ \mathrm{bytes}.
   $$

3. **Cooperative event-loop worst-case wait:**
   Five non-preemptive coroutines execute slices of $0.40, 0.60, 1.20, 0.80$, and $0.50\ \mathrm{ms}$:
   $$
   W_{\mathrm{coop,max}} = 0.40 + 0.60 + 1.20 + 0.80 + 0.50 = 3.50\ \mathrm{ms}.
   $$

4. **Thread versus process creation speedup:**
   With `fork()` taking $420\ \mu\mathrm{s}$ and `pthread_create()` taking $28.0\ \mu\mathrm{s}$:
   $$
   S_{\mathrm{spawn}} = \frac{420}{28.0} = 15.0\text{-fold}.
   $$

5. **Stack high-water utilization audit:**
   A telemetry thread allocated $8192$ bytes peaks at $6144$ bytes:
   $$
   u_{\mathrm{stack}} = \frac{6144}{8192} \times 100\% = 75.0\%.
   $$
   Without an active MPU/MMU guard page, any overrun beyond $8192$ bytes silently corrupts neighbor memory rather than faulting cleanly.

## Regimes, failure modes, and model limitations

- **Unbounded recursion and variable-length arrays (VLAs):** Static stack-usage analyzers (`-fstack-usage` / call-graph tools) cannot bound stack depth if firmware uses unbounded recursion, dynamic `alloca()`, or C99 variable-length arrays. Real-time coding guidelines therefore prohibit recursion and VLAs in deterministic threads.
- **Guard-page skipping:** A single $4\ \mathrm{KiB}$ guard page catches sequential stack growth, yet allocating a single $8\ \mathrm{KiB}$ local array on the stack can jump completely *over* the guard page into live heap memory unless compiler stack-probing (`-fstack-clash-protection`) touches every page step.
- **Hybrid multi-process + multi-thread lab architectures:** Autonomous laboratory software commonly splits untrusted high-level planners (Python/ML vision) into separate OS processes for memory fault containment while running low-level deterministic threads inside a dedicated memory-locked controller process.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
