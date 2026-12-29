# Inter-Process Communication, Zero-Copy Shared Memory, Sockets & CAN-FD / Industrial Bus Framing

## Learning aims

Modern autonomous laboratories are distributed even inside a single workstation: camera-capture daemons, AI inference servers, trajectory planners, and microcontroller actuator gateways execute in separate OS processes or across deterministic fieldbuses. Choosing the wrong transport—such as copying multi-megabyte microscopy images through POSIX pipes or streaming tiny control packets over unconfigured TCP sockets—injects tens of milliseconds of avoidable tail latency.

In this module you will compare kernel-buffered IPC against **zero-copy POSIX shared memory (`shm_open` + `mmap`)**, dissect the **TCP Nagle + delayed-ACK latency trap**, derive **CAN-FD dual-bit-rate frame airtime**, **bus utilization ceilings**, **non-destructive bitwise priority arbitration**, and **propagation-limited cable length**, and apply structured criteria to select transports across vision, telemetry, and hard real-time actuation links.

## Local IPC: kernel-buffered pipes vs. zero-copy shared memory

Standard POSIX IPC primitives—pipes, FIFOs, Unix domain sockets, and loopback TCP—isolate processes cleanly at the cost of copying every payload byte **twice** across the kernel boundary: once from producer user RAM into a kernel socket buffer (`write`/`send`), and a second time from kernel RAM into consumer user RAM (`read`/`recv`). For a payload of size $S$ transferred over a memory path of sustained bandwidth $B_{\mathrm{mem}}$ plus syscall overhead $t_{\mathrm{sys}}$:

$$
T_{\mathrm{copy}} = \frac{2\,S}{B_{\mathrm{mem}}} + t_{\mathrm{sys}}.
$$

**Zero-copy shared memory** (`shm_open` + `mmap`) maps the exact same physical DRAM frames into both processes' page tables. The producer writes a 2 MiB image directly into a pre-allocated shared slot, publishes a tiny 64-byte slot descriptor into a lock-free SPSC ring (Module 5), and optionally pings an `eventfd` semaphore in fixed time $t_{\mathrm{zc}}$ independent of frame size $S$. The transfer speedup is:

$$
S_{\mathrm{zc}} = \frac{T_{\mathrm{copy}}}{t_{\mathrm{zc}}}.
$$

Zero-copy IPC eliminates memory-bandwidth saturation, though it sacrifices automatic kernel ownership isolation—both processes must obey strict slot-ownership handoff rules (or double-buffered immutable slots) to avoid torn frames.

## Derivation: CAN-FD framing, arbitration physics, bus load, and TCP Nagle traps

### 1. CAN-FD dual-bit-rate frame airtime and bus utilization

Controller Area Network with Flexible Data-Rate (**CAN-FD**) dominates robotic arms, mobile lab platforms, and multi-axis actuator buses because it combines **deterministic priority arbitration** with 64-byte payloads at boosted data rates. Each CAN-FD frame consists of two distinct timing phases:
- **Arbitration phase ($N_{\mathrm{arb}}$ bits at slow rate $R_{\mathrm{arb}}$):** Start-of-frame, 11-bit or 29-bit priority identifier, control flags, and trailing ACK/EOF slots. Slow bit rate guarantees electrical signals propagate end-to-end across the entire twisted-pair bus within a single bit time so simultaneous transmitters observe bitwise arbitration cleanly.
- **Data phase ($N_{\mathrm{data}}$ bits at boosted rate $R_{\mathrm{data}}$):** Up to 64 payload bytes plus bit-stuffing and CRC bits transmitted by the single winning node (no further arbitration needed).

Total frame airtime is therefore:

$$
t_{\mathrm{frame}} = \frac{N_{\mathrm{arb}}}{R_{\mathrm{arb}}} + \frac{N_{\mathrm{data}}}{R_{\mathrm{data}}}.
$$

If $M$ actuator nodes each transmit one frame every period $T_{\mathrm{tx}}$ (total bus frame rate $f_{\mathrm{tot}} = M / T_{\mathrm{tx}}$), average bus utilization is:

$$
U_{\mathrm{bus}} = f_{\mathrm{tot}}\,t_{\mathrm{frame}} = \frac{M\,t_{\mathrm{frame}}}{T_{\mathrm{tx}}}.
$$

Practical real-time CAN-FD guidelines cap sustained utilization below $50\%$–$70\%$ to preserve headroom for high-priority emergency-stop frames, bit-stuffing worst cases, and error-frame retransmissions.

### 2. Non-destructive bitwise arbitration and propagation-limited bus length

On a CAN bus, logical `0` is electrically **dominant** and logical `1` is **recessive**. If Node A (ID `0x080`, binary `00010000000`) and Node B (ID `0x040`, binary `00001000000`) start transmitting at the same instant, both transmit identical leading bits until bit position 3, where Node B drives dominant `0` while Node A releases recessive `1`. Node A immediately reads back `0 != 1`, yields silently to listen mode, and **Node B wins with zero collision corruption and zero lost bit times**! Lower numeric CAN IDs therefore hold strictly higher hardware bus priority.

Because every transmitter must sample the bus state before the arbitration bit ends, the round-trip electrical propagation delay $2\,L_{\mathrm{bus}}\,\tau_{\mathrm{prop}}$ (where $\tau_{\mathrm{prop}} \approx 5.0\ \mathrm{ns/m}$ one-way, or $10.0\ \mathrm{ns/m}$ round-trip) must stay within the propagation segment budget $t_{\mathrm{prop,max}}$ of the arbitration bit:

$$
L_{\mathrm{max}} = \frac{t_{\mathrm{prop,max}}}{2\,\tau_{\mathrm{prop}}}.
$$

### 3. TCP Nagle + delayed-ACK latency inflation

Over Ethernet/TCP, two well-intentioned WAN throughput optimizations collide disastrously on small laboratory command packets: **Nagle's algorithm** holds back small outgoing writes while an unacknowledged packet is in flight, while the receiver's **delayed ACK** waits up to $t_{\mathrm{dack}} = 40.0\ \mathrm{ms}$ (on Linux) hoping to piggyback an ACK on a reply! Together they turn a sub-millisecond LAN round-trip $t_{\mathrm{RTT}}$ into $t_{\mathrm{stall}} = t_{\mathrm{RTT}} + t_{\mathrm{dack}}$, inflating latency by:

$$
\frac{t_{\mathrm{RTT}} + t_{\mathrm{dack}}}{t_{\mathrm{RTT}}}.
$$

Setting `TCP_NODELAY` disables Nagle for low-latency control sockets—though hard real-time control loops still avoid TCP altogether because packet-loss retransmission timeouts break deterministic latency bounds, preferring CAN-FD, EtherCAT, or bounded UDP.

## Fully worked example

Verify five IPC and bus-framing calculations matching Module 12 practice items:

1. **Zero-copy shared memory speedup:**
   Transferring a $2.00\ \mathrm{MiB}$ image over a pipe copies $2 \times 2.00 = 4.00\ \mathrm{MiB}$ at $16.0\ \mathrm{MiB/ms}$ ($250\ \mu\mathrm{s}$) plus $10.0\ \mu\mathrm{s}$ syscall cost $= 260\ \mu\mathrm{s}$, versus $6.50\ \mu\mathrm{s}$ for a zero-copy `mmap` ring descriptor + `eventfd`:
   $$
   S_{\mathrm{zc}} = \frac{260.0}{6.50} = 40.0\text{-fold}.
   $$
   (For a $4.00\ \mathrm{MiB}$ frame costing $500 + 20.0 = 520\ \mu\mathrm{s}$ versus $6.50\ \mu\mathrm{s}$, speedup reaches $520.0 / 6.50 = 80.0$-fold.)

2. **CAN-FD dual-rate frame airtime:**
   With $30$ arbitration bits at $500\ \mathrm{kbit/s}$ ($2.00\ \mu\mathrm{s/bit}$) and $560$ data-phase bits at $4.00\ \mathrm{Mbit/s}$ ($0.250\ \mu\mathrm{s/bit}$):
   $$
   t_{\mathrm{frame}} = 30 \times 2.00 + 560 \times 0.250 = 60.0 + 140.0 = 200.0\ \mu\mathrm{s}.
   $$

3. **CAN-FD bus utilization:**
   Eight actuator nodes sending one $200.0\ \mu\mathrm{s}$ frame every $4.00\ \mathrm{ms}$ ($250\ \mathrm{Hz}$ each, $2000\ \mathrm{frames/s}$ total):
   $$
   U_{\mathrm{bus}} = 2000 \times 200.0 \times 10^{-6} \times 100\% = 40.0\%.
   $$

4. **Propagation-limited CAN cable length:**
   With round-trip propagation budget $t_{\mathrm{prop,max}} = 0.500\ \mu\mathrm{s} = 500\ \mathrm{ns}$ at $10.0\ \mathrm{ns/m}$ round-trip cable delay:
   $$
   L_{\mathrm{max}} = \frac{500\ \mathrm{ns}}{10.0\ \mathrm{ns/m}} = 50.0\ \mathrm{m}.
   $$

5. **TCP Nagle + delayed-ACK inflation audit:**
   A $0.250\ \mathrm{ms}$ LAN round-trip stalled by Linux's $40.0\ \mathrm{ms}$ delayed ACK reaches $40.25\ \mathrm{ms}$:
   $$
   \frac{40.25}{0.250} = 161.0\text{-fold}.
   $$

## Regimes, failure modes, and model limitations

- **Priority inversion inside CAN transmit mailboxes:** Although the CAN bus itself arbitrates by ID, a microcontroller firmware driver using a single FIFO transmit queue can stall a high-priority emergency frame behind three queued low-priority telemetry frames (**inner priority inversion**). Real-time CAN drivers therefore sort transmit mailboxes by CAN ID.
- **Bit-stuffing worst-case jitter:** CAN inserts a complementary stuff bit after 5 consecutive identical bits to maintain clock recovery; worst-case bit stuffing can lengthen frame airtime by up to $\sim 20\%$ and must be included in formal CAN response-time analysis (Tindell–Burns).
- **Shared-memory reader/writer corruption:** Without generation counters (`seqlock`) or ring-buffer slot ownership separation, a fast camera producer can overwrite a shared-memory frame halfway through a slow vision consumer's read.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
