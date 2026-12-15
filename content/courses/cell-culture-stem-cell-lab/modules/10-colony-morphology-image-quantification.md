# Quantitative Colony Morphology Metrics, Differentiated-Area Fractions, and Edge-to-Core Scaling

**Course:** Cell-Culture and Stem-Cell Laboratory Concepts (partial version 0.1.0; unreviewed and formative-only). **Status:** original quantitative instructional reading; provides no diagnostic image-classifier threshold or clinical release criterion.

## 1. Isoperimetric Circularity and Equivalent Colony Diameter

Undifferentiated feeder-free hPSC colonies typically maintain compact epithelial packing and smooth borders, whereas spontaneous differentiation introduces irregular protrusions, phase-dark multilayering, or spreading stromal-like outgrowths. Phase-contrast image segmentation converts visual morphology into reproducible geometric scalars from measured area $A$ and perimeter $P$:

$$C = \frac{4\pi A}{P^2}, \qquad d_{\text{eq}} = 2\sqrt{\frac{A}{\pi}}.$$

By the isoperimetric inequality, $C = 1.00$ characterizes a smooth ideal circle, whereas spiky or fragmented borders increase $P$ at fixed $A$ and depress $C$ sharply toward zero. Comparing $C$ across passages detects border roughening earlier than qualitative inspection alone.

## 2. Residual Differentiated Area and Edge-to-Core Annular Scaling

When an area $A_{\text{diff},0}$ on a total colony field $A_{\text{tot}}$ exhibits altered morphology and $A_{\text{rem}}$ is selectively removed, the remaining differentiated fraction is strictly

$$f_{\text{res}} = \frac{A_{\text{diff},0} - A_{\text{rem}}}{A_{\text{tot}}} \times 100\%.$$

Removing $80\%$ of an affected region does not reset residual differentiation to zero; tracking $f_{\text{res}}$ across days distinguishes isolated scraping residuals from progressive recurrence caused by matrix or medium degradation.

Furthermore, paracrine signaling and mechanical tension gradients often localize spontaneous differentiation to an outer rim of width $w$ around a circular colony of radius $R > w$. The annular rim area fraction is

$$f_{\text{rim}} = \frac{\pi R^2 - \pi(R - w)^2}{\pi R^2} = 1 - \left(1 - \frac{w}{R}\right)^2 = \frac{2w}{R} - \frac{w^2}{R^2}.$$

Small colonies therefore carry a disproportionately large perimeter-to-area fraction ($f_{\text{rim}} \approx 2w/R$), while oversized colonies hit central oxygen diffusion constraints instead.

## 3. Multi-Field Microscopy Sampling Error

Inspecting only a few random fields of view risks missing localized atypical regions. If a fraction $p_{\text{fov}}$ of independent non-overlapping fields across a dish contains an atypical cluster, sampling $m$ random fields without replacement from a large dish fails to detect any atypical field with probability

$$P_{\text{miss}} = (1 - p_{\text{fov}})^m.$$

Whole-well tiling removes sampling variance, whereas sparse manual spot-checks ($m = 3\text{–}5$) suffer high false-negative rates whenever $p_{\text{fov}} < 0.25$.

## 4. Worked Example: Colony Geometry and Rim Fraction

1. **Circularity and diameter:** A colony with $A = 1.25\text{ mm}^2$ and $P = 4.50\text{ mm}$ yields $C = \frac{4\pi(1.25)}{4.50^2} = 0.7757$ and $d_{\text{eq}} = 2\sqrt{1.25/\pi} = 1.262\text{ mm}$.
2. **Residual differentiation:** Across $A_{\text{tot}} = 320\text{ mm}^2$, $A_{\text{diff},0} = 28.0\text{ mm}^2$ minus $A_{\text{rem}} = 22.0\text{ mm}^2$ leaves $6.0\text{ mm}^2$, or $f_{\text{res}} = 1.875\%$.
3. **Annular rim:** A $90\text{ }\mu\text{m}$ rim on a $R = 600\text{ }\mu\text{m}$ colony occupies $1 - (1 - 0.15)^2 = 27.75\%$ of total colony area.

## 5. Model Assumptions and Scope Boundaries

Pixel-discretization noise inflates measured perimeter $P$ on jagged digital masks unless boundary smoothing is standardized. Morphology metrics correlate with cell state but never substitute for molecular marker and functional assays.
