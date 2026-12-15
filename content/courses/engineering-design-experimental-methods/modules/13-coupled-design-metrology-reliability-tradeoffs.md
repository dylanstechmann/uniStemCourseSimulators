# Coupled Design-Metrology-Reliability Multi-Constraint Trade-Offs and Experimental Protocol Rigor

**Course:** Engineering Design and Experimental Methods (partial version 0.1.0; unreviewed and formative-only). **Status:** original synthetic instructional reading with no clinical, regulatory, or commercialization claims.

## 1. Coupled System Screening: Why Single-Domain Optimization Fails

Real engineering prototypes rarely fail in isolation; design choices propagate across utility, metrology, manufacturing capability, and reliability simultaneously. Consider tightening a mechanical half-tolerance $\Delta_{\text{allow}}$ to raise assembly stiffness or performance score $U_{\text{des}}$:
- **Metrology coupling:** Because $\% \text{Tol}_{GRR} = 100 \cdot (3\sigma_{\text{GRR}} / \Delta_{\text{allow}})$ and expanded uncertainty ratio $r_U = U_{95} / \Delta_{\text{allow}}$, halving $\Delta_{\text{allow}}$ **doubles** both $\% \text{Tol}_{GRR}$ and $r_U$ unless the measurement system is upgraded concurrently!
- **Process capability coupling:** Reducing $\Delta_{\text{allow}}$ lowers $C_{pk} = (\Delta_{\text{allow}} - |\mu_{\text{shift}}|) / (3\sigma_{\text{proc}})$ directly, driving up scrap rates or requiring tighter statistical process centering ($\mu_{\text{shift}} \to 0$).
- **Reliability coupling:** Pushing structural stress higher to shave mass can raise $U_{\text{des}}$ while dropping characteristic Weibull life $\eta$ and cutting $B_{10}$ below required life bounds.

## 2. Decoupled vs. Tightly Coupled Engineering Levers

In multi-constraint reviews, distinguishing **coupled** levers from **decoupled** levers resolves single-channel failures cleanly without breaking passing metrics:
- **Re-centering mean offset ($\mu_{\text{shift}} \to 0$):** Improves $C_{pk}$ without altering $\Delta_{\text{allow}}$, Gage R&R, GUM uncertainty, or $B_{10}$ life.
- **Upgrading transducer calibration / increasing replicate count ($u_A = s/\sqrt{n}$):** Cuts $r_U$ and $\% \text{Tol}_{GRR}$ without altering design geometry or $U_{\text{des}}$.
- **Widening $\Delta_{\text{allow}}$:** Relieves $r_U$, $\% \text{Tol}_{GRR}$, and $C_{pk}$ simultaneously, *provided* functional performance $U_{\text{des}}$ and fatigue life $B_{10}$ remain above threshold.

## 3. Experimental Protocol Rigor: Blinding, Blocking, and Pre-Registered Acceptance Criteria

Quantitative metrics are meaningless if experimental protocols suffer bias. Sound engineering test plans separate **exploratory tuning** from **confirmatory verification** by locking sample sizes, stopping rules, randomization sequences, blocking variables, and outlier-handling rules *before* data collection. Blinding test operators to candidate identity prevents unconscious measurement rounding near pass/fail thresholds, while preserving missing-channel flags prevents silent zero-imputation bias.

## 4. Worked Example: Synthetic Multi-Constraint Sensitivity Audit

Suppose a synthetic actuator module has half-tolerance $\Delta_{\text{allow}} = 0.500\text{ mm}$, GUM components $u_A = 0.036\text{ mm}$ and $u_B = 0.048\text{ mm}$ ($k = 2.00$), Gage R&R $\sigma_{\text{repeat}} = 0.012\text{ mm}$ and $\sigma_{\text{reprod}} = 0.016\text{ mm}$, process shift $\mu_{\text{shift}} = 0.050\text{ mm}$ with $\sigma_{\text{proc}} = 0.100\text{ mm}$, and Weibull $\beta = 2.00$, $\eta = 3600\text{ h}$:

1. **GUM ratio:** $u_c = \sqrt{0.036^2 + 0.048^2} = 0.0600\text{ mm}$, $U_{95} = 0.1200\text{ mm}$, so $r_U = 0.1200 / 0.500 = 0.2400$ ($\le 0.250$ threshold).
2. **Gage R&R %Tolerance:** $\sigma_{\text{GRR}} = \sqrt{0.012^2 + 0.016^2} = 0.0200\text{ mm}$, giving $\% \text{Tol}_{GRR} = 100 \times (3 \times 0.0200 / 0.500) = 12.00\%$ ($\le 15.0\%$).
3. **Capability & $B_{10}$:** $C_{pk} = (0.500 - 0.050) / (3 \times 0.100) = 1.500$ ($\ge 1.33$), and $B_{10} = 3600[-\ln(0.90)]^{0.5} = 1168.5\text{ h}$ ($\ge 1000\text{ h}$). Notice that tightening $\Delta_{\text{allow}}$ to $0.400\text{ mm}$ immediately breaks three checks ($r_U = 0.300$, $\% \text{Tol}_{GRR} = 15.0\%$, $C_{pk} = 1.167$).

## 5. Assumptions and Scope Boundaries

Algebraic screening thresholds assume steady-state independent parameters and do not model dynamic thermal-structural coupling or multi-mode competing risks. All parameters here are synthetic engineering V&V benchmarks; clinical trials, FDA/EMA regulatory submissions, human dosing, and commercial launch decisions are strictly excluded.
