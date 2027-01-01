# Sequencing: Sanger Traces and Next-Generation Libraries

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish competency or authorize a clinical variant call. No physical wet-lab execution is claimed.

Sequencing converts a nucleic-acid sample into a sequence of bases plus a quality record. Sanger sequencing reads one amplicon at a time and remains useful for confirming a construct, a variant or a PCR product. Next-generation sequencing reads millions of fragments in parallel and depends on library preparation, indexing, cluster generation and base calling. Both methods produce evidence that must be interpreted with coverage, quality scores and controls.

## Learning objectives

By the end of this lesson you should be able to:

1. Describe the Sanger chain-termination principle and read a synthetic trace for a variant call.
2. Explain the main next-generation library steps: fragmentation, end repair, adapter ligation, size selection and amplification.
3. Calculate library molarity and sequencing coverage for a stated run.
4. Interpret quality scores, index assignments and coverage uniformity.
5. Decide whether a synthetic sequencing result supports a variant or a library-release decision.

## Sanger sequencing

Sanger sequencing uses a DNA polymerase, a primer, deoxynucleotides and a small proportion of chain-terminating dideoxynucleotides. Each terminated fragment ends at a known base, and the fragments are separated by size. The resulting electropherogram has four colour channels and a sequence of peaks. A clean trace has sharp, evenly spaced peaks; a mixed peak can indicate heterozygosity, a mixed template, a sequencing artefact or contamination.

A variant call requires more than a visual peak. Check the reference sequence, the direction of the read, the quality scores, the surrounding context and an orthogonal method when the result matters. A low peak in one direction can be noise; the same change in both directions with good quality is stronger evidence.

## Library preparation

A next-generation library is a collection of fragments flanked by adapters that allow attachment to a flow cell and, usually, a sample-specific index. A typical workflow fragments DNA, repairs ends, adds an A overhang, ligates adapters, selects a size range, amplifies if needed and quantifies the library. RNA workflows add reverse transcription and often a stranded-library step.

Each step leaves a signature. Incomplete end repair reduces adapter ligation; over-amplification increases duplicate reads and GC bias; poor size selection changes insert length and cluster density; index contamination produces reads assigned to the wrong sample. A library that looks clean on a gel can still fail sequencing because its molarity, fragment distribution or index quality is wrong.

## Molarity, coverage and quality

Library molarity is calculated from concentration and average fragment length:

$$
\text{molarity (nM)} = \frac{C\ (\text{ng}\ \mu\text{L}^{-1}) \times 10^{6}}{L\ (\text{bp}) \times 660}.
$$

Coverage is the total number of bases sequenced divided by the reference size:

$$
\text{coverage} = \frac{\text{reads} \times \text{read length}}{\text{reference size}}.
$$

These are planning estimates. Real coverage varies across the genome because of GC bias, repeats, capture efficiency and mapping quality. Quality scores (Q scores) express the probability that a base call is wrong; Q30 means a 1-in-1000 error probability under the instrument's model. A high Q30 fraction does not guarantee that the library represents the sample.

## Indexes and demultiplexing

Indexes let one run serve several samples. Index collisions, index hopping and cross-contamination can misassign reads. Choose indexes with sufficient pairwise distance, verify them in the library record and check the demultiplexing yield per sample. A sample with far fewer reads than its peers may have a molarity, quality or index problem; a sample with reads in the wrong index may indicate contamination.

## Fully worked example

A library is **15 ng/µL** with an average fragment length of **350 bp**. Its molarity is $15 \times 10^{6}/(350 \times 660) \approx 64.9$ nM. If **20 million** reads of **150 bp** are generated against a **3.0 billion bp** reference, the planned coverage is $20{,}000{,}000 \times 150 / 3{,}000{,}000{,}000 = 1.0\times$. If the run instead produces 35 million reads against a 3.2 billion bp reference, the planned coverage is about $1.64\times$. These values are arithmetic expectations, not a guarantee of usable coverage.

## Common mistakes

- Calling a variant from a single low-quality peak or one direction only.
- Ignoring a mixed trace that could indicate contamination.
- Calculating molarity without the average fragment length.
- Confusing read count with coverage.
- Treating Q30 as a measure of library representation.
- Reusing indexes without checking pairwise distance and demultiplexing yield.

## Limits

All traces, libraries, indexes, read counts and quality values are synthetic teaching data. This lesson does not validate a sequencer, a library kit, a variant caller or a clinical report. Real sequencing follows the platform's instructions, the laboratory's validation and the applicable quality system. Lesson 7 develops contamination control, and Lesson 12 develops automation and plate-based handling, both of which affect library integrity.

## Sources

MIT OpenCourseWare 7.002, Spring 2025 edition, is a link-only comparator for Sanger sequencing and construct confirmation. Illumina's NGS library-preparation overview and Thermo Fisher's DNA sequencing library-preparation page are link-only references for the general workflow. No source text, table, figure or protocol is reproduced.
