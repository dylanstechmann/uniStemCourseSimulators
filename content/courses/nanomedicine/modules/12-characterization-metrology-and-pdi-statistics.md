# Module 12: Colloidal Metrology Foundations — Intensity- vs Number-Weighted DLS, Cumulant PDI & Mass-Balance Closure

**Scope notice:** This module develops mathematical signal-weighting and mass-balance reconciliation for synthetic characterization outputs. It supplies no instrument operating instructions, laser alignment steps, or GMP release criteria.

## Learning objectives

1. Explain why dynamic light scattering (DLS) raw intensity weighting scales as d⁶ in the Rayleigh regime and causes trace large aggregates to dominate z-average hydrodynamic diameter.
2. Compute cumulant polydispersity index (PDI) from variance and mean decay rate and distinguish narrow monodisperse populations from bimodal mixtures.
3. Reconcile analytical drug encapsulation recovery across retained, filtrate, and unaccounted fractions without coercing missing zeta records to zero.

## Intensity-weighted versus number-weighted size distributions

Dynamic light scattering measures temporal autocorrelation of scattered light intensity to extract a translational diffusion coefficient D, which is converted to an apparent hydrodynamic diameter d_h = 2 R_h via Stokes–Einstein:

d_h = k_B T / (3 π η D).

In the Rayleigh scattering limit (d ≪ λ_laser, valid roughly for sub-100 nm particles at 633 nm), scattering intensity per particle scales with the sixth power of diameter:

I_i ∝ N_i d_i⁶.

Suppose a synthetic suspension contains 99.9% by number of 60 nm nanoparticles (N_1 = 999, d_1 = 60 nm) and just 0.1% by number of 300 nm aggregates (N_2 = 1, d_2 = 300 nm). Let us compute their relative scattering contributions:
- Small population: N_1 d_1⁶ = 999 × (60)⁶ = 999 × 4.6656 × 10¹⁰ = 4.661 × 10¹³ nm⁶.
- Aggregate population: N_2 d_2⁶ = 1 × (300)⁶ = 1 × 7.290 × 10¹⁴ = 7.290 × 10¹⁴ nm⁶.

Although aggregates are only 0.1% of particle count, they generate 7.290 / (0.4661 + 7.290) = 94.0% of total scattered light! Consequently, intensity-weighted z-average diameter d_z shifts sharply upward above the number-weighted mean d_num, whereas number-weighted conversion relies on model inversions sensitive to noise and optical assumptions.

## Cumulant polydispersity index (PDI)

Method-of-cumulants analysis expands the log electric-field correlation function around a mean decay rate Γ̄ = q² D̄ and second cumulant μ_2 (variance of Γ):

PDI = μ_2 / Γ̄² ≈ (σ_D / D̄)².

For a Gaussian size spread of standard deviation σ_d around mean d_z, PDI ≈ (σ_d / d_z)² (up to shape factors). A truly narrow unimodal synthetic batch typically exhibits PDI ≤ 0.10 (σ/d ≤ 0.32), moderate dispersion falls near 0.10–0.20, and PDI > 0.30 signals broad polydispersity or bimodal aggregation where a single z-average diameter ceases to represent a single particle size.

## Encapsulation mass-balance closure and missing data discipline

When quantifying nanocarrier loading by separating unencapsulated drug (filtrate) from encapsulated drug (retentate), complete mass accounting requires:

EE (%) = (m_encap / m_feed) × 100%,
D/L = m_encap / m_lipid,
MBR (%) = [ (m_encap + m_free) / m_feed ] × 100%,
m_loss = m_feed − (m_encap + m_free).

If MBR falls far below 90–95% (e.g., 70%), drug may have adsorbed to filtration membranes, precipitated, or degraded; claiming accurate D/L or EE without reporting m_loss conceals analytical failure. Similarly, if an electrophoresis cell fails validation and leaves ζ blank, the missing value must be recorded as `unknown`—never filled with `0.0 mV`, which falsely implies a neutral particle!

## Common mistakes

- Reporting intensity-weighted d_z as if it were the number-average particle diameter in bimodal suspensions.
- Interpreting PDI = 0.42 as a minor random error around a single mean radius rather than bimodal contamination.
- Replacing a blank or unvalidated zeta potential field with 0 mV in summary tables.

## Comparator link

Compare nanoscale characterization concepts with [MIT OCW 2.674 — Micro/Nano Engineering Laboratory](https://ocw.mit.edu/courses/2-674-micro-nano-engineering-laboratory-spring-2016/).
