# Energy-Delay Budgeting, Dynamic Voltage-Frequency Scaling, and Sleep Duty-Cycle Lifetime

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

## 1. CMOS Dynamic Switching Power vs. Static Leakage

Battery-powered and thermally constrained embedded systems are governed by two physical power components in CMOS logic:
1. **Dynamic switching power ($P_{\text{dyn}}$):** Charging and discharging effective switched capacitance $C_{\text{eff}}$ at switching activity factor $\alpha \in (0, 1]$, supply voltage $V_{DD}$, and clock frequency $f_{\text{clk}}$:
   $$P_{\text{dyn}} = \alpha C_{\text{eff}} V_{DD}^2 f_{\text{clk}} = C_{\text{dyn}} V_{DD}^2 f_{\text{clk}},$$
   where $C_{\text{dyn}} = \alpha C_{\text{eff}}$ is the effective capacitance per clock cycle.
2. **Static leakage power ($P_{\text{leak}}$):** Subthreshold and gate-tunneling currents persist whenever power rails are energized:
   $$P_{\text{leak}} = V_{DD} \cdot I_{\text{leak}}(T, V_{DD}),$$
   rising exponentially with junction temperature $T$.

Total active power is $P_{\text{act}} = P_{\text{dyn}} + P_{\text{leak}}$. Notice the crucial distinction between **power** (watts) and **energy** (joules) for a fixed workload requiring $N_{\text{cyc}} = \text{IC} \cdot \text{CPI}$ clock cycles ($T_{\text{task}} = N_{\text{cyc}} / f_{\text{clk}}$):

$$E_{\text{task}} = P_{\text{act}} \cdot T_{\text{task}} = C_{\text{dyn}} V_{DD}^2 N_{\text{cyc}} + P_{\text{leak}} \cdot \frac{N_{\text{cyc}}}{f_{\text{clk}}}.$$

**Key insight:** Halving $f_{\text{clk}}$ *at constant $V_{DD}$* cuts dynamic *power* in half, but leaves dynamic *energy* $C_{\text{dyn}} V_{DD}^2 N_{\text{cyc}}$ completely unchanged—and actually **increases** total energy per task because the processor stays awake twice as long burning $P_{\text{leak}}$!

## 2. Dynamic Voltage-Frequency Scaling (DVFS) and Race-to-Sleep

Because CMOS gate delay scales roughly inversely with $(V_{DD} - V_{\text{th}})$, lowering clock frequency $f_{\text{clk}}$ permits **Dynamic Voltage-Frequency Scaling (DVFS)**—simultaneously stepping down $V_{DD}$—which yields quadratic dynamic energy savings ($E_{\text{dyn}} \propto V_{DD}^2$).

To balance speed and energy jointly, architects evaluate the **Energy-Delay Product (EDP)**:

$$\text{EDP} = E_{\text{task}} \cdot T_{\text{task}}.$$

When is **DVFS (run slow at lower $V_{DD}$)** superior to **race-to-sleep (run fast at high $V_{DD}$, then enter deep sleep)**?
- If static active leakage $P_{\text{leak}}$ (plus always-on analog/crystal bias power during active mode) is small relative to $P_{\text{dyn}}$, lowering $(V_{DD}, f_{\text{clk}})$ via DVFS down to the task's real-time deadline minimizes total energy.
- Conversely, if active static overhead $P_{\text{leak}}$ is large and deep-sleep retention power $P_{\text{sleep}} \ll P_{\text{act}}$, running at maximum efficiency to finish early and entering deep sleep ("race-to-sleep") beats running slowly at high leakage!

## 3. Duty-Cycled Average Current and Battery Lifetime

In periodic sensing nodes waking for active duration $t_{\text{act}}$ every period $T_{\text{cyc}}$ (duty cycle $d_{\text{act}} = t_{\text{act}} / T_{\text{cyc}}$) and entering deep sleep for $1 - d_{\text{act}}$, average current draw is:

$$I_{\text{avg}} = d_{\text{act}} I_{\text{act}} + (1 - d_{\text{act}}) I_{\text{sleep}}.$$

For a battery with usable derated capacity $C_{\text{batt}}$ ($\text{mAh}$), estimated analytical runtime is:

$$T_{\text{life}} = \frac{C_{\text{batt}}}{I_{\text{avg}}} \quad [\text{h}].$$

When $d_{\text{act}} \ll 1$, sleep current $I_{\text{sleep}}$ often dominates total energy: at $d_{\text{act}} = 0.005$ ($0.5\%$), reducing $I_{\text{act}}$ from $20\text{ mA}$ to $10\text{ mA}$ saves $0.050\text{ mA}$ average, whereas reducing $I_{\text{sleep}}$ from $200\,\mu\text{A}$ ($0.200\text{ mA}$) to $10\,\mu\text{A}$ saves $0.189\text{ mA}$ average—nearly $4\times$ more impact!

## 4. Worked Example: Synthetic Low-Power Node `PowerNode-E12`

Evaluate `PowerNode-E12` with effective switched capacitance $C_{\text{dyn}} = 0.250\text{ nF}$ ($2.50 \times 10^{-10}\text{ F}$) executing a $N_{\text{cyc}} = 4.00 \times 10^{6}$ cycle workload every $T_{\text{cyc}} = 1.00\text{ s}$ period. Compare two operating modes:
- **Mode H (High-V, race-to-sleep):** $V_{DD} = 1.80\text{ V}$, $f_{\text{clk}} = 80.0\text{ MHz}$, $P_{\text{leak}} = 12.0\text{ mW}$, deep sleep $P_{\text{sleep}} = 0.060\text{ mW}$.
- **Mode L (DVFS low-V):** $V_{DD} = 1.20\text{ V}$, $f_{\text{clk}} = 20.0\text{ MHz}$, $P_{\text{leak}} = 5.0\text{ mW}$, deep sleep $P_{\text{sleep}} = 0.060\text{ mW}$.

1. **Dynamic and total active power in Mode H:**
   $$P_{\text{dyn},H} = (2.50 \times 10^{-10}) \times (1.80)^2 \times (8.00 \times 10^{7}) = 0.0648\text{ W} = 64.8\text{ mW},$$
   giving $P_{\text{act},H} = 64.8 + 12.0 = 76.8\text{ mW}$. Active duration is $t_{\text{act},H} = (4.00 \times 10^{6}) / (8.00 \times 10^{7}) = 0.0500\text{ s}$ ($50.0\text{ ms}$), and sleep duration is $0.950\text{ s}$. Total energy per $1.00\text{ s}$ cycle:
   $$E_{\text{cyc},H} = 76.8\text{ mW} \times 0.050\text{ s} + 0.060\text{ mW} \times 0.950\text{ s} = 3.840 + 0.057 = 3.897\text{ mJ}.$$
2. **Mode L comparison:**
   $$P_{\text{dyn},L} = (2.50 \times 10^{-10}) \times (1.20)^2 \times (2.00 \times 10^{7}) = 7.20\text{ mW},$$
   so $P_{\text{act},L} = 7.20 + 5.00 = 12.20\text{ mW}$ over $t_{\text{act},L} = 0.200\text{ s}$ ($200.0\text{ ms}$), plus $0.800\text{ s}$ sleep:
   $$E_{\text{cyc},L} = 12.20 \times 0.200 + 0.060 \times 0.800 = 2.440 + 0.048 = 2.488\text{ mJ}.$$
   DVFS saves $36.2\%$ energy per cycle while still finishing well inside $1.00\text{ s}$.
3. **Battery lifetime example:** If a duty-cycled system draws $I_{\text{act}} = 40.0\text{ mA}$ for $d_{\text{act}} = 0.050$ ($5.0\%$) and $I_{\text{sleep}} = 0.100\text{ mA}$ for $95.0\%$, then $I_{\text{avg}} = 0.05(40.0) + 0.95(0.100) = 2.095\text{ mA}$. On a derated $1047.5\text{ mAh}$ cell, $T_{\text{life}} = 1047.5 / 2.095 = 500.0\text{ h}$.

## 5. Model Assumptions and Non-Operational Boundaries

Energy models assume zero DC-DC converter efficiency variation across load currents, constant temperature leakage, and instantaneous wakeup/PLL-lock transitions. Battery lifetime ignores Peukert rate-capacity nonlinearities, self-discharge, and cold-temperature voltage sag. No power-IC schematic or battery certification claim is provided.
