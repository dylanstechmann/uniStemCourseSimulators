# Cumulative Synthesis & Capstone Optical-Train Audit: Resolution, Bleed-Through & SNR Coupling

## Learning aims

Real scientific microscopes rarely fail because of one isolated equation; they fail at the **couplings** between optical resolution, pixel magnification, filter-cube throughput, spectral bleed-through, and camera noise. Doubling magnification to oversample the PSF cuts incident photons per pixel by $4\times$; narrowing an emission filter to slash bleed-through lowers transmittance $T_{\mathrm{filt}}$ and drops SNR; cranking excitation power to rescue SNR can push bright features past full-well saturation $N_{\mathrm{FW}}$. This synthesis lesson couples the entire photon-to-pixel chain and walks directly into the optional five-link synthetic capstone audit documented in `assignments/capstone-microscope-audit-guide.md`, `assignments/capstone-worked-example.md`, `assignments/capstone-rehearsal.csv`, and `assignments/capstone-candidates.csv`.

## The end-to-end synthetic fluorescence photon-to-SNR chain

Follow a single specimen resolution element illuminated with irradiance $I_{\mathrm{ex}}$ ($\text{W/cm}^2$) at wavelength $\lambda_{\mathrm{ex}}$ containing $N_{\mathrm{mol}}$ fluorophores of absorption cross section $\sigma$ ($\text{cm}^2$) and quantum yield $\Phi_F$ over integration time $t$:

1. **Emitted fluorescence photons (unsaturated regime):**
   $$N_{\mathrm{em}} = N_{\mathrm{mol}}\,\sigma\,\Phi_F\,\frac{I_{\mathrm{ex}}\lambda_{\mathrm{ex}}}{hc}\,t.$$
2. **Objective collection fraction:** Assuming isotropic emission in immersion index $n$, a circular objective of numerical aperture $\mathrm{NA} = n\sin\theta_{\max}$ collects the solid-angle fraction
   $$\eta_{\mathrm{coll}} = \frac{\Omega}{4\pi} = \frac{1 - \cos\theta_{\max}}{2} = \frac{1 - \sqrt{1 - (\mathrm{NA}/n)^2}}{2}.$$
   Notice the steep reward of high NA: raising $\mathrm{NA}$ from $0.40$ in air ($\eta_{\mathrm{coll}} = 4.17\%$) to $1.40$ in oil ($n = 1.515$, $\eta_{\mathrm{coll}} = 30.8\%$) boosts light collection by **$7.4\times$** in addition to improving lateral resolution by $3.5\times$!
3. **Optical relay & filter transmittance, detector QE, and pixel binning:** Multiplying collected photons arriving on one object-space pixel area ($\Phi_{\mathrm{pix}}$) by emission-filter/dichroic transmittance $T_{\mathrm{filt}}$ and camera quantum efficiency $\eta_{\mathrm{QE}}$ produces the detected signal photoelectrons:
   $$S = \Phi_{\mathrm{pix}}\,T_{\mathrm{filt}}\,\eta_{\mathrm{QE}}.$$
4. **Resolution, sampling, headroom, SNR, and spectral purity:** Together with Rayleigh resolution $d_R = 0.61\lambda / \mathrm{NA}$, object-space pixel pitch $p_{\mathrm{obj}} = 1000\,p_{\mathrm{cam}}/M$ vs. Abbe Nyquist pitch $p_{\mathrm{Nyq}} = \lambda/(4\,\mathrm{NA})$, full-well saturation fraction $f_{\mathrm{sat}} = (S + B)/N_{\mathrm{FW}}$, pixel SNR $\mathrm{SNR} = S / \sqrt{S + B + \sigma_r^2}$, and inter-channel bleed-through $\beta$, these five coupled links govern whether a candidate optical train is quantitatively defensible.

## Derivation: Coupled magnification–sampling–SNR trade-off and uncertainty propagation

Examine how total lateral magnification $M$ couples spatial sampling to pixel SNR for a fixed extended fluorescent surface emitting uniform radiance $L$ (giving total photons collected per unit specimen area $\mathcal{F}_A$):
- Object-space pixel pitch scales inversely with magnification: $p_{\mathrm{obj}} = p_{\mathrm{cam}} / M$, so Nyquist sampling requires $M \ge M_{\mathrm{Nyq}} = 4\,\mathrm{NA}\,p_{\mathrm{cam}} / \lambda$.
- Object area projected onto one pixel scales as $p_{\mathrm{obj}}^2 = p_{\mathrm{cam}}^2 / M^2$, so signal photoelectrons per pixel drop quadratically with magnification:
  $$S(M) = \mathcal{F}_A\,\frac{p_{\mathrm{cam}}^2}{M^2}\,T_{\mathrm{filt}}\,\eta_{\mathrm{QE}} \propto M^{-2}.$$
- Consequently, in the shot-noise-limited regime ($\mathrm{SNR} \approx \sqrt{S}$), pixel SNR falls linearly as $1/M$; in the read-noise-limited regime ($\mathrm{SNR} \approx S / \sigma_r$), pixel SNR plunges quadratically as **$1/M^2$**!

Over-magnifying a microscope $2\times$ past Nyquist ($r_N = 0.50$ instead of $1.00$) extracts **zero** additional optical spatial frequencies above $f_c = 2\,\mathrm{NA}/\lambda$ while slashing per-pixel photon counts by $4\times$ and cutting read-limited SNR by $4\times$. Conversely, under-magnifying ($r_N > 1.00$) boosts per-pixel photon counts and raw SNR while aliasing fine features! This fundamental tension explains why rehearsal candidate `R_OPT_2` achieves a higher single-pixel SNR ($28.95$) than `R_OPT_1` ($27.83$) despite failing both resolution and Nyquist sampling.

### Combined relative uncertainty budget

Suppose a quantitative fluorescence brightness metric depends on the multiplicative chain $Q = S / (T_{\mathrm{filt}}\,\eta_{\mathrm{QE}}\,M^{-2})$. For independent relative calibration uncertainties $u_{\mathrm{shot}}/S = 1/\mathrm{SNR}$, filter transmittance uncertainty $u_T/T_{\mathrm{filt}}$, quantum-efficiency uncertainty $u_\eta/\eta_{\mathrm{QE}}$, and excitation-power drift $u_P/P$, quadrature propagation yields

$$\frac{u_Q}{Q} = \sqrt{\left(\frac{1}{\mathrm{SNR}}\right)^2 + \left(\frac{u_T}{T_{\mathrm{filt}}}\right)^2 + \left(\frac{u_\eta}{\eta_{\mathrm{QE}}}\right)^2 + \left(\frac{u_P}{P}\right)^2}.$$

Once $\mathrm{SNR} \ge 30$ (counting uncertainty $\le 3.3\%$), lengthening exposure or brightening the lamp yields diminishing returns if excitation power drifts by $4\%$ or filter transmittance is uncertain to $3\%$: systematic calibration terms dominate the total budget.

## Fully worked example (Rehearsal & candidate optical-train coupling)

Verify the five-link capstone screens ($d_R \le 350\text{ nm}$, $r_N \le 1.00$, $f_{\mathrm{sat}} \le 0.80$ with clipping guard $f_{\mathrm{sat}} < 1.00$, $\mathrm{SNR} \ge 10.0$, $\beta \le 0.10$) on synthetic candidate `P_OPT_1` and clipped candidate `P_OPT_3` from `assignments/capstone-candidates.csv`:
- **`P_OPT_1`** ($\lambda = 520\text{ nm}$, $\mathrm{NA} = 1.30$, $p_{\mathrm{cam}} = 6.5\,\mu\text{m}$, $M = 100$, $\Phi_{\mathrm{pix}} = 1600$, $\eta_{\mathrm{QE}} = 0.88$, $T_{\mathrm{filt}} = 0.82$, $B = 35\text{ e}^-$, $\sigma_r = 1.8\text{ e}^-$, $\beta = 0.05$, $N_{\mathrm{FW}} = 30000\text{ e}^-$):
  $$d_R = \frac{0.61(520)}{1.30} = 244.00\text{ nm}\ (\text{pass}), \qquad p_{\mathrm{obj}} = \frac{6500}{100} = 65.00\text{ nm}, \quad p_{\mathrm{Nyq}} = \frac{520}{4(1.30)} = 100.00\text{ nm}, \quad r_N = 0.6500\ (\text{pass}),$$
  $$S = 1600(0.82)(0.88) = 1154.56\text{ e}^-, \qquad f_{\mathrm{sat}} = \frac{1154.56 + 35}{30000} = 0.0397\ (\text{pass}),$$
  $$\mathrm{SNR} = \frac{1154.56}{\sqrt{1154.56 + 35 + 1.8^2}} = \frac{1154.56}{\sqrt{1192.80}} = 33.43\ (\text{pass}), \qquad \beta = 0.05\ (\text{pass}).$$
  With an independent $3.0\%$ illumination-drift uncertainty and $2.5\%$ throughput-calibration uncertainty alongside $1/\mathrm{SNR} = 2.99\%$ photon noise, combined relative uncertainty is $\sqrt{2.99^2 + 3.00^2 + 2.50^2} = 4.92\%$.
- **`P_OPT_3`** ($\lambda = 520\text{ nm}$, $\mathrm{NA} = 1.40$, $M = 100$, $\Phi_{\mathrm{pix}} = 60000$, $\eta_{\mathrm{QE}} = 0.85$, $T_{\mathrm{filt}} = 0.80$, $B = 500\text{ e}^-$, $N_{\mathrm{FW}} = 30000\text{ e}^-$):
  Unclipped expected signal is $S = 60000(0.80)(0.85) = 40800\text{ e}^-$, so $f_{\mathrm{sat}} = (40800 + 500)/30000 = 1.3767 \ge 1.00$. The pixel clips hard at $30000\text{ e}^-$: both `clipped-saturation` and `snr` fail until exposure time or excitation power is attenuated by at least $2\times$.

## Regimes, identifiability preview, and scope boundary

Look closely at the scalar pixel signal $S = \Phi_{\mathrm{pix}}\,T_{\mathrm{filt}}\,\eta_{\mathrm{QE}}$: multiplying $\Phi_{\mathrm{pix}}$ by $1.25$ and dividing $\eta_{\mathrm{QE}}$ by $1.25$ leaves $S$, $f_{\mathrm{sat}}$, and $\mathrm{SNR}$ completely unchanged! A single brightness observation therefore cannot separate excitation/fluorophore flux from optical throughput and detector efficiency. Module 17 formalizes this degeneracy using sensitivity matrices and orthogonal experimental probes. Learners completing the optional capstone should consult `assignments/capstone-microscope-audit-guide.md`, cross-check their arithmetic against `assignments/capstone-worked-example.md`, and score their work with Case Studio milestones M1–M5 (`rubrics/case-studio.json`). All optical trains, thresholds, and budgets remain synthetic teaching models and confer no laser-operation authorization, clinical diagnostic clearance, or traceable calibration approval.
