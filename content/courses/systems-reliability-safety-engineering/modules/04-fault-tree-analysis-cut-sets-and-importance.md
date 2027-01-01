# Fault-Tree Analysis: Minimal Cut Sets, Structural and Birnbaum Importance, and Single-Point Failures

**Status:** Original, unreviewed formative instruction with synthetic examples. It does not establish compliance with any standard, does not validate a real system and does not authorize design or operational decisions.

Fault trees work backward from an undesired top event through gates to basic events. An AND gate requires all inputs; an OR gate requires at least one input. The tree structure can be analyzed to find minimal cut sets, single-point failure paths and importance rankings, but it remains a model built from assumptions.

## Learning objectives

By the end of this lesson you should be able to:

1. Explain fault-tree gates, minimal cut sets and single-point failure paths.
2. Compute simple fault-tree gate probabilities and structural or Birnbaum importance values.
3. Audit a synthetic fault-tree evidence record for omitted cut sets and unsupported claims.

## Gates, cut sets and importance

For independent basic events, simple gate probabilities are

$$
Q_{\text{AND}}=\prod_i q_i,\qquad Q_{\text{OR}}=1-\prod_i(1-q_i).
$$

A minimal cut set is a smallest set of basic events whose joint occurrence causes the top event. Removing any event destroys the cut-set property. A one-event minimal cut set is a single-point failure path. Birnbaum importance compares the top-event probability when a component is fixed working versus fixed failed:

$$
I_B(i)=Q(1_i=1)-Q(1_i=0).
$$

Structural importance uses the event's position in the tree without numerical probabilities. Both are ranking aids. Neither proves real-world reliability, and omitted basic events or common causes can make a tree look safer than its evidence supports.

## Fault-tree evidence audit

A synthetic fault-tree review should check gate logic, completeness of basic events, shared support systems, single-event branches, repeated events and whether importance ranking depends on assumed probabilities. A tree with a clean diagram but missing an external support failure can hide a cut set. A single-event branch deserves attention even if its numerical probability is small, because its occurrence alone triggers the top event.

## Fully worked example

A synthetic AND gate over independent basic events with probabilities 0.1, 0.2 and 0.4 has top-event probability $0.1\times 0.2\times 0.4=0.008$. A separate OR gate over two independent events with probabilities 0.05 and 0.08 has probability $1-0.95\times 0.92=0.126$. In a synthetic tree with an AND gate over 0.02 and 0.05, the probability is $0.02\times 0.05=0.001$. An OR gate over three independent events with probability 0.01 each gives $1-0.99^3=0.029701$. If the OR events share a common cause, the true top-event probability can exceed that independent value. A branch containing one basic event is already a minimal cut set and a single-point failure path; adding other events cannot make that cut set minimal.

## Common mistakes

- Treating a single-event branch as harmless because the diagram is synthetic.
- Forgetting shared support systems, maintenance or environmental causes.
- Reporting importance rankings as proof of physical safety.
- Assuming OR-gate independence when events share a common cause.
- Listing non-minimal event combinations as minimal cut sets.

## Limits

All probabilities, trees and events are synthetic. Fault-tree arithmetic and importance measures are bounded analytical aids, not certification, compliance or operational safety findings. Real fault trees require qualified facilitation, component data, common-cause assessment and review. Lessons 5 and 13 connect dependence and assurance-case evidence.

## Sources

NIST/SEMATECH Engineering Statistics Handbook basic reliability terms section and MIT OCW 16.842 systems engineering syllabus (link-only references and comparators). No source text, table, figure or dataset is reproduced.
