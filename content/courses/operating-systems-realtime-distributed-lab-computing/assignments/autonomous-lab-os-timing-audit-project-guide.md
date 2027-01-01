# Integrative Autonomous Lab Operating System & Real-Time Timing Budget Audit

## Learning aims

Across Modules 1 through 15 you analyzed every layer of a modern laboratory computing stack in isolation: hardware privilege rings and syscalls, multi-level virtual memory and `mlockall`, POSIX threads and lock-free SPSC rings, deadlock hierarchies, RMS/EDF scheduling, IPCP blocking budgets, DMA/ISR jitter, crash-consistent WAL storage, zero-copy IPC and CAN-FD buses, PTP clocks, Raft quorums, and hardware watchdogs. In a physical autonomous laboratory, **every one of those layers couples into a single end-to-end timing and safety envelope**: a single missing `mlockall` call or synchronous `fsync()` buried inside a control thread can cascade across the entire pipeline and blow past a $5.00\ \mathrm{ms}$ actuation deadline.

In this capstone synthesis module you will assemble a **five-stage end-to-end autonomous-lab timing budget**, quantify **deadline slack margins**, perform **coupled perturbation audits** (memory-pinning removal, blocking `fsync()` tail injection, and Raft leader failover intervals), diagnose architectural bottlenecks separating hard real-time local loops from soft real-time distributed consensus, and consolidate non-operational, non-safety-critical engineering scope boundaries.

## Five-stage coupled autonomous-lab OS architecture

Consider a synthetic autonomous liquid-handling and optical-feedback workstation operating on a hard real-time control period $T_{\mathrm{ctrl}} = 5.00\ \mathrm{ms}$ ($200\ \mathrm{Hz}$), partitioned cleanly into three temporal isolation domains:

1. **Hard real-time local control domain (isolated CPU core + `mlockall` + `SCHED_FIFO` + local hardware watchdog):**
   Executes DMA sensor acquisition, fixed-priority control computation with IPCP blocking bounds, CAN-FD actuator actuation, and lock-free SPSC telemetry publishing—with **zero** dynamic heap allocation, **zero** page faults, **zero** disk `fsync()`, and **zero** blocking network RPCs.
2. **Asynchronous persistence domain (non-RT logger thread + WAL group commit):**
   Drains the SPSC ring buffer into 8- or 16-record group-committed WAL transactions on PLP-backed NVMe storage, absorbing $0.48\ \mathrm{ms}$ mean and $4.20\ \mathrm{ms}$ p99.9 flash stalls completely off the control core.
3. **Distributed fleet coordination domain (5-node Raft cluster + PTP grandmaster + monotonic fencing epochs):**
   Coordinates multi-workstation experiment recipes, tolerates $f = 2$ crashes, and issues monotonic fencing tokens—while local MCUs maintain autonomous safe-state control throughout $150\ \mathrm{ms}$ Raft leader failovers.

## Derivation: end-to-end latency chains, slack margins, and coupled failure cascades

### 1. Additive worst-case end-to-end pipeline latency

Summing worst-case bounded latency across the five deterministic stages inside one $5.00\ \mathrm{ms}$ control cycle gives:

$$
T_{\mathrm{e2e}} = t_{\mathrm{IRQ/DMA}} + R_{\mathrm{ctrl}} + t_{\mathrm{CAN\text{-}FD}} + t_{\mathrm{SPSC}} + \varepsilon_{\mathrm{PTP}},
$$

where $t_{\mathrm{IRQ/DMA}}$ is worst-case DMA completion and ISR wakeup latency (Module 10), $R_{\mathrm{ctrl}}$ is blocking-aware exact WCRT from Joseph–Pandya RTA under IPCP (Modules 7 & 9), $t_{\mathrm{CAN\text{-}FD}}$ is CAN-FD command/ack round-trip bus latency (Module 12), $t_{\mathrm{SPSC}}$ is cache-line-padded SPSC enqueue time (Module 5), and $\varepsilon_{\mathrm{PTP}}$ is residual PTP timestamp alignment error (Module 13).

Relative to hard deadline $D_{\mathrm{ctrl}} = 5.00\ \mathrm{ms}$, the **percentage timing slack margin** is:

$$
M_{\mathrm{slack}} = \frac{D_{\mathrm{ctrl}} - T_{\mathrm{e2e}}}{D_{\mathrm{ctrl}}} \times 100\%.
$$

Maintaining positive slack ($M_{\mathrm{slack}} \ge 15\%$–$25\%$) absorbs unmodeled microarchitectural perturbations such as thermal clock scaling or DMA DRAM-controller contention.

### 2. Coupled failure cascades: unpinned memory & blocking I/O injection

Watch how quickly violating a single OS invariant destroys the entire end-to-end budget:

- **Perturbation A — Dropping `mlockall`:** A single major NVMe swap-in page fault ($t_{\mathrm{pf}} = 1.85\ \mathrm{ms}$) during the $3.75\ \mathrm{ms}$ baseline pipeline drives latency to:
  $$
  T_{\mathrm{unpinned}} = T_{\mathrm{e2e}} + t_{\mathrm{pf}} = 3.75 + 1.85 = 5.60\ \mathrm{ms} > 5.00\ \mathrm{ms},
  $$
  converting $25.0\%$ slack into a $0.60\ \mathrm{ms}$ hard deadline miss!
- **Perturbation B — Synchronous `fsync()` inside the control thread (Candidate Node B):** Even if average NVMe WAL commit latency looks harmless ($0.48\ \mathrm{ms}$), the p99.9 garbage-collection tail ($t_{\mathrm{fsync,p99.9}} = 4.20\ \mathrm{ms}$) pushes worst-case cycle latency to:
  $$
  T_{\mathrm{NodeB,p99.9}} = 3.75 + 4.20 = 7.95\ \mathrm{ms} > 5.00\ \mathrm{ms},
  $$
  breaching the deadline by nearly $60\%$!
- **Perturbation C — Raft cluster failover window:** A leader crash triggers election timeout $T_{\mathrm{elec}} = 150.0\ \mathrm{ms}$, quorum commit $t_{\mathrm{quorum}} = 1.50\ \mathrm{ms}$, and fencing-token handoff $t_{\mathrm{fence}} = 3.50\ \mathrm{ms}$, totaling $T_{\mathrm{failover}} = 155.0\ \mathrm{ms}$. Dividing by the $T_{\mathrm{ctrl}} = 5.00\ \mathrm{ms}$ supervisory loop period reveals how many local control cycles must run safely without cluster guidance:
  $$
  N_{\mathrm{hold}} = \frac{T_{\mathrm{failover}}}{T_{\mathrm{ctrl}}}.
  $$

If the hard real-time control loop had waited synchronously on Raft heartbeats, it would have dropped 31 consecutive actuator updates and tripped the hardware watchdog!

## Fully worked example

Verify five integrative timing-budget audit calculations matching Module 16 practice items:

1. **Baseline five-stage end-to-end latency (Node A):**
   With $t_{\mathrm{IRQ/DMA}} = 0.040\ \mathrm{ms}$, $R_{\mathrm{ctrl}} = 3.20\ \mathrm{ms}$, $t_{\mathrm{CAN\text{-}FD}} = 0.460\ \mathrm{ms}$, $t_{\mathrm{SPSC}} = 0.020\ \mathrm{ms}$, and $\varepsilon_{\mathrm{PTP}} = 0.030\ \mathrm{ms}$:
   $$
   T_{\mathrm{e2e}} = 0.040 + 3.20 + 0.460 + 0.020 + 0.030 = 3.75\ \mathrm{ms}.
   $$
   (In the higher-load variant with $0.050 + 3.80 + 0.500 + 0.020 + 0.030$, total latency rises to $4.40\ \mathrm{ms}$.)

2. **Deadline slack margin:**
   Against $D_{\mathrm{ctrl}} = 5.00\ \mathrm{ms}$:
   $$
   M_{\mathrm{slack,base}} = \frac{5.00 - 3.75}{5.00} \times 100\% = 25.0\%, \qquad M_{\mathrm{slack,high}} = \frac{5.00 - 4.40}{5.00} \times 100\% = 12.0\%.
   $$

3. **Unpinned page-fault breach:**
   Injecting a single $1.85\ \mathrm{ms}$ major page fault into Node A's $3.75\ \mathrm{ms}$ cycle yields:
   $$
   T_{\mathrm{unpinned}} = 3.75 + 1.85 = 5.60\ \mathrm{ms} > 5.00\ \mathrm{ms}.
   $$

4. **Control cycles elapsed during Raft leader failover:**
   During $T_{\mathrm{failover}} = 150.0 + 1.50 + 3.50 = 155.0\ \mathrm{ms}$ on a $5.00\ \mathrm{ms}$ loop:
   $$
   N_{\mathrm{hold}} = \frac{155.0}{5.00} = 31.0\ \mathrm{intervals}.
   $$

5. **Candidate Node B synchronous `fsync()` p99.9 audit:**
   Adding a $4.20\ \mathrm{ms}$ p99.9 flash flush stall inside the control loop inflates Node B latency to:
   $$
   T_{\mathrm{NodeB,p99.9}} = 3.75 + 4.20 = 7.95\ \mathrm{ms},
   $$
   demonstrating why mean latency ($3.75 + 0.48 = 4.23\ \mathrm{ms} < 5.00\ \mathrm{ms}$) is fatally misleading in real-time design and why decoupling storage/consensus via SPSC queues is non-negotiable.

## Regimes, failure modes, and model limitations

- **Linear addition ignores correlated resource contention:** Summing per-stage worst-case bounds is conservative when stages run sequentially on dedicated resources, yet can still be *optimistic* if two supposedly separate cores thrash a shared last-level L3 cache or DRAM memory controller simultaneously.
- **Mean-case metrics hide tail catastrophes:** Average latency, average throughput, and average CPU utilization never prove real-time compliance; p99.99 empirical histograms plus formal static WCET and RTA bounds are required to expose rare hardware/OS stalls.
- **Strict educational and non-safety-critical boundary:** This entire course package belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. Every timing ledger, CSV dataset, and audit scenario is strictly `synthetic-original`, `unreviewed`, `formative-only`, and **non-operational**: it provides **NO DO-178C** airborne software assurance, **NO IEC 62304** medical-device software compliance, **NO ISO 26262** automotive functional safety, **NO IEC 61508** SIL certification, **NO** authorization for production autonomous-lab, clinical, or industrial control deployment, **no** academic credit, and **no** HR credentialing.
