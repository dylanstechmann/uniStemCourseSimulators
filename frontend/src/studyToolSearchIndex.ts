import type { StudyToolId } from "./studyToolCatalog";

export const STUDY_TOOL_EQUATIONS: Record<StudyToolId, string> = {
  dilution: "C₁V₁ = C₂V₂; V₁ = C₂V₂/C₁",
  buffer: "pH = pKa + log₁₀([base]/[acid])",
  enzyme: "v = Vmax[S]/(Km + [S])",
  rc: "τ = RC; charging V/Vstep = 1 − exp(−t/τ); discharge V/V₀ = exp(−t/τ); E/E₀ = (V/V₀)²",
  diffusion: "tscale = L²/D; ⟨r²⟩ = 2dDt",
  ohm: "I = V/R; P = VI",
  "crystal-diffraction":
    "dₕₖₗ = a/√(h² + k² + l²); 2d sin(θ) = λ; 2θ = 2asin[λ/(2d)]",
  "stream-balance":
    "A in = FzA; B formed = X(A in); A out = A in − B formed; B product = R(B formed)",
  "tolerance-stack":
    "Nominal total = Σxᵢ; worst-case tolerance = Σtᵢ; conditional RSS = √(Σtᵢ²)",
  "process-capability":
    "Cp = (USL − LSL)/(6s); Cpk = min(USL − mean, mean − LSL)/(3s)",
  "habitat-ledger":
    "DLI = PPFD × hours × 3600/10⁶; energy = power × hours/1000; makeup = demand − recovered",
  "habitat-outage":
    "Demand = load × time. Delivered energy = min(usable energy, load × time, power limit × time).",
  "workspace-overlap":
    "Overlap = max(0, min(end A, end B) − max(start A, start B)).",
  "water-storage-interval":
    "Available = opening stock + local supply + recovered supply. Delivered = min(available, demand).",
  "storage-vs-generation-dispatch":
    "Carry = min(cap, max(0, open + gen1 − load1)); spill1 = max(0, open + gen1 − load1 − cap); overlap = max(0, min(endA, endB) − max(startA, startB)).",
  "wlc-polymer-force":
    "F = (kBT/Lp)[1/(4(1 − z/Lc)²) − 1/4 + z/Lc]; keff = 3kBT/(2LpLc); b = 2Lp",
  "nernst-ghk-membrane":
    "E_ion = (RT/F) ln([ion]_o/[ion]_i); V_m = (RT/F) ln(([K⁺]_o + (P_Na/P_K)[Na⁺]_o)/([K⁺]_i + (P_Na/P_K)[Na⁺]_i))",
  "dlvo-colloid-stability":
    "κ⁻¹ = 0.304/√I (nm); U_vdW = −A_H R/(12 h); U_el = 2πε₀ε_r R ψ₀² exp(−κh)",
  "scaffold-porosity-modulus":
    "E₀ = E_s(1 − φ)²; E_scaf(t) = E₀ exp(−k_d t); E_total = E_scaf(t) + E_tissue; v_D = k₀ ΔP/(μ L)",
  "reactor-six-factor":
    "k∞ = η f p ε; keff = k∞ P_F P_T; ρ = (keff − 1)/keff; ρ($) = ρ/βeff",
  "gamma-shielding-attenuation":
    "I_uncoll = I₀ exp(−μx); I_buildup = B I₀ exp(−μx); HVL = ln(2)/μ; TVL = ln(10)/μ",
  "carnot-rankine-cycle":
    "η_Carnot = 1 − T_C/T_H; η_actual = f_rev η_Carnot; Ẇ_net = η_actual Q̇_H; Ṡ_gen = Q̇_C/T_C − Q̇_H/T_H",
  "pipe-reynolds-darcy":
    "Re = ρvD/μ; ΔP = f_D(L/D)(ρv²/2); Q = (πD²/4)v; Pe = vD/D_m",
  "beam-bending-deflection":
    "I = bh³/12; σ_max = M_max(h/2)/I; simply supported: M = PL/4, δ = PL³/(48EI); cantilever: M = PL, δ = PL³/(3EI)",
  "second-order-control-response":
    "G(s) = ωn²/(s² + 2ζωns + ωn²); ωd = ωn√(1 − ζ²); %OS = 100 exp(−πζ/√(1 − ζ²)); ts ≈ 4/(ζωn)",
  "adc-quantization-nyquist":
    "Δ = V_FS/2^N; v_q,rms = Δ/√12; SQNR = 6.0206N + 1.7609 dB; t_1/2LSB = τ(N + 1)ln(2)",
  "dose-response-hill-binding":
    "θ = [L]^n / (Kd^n + [L]^n); pKd = −log₁₀(Kd in M); EC90/EC10 = 81^(1/n)",
  "cell-population-doublings-passage":
    "ΔPDL = log₂(Nf/N₀); μ = ln(Nf/N₀)/Δt; td = ln(2)/μ; split = Nf/Nseed",
  "hardy-weinberg-chi-square":
    "p = (2nAA + nAa)/(2N); q = 1 − p; E = (Np², 2Npq, Nq²); χ² = Σ(O − E)²/E",
  "beer-lambert-lod-calibration":
    "A = ε b c; T = 10^(−A) × 100%; LOD = 3.3 σ_blank / m; LOQ = 10 σ_blank / m",
  "arrhenius-eyring-kinetics":
    "k₂/k₁ = exp[−(Ea/R)(1/T₂ − 1/T₁)]; t₁/₂ = ln(2)/k₂; Q₁₀ = exp[(Ea/R)(10/(T₁(T₁+10)))]",
  "rlc-impedance-resonance":
    "f₀ = 1/(2π√(LC)); |Z| = √(R² + (ωL − 1/(ωC))²); Q = (1/R)√(L/C); BW = f₀/Q",
  "opamp-gain-gbw-margin":
    "1/β = 1 + Rf/Rin; f_−3dB = GBW/(1 + Rf/Rin); f_FP = SR/(2π Vpk)",
  "digital-logic-timing-power":
    "Tmin = tcq + tcomb,max + tsetup; Hold slack = tcq + tcomb,min − thold; Pdyn = α C VDD² f",
  "projectile-harmonic-dynamics":
    "ωn = √(k/m); T₀ = 2π/ωn; cc = 2√(km); ζ = c/cc; E₀ = ½kx₀²",
  "matrix-2x2-eigen-condition":
    "tr(A) = a + d; det(A) = ad − bc; λ = (tr ± √(tr² − 4det))/2; κ₂(A) = σmax/σmin",
  "numerical-ode-stability-error":
    "y_exact = y₀e^(−λNh); y_FE = y₀(1 − hλ)^N; FE stable iff hλ ≤ 2",
  "sample-size-confidence-interval":
    "SE = s/√n; HW95 = 1.96 SE; d = Δ/s; n/arm ≈ ⌈2(1.96 + 0.8416)²/d²⌉",
  "exponential-logistic-growth":
    "N_exp(t) = N₀e^(rt); N_log(t) = K/[1 + ((K − N₀)/N₀)e^(−rt)]; td = ln(2)/r",
  "bolt-preload-shaft-torsion":
    "J = πd⁴/32; τmax = Td/(2J); θ = TL/(GJ); σvM = √(σa² + 3τmax²)",
  "bioethics-dp-fdr-budget":
    "ε_tot = k ε_q; P_max = e^(ε_tot)/(1 + e^(ε_tot)); PPV = π(1−β) / [π(1−β) + (1−π)α]",
  "biosafety-ach-bigelow-clearance":
    "C(t)/C₀ = exp(−ACH·t/60); t_99 = 60 ln(100)/ACH; log₁₀(N/N₀) = −t_hold/D",
  "bateman-decay-counting":
    "A₁ = A₀e^(−λ₁t); A₂ = A₀λ₂(e^(−λ₁t) − e^(−λ₂t))/(λ₂ − λ₁); N = ε∫(A₁ + A₂)dt",
  "one-group-inhour-prompt-jump":
    "Λω² + (λΛ + βeff − ρ)ω − ρλ = 0; PJ = βeff/(βeff − ρ); ρ($) = ρ/βeff",
  "counting-statistics-mda":
    "mi = Ni/ti; ri = mi/(1 − miτ); r = rg − rb; σr = √(Ng/tg² + Nb/tb²); μb = rb tg; V = μb(1 + tg/tb); Lc = 1.645√V; Ld = 2.71 + 3.29√V; MDA = Ld/(tgεPγ)",
  "dnbr-quality-margin":
    "xe = xin + Q/(ṁhfg); q″CHF = q″CHF,0(1 − cx xe)(G/Gref)^0.35/Ftong; DNBR = q″CHF/q″local",
  "natural-circulation-margin":
    "ṁ = (2ρ₀²βgQ̇Δz/(cpRloop))^(1/3); ΔT = Q̇/(ṁcp); Δpbuoy = ρ₀βgΔTΔz",
  "decay-heat-shutdown-budget":
    "Q(t) = Q₀ f₀ exp(−t/τ); E(t) = Q₀ f₀ τ(1 − exp(−t/τ)); tthr = τ ln(Q₀ f₀/Qthr)",
  "activation-saturation-activity":
    "R = Nσφ; Asat = R; A(tirr) = Asat(1 − e^(−λtirr)); Acool = A(tirr)e^(−λtcool); λ = ln2/T₁/₂",
  "fuel-pin-radial-conduction":
    "q''' = q′/(πR²); ΔT₀ = q′/(4πk); T(r) = Ts + q′(R² − r²)/(4πkR²); q″s = q′/(2πR)",
  "multilayer-shield-transmission":
    "τtot = Σ μᵢxᵢ; T = B exp(−Σ μᵢxᵢ); Iout = I₀B exp(−Σ μᵢxᵢ)",
  "qpcr-amplification-efficiency":
    "E = 10^(−1/m) − 1; N(Ct) = N₀(1 + E)^Ct; FC = (1 + E)^(−ΔΔCt)",
  "viral-vector-moi-poisson":
    "P(0) = e^(−MOI); P(≥1) = 1 − e^(−MOI); P(1) = MOI·e^(−MOI); P(≥2) = 1 − (1 + MOI)e^(−MOI); P(k) = MOI^k e^(−MOI)/k!",
  "nanocarrier-two-compartment-pk":
    "C₁(t) = A e^(−αt) + B e^(−βt); AUC₀→∞ = A/α + B/β; t₁/₂,β = ln(2)/β; RF = a N^(3/5); Brush ratio = RF/D",
  "planar-2link-kinematics-jacobian":
    "x = L₁cosθ₁ + L₂cos(θ₁+θ₂); y = L₁sinθ₁ + L₂sin(θ₁+θ₂); det(J) = L₁L₂sinθ₂; τ = JᵀF",
  "cache-amat-amdahl-roofline":
    "S(p) = 1/[(1 − f) + f/p]; AMAT = t_hit + m₁(t_L2 + m₂ t_mem); I* = P_peak/B_mem; P = min(P_peak, I·B_mem)",
  "lumped-biot-heat-exchanger":
    "Bi = h Lc / k; θ = exp(−Bi·Fo); ΔTlm = (ΔT₁ − ΔT₂)/ln(ΔT₁/ΔT₂); Q = U A ΔTlm",
  "euler-buckling-column-capacity":
    "rg = √(I/A); λ = KL/rg; Pcr = π²EI/(KL)²; σcr = Pcr/A; Pgov = min(Pcr, σy A)",
  "boltzmann-partition-quantum-well":
    "E₁ = h²/(8 mₑ L²); Eₙ = n² E₁; x = ΔE/(kBT); Z = 1 + g e^(−x); p₁ = g e^(−x)/Z; CV/kB = x² p₁(1 − p₁)",
  "optics-abbe-gaussian-snr":
    "dAbbe = λ/(2 NA); dRayleigh = 0.61 λ/NA; dz = 2 n λ/NA²; 1/si = 1/f − 1/so; M = −si/so; SNR = Ns/√(Ns + Nbg + σr²)",
  "microfluidic-poiseuille-peclet":
    "Rh = 12 μ L/(w h³); ΔP = Rh Q; U = Q/(w h); τw = 6 μ Q/(w h²); Re = ρ U Dh/μ; Pe = U w/D; Lmix = Pe·w",
  "bioinformatics-fba-hill-fdr":
    "θ = xⁿ/(Kⁿ + xⁿ); V = Vmax θ; s = n(1 − θ); log₂(EC₉₀/EC₁₀) = (log₂ 81)/n; E = (M·N)·2^(−S′); pBH = (k/m) α",
  "bayes-opt-gp-acquisition":
    "UCB = μ + κσ; z = (μ − fbest)/σ; F₁ = 2PR/(P + R); Dice = 2J/(1 + J); sridge = 1/(1 + λ/s²)",
  "electrochem-nernst-butler-volmer":
    "E_oc = E° − (RT/(nF)) ln Q_rxn; η_tot = I(R_s + R_ct); V_d = E_oc − η_tot; P_d = V_d I; η_E = η_c (V_d / V_c); P_Ω = I² R_s",
  "manufacturing-taylor-mrr-abbe":
    "T_life = (C/V)^(1/n); MRR = d·w·v_f / 1000; R_a = 1000·f_rev²/(32 r_nose); e_Abbe = 10⁻³ L_abbe θ; e_th = 10⁻³ L_abbe α ΔT; e_tot = e_Abbe + e_th",
  "synbio-rbs-toggle-burden":
    "Y_unburdened = V_max [f_leak + (1 − f_leak)/(1 + (R/K)ⁿ)]; FC = V_max / Y_unburdened; g_eff = g_0/(1 + b_load); Y_eff = Y_unburdened/(1 + b_load); Δg = 100·b_load/(1 + b_load)",
  "hvac-cleanroom-ach-psychrometrics":
    "k_eff = ACH·(η_hepa/100); C(t)/C₀ = 100·exp(−k_eff·t/60); t_99 = 60 ln(100)/k_eff; Q_cond = U·A_env·ΔT/1000; Q_vent_net = (1 − ε_erv/100)·ρ c_p Q_vent ΔT; Q_saved = (ε_erv/100)·ρ c_p Q_vent ΔT",
  "semiconductor-pn-mosfet-lithography":
    "V_ov = max(0, V_GS − V_th); I_D = ½ k_n V_ov²; g_m = k_n V_ov; R = k₁ λ / NA; DOF = k₂ λ / NA² (k₂ = 0.5)",
  "protein-folding-spr-library":
    "T_K = T + 273.15; T_m,K = T_m + 273.15; ΔG_fold(T) = −ΔH_m (1 − T_K / T_m,K); f_fold = 100 / (1 + exp(ΔG_fold / (R T_K))); K_D = (k_off / k_on) × 10⁹; θ = 100 [L] / (K_D + [L]); P_cov = 100 (1 − exp(−N / L))",
  "vision-stereo-depth-ransac":
    "B = B_mm / 1000; d = f B / z; δz = 1000 z² δd / (f B); Δx = 1000 z / f; k = ⌈ln(1 − p) / ln(1 − wˢ)⌉ (k = 1 if w = 1)",
  "water-ro-osmotic-uv-disinfection":
    "Π_wall = CP·Π_feed; NDP = max(0, ΔP − Π_wall); J_w = A_w·NDP; log₁₀(N₀/N) = k_UV F / ln(10); S = 100 exp(−k_UV F); R_UV = 100 (1 − exp(−k_UV F))",
  "imaging-ct-mri-ultrasound-snr":
    "HU = 1000(μ_t − μ_w)/μ_w; I/I₀ = exp(−μ_t L); E₁ = exp(−TR/T₁); α_E = arccos(E₁); S/M₀ = (1 − E₁) sin(α)/(1 − E₁ cos(α)); R = ((Z₂ − Z₁)/(Z₂ + Z₁))²; T = 1 − R",
  "power-buck-mosfet-bldc-drive":
    "D = V_out / V_in; ΔI_L = V_out(1 − D)/(L f_sw); I_margin = I_out − ΔI_L/2; P_cond = D I_out² R_DS(on); P_sw = (1/2) V_in I_out t_sw f_sw; T_J = T_amb + (P_cond + P_sw) R_θJA",
  "catalysis-thiele-effectiveness-breakthrough":
    "φ = R√(k/D_eff); η = (3/φ²)(φ coth φ − 1); Φ_WP = r_obs R²/(D_eff C_s); t_void = L/u; t_st = (L/u)(1 + β)",
  "epigenetics-methylation-gompertz-clock":
    "β_bulk = f₁ β₁ + (1 − f₁) β₂; Δβ = β_bulk − β₁; β(n) = β₀ p_mⁿ; MRDT = ln(2)/γ",
  "cryo-vitrification-warming-osmotic":
    "V/V₀ = V_b + (1 − V_b)(M₀/M); S_c = B_c/CCR; B_w = 60 q_v/(ρ c_p); S_w = B_w/CWR; ΔT_rad = q_v R²/(6 k)",
  "mass-spec-quadrupole-tof-resolution":
    "t = L√(m/(2 z e V)); q = 4 z e V_rf/(m r₀² Ω²); R = m/Δm; δ_ppm = 10⁶(m_obs − m_true)/m_true",
  "control-lqr-kalman-mpc-horizon":
    "S = Q + a²S − a²b²S²/(R + b²S); K = a b S/(R + b²S); a_cl = a − bK; L = c P⁻/(c²P⁻ + V); P⁺ = (1 − L c)P⁻",
  "plasma-lawson-vacuum-conductance":
    "λ_D = √(ε₀ k_B T_e/(n_e e²)); n T τ_E vs 3.0×10²¹ keV·s/m³; S_eff = S_p C/(S_p + C); P(t) = P_∞ + (P₀ − P_∞)exp(−(S_eff/V)t)",
  "neuro-hodgkin-huxley-cable-length":
    "λ = √(r_m/r_i) = √(R_m d/(4 R_i)); τ_m = R_m C_m; V(x)/V₀ = exp(−x/λ); v_u = k_u√d; v_m = k_m d",
  "algo-complexity-amdahl-roofline-queue":
    "S(p) = 1/((1 − f) + f/p); P(I) = min(P_peak, I·B_mem); ρ = λ/μ < 1; W = 1/(μ − λ); W_q = ρ/(μ − λ); L = ρ/(1 − ρ)",
  "rf-smith-vswr-friis-link-budget":
    "|Γ| = |(Z_L − Z₀)/(Z_L + Z₀)|; VSWR = (1 + |Γ|)/(1 − |Γ|); RL = −20 log₁₀|Γ|; η_tx = (1 − |Γ|²)×100%; F_tot = F₁ + (F₂ − 1)/G₁",
  "fea-cfd-mesh-gci-cfl-peclet":
    "e₂₁ = |(φ₁ − φ₂)/φ₁|; GCI₂₁ = F_s e₂₁/(r^p − 1)×100%; φ_ext = φ₁ + (φ₁ − φ₂)/(r^p − 1); CFL = u Δt/Δx; Pe_c = u Δx/α",
  "pkpd-two-compartment-emax":
    "k₁₀ = CL/V₁; k₁₂ = Q/V₁; k₂₁ = Q/V₂; α,β = ((k₁₀+k₁₂+k₂₁) ± √Δ)/2; C₁(t) = Ae^(−αt) + Be^(−βt); V_ss = V₁ + V₂; AUC₀→∞ = D/CL; t₁/₂,β = ln(2)/β; E(t) = E_max C₁(t)ⁿ/(EC₅₀ⁿ + C₁(t)ⁿ)",
  "flow-cytometry-compensation-poisson":
    "SI = (MFI₊ − MFI₋)/(2 rSD); I₂,comp = I₂ − s₁₂ I₁; P(0) = e^(−λ); P(1) = λe^(−λ); P(≥2) = 1 − (1 + λ)e^(−λ); P(≥2|≥1) = P(≥2)/(1 − e^(−λ))",
  "rtos-rms-edf-schedulability-jitter":
    "U = Σ(Cᵢ/Tᵢ); U_LL(n) = n(2^(1/n) − 1); EDF margin = 1 − U; R₁ = C₁ + B₁; R₂ = C₂ + ⌈R₂/T₁⌉C₁; t_overrun = N_buf/(λ_burst − μ_drain)",
  "uncertainty-propagation-sigfigs":
    "q = Aⁿ Bᵐ; u_q/q = √[(n u_A/A)² + (m u_B/B)²]; u_q = |q| u_q/q; U = k u_q; share_i = (n_i u_i/x_i)²/Σ",
  "bioreactor-kla-otr":
    "kLa = C (P/V)^α v_s^β; OTR = 3600 kLa (C* − C_L); OUR = q_O2 X; X_max = OTR/q_O2; (P/V)_crit = [OUR/(3600 (C* − C_L) C v_s^β)]^(1/α)",
  "servo-actuator-torque-inertia":
    "J_ref = J_L/N²; ratio = J_ref/J_m; N_opt = √(J_L/J_m); T_acc = (J_L α + T_L)/(N η); T_dec = (T_L − J_L α)/(N η); T_rms = √(Σ Tᵢ²tᵢ/Σ tᵢ)",
  "pv-array-battery-autonomy":
    "E_day = P_kWp H_psh η_d; balance = E_day − E_load; E_usable = C_batt DoD η_rt; autonomy = E_usable/E_load; ARL = E_day/E_load; P_kWp,crit = E_load/(H_psh η_d)",
  "hydrogel-flory-rehner-bioink-shear":
    "Q_v = 1/v₂,s; ξ = v₂,s^(−1/3) l √(2 C_n M_c/M_r); C_d = max(0, D_p ln(E/E_c)); γ̇_w,app = 4Q/(πR³); γ̇_w = ((3n+1)/(4n))γ̇_w,app; τ_w = K γ̇_wⁿ; v_mean = Q/(πR²)",
};
