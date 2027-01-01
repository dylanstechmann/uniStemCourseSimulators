# Software and Firmware Assurance Evidence: Lifecycle-Evidence Mapping and Uncertainty

**Status:** Original, unreviewed formative instruction with synthetic examples. It is awareness only and makes no standards certification, compliance, tool-qualification or release claim.

Software and firmware can contribute to system failures through requirements errors, implementation defects, configuration mistakes and uncontrolled changes. Assurance evidence maps lifecycle stages to claims: requirements, design, implementation, verification, configuration and operational feedback. This lesson teaches evidence mapping and uncertainty, not certification.

## Learning objectives

By the end of this lesson you should be able to:

1. Describe software and firmware lifecycle-evidence mapping across requirements, design, verification and operation.
2. Assess synthetic lifecycle evidence completeness, traceability gaps and uncertainty without certification claims.
3. Explain why lifecycle evidence mapping is not standards certification, regulatory compliance or release authorization.

## Mapping evidence and uncertainty

Evidence completeness can be summarized as

$$
C_{\text{evidence}}=\frac{N_{\text{present}}}{N_{\text{required}}}\times 100\%.
$$

For independent relative uncertainty terms, a simple quadrature illustration is

$$
u_c=\sqrt{u_1^2+u_2^2}.
$$

A requirement without linked verification evidence is a traceability gap. An undated test report without a configuration identifier cannot reliably support a specific build. A firmware change without impact or regression assessment is uncontrolled. Independent verification supports a claim but does not by itself certify zero defects. Completeness percentages summarize mapping status; they do not certify the software, firmware or system.

## Lifecycle evidence review

A defensible synthetic review lists each claim and required evidence item, records whether evidence is present, partial or missing, and notes configuration and independence. Missing items remain gaps rather than being filled by assumption. Uncertainty comes from unvalidated tools, unclear requirements, test coverage limits, configuration ambiguity and operational feedback that is not yet available. The review should state explicitly that no standards certification, compliance finding or operational release is established.

## Fully worked example

A synthetic software evidence register has 20 requirements with 15 traced to verification evidence, giving $15/20\times 100\% = 75\%$. A firmware change log has 6 planned verification checks with 4 independently verified, giving $4/6\times 100\% \approx 66.67\%$. Another synthetic register with 18 present items out of 24 required has 75% completeness, and 14 present out of 20 leaves 6 missing items. These percentages summarize evidence mapping. They do not prove safe operation, certificate compliance or establish that firmware defects are absent.

## Common mistakes

- Treating a high trace percentage as certification or proof of safety.
- Accepting undated reports with no configuration identifier.
- Ignoring firmware changes that lack impact or regression assessment.
- Claiming independence from a document that merely says independent.
- Presenting lifecycle mapping as a standards compliance finding.

## Limits

All requirements, test records, configurations and percentages are synthetic. The lesson maps evidence and uncertainty at awareness level and does not establish standards certification, regulatory compliance, tool qualification or operational release. Real software assurance requires a defined standard, qualified review and configuration-controlled evidence. Lesson 13 builds assurance-case structure from these ideas.

## Sources

NIST/SEMATECH Engineering Statistics Handbook Process or Product Monitoring and Control chapter and basic reliability terms section, MIT OCW 16.842 syllabus and MIT OCW 18.05 probability page (link-only references and comparators). No source text, table, figure or dataset is reproduced.
