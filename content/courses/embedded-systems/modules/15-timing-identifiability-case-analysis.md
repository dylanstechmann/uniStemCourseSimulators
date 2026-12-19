# Case Analysis: Timing Degeneracy, Missing-Channel Risks, and Model Identifiability

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Scalar Feasibility Degeneracies in Embedded Telemetry Models

Just as scalar measurements in circuit or thermal models can hide compensating errors, single aggregate metrics in embedded systems are rarely uniquely identifiable:

1. **Interrupt Latency Degeneracy ($L_{\text{max}} = t_{\text{crit}} + t_{\text{stack}} + t_{\text{dma\_stall}}$):** Observing a single worst-case trigger delay of $22.0\text{ }\mu\text{s}$ does not identify whether the bottleneck is a $16\text{ }\mu\text{s}$ `PRIMASK` critical section in a driver or a $16\text{ }\mu\text{s}$ unaligned DMA burst on the same SRAM bank. Lowering `BASEPRI` vs. relocating DMA buffers to SRAM2 tests orthogonal physical levers!
2. **I2C Rise-Time Product Degeneracy ($t_r = 0.8473\,R_p C_{\text{bus}}$):** Measuring $t_r = 254\text{ ns}$ identifies only the product $R_p C_{\text{bus}} = 300\text{ ns}\cdot\text{k}\Omega\text{-pF}$, not $(R_p, C_{\text{bus}})$ individually. Doubling $C_{\text{bus}}$ while halving $R_p$ leaves $t_r$ invariant while doubling driver sink current $I_{OL} = (V_{DD} - V_{OL})/R_p$—which only a static $V_{OL}$ or pull-up swap test separates.
3. **ADC Noise Floor Degeneracy:** A single measured $\text{SINAD} = 68.0\text{ dB}$ at fixed $f_{\text{in}} = 5\text{ kHz}$ cannot distinguish quantization/thermal floor ($\text{SNR}_{\text{q+th}}$, frequency-independent) from sampling clock jitter ($\text{SNR}_{\text{jitter}} = -20\log_{10}(2\pi f_{\text{in}} t_j)$, which drops $20\text{ dB/decade}$ with $f_{\text{in}}$).

## 2. Missing-Channel Integrity and Non-Independent Parameter Sweeps

In bench verification logs, an unrecorded channel (such as a missing ADC spectrum entry when an oscilloscope probe disconnected) MUST remain explicitly blank/flagged rather than filled with `0.0` or interpolated silently: substituting `0 dB` falsely implies catastrophic converter failure, while linear interpolation masks frequency-dependent jitter roll-off. Likewise, repeated firmware traces swept across a single crystal or RC oscillator share common baseline silicon parameters (`f_clk`, `t_isr_stack`, `t_isr_exec`), violating statistical independence in regression or reliability estimates.

## 3. Worked Example: Synthetic Model Discrimination Across Two Candidate Nodes

Suppose two synthetic nodes `N_A` and `N_B` both achieve an identical measured I2C rise time $t_r = 254.19\text{ ns}$ at $V_{DD} = 3.30\text{ V}$, $V_{OL,\max} = 0.40\text{ V}$:
- `N_A` uses $R_p = 3.00\text{ k}\Omega$ and $C_{\text{bus}} = 100\text{ pF}$.
- `N_B` uses $R_p = 1.00\text{ k}\Omega$ and $C_{\text{bus}} = 300\text{ pF}$.

1. **Check Rise-Time Equivalence:** Both yield $t_r = 0.8473 \times 3000 \times 100\times 10^{-12} = 0.8473 \times 1000 \times 300\times 10^{-12} = 254.19\text{ ns}$, so an oscilloscope rise-time check alone cannot tell them apart.
2. **Orthogonal DC Sink-Current Probe:** Measuring driver sink current when pulling LOW gives $I_{OL,A} = (3.30 - 0.40)/3000 = 0.967\text{ mA}$ versus $I_{OL,B} = 2.90/1000 = 2.900\text{ mA}$ ($3.0\times$ higher, right at the $3.0\text{ mA}$ Fast-Mode limit!). Alternatively, sweeping $f_{\text{in}}$ on an ADC from $5\text{ kHz}$ to $50\text{ kHz}$ drops $\text{SNR}_{\text{jitter}}$ by exact $20\text{ dB}$, cleanly isolating jitter from static thermal noise.

## 4. Model Assumptions and Scope Boundaries

Identifiability diagnostics assume linear time-invariant bus/noise superposition and deterministic trace logging without unrecorded brown-out resets. Algebraic model discrimination does not replace formal EMC/ESD compliance testing or safety-critical certification.
