# Alpha/Beta Counting Windows, Liquid Scintillation & Quench Correction

## Alpha and beta counting

Alpha and beta measurements often share a detector but occupy different pulse-height ranges. Alpha particles are heavy and highly ionizing, producing large pulses; beta particles produce a broad distribution from low energy up to the endpoint, with a small high-energy tail. A typical gas-flow proportional counter uses two pulse-height windows: an alpha window at high pulse height and a beta window at lower pulse height, often with a guard detector above the sample to veto cosmic rays.

Windows are never perfectly separated. Alpha events can spill into the beta window because of incomplete charge collection or pulse-height defects; beta events can spill into the alpha window at high energy. If $C_\alpha$ and $C_\beta$ are the measured count rates in the two windows and $\epsilon_{\alpha\beta}$, $\epsilon_{\beta\alpha}$ are spillover fractions, the true rates $R_\alpha$ and $R_\beta$ satisfy

$$C_\alpha = R_\alpha(1-\epsilon_{\alpha\beta}) + \epsilon_{\beta\alpha} R_\beta, \qquad C_\beta = \epsilon_{\alpha\beta} R_\alpha + (1-\epsilon_{\beta\alpha}) R_\beta.$$

Solving this linear system corrects first-order spillover. The coefficients must be measured with pure alpha and pure beta standards; if the beta spectrum shape changes with quench or source thickness, the spillover coefficients change as well. High background or low count rates make the solution unstable, so an independent method is preferable when one component is very weak.

## Liquid scintillation counting

Liquid scintillation counting (LSC) mixes the radioactive sample with a scintillator cocktail, ensuring 4$\pi$ geometry and eliminating self-absorption for low-energy beta emitters such as $^3$H and $^{14}$C. The beta particle transfers energy to solvent molecules, which transfer it to fluor molecules that emit photons. The photons are detected by one or two PMTs in coincidence, which reduces dark noise.

The pulse-height spectrum depends on the beta energy distribution and on the light output. The counting efficiency is high for energetic beta emitters and lower for tritium (about 50–70% in typical cocktails, depending on quench and window). Because the sample itself is inside the detector, efficiency must be determined for each sample matrix, not just from a calibration source.

## Quench and quench correction

Quenching reduces light output and shifts the beta spectrum to lower pulse heights, reducing the fraction of counts above the discriminator threshold. Three mechanisms occur: chemical quench (impurities absorbing energy before it reaches the fluor), color quench (absorption of emitted light by colored sample components), and photon quench (turbidity or phase separation). The effect is monitored with a quench indicator, such as the position of the external standard pulse-height spectrum or a transformed spectral index.

A simple linear efficiency model is

$$\varepsilon(q) = \varepsilon_0 (1 - k q),$$

where $q$ is a quench index and $k$ is a slope determined with quenched standards. A more realistic calibration uses a quench curve fitted to several standards. The correction is applied per sample and must be accompanied by an uncertainty that includes the calibration curve, the quench-index measurement and the counting statistics. If the quench differs strongly from the standards, extrapolation is unreliable.

## Practical checks and limitations

A blank vial and a standard vial are counted with each batch. Chemiluminescence and static discharge can produce spurious counts shortly after sample preparation; delayed counting or dark adaptation reduces these effects. Dual-label counting requires two count windows and spillover correction analogous to the alpha/beta case. All values in this course are synthetic; real LSC requires validated methods, waste handling and radiation safety procedures outside the scope of this package.

## Derivation: two-window spillover solution

Write the measured window rates as a matrix equation:

$$\begin{pmatrix}C_\alpha\\C_\beta\end{pmatrix}=\begin{pmatrix}1-\epsilon_{\alpha\beta}&\epsilon_{\beta\alpha}\\\epsilon_{\alpha\beta}&1-\epsilon_{\beta\alpha}\end{pmatrix}\begin{pmatrix}R_\alpha\\R_\beta\end{pmatrix}.$$

The determinant is $(1-\epsilon_{\alpha\beta})(1-\epsilon_{\beta\alpha})-\epsilon_{\alpha\beta}\epsilon_{\beta\alpha}=1-\epsilon_{\alpha\beta}-\epsilon_{\beta\alpha}$. Inverting gives

$$R_\alpha=\frac{C_\alpha(1-\epsilon_{\beta\alpha})-\epsilon_{\beta\alpha}C_\beta}{1-\epsilon_{\alpha\beta}-\epsilon_{\beta\alpha}},$$

$$R_\beta=\frac{C_\beta(1-\epsilon_{\alpha\beta})-\epsilon_{\alpha\beta}C_\alpha}{1-\epsilon_{\alpha\beta}-\epsilon_{\beta\alpha}}.$$

The solution becomes unstable when the denominator is small—that is, when the spillover fractions sum close to one. In that case the two windows are nearly redundant and small counting errors produce large rate errors. A third window or an independent separation method is then preferable.

For liquid scintillation, the quench curve is a calibration relation between an efficiency and a quench index. A linear model $\varepsilon(q)=\varepsilon_0(1-kq)$ is a local approximation. The activity is $A=C/(\varepsilon(q)t)$ for a count rate $C$ in a defined window. Differentiating the correction shows that the relative activity uncertainty contains the quench-index uncertainty multiplied by $k/(1-kq)$; near the edge of the calibrated quench range, that sensitivity grows.

## Fully worked example

A synthetic two-window counter measures $C_\alpha=1050$ cpm and $C_\beta=620$ cpm, with spillover fractions $\epsilon_{\alpha\beta}=0.080$ (alpha into beta) and $\epsilon_{\beta\alpha}=0.015$ (beta into alpha). The denominator is $1-0.080-0.015=0.905$. Then

$$R_\alpha=\frac{1050(0.985)-0.015(620)}{0.905}=1132.5\ \mathrm{cpm},$$

$$R_\beta=\frac{620(0.920)-0.080(1050)}{0.905}=537.6\ \mathrm{cpm}.$$

Without spillover correction, the alpha window would be reported as 1050 cpm, about 7% low, and the beta window as 620 cpm, about 15% high. The correction changes both components and illustrates why window settings and pure standards are part of the measurement, not an afterthought.

For a quench example with $\varepsilon_0=0.55$, $k=0.012$ and $q=25.0$, the corrected efficiency is $0.55(1-0.30)=0.385$. A net count rate of 12.0 cps with $P_\gamma=0.85$ gives $A=12.0/(0.385\times0.85)=36.7$ Bq. If the quench index is uncertain by 1.0 unit, the efficiency uncertainty from the slope is $0.55(0.012)=0.0066$, or 1.7% relative at this quench; that term must be combined with counting and calibration uncertainties.

## Regimes and model breakdown

The spillover matrix is a first-order model. It assumes that the spillover fractions are constant across the sample spectrum and count rate. They change with quench, sample thickness, window settings and detector gain. The linear quench model fails outside the calibrated quench range and for samples with strong color quench or phase separation. Chemiluminescence and static can add counts that are not from the radionuclide. All examples here are synthetic; real alpha/beta and LSC work requires validated methods, certified standards, waste handling and radiation-safety oversight. The practice items `alpha-window-spillover-*`, `quench-linear-*` and `window-quench-trace` exercise the algebra.

A reporting check is to compare the corrected component rates with their propagated uncertainties. If a corrected rate is smaller than its uncertainty after spillover inversion, the component is not independently established by the two-window data, even if the raw window count is large.

That check prevents a precise-looking but unstable inversion from being mistaken for a quantitative result.
