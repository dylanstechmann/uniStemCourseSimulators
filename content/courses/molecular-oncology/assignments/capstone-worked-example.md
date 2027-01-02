# Capstone Worked Example: Synthetic Molecular Oncology Case Audit

This memo records the expected arithmetic for the two rehearsal rows and the four candidate rows in the synthetic capstone. It is a check on implementation, not a clinical interpretation. Every input is a teaching value, and every output is a threshold label.

## Rehearsal row R_ONC_1

Inputs: doubling time 25.0 days, driver count 0.40, burden 12.0 mutations per megabase, 40 nanograms of cell-free DNA, 0.60 percent allele fraction, half-maximal concentration 80 nanomolar, peak 240 nanomolar, coefficient 2.0, starting resistant fraction 0.0005, and advantage 0.06 per day.

- Growth rate: ln(2)/25.0 = 0.02773 per day. This is below the 0.030 threshold, so no `fast-growth` flag.
- Driver probability: 1 - exp(-0.40) = 0.3297, or 32.97 percent. This is above 20 percent, so no `low-driver-probability` flag.
- Burden: 12.0 mutations per megabase. This is above 10, so no `low-tmb` flag.
- Mutant copies: (40/0.0033) * 0.006 = 72.73. This is above 20, so no `low-ctdna-sensitivity` flag.
- Inhibition: 240^2/(80^2 + 240^2) = 90.00 percent. This is above 60 percent, so no `insufficient-target-inhibition` flag.
- Outgrowth time: ln(0.10/0.0005)/0.06 = 88.31 days. This is below 120 days, so `early-resistance-risk` applies.

R_ONC_1 carries exactly one flag: `early-resistance-risk`.

## Rehearsal row R_ONC_2

Inputs: doubling time 18.0 days, driver count 0.10, burden 6.0, 15 nanograms at 0.20 percent, half-maximal concentration 200 nanomolar, peak 100 nanomolar, coefficient 2.0, starting resistant fraction 0.01, and advantage 0.04 per day.

- Growth rate: 0.03851 per day, above 0.030, so `fast-growth`.
- Driver probability: 9.52 percent, below 20 percent, so `low-driver-probability`.
- Burden: 6.0, below 10, so `low-tmb`.
- Mutant copies: 9.09, below 20, so `low-ctdna-sensitivity`.
- Inhibition: 20.00 percent, below 60 percent, so `insufficient-target-inhibition`.
- Outgrowth time: 57.56 days, below 120, so `early-resistance-risk`.

R_ONC_2 carries all six flags. It is a contrast case, not a candidate.

## Candidate rows

P_ONC_1 has a 40.0-day doubling time, driver count 0.50, burden 15.0, 60 nanograms at 0.80 percent, half-maximal concentration 50 nanomolar, peak 200 nanomolar, coefficient 2.0, starting resistant fraction 0.0002, and advantage 0.08 per day. Its growth rate is 0.01733, its driver probability is 39.35 percent, its burden is 15.0, its mutant copies are 145.45, its inhibition is 94.12 percent, and its outgrowth time is 77.68 days. The only flag is `early-resistance-risk`.

P_ONC_2 has a 28.0-day doubling time, driver count 0.30, burden 9.0, 25 nanograms at 0.30 percent, half-maximal concentration 120 nanomolar, peak 180 nanomolar, coefficient 2.0, starting resistant fraction 0.0001, and advantage 0.05 per day. Its growth rate is 0.02476, its driver probability is 25.92 percent, its mutant copies are 22.73, its inhibition is 69.23 percent, and its outgrowth time is 138.16 days. The only flag is `low-tmb`.

P_ONC_3 has a 22.0-day doubling time, driver count 0.25, burden 11.0, 20 nanograms at 0.10 percent, half-maximal concentration 300 nanomolar, peak 200 nanomolar, coefficient 2.0, starting resistant fraction 0.0004, and advantage 0.07 per day. Its growth rate is 0.03151, its driver probability is 22.12 percent, its mutant copies are 6.06, its inhibition is 30.77 percent, and its outgrowth time is 78.88 days. Its flags are `fast-growth`, `low-ctdna-sensitivity`, `insufficient-target-inhibition`, and `early-resistance-risk`.

P_ONC_4 has a 30.0-day doubling time, driver count 0.12, burden 18.0, 50 nanograms at 0.60 percent, half-maximal concentration 60 nanomolar, peak 240 nanomolar, coefficient 2.0, starting resistant fraction 0.02, and advantage 0.03 per day. Its growth rate is 0.02310, its driver probability is 11.31 percent, its mutant copies are 90.91, its inhibition is 94.12 percent, and its outgrowth time is 53.65 days. Its flags are `low-driver-probability` and `early-resistance-risk`.

## Reading the result

The candidate ranking is not a single number. P_ONC_4 has the most aggressive resistance profile and a low driver probability, which weakens the rationale for the targeted approach. P_ONC_3 fails on signal, exposure, and resistance simultaneously. P_ONC_1 has strong signal and inhibition but early resistance risk. P_ONC_2 has the weakest tumor burden and the slowest predicted outgrowth among the candidates. These are audit statements about synthetic inputs; they are not treatment recommendations.

All inputs are synthetic teaching values. This package is unreviewed, formative-only, and developed with substantial AI assistance. It provides no clinical, diagnostic, dosing, or treatment guidance, and the memo must not be used for patient care.
