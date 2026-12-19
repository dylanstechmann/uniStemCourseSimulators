# Current Mirrors, Active Loads, and High-Compliance Mirror Topologies

**Course:** Analog Electronics (partial version 0.2.0; unreviewed and formative-only). **Status:** original synthetic instructional reading; device matching parameters are synthetic educational models rather than foundry Monte Carlo PDK statistics.

## 1. Simple BJT and MOS Current Mirrors

Integrated analog circuits replace bulky bias resistors with current mirrors that copy $I_{\text{ref}}$ across matched transistors sharing $V_{BE}$ or $V_{GS}$. In a 1:1 BJT mirror with finite $\beta_F$ (neglecting $V_A$), base currents load the reference branch:

$$I_{\text{ref}} = I_{C1} + I_{B1} + I_{B2} = I_{C2}\left(1 + \frac{2}{\beta_F}\right) \implies I_{\text{out}} = \frac{I_{\text{ref}}}{1 + 2 / \beta_F}.$$

A beta-helper cuts error to $2/[\beta_F(\beta_F + 1)]$, while a Wilson mirror shrinks error and lifts $R_{\text{out}} \approx \frac{1}{2}\beta_F r_{o3}$. In a saturated NMOS mirror ($V_{DS2} \ge V_{ov}$), gate current is zero, leaving channel-length modulation:

$$I_{\text{out}} = I_{\text{ref}}\,\frac{(W/L)_2}{(W/L)_1}\,\frac{1 + \lambda V_{DS2}}{1 + \lambda V_{GS1}}.$$

## 2. Widlar Sources and Cascode Mirrors

To generate microampere currents on chip without megohm resistors, the BJT Widlar source inserts emitter resistor $R_2$ in $Q_2$ for a logarithmic ratio $V_T \ln(I_{\text{ref}}/I_{\text{out}}) = I_{\text{out}} R_2$ (neglecting $I_B, V_A$). In CMOS mirrors, stacking a cascode transistor shields $M_2$'s drain near $V_{GS1} - V_{th}$, boosting $R_{\text{out}} \approx (g_{m4} + g_{mb4}) r_{o4} r_{o2}$; wide-swing cascode biasing lowers minimum output compliance from $V_{th} + 2 V_{ov}$ to $2 V_{ov}$.

## First-Principles Derivation

### A. Systematic Mismatch Across Basic, Widlar, and Wilson/Cascode Mirrors

**1. Basic MOS & BJT systematic error from Early / channel-length modulation:** For a unity-ratio ($W_2/L_2 = W_1/L_1$) basic MOS mirror biased at $V_{DS1} = V_{GS1}$ and output voltage $V_{DS2} = V_{DS1} + \Delta V_{DS}$, taking the exact fractional current error yields:

$$\frac{\Delta I}{I} \equiv \frac{I_{\text{out}} - I_{\text{ref}}}{I_{\text{ref}}} = \frac{1 + \lambda (V_{DS1} + \Delta V_{DS})}{1 + \lambda V_{DS1}} - 1 = \frac{\lambda \Delta V_{DS}}{1 + \lambda V_{DS1}} \approx \lambda \Delta V_{DS}\quad (\lambda V_{DS1} \ll 1).$$

Analogously, a basic BJT mirror experiences both base-current loss and Early slope: $\frac{I_{\text{out}}}{I_{\text{ref}}} \approx \frac{1}{1 + 2/\beta_F}\left(1 + \frac{V_{CE2} - V_{BE}}{V_A}\right)$, so $\Delta I / I \approx -\frac{2}{\beta_F} + \frac{\Delta V_{CE}}{V_A}$. At $\lambda = 0.05\text{ V}^{-1}$ and $\Delta V_{DS} = 2.0\text{ V}$, a simple MOS mirror suffers a $+10\%$ systematic ratio error!

**2. Widlar BJT DC equation and degenerated output resistance:** Writing KVL around the emitter–base loop of $Q_1$ (collector shorted to base, $I_{C1} \approx I_{\text{ref}}$) and $Q_2$ (emitter resistor $R_2$, $I_{C2} = I_{\text{out}}$) gives $V_{BE1} = V_{BE2} + I_{\text{out}} R_2$. Substituting $V_{BE} = V_T \ln(I_C / I_S)$ for matched devices ($I_{S1} = I_{S2}$) immediately proves the Widlar design law $V_T \ln(I_{\text{ref}}/I_{\text{out}}) = I_{\text{out}} R_2$. Because $Q_1$'s diode-connected impedance $r_{e1} \approx V_T / I_{\text{ref}}$ is tiny compared to $r_{\pi2} = \beta_0 V_T / I_{\text{out}}$, $Q_2$'s base acts nearly as an AC ground ($R_B' \approx 0$). Applying the exact degenerated collector output-resistance result from Week 4 yields:

$$R_{\text{out,Widlar}} = \left(R_2 \parallel r_{\pi2}\right) + r_{o2}\left[1 + g_{m2}\left(R_2 \parallel r_{\pi2}\right)\right] \approx r_{o2}\left(1 + \frac{I_{\text{out}} R_2}{V_T}\right) = r_{o2}\left[1 + \ln\!\left(\frac{I_{\text{ref}}}{I_{\text{out}}}\right)\right]$$

for $R_2 \ll r_{\pi2}$, proving that Widlar degeneration multiplies output resistance logarithmically as $I_{\text{ref}}/I_{\text{out}}$ increases!

**3. Wilson BJT and Cascode MOS mirror error suppression:** In a three-transistor Wilson BJT mirror ($Q_1$ diode-connected in the output emitter path, $Q_2$ feeding $Q_3$'s base, and $Q_3$ stacked at the output), enforcing KCL at the base of $Q_3$ and collector of $Q_1$ gives $I_{\text{ref}} = I_{C2} + I_{B3}$, $I_{E3} = I_{C1} + I_{B1} + I_{B2} = I_{C1}(1 + 2/\beta_F)$, and $I_{C2} = I_{C1}$ (matched $V_{BE}$). Since $I_{C3} = \frac{\beta_F}{\beta_F + 1} I_{E3}$ and $I_{B3} = \frac{1}{\beta_F + 1} I_{E3}$, eliminating $I_{C1}$ yields:

$$\frac{I_{\text{out}}}{I_{\text{ref}}} = \frac{I_{C3}}{I_{C2} + I_{B3}} = \frac{1}{1 + \dfrac{2}{\beta_F(\beta_F + 2)}}.$$

At $\beta_F = 50$, systematic base-current error plunges from $-3.85\%$ (simple mirror) down to $-0.077\%$, while shunt–series negative feedback lifts output resistance to $R_{\text{out,Wilson}} \approx \frac{1}{2}\beta_F r_{o3}$.

In a four-transistor cascode MOS mirror ($M_1, M_2$ bottom pair; $M_3, M_4$ stacked top pair), $M_4$ clamps $M_2$'s drain node $V_{D2}$ to $V_{G4} - V_{GS4} \approx V_{DS1}$, eliminating the large DC $\Delta V_{DS}$ offset. Moreover, an output swing $\Delta V_{\text{out}}$ at $M_4$'s drain attenuates across the cascode divider down to $M_2$'s drain by:

$$\Delta V_{D2} = \frac{\Delta V_{\text{out}}}{1 + \left(g_{m4} + g_{mb4}\right) r_{o4} + r_{o4}/r_{o2}} \approx \frac{\Delta V_{\text{out}}}{g_{m4} r_{o4}},$$

reducing systematic channel-length-modulation mismatch $\Delta I / I$ by the full intrinsic gain factor $g_{m4} r_{o4}$ while lifting $R_{\text{out}} = r_{o2} + r_{o4} + (g_{m4} + g_{mb4}) r_{o4} r_{o2}$.

### B. Active-Load Differential-to-Single-Ended Conversion Gain

Now attach a PMOS current-mirror active load ($M_3$ diode-connected on the left, $M_4$ mirroring on the right) to an NMOS differential pair ($M_1, M_2$) driven by differential small-signal input $v_{id} = v_1 - v_2$:

1. **Input current steering:** By symmetry, $v_{gs1} = +v_{id}/2$ and $v_{gs2} = -v_{id}/2$, so $M_1$ pulls small-signal drain current $i_{d1} = +\frac{1}{2} g_{m1} v_{id}$ downward from diode-connected $M_3$, while $M_2$ pushes $i_{d2} = -\frac{1}{2} g_{m1} v_{id}$ (an upward current $+\frac{1}{2} g_{m1} v_{id}$ into the output node $v_{\text{out}}$).
2. **Mirror inversion and summing:** Because $M_3$ presents low diode resistance $1/g_{m3} \ll r_{o1}, r_{o3}$, almost all of $i_{d1} = +\frac{1}{2} g_{m1} v_{id}$ flows through $M_3$ and is mirrored identically by $M_4$ *downward* into the output node $v_{\text{out}}$: $i_{d4} = +\frac{1}{2} g_{m1} v_{id}$.
3. **Total Norton short-circuit current and voltage gain:** Applying KCL at the single-ended output node $v_{\text{out}}$ sums BOTH half-circuit signal currents constructively:
   $$i_{\text{sc}} = i_{d4} - i_{d2} = \frac{1}{2} g_{m1} v_{id} - \left(-\frac{1}{2} g_{m1} v_{id}\right) = g_{m1} v_{id} \implies G_m = g_{m1}.$$
   Multiplying $G_m$ by the output node resistance $R_{\text{out}} = r_{on} \parallel r_{op} = \frac{1}{(\lambda_n + \lambda_p) I_D}$ gives the full active-loaded differential-to-single-ended voltage gain:
   $$A_{v0} = \frac{v_{\text{out}}}{v_{id}} = g_{m1}\left(r_{on} \parallel r_{op}\right) = \frac{g_{m1}}{g_{ds,n} + g_{ds,p}}.$$

Instead of forfeiting half the differential gain (as happens when taking one side of a resistively loaded pair), the active current-mirror load recovers the full factor of $2$ AND replaces passive $R_D$ with high output resistance $r_{op}$, lifting single-stage op-amp gain from $\sim 10$ to $\sim 50\text{–}150$.

## Quantitative Scaling & Regime Comparison

| Mirror Topology | Systematic Ratio Error | Output Resistance $R_{\text{out}}$ | Min. Output Compliance $V_{\text{out,min}}$ | Primary Design Advantage / Limit |
| --- | --- | --- | --- | --- |
| Simple BJT mirror | $-\frac{2}{\beta_F} + \frac{\Delta V_{CE}}{V_A}$ | $r_{o2}$ | $V_{CE,\text{sat}}$ ($\sim 0.2\text{ V}$) | Minimum headroom; poor accuracy at low $\beta_F$ |
| Beta-helper BJT mirror | $-\frac{2}{\beta_F(\beta_F + 1)} + \frac{\Delta V_{CE}}{V_A}$ | $r_{o2}$ | $V_{CE,\text{sat}}$ | Eliminates $\beta_F$ error; $R_{\text{out}}$ stays $r_{o2}$ |
| Wilson 3-BJT mirror | $-\frac{2}{\beta_F(\beta_F + 2)}$ | $\approx \frac{1}{2}\beta_F r_{o3}$ | $V_{BE} + V_{CE,\text{sat}}$ ($\sim 0.9\text{ V}$) | High $R_{\text{out}}$ & tiny $\beta_F$ error; asymmetric $V_{CE}$ |
| Widlar BJT source | Set by $V_T \ln(I_{\text{ref}}/I_{\text{out}}) = I_{\text{out}} R_2$ | $\approx r_{o2}[1 + g_{m2}(R_2 \parallel r_{\pi2})]$ | $V_{CE,\text{sat}} + I_{\text{out}} R_2$ | Compact $\mu\text{A}$ currents without M$\Omega$ resistors |
| Simple MOS mirror | $\approx \lambda (V_{DS2} - V_{GS1})$ | $r_{o2}$ | $V_{ov2}$ | High compliance; sensitive to $\lambda \Delta V_{DS}$ |
| Standard cascode MOS | $\approx \frac{\lambda \Delta V_{\text{out}}}{g_{m4} r_{o4}}$ | $r_{o2} + r_{o4} + (g_{m4} + g_{mb4}) r_{o4} r_{o2}$ | $V_{th} + 2 V_{ov}$ | Ultrahigh $R_{\text{out}}$; wastes $V_{th}$ headroom |
| Wide-swing cascode MOS | $\approx \frac{\lambda \Delta V_{\text{out}}}{g_{m4} r_{o4}}$ | $r_{o2} + r_{o4} + (g_{m4} + g_{mb4}) r_{o4} r_{o2}$ | $2 V_{ov}$ | Retains cascode $R_{\text{out}}$ with minimal headroom |

## 3. Worked Example: Active-Loaded CMOS Gain and BJT Mirror Error

Consider two synthetic calculations:
1. **Simple BJT mirror error:** With $I_{\text{ref}} = 1.200\text{ mA}$, matched devices ($1:1$), and $\beta_F = 40$ (low lateral PNP gain, neglecting $V_A$), $I_{\text{out}} = \frac{1.200}{1 + 2/40} = \frac{1.200}{1.050} = 1.1429\text{ mA}$ (a $-4.76\%$ systematic deficit). Upgrading to a Wilson mirror shrinks that deficit to $-0.119\%$.
2. **Active-loaded NMOS amplifier with PMOS current-source load:** Biased at $I_D = 0.400\text{ mA}$ with $g_{m1} = 3.20\text{ mS}$, $\lambda_n = 0.040\text{ V}^{-1}$, and $\lambda_p = 0.060\text{ V}^{-1}$:
   $$r_{on} = \frac{1}{0.040 \times 0.400\text{ mA}} = 62.50\text{ k}\Omega, \qquad r_{op} = \frac{1}{0.060 \times 0.400\text{ mA}} = 41.67\text{ k}\Omega.$$
   The parallel load resistance is $62.50 \parallel 41.67 = 25.00\text{ k}\Omega$, giving open-circuit gain $A_{v0} = -3.20\text{ mS} \times 25.00\text{ k}\Omega = -80.0$ ($38.1\text{ dB}$).

## Model Breakdown & Hardware Confounders

- **Thermal gradients across paired transistors:** Because $V_{BE}$ shifts by $-2.0\text{ mV/K}$, a mere $1.0\text{ K}$ temperature gradient between $Q_1$ and $Q_2$ creates a $\sim 3.8\%$ collector current error ($\Delta I / I \approx \Delta V_{BE} / V_T \approx 2/25.85 \approx 7.7\%$ per kelvin if uncompensated, or $\sim 3\text{–}8\%/\text{K}$ depending on bias); practical analog dies place mirror pairs symmetrically around power devices.
- **Random lithographic and threshold mismatch:** Even at matched $V_{DS}$, random dopant fluctuations and channel edge roughness produce Pelgrom mismatch variance $\sigma^2(\Delta V_{th}) = A_{V_{th}}^2 / (W L)$, requiring larger gate area $W L$ and moderate overdrive $V_{ov}$ for precision bias mirrors.
- **Mirror pole–zero doublet in active-loaded differential pairs:** Capacitance $C_m = C_{gs3} + C_{gs4}$ at the diode-connected mirror node $M_3$ introduces a pole at $\omega_{pm} = g_{m3}/C_m$ and a zero at $2\omega_{pm}$ because only half the differential signal traverses the mirror path; this pole–zero doublet causes slow settling tails in step responses.
- **Compliance collapse:** Pushing the output terminal below $V_{\text{out,min}}$ drives the output mirror transistor into triode (or BJT saturation), causing both current accuracy and $R_{\text{out}}$ to plummet.

All mirror parameters above are synthetic pedagogical values; bandgap reference trimming, dynamic element matching, and foundry Monte Carlo PDK statistics are outside this module.
