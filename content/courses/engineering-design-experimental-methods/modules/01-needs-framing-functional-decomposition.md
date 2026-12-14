# Engineering Needs Framing, Functional Decomposition, Axiomatic Independence, and QFD Weighting

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Translating Stakeholder Needs into Quantitative Engineering Requirements

Disciplined engineering design begins before selecting hardware by separating *needs* (what a system must accomplish in a bounded context) from *solutions* (specific physical embodiments). Functional decomposition partitions an overall system transformation into conserved flows of energy, material, and information/signal across black-box subfunctions. Each subfunction maps to measurable Functional Requirements ($FR_i$) bounded by explicit target tolerances rather than vague qualitative adjectives.

Two complementary quantitative tools structure this translation: Quality Function Deployment (QFD) House of Quality matrices and Suh's Axiomatic Design framework. In QFD, customer or stakeholder requirement weights $w_i > 0$ (commonly normalized so $\sum_i w_i = 1$ or expressed on a fixed point scale) link to Engineering Characteristics ($EC_j$) through a relationship strength matrix $R_{ij} \in \{0, 1, 3, 9\}$ representing absent, weak, moderate, or strong coupling. The absolute technical importance of characteristic $j$ is:

$$T_j = \sum_{i=1}^{m} w_i\,R_{ij}, \qquad \tilde{T}_j = \frac{T_j}{\sum_{k=1}^{n} T_k}.$$

Normalizing $T_j$ into $\tilde{T}_j$ prevents raw scale inflation from distorting allocation budgets when comparing subsystems. Simultaneously, the QFD roof correlation matrix records technical trade-offs (for example, increasing wall stiffness versus minimizing structural mass) so conflicting engineering specifications are surfaced early.

## 2. Axiomatic Design: Independence, Decoupling, and Information Content

In Nam Suh's Axiomatic Design formulation, a design maps $m$ Functional Requirements $\mathbf{FR}$ to $n$ Design Parameters $\mathbf{DP}$ via a local linear sensitivity matrix $[A]$:

$$\{\mathbf{FR}\} = [A]\{\mathbf{DP}\}, \qquad A_{ij} = \frac{\partial FR_i}{\partial DP_j}.$$

The **Independence Axiom** states that functional requirements should remain independent when design parameters are adjusted:
- **Uncoupled design ($[A]$ diagonal):** Each $FR_i$ depends solely on $DP_i$ ($A_{ij} = 0$ for $i \neq j$). Requirements can be tuned in any order without cross-talk.
- **Decoupled design ($[A]$ lower- or upper-triangular):** Each $FR_i$ can be satisfied sequentially without disturbing previously satisfied requirements, provided parameters are adjusted in the triangularization sequence (for lower-triangular $[A]$, tune $DP_1$ first, then $DP_2$, and so on).
- **Coupled design ($[A]$ full or non-triangularizable):** Every adjustment to one $DP_j$ perturbs multiple $FR_i$ simultaneously, often creating iterative rework or oscillatory tuning failure.

For square $2 \times 2$ matrices, **reangularity** $R$ and **semangularity** $S$ quantify coupling: for an orthogonal uncoupled matrix, $R = S = 1$; as off-diagonal terms dominate, $S \to 0$. Under the **Information Axiom**, among designs satisfying independence, the preferred design minimizes total information content $I = \sum_i \log_2(1/p_i)$ [bits], where $p_i$ is the probability that system capability falls inside the specified design range (uniform overlap ratio $\text{common range} / \text{system range}$).

## 3. Worked Example: Synthetic QFD Importance and Axiomatic Matrix Audit

Consider a fictional benchtop optical alignment fixture evaluated against three normalized stakeholder weights $w = (0.50, 0.30, 0.20)$ and two engineering characteristics ($EC_1$: kinematic stage stiffness, $EC_2$: thermal drift coefficient) with relationship columns $R_{\cdot 1} = (9, 3, 1)^T$ and $R_{\cdot 2} = (3, 9, 3)^T$:

1. **QFD Technical Importance:** $T_1 = 0.50(9) + 0.30(3) + 0.20(1) = 4.50 + 0.90 + 0.20 = 5.60$, and $T_2 = 0.50(3) + 0.30(9) + 0.20(3) = 1.50 + 2.70 + 0.60 = 4.80$. Total importance is $10.40$, yielding normalized share $\tilde{T}_1 = 5.60 / 10.40 = 0.5385$ ($53.85\%$).
2. **Axiomatic Information Content:** Suppose $FR_1$ has design range $[10.0, 12.0]\text{ N/mm}$ while a prototype has uniform capability over $[10.5, 13.5]\text{ N/mm}$ (width $3.0\text{ N/mm}$). The common overlap is $[10.5, 12.0]$ (width $1.5\text{ N/mm}$), so $p_1 = 1.5 / 3.0 = 0.50$ and $I_1 = \log_2(1/0.50) = 1.000\text{ bit}$.
3. **Matrix Classification:** A candidate with $A_{12} = 0$ and $A_{21} \neq 0$ is decoupled (triangular): adjusting $DP_1$ fixes $FR_1$ first, and adjusting $DP_2$ corrects $FR_2$ without disturbing $FR_1$.

## 4. Assumptions and Scope Boundaries

Linearized sensitivity $[A]$ applies only to small perturbations around an operating point; nonlinear saturation or backlash can re-couple nominally triangular designs. QFD weights reflect stakeholder prioritization conventions rather than physical laws. All examples here are synthetic mechanical/instrumentation framing exercises, excluding clinical device trials, regulatory clearance pathways, and commercial market forecasts.
