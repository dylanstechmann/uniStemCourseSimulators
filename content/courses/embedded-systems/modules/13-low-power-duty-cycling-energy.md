# Low-Power Duty Cycling, Sleep State Transitions, and Battery Lifetime Budgets

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Active vs. Sleep Duty Cycling and Wake-Up Energy Overhead

Battery-powered wireless sensors and edge loggers spend $>98\%$ of wall-clock time in deep-sleep retention modes (`STOP` / `Standby`) drawing microamps ($I_{\text{sleep}}$), waking periodically every cycle $T_{\text{cycle}}$ for a short active burst of duration $t_{\text{act}}$ at current $I_{\text{act}}$. Accounting additionally for the clock-stabilization and wake-up transition burst of duration $t_{\text{wake}}$ and current $I_{\text{wake}}$ (or discrete wake charge $Q_{\text{wake}}$), the **time-averaged current** is:

$$I_{\text{avg}} = \frac{I_{\text{act}}\,t_{\text{act}} + Q_{\text{wake}} + I_{\text{sleep}}\,\left(T_{\text{cycle}} - t_{\text{act}} - t_{\text{wake}}\right)}{T_{\text{cycle}}}, \qquad d_{\text{act}} = \frac{t_{\text{act}}}{T_{\text{cycle}}}.$$

When $t_{\text{wake}}$ is folded into $t_{\text{act}}$, this simplifies to $I_{\text{avg}} = d_{\text{act}} I_{\text{act}} + (1 - d_{\text{act}}) I_{\text{sleep}}$. Notice a counterintuitive **race-to-sleep** principle: if dynamic CMOS CPU energy per instruction scales as $E_{\text{dyn}} \propto C_{\text{eff}} V_{DD}^2$ (independent of clock frequency $f$ at fixed $V_{DD}$), running the CPU *faster* at the same voltage finishes fixed work $W_{\text{cycles}}$ sooner ($t_{\text{act}} = W_{\text{cycles}}/f$), reducing the time spent paying static baseline peripheral/core current $I_{\text{static}}$ during active mode! Conversely, if lowering $f$ permits lowering $V_{DD}$ (Dynamic Voltage and Frequency Scaling, DVFS), dynamic energy drops quadratically with $V_{DD}^2$.

## 2. Sleep-Entry Break-Even Time and Derated Battery Runtime

Transitioning into and out of deep sleep incurs extra energy overhead $E_{\text{wake}} = V_{DD}(I_{\text{wake}} - I_{\text{sleep}}) t_{\text{wake}}$ (plus oscillator startup and context save/restore). Entering deep sleep saves net energy over staying in light-idle mode ($P_{\text{idle}}$) only when the idle gap $t_{\text{gap}}$ exceeds the **break-even duration**:

$$t_{\text{be}} = \frac{E_{\text{wake}}}{P_{\text{idle}} - P_{\text{sleep}}}.$$

Given a primary cell or battery pack of nominal capacity $C_{\text{nom}}$ (in $\text{mAh}$) derated by usable fraction $\eta_{\text{bat}} \in (0, 1]$ (accounting for self-discharge, cutoff voltage, and low-temperature capacity loss), estimated runtime is:

$$T_{\text{life}} = \frac{\eta_{\text{bat}}\,C_{\text{nom}}}{I_{\text{avg}}} \quad [\text{h}].$$

## 3. Worked Example: Synthetic Sensor Node Duty Cycle and Break-Even Analysis

Consider a synthetic $3.30\text{ V}$ wireless sensor node running on a $2400\text{ mAh}$ primary lithium cell derated to $\eta_{\text{bat}} = 0.85$ (`2040 mAh` usable). Every $T_{\text{cycle}} = 10.0\text{ s}$ (`10,000 ms`), the node spends $t_{\text{act}} = 25.0\text{ ms}$ sampling and transmitting at $I_{\text{act}} = 18.0\text{ mA}$, consumes wake-up overhead $Q_{\text{wake}} = 0.050\text{ mA}\cdot\text{s}$ (`50 uC`) during $t_{\text{wake}} = 5.0\text{ ms}$, and sleeps for the remaining $9.970\text{ s}$ at $I_{\text{sleep}} = 4.00\text{ }\mu\text{A} = 0.00400\text{ mA}$.

1. **Average Current:**
   $$I_{\text{avg}} = \frac{(18.0\text{ mA})(0.0250\text{ s}) + 0.050\text{ mA}\cdot\text{s} + (0.00400\text{ mA})(9.970\text{ s})}{10.0\text{ s}} = \frac{0.450 + 0.050 + 0.03988}{10.0} = 0.05399\text{ mA} = 53.99\text{ }\mu\text{A}.$$
2. **Estimated Battery Lifetime:** $T_{\text{life}} = \frac{2040\text{ mAh}}{0.05399\text{ mA}} = 37{,}786\text{ h} \approx 4.31\text{ years}$.
3. **Sleep Break-Even Time:** If light-idle draws $P_{\text{idle}} = 6.60\text{ mW}$ (`2.0 mA` at `3.3 V`), deep-sleep draws $P_{\text{sleep}} = 13.2\text{ }\mu\text{W}$, and entering deep sleep costs $E_{\text{wake}} = 3.30\text{ V} \times 50\text{ }\mu\text{C} = 165\text{ }\mu\text{J}$, then $t_{\text{be}} = \frac{165\times 10^{-6}}{0.00660 - 0.0000132} = 0.02505\text{ s} = 25.05\text{ ms}$.

## 4. Model Assumptions and Scope Boundaries

Linear charge-averaging assumes flat battery terminal voltage until cutoff and ignores high-current pulsed ESR voltage droop (which can trip brown-out reset prematurely in cold environments). Cell chemistry thermal runaway and regulatory transport compliance are out of scope.
