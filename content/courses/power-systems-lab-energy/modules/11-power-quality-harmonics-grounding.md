# Power Quality, Harmonics, Grounding, and Fault-Loop Protection

**Course:** Electrical Power, Microgrids & Facility Energy Systems (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no licensing, utility interconnection, or energized switching claims.

## 1. Harmonic Distortion and True Power Factor

Nonlinear power-electronic rectifiers and variable-frequency drives draw nonsinusoidal currents even from a pure sinusoidal voltage source. By Fourier decomposition, any periodic nonsinusoidal current decomposes into a fundamental RMS component $I_1$ at $f_1$ ($50/60\text{ Hz}$) plus harmonic RMS components $I_h$ at integer multiples $h f_1$:

$$I_{\text{rms}} = \sqrt{I_1^2 + \sum_{h=2}^{\infty} I_h^2} = I_1 \sqrt{1 + \text{THD}_I^2}, \qquad \text{THD}_I = \frac{\sqrt{\sum_{h=2}^{\infty} I_h^2}}{I_1}.$$

When source voltage remains nearly sinusoidal ($V_{\text{rms}} \approx V_1$), harmonics carry zero average power ($P = V_1 I_1 \cos\theta_1$) because orthogonal frequencies integrate to zero over a fundamental cycle. However, total apparent power $|S| = V_1 I_{\text{rms}}$ increases by $\sqrt{1 + \text{THD}_I^2}$, depressing **true power factor** below displacement power factor ($\text{DPF} = \cos\theta_1$):

$$\text{PF}_{\text{true}} = \frac{P}{V_1 I_{\text{rms}}} = \frac{\text{DPF}}{\sqrt{1 + \text{THD}_I^2}} = \text{DPF} \cdot \text{PF}_{\text{dist}}.$$

Therefore, installing shunt capacitors to correct $\text{DPF} \to 1.0$ cannot fix low $\text{PF}_{\text{true}}$ when $\text{THD}_I$ is large—harmonic mitigation (active filtering or multipulse rectification) is required instead.

## 2. Triplen Harmonics in Four-Wire Neutrals

In balanced three-phase four-wire wye systems, fundamental positive-sequence currents ($h = 1$) cancel cleanly in the neutral conductor ($I_{N,1} = 0$). However, **triplen harmonics** ($h = 3, 9, 15, \dots$) carry $3 \times 120^\circ = 360^\circ$ phase shift between phases $a, b, c$, putting all three phases in phase with one another. Consequently, triplen currents add constructively in the neutral conductor:

$$I_{N,3} = 3 I_3, \qquad I_{N,\text{rms}} = \sqrt{\sum_{k=1}^{\infty} (3 I_{3k})^2}.$$

If single-phase switch-mode loads generate $I_3 = 0.45\, I_1$, neutral RMS current reaches $1.35\, I_1$, overheating undersized neutral conductors and delta-winding circulating loops unless accounted for in harmonic budgets.

## 3. Fault-Loop Impedance, Touch Voltage, and Isolation Energy Budgets

Protective earthing limits dangerous chassis touch voltages during an insulation failure from phase to exposed conductive enclosure. In a solidly grounded TN-style fault loop with line-to-neutral voltage $V_{\text{LN}}$ and total loop impedance $Z_s = Z_{\text{src}} + Z_{\text{line}} + Z_{\text{PE}}$ (comprising source, phase conductor, and protective-earth return impedance), prospective earth-fault current and steady enclosure touch voltage are:

$$I_{\text{ef}} = \frac{V_{\text{LN}}}{|Z_s|}, \qquad V_{\text{touch}} \approx I_{\text{ef}} |Z_{\text{PE}}|.$$

Because $V_{\text{touch}}$ can exceed safe shock limits during the fault duration, $Z_s$ must remain small enough that $I_{\text{ef}}$ drives the upstream overcurrent or residual-current device well into its fast clearing band, bounding both fault clearing time and incident $I^2 t$ thermal/arc energy budget.

## 4. Worked Example: Harmonics and Fault-Loop Touch Bound (`SynthPQ-11`)

Consider synthetic $480\text{ V}$ line-to-line ($V_{\text{LN}} = 277.1\text{ V}$) four-wire branch `SynthPQ-11` serving nonlinear laboratory drives drawing $I_1 = 80.0\text{ A}$ at $\text{DPF} = 0.950$, with harmonic spectrum $I_3 = 16.0\text{ A}$, $I_5 = 18.0\text{ A}$, and $I_7 = 12.0\text{ A}$.

1. **Total harmonic distortion and true power factor:**
   $$\text{THD}_I = \frac{\sqrt{16^2 + 18^2 + 12^2}}{80.0} = \frac{26.907}{80.0} = 0.3363 \quad (33.63\%),$$
   $$I_{\text{rms}} = 80.0\sqrt{1 + 0.3363^2} = 84.40\text{ A}, \qquad \text{PF}_{\text{true}} = \frac{0.950}{\sqrt{1 + 0.3363^2}} = 0.9004.$$
2. **Neutral current from third harmonic:** $I_{N,3} = 3 \times 16.0 = 48.0\text{ A}$.
3. **Fault-loop check ($Z_s = 0.462\ \Omega$, $R_{\text{PE}} = 0.065\ \Omega$):**
   $$I_{\text{ef}} = \frac{277.1}{0.462} = 599.8\text{ A}, \qquad V_{\text{touch}} = 599.8 \times 0.065 = 38.99\text{ V}.$$

## 5. Modeling Assumptions and Non-Operational Boundaries

Harmonic power-factor expressions neglect voltage distortion ($\text{THD}_V \approx 0$) and assume stationary periodic waveforms; fault-loop calculations assume purely metallic bolted earth contact without soil-impedance stratification or arc-voltage drop. All figures are synthetic teaching models with no NEC/NFPA 70E compliance, grounding certification, or live testing procedure.
