# PMT/APD Gain, Shot Noise, Dynamic Range & Stain Index Optimization

## Learning aims

Collecting fluorescence photons through an objective and filter stack is only half the measurement chain; converting a few hundred to a few hundred thousand arriving photons into clean digital intensities across five orders of magnitude requires low-noise photodetection and disciplined gain calibration. Two detector technologies dominate modern cytometers: vacuum **photomultiplier tubes (PMTs)**, which amplify single photoelectrons by $10^5\text{–}10^7$ across a high-voltage dynode cascade, and solid-state **avalanche photodiodes (APDs)** (or silicon photomultipliers), which achieve vastly higher red/near-infrared quantum efficiency at low bias voltages. Neither detector is magic: both obey fundamental Poisson photoelectron counting statistics, excess multiplication noise, and finite electronic-noise floors.

This module develops photodetection and resolution metrology from first principles: PMT power-law dynode gain $G \propto V^\alpha$, photoelectron shot-noise relative standard deviation $\mathrm{CV}_{\mathrm{shot}} = \sqrt{F / N_{\mathrm{pe}}}$, quadrature combination of photon shot noise and electronic noise, the **Stain Index** $\mathrm{SI} = (\mathrm{MFI}_{\mathrm{pos}} - \mathrm{MFI}_{\mathrm{neg}}) / (2\,\mathrm{rSD}_{\mathrm{neg}})$ for objective assay resolution benchmarking, detector $Q$–$B$ (quantum efficiency and background) calibration, and why voltage/gain "voltration" curves and antibody titration curves plateau and then turn downward.

Every detector specification, photoelectron count, antibody titration curve, and Stain Index table in this reading is a `synthetic-original` computational teaching model authored for a personal hobby and learning open-source STEM project developed with substantial AI assistance. This package is unreviewed, formative-only, strictly computational and synthetic, and strictly non-clinical: it provides zero clinical diagnostic cytometry protocols, zero instrument service or high-voltage hardware instructions, and zero CLIA, CAP, FDA, IRB, or academic credentialing claims.

## Photoelectron statistics: why cranking detector voltage cannot beat shot noise

When $N_{\mathrm{ph}}$ fluorescence photons strike a detector photocathode or silicon depletion layer with quantum efficiency $\mathrm{QE}$ ($0 < \mathrm{QE} < 1$), the expected number of primary photoelectrons generated is $N_{\mathrm{pe}} = \mathrm{QE}\,N_{\mathrm{ph}}$. Because photon arrival and photoelectric emission follow Poisson statistics, the primary photoelectron count carries irreducible variance $\mathrm{Var}(N_{\mathrm{pe}}) = N_{\mathrm{pe}}$.

During internal multiplication—either secondary-electron cascades across $n$ PMT dynodes or impact ionization inside an APD—each primary photoelectron produces a slightly variable number of output electrons. That stochastic amplification multiplies the variance by the **excess noise factor** $F \ge 1$ (typically $F \approx 1.2\text{–}1.5$ for a well-biased PMT and $F \approx 2.0\text{–}2.5$ for a linear-mode Si APD). Adding gain-independent dark and preamplifier electronic variance $\sigma_{\mathrm{elec}}^2$ (referred to input photoelectrons at gain $G$) reveals why raising PMT voltage helps up to a point and then stops improving resolution!

## Derivation: PMT gain scaling, shot-noise CV, Stain Index & APD-vs-PMT SNR

### 1. PMT power-law dynode gain

In an $n$-stage vacuum PMT biased at total voltage $V$, each dynode emits $\delta \propto (V/n)^k$ secondary electrons per incident electron ($k \approx 0.65\text{–}0.80$). Cascading $n$ identical dynodes produces overall electron gain $G = \delta^n$, which scales as a steep power law in bias voltage:

$$
\frac{G_2}{G_1} = \left(\frac{V_2}{V_1}\right)^{\alpha}, \qquad \alpha = k n.
$$

For a typical 10-stage PMT with $\alpha = 7.0$, nudging voltage upward by just $10\%$ nearly doubles output signal amplitude! Because both signal and amplified photoelectron noise multiply by $G$ equally, gain acts purely as an electronic magnifier once amplified optical background exceeds the preamplifier's fixed electronic noise floor.

### 2. Photoelectron shot noise, excess noise, and total input-referred variance

Referring output signal variance back to primary photoelectrons, total standard deviation combines amplified shot noise and fixed electronic dark/readout noise in quadrature:

$$
\sigma_{\mathrm{tot}} = \sqrt{F\,N_{\mathrm{pe}} + \sigma_{\mathrm{elec}}^2}.
$$

In the photon-limited regime ($F N_{\mathrm{pe}} \gg \sigma_{\mathrm{elec}}^2$), the fractional **shot-noise coefficient of variation** depends solely on primary photoelectrons $N_{\mathrm{pe}}$ and excess noise factor $F$:

$$
\mathrm{CV}_{\mathrm{shot}} = \frac{\sqrt{F\,N_{\mathrm{pe}}}}{N_{\mathrm{pe}}} = \sqrt{\frac{F}{N_{\mathrm{pe}}}}.
$$

Doubling collected photons only improves $\mathrm{CV}_{\mathrm{shot}}$ by $\sqrt{2}$, while quadrupling $N_{\mathrm{pe}}$ halves $\mathrm{CV}_{\mathrm{shot}}$. Conversely, comparing two detectors receiving identical incident photon flux $N_{\mathrm{ph}}$ in the shot-noise-limited regime shows that signal-to-noise ratio scales as:

$$
\mathrm{SNR} = \frac{N_{\mathrm{pe}}}{\sqrt{F\,N_{\mathrm{pe}}}} = \sqrt{\frac{\mathrm{QE}}{F}}\,\sqrt{N_{\mathrm{ph}}} \implies \frac{\mathrm{SNR}_{\mathrm{APD}}}{\mathrm{SNR}_{\mathrm{PMT}}} = \sqrt{\frac{\mathrm{QE}_{\mathrm{APD}}/F_{\mathrm{APD}}}{\mathrm{QE}_{\mathrm{PMT}}/F_{\mathrm{PMT}}}}.
$$

At near-infrared wavelengths ($750\text{–}850\ \mathrm{nm}$), multialkali PMT quantum efficiency collapses toward $5\text{–}10\%$ while silicon APDs maintain $65\text{–}80\%$ quantum efficiency—more than compensating for the APD's higher excess noise factor $F$!

### 3. Stain Index and robust dispersion

To quantify how cleanly a stained positive population separates from an unstained or negative population while remaining insensitive to outlier debris, cytometry metrology uses the **Stain Index ($\mathrm{SI}$)**:

$$
\mathrm{SI} = \frac{\mathrm{MFI}_{\mathrm{pos}} - \mathrm{MFI}_{\mathrm{neg}}}{2\,\mathrm{rSD}_{\mathrm{neg}}},
$$

where $\mathrm{MFI}_{\mathrm{pos}}$ and $\mathrm{MFI}_{\mathrm{neg}}$ are median fluorescence intensities and $\mathrm{rSD}_{\mathrm{neg}} = 0.7413 \times \mathrm{IQR}_{\mathrm{neg}}$ (or $1.4826 \times \mathrm{MAD}_{\mathrm{neg}}$) is the robust standard deviation of the negative population. Dividing by $2\,\mathrm{rSD}_{\mathrm{neg}}$ scales directly with the width of the negative baseline.

During a **voltration** (stepping detector voltage upward at fixed antibody concentration), $\mathrm{SI}$ climbs sharply at low voltage as optical background rises above fixed electronic noise ($\sigma_{\mathrm{elec}}$), then flattens onto a broad plateau once $\mathrm{rSD}_{\mathrm{neg}}$ is dominated by cell autofluorescence and photon shot noise (typically when $\mathrm{rSD}_{\mathrm{neg}} \approx 2.5\text{–}3\times \mathrm{rSD}_{\mathrm{elec}}$). Pushing voltage even higher adds zero resolution while driving bright positive events into the top-of-scale ADC saturation ceiling (e.g., $2^{18} = 262{,}144$ channels on an 18-bit linear ADC)! During an **antibody titration** (stepping antibody concentration upward at fixed optimal gain), $\mathrm{SI}$ rises as specific receptor sites saturate, reaches a distinct maximum, and then *falls* at excessive antibody concentration because nonspecific Fc/membrane sticking raises $\mathrm{MFI}_{\mathrm{neg}}$ and broadens $\mathrm{rSD}_{\mathrm{neg}}$ even after $\mathrm{MFI}_{\mathrm{pos}}$ has plateaued.

## Fully worked example

Evaluate five synthetic photodetector and Stain Index benchmarks (matching the titration replicates in the practice bank):

1. **Photoelectron shot-noise CV at $N_{\mathrm{pe}} = 400$ vs. $N_{\mathrm{pe}} = 1600$ with PMT excess noise factor $F = 1.44$:**
   At $N_{\mathrm{pe}} = 400$ primary photoelectrons:
   $$
   \mathrm{CV}_{\mathrm{shot}} = 100 \sqrt{\frac{1.44}{400}} = 100 \sqrt{0.00360} = 6.000\%.
   $$
   Quadrupling collected photoelectrons to $N_{\mathrm{pe}} = 1600$ halves the shot-noise CV:
   $$
   \mathrm{CV}_{\mathrm{shot}} = 100 \sqrt{\frac{1.44}{1600}} = 100 \sqrt{0.000900} = 3.000\%.
   $$

2. **PMT gain boost under a $+10\%$ voltage step ($500\ \mathrm{V} \to 550\ \mathrm{V}$, exponent $\alpha = 7.0$):**
   $$
   \frac{G_2}{G_1} = \left(\frac{550}{500}\right)^{7.0} = (1.10)^{7.0} = 1.9487\ \mathrm{fold}.
   $$

3. **Stain Index resolution metric:**
   A synthetic CD4-PE stain yields $\mathrm{MFI}_{\mathrm{pos}} = 12{,}400$, $\mathrm{MFI}_{\mathrm{neg}} = 400$, and $\mathrm{rSD}_{\mathrm{neg}} = 150$:
   $$
   \mathrm{SI} = \frac{12{,}400 - 400}{2 \times 150} = \frac{12{,}000}{300} = 40.00.
   $$
   Across a synthetic three-dose titration series at $1.0$, $4.0$, and $16.0\ \mu\mathrm{g/mL}$, replicate Stain Indices average $18.0$ (sub-saturating binding), peak at $42.0$ at $4.0\ \mu\mathrm{g/mL}$ (optimal receptor saturation with minimal background), and drop to $28.0$ at $16.0\ \mu\mathrm{g/mL}$ as excess antibody inflates nonspecific background variance.

4. **Quadrature total input-referred photoelectron noise ($\sigma_{\mathrm{tot}}$):**
   With $F = 1.40$, $N_{\mathrm{pe}} = 250$ photoelectrons, and electronic noise floor $\sigma_{\mathrm{elec}} = 15.0$ equivalent photoelectrons:
   $$
   \sigma_{\mathrm{tot}} = \sqrt{(1.40)(250) + (15.0)^2} = \sqrt{350.0 + 225.0} = \sqrt{575.0} = 23.979\ \mathrm{photoelectrons}.
   $$

5. **Far-red $780\ \mathrm{nm}$ Si APD ($\mathrm{QE} = 70\%$, $F = 2.20$) vs. multialkali PMT ($\mathrm{QE} = 10\%$, $F = 1.50$) SNR ratio:**
   $$
   \frac{\mathrm{SNR}_{\mathrm{APD}}}{\mathrm{SNR}_{\mathrm{PMT}}} = \sqrt{\frac{0.70 / 2.20}{0.10 / 1.50}} = \sqrt{\frac{0.318182}{0.066667}} = \sqrt{4.77273} = 2.1847\ \mathrm{fold}.
   $$
   Despite a higher excess noise factor, the APD's sevenfold quantum-efficiency advantage more than doubles single-cell signal-to-noise ratio in the far red.

## Regimes and model breakdown

Photodetection and Stain Index models break down whenever biological, electronic, or calibration assumptions fail:

- **Detector nonlinearity and ADC clipping:** Above the linear anode-current ceiling of a PMT (or at the maximum count of an 18-bit/24-bit ADC), bright positive events compress or pile onto the top scale edge. Clipping destroys fluorescence compensation (Module 4) because spillover ratios calculated from unsaturated controls no longer hold for clipped events!
- **Display distortion on pure logarithmic scales:** Because electronic baseline subtraction and fluorescence compensation routinely yield small negative numbers around zero, pure $\log_{10}$ axes clip all nonpositive events onto the axis floor and fabricate artificial bimodal peaks. Modern cytometers apply **biexponential (Logicle) or inverse hyperbolic sine ($\operatorname{arcsinh}(x / c)$)** transforms that behave linearly near zero and logarithmically at high intensities.
- **Intrinsic cell autofluorescence dominating $B$:** Large myeloid cells, macrophages, and aged lipofuscin-rich tissue cells emit strong intrinsic autofluorescence (elevating optical background $B$ orders of magnitude above beads). A voltage calibrated exclusively on dim polystyrene calibration beads can sit suboptimally or clip bright autofluorescent primary cells.
- **Temperature-dependent APD dark current:** Unlike vacuum PMTs, silicon APDs exhibit exponentially rising thermal dark current and gain drift with junction temperature, demanding active thermoelectric Peltier stabilization for stable $Q$–$B$ metrology.

All detector gain exponents, photoelectron counts, titration replicates, and Stain Index values in this reading are `synthetic-original` computational teaching models from an AI-assisted personal hobby and learning open-source STEM project; they are unreviewed, formative-only, strictly non-clinical, and carry zero clinical diagnostic or hardware-calibration SOP claims.
