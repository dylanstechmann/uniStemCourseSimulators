# Real-Time Field Buses: CAN Bit Timing, Bit-Stuffing Overhead, and Non-Destructive Arbitration

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Bit-Time Segmentation in Time Quanta (`Tq`)

Controller Area Network (CAN 2.0A/2.0B) nodes synchronize asynchronously without a shared clock wire by dividing each nominal bit time $T_{\text{bit}} = 1 / f_{\text{can}}$ into $N_{\text{tq}} \in [8, 25]$ integer **time quanta** ($t_q = (\text{BRP} + 1) / f_{\text{can\_clk}}$):

$$N_{\text{tq}} = 1_{\text{Sync}} + N_{\text{prop}} + N_{\text{PS1}} + N_{\text{PS2}},$$

where `Sync_Seg` is fixed at `1 Tq`, `Prop_Seg` absorbs twice the physical bus propagation plus transceiver loop delays ($2(\tau_{\text{bus}} + \tau_{\text{txrx}})$), and `Phase_Seg1` (`PS1`) and `Phase_Seg2` (`PS2`) absorb clock phase drift via resynchronization jumps bounded by the Synchronization Jump Width (`SJW`). The **sample point** sits at the boundary between `PS1` and `PS2`:

$$\text{SP} = \frac{1 + N_{\text{prop}} + N_{\text{PS1}}}{N_{\text{tq}}} \times 100\%.$$

Typically nodes target $75\%\text{–}87.5\%$ so differential reflections settle before sampling.

## 2. Oscillator Drift Tolerance and Bit-Stuffing Overhead

CAN enforces edges via **bit stuffing**: after **5 consecutive identical bits** (from SOF through the CRC field), the transmitter inserts 1 complementary stuff bit. Thus a CAN receiver sees at most $10$ bit times between resynchronizable edges only in worst-case bit-stuffing transitions (or up to one `SJW` adjustment per resynchronization), requiring relative oscillator mismatch $\Delta f / f_0$ between any two nodes to satisfy two ISO 11898 timing bounds:

$$\frac{\Delta f}{f_0} \le \frac{\text{SJW}}{20 \cdot N_{\text{tq}}}, \qquad \frac{\Delta f}{f_0} \le \frac{\min(N_{\text{PS1}}, N_{\text{PS2}})}{2 \cdot (13 \cdot N_{\text{tq}} - N_{\text{PS2}})}.$$

Because CAN 2.0A standard 11-bit ID frames have $34$ pre-data/post-data stuffed header+CRC bits ($1$ SOF $+ 11$ ID $+ 1$ RTR $+ 1$ IDE $+ 1$ r0 $+ 4$ DLC $+ 15$ CRC $= 34$) plus $8D$ payload bits ($D \in \{0,\dots,8\}$ bytes) and $13$ unstuffed trailing bits (`CRC_del + ACK + ACK_del + 7 EOF + 3 IFS`), every 4 consecutive same-polarity stuffed bits after an opposite bit can trigger 1 stuff bit (worst-case overhead $\lfloor (34 + 8D - 1)/4 \rfloor$ stuff bits):

$$L_{\text{max}}(D) = 47 + 8D + \left\lfloor \frac{34 + 8D - 1}{4} \right\rfloor \text{ bits}.$$

For an 8-byte payload ($D = 8$), $34 + 64 = 98$ stuffable bits generate up to $\lfloor 97/4 \rfloor = 24$ stuff bits (some textbooks approximate $\lfloor 98/5 \rfloor = 19$, while the exact alternating-stuff worst case is $24$, giving $47 + 64 + 24 = 135$ bits; both models appear in literature—always state the exact bound!).

## 3. Non-Destructive Bitwise Arbitration and Queuing Blocking

CAN uses wired-AND signaling (`0` dominant, `1` recessive). If two nodes transmit simultaneously, any node sending `1` while sensing `0` on the bus immediately yields and retries cleanly without collision corruption. Consequently, the lowest-ID frame wins deterministically, while a lower-priority frame $m$ suffers blocking $B_m$ from at most one in-flight frame plus preemption from higher-priority frames:

$$R_m = B_{\text{block}} + C_m + \sum_{k \in hp(m)} \left\lceil \frac{R_m + J_k + \tau_{\text{bit}}}{T_k} \right\rceil C_k.$$

## 4. First-Principles Derivation

### A. Non-Destructive Bitwise Arbitration Propagation-Delay Constraint

Non-destructive arbitration requires every transmitting node to observe the wired-AND superposition of *all* other transmitting nodes within the **same single bit time**, prior to its own sample point. Consider two nodes $A$ and $B$ situated at opposite ends of a terminated twisted-pair bus of length $L_{\text{bus}}$ with wave propagation speed $v_p \approx 2.0 \times 10^8\text{ m/s}$ ($5.0\text{ ns/m}$), one-way cable flight delay $\tau_{\text{bus}} = L_{\text{bus}} / v_p$, and per-node transceiver + controller input/output loop delay $\tau_{\text{txrx}} = \tau_{\text{tx}} + \tau_{\text{rx}}$.

Trace the worst-case arbitration exchange at the start of an arbitration bit:
1. At $t = 0$, Node $A$ initiates the bit transition (sending a recessive `1` bit) after hard synchronization on SOF.
2. Node $A$'s edge traverses its output driver, travels length $L_{\text{bus}}$ along the twisted pair, and passes through Node $B$'s receiver comparator, arriving at Node $B$'s CAN controller at $t_1 = \tau_{\text{bus}} + \tau_{\text{txrx}}$.
3. Node $B$ immediately drives a dominant `0` bit onto the bus; that dominant wavefront traverses Node $B$'s transmitter, returns along length $L_{\text{bus}}$, and passes through Node $A$'s receiver comparator, reaching Node $A$'s controller at $t_2 = 2(\tau_{\text{bus}} + \tau_{\text{txrx}})$.

For Node $A$ to sample Node $B$'s dominant `0` inside the same bit (and yield cleanly without corrupting the next bit), the physical propagation segment $t_{\text{prop}} = N_{\text{prop}}\,t_q$ must absorb the full two-way loop delay:

$$t_{\text{prop}} = N_{\text{prop}}\,t_q \ge 2\left(\tau_{\text{bus}} + \tau_{\text{txrx}}\right).$$

Substituting $\tau_{\text{bus}} = L_{\text{bus}} / v_p$ solves directly for the **bit-rate versus bus-length ceiling**:

$$L_{\text{bus,max}} = \frac{v_p}{2}\left(N_{\text{prop}}\,t_q - 2\tau_{\text{txrx}}\right).$$

Because $N_{\text{prop}}\,t_q$ is a strict fraction of $T_{\text{bit}} = 1 / f_{\text{can}}$, doubling the CAN bit rate halves $T_{\text{bit}}$ and shrinks the maximum bus span dramatically (from $\sim 1000\text{ m}$ at `50 kbps` down to $\sim 40\text{ m}$ at `1 Mbps`, where transceiver loop delay $2\tau_{\text{txrx}} \approx 200\text{–}300\text{ ns}$ already consumes a large share of the `1000 ns` bit period).

### B. Bit-Quantum Segmentation and Phase-Error Resynchronization Mechanics

Each CAN bit consists of four consecutive quantum blocks: `Sync_Seg` ($1\text{ Tq}$), `Prop_Seg` ($N_{\text{prop}}$), `Phase_Seg1` ($N_{\text{PS1}}$), and `Phase_Seg2` ($N_{\text{PS2}}$). Hard synchronization aligns `Sync_Seg` on the falling edge of Start-of-Frame (`SOF`). On every subsequent recessive-to-dominant (`1 -> 0`) edge, the controller measures the signed phase error $e$ (in quanta) between the observed edge and the expected `Sync_Seg`:
- **Late edge ($e > 0$, local clock faster than transmitter):** The controller lengthens `PS1` by $\min(e, \text{SJW})$ quanta, delaying the sample point to realign with the slower transmitter.
- **Early edge ($e < 0$, local clock slower than transmitter):** The controller shortens `PS2` by $\min(|e|, \text{SJW})$ quanta, advancing the start of the next bit to catch up with the faster transmitter.

Because `PS2` cannot shrink below the hardware Information Processing Time (`IPT`, typically $1\text{–}2\text{ Tq}$), valid bit configurations enforce $1 \le \text{SJW} \le \min(4,\, N_{\text{PS1}},\, N_{\text{PS2}})$.

### C. Derivation of ISO 11898 Oscillator Tolerance `SJW` Bounds

Consider two nodes whose clocks sit at opposite tolerance extremes, $+\Delta f / f_0$ and $-\Delta f / f_0$, creating relative frequency separation $2\,\Delta f / f_0$. Two distinct worst-case edge-spacing scenarios determine the maximum permissible per-node tolerance $\Delta f / f_0$:

1. **Condition 1 (10-Bit Resynchronization-Edge Span vs. `SJW`):** Under CAN bit stuffing, at most **5 consecutive dominant bits followed by 5 consecutive recessive bits** can pass between two consecutive recessive-to-dominant (`1 -> 0`) resynchronization edges—an interval of $10$ bit times ($10 N_{\text{tq}}$ quanta). For a single resynchronization jump of magnitude at most `SJW` to cancel the entire phase drift accumulated across those 10 bits without residual slip:
   $$\left(2\,\frac{\Delta f}{f_0}\right)\left(10\,N_{\text{tq}}\,t_q\right) \le \text{SJW} \cdot t_q \quad \Longrightarrow \quad \frac{\Delta f}{f_0} \le \frac{\text{SJW}}{20\,N_{\text{tq}}}.$$
2. **Condition 2 (13-Bit Un-Resynchronized Span vs. Phase-Segment Margin):** Suppose an initial edge suffers a residual phase offset just after an edge, followed by a maximum un-resynchronized run across bit-stuffing and error-flag/stuff boundaries spanning $13$ bit times minus `PS2` ($13 N_{\text{tq}} - N_{\text{PS2}}$ quanta) up to the critical sample point. Total accumulated drift between the two opposing oscillators must remain strictly inside the available phase-buffer margin $\min(N_{\text{PS1}}, N_{\text{PS2}})$ quanta so the sample point never crosses a bit boundary:
   $$\left(2\,\frac{\Delta f}{f_0}\right)\left(13\,N_{\text{tq}} - N_{\text{PS2}}\right) t_q \le \min(N_{\text{PS1}}, N_{\text{PS2}})\,t_q \quad \Longrightarrow \quad \frac{\Delta f}{f_0} \le \frac{\min(N_{\text{PS1}}, N_{\text{PS2}})}{2\left(13\,N_{\text{tq}} - N_{\text{PS2}}\right)}.$$

Both conditions must hold simultaneously, so the governing oscillator tolerance is the minimum of the two ratios. Increasing `SJW` relaxes Condition 1 up to the ceiling imposed by `PS2`, while shortening `Prop_Seg` on compact buses frees quanta for `PS1`/`PS2` and widens oscillator margin.

## 5. Quantitative Scaling & Regime Comparison

| CAN Network Regime | Nominal Bit Rate / $T_{\text{bit}}$ | Max Propagation Span $L_{\text{bus,max}}$ | Typical `SJW` Drift Ceiling $\Delta f / f_0$ | Dominant Bottleneck |
| --- | --- | --- | --- | --- |
| Long-haul industrial/building bus | $125\text{ kbps}$ ($8.0\text{ }\mu\text{s}$) | $\sim 400\text{–}500\text{ m}$ | $\sim 1.0\%\text{–}1.5\%$ (`SJW = 4`) | Cable DC resistance & capacitive attenuation |
| Standard real-time control bus | $500\text{ kbps}$ ($2.0\text{ }\mu\text{s}$) | $\sim 40\text{–}100\text{ m}$ | $\sim 0.5\%\text{–}0.8\%$ (`SJW = 2–3`) | Requires quartz/ceramic resonator (RC fails) |
| Maximum-speed Classic CAN 2.0A | $1.0\text{ Mbps}$ ($1.0\text{ }\mu\text{s}$) | $\sim 20\text{–}40\text{ m}$ | $\sim 0.3\%\text{–}0.5\%$ | Transceiver loop delay $2\tau_{\text{txrx}}$ eats `Prop_Seg` |
| High-load bus ($\sum C_k/T_k > 0.7$) | Any rate | Same physical span | Same oscillator ceiling | Non-preemptive $B_{\text{block}}$ + bit-stuff jitter stalls low IDs |
| TX-FIFO (non-priority) controller | Any rate | Same physical span | Same oscillator ceiling | Local inner priority inversion destroys RTA ordering |

## 6. Worked Example: Synthetic CAN 500 kbps Bit Timing and Oscillator Ceiling

A synthetic 500 kbps CAN bus runs from a $f_{\text{can\_clk}} = 40.0\text{ MHz}$ clock with prescaler `BRP + 1 = 5`, giving $t_q = 5 / 40\text{ MHz} = 125\text{ ns}$ and $N_{\text{tq}} = 1 / (500{,}000 \times 125\times 10^{-9}) = 16\text{ Tq}$. Configure `Sync_Seg = 1`, `Prop_Seg = 4`, `PS1 = 8`, `PS2 = 3`, and `SJW = 2`.

1. **Sample Point:** $\text{SP} = \frac{1 + 4 + 8}{16} \times 100\% = 81.25\%$.
2. **Oscillator Tolerance Bounds:**
   $$\frac{\Delta f}{f_0} \le \frac{2}{20 \times 16} = 0.00625\;(0.625\%), \qquad \frac{\Delta f}{f_0} \le \frac{\min(8, 3)}{2\,(13 \times 16 - 3)} = \frac{3}{410} = 0.007317\;(0.732\%).$$
   The tighter bound (`0.625%`, or $\pm 6250\text{ ppm}$) governs; internal $\pm 1.5\%$ RC oscillators violate this ceiling, whereas $\pm 50\text{ ppm}$ crystals pass with $>100\times$ margin.
3. **Worst-Case 8-Byte Frame Time:** Using the exact alternating-stuff formula $L_{\text{max}}(8) = 47 + 64 + 24 = 135\text{ bits}$, one worst-case frame occupies $135 \times 2.0\text{ }\mu\text{s} = 270.0\text{ }\mu\text{s}$.

## 7. Model Breakdown & Hardware/Timing Confounders

1. **Missing or Improper $120\text{ }\Omega$ Termination and Long Stub Reflections:** Omitting dual-end $120\text{ }\Omega$ split termination (or hanging un-terminated drop stubs longer than $\sim 0.3\text{ m}$ at `1 Mbps`) creates differential impedance reflections that prolong recessive recovery well beyond `Prop_Seg`, causing bit-error frames specifically during multi-node arbitration.
2. **TX-FIFO Local Priority Inversion (Tindell–Burns Hazard):** If a node queues frames into a FIFO transmit mailbox rather than priority-ordered mailboxes, a low-priority frame sitting at the head of the node's local FIFO blocks a high-priority frame behind it whenever the bus is busy with medium-priority traffic from other nodes—invalidating standard CAN RTA unless priority-ordered TX mailboxes or abort-and-requeue logic are enabled.
3. **Error-Frame Storms and Bus-Off Escalation:** Under intermittent EMI, active error frames (`6` dominant bits + `8` delimiter bits + retransmission) add up to $31$ extra bits per error event and increment the Transmit Error Counter (`TEC`) by `+8`; once `TEC > 255`, the controller enters Bus-Off and disconnects silently unless firmware manages bounded recovery.
4. **Mismatched Sample Points Across Heterogeneous Nodes:** Even when every node configures the exact same nominal `500 kbps` bit rate, placing one node's sample point at `62.5%` and another's at `87.5%` creates asymmetric edge tolerance and triggers ACK-slot framing errors on long cables.

Arbitration timing assumes error-free physical signaling and priority-ordered TX mailboxes; automotive ISO 26262 safety-case arguments, DO-178C avionics buses, and vehicle network certification are outside this synthetic course model.
