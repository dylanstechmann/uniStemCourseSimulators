# Case Analysis: Timing Degeneracy, Glitch Masking, and Model Identifiability

**Course:** Digital Logic and Computer Interfaces (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no silicon sign-off, certification, or clinical claims.

## 1. Non-Uniqueness in Scalar Timing and Power Measurements

Matching a single scalar measurement rarely identifies the underlying physical parameters of a digital circuit:
- **Setup $f_{\max}$ degeneracy:** Observing a register-to-register path just pass setup at $T_{\text{clk}} = 8.00\text{ ns}$ constrains only the sum $t_{pcq} + t_{pd,\text{logic}} + t_{su} - t_{\text{skew}} = 8.00\text{ ns}$. Two different circuits—Model $M_1$ ($t_{pd} = 7.00\text{ ns}$, $t_{\text{skew}} = 0.00\text{ ns}$, $t_{pcq}+t_{su} = 1.00\text{ ns}$) and Model $M_2$ ($t_{pd} = 7.40\text{ ns}$, $t_{\text{skew}} = +0.40\text{ ns}$, $t_{pcq}+t_{su} = 1.00\text{ ns}$)—exhibit identical $f_{\max} = 125.0\text{ MHz}$ yet possess radically different hold-time margins! If $t_{ccq} + t_{cd} = 0.65\text{ ns}$ and $t_h = 0.30\text{ ns}$, $M_1$ has healthy $+0.35\text{ ns}$ hold slack while $M_2$ fails hold at $-0.05\text{ ns}$ regardless of clock speed.
- **Lumped power degeneracy:** A scalar power reading $P_{\text{tot}} = \alpha C_{\text{eff}} V_{DD}^2 f + P_{\text{leak}}$ cannot separate idle leakage $P_{\text{leak}}$ from active switching $\alpha C_{\text{eff}}$, nor separate intended functional transitions from combinational glitch activity.
- **Single-frequency CDC degeneracy:** Measuring one synchronizer failure rate at a single clock frequency $f_c$ cannot separately determine the aperture constant $T_0$ and exponential time constant $\tau$.

## 2. Orthogonal Perturbations That Break Parameter Degeneracy

To isolate individual timing, power, and metastability terms mathematically, design orthogonal perturbations:
1. **Frequency-sweep power regression:** Measuring $P_{\text{tot}}(f)$ across multiple clock frequencies at fixed $V_{DD}$ yields slope $\alpha C_{\text{eff}} V_{DD}^2$ and zero-frequency intercept $P_{\text{leak}}$; varying $V_{DD}$ further separates quadratic dynamic power from subthreshold leakage.
2. **Controlled capture-clock skew sweep (or hold vs. setup margin comparison):** Varying launch-capture skew $\Delta t_{\text{skew}}$ shifts setup slack by $+\Delta t_{\text{skew}}$ and hold slack by $-\Delta t_{\text{skew}}$ in opposite directions, breaking the $(t_{pd}, t_{\text{skew}})$ degeneracy cleanly.
3. **Log-MTBF vs. resolution-time sweep:** Plotting $\ln(\text{MTBF} \cdot f_c \cdot f_d)$ against $t_r = 1/f_c - t_{su,\text{sync}}$ yields a straight line of slope $1/\tau$ and intercept $-\ln(T_0)$, uniquely identifying both $\tau$ and $T_0$.

## 3. Worked Example: Breaking Setup Skew and CDC Degeneracy

Compare two synthetic interface models $C_1$ and $C_2$ that both achieve $T_{\text{clk},\min} = 8.00\text{ ns}$ ($f_{\max} = 125.0\text{ MHz}$) when $t_{pcq} + t_{su} = 0.80\text{ ns}$:
- Model $C_1$: $t_{pd,\text{logic}} = 7.20\text{ ns}$, $t_{\text{skew}} = 0.00\text{ ns}$, $t_{ccq} + t_{cd} = 0.70\text{ ns}$, $t_h = 0.30\text{ ns}$.
- Model $C_2$: $t_{pd,\text{logic}} = 7.60\text{ ns}$, $t_{\text{skew}} = +0.40\text{ ns}$, $t_{ccq} + t_{cd} = 0.70\text{ ns}$, $t_h = 0.30\text{ ns}$.

1. **Setup check (degenerate):** Both give $T_{\text{clk},\min} = 0.80 + 7.20 - 0.00 = 8.00\text{ ns}$ and $0.80 + 7.60 - 0.40 = 8.00\text{ ns}$.
2. **Hold check (separating):** $C_1$ gives $\Delta t_h = 0.70 - (0.30 + 0.00) = +0.40\text{ ns}$, whereas $C_2$ gives $\Delta t_h = 0.70 - (0.30 + 0.40) = 0.00\text{ ns}$ (zero hold margin, failing under $+0.05\text{ ns}$ jitter).
3. **CDC identification check:** Measuring $\text{MTBF}_a = 100\text{ s}$ at $t_{r,a} = 4.00\text{ ns}$ ($f_c = 240\text{ MHz}$, $f_d = 10\text{ MHz}$) and $\text{MTBF}_b = 14{,}841\text{ s}$ at $t_{r,b} = 5.00\text{ ns}$ ($f_c = 193\text{ MHz}$, $f_d = 10\text{ MHz}$) isolates $\tau = \frac{5.00 - 4.00}{\ln(14841 \times 193 / (100 \times 240))} = \frac{1.00}{4.782} = 0.209\text{ ns}$.

## 4. Model Assumptions and Scope Boundaries

Mathematical parameter identifiability on synthetic equations does not substitute for empirical silicon characterization, process-voltage-temperature (PVT) corner sign-off, safety-critical hardware certification (DO-254/IEC 61508), clinical translation, FDA regulatory approval, or human dosing claims.
