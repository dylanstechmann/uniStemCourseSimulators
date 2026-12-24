# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only synthetic data from `assignments/capstone-rehearsal.csv`. It demonstrates each arithmetic link so learners can check their own pipeline. It is not a template for a real facility and does not establish safety, licensing, traceability or thermal-hydraulic margin.

## Screening definitions

The five synthetic screens are: dead-time-corrected net rate $n \ge 0.50$ cps; efficiency-corrected activity $A \le 8.0$ Bq; broad-beam shield transmission $T_B = B e^{-\mu x} \le 0.25$; Currie MDA $\le 3.0$ Bq with $V=\mu_b(1+t_g/t_b)$, $L_c=1.645\sqrt{V}$, $L_d = 2.71 + 3.29\sqrt{V}$ and $\mathrm{MDA} = L_d/(t_g \varepsilon P_\gamma)$; and decay-heat proxy $P_{\mathrm{proxy}} = S A E_\gamma N_\gamma \times 1.602\times 10^{-13}$ W with arbitrary scale $S = 1.0\times 10^{12}$, capped at 4.0 W. All inputs are labeled `synthetic-original`. Dead time is applied separately to the observed gross and background rates before subtraction: $r_i=m_i/(1-m_i\tau)$ and $n=r_g-r_b$.

## Rehearsal candidate R_DET_1

- Gross 1500 counts in 600 s ($m_g = 2.5$ cps) and background 600 counts in 600 s ($m_b = 1.0$ cps) give $r = 1.500$ cps with $\sigma_r = \sqrt{1500/600^2 + 600/600^2} = 0.0764$ cps.
- With $\tau = 20\,\mu$s, $m_g\tau = 5.0\times 10^{-5} < 1$ and $m_b\tau = 2.0\times 10^{-5} < 1$. The corrected rates are $r_g = 2.500125$ cps and $r_b = 1.000020$ cps, so the corrected net rate is $n = 1.500105$ cps (pass, $\ge 0.50$).
- Activity $A = n/(\varepsilon P_\gamma) = 1.500105/(0.25\times 0.85) = 7.05932$ Bq (pass, $\le 8.0$).
- Broad-beam transmission $T_B = 1.15\,e^{-0.196\times 8.0} = 0.2397$ (pass, $\le 0.25$).
- Blank expectation for the 600 s gross count is $\mu_b = 1.000020\times 600 = 600.012$; $V = 600.012(1+1) = 1200.024$; $L_d = 116.68$ counts and $\mathrm{MDA} = 0.91513$ Bq (pass, $\le 3.0$). The activity 7.059 Bq exceeds this MDA.
- Decay-heat proxy $P_{\mathrm{proxy}} = 1.0\times 10^{12} \times 7.05932 \times 1.332 \times 1 \times 1.602\times 10^{-13} = 1.5065$ W (pass, $\le 4.0$).

R_DET_1 satisfies all five synthetic algebraic screens.

## Rehearsal candidate R_DET_2

- Gross 2100/600 s ($m_g = 3.5$ cps) minus background 2000/600 s ($m_b = 3.3333$ cps) gives $r = 0.1667$ cps ($\sigma_r = 0.1067$ cps). Correcting both rates with 60 $\mu$s gives $r_g = 3.500735$ cps and $r_b = 3.334000$ cps, so the corrected net rate is $n = 0.166735$ cps, which fails the 0.50 cps screen.
- Activity $A = 0.166735/(0.08\times 0.50) = 4.16838$ Bq (pass, $\le 8.0$).
- Broad-beam transmission $T_B = 1.10\,e^{-0.196\times 2.0} = 0.7433$ (fails, $> 0.25$).
- Blank expectation $\mu_b = 3.334000\times 600 = 2000.4$ gives $V = 4000.8$; $L_d = 210.79$ counts and $\mathrm{MDA} = 8.7837$ Bq (fails, $> 3.0$). The activity 4.168 Bq is below this MDA, so it would be reported as an upper bound rather than a detection.
- Decay-heat proxy $P_{\mathrm{proxy}} = 0.8895$ W (pass, $\le 4.0$).

R_DET_2 fails the rate, transmission and MDA screens while passing activity and heat. The audit reports this per-link pattern instead of a single aggregate score.

## Candidate dataset summary

| Candidate | r (cps) | n (cps) | A (Bq) | T_B | Ld (counts) | MDA (Bq) | P_proxy (W) | Screens failed |
|---|---|---|---|---|---|---|---|---|
| P_DET_1 | 2.0000 | 2.0002 | 9.4125 | 0.3702 | 116.68 | 0.9151 | 2.0087 | activity, transmission |
| P_DET_2 | 0.6667 | 0.6667 | 2.4692 | 0.1409 | 106.75 | 0.6589 | 0.2619 | none |
| P_DET_3 | 6.1667 | 6.1702 | 73.4548 | 0.4298 | 83.30 | 1.6527 | 7.7909 | activity, transmission, heat |
| P_DET_4 | -0.3333 | -0.3334 | n/a (negative net) | 0.1885 | 163.89 | 1.7072 | n/a | negative-net, rate |

## Uncertainty and identifiability notes

The activity uncertainty combines counting uncertainty with the stated efficiency and emission-probability uncertainties. For R_DET_2 the MDA failure and the rate failure are robust to small counting changes because the margins are large. For a candidate near a threshold, a pass/fail decision should be tested against the dominant calibration uncertainty rather than reported as definite. One peak count rate and one transmission value cannot separate activity, efficiency, attenuation coefficient and buildup factor; the synthetic heat proxy includes an arbitrary scale S, so it adds only model-dependent information. Orthogonal probes are a calibrated source in the same geometry and transmission measurements at several thicknesses.

The worked example is synthetic-original and formative only. Passing these screens is not a radiation-safety, licensing, waste-classification, calibration-traceability or human-dose compliance determination.
