# Quantity and Quality of Nucleic Acid

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish competency, validate an instrument or authorize a release decision. No physical wet-lab execution is claimed.

A concentration is not a quality verdict. Ultraviolet absorbance estimates how much nucleic acid is present, but it also responds to proteins, phenol, guanidine, beads and other contaminants. Fluorometry measures a dye signal that is more specific to the target, but it can miss fragments or report only the dye-accessible fraction. Integrity methods describe size distribution rather than mass. A defensible quality-control decision therefore combines several orthogonal observations and records the method behind each number.

## Learning objectives

By the end of this lesson you should be able to:

1. Convert absorbance and dilution into concentration and total yield for DNA, RNA and single-stranded DNA.
2. Interpret $A_{260}/A_{280}$ and $A_{260}/A_{230}$ ratios, including their pH, ionic-strength and low-concentration limitations.
3. Compare ultraviolet absorbance with fluorometric quantitation and explain when they disagree.
4. Interpret an integrity number or size distribution alongside concentration and purity.
5. Decide whether a synthetic sample should proceed, be re-purified, be re-quantified or be rejected.

## Absorbance and its assumptions

The $A_{260}$ conversion assumes a pure nucleic acid in a known buffer and a path length normalised to 10 mm. Microvolume instruments often use a short path and report a normalised absorbance; the blank must match the sample buffer. A blank made in water while the sample is in a high-salt buffer can distort the spectrum and the ratios.

The $A_{260}/A_{280}$ ratio is commonly about 1.8 for DNA and about 2.0 for RNA, but these are rules of thumb. Proteins absorb near 280 nm, so a low ratio can indicate protein carry-over. Phenol and guanidine can also depress the ratio, and an acidic buffer can under-report it by 0.2–0.3. The $A_{260}/A_{230}$ ratio is sensitive to guanidine, phenol, carbohydrates and bead carry-over; values commonly near 2.0–2.2 are often described as clean, but the number is not a certificate.

A ratio can look acceptable while the spectrum is still abnormal. A shifted peak or trough, scatter from beads, or a concentration near the instrument's lower limit can make both ratios unreliable. Inspect the spectrum and the blank, not only the two ratios.

## Fluorometry and integrity

Fluorometric assays use a dye that becomes fluorescent when bound to DNA or RNA. Because unbound dye contributes little signal, fluorometry is often more specific than absorbance and can measure low concentrations. The trade-off is that the result depends on dye accessibility, fragment size and assay calibration; a fluorometric value lower than the absorbance value can mean that the absorbance is inflated by contaminants or that the dye does not access all fragments.

Integrity methods describe whether the nucleic acid is intact. An RNA integrity number (RIN) or DNA integrity number (DIN) summarises a size profile on a scale defined by the assay; it is not a concentration and it is not comparable across all platforms without care. A high integrity number does not prove the absence of inhibitors, and a low one does not by itself identify the cause of degradation.

## Combining the evidence

A practical audit asks four separate questions: Is there enough mass? Is the sample free of interfering chemistry? Is the size distribution suitable for the intended method? Does an orthogonal method agree? The answers can conflict. A sample with 120 ng/µL by absorbance, 95 ng/µL by fluorometry, a 1.60 ratio at 260/280 and a DIN of 7.2 has enough mass for many assays but carries a purity and quantitation warning. The correct response is to investigate and possibly re-purify, not to average the two concentrations.

For a measured absorbance $A_{260}$, dilution factor $D$, conversion factor $k$ and elution volume $V$,

$$
C = A_{260} D k, \qquad m = C V, \qquad R_{280} = \frac{A_{260}}{A_{280}}, \qquad R_{230} = \frac{A_{260}}{A_{230}}.
$$

The ratios are unitless. The concentration and mass require consistent units, and the ratios require that both absorbances were measured on the same diluted sample with the same blank.

## Fully worked example

A synthetic DNA eluate is diluted **1:20** and gives $A_{260}=0.35$, $A_{280}=0.19$ and $A_{230}=0.16$. With $k=50$,

$$
C = 0.35 \times 20 \times 50 = 350\ \text{ng}\ \mu\text{L}^{-1}.
$$

For a **60 µL** eluate, the total yield is $350 \times 60 = 21{,}000\ \text{ng}$, or **21 µg**. The ratios are $0.35/0.19 = 1.84$ and $0.35/0.16 = 2.19$. The 260/280 ratio is acceptable for DNA and the 260/230 ratio is in the commonly described clean range, so the synthetic sample would proceed to the next step only if the intended assay also accepts its integrity and inhibitor profile. The ratios alone do not establish that.

## Common mistakes

- Reporting a ratio calculated from two different dilutions or two different blanks.
- Treating 1.8 and 2.0 as pass/fail limits for every organism, buffer and instrument.
- Ignoring a low concentration that makes both ratios noisy.
- Assuming fluorometry and absorbance must agree; a disagreement is diagnostic information.
- Using an integrity number as a concentration or as proof of inhibitor removal.
- Releasing a sample because one metric passed while another failed.

## Limits

The numerical windows and sample values are synthetic teaching choices. This lesson does not validate a spectrophotometer, fluorometer or integrity platform, and it does not establish acceptance criteria for a regulated method. Real acceptance limits must be set for the sample type, extraction method, downstream assay and laboratory quality system. Lesson 8 develops validation concepts, and Lesson 10 develops the record that should preserve the raw spectra and method metadata.

## Sources

Thermo Scientific's technical note on nucleic-acid purity is a link-only reference for the absorbance ratios and their caveats. MIT OpenCourseWare 7.002, Spring 2025 edition, is a link-only comparator for laboratory quality-control practice. NIST Technical Note 1297 is a link-only reference for the uncertainty language used when a measurement is reported. No source text, table or figure is reproduced.
