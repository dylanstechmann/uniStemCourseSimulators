# Gel and Capillary Electrophoresis

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish competency or authorize a diagnostic interpretation. No physical wet-lab execution is claimed.

Electrophoresis separates nucleic acids by size, conformation and charge in a sieving medium. Agarose slab gels are inexpensive and informative for restriction digests, PCR products and integrity checks. Capillary electrophoresis gives higher resolution, quantitative sizing and automated calling, but it depends on the same principles: a sieving matrix, a voltage gradient, a tracking dye, a size standard and a detection method. A band or peak is evidence, not proof; the interpretation depends on the ladder, the loading mass, the stain, the matrix and the sample's history.

## Learning objectives

By the end of this lesson you should be able to:

1. Choose an agarose percentage and running condition for a stated size range.
2. Convert a migration distance into an approximate fragment size using a log-linear ladder calibration.
3. Calculate the mass of nucleic acid loaded into a lane.
4. Recognise overloading, degradation, smiling, salt effects, dye artefacts and ladder mismatch.
5. Interpret a synthetic gel or electropherogram and decide whether the result supports the intended claim.

## Agarose percentage and resolution

Agarose concentration sets the pore size. A low percentage resolves large fragments and can be fragile; a high percentage resolves small fragments but runs slowly and can retard large ones. A typical teaching range is 0.7–1.0% for fragments of roughly 0.5–10 kb and 1.5–2.0% for fragments below about 500 bp. These are starting points, not universal rules: the actual resolution depends on the agarose type, buffer, voltage, temperature and run time.

DNA migrates toward the anode because its phosphate backbone is negatively charged. In a given gel and buffer, smaller fragments move farther through the sieving matrix. Over a limited size range, migration distance $d$ is approximately linear in $\log_{10}(\text{size})$:

$$
d = a - b \log_{10}(\text{bp}),
$$

where $a$ and $b$ are calibration constants obtained from a ladder run on the same gel. The relation fails outside the calibrated range and in unusual conformations, so always bracket the unknown with ladder bands.

## Loading mass and detection

The mass loaded into a lane is the sample concentration times the loaded volume. If a sample is $80\ \text{ng}\ \mu\text{L}^{-1}$ and $5\ \mu\text{L}$ is loaded, the lane contains $80 \times 5 = 400\ \text{ng}$. Overloading broadens bands, saturates the stain and can distort migration; underloading makes a real band invisible. The detection limit depends on the stain and imaging system, not only on the mass.

Ethidium bromide, SYBR dyes and other stains have different sensitivities and safety profiles. A stain that is not mixed uniformly, a gel that is destained unevenly, or an exposure that saturates the camera can all change the apparent result. A lane-to-lane comparison is only fair when loading, staining and imaging are comparable.

## Interpreting a synthetic gel

A ladder lane defines the size calibration. Sample lanes are read against it, not against a remembered picture. A band at the expected size supports the presence of a product of that size; it does not prove identity, purity or sequence. A smear can indicate degradation, a low-stringency amplification or overloading. A band in the no-template control is contamination evidence, not a sample result. A missing band can mean failed amplification, a loading error, a detection failure or a truly absent product.

Capillary electrophoresis reports a size and a fluorescence signal for each peak. The instrument's size calling depends on the internal standard and the polymer; a peak that falls outside the calibration range is reported as an approximate size. Peak height and area are not directly interchangeable with mass without a calibration.

## Fully worked example

A 1.0% agarose gel is calibrated with a ladder whose 100 bp band runs **40 mm** and whose 1000 bp band runs **10 mm**. Using the two-point form,

$$
\log_{10}(\text{bp}) = 2 - \frac{d-40}{30}.
$$

A sample band at **25 mm** gives $\log_{10}(\text{bp}) = 2 - (25-40)/30 = 2.5$, so the estimated size is $10^{2.5} \approx 316$ bp. A band at **38 mm** gives $\log_{10}(\text{bp}) = 2 - (38-40)/30 = 2.067$, or about **117 bp**. The estimate is only as good as the ladder calibration and the gel's linear range; report it as an approximate size and confirm with a second method when identity matters.

## Common mistakes

- Reading a band size against a ladder from a different gel or a different run.
- Using a percentage outside the intended size range and calling the result definitive.
- Loading more mass than the lane can resolve, then interpreting the smear as degradation.
- Ignoring a band in the negative control.
- Treating a single band as proof of sequence identity.
- Comparing peak heights across capillaries without a calibration.

## Limits

The agarose percentages, migration distances, loading masses and calibration constants are synthetic teaching values. This lesson does not specify a real gel recipe, buffer, voltage, staining protocol, imaging system or capillary polymer, and it does not validate a size call or a diagnostic result. Real work follows the laboratory's validated procedure and the instrument's instructions. The next lesson turns to PCR design, where the same gel or capillary readout is used to judge amplification.

## Sources

MIT OpenCourseWare 7.002, Spring 2025 edition, is a link-only comparator for gel electrophoresis and PCR-product analysis. OpenStax Biology 2e is a link-only reference for nucleic-acid structure and charge. No source text, table, figure or protocol is reproduced.
