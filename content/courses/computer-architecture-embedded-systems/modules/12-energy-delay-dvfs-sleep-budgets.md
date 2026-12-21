# Energy-Delay Budgeting, Dynamic Voltage-Frequency Scaling, and Sleep Duty-Cycle Lifetime

**Course:** Computer Engineering: Architecture, Real-Time Firmware & Hardware Interfaces (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic analytical reading with no hardware certification, clinical, or operational fabrication claims.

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

## 4. First-Principles Derivation

### A. CMOS Cubic Dynamic Power-Frequency Scaling ($P_{\mathrm{dyn}} \propto f^3$)

When a CMOS inverter charges load capacitance $C$ from $0$ to $V_{DD}$ through a PMOS pull-up transistor, the supply delivers total charge $Q = C V_{DD}$ and draws energy $E_{\mathrm{rail}} = \int_{0}^{\infty} V_{DD}\,i(t)\,dt = V_{DD} \int_{0}^{V_{DD}} C\,dv = C V_{DD}^2$. Half of this energy ($\frac{1}{2} C V_{DD}^2$) dissipates as heat in the PMOS channel during the $0 \to 1$ transition, and the remaining $\frac{1}{2} C V_{DD}^2$ stored on $C$ dissipates in the NMOS channel during the $1 \to 0$ discharge—independent of transistor resistance! With average $0 \to 1$ switching probability $\alpha$ per clock cycle at frequency $f$, dynamic power is $P_{\mathrm{dyn}} = \alpha C V_{DD}^2 f = C_{\mathrm{dyn}} V_{DD}^2 f$.

In the velocity-saturated (or linear-regime) CMOS timing approximation where threshold voltage $V_{\mathrm{th}} \ll V_{DD}$, maximum safe clock frequency scales approximately linearly with supply voltage ($f \propto V_{DD}$, or $V_{DD} = \kappa f$). Substituting $V_{DD} = \kappa f$ into $P_{\mathrm{dyn}}$ yields the famous **cubic power–frequency law**:

$$P_{\mathrm{dyn}}(f) = C_{\mathrm{dyn}} (\kappa f)^2 f = C_{\mathrm{dyn}} \kappa^2 f^3 \propto f^3, \qquad E_{\mathrm{dyn}}(f) = C_{\mathrm{dyn}} \kappa^2 N_{\mathrm{cyc}} f^2 \propto f^2.$$

Consequently, cutting both frequency and voltage in half reduces dynamic power by $8\times$ and reduces dynamic energy per fixed-cycle task by $4\times$.

### B. Energy-Delay Product ($\mathrm{EDP}$) Minimization

For a fixed $N_{\mathrm{cyc}}$-cycle workload running at $(V, f)$ with delay $T = N_{\mathrm{cyc}} / f$ and negligible leakage, dynamic energy is $E = C_{\mathrm{dyn}} V^2 N_{\mathrm{cyc}}$, giving:

$$\mathrm{EDP} = E \cdot T = \frac{C_{\mathrm{dyn}} V^2 N_{\mathrm{cyc}}^2}{f(V)}.$$

Using the Sakurai–Newton alpha-power CMOS frequency model $f(V) = k_f (V - V_{\mathrm{th}})^{\beta} / V$ (with velocity-saturation index $\beta \in [1, 2]$; $\beta = 1$ in deep submicron short-channel devices, $\beta = 2$ in ideal long-channel quadratic MOSFETs), $\mathrm{EDP}(V) \propto V^3 / (V - V_{\mathrm{th}})^{\beta}$. Setting $d(\mathrm{EDP})/dV = 0$:

$$\frac{3 V^2 (V - V_{\mathrm{th}})^{\beta} - \beta V^3 (V - V_{\mathrm{th}})^{\beta - 1}}{(V - V_{\mathrm{th}})^{2\beta}} = 0 \implies 3(V - V_{\mathrm{th}}) = \beta V \implies V_{\mathrm{EDP}}^* = \frac{3}{3 - \beta} V_{\mathrm{th}}.$$

For long-channel $\beta = 2$, $V_{\mathrm{EDP}}^* = 3 V_{\mathrm{th}}$; for short-channel $\beta = 1$, $V_{\mathrm{EDP}}^* = 1.5 V_{\mathrm{th}}$, demonstrating mathematically why scaling $V_{DD}$ too close to $V_{\mathrm{th}}$ causes delay $T$ to explode faster than $V^2$ falls, worsening $\mathrm{EDP}$.

### C. Race-to-Sleep vs. DVFS Crossover Condition with Leakage Power

Compare executing $N_{\mathrm{cyc}}$ cycles within frame period $T_{\mathrm{cyc}}$ under two operating points that both return to deep sleep ($P_{\mathrm{sleep}}$) upon completion:
- **Mode H (race-to-sleep):** high point $(V_H, f_H)$, active duration $t_H = N_{\mathrm{cyc}} / f_H$, leakage $P_{\mathrm{leak},H}$.
- **Mode L (DVFS):** lower point $(V_L, f_L)$ with $V_L < V_H$ and $f_L < f_H$, active duration $t_L = N_{\mathrm{cyc}} / f_L > t_H$, leakage $P_{\mathrm{leak},L}$.

For each mode $m \in \{H, L\}$, total cycle energy is $E_m = C_{\mathrm{dyn}} V_m^2 N_{\mathrm{cyc}} + (P_{\mathrm{leak},m} - P_{\mathrm{sleep}}) t_m + P_{\mathrm{sleep}} T_{\mathrm{cyc}}$. When active static/bias overhead is approximately constant across active modes ($P_{\mathrm{leak},H} \approx P_{\mathrm{leak},L} = P_{\mathrm{leak}}$, e.g., always-on PLL, crystal oscillator, and regulator quiescent draw), setting $E_H = E_L$ solves for the exact **leakage crossover threshold** $P_{\mathrm{leak}}^*$:

$$C_{\mathrm{dyn}} \left(V_H^2 - V_L^2\right) N_{\mathrm{cyc}} = \left(P_{\mathrm{leak}}^* - P_{\mathrm{sleep}}\right)\left(\frac{N_{\mathrm{cyc}}}{f_L} - \frac{N_{\mathrm{cyc}}}{f_H}\right) \implies P_{\mathrm{leak}}^* = P_{\mathrm{sleep}} + \frac{C_{\mathrm{dyn}}\left(V_H^2 - V_L^2\right)}{\frac{1}{f_L} - \frac{1}{f_H}}.$$

- If $P_{\mathrm{leak}} < P_{\mathrm{leak}}^*$, **DVFS (Mode L) wins** because quadratic dynamic savings outweigh the extra time spent burning $P_{\mathrm{leak}}$.
- If $P_{\mathrm{leak}} > P_{\mathrm{leak}}^*$, **race-to-sleep (Mode H) wins** because shutting down static/analog bias rails early saves more energy than lowering $V_{DD}^2$.

### D. Duty-Cycled Battery Lifetime with Wakeup Transition Overhead

Accounting for finite wakeup/sleep transition energy $E_{\mathrm{wake}} = V_{DD} Q_{\mathrm{wake}}$ (PLL lock, flash charge-pump startup, and context restore) occurring once per period $T_{\mathrm{cyc}}$, the exact average current draw over a full cycle is:

$$I_{\mathrm{avg}} = \frac{I_{\mathrm{act}} t_{\mathrm{act}} + I_{\mathrm{sleep}}(T_{\mathrm{cyc}} - t_{\mathrm{act}} - t_{\mathrm{wake}}) + Q_{\mathrm{wake}}}{T_{\mathrm{cyc}}}, \qquad T_{\mathrm{life}} = \frac{C_{\mathrm{batt}}}{I_{\mathrm{avg}}}.$$

Moreover, entering deep sleep only saves net energy over staying in light idle ($P_{\mathrm{idle}}$) when sleep duration exceeds the **break-even sleep time** $t_{\mathrm{BE}} = E_{\mathrm{wake}} / (P_{\mathrm{idle}} - P_{\mathrm{sleep}})$.

### E. Quantitative Scaling & Regime Comparison

| Power Management Strategy | Governing Scaling / Threshold | Optimal Operating Regime | Failure / Suboptimal Trap |
| --- | --- | --- | --- |
| Frequency-only scaling (fixed $V_{DD}$) | $E_{\mathrm{task}} = C_{\mathrm{dyn}} V^2 N_{\mathrm{cyc}} + P_{\mathrm{leak}} N_{\mathrm{cyc}}/f$ | Thermal-cap throttling only | Strictly *increases* total task energy |
| Joint DVFS ($V \propto f$) | $P_{\mathrm{dyn}} \propto f^3$, $E_{\mathrm{dyn}} \propto f^2$ | Low active leakage ($P_{\mathrm{leak}} < P_{\mathrm{leak}}^*$) | Scaling $V \to V_{\mathrm{th}}$ blows up $\mathrm{EDP}$ & deadlines |
| Race-to-sleep (high $f_H$, deep sleep) | Wins iff $P_{\mathrm{leak}} > P_{\mathrm{sleep}} + \frac{C_{\mathrm{dyn}}(V_H^2 - V_L^2)}{1/f_L - 1/f_H}$ | High active bias/leakage + low $P_{\mathrm{sleep}}$ | Wasted wakeup energy if $t_{\mathrm{sleep}} < t_{\mathrm{BE}}$ |
| Ultra-low duty cycling ($d_{\mathrm{act}} \ll 1$) | $I_{\mathrm{avg}} \approx d_{\mathrm{act}} I_{\mathrm{act}} + I_{\mathrm{sleep}} + Q_{\mathrm{wake}}/T_{\mathrm{cyc}}$ | Periodic sensing nodes | Unchecked $I_{\mathrm{sleep}}$ or leaky GPIO pull-ups |

## 5. Worked Example: Synthetic Low-Power Node `PowerNode-E12`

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

## 6. Model Breakdown & Microarchitectural Confounders

First-order CMOS power and battery models break down across four coupled hardware effects: **exponential thermal runaway** in subthreshold leakage ($I_{\mathrm{leak}} \propto e^{-q V_{\mathrm{th}} / (n k_B T)}$ doubles roughly every $10\text{–}15\,^\circ\mathrm{C}$ rise in junction temperature), **DC-DC buck converter light-load efficiency drop** (a $92\%$-efficient converter at $50\text{ mA}$ can fall below $40\%$ at $50\,\mu\mathrm{A}$ unless pulse-frequency modulation activates), **memory-bound DVFS insensitivity** (lowering CPU clock frequency slows compute cycles proportionally while off-chip DRAM latency stays constant in nanoseconds, altering $t_{\mathrm{act}}$ sublinearly), and **nonlinear Peukert discharge / cell self-discharge** that erodes multi-year coin-cell runtimes under pulsed RF/sensor loads. No power-IC schematic, battery certification, or functional-safety claim (no ISO 26262, DO-178C, IEC 61508, or clinical claim) is implied.
