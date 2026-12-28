# Open-Source FEA/CFD Stack (FEniCSx / OpenFOAM / CalculiX / Gmsh) vs. Proprietary License BOM Economics

## Learning aims

Modern computational mechanics engineers face not only PDE discretization choices, but also strategic software-architecture and compute-budget trade-offs! Commercial turnkey multiphysics suites charge steep annual per-seat and per-core licensing fees that scale rapidly across parallel HPC clusters, yet offer unified graphical CAD-to-mesh workflows and vendor support. Conversely, mature **open-source FEA/CFD stacks**—combining **Gmsh** (parametric CAD meshing), **FEniCSx** (high-level variational UFL weak-form FEM in Python/C++ with PETSc/hypre AMG solvers), **CalculiX** (industrial structural/thermo-elastic FEA), **OpenFOAM** (unstructured FVM CFD/CHT), and **preCICE** (partitioned multiphysics coupling)—carry **$0$ per-core license fees**, enabling massive embarrassingly parallel design sweeps and transparent line-by-line code verification, while shifting upfront budget into script automation, verification testing, and local Linux workstation/cluster hardware!

This module develops transparent lifecycle engineering economics in arbitrary **synthetic unitless currency ($\mathrm{CU}$)** using the **Capital Recovery Factor ($\mathrm{CRF}$)**, **Levelized Cost Per Simulation ($\mathrm{LCPS}$)**, and **make-versus-buy open-source breakeven case volume**, paired with analytical **GUM (Guide to the Expression of Uncertainty in Measurement) quadrature uncertainty budgets** and **fractional variance-share rankings** to direct experimental and simulation validation budgets toward the single most influential physical parameter.

## Open-source versus proprietary multiphysics stack architecture and BOM amortization

An open-source computational mechanics workstation or small cluster bill of materials (**BOM**) splits cleanly into three transparent cost buckets denominated in arbitrary **synthetic unitless currency ($\mathrm{CU}$)** (keeping educational exercises decoupled from regional vendor pricing, exchange rates, and institutional IT overhead):

1. **Amortized hardware & one-time workflow engineering capital ($C_{\mathrm{hw}}, C_{\mathrm{setup}}$):** High-memory-bandwidth multi-core AMD/Intel Linux compute nodes (crucial because sparse CG/GMRES/AMG matrix–vector products are **memory-bandwidth bound**, not floating-point flop bound!), NVMe scratch storage for transient CFD checkpoints, and one-time engineering labor to script reproducible Gmsh + OpenFOAM + FEniCSx/CalculiX + preCICE verification pipelines.
2. **Annual recurring software licenses & support ($C_{\mathrm{lic}}$):** Strictly $0\ \mathrm{CU/yr}$ for open-source licenses (`GPL` / `LGPL` / `BSD`) regardless of MPI core count, versus substantial per-seat + HPC-pack annual renewals on proprietary suites.
3. **Variable per-run compute energy & operations ($C_{\mathrm{run}}$):** Node-hours consumed per verified simulation ($N_{\mathrm{nodes}}\,t_{\mathrm{wall}}\,c_{\mathrm{op}}$), governed directly by solver complexity $N_{\mathrm{DOF}}^\gamma$ and parallel strong-scaling efficiency $\eta_{\mathrm{par}}$.

| Stack Layer | Open-Source Tooling | Core Numerical Method | Typical Licensing Fee ($C_{\mathrm{lic}}$) | Verification & Scaling Strength |
|---|---|---|---|---|
| Geometry & Meshing | **Gmsh** / Salome | Delaunay, frontal quad, boundary-layer prisms | $0\ \mathrm{CU/yr}$ | Scriptable parametric `.geo`/Python $h$-refinement |
| Variational PDE / FEA | **FEniCSx** (DOLFINx + PETSc) | Weak-form UFL FEM + hypre AMG / Krylov | $0\ \mathrm{CU/yr}$ | Arbitrary coupled weak forms, native MMS testing |
| Structural / Thermal FEA | **CalculiX** / Code_Aster | Q8/C3D20R solids, thermo-elastic, modal/buckling | $0\ \mathrm{CU/yr}$ | Production structural deck compatibility |
| Unstructured CFD / CHT | **OpenFOAM** | Cell-centered FVM, SIMPLE/PISO/PIMPLE, SST/LES | $0\ \mathrm{CU/yr}$ | Unlimited MPI cores, full C++ flux auditability |
| Multiphysics Coupling | **preCICE** | Partitioned Aitken / IQN-ILS implicit coupling | $0\ \mathrm{CU/yr}$ | Connects OpenFOAM + CalculiX/FEniCSx cleanly |

Annualizing capital hardware investment $C_{\mathrm{hw}}$ ($\mathrm{CU}$) over useful service life $N_{\mathrm{yr}}$ (years) at annual discount rate $r$ applies the **Capital Recovery Factor ($\mathrm{CRF}$)**:

$$
\mathrm{CRF}(r, N_{\mathrm{yr}}) = \frac{r\,(1 + r)^{N_{\mathrm{yr}}}}{(1 + r)^{N_{\mathrm{yr}}} - 1}, \qquad C_{\mathrm{ann}} = C_{\mathrm{hw}}\,\mathrm{CRF}(r, N_{\mathrm{yr}}).
$$

Adding fixed annual software licensing $C_{\mathrm{lic}}$ yields total fixed annual cost $C_{\mathrm{fix}} = C_{\mathrm{ann}} + C_{\mathrm{lic}}$. Spreading $C_{\mathrm{fix}}$ across $N_{\mathrm{cases}}$ verified simulation cases per year and adding per-case compute electricity/operations $C_{\mathrm{run}} = N_{\mathrm{nodes}}\,t_{\mathrm{wall}}\,c_{\mathrm{op}}$ gives the **Levelized Cost Per Simulation ($\mathrm{LCPS}$)**:

$$
\mathrm{LCPS} = \frac{C_{\mathrm{hw}}\,\mathrm{CRF}(r, N_{\mathrm{yr}}) + C_{\mathrm{lic}}}{N_{\mathrm{cases}}} + N_{\mathrm{nodes}}\,t_{\mathrm{wall}}\,c_{\mathrm{op}} \quad \left(\mathrm{CU/case}\right).
$$

When weighing a migration from a proprietary suite (annual license $C_{\mathrm{lic,prop}}$, negligible setup) to an open-source stack requiring one-time engineering setup capital $C_{\mathrm{setup}}$ amortized over $N_{\mathrm{yr}}$ years plus annual maintenance $C_{\mathrm{maint,os}}$, the **annualized net savings** equal $C_{\mathrm{lic,prop}} - [C_{\mathrm{setup}}\,\mathrm{CRF}(r, N_{\mathrm{yr}}) + C_{\mathrm{maint,os}}]$, and **simple setup payback** equals $t_{\mathrm{PB}} = C_{\mathrm{setup}} / (C_{\mathrm{lic,prop}} - C_{\mathrm{maint,os}})$! For a single one-off project per year, proprietary turnkey GUI speed can still beat building bespoke open-source scripts; for high-throughput parameter sweeps, parallel MPI scaling, or V&V regression suites ($N_{\mathrm{cases}} \ge 50$–$200\ \mathrm{yr^{-1}}$), zero-license open-source stacks slash $\mathrm{LCPS}$ dramatically!

## Derivation: GUM quadrature uncertainty budgets and fractional variance shares

Before committing engineering budget to finer meshes OR tighter material characterization tests, rank every physical input uncertainty via first-order **GUM quadrature propagation**. For any power-law multiphysics metric $y = K \prod_{i=1}^{m} x_i^{s_i}$ driven by independent inputs carrying relative standard uncertainties $u_{r,i} = u(x_i) / |x_i|$ (in $\%$), taking logarithms gives exact constant **logarithmic sensitivity elasticities** $s_i = \partial \ln y / \partial \ln x_i$, combined relative standard uncertainty $u_r(y)$, and each parameter's **fractional variance share** $w_i$ (%):

$$
u_r(y) = \sqrt{\sum_{i=1}^{m} \left(s_i\,u_{r,i}\right)^2}, \qquad w_i\ (\%) = 100\,\frac{\left(s_i\,u_{r,i}\right)^2}{\sum_{j=1}^{m} \left(s_j\,u_{r,j}\right)^2}.
$$

### 1. Constrained thermo-elastic stress uncertainty ($\sigma_{\mathrm{th}} = E\,\alpha\,\Delta T / (1 - \nu)$)

Holding well-characterized alloy Poisson's ratio $\nu$ fixed ($\ln\sigma_{\mathrm{th}} = \text{const} + \ln E + \ln\alpha + \ln\Delta T$), all three elasticities equal unity ($s_E = s_\alpha = s_{\Delta T} = +1.0$):

$$
u_r(\sigma_{\mathrm{th}}) = \sqrt{u_r(E)^2 + u_r(\alpha)^2 + u_r(\Delta T)^2}.
$$

Watch the engineering resource lesson! Handbook elastic modulus $E$ is typically known within $\pm 2.0\%$ and linear CTE $\alpha$ within $\pm 3.0\%$, whereas RANS-predicted convective temperature rise $\Delta T$ routinely carries $\pm 6.0\%$–$10.0\%$ epistemic uncertainty! Squaring uncertainties amplifies $\Delta T$ ruthlessly—making CHT thermal calibration far more valuable than purchasing an ultra-precise tensile extensometer!

### 2. Wall-resolved $y^+$ sensitivity budget ($y^+ = \rho\,U\sqrt{C_f/2}\,\Delta y_1 / \mu$)

Taking logarithms of $y^+$ reveals $s_\rho = +1.0$, $s_U = +1.0$, $s_{C_f} = +0.5$, $s_{\Delta y_1} = +1.0$, and $s_\mu = -1.0$: because wall skin friction enters under a square root ($s_{C_f} = 0.5$), a $\pm 10\%$ uncertainty in empirical correlation $C_f$ shifts $y^+$ by only $\pm 5\%$, whereas temperature-dependent liquid viscosity $\mu(T)$ shifts $y^+$ one-for-one ($|s_\mu| = 1.0$)!

## Fully worked example

Compute open-source workstation BOM amortization, Levelized Cost Per Simulation, migration payback, and the thermo-elastic GUM quadrature uncertainty budget.

1. **Annualized open-source HPC workstation BOM charge (`R_MP_1` hardware):**
   For hardware capital $C_{\mathrm{hw}} = 24{,}000\ \mathrm{CU}$ amortized at annual discount rate $r = 0.060$ over $N_{\mathrm{yr}} = 5\ \mathrm{yr}$:

$$
(1.060)^5 = 1.338226, \qquad \mathrm{CRF}(0.060, 5) = \frac{0.060 \times 1.338226}{1.338226 - 1} = 0.237396\ \mathrm{yr^{-1}},
$$

$$
C_{\mathrm{ann}} = 24{,}000 \times 0.237396 = 5697.51\ \mathrm{CU/yr}.
$$

   *(Check variant: a larger $C_{\mathrm{hw}} = 36{,}000\ \mathrm{CU}$ compute cluster amortized at $r = 0.050$ over $N_{\mathrm{yr}} = 6\ \mathrm{yr}$ has $\mathrm{CRF}(0.050, 6) = 0.197017$ and $C_{\mathrm{ann}} = 7092.63\ \mathrm{CU/yr}$.)*

2. **Open-source versus proprietary $\mathrm{LCPS}$ and setup payback:**
   - Running $N_{\mathrm{cases}} = 120\ \mathrm{cases/yr}$ on the $2$-node open-source FEniCSx/OpenFOAM cluster ($C_{\mathrm{lic}} = 0$, $t_{\mathrm{wall}} = 2.176\ \mathrm{h}$, $c_{\mathrm{op}} = 4.0\ \mathrm{CU/(node\cdot h)} \implies C_{\mathrm{run}} = 17.41\ \mathrm{CU/case}$) yields:

$$
\mathrm{LCPS}_{\mathrm{os}} = \frac{5697.51}{120.0} + 17.41 = 47.48 + 17.41 = 64.89\ \mathrm{CU/case}.
$$

   - Compare a proprietary license adding $C_{\mathrm{lic}} = 24{,}000\ \mathrm{CU/yr}$ on identical hardware and runtime: fixed charge surges by $+200.0\ \mathrm{CU/case}$ to $\mathrm{LCPS}_{\mathrm{prop}} = 264.89\ \mathrm{CU/case}$ ($4.08\times$ more expensive!). Investing $C_{\mathrm{setup}} = 18{,}000\ \mathrm{CU}$ in one-time open-source automation scripts with $C_{\mathrm{maint,os}} = 3000\ \mathrm{CU/yr}$ maintenance pays back against a $24{,}000\ \mathrm{CU/yr}$ commercial license in just $t_{\mathrm{PB}} = 18{,}000 / (24{,}000 - 3000) = 0.857\ \mathrm{yr}$ (under $11$ months!).

3. **GUM quadrature uncertainty budget and variance share for thermo-elastic stress ($\sigma_{\mathrm{th}}$):**
   Given independent relative standard uncertainties $u_r(E) = 2.0\%$, $u_r(\alpha) = 3.0\%$, and $u_r(\Delta T) = 6.0\%$ (neglecting tiny $\nu$ error):
   - Squared contributions: $u_r(E)^2 = 4.00\ \%^2$, $u_r(\alpha)^2 = 9.00\ \%^2$, $u_r(\Delta T)^2 = 36.00\ \%^2$, sum $= 49.00\ \%^2$.
   - Combined relative standard uncertainty and temperature variance share:

$$
u_r(\sigma_{\mathrm{th}}) = \sqrt{4.00 + 9.00 + 36.00} = \sqrt{49.00} = 7.000\%, \qquad w_{\Delta T} = 100\,\frac{36.00}{49.00} = 73.47\%.
$$

   Temperature uncertainty alone drives **$73.5\%$ of total stress variance** (versus just $8.16\%$ from $E$ and $18.37\%$ from $\alpha$)! Spending lab money to halve $u_r(E)$ from $2.0\%$ to $1.0\%$ barely nudges $u_r(\sigma_{\mathrm{th}})$ from $7.00\%$ to $6.78\%$, whereas validating CHT cooling to halve $u_r(\Delta T)$ from $6.0\%$ to $3.0\%$ slashes $u_r(\sigma_{\mathrm{th}})$ all the way down to $4.69\%$!

## Regimes, assumptions, and non-operational scope boundaries

Synthetic unitless currency ($\mathrm{CU}$) BOM models deliberately exclude enterprise cloud egress fees, facility datacenter HVAC capital, corporate tax depreciation, cybersecurity compliance overhead, and institutional support-contract SLAs. Likewise, first-order GUM propagation assumes small independent Gaussian uncertainties; whenever $E(T)$ and $\alpha(T)$ correlate strongly with elevated temperature $\Delta T$, explicit covariance terms $2 s_i s_j u_{ij}$ or Monte Carlo sampling must replace simple quadrature. All software comparisons, hardware BOM budgets, and uncertainty models in this personal hobby and learning open-source STEM module are strictly `synthetic-original` AI-assisted educational exercises (`maturity: partial`, `review: unreviewed`, `mode: formative-only`) conferring **no procurement or financial investment advice, no software vendor endorsement, no Professional Engineer (PE) design stamp, no ASME/nuclear/aerospace qualification, no university academic credit, and no HR credentialing**.
