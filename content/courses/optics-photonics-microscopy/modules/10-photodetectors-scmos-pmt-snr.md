# Photodetectors (sCMOS, EMCCD, PMT): Shot Noise & Read-Noise SNR Budgets

## Learning aims

Even an optically perfect microscope cannot extract quantitative signal from a specimen if detector noise buries the photoelectrons or full-well saturation clips the bright peaks. Scientific imaging and spectroscopy rely primarily on scientific CMOS (sCMOS) cameras, electron-multiplying CCDs (EMCCDs), and photomultiplier tubes (PMTs). This lesson derives optical responsivity from quantum efficiency, constructs the complete photodetector signal-to-noise ratio (SNR) budget combining Poisson shot noise, background, dark current, excess noise factor, and readout noise, and identifies shot-noise-limited versus read-noise-limited regimes and dynamic-range constraints.

## Photon flux, quantum efficiency, and responsivity

Monochromatic light of optical power $P$ (W) at wavelength $\lambda$ carries a photon arrival rate

$$\Phi_{\mathrm{ph}} = \frac{P}{E_{\mathrm{ph}}} = \frac{P\lambda}{hc}.$$

A photodetector with **quantum efficiency** $\eta(\lambda) \in (0, 1]$ converts a fraction $\eta$ of incident photons into primary photoelectrons (or electron–hole pairs in silicon). The mean photoelectron rate is $R_e = \eta \Phi_{\mathrm{ph}}$, generating a primary photocurrent $I_{\mathrm{ph}} = q R_e = \eta q \lambda P / (hc)$ (where $q = 1.6022\times 10^{-19}\text{ C}$). The detector's **spectral responsivity** $R_\lambda$ (in $\text{A/W}$) is therefore

$$R_\lambda = \frac{I_{\mathrm{ph}}}{P} = \frac{\eta(\lambda)\,q\,\lambda}{hc} \approx \eta(\lambda)\,\frac{\lambda\ (\text{nm})}{1239.84}\ \text{A/W}.$$

At $\lambda = 620\text{ nm}$ with $\eta = 0.80$, $R_\lambda = 0.80 \times 620 / 1239.84 = 0.400\text{ A/W}$: even a $100\%$ quantum-efficient silicon photodiode cannot exceed $0.500\text{ A/W}$ at $620\text{ nm}$ without internal avalanche or dynode gain.

## Derivation: Complete photodetector SNR budget and noise regimes

Integrate light on a camera pixel (or PMT dwell bin) over exposure time $t$. Four independent physical noise sources perturb the measured photoelectron count:
1. **Signal photon shot noise:** Photon arrival follows a Poisson process, so a mean signal of $S = \eta \Phi_{\mathrm{sig}} t$ photoelectrons carries unavoidable quantum variance $\mathrm{Var}_{\mathrm{sig}} = S$.
2. **Background shot noise:** Out-of-focus fluorescence, autofluorescence, or stray light contributing mean $B$ photoelectrons adds independent Poisson variance $\mathrm{Var}_{\mathrm{bg}} = B$.
3. **Dark-current shot noise:** Thermally generated electrons at mean rate $D$ ($\text{e}^-/\text{s}$) over exposure $t$ contribute mean $D t$ and variance $\mathrm{Var}_{\mathrm{dark}} = D t$ (exponentially suppressed by cooling the sensor).
4. **Electronic readout noise:** Amplifier and ADC noise per frame adds Gaussian variance $\sigma_r^2$ ($\text{e}^-$ RMS squared), independent of exposure time.

In detectors with internal stochastic multiplication—such as an EMCCD electron-multiplying register or a PMT dynode chain—randomness in the gain stage amplifies all pre-gain Poisson variances by the **excess noise factor** $F_n^2 \ge 1$ ($F_n^2 = 1$ for sCMOS/CCD without avalanche gain; $F_n^2 \approx 2$ for high-gain EMCCDs; $F_n^2 \approx 1.15$–$1.4$ for multi-stage PMTs), while dividing effective readout noise by the internal gain $G$ ($\sigma_r / G$). Combining all independent variances in quadrature gives the universal **photodetector SNR equation**:

$$\mathrm{SNR} = \frac{S}{\sqrt{F_n^2\,(S + B + D t) + (\sigma_r / G)^2}}.$$

For a modern back-illuminated sCMOS camera ($F_n^2 = 1$, $G = 1$, low $\sigma_r \approx 1.0$–$2.5\text{ e}^-$), this simplifies to

$$\mathrm{SNR}_{\mathrm{sCMOS}} = \frac{S}{\sqrt{S + B + D t + \sigma_r^2}}.$$

Three distinct operating regimes emerge immediately:
- **Read-noise-limited regime ($\sigma_r^2 \gg S + B + D t$):** $\mathrm{SNR} \approx S / \sigma_r$, scaling linearly with $S$ (and exposure $t$). Here an EMCCD ($G \gg 1$, suppressing $\sigma_r/G \ll 1$) can beat a high-read-noise CCD, though modern sub-$1.5\text{ e}^-$ sCMOS cameras narrow this advantage except at ultra-low counts ($S \lesssim 10\text{ e}^-$).
- **Background-limited regime ($B \gg S, D t, \sigma_r^2$):** $\mathrm{SNR} \approx S / \sqrt{B}$. Improving detector read noise helps virtually nothing; you must cut background via better dichroic filters, Köhler field diaphragms, or optical sectioning (confocal/light-sheet/TIRF).
- **Signal shot-noise-limited (quantum-limited) regime ($S \gg B + D t + \sigma_r^2$):** $\mathrm{SNR} \approx \sqrt{S} / F_n$. Here sCMOS ($F_n = 1$) beats EMCCD ($F_n = \sqrt{2}$, effectively halving quantum efficiency!) by $41\%$ in SNR for identical photon flux.

### Dynamic range, digitization gain, and saturation clipping

Every pixel stores at most its **full-well capacity** $N_{\mathrm{FW}}$ ($\text{e}^-$) before charge overflows (blooming/clipping). The sensor's **intra-scene dynamic range** is

$$\mathrm{DR} = \frac{N_{\mathrm{FW}}}{\sigma_r}, \qquad \mathrm{DR}_{\mathrm{dB}} = 20\log_{10}\!\left(\frac{N_{\mathrm{FW}}}{\sigma_r}\right).$$

To avoid wasting dynamic range or adding quantization noise, the conversion gain $g$ ($\text{e}^-/\text{ADU}$) of a $b$-bit ADC ($2^b - 1$ levels) should satisfy $g \lesssim \sigma_r$ so quantization noise $g/\sqrt{12}$ remains negligible compared with $\sigma_r$, while $g(2^b - 1) \ge N_{\mathrm{FW}}$ prevents premature ADC saturation before full-well capacity is reached. Crucially, the linear relationship between photoelectron variance and mean signal in a uniform-illumination **photon transfer curve (PTC)**—$\sigma_{\mathrm{ADU}}^2 = (1/g)\,\mu_{\mathrm{ADU}} + \sigma_{r,\mathrm{ADU}}^2$—lets an experimentalist calibrate camera gain $g$ and read noise $\sigma_r$ directly from flat-field image pairs without a calibrated optical power meter!

## Fully worked example

Compare a synthetic sCMOS camera ($\eta = 0.85$, $F_n^2 = 1$, $G = 1$, $\sigma_r = 2.0\text{ e}^-$, $D = 0.5\text{ e}^-/\text{s}$, $N_{\mathrm{FW}} = 30000\text{ e}^-$) and a synthetic EMCCD ($\eta = 0.90$, $F_n^2 = 2.0$, $G = 100$, $\sigma_r = 40\text{ e}^-$, $D = 0.1\text{ e}^-/\text{s}$) viewing a $t = 0.100\text{ s}$ exposure with zero stray background ($B = 0$) at two incident signal photon levels:
1. **Ultra-dim level ($\Phi_{\mathrm{sig}} t = 5.0$ incident photons):**
   - sCMOS: $S = 0.85 \times 5.0 = 4.25\text{ e}^-$, $Dt = 0.05\text{ e}^-$,
     $$\mathrm{SNR}_{\mathrm{sCMOS}} = \frac{4.25}{\sqrt{4.25 + 0.05 + 4.00}} = \frac{4.25}{\sqrt{8.30}} = 1.475.$$
   - EMCCD: $S = 0.90 \times 5.0 = 4.50\text{ e}^-$, $Dt = 0.01\text{ e}^-$, effective read noise $\sigma_r/G = 0.40\text{ e}^-$ ($\sigma_{\mathrm{eff}}^2 = 0.16$),
     $$\mathrm{SNR}_{\mathrm{EMCCD}} = \frac{4.50}{\sqrt{2.0(4.50 + 0.01) + 0.16}} = \frac{4.50}{\sqrt{9.18}} = 1.485.$$
   Even at just 5 incident photons, the low-read-noise sCMOS essentially ties the EMCCD!
2. **Moderate fluorescence level ($\Phi_{\mathrm{sig}} t = 200$ incident photons):**
   - sCMOS: $S = 170.0\text{ e}^-$,
     $$\mathrm{SNR}_{\mathrm{sCMOS}} = \frac{170.0}{\sqrt{170.0 + 0.05 + 4.00}} = \frac{170.0}{13.193} = 12.89.$$
   - EMCCD: $S = 180.0\text{ e}^-$,
     $$\mathrm{SNR}_{\mathrm{EMCCD}} = \frac{180.0}{\sqrt{2.0(180.0 + 0.01) + 0.16}} = \frac{180.0}{18.978} = 9.485.$$
   Because the EMCCD's excess noise factor $F_n^2 = 2.0$ doubles shot-noise variance, the sCMOS outperforms the EMCCD by $36\%$ in SNR once $S \gg \sigma_r^2$.
3. **sCMOS dynamic range and responsivity at $\lambda = 520\text{ nm}$:**
   $$\mathrm{DR} = \frac{30000}{2.0} = 15000\ (83.52\text{ dB}), \qquad R_{520} = \frac{0.85 \times 520}{1239.84} = 0.3565\text{ A/W}.$$

## Regimes and model breakdown

The pixel SNR equation assumes spatially uniform pixel sensitivity, linear response up to $N_{\mathrm{FW}}$, and stationary noise. In real sCMOS arrays, **pixel-to-pixel read-noise heterogeneity** (a non-Gaussian tail of "hot/noisy" pixels), **photo-response non-uniformity (PRNU)** ($\sim 0.5$–$1\%$ multiplicative fixed-pattern noise that caps high-signal SNR at $1/\mathrm{PRNU} \approx 100$–$200$ unless flat-field corrected), and **dark-signal non-uniformity (DSNU)** invalidate uniform-pixel assumptions. In PMTs, high photon flux causes pulse pile-up and anode saturation nonlinearity. All camera parameters here are synthetic instructional specifications and do not constitute manufacturer calibration certificates or clinical imaging qualification.
