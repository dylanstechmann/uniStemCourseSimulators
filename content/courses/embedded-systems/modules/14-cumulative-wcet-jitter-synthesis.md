# Cumulative Quantitative Synthesis: End-to-End WCET, Jitter, and Energy Budgeting

**Course:** Embedded Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no hardware certification or operational safety claims.

## 1. Coupled Embedded Controller Constraints

Real microcontroller deployments rarely fail because one isolated formula was miscalculated; they fail when tightening one parameter breaks a coupled physical or timing constraint elsewhere:
- **Clock Frequency vs. Power & Bus Margins:** Raising $f_{\text{sys}}$ lowers active duration $t_{\text{act}}$ and cuts RTOS task execution times $C_i$, *but* increases active current $I_{\text{act}} \propto f_{\text{sys}}$ and flash wait states, and tightens timer/SPI setup timing.
- **DMA & Critical Sections vs. Jitter:** Offloading ADC bursts to DMA reduces CPU utilization $U$, *but* DMA SRAM bursts introduce $t_{\text{dma\_stall}}$ into NVIC interrupt latency $L_{\text{max}}$, and disabling interrupts around shared ring-buffer updates injects $T_{\text{crit,max}}$ directly into high-priority sensor sampling jitter $\text{SNR}_{\text{jitter}}$.
- **I2C Pull-Up vs. Sleep Current:** Decreasing $R_p$ speeds up I2C rise time $t_r = 0.8473\,R_p C_{\text{bus}}$ for Fast Mode compliance, *but* raises sink current $I_{OL}$ and wastes battery energy whenever lines are held LOW during transactions.

## 2. End-to-End Execution Pipeline: Sensor-to-Actuator Latency

Consider a closed-loop embedded node sampling an external sensor over I2C/ADC, processing a fixed-point filter inside an RTOS task scheduled under RMS, and updating a PWM actuator:

$$T_{\text{loop,wc}} = L_{\text{irq,max}} + T_{\text{bus\_acq}} + R_{\text{ctrl}} + T_{\text{pwm\_update}},$$

where $L_{\text{irq,max}}$ bounds hardware interrupt/critical-section latency, $T_{\text{bus\_acq}}$ covers deterministic bus framing (e.g., I2C bytes or ADC conversion + settling), $R_{\text{ctrl}}$ is the exact RMS Response-Time Analysis bound including IPCP blocking $B_i$, and $T_{\text{pwm\_update}}$ accounts for shadow-preload alignment up to one PWM period. Simultaneously, total active energy per cycle $E_{\text{cycle}}$ bounds battery longevity.

## 3. Worked Example: Synthetic Coupled End-to-End Audit

Consider a synthetic telemetry controller operating at $V_{DD} = 3.30\text{ V}$ with a $1000\text{ Hz}$ edge-aligned PWM stage ($T_{\text{pwm}} = 1.00\text{ ms}$), a Fast-Mode I2C sensor ($R_p = 2.00\text{ k}\Omega, C_{\text{bus}} = 140\text{ pF}$), and a 2-task RMS workload ($\tau_1$: $C_1 = 300\text{ }\mu\text{s}, T_1 = 1000\text{ }\mu\text{s}$; $\tau_2$: $C_2 = 1100\text{ }\mu\text{s}, T_2 = 2500\text{ }\mu\text{s}$ with IPCP blocking $B_2 = 150\text{ }\mu\text{s}$).

1. **I2C Rise Time:** $t_r = 0.8473 \times 2000 \times 140\times 10^{-12} = 237.24\text{ ns} \le 300\text{ ns}$.
2. **RMS Utilization & Exact $\tau_2$ Response Time:** $U = 0.300 + 0.440 = 0.7400 \le U_{\text{LL}}(2) = 0.8284$ (without blocking). Including $B_2 = 150\text{ }\mu\text{s}$:
   - $R_2^{(0)} = 1100 + 150 = 1250\text{ }\mu\text{s}$
   - $R_2^{(1)} = 1250 + \lceil 1250/1000 \rceil(300) = 1250 + 600 = 1850\text{ }\mu\text{s}$
   - $R_2^{(2)} = 1250 + \lceil 1850/1000 \rceil(300) = 1850\text{ }\mu\text{s} \le 2500\text{ }\mu\text{s}$.
3. **Combined Loop Latency:** If sensor trigger latency + bus read takes $L_{\text{irq}} + T_{\text{bus}} = 18.0 + 120.0 = 138.0\text{ }\mu\text{s}$ and control runs in $\tau_2$ with shadow PWM update delay $1000\text{ }\mu\text{s}$, worst-case sensor-to-PWM delay is $138 + 1850 + 1000 = 2988\text{ }\mu\text{s} = 2.988\text{ ms}$.

## 4. Model Assumptions and Scope Boundaries

Additive end-to-end delay bounds assume independent non-overlapping bus and CPU stages; pipelined overlap can tighten average delay, whereas unmodeled DMA cache flushes or brown-out stalls can widen it. Synthetic calculations provide no hardware-in-the-loop certification.
