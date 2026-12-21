# pH measurement and buffer preparation

Cells, enzymes and many assays are sensitive to pH, so buffers are made and checked constantly. A pH meter is a voltmeter attached to an electrode whose response must be calibrated every day it is used. This lesson covers calibration and its acceptance checks, electrode care, and making a buffer that has the right pH at the temperature where it will be used.

## Learning objectives

By the end of this lesson, you should be able to:

1. Calibrate a pH meter with two or three buffers, compute the electrode slope as a percentage of the theoretical value, and decide whether the calibration is acceptable.
2. Convert an electrode reading in millivolts to pH from a calibration.
3. Plan a buffer from the Henderson–Hasselbalch equation, then explain why the pH must still be measured and adjusted.
4. Account for temperature: the electrode's slope, automatic temperature compensation, and the temperature dependence of the buffer itself.

## How the electrode responds

A glass pH electrode develops a potential that changes linearly with pH. The theoretical change, the Nernst slope, is (RT ln 10)/F: 59.16 mV per pH unit at 25 °C, 58.17 at 20 °C and 61.54 at 37 °C. At pH 7 a typical combination electrode reads close to 0 mV, and the reading rises as pH falls. Real electrodes have a slope a little below theoretical and an offset from 0 mV, both of which drift as the electrode ages. Calibration measures them.

## Calibration

Calibrate with fresh standard buffers that bracket the expected sample pH, usually pH 7.00 first and then 4.01, 10.01 or both. Rinse the electrode with water between buffers and blot it dry; do not wipe the glass bulb, which can build up static and damage the hydrated layer.

**Example.** At 25 °C the pH 7.00 buffer reads +3.5 mV and the pH 4.01 buffer reads +172.0 mV. The slope is (172.0 − 3.5)/(7.00 − 4.01) = 56.35 mV per pH unit, which is 56.35/59.16 = 95.3% of theoretical. The offset at pH 7 is +3.5 mV. Laboratories commonly accept slopes of about 95–105% and offsets within about ±30 mV; your laboratory's SOP sets the actual limits. Here the slope is at the low edge: the calibration may be used, but the electrode should be cleaned or replaced soon.

A sample reading +60.0 mV then has pH = 7.00 − (60.0 − 3.5)/56.35 = 6.00. Readings outside the calibrated range are extrapolations; recalibrate with a bracketing buffer before trusting them.

## Electrode care

- Store the electrode in its storage solution (usually concentrated KCl), never dry and never in pure water, which leaches ions from the glass and the reference junction.
- Keep the fill hole open during measurements on refillable electrodes so the electrolyte flows through the junction.
- Stir samples and buffers the same way, and wait for a stable reading.
- Protein and Tris solutions can clog the reference junction; clean as the manufacturer directs if response becomes slow.

## Planning a buffer

The Henderson–Hasselbalch equation gives the ratio of base to acid forms needed for a target pH:

  pH = pKa + log₁₀([base]/[acid]).

**Example.** For 1.00 L of 0.100 M sodium phosphate at pH 7.40, using pKa₂ = 7.20: [base]/[acid] = 10^0.20 = 1.585, so the acid fraction is 1/2.585 = 0.387. That is 0.0387 mol of NaH₂PO₄ (5.34 g of the monohydrate, M = 137.99 g/mol) and 0.0613 mol of Na₂HPO₄ (8.70 g anhydrous, M = 141.96 g/mol).

The calculation gets you close; it does not finish the job. The tabulated pKa applies at a particular temperature and at low ionic strength, and a 0.1 M phosphate buffer is not dilute. So dissolve the components in about 80% of the final volume, measure the pH with a calibrated meter, adjust with small amounts of acid or base, and only then bring to volume, as the [solution-preparation lesson](01-concentration-and-solution-preparation.md) describes. Single-component buffers such as Tris are made the same way: dissolve Tris base and titrate down with HCl to the target pH.

## Temperature

Temperature enters in two separate ways, and they are easy to confuse.

- **The electrode.** The slope changes with temperature, following the Nernst equation. Automatic temperature compensation (ATC) corrects for this using a temperature probe. It does not change the sample's actual pH.
- **The buffer.** The pKa of the buffer itself changes with temperature. Tris is the classic example: its pKa falls by about 0.028 per °C. A Tris buffer adjusted to pH 8.00 at 25 °C and used at 4 °C is near pH 8.00 − 0.028 × (4 − 25) = 8.59. Phosphate changes much less.

So adjust a buffer's pH at the temperature where it will be used, or correct for the known shift, and record the temperature with the pH.

## First-principles derivation

Designing a buffer that holds its pH under load and at the intended working temperature rests on three linked physical equations: ionic activity in the Henderson–Hasselbalch relation, the Van Slyke buffer-capacity derivative, and the Nernst plus van 't Hoff temperature derivatives.

### 1. Activity versus concentration in the Henderson–Hasselbalch equation

Thermodynamically, pH is defined from the hydrogen-ion **activity** $a_{\text{H}^+} = \gamma_{\text{H}^+}[\text{H}^+]$ rather than molar concentration alone, and the true acid dissociation constant $K_a^{\circ}$ is an activity ratio:

$$
K_a^{\circ} = \frac{a_{\text{H}^+}\,a_{\text{A}^-}}{a_{\text{HA}}} = a_{\text{H}^+}\left(\frac{[\text{A}^-]}{[\text{HA}]}\right)\left(\frac{\gamma_{\text{A}^-}}{\gamma_{\text{HA}}}\right)
$$

Taking $-\log_{10}$ of both sides separates the stoichiometric concentration ratio from the activity-coefficient shift:

$$
\text{pH} = \text{p}K_a^{\circ} + \log_{10}\!\left(\frac{[\text{A}^-]}{[\text{HA}]}\right) + \log_{10}\!\left(\frac{\gamma_{\text{A}^-}}{\gamma_{\text{HA}}}\right) = \text{p}K_a^{\prime} + \log_{10}\!\left(\frac{[\text{A}^-]}{[\text{HA}]}\right)
$$

Here $\text{p}K_a^{\prime} = \text{p}K_a^{\circ} + \log_{10}(\gamma_{\text{A}^-}/\gamma_{\text{HA}})$ is the **conditional (apparent) $\text{p}K_a$** at ionic strength $I = \frac{1}{2}\sum_i c_i z_i^2$. By the extended Debye–Hückel approximation at $25\,^\circ\text{C}$, $\log_{10}\gamma_i \approx -0.509\,z_i^2\sqrt{I}/(1 + \sqrt{I})$. For the second dissociation of phosphate ($\text{H}_2\text{PO}_4^- \rightleftharpoons \text{HPO}_4^{2-} + \text{H}^+$), the squared charge increases from $z^2 = 1$ to $z^2 = 4$, so $\log_{10}(\gamma_{\text{HPO}_4^{2-}}/\gamma_{\text{H}_2\text{PO}_4^-}) \approx -3 \times 0.509\,\sqrt{I}/(1+\sqrt{I})$. At $I = 0.20\text{ M}$ (typical of a $0.10\text{ M}$ phosphate buffer), this drops $\text{p}K_{a2}^{\prime}$ by roughly $0.45$ units below its infinite-dilution value $\text{p}K_{a2}^{\circ} = 7.20$—explaining quantitatively why a Henderson–Hasselbalch recipe made from tabulated $\text{p}K_a^{\circ}$ lands close to the target yet always requires measurement and adjustment with a calibrated pH meter.

### 2. Van Slyke buffer capacity $\beta$ and its maximum at $\text{pH} = \text{p}K_a$

Buffer capacity $\beta$ is defined as the moles per litre of strong base $C_b$ needed to raise solution pH by one infinitesimal unit: $\beta = d C_b / d\text{pH}$. For a monoprotic weak acid of total concentration $C_{\text{tot}} = [\text{HA}] + [\text{A}^-]$ titrated with strong base of concentration $C_b$, charge balance gives $C_b + [\text{H}^+] = [\text{A}^-] + [\text{OH}^-]$, while mass balance and $K_a = [\text{H}^+][\text{A}^-]/[\text{HA}]$ give $[\text{A}^-] = C_{\text{tot}} K_a / (K_a + [\text{H}^+])$. Thus:

$$
C_b = C_{\text{tot}}\,\frac{K_a}{K_a + [\text{H}^+]} + \frac{K_w}{[\text{H}^+]} - [\text{H}^+]
$$

Differentiating with respect to $\text{pH}$ via the chain rule $\frac{d}{d\text{pH}} = \frac{d[\text{H}^+]}{d\text{pH}}\frac{d}{d[\text{H}^+]} = -(\ln 10)\,[\text{H}^+]\frac{d}{d[\text{H}^+]}$ (with $\ln 10 \approx 2.303$) yields the **Van Slyke equation**:

$$
\beta = \frac{d C_b}{d\text{pH}} = 2.303\left(C_{\text{tot}}\,\frac{K_a[\text{H}^+]}{(K_a + [\text{H}^+])^2} + [\text{H}^+] + [\text{OH}^-]\right)
$$

In the practical buffering window ($3 < \text{pH} < 11$), the water terms $[\text{H}^+] + [\text{OH}^-]$ are negligible compared with $C_{\text{tot}}$. Writing $u = [\text{H}^+]/K_a = 10^{\text{p}K_a - \text{pH}}$ simplifies the buffer term to $\beta \approx (\ln 10)\,C_{\text{tot}}\,\frac{u}{(1 + u)^2}$. Setting $\frac{d}{du}\!\left[\frac{u}{(1+u)^2}\right] = \frac{1 - u}{(1+u)^3} = 0$ locates the unique peak at $u = 1$ ($\text{pH} = \text{p}K_a$), where $\frac{u}{(1+u)^2} = \frac{1}{4}$:

$$
\beta_{\max} = \frac{\ln 10}{4}\,C_{\text{tot}} \approx 0.576\,C_{\text{tot}}
$$

One pH unit away from $\text{p}K_a$ ($u = 10$ or $u = 0.1$), $\frac{u}{(1+u)^2} = \frac{10}{121} \approx 0.0826$, so $\beta$ drops to $33.1\%$ of $\beta_{\max}$; two units away ($u = 100$), $\beta$ collapses to $3.9\%$ of $\beta_{\max}$—the quantitative reason behind the bench rule that a buffer is effective only within $\text{p}K_a \pm 1$.

### 3. Nernst electrode slope and van 't Hoff buffer $\text{p}K_a$ temperature drift

A glass pH electrode responds to the transmembrane chemical potential difference of $\text{H}^+$ according to the Nernst equation around its isopotential point $\text{pH}_{\text{iso}} \approx 7.00$:

$$
E(T) = E_0 - S(T)\,(\text{pH} - \text{pH}_{\text{iso}}), \qquad S(T) = \frac{R T \ln 10}{F}
$$

Because $S(T)$ is strictly proportional to absolute temperature $T$ in kelvin ($R = 8.3145\text{ J mol}^{-1}\text{ K}^{-1}$, $F = 96485\text{ C mol}^{-1}$), automatic temperature compensation (ATC) simply scales the slope by $T / 298.15\text{ K}$ when converting measured millivolts to pH. Separately, the buffer's own acid-dissociation equilibrium shifts with temperature according to the van 't Hoff relation:

$$
\frac{d\text{p}K_a}{dT} = -\frac{\Delta H_{\text{ion}}^{\circ}}{(\ln 10)\,R T^2}
$$

Primary amine buffers such as Tris have a large positive ionization enthalpy ($\Delta H_{\text{ion}}^{\circ} \approx +47.5\text{ kJ/mol}$), producing a steep drift $d\text{p}K_a / dT \approx -0.028\text{ K}^{-1}$, whereas phosphate ($\Delta H_{\text{ion}}^{\circ} \approx +4\text{ kJ/mol}$) shifts by only $\approx -0.0028\text{ K}^{-1}$ (tenfold less). Because ATC only knows $S(T)$ and cannot know $\Delta H_{\text{ion}}^{\circ}$ of your buffer, ATC never compensates for chemical $\text{p}K_a$ drift.

## Quantitative scaling and regime comparison

The table below shows how Van Slyke buffer capacity (for $C_{\text{tot}} = 0.100\text{ mol/L}$) decays away from $\text{p}K_a$, alongside temperature-sensitivity scaling for common biological buffers (synthetic/reference values):

| Offset $|\text{pH} - \text{p}K_a|$ | Acid/base ratio $u = 10^{\text{p}K_a - \text{pH}}$ | Capacity $\beta$ (mmol/L per pH) | Share of $\beta_{\max}$ | Acid/base perturbation for $\Delta\text{pH} = 0.10$ | Bench assessment |
| --- | --- | --- | --- | --- | --- |
| $0.0$ | $1.00$ | $57.6$ | $100.0\%$ | $\approx 5.8\text{ mmol/L}$ | Optimal buffer centre ($\beta_{\max} = 0.576\,C_{\text{tot}}$) |
| $0.5$ | $0.316$ or $3.16$ | $42.0$ | $73.0\%$ | $\approx 4.2\text{ mmol/L}$ | Strong buffering on both sides |
| $1.0$ | $0.100$ or $10.0$ | $19.0$ | $33.1\%$ | $\approx 1.9\text{ mmol/L}$ | Practical edge of useful range ($\text{p}K_a \pm 1$) |
| $1.5$ | $0.0316$ or $31.6$ | $6.84$ | $11.9\%$ | $\approx 0.68\text{ mmol/L}$ | Weak; rapid drift on one side |
| $2.0$ | $0.0100$ or $100$ | $2.26$ | $3.9\%$ | $\approx 0.23\text{ mmol/L}$ | Unbuffered; choose a different buffer species |

## Model breakdown and bench confounders

- **Liquid-junction potential and Tris-silver precipitation.** Standard $\text{Ag/AgCl}$ reference junctions precipitate $\text{Ag}_2\text{O}$ or $\text{Ag}$–Tris complexes when used in Tris or protein-rich buffers, clogging the porous frit and producing a drifting liquid-junction potential ($E_j$) that mimics an offset shift and sluggish response. Double-junction or calomel-style electrodes prevent Tris clogging.
- **Alkaline (sodium) error and acid error.** Above $\text{pH} \approx 11$ in high-$\text{Na}^+$ solutions, ordinary silicate glass responds partially to $\text{Na}^+$ ions, reporting a pH systematically lower than the true value. Below $\text{pH} \approx 1$, hydration-layer saturation causes slight positive error.
- **Dilution shift of concentrated stocks.** Making a $10\times$ phosphate buffer at pH $7.40$ and diluting it $10$-fold changes ionic strength $I$ by an order of magnitude; because $\gamma_{\text{HPO}_4^{2-}}/\gamma_{\text{H}_2\text{PO}_4^-}$ moves closer to $1$ upon dilution, the diluted $1\times$ buffer typically shifts *upward* by $0.1\text{--}0.2\text{ pH}$ units relative to the $10\times$ stock. Always verify final pH at working ($1\times$) concentration and temperature.
- **Dissolved $\text{CO}_2$ in weakly buffered alkaline solutions.** Alkaline calibration standards (pH $10.01$) and low-concentration buffers absorb atmospheric $\text{CO}_2$ to form carbonic acid, steadily pulling their pH downward—which is why pH $10$ standards must be poured fresh and discarded after calibration.

## Common mistakes

- Calibrating once a week, or with old or contaminated buffers.
- Measuring outside the range bracketed by the calibration buffers.
- Assuming ATC corrects the buffer's pH for temperature.
- Bringing the buffer to volume before adjusting its pH.
- Storing the electrode in pure water.

## Worked example

**Problem.** A meter is calibrated at 25 °C with pH 7.00 (−2.0 mV) and pH 10.01 (−170.6 mV) buffers. Is the calibration acceptable against a 95–105% slope limit, and what is the pH of a sample at −120.0 mV?

**Step 1: slope.** (−170.6 − (−2.0))/(10.01 − 7.00) = −168.6/3.01 = −56.01 mV per pH unit; the magnitude is 56.01/59.16 = 94.7% of theoretical.

**Step 2: verdict.** 94.7% is below 95%, so the calibration fails. Clean the electrode, use fresh buffers and recalibrate; replace the electrode if the slope stays low.

**Step 3: what the reading would have meant.** Using the failed calibration anyway, pH = 7.00 + (−120.0 − (−2.0))/(−56.01) = 9.11. The number can be computed, but it should not be reported.

## Limits of this lesson

Buffer pKa values and the Tris temperature coefficient are rounded literature-style values used for illustration; check the value for your buffer and conditions. Activity effects are described qualitatively. Acceptance limits for slope and offset are examples; your SOP sets the real ones. Reference electrodes, ion-selective electrodes and pH measurement in non-aqueous or very viscous samples are not covered.
