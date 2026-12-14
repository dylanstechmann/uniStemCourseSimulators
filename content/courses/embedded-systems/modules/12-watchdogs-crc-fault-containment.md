# Fault Containment: Windowed Watchdogs, CRC Error Detection, and Memory Parity/ECC

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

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

## 4. Worked Example: Synthetic Windowed Watchdog Margins and SECDED Sizing

Suppose a synthetic windowed watchdog runs from an independent RC oscillator with nominal $f_{\text{nom}} = 32.0\text{ kHz}$ and $\pm 25\%$ tolerance ($f_{\min} = 24.0\text{ kHz}$, $f_{\max} = 40.0\text{ kHz}$). The down-counter refreshes when firmware writes a kick, enforcing $N_{\text{open}} = 600$ counts (earliest allowed kick) and $N_{\text{close}} = 2400$ counts (reset timeout).

1. **Safe Firmware Kick Interval:** At the slow oscillator corner ($24.0\text{ kHz}$), the early window opens at $t_{\text{open,max}} = 600 / 24{,}000 = 25.00\text{ ms}$. At the fast oscillator corner ($40.0\text{ kHz}$), timeout expires at $t_{\text{close,min}} = 2400 / 40{,}000 = 60.00\text{ ms}$. Therefore firmware kick intervals (including task jitter) must stay strictly within $(25.00\text{ ms},\, 60.00\text{ ms})$—e.g., $40\text{ ms} \pm 5\text{ ms}$.
2. **SECDED Check Bits:** Protecting a $k = 16$-bit microcontroller instruction/data word with SECDED requires smallest $r$ with $2^r \ge 16 + r + 1 \implies r = 5$ ($2^5 = 32 \ge 22$), plus 1 overall parity bit = **$6$ ECC check bits** (`22` total stored bits).

## 5. Model Assumptions and Scope Boundaries

Watchdog sizing assumes zero oscillator drift beyond $\pm 25\%$ across the operating voltage/temperature envelope and excludes brown-out reset analog hysteresis curves. Formal functional-safety certification (ISO 26262 ASIL, IEC 61508 SIL, DO-178C DAL) is outside this course.
