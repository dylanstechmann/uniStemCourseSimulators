# Interrupt Latency, DMA Offload, Worst-Case Execution Time (WCET) & Jitter Decomposition

## Learning aims

Scheduling theory treats task execution time $C_i$ and release instant $r_i$ as crisp numbers, yet on physical microcontrollers and embedded Linux laboratory nodes both quantities are shaped by low-level hardware mechanics: interrupt masking sections inside the kernel, Direct Memory Access (DMA) bus contention, CPU instruction/data caches, branch predictors, and memory-controller refresh cycles. Measuring only average runtime on an unloaded bench routinely misses the worst-case execution path by $30\%$ to $300\%$.

In this module you will decompose **end-to-end interrupt-to-thread latency**, quantify CPU utilization savings from **scatter-gather DMA offload** versus Programmed I/O (PIO) interrupts, diagnose **DMA cache-coherency** bugs, compute **peak-to-peak control-loop jitter** and **static versus measured WCET pessimism margins**, and reconcile the synthetic hardware-in-the-loop dataset `labs/rtos-jitter-telemetry-synthetic.csv` comparing polling, unpinned IRQ, and DMA-pinned RTOS configurations.

## Interrupt latency anatomy and top-half / bottom-half splitting

When an external laboratory sensor (ADC conversion complete, encoder index pulse, or CAN-FD frame arrival) asserts a hardware IRQ pin, four sequential delays intervene before the real-time control thread executes its first instruction:

$$
t_{\mathrm{IRQ,tot}} = t_{\mathrm{mask}} + t_{\mathrm{hw}} + t_{\mathrm{isr}} + t_{\mathrm{wake}},
$$

where:
- $t_{\mathrm{mask}}$ is the longest interval during which the OS kernel disables hardware interrupts (`irq_disable` / `local_irq_save`) inside spinlocks or driver critical sections;
- $t_{\mathrm{hw}}$ is hardware interrupt-controller arbitration, pipeline drain, vector table lookup, and automatic register stacking;
- $t_{\mathrm{isr}}$ is execution time of the **top-half** Interrupt Service Routine (reading status registers, acknowledging the IRQ, and posting an event/ring slot);
- $t_{\mathrm{wake}}$ is RTOS scheduler context-switch wakeup of the **bottom-half** high-priority real-time thread.

Keeping $t_{\mathrm{mask}}$ and $t_{\mathrm{isr}}$ minimal is the single highest-leverage design rule in real-time firmware: never run floating-point filtering, dynamic allocation, or blocking I/O inside a top-half ISR. Defer heavy processing to a prioritized real-time thread (`PREEMPT_RT` threaded IRQs or FreeRTOS task notifications).

## Derivation: DMA CPU offload, jitter, WCET margins, and telemetry reconciliation

### 1. Programmed I/O (PIO) versus double-buffered DMA CPU utilization

Suppose an ADC or spectrometer samples continuously at rate $f_s$ (samples per second). Under **Programmed I/O (PIO)**, each individual sample triggers an interrupt costing $t_{\mathrm{PIO}}$ CPU seconds, burning processor fraction:

$$
U_{\mathrm{PIO}} = f_s\,t_{\mathrm{PIO}}.
$$

Under **double-buffered (ping-pong) DMA**, a hardware DMA controller copies $N_{\mathrm{blk}}$ samples autonomously into SRAM/DRAM without waking the CPU, firing a single completion interrupt at rate $f_s / N_{\mathrm{blk}}$ costing $t_{\mathrm{DMA}}$:

$$
U_{\mathrm{DMA}} = \frac{f_s}{N_{\mathrm{blk}}}\,t_{\mathrm{DMA}}.
$$

The CPU headroom reclaimed in percentage points is $\Delta U = 100(U_{\mathrm{PIO}} - U_{\mathrm{DMA}})$. However, DMA introduces a classic hardware bug on CPUs with non-coherent data caches (such as Cortex-M7 or embedded ARM SoCs): the DMA engine writes directly into main memory bypassing the CPU's L1 D-cache, so the CPU reads **stale cached bytes** unless the DMA buffer resides in non-cacheable memory or firmware explicitly invalidates the D-cache lines before reading!

### 2. Peak-to-peak jitter and WCET pessimism ratio

For a periodic control loop executing across $N$ cycles with observed actuation response times $R_1, R_2, \dots, R_N$, **peak-to-peak output jitter** is:

$$
J = R_{\max} - R_{\min}.
$$

In sampled-data feedback control, excessive jitter $J$ acts as variable transport delay that erodes phase margin and excites mechanical resonances. Meanwhile, **Worst-Case Execution Time (WCET)** analysis distinguishes:
- **Measured High-Water Mark ($C_{\mathrm{obs}}$):** Maximum runtime seen across $N$ empirical test runs—always a *lower bound* on true WCET because tests rarely hit the simultaneous worst-case control-flow branch and cold-cache eviction state.
- **Static Analytical WCET ($C_{\mathrm{static}}$):** Safe upper bound derived from the Control-Flow Graph (CFG) and abstract hardware cache/pipeline models, yielding an overestimation (pessimism) ratio:

$$
\rho_{\mathrm{WCET}} = \frac{C_{\mathrm{static}}}{C_{\mathrm{obs}}} \ge 1.
$$

Disabling L1 caches or locking critical code into deterministic Tightly Coupled Memory (TCM/SRAM) raises average runtime yet slashes jitter $J$ dramatically—illustrating why real-time firmware prizes *predictability* over peak average speed.

### 3. Reconciling `labs/rtos-jitter-telemetry-synthetic.csv`

Our synthetic benchmark dataset `labs/rtos-jitter-telemetry-synthetic.csv` records four replicate trials (`samples = 4`) across three firmware architectures (`polling_baseline`, `irq_unpinned`, and `dma_mlock_rt`), measuring wakeup latency (`latency_us`) and peak-to-peak jitter (`jitter_us`), with every row explicitly tagged `synthetic-original`:

- **`polling_baseline`** (`148.0, 152.0, 156.0, 144.0` $\mu\mathrm{s}$; jitter `62.0, 66.0, 64.0, 68.0` $\mu\mathrm{s}$): mean latency $= 150.0\ \mu\mathrm{s}$, mean jitter $= 65.0\ \mu\mathrm{s}$.
- **`irq_unpinned`** (`58.0, 62.0, 64.0, 56.0` $\mu\mathrm{s}$; jitter `26.0, 30.0, 28.0, 28.0` $\mu\mathrm{s}$): mean latency $= 60.0\ \mu\mathrm{s}$, mean jitter $= 28.0\ \mu\mathrm{s}$.
- **`dma_mlock_rt`** (`17.5, 18.5, 18.0, 18.0` $\mu\mathrm{s}$; jitter `3.6, 4.4, 4.0, 4.0` $\mu\mathrm{s}$): mean latency $= 18.0\ \mu\mathrm{s}$, mean jitter $= 4.0\ \mu\mathrm{s}$.

Combining DMA offload with `mlockall` memory pinning cuts mean latency $8.33$-fold and slashes jitter $16.25$-fold compared to the polling baseline.

## Fully worked example

Verify five interrupt, DMA, and WCET calculations matching Module 10 practice items:

1. **End-to-end interrupt latency budget:**
   With $t_{\mathrm{mask}} = 14.0\ \mu\mathrm{s}$, $t_{\mathrm{hw}} = 3.50\ \mu\mathrm{s}$, $t_{\mathrm{isr}} = 8.50\ \mu\mathrm{s}$, and $t_{\mathrm{wake}} = 6.00\ \mu\mathrm{s}$:
   $$
   t_{\mathrm{IRQ,tot}} = 14.0 + 3.50 + 8.50 + 6.00 = 32.0\ \mu\mathrm{s}.
   $$
   (With $t_{\mathrm{mask}} = 18.0$, $t_{\mathrm{hw}} = 4.00$, $t_{\mathrm{isr}} = 10.0$, and $t_{\mathrm{wake}} = 8.00\ \mu\mathrm{s}$, total latency is $40.0\ \mu\mathrm{s}$.)

2. **PIO versus double-buffered DMA CPU load reduction:**
   At $f_s = 50{,}000\ \mathrm{Hz}$, PIO ($t_{\mathrm{PIO}} = 4.00\ \mu\mathrm{s}$) burns $U_{\mathrm{PIO}} = 50{,}000 \times 4.00 \times 10^{-6} \times 100\% = 20.0\%$. DMA with $N_{\mathrm{blk}} = 50$ samples per IRQ ($1000\ \mathrm{IRQs/s}$) at $t_{\mathrm{DMA}} = 5.00\ \mu\mathrm{s}$ burns $U_{\mathrm{DMA}} = 1000 \times 5.00 \times 10^{-6} \times 100\% = 0.50\%$:
   $$
   \Delta U = 20.0 - 0.50 = 19.5\ \mathrm{pp}.
   $$

3. **Control-loop peak-to-peak jitter:**
   With $R_{\min} = 112\ \mu\mathrm{s}$ and $R_{\max} = 187\ \mu\mathrm{s}$:
   $$
   J = 187 - 112 = 75.0\ \mu\mathrm{s}.
   $$

4. **Static versus measured WCET pessimism factor:**
   Given $C_{\mathrm{obs}} = 1.60\ \mathrm{ms}$ and static bound $C_{\mathrm{static}} = 2.08\ \mathrm{ms}$:
   $$
   \rho_{\mathrm{WCET}} = \frac{2.08}{1.60} = 1.30\text{-fold}.
   $$

5. **Deterministic SRAM jitter collapse audit:**
   Moving a critical control loop from cached DRAM (jitter $95.0\ \mu\mathrm{s}$) to cache-bypassed deterministic SRAM (jitter $5.0\ \mu\mathrm{s}$) reduces jitter by:
   $$
   \frac{95.0}{5.0} = 19.0\text{-fold}.
   $$

## Regimes, failure modes, and model limitations

- **DMA bus cycle stealing:** Although DMA frees the CPU from per-sample interrupts, sustained multi-gigabyte/s DMA bursts from cameras or PCIe digitizers contend for shared DRAM controller channels, quietly inflating CPU memory-access latency and WCET on the same memory bus.
- **Timing anomalies on out-of-order CPUs:** On deeply pipelined superscalar processors, a local cache *hit* can counterintuitively cause a *longer* global execution time than a cache miss due to out-of-order scheduling stalls—making static WCET proofs far harder on application-class CPUs than on simple in-order microcontrollers.
- **Hidden System Management Interrupts (SMIs):** On x86 PCs, BIOS firmware SMIs run in hidden hardware mode invisible to the OS kernel, injecting $100\ \mu\mathrm{s}$–$2\ \mathrm{ms}$ latency spikes that no RTOS configuration can mask unless disabled in hardware/BIOS.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures and CSV rows are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
