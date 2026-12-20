# Clock Trees, PLL Multiplication, Prescalers, and Hardware Timer/PWM Resolution

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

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

## 4. First-Principles Derivation

### A. PLL Phase-Lock Frequency Synthesis and Loop Constraints

An integer-$N$ PLL is a negative-feedback phase-control loop consisting of an input pre-divider $M$, a phase-frequency detector (PFD) with charge pump gain $K_{\text{pd}}$, a low-pass loop filter $F(s)$ containing an integrator pole at $s = 0$, a voltage-controlled oscillator with linearized sensitivity $K_{\text{vco}}$ ($\text{rad}/(\text{s}\cdot\text{V})$), a feedback divider $N$, and a post-divider $P$. Let $\theta_{\text{ref}}(t) = 2\pi f_{\text{ref}} t$ be the reference phase and $\theta_{\text{vco}}(t)$ be the VCO output phase. The PFD compares the divided reference phase $\theta_{\text{pfd}}(t) = \theta_{\text{ref}}(t) / M$ against the divided feedback phase $\theta_{\text{fb}}(t) = \theta_{\text{vco}}(t) / N$, generating phase error:

$$\theta_e(t) = \frac{\theta_{\text{ref}}(t)}{M} - \frac{\theta_{\text{vco}}(t)}{N}.$$

In steady-state frequency lock, the integrator drives the mean frequency error $d\theta_e / dt$ identically to zero ($\dot{\theta}_e = 0$), forcing exact angular-frequency equality at the PFD inputs:

$$\frac{2\pi f_{\text{ref}}}{M} = \frac{2\pi f_{\text{vco}}}{N} \implies f_{\text{vco}} = f_{\text{ref}} \frac{N}{M}.$$

Dividing the VCO output by integer post-scaler $P$ yields the synthesized clock-tree output frequency:

$$f_{\text{out}} = f_{\text{ref}} \frac{N}{M \cdot P}.$$

Because the PFD is a discrete-time sampled comparator updating at $f_{\text{pfd}} = f_{\text{ref}} / M$, Gardner's stability criterion requires the closed-loop bandwidth $\omega_{\text{bw}} \lesssim 2\pi f_{\text{pfd}} / 10$. Meanwhile, in-band reference phase noise is amplified by $20\log_{10}(N / P)\text{ dB}$ inside the loop bandwidth. Keeping $M$ as small as permitted by the silicon PFD ceiling ($f_{\text{pfd}} \le 2\text{ MHz}$) minimizes $N$ for a given $f_{\text{vco}}$, simultaneously maximizing loop stability margin and minimizing output cycle-to-cycle jitter.

### B. Timer Prescaler and Auto-Reload Quantization Error

Suppose firmware synthesizes a target edge-aligned periodic interrupt or PWM carrier $f_{\text{target}}$ from counter tick rate $f_{\text{cnt}} = f_{\text{clk}} / (\text{PSC} + 1)$. The exact real-valued period count is $K_{\text{ideal}} = f_{\text{cnt}} / f_{\text{target}}$, which hardware must quantize to an integer reload count $K = \text{ARR} + 1 = \text{round}(K_{\text{ideal}}) \in \{1, 2, \dots, 2^{W}\}$ (where $W = 16$ or $32$ bits is the timer width). Writing $K = K_{\text{ideal}} + \delta_K$ with rounding residual $|\delta_K| \le \tfrac{1}{2}$, the realized frequency is $f_{\text{actual}} = f_{\text{cnt}} / K$, giving exact fractional frequency error:

$$\varepsilon_f = \frac{f_{\text{actual}} - f_{\text{target}}}{f_{\text{target}}} = \frac{K_{\text{ideal}} - K}{K} = \frac{-\delta_K}{K_{\text{ideal}} + \delta_K}.$$

Taking the worst-case magnitude at $|\delta_K| = 1/2$ yields the tight upper bound on integer-reload frequency error:

$$|\varepsilon_f| \le \frac{1/2}{K_{\text{ideal}} - 1/2} = \frac{1}{2 K_{\text{ideal}} - 1} \approx \frac{f_{\text{target}}}{2 f_{\text{cnt}}}.$$

A parallel quantization bound governs input-capture period measurement. If an asynchronous external signal of true period $T_{\text{sig}}$ is sampled at two rising edges occurring at continuous arrival phases $u_1, u_2 \in [0, T_{\text{tick}})$, the latched counter difference is $\Delta C = \lfloor (T_{\text{sig}} + u_1)/T_{\text{tick}} \rfloor - \lfloor u_1/T_{\text{tick}} \rfloor$. Because $\lfloor x + u \rfloor - \lfloor u \rfloor \in \{\lfloor x \rfloor, \lceil x \rceil\}$, the measured period $\hat{T}_{\text{sig}} = \Delta C \cdot T_{\text{tick}}$ satisfies $|\hat{T}_{\text{sig}} - T_{\text{sig}}| < T_{\text{tick}}$, bounding relative period error by $|\varepsilon_T| < T_{\text{tick}} / T_{\text{sig}} = f_{\text{sig}} / f_{\text{cnt}}$ (and requiring a prescaler choice $\text{PSC} + 1 \ge \lceil f_{\text{clk}} T_{\text{sig,max}} / 2^W \rceil$ to avoid counter wrap-around at the lowest measured frequency).

### C. PWM Effective Bit Resolution vs. Carrier Frequency Trade-Off

For an edge-aligned PWM waveform with fixed tick clock $f_{\text{cnt}} = f_{\text{clk}} / (\text{PSC} + 1)$ and carrier frequency $f_{\text{pwm}}$, the number of programmable duty states (excluding the saturated $100\%$ endpoint) is $N_{\text{steps}} = \text{ARR} + 1 = f_{\text{cnt}} / f_{\text{pwm}}$. Defining the effective binary resolution $B_{\text{edge}} = \log_2(N_{\text{steps}})$ gives the exact logarithmic trade-off:

$$B_{\text{edge}} = \log_2\!\left(\frac{f_{\text{clk}}}{f_{\text{pwm}} \cdot (\text{PSC} + 1)}\right) = \log_2(f_{\text{clk}}) - \log_2(f_{\text{pwm}}) - \log_2(\text{PSC} + 1).$$

Differentiating with respect to $\log_2(f_{\text{pwm}})$ shows an exact $-1\text{ bit per octave}$ slope: doubling the PWM switching frequency unconditionally forfeits $1\text{ bit}$ of duty-cycle granularity unless $f_{\text{clk}}$ is doubled or $\text{PSC} + 1$ is halved. For **center-aligned (symmetric triangular-carrier) PWM**, the counter traverses $0 \to \text{ARR} \to 0$ in $2 \cdot \text{ARR}$ ticks, so maintaining the *same* carrier frequency $f_{\text{pwm}}$ forces $\text{ARR} = f_{\text{cnt}} / (2 f_{\text{pwm}})$, yielding:

$$B_{\text{center}} = \log_2\!\left(\frac{f_{\text{clk}}}{2\,f_{\text{pwm}} \cdot (\text{PSC} + 1)}\right) = B_{\text{edge}} - 1.$$

Thus center-aligned modulation trades exactly $1.0\text{ bit}$ of static duty resolution in exchange for zero-phase-shift symmetric pulses that cancel even-order switching harmonics around odd carrier multiples. In closed-loop digital buck or motor-current controllers, insufficient $B_{\text{pwm}}$ causes **quantization limit-cycling** whenever the smallest output voltage step $\Delta V_{\text{pwm}} = V_{\text{bus}} / 2^{B_{\text{pwm}}}$ exceeds the ADC error bin $\Delta V_{\text{adc}}$, requiring $B_{\text{pwm}} \ge B_{\text{adc}} + 1$ in the steady-state operating window.

## 5. Quantitative Scaling & Regime Comparison

| Clock / Timer Subsystem Regime | Governing Equation / Invariant | Resolution or Error Scaling | Practical Failure / Design Limit |
| --- | --- | --- | --- |
| Internal RC oscillator (HSI) | $f_{\text{clk}} = f_{\text{nom}}(1 \pm \delta_{\text{rc}})$ | $\pm 1\%\text{–}2\%$ thermal/voltage drift | Breaks CAN ($\le 0.6\%$) and high-baud UART without calibration |
| Quartz crystal + integer PLL | $f_{\text{out}} = f_{\text{ref}} N / (M P)$ | $\pm 10\text{–}50\text{ ppm}$; noise $+20\log_{10}(N/P)$ dB | Loses lock if $f_{\text{vco}}$ leaves silicon lock band or $f_{\text{pfd}}$ out of range |
| Edge-aligned PWM ($PSC = 0$) | $B_{\text{edge}} = \log_2(f_{\text{clk}} / f_{\text{pwm}})$ | $-1\text{ bit}$ per $2\times$ increase in $f_{\text{pwm}}$ | Duty limit-cycling if $V_{\text{bus}} / 2^{B_{\text{pwm}}} > \text{ADC LSB}$ |
| Center-aligned PWM ($PSC = 0$) | $B_{\text{center}} = \log_2(f_{\text{clk}} / (2 f_{\text{pwm}}))$ | $1\text{ bit}$ coarser than edge-aligned at same $f_{\text{pwm}}$ | Lower EMI/ripple, but halves maximum duty count $\text{ARR}$ |
| Input capture (16-bit timer) | $|\varepsilon_T| < f_{\text{sig}} / f_{\text{cnt}}$ | $\pm 1$ tick error; span $\le 65536 / f_{\text{cnt}}$ | Overflow aliasing if $T_{\text{sig}} > 2^{16} T_{\text{tick}}$ without overflow ISR |

## 6. Worked Example: Synthetic PLL, PWM Period, and Resolution Budget

Suppose a synthetic microcontroller uses an $8.00\text{ MHz}$ HSE crystal with $M_{\text{div}} = 4$, $N_{\text{mul}} = 96$, $P_{\text{div}} = 2$, and timer bus clock equal to $f_{\text{sys}}$ ($D_{\text{bus}} = 1$, $K_{\text{apb}} = 1$). We require an edge-aligned PWM carrier at exact $f_{\text{pwm}} = 20.0\text{ kHz}$ with maximum possible duty resolution and a target duty cycle of $37.5\%$.

1. **System and Timer Clock:** $f_{\text{vco}} = 8.00 \times (96 / 4) = 192.0\text{ MHz}$, so $f_{\text{tim}} = f_{\text{sys}} = 192.0 / 2 = 96.0\text{ MHz}$.
2. **Maximizing Resolution:** Setting $PSC = 0$ maximizes $N_{\text{steps}} = ARR + 1 = \frac{96.0 \times 10^6}{1 \times 20{,}000} = 4800$ ticks, so $ARR = 4799$.
3. **Effective Resolution and Compare Register:** $B_{\text{pwm}} = \log_2(4800) = 12.23\text{ bits}$, and $CCR = 0.375 \times 4800 = 1800$ counts (exact $37.50\%$ duty cycle).

## 7. Model Breakdown & Hardware/Timing Confounders

1. **PLL Reference Spurs and Cycle-to-Cycle VCO Jitter:** Choosing a low PFD frequency ($f_{\text{pfd}} < 1\text{ MHz}$) with large $N_{\text{mul}}$ amplifies charge-pump leakage spurs and broadens cycle-to-cycle edge jitter, degrading high-frequency ADC sampling triggers derived from timer `TRGO` outputs.
2. **APB Timer-Clock Doubler Misconfiguration ($K_{\text{apb}} = 2$):** Many Cortex-M clock trees automatically multiply peripheral timer clocks by $K_{\text{apb}} = 2$ whenever the APB bus prescaler $D_{\text{bus}} > 1$. Forgetting this hardware mux doubles every calculated PWM frequency and halves every watchdog/timeout period.
3. **Unbuffered Mid-Cycle `ARR`/`CCR` Glitch:** Writing a smaller `ARR` directly to the active counter register when `CNT` already exceeds the new `ARR` prevents the equality comparator from firing, causing the timer to count all the way to `65535` and produce a catastrophic multi-millisecond stuck-high PWM pulse unless preload (`ARPE`/`OCxPE`) is enabled.
4. **Crystal Load-Capacitance Pulling and Thermal Drift:** Mismatched PCB load capacitors ($C_{L1}, C_{L2}$) pull an AT-cut quartz crystal tens of ppm off nominal frequency, while parabolic temperature drift ($\sim -0.035\text{ ppm}/^\circ\text{C}^2$ on 32.768 kHz tuning-fork crystals) accumulates seconds-per-month RTC error across wide ambient swings.

All clock trees, PLL divider ratios, and PWM timing budgets above are synthetic instructional models; high-voltage power-stage dead-time safety interlocks and functional-safety clock-monitor certifications (ISO 26262 / DO-178C) are outside course scope.
