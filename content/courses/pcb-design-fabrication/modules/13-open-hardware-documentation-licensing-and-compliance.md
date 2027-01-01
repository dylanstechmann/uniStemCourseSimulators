# Open-Hardware Documentation, Licensing and Compliance Awareness

**Course:** PCB Design, Fabrication and Hardware Bring-Up (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading. No legal advice and no regulatory certification is provided.

A hardware project that cannot be rebuilt from its published artifacts is not open hardware; it is a photograph of a board. Openness is a documentation property with measurable components, and licensing is the legal instrument that makes sharing possible without giving away the wrong rights. This module develops a documentation completeness metric, explains the main open-hardware licence families at the level a designer needs to choose one, and draws a firm boundary between awareness of compliance regimes and the qualified work of demonstrating compliance.

## What a reproducible release contains

A release that another person can rebuild needs the design sources, the manufacturing data, and the reasoning. Design sources means the schematic and layout source files in an editable format, with the component libraries they depend on. Manufacturing data means the fabrication outputs described in the release module, plus the assembly drawings and the BOM with manufacturer part numbers. Reasoning means the design notes: why a stackup was chosen, what the target impedances are, which nets are controlled, what the thermal assumptions were, and which tests were run.

A useful completeness metric is a fraction of required artifacts present:

$$C = \frac{n_{\text{present}}}{n_{\text{required}}}.$$

The metric is deliberately crude. It catches the common failure of a repository that contains only Gerbers, or only a PDF schematic, and it does not measure quality. A release with every artifact present but no test evidence is still incomplete in substance, and the metric should be accompanied by a written statement of what has been verified and what has not.

A second useful metric is provenance coverage: the fraction of BOM lines with a datasheet link and a named manufacturer. A BOM with 58 lines and 46 datasheet links has coverage 79.3%, which tells a reader that ten parts must be identified by other means. Coverage below about 90% usually means the design has private parts or informal sourcing, which is a real barrier to reproduction even when the licence is permissive.

## Licence families

Open-hardware licences differ mainly in what they require of derivative works. Permissive licences, such as the MIT or Apache licences applied to hardware documentation and the CERN Open Hardware Licence variant P, allow reuse with attribution and few other conditions, which maximises adoption and permits proprietary derivatives. Reciprocal licences, such as CERN-OHL-S (strongly reciprocal), require derivative hardware designs distributed publicly to be licensed under the same terms, which keeps improvements open at the cost of some commercial uptake. Weakly reciprocal variants sit between the two, applying reciprocity to modified files rather than to the whole design.

Choosing a licence is a decision about the project's goals, not a technical preference. A teaching project that wants maximum reuse may prefer a permissive licence; a project that wants to prevent a proprietary fork may prefer a reciprocal one. Mixing licences across schematic, layout, firmware, and documentation is allowed only when each part's obligations are compatible, and a licence file that names a version and a variant is far more useful than a paragraph of intent.

The Open Source Hardware Association's definition and certification mark provide a shared vocabulary for what "open" means, including the requirement that the preferred form for modification be available. Certification is a self-certification process with a public registry; it is not a safety or compliance certification.

## Compliance awareness versus compliance demonstration

Many regimes touch a hardware product. Electromagnetic compatibility rules govern emissions and immunity. Electrical safety rules govern insulation, creepage, and enclosure construction. Radio equipment rules govern intentional and unintentional radiators. Battery and waste rules govern chemistry, transport, and disposal. Medical, automotive, and aerospace regimes add qualification and traceability requirements that dwarf the design effort.

A designer should be able to name the regimes that plausibly apply, the tests they imply, and the evidence that would demonstrate conformity. A designer should not claim conformity without an accredited test report, a technical file, and a declaration issued by the responsible entity. The phrase "designed with EMC in mind" is honest; the phrase "EMC compliant" without a report is not.

## Derivation

The completeness fraction is a ratio of counts, and its only subtlety is the definition of the required set. Defining the required set from a published checklist, rather than from whatever happens to be in the repository, is what makes the metric meaningful; otherwise a project that publishes less also requires less and always scores well.

Provenance coverage is the same ratio restricted to BOM lines with a verifiable manufacturer part number and datasheet. It can be computed directly from the BOM and is a useful gate before a release: a coverage below the project's threshold blocks the release tag, which turns a documentation aspiration into a build rule.

Licence compatibility is a set-intersection argument. Each artifact carries obligations; a combined distribution must satisfy every obligation simultaneously. Where obligations conflict, the artifacts must be separated into distinct distributions with distinct terms, and the documentation must say which terms apply to which files.

## Fully worked example

A release checklist names twelve required artifacts: schematic source, layout source, library archive, Gerber package, drill file, stackup drawing, BOM, pick-and-place file, assembly drawing, test report, design-notes document, and licence file. The repository contains nine of them, so

$$C = \frac{9}{12} = 0.75,$$

and the release is blocked until the missing three are added. This is a more useful statement than "documentation needs work" because it names what is missing.

The BOM has 58 lines, of which 46 carry both a manufacturer part number and a datasheet link, giving provenance coverage of $46/58 = 79.3$%. Raising coverage above 90% requires identifying six more parts, which is a bounded task with a clear finish line.

A project combining a permissively licensed schematic, a reciprocally licensed layout, and proprietary firmware can still be distributed, but the layout's reciprocity must be stated on the layout files and the firmware must be distributed separately under its own terms. Publishing everything under one licence would misstate at least one artifact's terms, which is the most common licensing error in student projects.

## Honest public documentation

Open documentation should state what the project is, what it is not, and what has been tested. A short "Status and limits" section that says "prototype, bench-tested at room temperature, no EMC testing, no thermal chamber testing, no production qualification" prevents a reader from inferring more than the evidence supports. This is not modesty; it is the information a reuser needs to decide whether the design is appropriate for their application.

The same section should credit the tools, libraries, and references used, and distinguish work performed by the author from work generated with assistance. For an AI-assisted project, saying so plainly is both honest and useful, because a reader should know which parts have been reviewed by a human and which have not.

## Limits

This module provides awareness, not legal advice or compliance certification. Licence interpretation for a specific project requires a qualified professional. EMC, safety, radio, battery, and medical compliance require accredited testing and a responsible legal entity; none of that is performed or claimed here. Documentation metrics measure presence, not correctness, and a complete package can still contain a design error.

## References

Link-only references; no source prose, figures, problems or data are imported:

- `pcbdf-oshwa` — Open Source Hardware Association (definition and certification programme). https://www.oshwa.org/
- `pcbdf-cern-ohl` — CERN Open Hardware Licence (project site and licence texts). https://cern-ohl.web.cern.ch/
- `pcbdf-ecfr-fcc-part-15` — Code of Federal Regulations, Title 47 Part 15 (radio frequency devices). https://www.ecfr.gov/current/title-47/chapter-I/subchapter-A/part-15
- `pcbdf-kicad-docs` — KiCad EDA documentation (design source portability). https://docs.kicad.org/
