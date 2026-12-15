# Clock Trees, PLL Multiplication, Prescalers, and Hardware Timer/PWM Resolution

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Oscillator Sources, PLL Synthesis, and Clock-Tree Division

Every synchronous microcontroller subsystem derives its state transitions from a clock tree rooted at either an internal RC oscillator (fast startup, typical $\pm 1\%$ to $\pm 2\%$ tolerance across voltage and temperature) or an external quartz crystal (HSE, typical $\pm 10$ to $\pm 50\text{ ppm}$ stability). Because high-speed internal logic often runs faster than a $4\text{–}25\text{ MHz}$ crystal, a Phase-Locked Loop (PLL) multiplies the reference frequency $f_{\text{ref}}$ via programmable integer dividers:

$$f_{\text{vco}} = f_{\text{ref}} \cdot \frac{N_{\text{mul}}}{M_{\text{div}}}, \qquad f_{\text{sys}} = \frac{f_{\text{vco}}}{P_{\text{div}}}, \qquad f_{\text{tim}} = \frac{f_{\text{sys}}}{D_{\text{bus}}} \cdot K_{\text{apb}}.$$

Here $M_{\text{div}} \ge 1$ scales the input into the Phase-Frequency Detector (PFD) window (typically $1\text{–}2\text{ MHz}$ to bound phase noise), $N_{\text{mul}}$ sets the Voltage-Controlled Oscillator (VCO) frequency inside its lock range, $P_{\text{div}}$ produces the CPU system clock $f_{\text{sys}}$, and peripheral bus prescalers ($D_{\text{bus}}$, plus timer multiplier $K_{\text{apb}} \in \{1, 2\}$) deliver the timer input clock $f_{\text{tim}}$.

## 2. Timer Prescalers, Auto-Reload Periods, and Edge-Aligned vs. Center-Aligned PWM

A hardware up-counter driven by $f_{\text{tim}}$ divides the incoming clock by integer $(PSC + 1)$ (where $PSC \in \{0, 1, \dots, 65535\}$ is the 16-bit prescaler register) to produce the counter tick frequency $f_{\text{cnt}}$:

$$f_{\text{cnt}} = \frac{f_{\text{tim}}}{PSC + 1}, \qquad T_{\text{tick}} = \frac{1}{f_{\text{cnt}}} = \frac{PSC + 1}{f_{\text{tim}}}.$$

In **edge-aligned PWM** (up-counting from $0$ through $ARR$), one complete period spans $(ARR + 1)$ ticks, giving PWM frequency and duty cycle (for capture-compare register $0 \le CCR \le ARR + 1$):

$$f_{\text{pwm,edge}} = \frac{f_{\text{tim}}}{(PSC + 1)(ARR + 1)}, \qquad D = \frac{CCR}{ARR + 1}.$$

Notice a fundamental design coupling: the number of distinct duty-cycle steps is $N_{\text{steps}} = ARR + 1$, so the **duty-cycle resolution in bits** is $B_{\text{pwm}} = \log_2(ARR + 1)$. Rearranging yields the **resolution–frequency ceiling**:

$$f_{\text{pwm,edge}} \cdot 2^{B_{\text{pwm}}} = \frac{f_{\text{tim}}}{PSC + 1} \le f_{\text{tim}}.$$

Thus, at a fixed $f_{\text{tim}} = 72\text{ MHz}$ and $PSC = 0$, achieving $12$-bit duty resolution ($4096$ steps) caps edge-aligned PWM frequency at $72\text{ MHz} / 4096 = 17.58\text{ kHz}$; demanding $100\text{ kHz}$ PWM forces $ARR + 1 \le 720$ ($9.49\text{ bits}$).

In **center-aligned (up/down) PWM**, the counter ramps $0 \to ARR \to 0$, doubling the period to $2 \cdot ARR$ ticks for the same $ARR$ (when $ARR \ge 1$), halving $f_{\text{pwm,center}} = f_{\text{cnt}} / (2 \cdot ARR)$ while reducing harmonic sidebands in motor-drive and power-stage switching.

## 3. Input Capture Quantization and Preload Synchronization

When measuring an external pulse period $T_{\text{sig}}$ via input capture, two edge timestamps are latched to integer counter ticks, giving worst-case $\pm 1$ tick quantization uncertainty ($\pm T_{\text{tick}}$) on the difference. At signal frequency $f_{\text{sig}}$, fractional frequency error scales as $\varepsilon_{\text{quant}} \approx f_{\text{sig}} / f_{\text{cnt}}$. Choosing $PSC$ too large inflates $T_{\text{tick}}$ and degrades high-frequency precision, whereas choosing $PSC = 0$ on a 16-bit timer ($ARR_{\max} = 65535$) limits maximum un-overflowed period to $65536 / f_{\text{tim}}$. Updating $ARR$ or $CCR$ mid-cycle without shadow preload buffering risks missing a compare match for an entire $65536$-tick wrap-around; enabling shadow registers defers updates cleanly to the next update event (`UEV`).

## 4. Worked Example: Synthetic PLL, PWM Period, and Resolution Budget

Suppose a synthetic microcontroller uses an $8.00\text{ MHz}$ HSE crystal with $M_{\text{div}} = 4$, $N_{\text{mul}} = 96$, $P_{\text{div}} = 2$, and timer bus clock equal to $f_{\text{sys}}$ ($D_{\text{bus}} = 1$, $K_{\text{apb}} = 1$). We require an edge-aligned PWM carrier at exact $f_{\text{pwm}} = 20.0\text{ kHz}$ with maximum possible duty resolution and a target duty cycle of $37.5\%$.

1. **System and Timer Clock:** $f_{\text{vco}} = 8.00 \times (96 / 4) = 192.0\text{ MHz}$, so $f_{\text{tim}} = f_{\text{sys}} = 192.0 / 2 = 96.0\text{ MHz}$.
2. **Maximizing Resolution:** Setting $PSC = 0$ maximizes $N_{\text{steps}} = ARR + 1 = \frac{96.0 \times 10^6}{1 \times 20{,}000} = 4800$ ticks, so $ARR = 4799$.
3. **Effective Resolution and Compare Register:** $B_{\text{pwm}} = \log_2(4800) = 12.23\text{ bits}$, and $CCR = 0.375 \times 4800 = 1800$ counts (exact $37.50\%$ duty cycle).

## 5. Model Assumptions and Scope Boundaries

Calculations assume zero VCO cycle-to-cycle phase jitter and negligible crystal thermal drift relative to one timer tick. High-power inverter dead-time insertion and gate-driver switching safety protections are outside this synthetic timing model.
