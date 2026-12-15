# Real-Time Field Buses: CAN Bit Timing, Bit-Stuffing Overhead, and Non-Destructive Arbitration

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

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

## 4. Worked Example: Synthetic CAN 500 kbps Bit Timing and Oscillator Ceiling

A synthetic 500 kbps CAN bus runs from a $f_{\text{can\_clk}} = 40.0\text{ MHz}$ clock with prescaler `BRP + 1 = 5`, giving $t_q = 5 / 40\text{ MHz} = 125\text{ ns}$ and $N_{\text{tq}} = 1 / (500{,}000 \times 125\times 10^{-9}) = 16\text{ Tq}$. Configure `Sync_Seg = 1`, `Prop_Seg = 4`, `PS1 = 8`, `PS2 = 3`, and `SJW = 2`.

1. **Sample Point:** $\text{SP} = \frac{1 + 4 + 8}{16} \times 100\% = 81.25\%$.
2. **Oscillator Tolerance Bounds:**
   $$\frac{\Delta f}{f_0} \le \frac{2}{20 \times 16} = 0.00625\;(0.625\%), \qquad \frac{\Delta f}{f_0} \le \frac{\min(8, 3)}{2\,(13 \times 16 - 3)} = \frac{3}{410} = 0.007317\;(0.732\%).$$
   The tighter bound (`0.625%`, or $\pm 6250\text{ ppm}$) governs; internal $\pm 1.5\%$ RC oscillators violate this ceiling, whereas $\pm 50\text{ ppm}$ crystals pass with $>100\times$ margin.
3. **Worst-Case 8-Byte Frame Time:** Using the exact alternating-stuff formula $L_{\text{max}}(8) = 47 + 64 + 24 = 135\text{ bits}$, one worst-case frame occupies $135 \times 2.0\text{ }\mu\text{s} = 270.0\text{ }\mu\text{s}$.

## 5. Model Assumptions and Scope Boundaries

Arbitration timing assumes error-free physical signaling (no active error frames or bus-off retries) and zero CAN controller TX-FIFO priority inversion. Automotive ISO 26262 safety-case arguments and vehicle network certification are outside this course.
