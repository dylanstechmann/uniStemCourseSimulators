# Reliability Block Diagrams: Series, Parallel, k-of-n, and Standby Redundancy

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any standard and does not validate a real system or authorize design release.

A reliability block diagram represents success paths for a synthetic system. Blocks may be placed in series, meaning all must function, or in parallel, meaning at least one must function. Independence assumptions let simple arithmetic replace joint-distribution modeling.

## Learning objectives

By the end of this lesson you should be able to:

1. Compute series and parallel subsystem reliability from independent block reliabilities.
2. Compute k-of-n and standby redundancy reliability and state their structural assumptions.
3. Evaluate when active versus standby redundancy and switchover assumptions are defensible.

## Series, parallel and k-of-n structure

For independent components, series and parallel reliability are

$$
R_{\text{series}}=\prod_i R_i,\qquad R_{\text{parallel}}=1-\prod_i(1-R_i).
$$

A series system fails when any component fails; a parallel system fails only when all paths fail. A k-of-n system functions when at least $k$ of $n$ units function:

$$
R_{k/n}=\sum_{i=k}^{n}\binom{n}{i}R^i(1-R)^{n-i}.
$$

These formulas assume independent, identical or explicitly stated component reliabilities over a common mission. They do not describe common-cause failures or load sharing automatically.

## Active versus standby redundancy

Active redundancy keeps redundant units operating, often sharing load. Standby redundancy keeps a unit inactive until switchover. A perfect-standby model assumes the standby unit and switchover mechanism have negligible failure probability and are tested. If switchover can fail, or if units share sensors, power supplies or maintenance, the block diagram overstates reliability. A standby expression with constant rate and one spare is sometimes illustrated as $R(t)=e^{-\lambda t}(1+\lambda t)$ under idealized assumptions, but the assumptions matter more than the formula.

## Fully worked example

A synthetic series subsystem has independent component reliabilities 0.98, 0.95 and 0.99. Its reliability is $0.98\times 0.95\times 0.99=0.92169$. A parallel pair with reliabilities 0.80 each has reliability $1-(0.2)^2=0.96$. Combining that pair in series with a 0.95 element gives $0.95\times 0.96=0.912$. A synthetic 2-of-3 voting subsystem with unit reliability 0.90 has probability $3\times 0.9^2\times 0.1+0.9^3=0.972$. Each number is exact under the stated independence and constant-reliability assumptions. If the two parallel units share a single power supply, the 0.96 value no longer follows from independent multiplication, because a common-cause event can disable both.

## Common mistakes

- Adding series reliabilities instead of multiplying them.
- Using parallel redundancy to hide a shared supply, sensor or maintenance cause.
- Treating a k-of-n system as if exactly k units must work rather than at least k.
- Assuming perfect switchover for standby units without testing or evidence.
- Mixing mission times or operating stresses across blocks in one product.

## Limits

All reliabilities, configurations and voting systems are synthetic. Block diagrams are modeling abstractions; they do not establish real system reliability, design approval, certification or safe operation. Real analyses require validated component data, dependence assessment and configuration control. Lessons 4 and 5 examine fault trees and common-cause dependence that simple block diagrams may miss.

## Sources

NIST/SEMATECH Engineering Statistics Handbook basic reliability terms section and MIT OCW 16.842 systems engineering syllabus and MIT OCW 18.05 probability page (link-only references and comparators). No source text, table, figure or dataset is reproduced.
