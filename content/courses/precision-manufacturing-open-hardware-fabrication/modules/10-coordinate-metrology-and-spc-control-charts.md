# Coordinate Metrology, Gage R&R, SPC Control Charts & Capability Indices (Cp, Cpk)

## Learning aims

You cannot control a machining tolerance you cannot measure reliably, and you cannot diagnose process drift by measuring a single first-article part at the start of a production run. Precision quality engineering connects two NIST-grounded pillars: **coordinate dimensional metrology** (quantifying instrument maximum permissible error, expanded measurement uncertainty, Test Uncertainty Ratio, and Gage Repeatability & Reproducibility so measurement noise never masquerades as part variation) and **Statistical Process Control (SPC)** (using Shewhart $\bar{X}$ and $R$ control charts plus capability indices $C_p$ and $C_{pk}$ to distinguish stable random common-cause scatter from assignable special-cause tool wear or fixture shift). This lesson derives coordinate metrology uncertainty budgets, Gage R&R variance inflation, Shewhart control limits, and $C_p / C_{pk}$ capability formulas.

## Coordinate metrology uncertainty, MPE, TUR, and Gage R&R

A **Coordinate Measuring Machine (CMM)** probes discrete 3D points $(x_i, y_i, z_i)$ on workpiece datums and features using a kinematic touch-trigger or scanning probe and fits least-squares or minimum-zone mathematical primitives (planes, cylinders, circles) to evaluate GD&T callouts. Under ISO 10360 conventions, a CMM's linear length-measurement **Maximum Permissible Error** is parameterized as

$$
\mathrm{MPE}_E = A + \frac{L}{K},
$$

where $A$ is a constant baseline error (e.g., $2.0\ \mu\mathrm{m}$), $L$ is the measured length in millimeters, and $K$ is a dimensionless scale-uncertainty factor (e.g., $300$, adding $1\ \mu\mathrm{m}$ per $300\ \mathrm{mm}$ of travel).

Following the Guide to the Expression of Uncertainty in Measurement (GUM), engineers combine **Type A standard uncertainty** $u_A$ (evaluated statistically from repeat measurements, $u_A = s / \sqrt{n_{\mathrm{rep}}}$ or repeatability standard deviation) with **Type B standard uncertainty** $u_B$ (evaluated from calibration certificates, CMM $\mathrm{MPE}$, resolution, and thermal-expansion mismatch) in quadrature to obtain combined standard uncertainty $u_c$ and **expanded uncertainty** $U$ at coverage factor $k = 2$ ($\approx 95\%$ confidence):

$$
u_c = \sqrt{u_A^2 + u_B^2}, \qquad U = k\, u_c = 2\,\sqrt{u_A^2 + u_B^2}.
$$

To verify whether a gage is sharp enough to inspect a feature tolerance band $\mathrm{USL} - \mathrm{LSL} = 2 T$, compute the **Test Uncertainty Ratio ($\mathrm{TUR}$)**:

$$
\mathrm{TUR} = \frac{\mathrm{USL} - \mathrm{LSL}}{2 U} = \frac{T}{U}.
$$

Industry metrology practice targets $\mathrm{TUR} \ge 4.0$ (the classic $4:1$ rule; historically $10:1$ for reference gages). When $\mathrm{TUR} < 4$, measurement uncertainty eats into the specification band, forcing **guard-banding** (shrinking acceptance limits by $U$ on each side) to prevent shipping out-of-spec parts or rejecting good ones.

**Measurement System Analysis (Gage R&R)** further decomposes inspection variance into **repeatability** ($\sigma_{\mathrm{repeat}}$: variation when the same operator re-measures the same part on the same gage) and **reproducibility** ($\sigma_{\mathrm{repro}}$: variation across different operators, probe tips, or re-clamping setups):

$$
\sigma_{\mathrm{GRR}} = \sqrt{\sigma_{\mathrm{repeat}}^2 + \sigma_{\mathrm{repro}}^2}, \qquad \%\mathrm{GRR}_{\mathrm{tol}} = 100 \times \frac{6\,\sigma_{\mathrm{GRR}}}{\mathrm{USL} - \mathrm{LSL}}.
$$

Standard screening bands treat $\%\mathrm{GRR}_{\mathrm{tol}} < 10\%$ as capable, $10\%\text{ to }30\%$ as conditionally acceptable depending on part criticality, and $> 30\%$ as incapable. Critically, measurement noise inflates the *observed* part standard deviation in quadrature:

$$
\sigma_{\mathrm{obs}} = \sqrt{\sigma_{\mathrm{part}}^2 + \sigma_{\mathrm{GRR}}^2}.
$$

A noisy digital caliper ($\sigma_{\mathrm{GRR}} = 12\ \mu\mathrm{m}$) measuring precision reamed holes ($\sigma_{\mathrm{part}} = 5\ \mu\mathrm{m}$) reports $\sigma_{\mathrm{obs}} = 13\ \mu\mathrm{m}$, making a capable CNC process appear broken!

## Derivation: Shewhart $\bar{X}$ and $R$ charts and capability indices ($C_p$, $C_{pk}$)

### 1. Rational subgroups and Shewhart control limits

Walter Shewhart separated manufacturing variation into **common-cause variation** (inherent random scatter of spindle bearings, material hardness fluctuations, and vibration while the process runs stably) and **special-cause (assignable) variation** (progressive carbide flank wear, a bumped work offset, coolant failure, or a raw-material lot swap). Measuring rational subgroups of $n$ consecutive parts (commonly $n = 5$) at periodic intervals yields subgroup mean $\bar{X}_j$ and subgroup range $R_j = X_{\mathrm{max},j} - X_{\mathrm{min},j}$.

Over $m$ stable baseline subgroups, compute the grand mean $\bar{\bar{X}} = \frac{1}{m}\sum \bar{X}_j$ and average range $\bar{R} = \frac{1}{m}\sum R_j$. For a normal distribution with within-subgroup standard deviation $\sigma_w$, the expected range is $E[R] = d_2 \sigma_w$, giving the unbiased within-subgroup dispersion estimator

$$
\hat{\sigma}_w = \frac{\bar{R}}{d_2}.
$$

Because the standard error of a subgroup mean of size $n$ is $\sigma_{\bar{X}} = \sigma_w / \sqrt{n} = \bar{R} / (d_2 \sqrt{n})$, the $\pm 3\sigma_{\bar{X}}$ **Shewhart $\bar{X}$-chart control limits** simplify via the tabulated NIST constant $A_2 = \frac{3}{d_2 \sqrt{n}}$:

$$
\mathrm{UCL}_{\bar{X}} = \bar{\bar{X}} + A_2 \bar{R}, \qquad \mathrm{LCL}_{\bar{X}} = \bar{\bar{X}} - A_2 \bar{R}.
$$

Simultaneously, the **$R$-chart** tracks process spread stability via tabulated constants $D_3$ and $D_4$:

$$
\mathrm{UCL}_R = D_4 \bar{R}, \qquad \mathrm{LCL}_R = D_3 \bar{R}.
$$

For the standard subgroup size $n = 5$ (NIST/SEMATECH SPC e-Handbook), $d_2 = 2.326$, $A_2 = 0.577$, $D_3 = 0$, and $D_4 = 2.114$. Always inspect the **$R$-chart first**: if $R$ goes out of control, $\hat{\sigma}_w$ is unstable and $\bar{X}$ limits computed from $\bar{R}$ are invalid! Notice also a fundamental confusion beginners make: **control limits ($\mathrm{UCL}/\mathrm{LCL}$) describe the voice of the process ($\pm 3\sigma_{\bar{X}}$), NOT the engineering blueprint specification limits ($\mathrm{USL}/\mathrm{LSL}$)!** A process can drift out of statistical control long before any single part breaches blueprint tolerance—providing early warning to index a wearing insert before scrap occurs.

### 2. Process capability indices $C_p$ and $C_{pk}$

Once a process is verified in statistical control, **potential capability** $C_p$ compares the blueprint specification width against the natural $6\sigma$ spread of the machine, while **actual (centered) capability** $C_{pk}$ measures the distance from the actual process mean $\mu$ to the *nearer* specification limit in units of $3\sigma$:

$$
C_p = \frac{\mathrm{USL} - \mathrm{LSL}}{6\,\sigma}, \qquad C_{pk} = \min\left(\frac{\mathrm{USL} - \mu}{3\,\sigma},\ \frac{\mu - \mathrm{LSL}}{3\,\sigma}\right).
$$

For a symmetric bilateral tolerance $\mathrm{Nom} \pm T$ with mean centering offset $|\Delta\mu| = |\mu - \mathrm{Nom}|$, these reduce cleanly to

$$
C_p = \frac{T}{3\,\sigma}, \qquad C_{pk} = \frac{T - |\Delta\mu|}{3\,\sigma} = C_p\left(1 - \frac{|\Delta\mu|}{T}\right).
$$

Always $C_{pk} \le C_p$, with equality only when the process is perfectly centered ($\Delta\mu = 0$). A classic capability target is $C_{pk} \ge 1.33$ ($4\sigma$ margin to the closer spec limit, corresponding to $\approx 63\ \mathrm{ppm}$ two-sided nonconformance under stationary normality). When $C_p$ is high ($> 1.5$) yet $C_{pk}$ is low ($< 1.0$), spending money on a stiffer spindle or tighter bearings wastes capital: the machine is already tight and simply needs a CNC wear-offset re-centering adjustment!

## Fully worked example

Audit a synthetic CMM bore inspection setup and SPC chart for precision $20.000 \pm 0.025\ \mathrm{mm}$ dowel bores ($\mathrm{LSL} = 19.975\ \mathrm{mm}$, $\mathrm{USL} = 20.025\ \mathrm{mm}$, total tolerance band $50.0\ \mu\mathrm{m}$):

1. **CMM MPE, GUM expanded uncertainty, TUR, and Gage R&R:**
   - CMM rated at $\mathrm{MPE}_E = 2.0 + L_{\mathrm{mm}}/300\ \mu\mathrm{m}$ inspecting a $L = 150.0\ \mathrm{mm}$ part span yields $\mathrm{MPE}_E = 2.0 + 150.0/300 = 2.50\ \mu\mathrm{m}$.
   - Combining Type A repeatability $u_A = 0.80\ \mu\mathrm{m}$ and Type B systematic uncertainty $u_B = 1.50\ \mu\mathrm{m}$ gives
     $$
     u_c = \sqrt{0.80^2 + 1.50^2} = 1.70\ \mu\mathrm{m}, \qquad U = 2(1.70) = 3.40\ \mu\mathrm{m}, \qquad \mathrm{TUR} = \frac{50.0}{2(3.40)} = 7.35 \ge 4.0.
     $$
   - With $\sigma_{\mathrm{repeat}} = 0.60\ \mu\mathrm{m}$ and $\sigma_{\mathrm{repro}} = 0.80\ \mu\mathrm{m}$, $\sigma_{\mathrm{GRR}} = \sqrt{0.60^2 + 0.80^2} = 1.00\ \mu\mathrm{m}$ and $\%\mathrm{GRR}_{\mathrm{tol}} = 100 \times 6(1.00) / 50.0 = 12.0\%$.

2. **Shewhart $\bar{X}/R$ control limits and $C_p / C_{pk}$ drift audit ($n = 5$):**
   From baseline subgroups `S1`, `S2`, `S3`, and `S5` (matching Virtual Lab Table 3), $\bar{\bar{X}} = 20.0000\ \mathrm{mm}$ and $\bar{R} = 0.0140\ \mathrm{mm}$. Using NIST constants $A_2 = 0.577$, $D_4 = 2.114$, and $d_2 = 2.326$:
   $$
   \mathrm{UCL}_{\bar{X}} = 20.0000 + 0.577(0.0140) = 20.0081\ \mathrm{mm}, \qquad \mathrm{LCL}_{\bar{X}} = 19.9919\ \mathrm{mm}, \qquad \mathrm{UCL}_R = 2.114(0.0140) = 0.0296\ \mathrm{mm}.
   $$
   The within-subgroup standard deviation estimate is $\hat{\sigma}_w = 0.0140 / 2.326 = 0.00602\ \mathrm{mm} = 6.02\ \mu\mathrm{m}$, yielding centered baseline capability
   $$
   C_p = C_{pk,\mathrm{base}} = \frac{25.0}{3(6.02)} = 1.385 \ge 1.33.
   $$
   Later in the batch (subgroup `S6`), progressive carbide wear shifts subgroup mean to $\bar{X}_6 = 20.0160\ \mathrm{mm}$ while subgroup range stays completely stable at $R_6 = 0.0140\ \mathrm{mm} < 0.0296\ \mathrm{mm}$. Because $\bar{X}_6 > \mathrm{UCL}_{\bar{X}}$, the $\bar{X}$-chart triggers an immediate out-of-control signal; at $\mu = 20.0160\ \mathrm{mm}$ ($|\Delta\mu| = 16.0\ \mu\mathrm{m}$), $C_p$ stays $1.385$ while actual capability collapses to
   $$
   C_{pk,\mathrm{S6}} = \frac{25.0 - 16.0}{3(6.02)} = 0.498 \ll 1.33,
   $$
   confirming that re-centering the cutter compensation offset—not rebuilding the spindle—restores full capability.

## Regimes and model breakdown

Classical $C_p$ and $C_{pk}$ formulas assume stationary, independent, normally distributed output. Deterministic linear tool wear during long unattended CNC batches creates an intentional sawtooth drift rather than a stationary mean (better modeled by tool-wear control charts or $P_p / P_{pk}$ long-term performance indices), while one-sided geometric tolerances such as flatness, runout, and true position follow positively skewed Rayleigh or half-normal distributions where standard bilateral $C_p$ is undefined! Furthermore, CMM software using too few probe points ($4\text{ or }5$ hits on a trilobed turned bore) suffers severe **spatial aliasing** and underestimates form error. All metrology and SPC tables in this package are synthetic teaching exercises and provide no ISO/IEC 17025 calibration accreditation or production release approval.
