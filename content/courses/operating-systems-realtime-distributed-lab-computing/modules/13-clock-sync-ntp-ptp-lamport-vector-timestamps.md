# Clock Synchronization (NTP/PTP), Logical Clocks (Lamport/Vector) & Sensor Timestamp Alignment

## Learning aims

When an autonomous laboratory combines a high-speed camera workstation, a robotic arm controller, and a mass-spectrometry digitizer over Ethernet, fusing their measurements demands a shared notion of time. Yet every node runs on its own physical quartz crystal whose oscillation frequency drifts by $10$–$50$ parts per million ($\mathrm{ppm}$) with temperature and aging. Naive reliance on unsynchronized wall clocks produces misaligned trajectories, apparent negative flight times, and corrupted causal audit logs.

In this module you will derive the **IEEE 1588 Precision Time Protocol (PTP) / NTP four-timestamp equations** for clock offset $\theta$ and mean path delay $d$, prove the exact **asymmetric-path offset error bound**, calculate **oscillator holdover drift**, distinguish **`CLOCK_MONOTONIC`** from **`CLOCK_REALTIME`**, and construct **Lamport scalar clocks** and **Vector clocks** to separate causal precedence ($a \to b$) from true concurrency ($a \parallel b$).

## Physical clock synchronization: NTP, PTP, and hardware timestamping

Let a reference Master (grandmaster) clock keep true time $t$ and a Slave node hold local clock reading $t_{\mathrm{slave}} = t + \theta$, where $\theta$ is the **slave-minus-master clock offset** (positive when the slave runs ahead of the master). In a two-way PTP `Sync` / `Delay_Req` exchange (or NTP client-server exchange):

1. Master sends `Sync` at master time $t_1$; Slave receives it at slave time $t_2$. With forward path delay $d_{ms}$:
   $$
   t_2 - t_1 = d_{ms} + \theta.
   $$
2. Slave sends `Delay_Req` at slave time $t_3$; Master receives it at master time $t_4$. With reverse path delay $d_{sm}$:
   $$
   t_4 - t_3 = d_{sm} - \theta.
   $$

Adding and subtracting the two equations yields the exact relations:

$$
(t_2 - t_1) + (t_4 - t_3) = d_{ms} + d_{sm}, \qquad (t_2 - t_1) - (t_4 - t_3) = 2\theta + (d_{ms} - d_{sm}).
$$

Assuming **symmetric network paths** ($d_{ms} = d_{sm} = d$), we recover the canonical symmetric-path estimators:

$$
d = \frac{(t_2 - t_1) + (t_4 - t_3)}{2}, \qquad \theta = \frac{(t_2 - t_1) - (t_4 - t_3)}{2}.
$$

**Why does PTP achieve sub-microsecond accuracy while standard NTP sits around milliseconds?** NTP normally timestamps packets in software inside the OS socket layer—absorbing variable kernel queuing and interrupt jitter—whereas IEEE 1588 **PTP** captures $t_1, t_2, t_3, t_4$ directly inside Ethernet **NIC PHY hardware** (and optionally corrects switch residence times via Boundary/Transparent Clocks).

## Derivation: path asymmetry error, oscillator holdover, and logical clocks

### 1. Systematic offset bias under asymmetric paths

If the forward and reverse delays differ ($d_{ms} \ne d_{sm}$, for example due to asymmetric switch queuing or mismatched fiber lengths), applying the symmetric estimator $\hat{\theta}$ introduces an unobservable systematic bias:

$$
\Delta \theta = \hat{\theta} - \theta = \frac{d_{ms} - d_{sm}}{2}.
$$

No amount of repeated averaging removes a static path asymmetry; removing it requires calibrating $d_{ms} - d_{sm}$ physically or deploying PTP Transparent Clocks across every intermediate switch.

### 2. Crystal oscillator skew and holdover duration

A quartz oscillator with worst-case frequency skew $\rho$ (expressed in $\mathrm{ppm}$, i.e., microseconds of drift per second) accumulates relative timestamp drift $\Delta t_{\mathrm{drift}} = \rho\,\Delta T$ over an unsynchronized holdover duration $\Delta T$. Keeping inter-sensor timestamp skew strictly within tolerance $\varepsilon_{\mathrm{sync}}$ bounds the maximum permissible sync-link outage to:

$$
\Delta T_{\max} = \frac{\varepsilon_{\mathrm{sync}}}{\rho}.
$$

Furthermore, when NTP/PTP adjusts a host's wall clock (`CLOCK_REALTIME`) backward to correct a positive offset, subtracting two wall-clock timestamps can yield a **negative elapsed interval**—crashing timers and watchdogs! Elapsed durations, control periods, and timeouts must **always** query **`CLOCK_MONOTONIC`** (or `CLOCK_MONOTONIC_RAW`), which ticks strictly forward and adjusts frequency gently via slewing rather than backward jumps.

### 3. Lamport logical clocks and Vector clocks

Even microsecond-synchronized physical clocks cannot establish exact causal ordering between events separated by nanoseconds across a lab LAN. Leslie Lamport formalized the **happens-before** partial order ($a \to b$): (i) same-process program order, (ii) send-event before matching receive-event, and (iii) transitivity.

- **Lamport scalar clock $L(e)$:** Each node increments $L$ by $1$ on every local/send event, attaches $L$ to outgoing messages, and updates $L \leftarrow \max(L, L_{\mathrm{msg}}) + 1$ on receive. It satisfies the one-way implication $a \to b \implies L(a) < L(b)$, **but the converse fails**: $L(a) < L(b)$ does *not* prove $a \to b$!
- **Vector clock $\mathbf{V}(e) \in \mathbb{Z}_{\ge 0}^N$:** Each of $N$ nodes maintains an $N$-element vector, increments its own entry $V_i[i]$ on local/send events, and on receiving message vector $\mathbf{M}$ performs componentwise maximum plus local increment:
  $$
  V_i[k] \leftarrow \max\bigl(V_i[k],\, M[k]\bigr) \quad \forall k, \qquad \text{then } V_i[i] \leftarrow V_i[i] + 1.
  $$
  Vector clocks capture causality **isomorphically**: $a \to b \iff \mathbf{V}(a) < \mathbf{V}(b)$ (every entry $\le$ and at least one strictly $<$). If neither $\mathbf{V}(a) \le \mathbf{V}(b)$ nor $\mathbf{V}(b) \le \mathbf{V}(a)$, then $a$ and $b$ are provably **causally concurrent** ($a \parallel b$).

## Fully worked example

Verify five clock-synchronization and logical-clock calculations matching Module 13 practice items:

1. **PTP symmetric clock offset $\theta$:**
   Given $t_1 = 100.0$, $t_2 = 128.0$, $t_3 = 200.0$, $t_4 = 204.0\ \mu\mathrm{s}$:
   $$
   \theta = \frac{(128.0 - 100.0) - (204.0 - 200.0)}{2} = \frac{28.0 - 4.0}{2} = 12.0\ \mu\mathrm{s}.
   $$
   (With $t_1 = 100.0$, $t_2 = 136.0$, $t_3 = 200.0$, $t_4 = 208.0\ \mu\mathrm{s}$, $\theta = (36.0 - 8.0)/2 = 14.0\ \mu\mathrm{s}$.)

2. **PTP mean one-way path delay $d$:**
   Using the same exchange ($t_2 - t_1 = 28.0\ \mu\mathrm{s}$, $t_4 - t_3 = 4.0\ \mu\mathrm{s}$):
   $$
   d = \frac{28.0 + 4.0}{2} = 16.0\ \mu\mathrm{s}.
   $$

3. **Asymmetric-path systematic offset error:**
   When forward delay is $d_{ms} = 22.0\ \mu\mathrm{s}$ and reverse delay is $d_{sm} = 10.0\ \mu\mathrm{s}$:
   $$
   |\Delta \theta| = \frac{|22.0 - 10.0|}{2} = 6.00\ \mu\mathrm{s}.
   $$

4. **Quartz crystal holdover window:**
   With oscillator skew $\rho = 25.0\ \mathrm{ppm} = 25.0\ \mu\mathrm{s/s}$ and allowable timestamp error $\varepsilon_{\mathrm{sync}} = 500\ \mu\mathrm{s}$:
   $$
   \Delta T_{\max} = \frac{500}{25.0} = 20.0\ \mathrm{s}.
   $$

5. **Vector clock receive update and concurrency check:**
   Node A (index 0) holds $[3, 1, 0]$ and receives a message carrying $[1, 4, 2]$. Elementwise max yields $[3, 4, 2]$; incrementing index 0 updates Node A's clock to $[4, 4, 2]$, so $V_A[0] = 4.0$. Comparing $[2, 1, 0]$ against $[1, 3, 0]$ shows neither dominates componentwise, proving causal concurrency ($a \parallel b$).

## Regimes, failure modes, and model limitations

- **Vector clock $O(N)$ metadata scaling:** Attaching an $N$-element vector to every message works cleanly for 3–32 laboratory nodes, yet becomes prohibitive for thousands of ephemeral microservices—where Hybrid Logical Clocks (HLC) combine bounded physical time with short logical counters.
- **Step adjustments versus slewing:** Large initial clock errors often trigger an abrupt step jump in `CLOCK_REALTIME`; real-time systems synchronize before starting experiments and restrict runtime corrections to smooth frequency slewing (`adjtimex`).
- **Thermal oscillator transients:** Quartz drift $\rho$ is not constant; heating near power electronics or liquid-cooling pumps shifts crystal frequency rapidly, shortening real-world holdover below nominal datasheet figures unless Oven-Controlled (OCXO) or GPS-disciplined oscillators are used.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
