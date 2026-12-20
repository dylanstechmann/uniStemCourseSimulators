# Fault Containment: Windowed Watchdogs, CRC Error Detection, and Memory Parity/ECC

**Course:** Embedded Systems (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Independent vs. Windowed Watchdog Timers

A **Watchdog Timer (WDT)** triggers a hardware system reset if firmware fails to refresh ("kick") a countdown timer before timeout—catching infinite loops, deadlocks, or clock halts. Crucially, a robust watchdog must run from an **independent low-speed RC oscillator** ($f_{\text{lsi}}$ with large manufacturing/thermal drift $\pm\delta_{\text{lsi}}$, often $\pm 20\%$ to $\pm 40\%$) rather than the main crystal/PLL clock, so a crystal failure still trips the watchdog.

A simple timeout watchdog fails to catch "runaway fast" loops that kick the timer on every iteration. A **Windowed Watchdog (WWDG)** solves this by rejecting kicks that arrive *too early* (before window open $t_{\text{open}}$) or *too late* (after timeout $t_{\text{close}}$). To guarantee a valid periodic refresh interval $T_{\text{kick}}$ never falsely resets across all watchdog oscillator corners $f_{\text{lsi}} \in [f_{\min}, f_{\max}]$ and firmware jitter $[T_{\text{kick,min}}, T_{\text{kick,max}}]$, both worst-case bounds must fit inside the valid window:

$$T_{\text{kick,min}} > \frac{N_{\text{open}}}{f_{\min}}, \qquad T_{\text{kick,max}} < \frac{N_{\text{close}}}{f_{\max}}.$$

## 2. Cyclic Redundancy Check (CRC) Error Detection

To protect configuration flash, telemetry frames, and bus payloads against bit flips, firmware computes a $k$-bit **CRC** remainder via polynomial division over $\text{GF}(2)$. Any generator polynomial $G(x)$ of degree $r$ containing at least two nonzero terms detects **100% of single-bit errors**, detects **all odd-weight errors** whenever $(x + 1)$ divides $G(x)$, and detects **100% of burst errors of length $\le r$** bits. For random independent bit errors or long bursts exceeding $r$ bits, the residual undetected error probability approaches $2^{-r}$ (e.g., $2^{-16} \approx 1.53 \times 10^{-5}$ for CRC-16, $2^{-32} \approx 2.33 \times 10^{-10}$ for CRC-32), while the **Hamming distance** $d_{\min}$ of a CRC polynomial depends on payload block length $L$—meaning a CRC-16 polynomial with $d_{\min} = 4$ over 4 KiB can fail at $d = 4$ correlated flips if stretched too far.

## 3. Memory Parity and Single-Error-Correcting, Double-Error-Detecting (SECDED) ECC

SRAM soft errors (alpha/neutron single-event upsets) flip stored bits at rate $\lambda_{\text{bit}}$ per bit-hour. Simple single-bit **parity** adds $1$ check bit per word to achieve $d_{\min} = 2$ (detects 1-bit errors, corrects none). **Hamming SEC** requires $r$ parity bits covering $k$ data bits such that $2^r \ge k + r + 1$ ($d_{\min} = 3$, corrects 1-bit errors). Adding one overall parity bit produces **SECDED ECC** ($d_{\min} = 4$, $r_{\text{secded}} = r_{\text{Hamming}} + 1$), enabling **1-bit hardware correction and 2-bit error detection**:
- $k = 32$ data bits: $2^6 = 64 \ge 32 + 6 + 1 = 39$ gives $6$ Hamming bits $+ 1$ overall parity $= 7$ ECC check bits (`39`-bit stored word, `21.9%` overhead).
- $k = 64$ data bits: $2^7 = 128 \ge 64 + 7 + 1 = 72$ gives $7 + 1 = 8$ ECC check bits (`72`-bit stored word, `12.5%` overhead).

## 4. First-Principles Derivation

### A. Windowed Watchdog Lower/Upper Margin and Feasibility Collapse Condition

Model an independent watchdog RC oscillator with nominal frequency $f_{\text{nom}}$ and symmetric worst-case process/voltage/temperature tolerance $\pm\delta$ ($0 < \delta < 1$), so $f_{\min} = f_{\text{nom}}(1 - \delta)$ and $f_{\max} = f_{\text{nom}}(1 + \delta)$. Firmware refreshes the watchdog periodically with actual inter-kick spacing bounded by $[T_{\min}, T_{\max}]$ (reflecting RTOS release/response jitter $J_{\text{kick}} = T_{\max} - T_{\min}$ around nominal period $T_{\text{nom}}$).

To catch **runaway fast loops** without causing nuisance resets on the *slowest* watchdog silicon ($f_{\min}$), the shortest legitimate firmware kick must arrive strictly after the window opens:

$$T_{\min} > t_{\text{open,max}} = \frac{N_{\text{open}}}{f_{\text{nom}}(1 - \delta)} \quad \Longrightarrow \quad N_{\text{open}} < f_{\text{nom}}(1 - \delta)\,T_{\min}.$$

Simultaneously, to catch **hangs or deadlocks** without causing nuisance resets on the *fastest* watchdog silicon ($f_{\max}$), the longest legitimate firmware kick must arrive strictly before timeout expiration:

$$T_{\max} < t_{\text{close,min}} = \frac{N_{\text{close}}}{f_{\text{nom}}(1 + \delta)} \quad \Longrightarrow \quad N_{\text{close}} > f_{\text{nom}}(1 + \delta)\,T_{\max}.$$

Dividing the upper-bound inequality by the lower-bound inequality eliminates $f_{\text{nom}}$ identically and proves the **minimum required counter-window ratio** for zero false resets:

$$\frac{N_{\text{close}}}{N_{\text{open}}} > \frac{T_{\max}}{T_{\min}}\cdot\frac{1 + \delta}{1 - \delta}.$$

Observe how sharply oscillator uncertainty amplifies window width: with $\delta = 0.35$ ($\pm 35\%$ uncalibrated LSI RC) and modest $\pm 15\%$ RTOS kick jitter ($T_{\max}/T_{\min} = 1.15 / 0.85 = 1.353$), the ratio $(1+\delta)/(1-\delta) = 2.077$ forces $N_{\text{close}} / N_{\text{open}} > 2.81$—leaving no room for a tight $2:1$ window unless software trims $f_{\text{lsi}}$ against the crystal at boot or reduces task jitter!

### B. Galois-Field $\mathrm{GF}(2)$ Polynomial Division Proof of CRC Burst and Hamming Bounds

Represent a $k$-bit message $m_{k-1}\dots m_0$ as a polynomial $M(x) = \sum_{i=0}^{k-1} m_i x^i$ over the binary field $\mathrm{GF}(2)$ (where addition and subtraction are both bitwise `XOR`, so $+1 \equiv -1$). Given a degree-$r$ generator polynomial $G(x) = x^r + g_{r-1}x^{r-1} + \dots + g_1 x + 1$ with $g_0 = 1$ (not divisible by $x$), dividing $x^r M(x)$ by $G(x)$ yields quotient $Q(x)$ and remainder $R(x)$ ($\deg R < r$) satisfying $x^r M(x) = Q(x)G(x) + R(x)$. Transmitting the $(k + r)$-bit codeword $T(x) = x^r M(x) + R(x)$ ensures $T(x) \equiv 0 \pmod{G(x)}$.

Any transmission or flash bit-flip pattern adds an error polynomial $E(x)$ over $\mathrm{GF}(2)$, so the receiver observes $T'(x) = T(x) + E(x)$ and computes syndrome $S(x) = T'(x) \bmod G(x) = E(x) \bmod G(x)$. Therefore, an error $E(x)$ goes **undetected if and only if $G(x) \mid E(x)$**. Four foundational error-detection theorems follow directly by polynomial divisibility:

1. **All Single-Bit Errors ($d \ge 2$):** A single flip at bit position $i$ has $E(x) = x^i$. Because $G(x)$ has at least two nonzero terms and $G(0) = 1$, $G(x)$ cannot divide any monomial $x^i$, guaranteeing $100\%$ detection.
2. **All Burst Errors of Length $b \le r$:** A contiguous error burst spanning length $b$ starting at position $i$ factors as $E(x) = x^i B(x)$ where $B(0) = 1$ and $\deg(B) = b - 1 < r$. Because $G(0) = 1$, $\gcd(x^i, G(x)) = 1$, so $G(x) \mid x^i B(x) \iff G(x) \mid B(x)$—which is impossible because $0 \le \deg(B) < r = \deg(G)$ and $B(x) \ne 0$! Hence $100\%$ of bursts up to $r$ bits are caught.
3. **All Odd-Weight Errors:** If $(x + 1) \mid G(x)$, then any multiple $E(x)$ of $G(x)$ must satisfy $E(1) = 0 \pmod 2$. Because $E(1)$ equals the binary parity (Hamming weight mod 2) of $E(x)$, every error pattern with an odd number of bit flips yields $E(1) = 1 \ne 0$ and is guaranteed detected.
4. **Two-Bit Errors and Block-Length Hamming Distance Ceiling:** A 2-bit error at positions $i < j$ has $E(x) = x^i(x^{j-i} + 1)$. It escapes detection iff $G(x) \mid (x^m + 1)$ for separation $m = j - i$. The smallest positive integer $e$ such that $G(x) \mid (x^e + 1)$ is the **order (period)** of $G(x)$: choosing $G(x)$ as a primitive polynomial of degree $r$ maximizes $e = 2^r - 1$ (guaranteeing $d_{\min} \ge 3$ up to block length $2^r - 1$), while multiplying by $(x + 1)$ halves the period to $2^{r-1} - 1$ to achieve $d_{\min} \ge 4$ over that span. Beyond $e$ bits, $d_{\min}$ collapses abruptly to $2$.

### C. Fail-Safe Dual-Channel MTTF and Average PFD Bounds (Textbook Reliability Math)

To model hardware fault containment quantitatively (strictly as textbook synthetic reliability algebra, not regulatory certification), consider a single independent monitoring channel with constant undetected failure rate $\lambda$ ($\text{h}^{-1}$). Its survival reliability is $R_1(t) = e^{-\lambda t}$, yielding Mean Time To Failure $\mathrm{MTTF}_{\text{1oo1}} = \int_0^\infty e^{-\lambda t}\,dt = 1 / \lambda$ and failure probability $F_1(t) = 1 - e^{-\lambda t}$. If periodic diagnostic proof testing every $T_p$ hours resets undetected failures (with $\lambda T_p \ll 1$), the single-channel **average Probability of Failure on Demand (PFD)** is:

$$\mathrm{PFD}_{\text{avg,1oo1}} = \frac{1}{T_p}\int_0^{T_p} \left(1 - e^{-\lambda t}\right)dt \approx \frac{1}{T_p}\int_0^{T_p} \lambda t\,dt = \frac{\lambda T_p}{2}.$$

Now place two identical independent channels in a **1-out-of-2 (`1oo2`) fail-safe** architecture where *either* healthy channel triggers safe shutdown upon fault, so fail-to-contain requires **both** channels to fail undetected simultaneously: $F_{\text{1oo2}}(t) = (1 - e^{-\lambda t})^2$. Integrating over $[0, \infty)$ yields $\mathrm{MTTF}_{\text{1oo2}} = \int_0^\infty (2 e^{-\lambda t} - e^{-2\lambda t})\,dt = \frac{3}{2\lambda}$, while integrating $F_{\text{1oo2}}(t) \approx (\lambda t)^2$ over proof interval $T_p$ yields:

$$\mathrm{PFD}_{\text{avg,1oo2,ind}} = \frac{1}{T_p}\int_0^{T_p} \left(1 - e^{-\lambda t}\right)^2 dt \approx \frac{(\lambda T_p)^2}{3}.$$

In real hardware, however, shared power rails, shared clock oscillators, shared EMI transients, or identical firmware bugs induce **common-cause failures (CCF)** parameterized by fraction $\beta \in (0, 1)$, splitting each channel's rate into independent rate $\lambda_I = (1 - \beta)\lambda$ and common-cause rate $\lambda_C = \beta\lambda$. Superposing the two failure paths proves the fundamental **CCF reliability floor**:

$$\mathrm{PFD}_{\text{avg,1oo2}} \approx \frac{\beta \lambda T_p}{2} + \frac{\left((1 - \beta)\lambda T_p\right)^2}{3}.$$

Whenever $\lambda T_p \ll \beta$, the linear $\beta \lambda T_p / 2$ term completely dominates the quadratic independent term—proving why true fault containment requires *diverse* clocks (independent RC watchdog vs. main crystal), separate voltage rails, and orthogonal diagnostics rather than blindly duplicating identical silicon!

## 5. Quantitative Scaling & Regime Comparison

| Fault-Containment Mechanism | Governing Algebraic Bound | Fault Coverage Guarantee | Fundamental Limit / Collapse Mode |
| --- | --- | --- | --- |
| Timeout watchdog (independent RC) | $T_{\max} < N_{\text{close}} / (f_{\text{nom}}(1+\delta))$ | Catches deadlocks, infinite hangs, crystal halt | Misses runaway fast loops that keep kicking |
| Windowed watchdog (WWDG) | $N_{\text{close}} / N_{\text{open}} > \frac{T_{\max}}{T_{\min}}\cdot\frac{1+\delta}{1-\delta}$ | Catches both hangs and runaway fast loops | Window collapses if RC $\delta$ or RTOS jitter is too wide |
| Degree-$r$ CRC with $(x+1) \mid G(x)$ | $G(x) \nmid E(x)$; miss $\approx 2^{-r}$ | $100\%$ of $1$-bit, odd-weight, and $\le r$-bit bursts | $d_{\min}$ drops sharply past polynomial period $L_{\max}$ |
| Hamming SECDED ECC | $2^{r-1} \ge k + (r-1) + 1$ ($d_{\min} = 4$) | Corrects $1$-bit, detects $2$-bit word upsets | Fails on $3$-bit multi-cell upsets without memory scrubbing |
| Dual-channel `1oo2` + CCF ($\beta$) | $\mathrm{PFD} \approx \frac{\beta\lambda T_p}{2} + \frac{((1-\beta)\lambda T_p)^2}{3}$ | Cuts independent failure quadratically | Common-cause $\beta$ imposes hard linear reliability floor |

## 6. Worked Example: Synthetic Windowed Watchdog Margins and SECDED Sizing

Suppose a synthetic windowed watchdog runs from an independent RC oscillator with nominal $f_{\text{nom}} = 32.0\text{ kHz}$ and $\pm 25\%$ tolerance ($f_{\min} = 24.0\text{ kHz}$, $f_{\max} = 40.0\text{ kHz}$). The down-counter refreshes when firmware writes a kick, enforcing $N_{\text{open}} = 600$ counts (earliest allowed kick) and $N_{\text{close}} = 2400$ counts (reset timeout).

1. **Safe Firmware Kick Interval:** At the slow oscillator corner ($24.0\text{ kHz}$), the early window opens at $t_{\text{open,max}} = 600 / 24{,}000 = 25.00\text{ ms}$. At the fast oscillator corner ($40.0\text{ kHz}$), timeout expires at $t_{\text{close,min}} = 2400 / 40{,}000 = 60.00\text{ ms}$. Therefore firmware kick intervals (including task jitter) must stay strictly within $(25.00\text{ ms},\, 60.00\text{ ms})$—e.g., $40\text{ ms} \pm 5\text{ ms}$.
2. **SECDED Check Bits:** Protecting a $k = 16$-bit microcontroller instruction/data word with SECDED requires smallest $r$ with $2^r \ge 16 + r + 1 \implies r = 5$ ($2^5 = 32 \ge 22$), plus 1 overall parity bit = **$6$ ECC check bits** (`22` total stored bits).

## 7. Model Breakdown & Hardware/Timing Confounders

1. **Kicking the Watchdog Inside a Timer ISR (Anti-Pattern):** Refreshing the WDT directly inside a periodic `SysTick` handler keeps the watchdog alive even after every foreground RTOS task has deadlocked—defeating fault containment completely. Proper architectures require each supervised task to set an execution-checkpoint bit (logical program-flow token) verified by a dedicated supervisor before issuing one consolidated kick.
2. **Unscrubbed Single-Bit SRAM Upsets Accumulating into Double-Bit Faults:** SECDED hardware corrects a 1-bit upset on CPU read, yet unless background **memory scrubbing** writes the corrected word back to SRAM, a second radiation upset in the same word weeks later escalates into an uncorrectable 2-bit fault (`BusFault`/reset).
3. **CRC Over Non-Zero-Initialized or Unframed All-Zero Messages:** A raw CRC initialized to `0x0000` maps any number of leading zero bytes to remainder `0x0000`, silently hiding dropped leading zeros unless a non-zero seed (`0xFFFF`/`0xFFFFFFFF`) and final XOR mask are applied.
4. **Shared Power-Rail Brown-Out Defeating Independent Watchdog Silicon:** Even an independent RC watchdog cannot trigger a deterministic reset if a sagging supply rail latches up both the CPU and internal reset supervisor simultaneously—motivating an external brown-out supervisor with defined hysteresis.

Watchdog, CRC, ECC, and `1oo2` PFD equations above are synthetic textbook teaching models only; formal functional-safety certification (ISO 26262 ASIL, IEC 61508 SIL, DO-178C DAL, and FDA Class III medical-device standards) is explicitly outside course scope.
