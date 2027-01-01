# Worked Example: Synthetic Molecular Workflow Audit

**Status:** Synthetic teaching arithmetic for the optional project. It is not a laboratory result, a validation record or a clinical report.

This file checks the project pipeline against the rehearsal and candidate tables. Reproduce each line independently before comparing. The acceptance windows are the teaching windows in the project guide, not universal criteria.

## Rehearsal R1

R1 has $A_{260}=0.25$ at a dilution factor of 20. The ultraviolet concentration is $0.25 \times 20 \times 50 = 250\ \text{ng}\ \mu\text{L}^{-1}$. With a 50 µL eluate the yield is $250 \times 50 = 12{,}500\ \text{ng}$, or **12.5 µg**. The ratios are $0.25/0.14 = 1.79$ and $0.25/0.12 = 2.08$. The fluorometric value of 245 ng/µL is 98% of the ultraviolet value. The qPCR efficiency is 96%, the no-template control has 0 copies, the library is 70 nM and the planned coverage is 1.2×. R1 passes every synthetic screen.

## Rehearsal R2

R2 has $A_{260}=0.18$ at a dilution factor of 20, so the concentration is $0.18 \times 20 \times 50 = 180\ \text{ng}\ \mu\text{L}^{-1}$ and the 50 µL yield is **9.0 µg**. The 260/280 ratio is $0.18/0.11 = 1.64$, below the 1.75 lower bound. The 260/230 ratio is $0.18/0.09 = 2.00$. The qPCR efficiency is 88%, the library is 18 nM and the coverage is 0.8×. R2 fails the purity, efficiency, library and coverage screens while the yield and control screens pass.

## Candidate P1

P1 has $A_{260}=0.30$ at a dilution factor of 10. The concentration is $0.30 \times 10 \times 50 = 150\ \text{ng}\ \mu\text{L}^{-1}$ and the yield is **7.5 µg**. The 260/280 ratio is $0.30/0.18 = 1.67$, below 1.75; the 260/230 ratio is $0.30/0.15 = 2.00$. Efficiency is 98%, the no-template control is 0 copies, the library is 60 nM and coverage is 1.5×. P1 is restricted by the protein-ratio screen; it is not a control failure.

## Candidate P2

P2 has $A_{260}=0.20$ at a dilution factor of 20. The concentration is $0.20 \times 20 \times 50 = 200\ \text{ng}\ \mu\text{L}^{-1}$ and the yield is **10.0 µg**. The 260/280 ratio is $0.20/0.11 = 1.82$ and the 260/230 ratio is $0.20/0.09 = 2.22$. Efficiency is 95%, the library is 55 nM and coverage is 1.1×. However, the no-template control contains **50 copies**, a critical control failure. P2 is rejected or held for investigation regardless of the other screens.

## Candidate P3

P3 has $A_{260}=0.12$ at a dilution factor of 10. The concentration is $0.12 \times 10 \times 50 = 60\ \text{ng}\ \mu\text{L}^{-1}$, and the 50 µL yield is $60 \times 50 = 3000\ \text{ng}$, or **3.0 µg**, below the 5 µg yield window. The 260/280 ratio is $0.12/0.07 = 1.71$, also below 1.75. The 260/230 ratio is $0.12/0.05 = 2.40$. Efficiency is 99%, the control is negative, the library is 45 nM and coverage is 1.0×. P3 fails the yield and purity screens and should be re-extracted or rejected.

## Candidate P4

P4 has $A_{260}=0.35$ at a dilution factor of 20. The concentration is $0.35 \times 20 \times 50 = 350\ \text{ng}\ \mu\text{L}^{-1}$ and the yield is **17.5 µg**. The 260/280 ratio is $0.35/0.19 = 1.84$ and the 260/230 ratio is $0.35/0.12 = 2.92$. Efficiency is 85%, below the 90% lower bound; the library is 12 nM, below 20 nM; coverage is 0.7×, below 1.0×. P4 fails the analytical screens and should be reworked before sequencing.

## What the audit does not establish

These calculations show internal consistency across four synthetic tables. They do not show that a physical extraction, amplification, library preparation or sequencing run occurred. They do not validate an instrument, a reagent lot, a primer pair or an acceptance criterion. They do not establish clinical validity, regulatory compliance, accreditation or laboratory competency.
