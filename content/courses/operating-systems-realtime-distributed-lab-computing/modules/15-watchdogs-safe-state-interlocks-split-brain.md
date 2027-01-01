# Watchdog Timers, Safe-State Interlock Supervisors & Split-Brain Prevention in Autonomous Lab Fleets

## Learning aims

Software bugs, cosmic-ray bit flips, garbage-collection pauses, and network partitions are inevitable over long laboratory campaigns. When a controller hangs or a partitioned former leader wakes up after a long pause, the operating system alone cannot save physical glassware or thermal stages—the architecture requires independent **hardware watchdog timers**, **safe-state de-energization interlocks**, and **monotonic fencing tokens** enforced at the actuator or storage endpoint.

In this module you will size **standard and windowed hardware watchdog timers**, compute total **fault-to-safe-state response latency**, derive **lease-renewal safety margins** accounting for clock skew and scheduling pauses, prove why **fencing tokens** defeat arbitrary process pauses where time-based leases fail, evaluate synthetic **2-out-of-3 (2oo3) Triple Modular Redundancy (TMR)** reliability, and draw a crisp boundary between educational reliability models and regulated safety-critical certification.

## Hardware watchdogs, windowed bounds, and the ISR-kick anti-pattern

A **hardware watchdog timer (WDT)** is an independent silicon countdown counter clocked from a dedicated low-speed RC/crystal oscillator separate from the main CPU clock. Firmware must periodically reset ("kick" or "pet") the counter before it reaches zero; if the counter expires, hardware immediately asserts a physical reset or trips a fail-safe relay removing power from heaters, lasers, or motors.

- **Fault-to-safe-state latency:** If the watchdog timeout is $T_{\mathrm{wdt}}$ and the downstream electromechanical relay or solid-state interlock takes $t_{\mathrm{relay}}$ to de-energize, worst-case time from firmware hang to physical safe state is:
  $$
  T_{\mathrm{safe}} = T_{\mathrm{wdt}} + t_{\mathrm{relay}}.
  $$
- **Windowed watchdog timers:** A basic watchdog catches *frozen* loops, yet fails if a corrupted runaway loop spins in a tight cycle kicking the watchdog every microsecond! A **windowed watchdog** accepts a kick strictly inside $[T_{\min}, T_{\max}]$, tripping immediately if a kick arrives either too early ($t < T_{\min}$) or too late ($t > T_{\max}$). The acceptance window width is:
  $$
  \Delta T_{\mathrm{win}} = T_{\max} - T_{\min}.
  $$
- **The ISR-kick anti-pattern:** Never kick the hardware watchdog unconditionally inside a high-priority periodic timer ISR! If the main control thread deadlocks on a mutex while hardware interrupts remain enabled, the timer ISR continues happily kicking the watchdog forever, masking the deadlock completely. Correct supervisors collect thread-liveness heartbeats from every critical task (a software "logical AND" barrier) before issuing a single hardware kick.

## Derivation: lease safety margins, fencing tokens, and 2oo3 voting reliability

### 1. Time-based leases versus monotonic fencing tokens

Suppose a distributed Raft coordinator grants a leader an exclusive actuator lease of nominal duration $T_L$. Accounting for worst-case relative clock drift $t_{\mathrm{drift}}$ over the lease window and maximum renewal round-trip plus OS pause latency $t_{\mathrm{pause}}$, the leader's safe operating window before it must renew or halt into safe state is:

$$
T_{\mathrm{safe,lease}} = T_L - t_{\mathrm{pause}} - t_{\mathrm{drift}}.
$$

**Why can client-side leases alone NEVER strictly guarantee split-brain prevention?** Suppose Leader 1 checks its local clock, sees $100\ \mathrm{ms}$ left on its lease, prepares an actuator command, and then freezes for $320\ \mathrm{ms}$ during an unexpected stop-the-world GC pause or OS scheduling stall. During that pause, the lease expires, Leader 2 wins election, and Leader 2 takes control. When Leader 1 unfreezes, its stale in-flight packet arrives at the actuator!

Martin Kleppmann's **fencing token** pattern solves this deterministically: every Raft leadership grant issues a strictly increasing monotonic integer `epoch` (for example, `41`, `42`, `43`, `44`). Every command carries its leader's `epoch`, and the **downstream actuator/storage endpoint itself** persists the highest accepted watermark `max_epoch` and **rejects any message with `epoch < max_epoch`**! Even an arbitrarily long pause on an old leader can never overwrite or actuate past a newer epoch.

### 2. Redundant voting architectures: 1oo2 vs. 2oo3 TMR

When single-channel software/hardware failure rates are unacceptable, supervisory circuits combine independent channels:
- **1oo2 (1-out-of-2 fail-safe):** Either channel can trip the emergency stop (minimizing dangerous missed trips at the cost of higher false-trip rate).
- **2oo3 (2-out-of-3 Triple Modular Redundancy, TMR):** Majority vote across three independent channels tolerates any single-channel fault (either stuck-on or spurious trip). Under idealized independent channel reliability $p$, exact 2oo3 system reliability is the binomial sum of 2-working and 3-working states:

$$
R_{\mathrm{2oo3}}(p) = \binom{3}{2} p^2 (1 - p) + p^3 = 3 p^2 (1 - p) + p^3.
$$

Notice that $R_{\mathrm{2oo3}}(p) > p$ strictly whenever $p > 0.5$ (for example, $p = 0.900 \implies R_{\mathrm{2oo3}} = 97.20\%$), although **common-mode failures** (shared software bug, shared power rail, or shared clock) collapse this independence gain rapidly.

## Fully worked example

Verify five watchdog, fencing, and voting calculations matching Module 15 practice items:

1. **Lease safe operating window:**
   With nominal lease $T_L = 500.0\ \mathrm{ms}$, worst-case clock drift $t_{\mathrm{drift}} = 2.00\ \mathrm{ms}$, and renewal RTT + pause budget $t_{\mathrm{pause}} = 48.0\ \mathrm{ms}$:
   $$
   T_{\mathrm{safe,lease}} = 500.0 - 48.0 - 2.00 = 450.0\ \mathrm{ms}.
   $$
   (For $T_L = 400.0\ \mathrm{ms}$, $t_{\mathrm{drift}} = 2.00\ \mathrm{ms}$, and $t_{\mathrm{pause}} = 38.0\ \mathrm{ms}$, safe window is $360.0\ \mathrm{ms}$.)

2. **Watchdog fault-to-safe-state latency:**
   With hardware watchdog timeout $T_{\mathrm{wdt}} = 15.0\ \mathrm{ms}$ and relay drop-out time $t_{\mathrm{relay}} = 6.50\ \mathrm{ms}$:
   $$
   T_{\mathrm{safe}} = 15.0 + 6.50 = 21.5\ \mathrm{ms}.
   $$

3. **Windowed watchdog acceptance interval width:**
   For valid kick bounds $[T_{\min}, T_{\max}] = [7.50, 12.50]\ \mathrm{ms}$ around a $10.0\ \mathrm{ms}$ loop:
   $$
   \Delta T_{\mathrm{win}} = 12.50 - 7.50 = 5.00\ \mathrm{ms}.
   $$

4. **2oo3 Triple Modular Redundancy reliability:**
   With independent channel reliability $p = 0.900$:
   $$
   R_{\mathrm{2oo3}}(0.900) = 3(0.900)^2(0.100) + (0.900)^3 = 0.243 + 0.729 = 0.972 \implies 97.20\%.
   $$

5. **Fencing-token stale-leader audit:**
   Leader 1 stalls holding `epoch = 41` while the cluster advances through failovers to actuator watermark `epoch = 44`. The stale packet trails the monotonic watermark by:
   $$
   \Delta \mathrm{epoch} = 44 - 41 = 3.0\ \mathrm{epochs},
   $$
   and is unconditionally dropped by the downstream actuator controller.

## Regimes, failure modes, and model limitations

- **Common-cause failures invalidate independent $3p^2(1-p)+p^3$ math:** Running three identical copies of the same firmware binary on three identical MCUs still fails simultaneously on a single deterministic division-by-zero bug or shared power brownout. Real safety-instrumented systems require hardware/software diversity, diagnostic coverage proofs, and formal Beta-factor common-cause modeling.
- **Actuator-side non-volatile epoch storage:** If an actuator reboots and forgets its highest `max_epoch` in volatile RAM, an old delayed packet could sneak through after reboot unless `max_epoch` is persisted or re-fenced during bus initialization.
- **Strict non-safety-critical scope boundary:** This synthetic educational treatment provides **NO** IEC 61508 SIL rating, **NO** ISO 26262 ASIL compliance, **NO** DO-178C airborne software assurance, and **NO** IEC 62304 medical-device validation, and must never be deployed to protect real human operators, hazardous chemicals, lasers, or physical laboratory equipment.

This reading belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. All timing figures are `synthetic-original` teaching models; this material is unreviewed, formative-only, strictly non-operational, and provides NO DO-178C, IEC 62304, ISO 26262, or IEC 61508 safety-critical certification and no academic credit.
