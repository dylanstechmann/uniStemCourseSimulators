# Capstone Worked Example (Separate from Learner Guide)

This worked example uses only the synthetic CSVs in the package. It demonstrates each arithmetic link so learners can check their own pipeline. It is not a template for a real facility and does not establish safety, licensing, waste classification, calibration traceability, or thermal-hydraulic margin.

## Screening definitions

The synthetic screens are: net count rate $n\ge0.80$ cps; inferred activity $A\le10.0$ Bq; two-layer transmission $T\le0.60$; centerline temperature $T_{\text{cl}}\le900$ °C; decay-heat proxy $P_{\text{proxy}}\le4.0$ W; and fuel-cycle mass-balance closure within $10^{-9}$ kg. The activity is inferred from $A=n/(\varepsilon P_\gamma T)$, not from the net rate alone. The transmission is $T=B_1e^{-\mu_1x_1}B_2e^{-\mu_2x_2}$. The centerline temperature uses the four series rises in the guide. All inputs are labeled `synthetic-original`.

## Rehearsal candidate R1

- Gross 1200 counts in 600 s and background 600 counts in 600 s give $m_g=2.0$ cps, $m_b=1.0$ cps, and $n=1.0$ cps. The net-rate screen passes.
- With efficiency 0.35, emission probability 0.85, and $T=1.05e^{-0.20\times2}\times1.02e^{-0.25\times1}=0.559111$, the activity is $A=1.0/(0.35\times0.85\times0.559111)=6.0119$ Bq. The activity screen passes.
- The transmission is 0.559111, below the 0.60 screen.
- The thermal rises at $q'=16$ kW/m are 17.87 K (film), 19.59 K (clad), 103.52 K (gap), and 363.78 K (fuel), for a centerline of 794.75 °C. The thermal screen passes.
- The decay-heat proxy is $10^{12}\times6.0119\times1.25\times1.0\times1.602\times10^{-13}=1.2040$ W. The heat screen passes.

R1 satisfies the audit screens under the stated model.

## Rehearsal candidate R2

- Gross 900 counts in 600 s and background 600 counts in 600 s give $n=0.5$ cps. The rate screen fails.
- The transmission with 1 cm of each layer is $1.05e^{-0.20}\times1.02e^{-0.25}=0.682900$. The transmission screen fails.
- The activity is $0.5/(0.35\times0.85\times0.682900)=2.4611$ Bq, so the activity screen passes.
- The thermal rises at $q'=22$ kW/m scale the 16 kW/m rises by $22/16$: 24.57 K, 26.93 K, 142.33 K, and 500.20 K. The centerline is 984.04 °C, so the thermal screen fails.
- The decay-heat proxy is 0.4929 W, so the heat screen passes.

R2 fails the rate, transmission, and thermal screens while passing activity and heat. The memo must report this per-link pattern instead of a single score.

## Candidate dataset summary

| Candidate | n (cps) | T | A (Bq) | Tc (°C) | P_proxy (W) | Screens failed |
|---|---:|---:|---:|---:|---:|---|
| P1 | 1.2000 | 0.5591 | 7.2143 | 763.21 | 1.4448 | none |
| P2 | 2.0000 | 0.5591 | 12.0239 | 763.21 | 2.4080 | activity |
| P3 | 1.0000 | 0.6829 | 4.9222 | 920.94 | 0.9858 | transmission, thermal |
| P4 | -0.1667 | 0.5591 | n/a | 794.75 | n/a | rate (negative net) |

P4 has a negative net rate, so the activity and heat proxy are undefined. It is not correct to report a negative activity or to take an absolute value.

## Fuel-cycle mass balance

For FC1, feed 1000 kg at 0.0071, product 0.045, and tails 0.0025 give

$$P=1000\frac{0.0071-0.0025}{0.045-0.0025}=108.2353\ \text{kg},$$

and $W=891.7647$ kg. The closure is zero. The burnup energy is $30\times30000=900000$ MWd. The discharge activity is $2.5\times10^9\times30000=7.5\times10^{13}$ Bq, and after 30 days with a 30-day half-life it is $3.75\times10^{13}$ Bq. The decay-heat proxy at 0.8 MeV is 4.8065 W.

For FC3, the discharge-day row has 700000 MWd, $5.6\times10^{13}$ Bq, and a 1.0 MeV proxy of 8.9722 W. The proxy is larger because the cooling time is zero and the decay energy is higher. The number is a synthetic screening value, not a waste-classification result.

## Uncertainty and identifiability notes

The activity chain has four multiplicative factors. For P1, counting contributes $0.05/1.2=4.17\%$, efficiency 2%, emission probability 0.5%, and transmission 3%. The combined relative uncertainty is $\sqrt{4.17^2+2^2+0.5^2+3^2}=5.5327\%$, or 0.399 Bq. The activity screen margin is $10-7.2143=2.78567$ Bq, which is $2.78567/0.39915=6.979$ combined standard uncertainties. The pass is robust to the declared inputs, but it still depends on the model assumptions.

P2 fails activity with a margin of 2.0239 Bq. The failure is robust to small counting changes but not to a large efficiency error. P3 passes activity but fails transmission and thermal screens. Its thermal margin is $-20.94$ K, so no small re-rounding will turn it into a pass.

One count rate and one transmission cannot identify activity, efficiency, attenuation, and buildup separately. A calibrated source in the same geometry separates activity from efficiency. A second shield thickness separates attenuation from buildup. A gap-conductance measurement or a fuel-temperature measurement separates the thermal resistances. The heat proxy includes an arbitrary scale, so it adds only model-dependent information.

The worked example is synthetic-original and formative only. Passing these screens is not a radiation-safety, licensing, waste-classification, calibration-traceability, or human-dose compliance determination.
