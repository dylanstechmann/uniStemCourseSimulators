# Cumulative Synthesis: End-to-End RF Coil / Receiver Link, Matching & EMI Margin Trade-Offs

## Learning aims

Optimizing one RF subsystem in isolation almost always breaks a neighboring subsystem! Crank LNA gain $G_1$ from $20$ to $120$ to chase an extra $0.8\ \mathrm{dB}$ of noise figure, and you smash downstream mixer $\mathrm{IIP3}$ and $\mathrm{SFDR}$ (`P_RF_1` in the Capstone Guide); widen a rectangular waveguide to drop wall attenuation, and you cross $f / f_{c,10} > 2.0$ into multimode $\mathrm{TE}_{20}$ chaos (`P_RF_3`); double the thickness of an aluminum chassis wall to chase shielding effectiveness, and you waste BOM budget while a single $10\ \mathrm{mm}$ gasket gap leaks interference straight into a PCB ground loop (`P_RF_4`); let rainwater wick into a $1.5\ \mathrm{m}$ coax jumper ahead of a sky-pointing LNA, and passive attenuation hits your receiver **twice**—dimming the signal AND pouring room-temperature thermal noise directly into $T_{\mathrm{sys}}$! This cumulative synthesis module unites Modules 1 through 15 into one coupled systems perspective: propagating **coax moisture-ingress upsets** ($\alpha: 0.060 \to 0.400\ \mathrm{m^{-1}}$) and **EMI seam-gasket failures** ($\ell_{\mathrm{slot}}: 1.50 \to 10.0\ \mathrm{mm}$) across all five links of baseline design `R_RF_1`, deriving exact **pre-LNA loss ceilings** ($L_{\mathrm{pre,max}}$), mapping the **LNA gain sensitivity-versus-linearity Pareto window**, and synthesizing minimum-cost multi-subsystem remediations.

## Cross-subsystem coupling map across an end-to-end RF front-end

Trace how four physical design knobs ripple simultaneously across `match_resonator`, `friis_noise_snr`, `linearity_sfdr`, `emi_shielding`, and `bench_econ`:

| Coupled design knob | Primary intended benefit | Unintended cross-link penalty | Governing physical mechanism |
|---|---|---|---|
| Raise pre-LNA coax length or $\alpha$ (or worse VSWR) | Mechanical routing convenience | **Doubly punishes** $F_{\mathrm{cas}}$, $T_{\mathrm{sys}}$, and $\mathrm{SNR}_{\mathrm{out}}$ | $L_{\mathrm{pre}} = e^{2\alpha\ell}/(1-|\Gamma_L|^2)$ attenuates signal AND injects $(L_{\mathrm{pre}}-1)T_0$ thermal noise ahead of LNA |
| Raise LNA gain $G_1$ ($20 \to 120$) | Suppresses mixer noise $(F_2 - 1)/G_1$ | Collapses $\mathrm{IIP3}_{\mathrm{ant}}$ and $\mathrm{SFDR}_V$ | $1/\mathrm{IIP3}_{\mathrm{cas}} = 1/\mathrm{IIP3}_1 + G_1/\mathrm{IIP3}_2$ amplifies blockers into mixer |
| Raise cavity loaded $Q_L$ (lower $\beta_c$) | Sharper adjacent-blocker selectivity | Clips passband $B_{3\mathrm{dB}} = f_0 / Q_L$ below signal width | Time–frequency / energy-storage bound $B_{3\mathrm{dB}} \propto 1/Q_L$ |
| Widen waveguide $a$ above $\lambda_0$ | Lowers $\mathrm{TE}_{10}$ cutoff and wall loss | Triggers $\mathrm{TE}_{20}$ overmoding ($r_{\mathrm{mode}} > 2$) | Second mode cuts on at $f_{c,20} = 2 f_{c,10} = c/a$ |
| Open chassis lid seam $\ell_{\mathrm{slot}}$ | Fewer fasteners / cheaper assembly | Collapses $S_{\mathrm{eff}}$ and spikes PCB $V_{\mathrm{loop}}$ | Aperture slot $\lambda/(2\ell_{\mathrm{slot}})$ bypasses $>1000\ \mathrm{dB}$ solid-wall absorption |

## Derivation: pre-LNA loss ceilings, sky-temperature amplification, and LNA gain Pareto windows

### 1. Exact pre-LNA passive loss ceiling ($L_{\mathrm{pre,max}}$) and sky-temperature amplification

Recall from Module 10 and the Capstone Guide that placing combined coax + mismatch passive loss $L_{\mathrm{pre}} = e^{2\alpha\ell}/(1 - |\Gamma_L|^2)$ at $T_0 = 290\ \mathrm{K}$ directly ahead of an LNA/mixer chain having standalone noise factor $F_{\mathrm{chain}} = F_1 + (F_2 - 1)/G_1$ sets overall noise factor to $F_{\mathrm{cas}} = L_{\mathrm{pre}}\,F_{\mathrm{chain}}$. Enforcing any system noise-factor ceiling $F_{\max}$ immediately locks an exact upper budget on total pre-LNA passive loss:

$$
L_{\mathrm{pre,max}} = \frac{F_{\max}}{F_{\mathrm{chain}}} = \frac{F_{\max}}{F_1 + (F_2 - 1)/G_1}.
$$

Now check why a sky-pointing instrumentation antenna ($T_A = 150.0\ \mathrm{K} < T_0 = 290.0\ \mathrm{K}$) suffers *even more harshly* from coax water ingress than a $290\ \mathrm{K}$ terrestrial link! System noise temperature is:

$$
T_{\mathrm{sys}} = T_A + T_0\,(L_{\mathrm{pre}}\,F_{\mathrm{chain}} - 1) = L_{\mathrm{pre}}\,T_0\,F_{\mathrm{chain}} - (T_0 - T_A).
$$

Because $T_0 - T_A = +140\ \mathrm{K} > 0$, multiplying $L_{\mathrm{pre}}$ by factor $k > 1$ increases $T_{\mathrm{sys}}$ by **strictly more than factor $k$**! That means coax moisture ingress not only slashes $\mathrm{SNR}_{\mathrm{out}}$ faster than $1/L_{\mathrm{pre}}$, it ALSO lowers $\mathrm{SFDR}_V = (\mathrm{IIP3}_{\mathrm{ant}} / N_{\mathrm{sys}})^{1/3}$ because $N_{\mathrm{sys}}$ grows slightly faster than $\mathrm{IIP3}_{\mathrm{ant}} \propto L_{\mathrm{pre}}$!

### 2. Feasible Pareto window for LNA gain ($G_{1,\min} \le G_1 \le G_{1,\max}$)

Solve both Link 2 ($F_{\mathrm{cas}} \le F_{\max}$) and Link 3 ($\mathrm{IIP3}_{\mathrm{ant}} \ge \mathrm{IIP3}_{\min}$) explicitly for LNA gain $G_1$ at fixed $L_{\mathrm{pre}}, F_1, F_2, \mathrm{IIP3}_1, \mathrm{IIP3}_2$:

$$
G_{1,\min} = \frac{F_2 - 1}{\dfrac{F_{\max}}{L_{\mathrm{pre}}} - F_1}, \qquad G_{1,\max} = \mathrm{IIP3}_2\left(\frac{L_{\mathrm{pre}}}{\mathrm{IIP3}_{\min}} - \frac{1}{\mathrm{IIP3}_1}\right).
$$

Whenever $G_{1,\min} \le G_1 \le G_{1,\max}$, a feasible **Pareto design window** exists! Notice what happens if pre-LNA loss $L_{\mathrm{pre}}$ grows too large (as in moisture-logged coax): the denominator $F_{\max}/L_{\mathrm{pre}} - F_1$ collapses toward zero, pushing $G_{1,\min} \to \infty$ until NO LNA gain on earth can save the noise budget! Conversely, upgrading to a higher-$\mathrm{IIP3}$ diode-ring or active mixer widens $G_{1,\max}$ upward directly.

### 3. Aperture-slot EMI cliff versus solid-wall absorption

At $f_0 = 3.00\ \mathrm{GHz}$ ($\lambda = 99.93\ \mathrm{mm}$), even a thin $1.50\ \mathrm{mm}$ 6061 aluminum wall ($\delta_s = 1.553\ \mu\mathrm{m}$) yields solid-wall absorption $t_s / \delta_s = 966$ Nepers ($> 8{,}300\ \mathrm{dB}$!). Doubling aluminum thickness to $3.00\ \mathrm{mm}$ adds weight and machining cost while accomplishing **zero** reduction in $E_{\mathrm{int}}$ whenever a $10\ \mathrm{mm}$ un-gasketed lid seam caps shielding at $S_{\mathrm{slot}} = \lambda / (2\ell_{\mathrm{slot}}) = 4.997$ ($14.0\ \mathrm{dB}$)! Because $V_{\mathrm{loop}} \propto E_{\mathrm{int}} A_{\mathrm{loop}} \propto \ell_{\mathrm{slot}} A_{\mathrm{loop}}$, **spending modest BOM budget on beryllium-copper EMI gasket finger-stock (shrinking $\ell_{\mathrm{slot}}$) and a solid continuous PCB ground plane (shrinking $A_{\mathrm{loop}}$) beats heavy machined walls by orders of magnitude!**

## Fully worked example

Execute three coupled upset and margin-ceiling calculations around baseline S-band front-end `R_RF_1` ($L = 1.50\ \mathrm{m}$, $|\Gamma_L| = 0.1829$, $\eta_{\mathrm{mis}} = 0.9665$, $f_0 = 3{,}000{,}000\ \mathrm{kHz}$, $\lambda = 99.931\ \mathrm{mm}$, $T_A = 150.0\ \mathrm{K}$, $F_1 = 1.35$, $G_1 = 20.0$, $F_2 = 6.00$, $F_{\mathrm{chain}} = 1.600$, $\mathrm{IIP3}_{\mathrm{lna}} = 10{,}000\ \mu\mathrm{J/s}$, $\mathrm{IIP3}_{\mathrm{mix}} = 80{,}000\ \mu\mathrm{J/s}$, $E_{\mathrm{ext}} = 10.0\ \mathrm{V/m}$, $A_{\mathrm{loop}} = 0.50\ \mathrm{cm^2}$).

1. **Coax moisture-ingress upset ($\alpha: 0.060 \to 0.400\ \mathrm{m^{-1}}$, plus milder $\alpha = 0.250\ \mathrm{m^{-1}}$ check):**
   - Severe ingress ($\alpha = 0.400\ \mathrm{m^{-1}}$):

$$
L_{\mathrm{line}} = \exp(2 \times 0.400 \times 1.50) = \exp(1.200) = 3.320, \qquad L_{\mathrm{pre}} = \frac{3.320}{0.9665} = 3.435,
$$

$$
F_{\mathrm{cas}} = 3.435 \times 1.600 = 5.496 \quad (\text{vs. baseline } 1.982!), \qquad T_{\mathrm{sys}} = 150.0 + 290.0(4.496) = 1453.9\ \mathrm{K}.
$$

   - Output SNR collapses $3.34\times$ from $758.6$ down to **$226.8$** ($< 400$ fail!), while $\mathrm{SFDR}_V$ slips from $8385$ to $7878$ due to the sky-temperature amplification effect!
   - *(Milder ingress $\alpha = 0.250\ \mathrm{m^{-1}}$: $L_{\mathrm{pre}} = e^{0.750}/0.9665 = 2.190$, yielding $F_{\mathrm{cas}} = 2.190 \times 1.600 = 3.504$ and $\mathrm{SNR}_{\mathrm{out}} = 376.3$—still tripping both screens!)*

2. **Exact pre-LNA loss ceiling $L_{\mathrm{pre,max}}$ and feasible $G_1$ Pareto window on `R_RF_1`:**
   - Holding $F_{\mathrm{chain}} = 1.600$ fixed under the $F_{\mathrm{cas}} \le 2.50$ screen:

$$
L_{\mathrm{pre,max}} = \frac{2.50}{1.600} = 1.5625 \qquad (1.94\ \mathrm{dB}\text{ maximum total coax + mismatch loss!}).
$$

   - Evaluating the feasible $G_1$ Pareto bounds at nominal `R_RF_1` loss $L_{\mathrm{pre}} = 1.2387$:

$$
G_{1,\min} = \frac{5.00}{(2.50 / 1.2387) - 1.35} = 7.48, \qquad G_{1,\max} = 80{,}000\left(\frac{1.2387}{2500} - \frac{1}{10{,}000}\right) = 31.64.
$$

   Look how crisp that feasible Pareto corridor is: **$7.5 \le G_1 \le 31.6$**! `R_RF_1` ($G_1 = 20$) and `P_RF_2` ($G_1 = 22$) sit safely near the center of the window, whereas `P_RF_1` ($G_1 = 120$) rockets nearly $4\times$ above $G_{1,\max}$!

3. **Enclosure EMI gasket failure upset ($\ell_{\mathrm{slot}}: 1.50 \to 10.0\ \mathrm{mm}$):**
   - Slot shielding plunges $6.67\times$:

$$
S_{\mathrm{eff}} = S_{\mathrm{slot}} = \frac{99.931\ \mathrm{mm}}{2\,(10.0\ \mathrm{mm})} = 4.997, \qquad E_{\mathrm{int}} = \frac{10.0}{4.997} = 2.001\ \mathrm{V/m},
$$

$$
V_{\mathrm{loop}} = 10^3\left(\frac{2\pi}{0.099931}\right)(2.001)(0.50 \times 10^{-4}) = 6.292\ \mathrm{mV} \quad (\text{vs. } 2.00\ \mathrm{mV}\text{ cap!}).
$$

   If a field receiver suffers BOTH faults simultaneously (moisture-logged coax + $10\ \mathrm{mm}$ lid gap), the lowest-cost effective remediation is replacing the wet coax jumper AND installing conductive EMI finger-stock across the lid seam—never thickening aluminum walls or cranking LNA gain to $150$!

## Regimes, assumptions, and non-regulatory scope boundaries

Real coupled RF front-ends also experience temperature-dependent LNA gain drift, RF coil detuning under sample motion, and inter-stage VSWR ripple (requiring isolator or balanced-amplifier architectures when stability factor $K < 1$). All coupled upset scenarios and Pareto trade-offs in this personal hobby and learning open-source STEM module are `synthetic-original` AI-assisted educational models (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no FCC/ITU RF transmitter authorization, medical-MRI SAR safety clearance, CISPR/MIL-STD regulatory EMC certification, PE design stamp, university academic credit, or HR credentialing**.
