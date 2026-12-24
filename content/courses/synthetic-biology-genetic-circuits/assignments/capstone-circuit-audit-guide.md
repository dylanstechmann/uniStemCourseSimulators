# Capstone Project Guide: Multi-Layer Synthetic Reporter Circuit, Burden & Containment Audit

## Project purpose

This optional, ungraded self-assessment capstone asks learners to integrate five core quantitative pillars of synthetic biology—promoter dynamic range and leakiness, cooperative toggle-switch bistability margins, host ribosomal-burden growth retention, evolutionary circuit stability half-lives, and layered biocontainment escape-rate probability auditing—into one reproducible engineering audit memo. Every candidate record represents a strictly benign, abstract synthetic fluorescent reporter circuit evaluated purely against authored pedagogical inequalities. No living organism, wet-lab DNA construct, clinical intervention, or GMP biomanufacturing strain is designed, authorized, or certified.

## Data provenance and file layout

Two `synthetic-original` CSV tables in `assignments/` support this capstone, paired with a separate worked verification memo:
1. `assignments/capstone-rehearsal.csv` contains two rehearsal designs (`R_SYN_1` and `R_SYN_2`) whose complete intermediate arithmetic is verified independently in `assignments/capstone-worked-example.md`, enabling learners to validate their audit script before evaluating the candidate set.
2. `assignments/capstone-candidates.csv` contains four evaluation designs (`P_SYN_1`, `P_SYN_2`, `P_SYN_3`, and `P_SYN_4`) engineered to test distinct multi-layer failure modes: robust all-pass performance, monostable toggle collapse paired with high plasmid-segregation evolutionary decay, leaky dynamic range paired with common-mode containment failure, and host viability collapse paired with a missing second-layer containment assay.

Both CSV files share identical columns: `candidate_id`, `data_status`, `y_max_rpu`, `y_min_rpu`, `toggle_alpha`, `toggle_u_star`, `g0_1_h`, `burden_coeff_b`, `burden_index_c`, `f0_mutant`, `decades_1`, `decades_2`, `common_mode_decades`, `independence_status`, and `notes`. Every row carries `data_status = synthetic-original`.

## Derivation: The five coupled synthetic circuit audit links

For each candidate row, evaluate all five mathematical links independently using the exact governing equations from Modules 2, 4, 7, 8, and 12, and report per-link pass/fail status without collapsing heterogeneous engineering failure modes into a single arbitrary composite score:

### Link 1 — Transcriptional dynamic range and basal leakiness (Module 2)

From maximal unrepressed output $y_{\max}$ and basal repressed leakage $y_{\min} > 0$ (both in $\mathrm{RPU}$):

$$\begin{aligned}
\mathrm{DR} &= \frac{y_{\max}}{y_{\min}}, \qquad L_{\mathrm{rel}} = \frac{y_{\min}}{y_{\max}} = \frac{1}{\mathrm{DR}}.
\end{aligned}$$

*Synthetic teaching screen:* non-missing $y_{\max}, y_{\min} > 0$ AND $\mathrm{DR} \ge 25.0$ (equivalently $L_{\mathrm{rel}} \le 4.0\%$). Designs below $25.0$-fold fail `dynamic-range` because excessive basal leakiness degrades downstream logic impedance matching.

### Link 2 — Mutual-repression toggle-switch bistability margin (Module 4)

For the symmetric dimeric ($n = 2$) toggle switch with dimensionless promoter strength $\alpha$, first verify that the reported symmetric fixed point $u^* > 0$ satisfies the exact cubic fixed-point relation, then compute the antisymmetric Jacobian saddle eigenvalue $\lambda_1$:

$$\begin{aligned}
u^*\big(1 + (u^*)^2\big) &= \alpha, \\
s &= \frac{2 (u^*)^2}{1 + (u^*)^2}, \qquad \lambda_1 = -1 + s = \frac{(u^*)^2 - 1}{(u^*)^2 + 1}.
\end{aligned}$$

Recall that bistability requires $\lambda_1 > 0 \iff u^* > 1 \iff \alpha > 2.0$. To provide a deterministic guard band against stochastic flipping and promoter asymmetry:

*Synthetic teaching screen:* $\lambda_1 \ge 0.25$ (corresponding to $u^* \ge \sqrt{5/3} = 1.291$ and $\alpha \ge 3.443$). Designs with $\lambda_1 < 0.25$ (including strictly monostable designs with $\lambda_1 \le 0$) fail `bistability`.

### Link 3 — Host ribosomal burden and viability retention (Module 7)

Using the Scott-Hwa linear proteome-partitioning growth-rate feedback model with unburdened host growth rate $g_0$ ($\mathrm{h}^{-1}$), burden sensitivity $b$, and heterologous demand index $c$:

$$\begin{aligned}
g(c) &= \frac{g_0}{1 + b c}, \qquad \frac{g(c)}{g_0} = \frac{1}{1 + b c}, \\
s(c) &= 1 - \frac{g(c)}{g_0} = \frac{b c}{1 + b c}.
\end{aligned}$$

*Synthetic teaching screen:* first check the host viability floor $g(c) \ge 0.25\ \mathrm{h}^{-1}$ (whenever $g(c) < 0.25\ \mathrm{h}^{-1}$, flag `burden-collapsed` explicitly!); second check relative growth retention $g(c) / g_0 \ge 0.70$ (at most $30\%$ growth slowdown, i.e., $b c \le 3/7 \approx 0.4286$; otherwise flag `burden`).

### Link 4 — Evolutionary circuit stability half-life (Module 8)

Feed the burden-derived selective fitness cost $s(c) > 0$ from Link 3 and the candidate's initial escaper/plasmid-free seeding fraction $f_0 \in (0, 1)$ into the deterministic logistic takeover equation to compute the evolutionary half-life $T_{50}$ (generations until broken/plasmid-free cells reach $50\%$ of the population):

$$T_{50} = \frac{1}{s(c)}\ln\!\left(\frac{1 - f_0}{f_0}\right).$$

*Synthetic teaching screen:* $T_{50} \ge 25.0$ host generations. Notice how Link 3 and Link 4 are coupled yet non-redundant: a design can pass Link 3's $70\%$ growth retention threshold yet still fail Link 4 if poor plasmid partitioning or repeated-part recombination inflates $f_0$ (for example, $f_0 = 0.010$ instead of $0.001$)!

### Link 5 — Layered biocontainment escape-rate audit (Module 12)

From two containment layer decades $d_1, d_2$ and optional common-mode coupling decade $d_{\mathrm{cm}}$:

$$\begin{aligned}
p_{\mathrm{ind}} &= 10^{-(d_1 + d_2)}, \\
p_{\mathrm{eff}} &= \begin{cases} p_{\mathrm{ind}} & \text{if } \text{independence\_status} = \text{independent}, \\ 1 - \big(1 - 10^{-d_{\mathrm{cm}}}\big)\big(1 - p_{\mathrm{ind}}\big) & \text{if } \text{independence\_status} = \text{common-mode-coupled}, \end{cases} \\
D_{\mathrm{eff}} &= -\log_{10}(p_{\mathrm{eff}}).
\end{aligned}$$

*Synthetic teaching screen:* BOTH `decades_1` and `decades_2` must be non-missing (if either is blank, flag `missing-containment` without imputing!), AND `independence_status == "independent"` AND $D_{\mathrm{eff}} \ge 8.0$ decades ($p_{\mathrm{eff}} \le 10^{-8}$). Any common-mode-coupled design whose effective containment drops below $8.0$ decades fails `containment-coupled`—even if the naive sum $d_1 + d_2$ exceeds $10.0$ decades!

## Fully worked example summary and milestones (M1–M5)

As verified line by line in `assignments/capstone-worked-example.md`:
- Rehearsal design **`R_SYN_1`** delivers $\mathrm{DR} = 50.00$, toggle $\lambda_1 = +0.6000$ ($u^* = 2.0$), host growth $g = 0.9600\ \mathrm{h}^{-1}$ ($80.0\%$ retention, $s = 0.2000$), evolutionary half-life $T_{50} = 34.534$ generations, and independent containment $D_{\mathrm{eff}} = 9.000$ decades—passing all five synthetic screens (`0` failed links).
- Rehearsal design **`R_SYN_2`** clears dynamic range ($\mathrm{DR} = 30.00$) and toggle bistability ($\lambda_1 = +0.3846$ at $u^* = 1.5$), yet fails host burden ($g/g_0 = 0.5000 < 0.70$), evolutionary stability ($T_{50} = 13.814 < 25.0$ generations), and layered containment ($D_{\mathrm{eff}} = 5.500 < 8.0$ decades due to common-mode coupling despite $d_1 + d_2 = 10.0$).

Learners self-assess their capstone engineering audit across five ungraded milestones in Case Studio (`rubrics/case-studio.json`):
- **M1 (`project-m1-pipeline`):** Build a clean, deterministic five-link calculation pipeline checking the cubic fixed-point identity $u^*(1 + (u^*)^2) = \alpha$, viability floor $g < 0.25\ \mathrm{h}^{-1}$, missing containment blanks, and common-mode coupling without silent imputation.
- **M2 (`project-m2-rehearsal`):** Reconcile `R_SYN_1` and `R_SYN_2` across all five links and verify exact agreement with `assignments/capstone-worked-example.md`.
- **M3 (`project-m3-candidates`):** Produce the complete per-link audit table for `P_SYN_1` through `P_SYN_4` (`assignments/capstone-candidates.csv`), explicitly diagnosing `P_SYN_2`'s monostability and high-$f_0$ evolutionary failure, `P_SYN_3`'s leakiness and common-mode containment collapse, and `P_SYN_4`'s viability collapse and blank `decades_2`.
- **M4 (`project-m4-sensitivity`):** Perturb key circuit parameters—basal leakiness $y_{\min}$, toggle strength $\alpha$, burden index $c$, initial escaper fraction $f_0$, and common-mode floor $d_{\mathrm{cm}}$—to identify which candidate flags flip near boundaries and where nonlinear coupling (such as $c$ affecting both Links 3 and 4) amplifies trade-offs.
- **M5 (`project-m5-scope`):** Document at least two structural modeling idealizations per link, propose non-operational computational checks, and write an explicit non-clinical, non-GMP, non-wet-lab boundary statement.

## Self-check audit checklist

Before finalizing your self-assessment memo, verify every item independently:
1. Confirm that `toggle_alpha` and `toggle_u_star` satisfy $u^*(1 + (u^*)^2) = \alpha$ to machine precision for all six rows across both CSVs, and verify that `P_SYN_2` ($u^* = 0.800$, $\alpha = 1.312$) gives strictly negative $\lambda_1 = -0.2195$.
2. Confirm that `P_SYN_2` passes Link 3 ($g/g_0 = 0.7407 \ge 0.70$) while failing Link 4 ($T_{50} = 17.724 < 25.0$ due to $f_0 = 0.010$), proving why burden and evolutionary screens must be evaluated separately.
3. Confirm that `P_SYN_4` triggers `burden-collapsed` ($g = 0.2000 < 0.25\ \mathrm{h}^{-1}$) rather than ordinary `burden`, and preserves blank `decades_2` explicitly as `missing-containment`.
4. Confirm that common-mode-coupled rows (`R_SYN_2`, `P_SYN_3`) evaluate $p_{\mathrm{eff}} = 1 - (1 - 10^{-d_{\mathrm{cm}}})(1 - 10^{-(d_1 + d_2)})$ rather than summing $d_1 + d_2$.

## Regimes, model breakdown and biosafety/non-clinical scope

The five algebraic screening boundaries ($\mathrm{DR} \ge 25.0$, $\lambda_1 \ge 0.25$, $g/g_0 \ge 0.70$ and $g \ge 0.25\ \mathrm{h}^{-1}$, $T_{50} \ge 25.0$ generations, independent $D_{\mathrm{eff}} \ge 8.0$ decades) are strictly pedagogical inequalities authored to practice multi-criteria circuit auditing and failure-mode separation. Passing all five screens on a synthetic CSV row does **not** certify physical genetic-circuit function, wet-lab viability, regulatory biosafety, GMP compliance, or clinical suitability. Real bioengineering design must account for sequence-context folding, stochastic noise, genetic recombination, ecological cross-feeding, and accredited institutional biosafety oversight. This capstone is ungraded, unreviewed, formative-only, strictly benign, non-clinical, and non-GMP.
