# Power Electronics II: Three-Phase PWM Inverters, dq0 Decoupling, and Droop Control

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Three-Phase Voltage-Source Inverter (VSI) and PWM Modulation Index

A three-phase two-level Voltage-Source Inverter (VSI) synthesizes balanced AC line voltages from a DC link $V_{\text{dc}}$ using three complementary half-bridge legs switched via sinusoidal pulse-width modulation (SPWM). Defining amplitude modulation index $m_a = \hat{V}_{\text{ctrl}} / \hat{V}_{\text{tri}} \in (0, 1]$ in the linear modulation region, each phase-leg fundamental peak relative to the DC midpoint is $\hat{V}_{an,1} = m_a V_{\text{dc}} / 2$. Multiplying by $\sqrt{3}$ for line-to-line amplitude and dividing by $\sqrt{2}$ for RMS gives the fundamental line-to-line RMS output voltage:

$$V_{\text{LL,rms}} = \frac{\sqrt{3}}{2\sqrt{2}}\, m_a V_{\text{dc}} \approx 0.6124\, m_a V_{\text{dc}} \qquad (m_a \le 1).$$

Inverting this relation determines the minimum DC-bus voltage floor required for linear SPWM without overmodulation harmonics: $V_{\text{dc,min}} = \frac{2\sqrt{2}}{\sqrt{3}} \frac{V_{\text{LL,rms}}}{m_a}$. Space-vector PWM (SVPWM) injects zero-sequence third-harmonic common-mode voltage (which cancels line-to-line) to extend the linear ceiling by $2/\sqrt{3} \approx 1.1547$, reaching $V_{\text{LL,rms,max}} = V_{\text{dc}} / \sqrt{2} \approx 0.7071\, V_{\text{dc}}$.

## 2. Clarke and Park ($dq0$) Transformations for Decoupled Control

Controlling time-varying $50/60\text{ Hz}$ sinusoids directly with proportional-integral (PI) regulators suffers from steady-state tracking error. Two sequential linear coordinate transforms map balanced three-phase quantities $(x_a, x_b, x_c)$ first to stationary orthogonal axes $(\alpha, \beta)$ (Clarke) and then onto a synchronous reference frame $(d, q)$ rotating at grid angle $\theta(t) = \omega t$ (Park).

Using the **power-invariant** scaling ($\sqrt{2/3}$ prefactor), balanced three-phase sinusoidal signals appear as constant DC values $(x_d, x_q)$ in steady state, and instantaneous active and reactive powers take a remarkably compact algebraic form:

$$P = v_d i_d + v_q i_q, \qquad Q = v_q i_d - v_d i_q.$$

When a phase-locked loop (PLL) aligns the rotating $d$-axis with the terminal voltage vector so $v_q = 0$ and $v_d = V_{\text{LL,rms}}$ (under power-invariant scaling, where $v_d = \sqrt{3}\, V_{\phi,\text{rms}} = V_{\text{LL,rms}}$), active and reactive power decouple completely onto orthogonal current commands:

$$P = v_d i_d \implies i_d^* = \frac{P^*}{v_d}, \qquad Q = -v_d i_q \implies i_q^* = -\frac{Q^*}{v_d}.$$

With this convention, injecting lagging reactive power ($Q > 0$) corresponds to negative $i_q$.

## 3. Grid-Following (GFL) vs. Grid-Forming (GFM) Droop Control

Inverter-based resources operate in two contrasting control architectures:
- **Grid-Following (GFL):** Behaves as a current-controlled source locked to an existing voltage/frequency reference via a PLL. It tracks commanded $(P^*, Q^*)$ cleanly when connected to a stiff grid, but cannot sustain voltage and frequency independently in an isolated microgrid without a voltage-forming source.
- **Grid-Forming (GFM):** Synthesizes an internal voltage magnitude and phase angle autonomously, behaving as a controlled voltage source behind virtual impedance. To share load proportionally among parallel GFM inverters without high-speed communication links, controllers emulate synchronous-generator governor/AVR **droop laws**:

$$f = f_0 - m_p (P - P_0), \qquad V = V_0 - n_q (Q - Q_0),$$

where $m_p > 0$ (in $\text{Hz/kW}$) and $n_q > 0$ (in $\text{V/kvar}$) are static droop slopes. When two GFM units share the same steady-state microgrid frequency $f$ (with $P_0 = 0$), their active power outputs partition inversely with their droop slopes: $P_1 / P_2 = m_{p,2} / m_{p,1}$.

## 4. Worked Example: DC-Bus Sizing and Droop Sharing (`SynthInv-7`)

Consider synthetic $480.0\text{ V}$, $60.0\text{ Hz}$ three-phase inverter `SynthInv-7`:

1. **DC-bus voltage for linear SPWM at $m_a = 0.880$:**
   $$V_{\text{dc}} = \frac{2\sqrt{2}}{\sqrt{3}} \times \frac{480.0}{0.880} = 1.6330 \times 545.45 = 890.72\text{ V}.$$
2. **Power-invariant $dq$ currents at $P = 120.0\text{ kW}$, $Q = 45.0\text{ kvar}$, $v_d = 480.0\text{ V}$, $v_q = 0$:**
   $$i_d = \frac{120{,}000}{480.0} = 250.0\text{ A}, \qquad i_q = -\frac{45{,}000}{480.0} = -93.75\text{ A}.$$
3. **GFM droop frequency shift ($f_0 = 60.00\text{ Hz}$, $P_0 = 0$, $m_p = 0.0040\text{ Hz/kW}$ at $P = 120.0\text{ kW}$):**
   $$f = 60.00 - 0.0040(120.0) = 59.52\text{ Hz}.$$

## 5. Modeling Assumptions and Non-Operational Boundaries

These steady-state equations assume lossless semiconductor switching, ideal DC-bus stiffness, balanced fundamental output after LC filtering, and small $R/X$ coupling in droop loops (low-voltage resistive feeders require $P\text{--}V$ / $Q\text{--}f$ or virtual-impedance rotation). All values are synthetic teaching inputs with no IEEE 1547 interconnection compliance, anti-islanding relay design, or firmware tuning recipe.
