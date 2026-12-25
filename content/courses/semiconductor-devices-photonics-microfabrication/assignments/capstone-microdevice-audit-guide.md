# Capstone Project Guide: Synthetic CMOS-Photodiode & MEMS Microdevice Integration Audit

## Project purpose, context, and non-operational scope

Modern scientific microsystems—such as compact open-hardware fluorescence microscopes coupled to microfluidic pressure-feedback channels—rarely fail because one textbook formula was miscalculated in isolation. Instead, they fail at the interfaces between optical physics, analog CMOS readout transistors, optical lithography focus budgets, micromachined mechanical compliance, and wafer defect yield economics. Pushing a projection stepper to a higher numerical aperture shrinks minimum transistor gate pitch linearly yet collapses depth of focus quadratically across adjacent MEMS step topography. Enlarging a photodiode or integrating extra on-chip circuits increases functionality yet enlarges die area, simultaneously lowering gross die count per wafer and compounding random-defect yield loss. Thickening a silicon cantilever beam raises its mechanical resonant frequency safely above benchtop acoustic noise yet stiffens its spring constant cubically, degrading pressure sensitivity.

This optional, ungraded capstone project integrates the entire fourteen-week curriculum—bandgap photoresponse, CMOS pixel noise, MOSFET saturation and channel-length modulation, Rayleigh lithography resolution and depth of focus, silicon cantilever mechanics, and Murphy wafer defect yield—into one five-link systems integration audit. You will evaluate synthetic microdevice candidates modeled as integrated fluorescence-microscopy CMOS-photodiode plus silicon-MEMS cantilever sensor dies operating at $T = 300\ \mathrm{K}$ under standardized optical illumination ($P_{\mathrm{opt}} = 0.040\ \mathrm{pW}$ per pixel at $\lambda = 532\ \mathrm{nm}$, $t_{\mathrm{int}} = 20.0\ \mathrm{ms}$), required lithographic minimum half-pitch $\mathrm{CD}_{\mathrm{req}} = 400.0\ \mathrm{nm}$ across $\mathrm{topo}_{\mathrm{req}} = 600.0\ \mathrm{nm}$ of surface topography, and a unit off-the-shelf module benchmark of $25.0\ \mathrm{CU/die}$.

Every candidate die, material constant, defect density, and cost figure in this capstone is strictly `synthetic-original` and belongs to a personal hobby and learning open-source STEM project developed with substantial AI assistance. It is unreviewed, formative-only, and strictly non-operational. Passing these five algebraic screens confers **zero** cleanroom chemical-safety or hydrofluoric-acid (HF) handling authorization, zero foundry process-design-kit (PDK) tape-out sign-off, zero laser or high-voltage electrical safety certification, zero university academic credit, and zero HR credentialing. Your deliverable is a reproducible five-link screening spreadsheet or Python audit script together with a concise engineering memo saved privately in Case Studio milestones M1 through M5.

## Dataset map and synthetic provenance

Two `synthetic-original` CSV files in `assignments/` drive the capstone workflow:

- `assignments/capstone-rehearsal.csv` contains two rehearsal candidates (`R_DEV_1` and `R_DEV_2`) whose exact step-by-step arithmetic appears in the separate worked reference `assignments/capstone-worked-example.md`. Reconcile your script against both rehearsal rows before inspecting the evaluation table so unit-conversion errors are eliminated early.
- `assignments/capstone-candidates.csv` contains four evaluation candidates (`P_DEV_1` through `P_DEV_4`) crafted to exercise distinct single- and multi-link engineering trade-offs across optical SNR, readout drive, lithography NA windows, cantilever thickness/length scaling, and wafer cost versus defect yield.

Both CSV files share twenty-seven columns: `candidate_id`, `data_status`, `P_opt_pW`, `lambda_nm`, `EQE`, `t_int_ms`, `I_dark_pA`, `sigma_read_e`, `k_n_uA_V2`, `V_gs_V`, `V_th_V`, `lambda_ch_per_V`, `V_ds_V`, `litho_lambda_nm`, `NA`, `k_1`, `k_2`, `CD_req_nm`, `topo_req_nm`, `beam_w_um`, `beam_t_um`, `beam_L_um`, `die_area_cm2`, `D0_per_cm2`, `N_gross`, `wafer_cost_CU`, and `notes`. Every row is explicitly tagged `data_status = synthetic-original`. Use consistent baseline silicon constants throughout: elementary charge $q = 1.60218 \times 10^{-19}\ \mathrm{C}$, photon energy-wavelength constant $hc / q = 1239.842\ \mathrm{eV\cdot nm}$, single-crystal silicon $\langle 110 \rangle$ flexural Young's modulus $E_{\mathrm{Si}} = 169{,}000\ \mathrm{MPa}$ ($1.69 \times 10^{11}\ \mathrm{Pa}$), and silicon mass density $\rho_{\mathrm{Si}} = 2329\ \mathrm{kg/m^3}$.

## Derivation: the five coupled microdevice screening equations

Compute each of the five links independently from raw CSV columns and report separate pass/fail flags per link. Never collapse distinct physical bottlenecks into a single weighted average score, because an outstanding optical sensor that cannot be resolved in lithography or cannot yield economically on silicon still fails as an integrated microdevice.

### Link 1: Photodiode imaging SNR under low-light fluorescence exposure ($\mathrm{SNR}_{\mathrm{px}}$)

At wavelength $\lambda$ (expressed in $\mathrm{nm}$), each photon carries energy $E_{\mathrm{ph}} = hc / \lambda$, so a photodiode with external quantum efficiency $\mathrm{EQE}$ exhibits spectral responsivity $\mathcal{R}$ (in $\mathrm{A/W}$) and produces photocurrent $I_{\mathrm{ph}} = \mathcal{R}\,P_{\mathrm{opt}}$. Integrating signal photocurrent and thermally generated dark current $I_{\mathrm{dark}}$ over exposure time $t_{\mathrm{int}}$ converts currents to collected electron counts $N_s$ and $N_d$:

$$
\mathcal{R} = \mathrm{EQE}\,\frac{\lambda_{\mathrm{nm}}}{1239.842}, \qquad N_s = \frac{\mathcal{R}\,P_{\mathrm{opt}}\,t_{\mathrm{int}}}{q}, \qquad N_d = \frac{I_{\mathrm{dark}}\,t_{\mathrm{int}}}{q}.
$$

Assuming uncorrelated Poisson photon shot noise ($\sigma_{\mathrm{shot}}^2 = N_s$), Poisson dark-current shot noise ($\sigma_{\mathrm{dark}}^2 = N_d$), and Gaussian readout-amplifier noise ($\sigma_{\mathrm{read}}^2$ in electrons squared), total noise variances add in quadrature to yield pixel signal-to-noise ratio:

$$
\mathrm{SNR}_{\mathrm{px}} = \frac{N_s}{\sqrt{N_s + N_d + \sigma_{\mathrm{read}}^2}}.
$$

*Synthetic teaching screen 1:* $\mathrm{SNR}_{\mathrm{px}} \ge 20.0$. This threshold ensures that faint fluorescence emissions remain cleanly distinguishable from dark and readout noise floors without forcing long exposures that blur live microfluidic transport.

### Link 2: Readout MOSFET saturation drive current ($I_{D,\mathrm{sat}}$)

To buffer pixel voltage onto a column readout bus with stable high output impedance, the source-follower or column-buffer NMOS transistor must remain strictly in saturation ($V_{GS} - V_{th} > 0$ and $V_{DS} \ge V_{GS} - V_{th}$) while delivering adequate slewing current. Including first-order channel-length modulation parameter $\lambda_c$ (in $\mathrm{V}^{-1}$) on the long-channel square-law model gives:

$$
V_{\mathrm{ov}} = V_{GS} - V_{th}, \qquad I_{D,\mathrm{sat}} = \frac{1}{2}\,k_n\,(V_{GS} - V_{th})^2\,(1 + \lambda_c\,V_{DS}),
$$

where $k_n = \mu_n C_{\mathrm{ox}} (W / L)$ is supplied in $\mu\mathrm{A/V^2}$ so $I_{D,\mathrm{sat}}$ evaluates directly in $\mu\mathrm{A}$.

*Synthetic teaching screen 2:* $V_{DS} \ge V_{GS} - V_{th} > 0$ **and** $I_{D,\mathrm{sat}} \ge 150.0\ \mu\mathrm{A}$. Check both saturation headroom and drive current separately; raising $V_{th}$ to cut leakage shrinks $(V_{GS} - V_{th})^2$ quadratically and can starve column readout bandwidth.

### Link 3: Photolithography Rayleigh resolution and depth of focus ($R_{\min},\; \mathrm{DOF}$)

Projection lithography trades minimum resolvable half-pitch $R_{\min}$ against usable focal depth $\mathrm{DOF}$ through exposure wavelength $\lambda_{\mathrm{litho}}$, lens numerical aperture $\mathrm{NA}$, and process constants $k_1$ and $k_2$:

$$
R_{\min} = \frac{k_1\,\lambda_{\mathrm{litho}}}{\mathrm{NA}}, \qquad \mathrm{DOF} = \frac{k_2\,\lambda_{\mathrm{litho}}}{\mathrm{NA}^2}.
$$

Notice the classic dual-sided $\mathrm{NA}$ window! Meeting minimum critical dimension $R_{\min} \le \mathrm{CD}_{\mathrm{req}}$ sets a **lower bound** $\mathrm{NA} \ge k_1 \lambda_{\mathrm{litho}} / \mathrm{CD}_{\mathrm{req}}$, whereas preserving focus across MEMS/interconnect step topography $\mathrm{DOF} \ge \mathrm{topo}_{\mathrm{req}}$ sets an **upper bound** $\mathrm{NA} \le \sqrt{k_2 \lambda_{\mathrm{litho}} / \mathrm{topo}_{\mathrm{req}}}$. For the capstone's $365\ \mathrm{nm}$ i-line baseline ($k_1 = k_2 = 0.50$, $\mathrm{CD}_{\mathrm{req}} = 400\ \mathrm{nm}$, $\mathrm{topo}_{\mathrm{req}} = 600\ \mathrm{nm}$), the feasible lens window spans $0.456 \le \mathrm{NA} \le 0.551$.

*Synthetic teaching screen 3:* $R_{\min} \le \mathrm{CD}_{\mathrm{req}}$ **and** $\mathrm{DOF} \ge \mathrm{topo}_{\mathrm{req}}$.

### Link 4: Integrated silicon MEMS cantilever compliance and resonance ($k_{\mathrm{mems}},\; f_0$)

A rectangular single-crystal silicon cantilever beam of width $w$, thickness $t$, and length $L$ acting as a microfluidic force or pressure-transduction element obeys Euler-Bernoulli static bending and free-vibration dynamics:

$$
k_{\mathrm{mems}} = \frac{E_{\mathrm{Si}}\,w\,t^3}{4\,L^3}, \qquad f_0 = \frac{1.8751^2}{2\pi}\,\frac{t}{L^2}\sqrt{\frac{E_{\mathrm{Si}}}{12\,\rho_{\mathrm{Si}}}}.
$$

Here too a dual-sided design window emerges. Detecting micro-Newton fluidic forces requires sufficient compliance ($k_{\mathrm{mems}}$ small), yet rejecting laboratory acoustic and pump vibrations requires high fundamental resonance ($f_0$ large). Because $k_{\mathrm{mems}}$ scales as $t^3 / L^3$ whereas $f_0$ scales as $t / L^2$, an excessively long, thin beam collapses below the vibration floor while an overly thick beam becomes far too stiff.

*Synthetic teaching screen 4:* $k_{\mathrm{mems}} \le 25.0\ \mathrm{N/m}$ **and** $f_0 \ge 15.0\ \mathrm{kHz}$.

### Link 5: Wafer Murphy die yield and synthetic unit cost per good die ($Y_M,\; C_{\mathrm{good}}$)

Using Murphy's triangular defect-density weighting to capture mild spatial clustering across die area $A_d$ ($\mathrm{cm}^2$) at mean killer defect density $D_0$ ($\mathrm{cm}^{-2}$) yields fractional die yield $Y_M$, expected good dies per wafer $N_{\mathrm{good}} = N_{\mathrm{gross}} Y_M$, and bare synthetic variable cost per good die $C_{\mathrm{good}}$ (in unitless $\mathrm{CU/die}$):

$$
Y_M = \left(\frac{1 - e^{-A_d D_0}}{A_d D_0}\right)^2, \qquad Y_{M,\%} = 100\,Y_M, \qquad C_{\mathrm{good}} = \frac{C_{\mathrm{wafer}}}{N_{\mathrm{gross}}\,Y_M}.
$$

*Synthetic teaching screen 5:* $Y_{M,\%} \ge 55.0\%$ **and** $C_{\mathrm{good}} \le 25.0\ \mathrm{CU/die}$. Observe that a candidate with an expensive multi-step MEMS+CMOS wafer process can clear the $55\%$ yield floor yet still fail the $25.0\ \mathrm{CU/die}$ make-versus-buy benchmark.

## Fully worked example

Verify every equation and unit conversion end to end on rehearsal candidate `R_DEV_1` from `assignments/capstone-rehearsal.csv` before evaluating `P_DEV_1` through `P_DEV_4`:

1. **Link 1 (Photodiode SNR):** With $\mathrm{EQE} = 0.75$ at $\lambda = 532\ \mathrm{nm}$, responsivity is $\mathcal{R} = 0.75 \times 532 / 1239.842 = 0.3218\ \mathrm{A/W}$. Under $P_{\mathrm{opt}} = 0.040 \times 10^{-12}\ \mathrm{W}$ and $t_{\mathrm{int}} = 0.020\ \mathrm{s}$, signal electron count is $N_s = (0.3218)(0.040 \times 10^{-12})(0.020) / (1.60218 \times 10^{-19}) = 1606.9\ e^-$. Dark current $I_{\mathrm{dark}} = 0.0020 \times 10^{-12}\ \mathrm{A}$ contributes $N_d = 249.7\ e^-$. With $\sigma_{\mathrm{read}} = 6.0\ e^-$ ($\sigma_{\mathrm{read}}^2 = 36.0$), pixel SNR is $1606.9 / \sqrt{1606.9 + 249.7 + 36.0} = 1606.9 / 43.50 = 36.94$ (**pass**, $\ge 20.0$).
2. **Link 2 (MOSFET saturation drive):** With $V_{GS} = 1.60\ \mathrm{V}$, $V_{th} = 0.60\ \mathrm{V}$, and $V_{DS} = 2.00\ \mathrm{V}$, overdrive is $V_{\mathrm{ov}} = 1.00\ \mathrm{V} \le V_{DS}$ (saturation verified). Saturation drain current is $I_{D,\mathrm{sat}} = 0.5(400.0)(1.00)^2(1 + 0.05 \times 2.00) = 220.00\ \mu\mathrm{A}$ (**pass**, $\ge 150.0\ \mu\mathrm{A}$).
3. **Link 3 (Lithography window):** At $\lambda_{\mathrm{litho}} = 365\ \mathrm{nm}$, $\mathrm{NA} = 0.50$, and $k_1 = k_2 = 0.50$, minimum pitch is $R_{\min} = 0.50(365)/0.50 = 365.0\ \mathrm{nm}$ ($\le 400.0\ \mathrm{nm}$) and focus depth is $\mathrm{DOF} = 0.50(365)/0.50^2 = 730.0\ \mathrm{nm}$ ($\ge 600.0\ \mathrm{nm}$) (**pass**).
4. **Link 4 (MEMS cantilever):** For $w = 40.0\ \mu\mathrm{m}$, $t = 4.0\ \mu\mathrm{m}$, $L = 200.0\ \mu\mathrm{m}$, ratio $t / L = 0.0200$ and $t / L^2 = 100\ \mathrm{m}^{-1}$. Bending stiffness is $k_{\mathrm{mems}} = (1.69 \times 10^{11})(4.0 \times 10^{-5})(8.0 \times 10^{-6}) / 4 = 13.52\ \mathrm{N/m}$ ($\le 25.0\ \mathrm{N/m}$), and fundamental resonance is $f_0 = 0.55959(100)\sqrt{(1.69 \times 10^{11}) / (12 \times 2329)} = 137.61\ \mathrm{kHz}$ ($\ge 15.0\ \mathrm{kHz}$) (**pass**).
5. **Link 5 (Murphy yield & unit cost):** With $A_d D_0 = (0.50)(0.50) = 0.250$, Murphy yield is $Y_{M,\%} = 100 \times ((1 - e^{-0.250})/0.250)^2 = 78.29\%$ ($\ge 55.0\%$). Expected good dies per wafer are $300 \times 0.7829 = 234.86$, giving unit cost $C_{\mathrm{good}} = 2400 / 234.86 = 10.22\ \mathrm{CU/die}$ ($\le 25.0\ \mathrm{CU/die}$) (**pass**).

Contrast `R_DEV_1` with rehearsal die `R_DEV_2`: it passes photodiode SNR ($34.91$) and MEMS ($13.52\ \mathrm{N/m}$, $137.61\ \mathrm{kHz}$) yet fails Link 2 ($98.01\ \mu\mathrm{A} < 150$), fails Link 3's DOF ($285.2\ \mathrm{nm} < 600$ despite clearing resolution at $228.1\ \mathrm{nm}$ because $\mathrm{NA} = 0.80$ is above the $0.551$ upper bound), and fails Link 5 ($Y_M = 47.38\%$, $C_{\mathrm{good}} = 36.93\ \mathrm{CU/die}$).

## Self-assessment milestones (Case Studio M1–M5) and common pitfalls

Work through the five private self-assessment milestones in `rubrics/case-studio.json`:

- **Milestone M1 (Pipeline implementation):** Implement all five links with explicit SI conversions and `synthetic-original` labeling.
- **Milestone M2 (Rehearsal reconciliation):** Reproduce `R_DEV_1` and `R_DEV_2` against `assignments/capstone-worked-example.md` and document per-link pass/fail flags separately.
- **Milestone M3 (Candidate audit & uncertainty):** Screen `P_DEV_1` through `P_DEV_4`, confirm that `P_DEV_2` is the unique all-pass die, diagnose each failing candidate's bottlenecks, and compute quadrature uncertainty propagation (noting the $3\times$ sensitivity exponent on cantilever thickness $t$ in $k_{\mathrm{mems}}$ and $2\times$ sensitivity exponent on $\mathrm{NA}$ in $\mathrm{DOF}$).
- **Milestone M4 (Coupled sensitivity & identifiability):** Perturb gate oxide thickness ($-20\%$), enclosure temperature ($+20\ \mathrm{K}$), and die area ($-20\%$) on `R_DEV_1` as analyzed in Module 15, and explain why a single DC drain-current reading cannot separate $k_n$ from parasitic source resistance $R_s$.
- **Milestone M5 (Scope & limitations memo):** State at least two model idealizations (such as omitting velocity saturation, across-wafer defect clustering/edge losses, hot-pixel outliers, residual film stress/squeeze-film damping, or packaging/NRE cost), propose a concrete analytical bounding check for each, and explicitly disclaim cleanroom chemical/HF-handling safety authorization, foundry tape-out sign-off, laser/electrical safety certification, academic credit, and HR credentialing.

Watch out for four frequent calculation traps: (1) converting $P_{\mathrm{opt}}$ from $\mathrm{pW}$ ($10^{-12}\ \mathrm{W}$), $I_{\mathrm{dark}}$ from $\mathrm{pA}$ ($10^{-12}\ \mathrm{A}$), and $t_{\mathrm{int}}$ from $\mathrm{ms}$ ($10^{-3}\ \mathrm{s}$) consistently before dividing by $q$; (2) converting beam dimensions $w, t, L$ from $\mu\mathrm{m}$ to meters in $f_0$ (where $t / L^2$ carries units of $\mathrm{m}^{-1}$, NOT dimensionless); (3) squaring $(1 - e^{-A_d D_0}) / (A_d D_0)$ in Murphy's yield law rather than stopping at the first power; and (4) checking BOTH sub-conditions of Links 3, 4, and 5 so candidates like `P_DEV_4` (which passes $Y_M = 76.44\%$ yet fails $C_{\mathrm{good}} = 26.17\ \mathrm{CU/die}$) are never misclassified.

## Out of scope

Never present any passing synthetic capstone candidate as ready for wafer-fab mask release, chemical wet-bench processing, optical/laser enclosure deployment, or commercial product qualification. This capstone's sole educational goal is rigorous multi-physics systems modeling, unit discipline, sensitivity bookkeeping, and transparent documentation of model boundaries.
