# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only synthetic-original rows from `assignments/capstone-rehearsal.csv` and summarizes the target checks for `assignments/capstone-candidates.csv` so learners can verify their calculation pipeline independently. It is strictly formative and does not represent any physical microscope, laser safety sign-off, clinical diagnostic criterion, or traceable calibration certificate.

## Screening equations and thresholds

For each candidate row with emission wavelength $\lambda$ (nm), numerical aperture $\mathrm{NA}$, camera pixel pitch $p_{\mathrm{cam}}$ ($\mu\text{m}$), magnification $M$, incident signal photons per pixel $\Phi_{\mathrm{pix}}$, filter transmittance $T_{\mathrm{filt}}$, quantum efficiency $\eta_{\mathrm{QE}}$, background $B$ ($\text{e}^-$), read noise $\sigma_r$ ($\text{e}^-$), bleed-through fraction $\beta$, and full-well capacity $N_{\mathrm{FW}}$ ($\text{e}^-$):

$$d_R = \frac{0.61\,\lambda}{\mathrm{NA}} \le 350\ \text{nm}, \qquad p_{\mathrm{obj}} = \frac{1000\,p_{\mathrm{cam}}}{M}, \qquad r_N = \frac{p_{\mathrm{obj}}}{\lambda/(4\,\mathrm{NA})} \le 1.00,$$

$$S = \Phi_{\mathrm{pix}}\,T_{\mathrm{filt}}\,\eta_{\mathrm{QE}}, \qquad f_{\mathrm{sat}} = \frac{S + B}{N_{\mathrm{FW}}} \le 0.80, \qquad \mathrm{SNR} = \frac{S}{\sqrt{S + B + \sigma_r^2}} \ge 10.0, \qquad \beta \le 0.10.$$

If $S + B \ge N_{\mathrm{FW}}$ ($f_{\mathrm{sat}} \ge 1.00$), the pixel is clipped at saturation and the linear SNR formula is not valid.

## Rehearsal candidate R_OPT_1

- **Rayleigh resolution:** $d_R = 0.61 \times 520 / 1.20 = 264.33\text{ nm}$ (pass, $\le 350\text{ nm}$).
- **Nyquist sampling ratio:** $p_{\mathrm{obj}} = 6000 / 60 = 100.00\text{ nm}$ and $p_{\mathrm{Nyq}} = 520 / (4 \times 1.20) = 108.33\text{ nm}$, giving $r_N = 100.00 / 108.333 = 0.9231$ (pass, $\le 1.00$).
- **Signal and full-well headroom:** $S = 1200 \times 0.80 \times 0.85 = 816.00\text{ e}^-$; $S + B = 856.00\text{ e}^-$, so $f_{\mathrm{sat}} = 856.00 / 30000 = 0.02853$ (pass, $\le 0.80$, well below clipping).
- **Pixel SNR:** $\mathrm{SNR} = 816.00 / \sqrt{816.00 + 40.0 + 2.0^2} = 816.00 / \sqrt{860.0} = 27.8254$ (pass, $\ge 10.0$). Signal shot noise contributes $816 / 860 = 94.9\%$ of total variance, so `R_OPT_1` operates firmly in the shot-noise-limited regime.
- **Spectral purity:** $\beta = 0.06$ (pass, $\le 0.10$).

`R_OPT_1` passes all five synthetic optical-train screens.

## Rehearsal candidate R_OPT_2

- **Rayleigh resolution:** $d_R = 0.61 \times 580 / 0.75 = 471.73\text{ nm}$ (fail, $> 350\text{ nm}$).
- **Nyquist sampling ratio:** $p_{\mathrm{obj}} = 6500 / 20 = 325.00\text{ nm}$ and $p_{\mathrm{Nyq}} = 580 / (4 \times 0.75) = 193.33\text{ nm}$, giving $r_N = 325.00 / 193.333 = 1.6810$ (fail, $> 1.00$, strongly undersampled).
- **Signal and full-well headroom:** $S = 1500 \times 0.75 \times 0.80 = 900.00\text{ e}^-$; $S + B = 960.00\text{ e}^-$, so $f_{\mathrm{sat}} = 960.00 / 30000 = 0.03200$ (pass, $\le 0.80$).
- **Pixel SNR:** $\mathrm{SNR} = 900.00 / \sqrt{900.00 + 60.0 + 2.5^2} = 900.00 / \sqrt{966.25} = 28.9533$ (pass, $\ge 10.0$).
- **Spectral purity:** $\beta = 0.14$ (fail, $> 0.10$).

`R_OPT_2` actually achieves a slightly higher single-pixel SNR than `R_OPT_1` because larger object-space pixels collect more photons, yet it fails resolution, Nyquist sampling, and spectral purity. This illustrates why reporting each link separately prevents high raw pixel SNR from masking severe spatial aliasing and spectral crosstalk.

## Candidate dataset summary (`assignments/capstone-candidates.csv`)

| Candidate | $d_R$ (nm) | $p_{\mathrm{obj}}$ (nm) | $r_N$ | $S$ ($\text{e}^-$) | $f_{\mathrm{sat}}$ | SNR | $\beta$ | Screens failed |
|---|---|---|---|---|---|---|---|---|
| P_OPT_1 | 244.00 | 65.00 | 0.6500 | 1154.56 | 0.0397 | 33.4297 | 0.05 | none |
| P_OPT_2 | 288.36 | 108.33 | 0.9167 | 81.90 | 0.0086 | 5.6801 | 0.15 | snr, bleed-through |
| P_OPT_3 | 226.57 | 65.00 | 0.7000 | 40800.00 | 1.3767 | n/a (clipped) | 0.04 | clipped-saturation, snr |
| P_OPT_4 | 444.94 | 260.00 | 1.4258 | 1407.12 | 0.0486 | 36.8013 | 0.08 | resolution, nyquist |

## Sensitivity, identifiability, and boundary notes

Notice the boundary risk on `R_OPT_1`: its Nyquist ratio is $0.9231$, leaving only an $8.3\%$ margin before exceeding $1.00$, so a modest calibration error in magnification or effective NA could flip its sampling status. By contrast, `P_OPT_1` retains comfortable margin across all five links ($r_N = 0.6500$, $d_R = 244.00\text{ nm}$, $\mathrm{SNR} = 33.43$). Meanwhile `P_OPT_3` demonstrates the danger of blind formula evaluation: naively plugging $S = 40800\text{ e}^-$ into $S/\sqrt{S + B + \sigma_r^2}$ would print $\mathrm{SNR} \approx 200.7$, completely ignoring that the sensor saturates at $N_{\mathrm{FW}} = 30000\text{ e}^-$ and loses quantitative linearity.

Finally, a single detected pixel signal $S = \Phi_{\mathrm{pix}}\,T_{\mathrm{filt}}\,\eta_{\mathrm{QE}}$ depends only on the multiplicative product of illumination/emission flux, filter transmittance, and detector quantum efficiency. Separating those three factors requires orthogonal calibration probes (such as a photon-transfer variance-vs-mean sweep, an independent optical power check, and spectral filter transmittance scans). All numbers above are synthetic teaching models and convey no laser-operation authorization, clinical diagnostic validity, or traceable calibration approval.
