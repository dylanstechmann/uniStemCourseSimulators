import { buildRegenerativeCurve } from "../studyToolCurves/regenerativeCurves";
import { parseValues, type StudyToolCurve } from "../studyToolCurves/shared";
import {
  assertFiniteStudyToolResult,
  hydrateCategoryTools,
  parseStudyToolInput,
  type StudyTool,
  type StudyToolCategoryModule,
  type StudyToolResult,
  type StudyToolSpec,
} from "./shared";

const categorySpecs: StudyToolSpec[] = [
  {
    id: "wlc-polymer-force",
    equationTex:
      "\\begin{gathered} F = \\frac{k_B T}{L_p}\\left[\\frac{1}{4(1 - z/L_c)^2} - \\frac{1}{4} + \\frac{z}{L_c}\\right] \\\\ k_{\\text{eff}} = \\frac{3 k_B T}{2 L_p L_c}, \\quad b = 2 L_p \\end{gathered}",
    assumptions:
      "Inextensible Marko–Siggia interpolation model requiring 0 ≤ z < Lc. Uses kB = 0.01380649 pN·nm/K. Excludes enthalpic backbone stretch, strand melting, salt-dependent electrostatic stiffening, and experimental force-spectroscopy calibration.",
    fields: [
      {
        id: "temperature",
        label: "Temperature T (K)",
        initial: "300",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1000,
      },
      {
        id: "persistenceLength",
        label: "Persistence length Lp (nm)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "contourLength",
        label: "Contour length Lc (nm)",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "extension",
        label: "End-to-end extension z (nm)",
        initial: "500",
        minimum: 0,
      },
    ],
  },
  {
    id: "nernst-ghk-membrane",
    equationTex:
      "\\begin{gathered} E_{\\text{ion}} = \\frac{RT}{F}\\ln\\!\\left(\\frac{[\\text{ion}]_o}{[\\text{ion}]_i}\\right) \\\\ V_m = \\frac{RT}{F}\\ln\\!\\left(\\frac{[\\mathrm{K}^+]_o + (P_{\\mathrm{Na}}/P_{\\mathrm{K}})[\\mathrm{Na}^+]_o}{[\\mathrm{K}^+]_i + (P_{\\mathrm{Na}}/P_{\\mathrm{K}})[\\mathrm{Na}^+]_i}\\right) \\end{gathered}",
    assumptions:
      "Monovalent constant-field teaching model for K⁺ and Na⁺ only; omits Cl⁻, divalent ions, electrogenic pump currents, and activity corrections. Synthetic biophysical calculation only — not clinical electrophysiology or drug dosing.",
    fields: [
      {
        id: "temperature",
        label: "Temperature T (K)",
        initial: "310.15",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 400,
      },
      {
        id: "kOut",
        label: "Extracellular [K⁺]o (mM)",
        initial: "5",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "kIn",
        label: "Intracellular [K⁺]i (mM)",
        initial: "140",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "naOut",
        label: "Extracellular [Na⁺]o (mM)",
        initial: "145",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "naIn",
        label: "Intracellular [Na⁺]i (mM)",
        initial: "12",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "pNaRatio",
        label: "Relative permeability PNa/PK",
        initial: "0.04",
        minimum: 0,
      },
    ],
  },
  {
    id: "dlvo-colloid-stability",
    equationTex:
      "\\begin{gathered} \\kappa^{-1} = \\frac{0.304}{\\sqrt{I}}\\;\\text{nm}, \\quad U_{\\text{vdW}} = -\\frac{A_H R}{12 h} \\\\ U_{\\text{el}} = 2\\pi\\varepsilon_0\\varepsilon_r R \\psi_0^2 e^{-\\kappa h} \\end{gathered}",
    assumptions:
      "Derjaguin and linear Debye–Hückel aqueous 298.15 K (εr = 78.4) teaching model for identical spheres with h ≪ R and moderate surface potential. Omits steric PEG brushes, hydration forces, multivalent counterions, and protein corona effects. Teaching model only — not formulation stability, therapeutic delivery, or human-dosing guidance.",
    fields: [
      {
        id: "radius",
        label: "Particle radius R (nm)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "separation",
        label: "Surface-to-surface separation h (nm)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "ionicStrength",
        label: "1:1 electrolyte ionic strength I (M)",
        initial: "0.01",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "zetaPotential",
        label: "Surface / zeta potential ψ₀ (mV)",
        initial: "-30",
        minimum: -200,
        maximum: 200,
      },
      {
        id: "hamaker",
        label: "Hamaker constant AH (×10⁻²⁰ J)",
        initial: "1",
        minimum: 0,
      },
    ],
  },
  {
    id: "scaffold-porosity-modulus",
    equationTex:
      "\\begin{gathered} E_0 = E_s(1 - \\phi)^2, \\quad E_{\\text{scaf}}(t) = E_0 e^{-k_d t} \\\\ E_{\\text{total}} = E_{\\text{scaf}}(t) + E_{\\text{tissue}}, \\quad v_D = \\frac{k_0 \\Delta P}{\\mu L} \\end{gathered}",
    assumptions:
      "Open-cell Gibson–Ashby bending scaling (prefactor 1), first-order bulk stiffness decay, Voigt parallel tissue sharing, and creeping-flow Darcy perfusion. Half-life is omitted when kd = 0. Synthetic teaching model only — not an implant specification, fabrication protocol, or clinical performance claim.",
    fields: [
      {
        id: "solidModulus",
        label: "Solid strut modulus Es (MPa)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "porosity",
        label: "Scaffold porosity φ (0 to <1)",
        initial: "0.8",
        minimum: 0,
        maximum: 0.999,
      },
      {
        id: "decayRate",
        label: "First-order degradation rate kd (1/day)",
        initial: "0.02",
        minimum: 0,
      },
      {
        id: "timeDays",
        label: "Elapsed degradation time t (days)",
        initial: "28",
        minimum: 0,
      },
      {
        id: "tissueModulus",
        label: "Ingrown tissue modulus Etissue (MPa)",
        initial: "1.5",
        minimum: 0,
      },
      {
        id: "permeability",
        label: "Darcy permeability k0 (×10⁻¹² m²)",
        initial: "5",
        minimum: 0,
      },
      {
        id: "pressureDrop",
        label: "Trans-scaffold pressure drop ΔP (Pa)",
        initial: "200",
        minimum: 0,
      },
      {
        id: "viscosity",
        label: "Fluid viscosity μ (mPa·s)",
        initial: "1",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "thickness",
        label: "Scaffold thickness L (mm)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
  },
  {
    id: "dose-response-hill-binding",
    equationTex:
      "\\begin{gathered} \\theta = \\frac{[L]^{n_H}}{K_d^{n_H} + [L]^{n_H}} \\\\ \\mathrm{p}K_d = -\\log_{10}(K_d\\;\\text{[M]}), \\quad \\frac{\\mathrm{EC}_{90}}{\\mathrm{EC}_{10}} = 81^{1/n_H} \\end{gathered}",
    assumptions:
      "Equilibrium reversible Hill–Langmuir receptor–ligand binding teaching model for synthetic in-vitro assays only. Excludes ligand depletion, receptor reserve, pharmacokinetics, toxicity, and human or clinical dosing.",
    fields: [
      {
        id: "ligand",
        label: "Ligand concentration [L] (nM)",
        initial: "100",
        minimum: 0,
      },
      {
        id: "kd",
        label: "Apparent dissociation constant Kd (nM)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "hillN",
        label: "Hill coefficient nH",
        initial: "1",
        minimum: 0.1,
        maximum: 10,
      },
      {
        id: "eMax",
        label: "Maximal synthetic assay response Emax (%)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1000,
      },
    ],
  },
  {
    id: "cell-population-doublings-passage",
    equationTex:
      "\\begin{gathered} \\Delta\\mathrm{PDL} = \\log_2\\!\\left(\\frac{N_f}{N_0}\\right), \\quad \\mu = \\frac{\\ln(N_f / N_0)}{\\Delta t} \\\\ t_d = \\frac{\\ln 2}{\\mu}, \\quad \\text{split} = \\frac{N_f}{N_{\\text{seed}}} \\end{gathered}",
    assumptions:
      "Balanced exponential growth accounting over one synthetic passage interval; ignores lag phase, contact inhibition, apoptosis, and viability loss. Doubling time is omitted when Nf ≤ N0. Teaching bookkeeping only — not a laboratory release record or cell-bank certification.",
    fields: [
      {
        id: "initialCells",
        label: "Initial seeded cells N0 (×10⁵)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "finalCells",
        label: "Harvested cells Nf (×10⁵)",
        initial: "16",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "elapsedHours",
        label: "Culture interval Δt (h)",
        initial: "72",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "priorPdl",
        label: "Prior cumulative PDL",
        initial: "10",
        minimum: 0,
      },
      {
        id: "targetSeed",
        label: "Next-passage target seed Nseed (×10⁵)",
        initial: "2",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
  },
  {
    id: "hardy-weinberg-chi-square",
    equationTex:
      "\\begin{gathered} p = \\frac{2 n_{AA} + n_{Aa}}{2N}, \\quad q = 1 - p \\\\ E = (N p^2,\\; 2 N p q,\\; N q^2), \\quad \\chi^2 = \\sum \\frac{(O - E)^2}{E} \\end{gathered}",
    assumptions:
      "Single biallelic autosomal locus with integer genotype counts summing to N > 0 under random mating without selection, drift, mutation, or migration. Pearson χ² (1 df) is omitted for monomorphic samples (p = 0 or 1); expected counts below 5 invalidate the asymptotic χ² approximation.",
    fields: [
      {
        id: "nAA",
        label: "Observed homozygotes nAA",
        initial: "45",
        minimum: 0,
      },
      {
        id: "nAa",
        label: "Observed heterozygotes nAa",
        initial: "40",
        minimum: 0,
      },
      {
        id: "naa",
        label: "Observed homozygotes naa",
        initial: "15",
        minimum: 0,
      },
    ],
  },
  {
    id: "qpcr-amplification-efficiency",
    equationTex:
      "\\begin{gathered} E = 10^{-1/m} - 1, \\quad N(C_t) = N_0 (1 + E)^{C_t} \\\\ \\mathrm{FC} = (1 + E)^{-\\Delta\\Delta C_t} \\end{gathered}",
    assumptions:
      "Idealized constant-efficiency exponential amplification regime before reagent depletion or plateau phase, assuming matched primer efficiencies for ΔΔCt relative expression across a standard-curve slope m ∈ [−4.5, −2.5] (100% efficiency corresponds to m ≈ −3.3219). Synthetic teaching model only — not clinical diagnostics, assay validation, or viral-load release testing.",
    fields: [
      {
        id: "slope",
        label: "Standard-curve slope m (Ct per log₁₀ copies)",
        initial: "-3.32",
        minimum: -4.5,
        maximum: -2.5,
      },
      {
        id: "initialCopies",
        label: "Initial template copies N₀",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "ct",
        label: "Evaluation cycle Ct",
        initial: "20",
        minimum: 0,
        maximum: 50,
      },
      {
        id: "deltaDeltaCt",
        label: "Relative ΔΔCt",
        initial: "-2.0",
        minimum: -40,
        maximum: 40,
      },
    ],
  },
  {
    id: "viral-vector-moi-poisson",
    equationTex:
      "\\begin{gathered} P(0) = e^{-\\mathrm{MOI}}, \\quad P(\\ge 1) = 1 - e^{-\\mathrm{MOI}}, \\quad P(1) = \\mathrm{MOI}\\,e^{-\\mathrm{MOI}} \\\\ P(\\ge 2) = 1 - (1 + \\mathrm{MOI})e^{-\\mathrm{MOI}}, \\quad P(k) = \\frac{\\mathrm{MOI}^k e^{-\\mathrm{MOI}}}{k!} \\end{gathered}",
    assumptions:
      "Synthetic Poisson teaching model assuming independent, well-mixed, equally susceptible cells without receptor saturation, superinfection exclusion, or vector cytotoxicity. Strictly non-clinical and non-operational — does not supply gene-therapy dosing, clinical vector copy-number release limits, or biosafety protocols.",
    fields: [
      {
        id: "moi",
        label: "Multiplicity of infection (MOI)",
        initial: "1.5",
        minimum: 0,
        maximum: 100,
      },
      {
        id: "cellCount",
        label: "Cell count Ncells",
        initial: "1e6",
        minimum: 1,
      },
      {
        id: "targetK",
        label: "Target copy threshold k (integer ≥ 1)",
        initial: "1",
        minimum: 1,
        maximum: 100,
      },
    ],
  },
  {
    id: "nanocarrier-two-compartment-pk",
    equationTex:
      "\\begin{gathered} C_1(t) = A e^{-\\alpha t} + B e^{-\\beta t}, \\quad \\mathrm{AUC}_{0\\to\\infty} = \\frac{A}{\\alpha} + \\frac{B}{\\beta}, \\quad t_{1/2,\\beta} = \\frac{\\ln 2}{\\beta} \\\\ R_F = a N^{3/5}, \\quad \\text{Brush ratio} = \\frac{R_F}{D} \\end{gathered}",
    assumptions:
      "Strictly synthetic teaching two-compartment mass-balance and Flory good-solvent polymer scaling model (RF = a N^(3/5); RF/D > 1 indicates the brush regime in Flory scaling). Omits nonlinear clearance, tissue biodistribution, and biological variability — NOT clinical pharmacokinetics, human dosing, or therapeutic guidance.",
    fields: [
      {
        id: "ampA",
        label: "Distribution coefficient A (mg/L)",
        initial: "60",
        minimum: 0,
      },
      {
        id: "alpha",
        label: "Distribution rate α (1/h)",
        initial: "1.2",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "ampB",
        label: "Terminal coefficient B (mg/L)",
        initial: "40",
        minimum: 0,
      },
      {
        id: "beta",
        label: "Terminal elimination rate β (1/h)",
        initial: "0.15",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "timeH",
        label: "Evaluation time t (h)",
        initial: "4",
        minimum: 0,
      },
      {
        id: "monomerLength",
        label: "Monomer length a (nm)",
        initial: "0.35",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "degreeN",
        label: "Degree of polymerization N",
        initial: "45",
        minimum: 1,
      },
      {
        id: "graftSpacing",
        label: "Grafting spacing D (nm)",
        initial: "2.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
  },
  {
    id: "microfluidic-poiseuille-peclet",
    equationTex:
      "\\begin{gathered} R_h = \\frac{12\\mu L}{w h^3}, \\quad \\Delta P = R_h Q, \\quad U = \\frac{Q}{w h}, \\quad \\tau_w = \\frac{6\\mu Q}{w h^2} \\\\ D_h = \\frac{2 w h}{w + h}, \\quad \\mathrm{Re} = \\frac{\\rho U D_h}{\\mu}, \\quad \\mathrm{Pe} = \\frac{U w}{D}, \\quad L_{\\mathrm{mix}} = \\mathrm{Pe}\\,w \\end{gathered}",
    assumptions:
      "Steady, fully developed, incompressible, laminar Newtonian aqueous flow (ρ = 1000 kg/m³) in a rigid rectangular microchannel using the wide-slit parallel-plate resistance approximation (most accurate for shallow channels h ≪ w) and cross-width diffusive mixing scaling Lmix = (U w / D)·w for side-by-side co-flow. Limitations: neglects finite-aspect-ratio sidewall drag correction, PDMS elastic channel swelling, entrance/fitting losses, non-Newtonian shear thinning, and Taylor–Aris dispersion. Synthetic microfluidics teaching model only — non-operational, not medical-device fluidic qualification or cleanroom fabrication sign-off.",
    fields: [
      {
        id: "heightUm",
        label: "Channel height h (μm)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "widthUm",
        label: "Channel width w (μm)",
        initial: "200",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "lengthMm",
        label: "Channel length L (mm)",
        initial: "20",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "flowRateUlMin",
        label: "Volumetric flow rate Q (μL/min)",
        initial: "10",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "viscosityMPaS",
        label: "Dynamic viscosity μ (mPa·s)",
        initial: "1.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "diffusivityUm2S",
        label: "Solute diffusivity D (μm²/s)",
        initial: "500",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
  },
  {
    id: "bioinformatics-fba-hill-fdr",
    equationTex:
      "\\begin{gathered} \\theta = \\frac{x^n}{K^n + x^n}, \\quad V = V_{\\max}\\,\\theta, \\quad s = n(1 - \\theta), \\quad \\log_2\\!\\left(\\frac{\\mathrm{EC}_{90}}{\\mathrm{EC}_{10}}\\right) = \\frac{\\log_2 81}{n} \\\\ E = (M N)\\,2^{-S'}, \\quad p_{\\mathrm{BH}} = \\frac{k}{m}\\,\\alpha \\end{gathered}",
    assumptions:
      "Equilibrium cooperative Hill activation without basal leak or transcription-factor depletion; Karlin–Altschul E-value uses effective search space M·N (entered in ×10⁶ residue-pairs) and alignment bit-score S′; Benjamini–Hochberg step-up threshold controls FDR at level α under independent or positively regression-dependent (PRDS) test statistics. Limitations: omits stochastic transcriptional bursting, chromatin accessibility, compositional sequence bias, and arbitrary multi-test dependence. Synthetic computational-biology teaching model only — non-operational, not clinical genomic variant calling or diagnostic reporting.",
    fields: [
      {
        id: "activatorNm",
        label: "Activator concentration x (nM)",
        initial: "60",
        minimum: 0,
      },
      {
        id: "kdNm",
        label: "Dissociation constant K (nM)",
        initial: "50",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "hillN",
        label: "Hill coefficient n",
        initial: "3",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 20,
      },
      {
        id: "vMax",
        label: "Max expression Vmax (a.u.)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "searchSpaceM",
        label: "Database search space M·N (×10⁶ residues²)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "bitScore",
        label: "Alignment bit-score S′ (bits)",
        initial: "36",
        minimum: 0,
        maximum: 900,
      },
      {
        id: "rankK",
        label: "Sorted p-value rank k (integer ≥ 1)",
        initial: "25",
        minimum: 1,
      },
      {
        id: "totalHypothesesM",
        label: "Total hypotheses m (integer ≥ k)",
        initial: "1000",
        minimum: 1,
      },
      {
        id: "fdrAlpha",
        label: "Target FDR α (0–1)",
        initial: "0.05",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
    ],
  },
  {
    id: "synbio-rbs-toggle-burden",
    equationTex:
      "\\begin{gathered} Y_{\\mathrm{unburdened}} = V_{\\max}\\!\\left(f_{\\mathrm{leak}} + \\frac{1 - f_{\\mathrm{leak}}}{1 + (R/K)^n}\\right), \\quad \\mathrm{FC} = \\frac{V_{\\max}}{Y_{\\mathrm{unburdened}}} \\\\ g_{\\mathrm{eff}} = \\frac{g_0}{1 + b_{\\mathrm{load}}}, \\quad Y_{\\mathrm{eff}} = \\frac{Y_{\\mathrm{unburdened}}}{1 + b_{\\mathrm{load}}}, \\quad \\Delta g_{\\%} = \\frac{100\\,b_{\\mathrm{load}}}{1 + b_{\\mathrm{load}}} \\end{gathered}",
    assumptions:
      "Steady-state cooperative Hill repression with constant basal leak fraction f_leak ∈ [0, 1] and lumped ribosomal-competition burden factor 1/(1 + b_load) attenuating both host growth rate g_0 and translational circuit output identically. Limitations: omits stochastic gene-expression noise, repressor dilution/degradation feedback, retroactivity from downstream load, plasmid copy-number variation, and multi-gene toggle bistability dynamics. Synthetic biological-circuit teaching model only — non-operational, not wet-lab strain design, biosafety risk assessment, or biomanufacturing release qualification.",
    fields: [
      {
        id: "R",
        label: "Repressor concentration R (nM)",
        initial: "80",
        minimum: 0,
      },
      {
        id: "K",
        label: "Dissociation constant K (nM)",
        initial: "40",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "n",
        label: "Hill coefficient n",
        initial: "2.0",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 20,
      },
      {
        id: "vMax",
        label: "Max promoter rate V_max (a.u./min)",
        initial: "100",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "fLeak",
        label: "Basal leak fraction f_leak (0–1)",
        initial: "0.05",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "bLoad",
        label: "Ribosomal burden load b_load (≥ 0)",
        initial: "0.25",
        minimum: 0,
      },
      {
        id: "g0",
        label: "Baseline host growth rate g_0 (h⁻¹)",
        initial: "1.2",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
  },
  {
    id: "protein-folding-spr-library",
    equationTex:
      "\\begin{gathered} T_K = T + 273.15, \\quad T_{m,K} = T_m + 273.15, \\quad \\Delta G_{\\mathrm{fold}}(T) = -\\Delta H_m\\!\\left(1 - \\frac{T_K}{T_{m,K}}\\right) \\\\ f_{\\mathrm{fold}} = \\frac{100}{1 + \\exp\\!\\left(\\frac{\\Delta G_{\\mathrm{fold}}}{R T_K}\\right)}, \\quad K_D = \\frac{k_{\\mathrm{off}}}{k_{\\mathrm{on}}} \\times 10^9, \\quad \\theta = \\frac{100\\,[L]}{K_D + [L]}, \\quad P_{\\mathrm{cov}} = 100\\!\\left(1 - e^{-N/L}\\right) \\end{gathered}",
    assumptions:
      "Reversible two-state cooperative protein folding (U ⇌ F) with zero heat-capacity change (ΔC_p = 0) so ΔG_fold(T) = −ΔH_m(1 − T_K/T_m,K) is linear near T_m (R = 8.314462618 × 10⁻³ kJ/(mol·K), ΔH_m > 0 endothermic unfolding enthalpy); 1:1 Langmuir surface plasmon resonance (SPR) equilibrium binding K_D = (k_off/k_on) × 10⁹ nM without mass-transport limitation; and uniform-probability Poisson sampling with replacement for directed-evolution library coverage P_cov = 100(1 − exp(−N/L)). Limitations: neglects ΔC_p curvature and cold denaturation, irreversible aggregation or precipitation, folding intermediates, multivalent avidity or SPR baseline drift, and codon-degeneracy bias across variant libraries. Synthetic protein-engineering teaching model only — non-operational, not biotherapeutic stability release, clinical affinity assay certification, or wet-lab screening protocol sign-off.",
    fields: [
      {
        id: "tempC",
        label: "Assay temperature T (°C)",
        initial: "55",
        minimum: -50,
        maximum: 150,
      },
      {
        id: "tMeltC",
        label: "Melting temperature T_m (°C)",
        initial: "62",
        minimum: 0,
        maximum: 150,
      },
      {
        id: "dH",
        label: "Unfolding enthalpy ΔH_m at T_m (kJ/mol)",
        initial: "250",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "kOn",
        label: "SPR association rate k_on (M⁻¹s⁻¹)",
        initial: "100000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "kOff",
        label: "SPR dissociation rate k_off (s⁻¹)",
        initial: "0.001",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "ligandNm",
        label: "Free ligand concentration [L] (nM)",
        initial: "25",
        minimum: 0,
      },
      {
        id: "screenedN",
        label: "Screened variants N",
        initial: "3000",
        minimum: 0,
      },
      {
        id: "libraryL",
        label: "Library diversity L",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
  },
  {
    id: "imaging-ct-mri-ultrasound-snr",
    equationTex:
      "\\begin{gathered} \\mathrm{HU} = 1000\\,\\frac{\\mu_t - \\mu_w}{\\mu_w}, \\quad \\frac{I}{I_0} = e^{-\\mu_t L}, \\quad E_1 = e^{-\\mathrm{TR}/T_1} \\\\ \\alpha_E = \\arccos(E_1), \\quad \\frac{S(\\alpha)}{M_0} = \\frac{(1 - E_1)\\sin\\alpha}{1 - E_1\\cos\\alpha}, \\quad R = \\left(\\frac{Z_2 - Z_1}{Z_2 + Z_1}\\right)^2, \\quad T = 1 - R \\end{gathered}",
    assumptions:
      "Monoenergetic narrow-beam Beer–Lambert X-ray attenuation in a uniform slab with CT Hounsfield calibration relative to water attenuation μ_w; ideal completely spoiled gradient-echo (SPGR) steady-state MRI signal assuming T_E ≪ T₂* and uniform B₁ flip angle α; and planar normal-incidence acoustic intensity reflection R and transmission T = 1 − R between two lossless semi-infinite media of acoustic impedances Z₁ and Z₂. Limitations: omits polychromatic X-ray beam hardening, Compton scatter, and CT reconstruction kernels; ignores T₂* decay, incomplete RF spoiling, slice-profile variation, and coil receive sensitivity in MRI; and omits frequency-dependent acoustic attenuation, oblique refraction, diffraction, and ultrasound speckle. Synthetic biomedical-imaging teaching model only — non-operational, not clinical radiology diagnosis, CT/MRI scanner protocol authorization, or medical-device dosimetry certification.",
    fields: [
      {
        id: "muTissueCm",
        label: "Tissue linear attenuation μ_t (cm⁻¹)",
        initial: "0.20",
        minimum: 0,
      },
      {
        id: "muWaterCm",
        label: "Water reference attenuation μ_w (cm⁻¹)",
        initial: "0.19",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "pathCm",
        label: "X-ray path length L (cm)",
        initial: "10",
        minimum: 0,
      },
      {
        id: "t1Ms",
        label: "Longitudinal relaxation time T₁ (ms)",
        initial: "1000",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "trMs",
        label: "Repetition time TR (ms)",
        initial: "20",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "flipDeg",
        label: "RF excitation flip angle α (°)",
        initial: "15",
        minimum: 0,
        maximum: 180,
      },
      {
        id: "z1Mrayl",
        label: "Medium 1 acoustic impedance Z₁ (MRayl)",
        initial: "1.63",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "z2Mrayl",
        label: "Medium 2 acoustic impedance Z₂ (MRayl)",
        initial: "7.8",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
  },
  {
    id: "epigenetics-methylation-gompertz-clock",
    equationTex:
      "\\begin{gathered} \\beta_{\\mathrm{bulk}} = f_1 \\beta_1 + (1 - f_1)\\beta_2, \\quad \\Delta\\beta = \\beta_{\\mathrm{bulk}} - \\beta_1 \\\\ \\beta(n) = \\beta_0\\,p_m^{\\,n}, \\quad \\mathrm{MRDT} = \\frac{\\ln 2}{\\gamma} \\end{gathered}",
    assumptions:
      "Linear two-compartment bulk tissue CpG methylation mixing β_bulk = f₁ β₁ + (1 − f₁) β₂ illustrating cell-type-composition confounding Δβ = β_bulk − β₁ relative to pure cell type 1; uncompensated geometric maintenance-fidelity drift β(n) = β₀ p_mⁿ across n mitotic divisions; and parametric Gompertz exponential hazard doubling MRDT = ln(2)/γ in adult demographic regimes. Limitations: omits multi-cell-type tissue heterogeneity beyond two compartments, copy-number and array-probe technical bias, de novo DNMT3A/3B remethylation and active TET demethylation steady states, age-independent Makeham background mortality, and late-life mortality deceleration. Synthetic epigenetics and geroscience teaching model only — non-operational, not clinical biological-age diagnostics, longevity intervention guidance, or medical prognosis.",
    fields: [
      {
        id: "fracCellType1",
        label: "Cell-type-1 fraction f₁ (0–1)",
        initial: "0.60",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "betaType1",
        label: "Cell-type-1 CpG methylation β₁ (0–1)",
        initial: "0.85",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "betaType2",
        label: "Cell-type-2 CpG methylation β₂ (0–1)",
        initial: "0.25",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "maintenanceFidelity",
        label: "Per-division maintenance fidelity p_m (0–1)",
        initial: "0.995",
        minimum: 0,
        exclusiveMinimum: true,
        maximum: 1,
      },
      {
        id: "divisions",
        label: "Mitotic divisions n",
        initial: "50",
        minimum: 0,
      },
      {
        id: "beta0",
        label: "Initial methylated fraction β₀ (0–1)",
        initial: "0.90",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "gompertzRatePerYr",
        label: "Gompertz mortality slope γ (yr⁻¹)",
        initial: "0.085",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
  },
  {
    id: "cryo-vitrification-warming-osmotic",
    equationTex:
      "\\begin{gathered} \\frac{V}{V_0} = V_b + (1 - V_b)\\frac{M_0}{M}, \\quad S_c = \\frac{B_c}{\\mathrm{CCR}}, \\quad B_w = \\frac{60\\,\\dot{q}_v}{\\rho c_p} \\\\ S_w = \\frac{B_w}{\\mathrm{CWR}}, \\quad \\Delta T_{\\mathrm{rad}} = \\frac{\\dot{q}_v R^2}{6 k} \\; (\\rho c_p = 2.5\\,\\mathrm{J/(cm^3\\cdot K)}) \\end{gathered}",
    assumptions:
      "Ideal Boyle–van ’t Hoff osmotic equilibrium for non-permeating solutes (V_b < 1), lumped critical cooling/warming rate ratios, and quasi-steady spherical heat-conduction gradient with fixed aqueous-CPA volumetric heat capacity ρc_p = 2.5 J/(cm³·K) against a synthetic 40 K glassy-fracture screening reference. Limitations: omits coupled Kedem–Katchalsky CPA permeation, temperature-dependent viscosity/conductivity, latent-heat Stefan fronts, and thermo-mechanical stress concentration. Synthetic cryobiology teaching model only — non-operational, not clinical preservation, organ-transplant, or FDA/AATB tissue-bank certification.",
    fields: [
      {
        id: "vB",
        label: "Osmotically inactive fraction V_b (0–1)",
        initial: "0.25",
        minimum: 0,
        maximum: 1,
      },
      {
        id: "m0Osm",
        label: "Isotonic osmolality M₀ (mOsm/kg)",
        initial: "300",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "mExtOsm",
        label: "External osmolality M (mOsm/kg)",
        initial: "900",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "coolRateCMin",
        label: "Applied cooling rate B_c (°C/min)",
        initial: "120",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "ccrCMin",
        label: "CPA critical cooling rate CCR (°C/min)",
        initial: "25",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "cwrCMin",
        label: "CPA critical warming rate CWR (°C/min)",
        initial: "60",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "sarWcm3",
        label: "Volumetric nanowarming power q_v (W/cm³)",
        initial: "4.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "radiusMm",
        label: "Sample sphere radius R (mm)",
        initial: "5.0",
        minimum: 0,
        exclusiveMinimum: true,
      },
      {
        id: "kGlassWmK",
        label: "Vitrified conductivity k (W/(m·K))",
        initial: "0.5",
        minimum: 0,
        exclusiveMinimum: true,
      },
    ],
  },
];

export const specs: StudyTool[] = hydrateCategoryTools(
  "regenerative",
  categorySpecs,
);

export function calculate(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolResult {
  const values = parseStudyToolInput(tool, input);
  let result: StudyToolResult;
  switch (tool.id) {
    case "wlc-polymer-force": {
      if (values.extension >= values.contourLength) {
        throw new Error(
          "Extension z must be strictly less than contour length Lc in the inextensible WLC model.",
        );
      }
      const kbt = 0.01380649 * values.temperature;
      const x = values.extension / values.contourLength;
      const oneMinusX = 1 - x;
      const force =
        (kbt / values.persistenceLength) *
        (1 / (4 * oneMinusX * oneMinusX) - 0.25 + x);
      const kEff =
        (3 * kbt) / (2 * values.persistenceLength * values.contourLength);
      result = [
        { label: "Thermal energy scale kBT", value: kbt, unit: "pN·nm" },
        { label: "Fractional extension z/Lc", value: x, unit: "" },
        { label: "Entropic stretching force F", value: force, unit: "pN" },
        {
          label: "Low-force entropic stiffness keff",
          value: kEff,
          unit: "pN/nm",
        },
        {
          label: "Kuhn length b",
          value: 2 * values.persistenceLength,
          unit: "nm",
        },
      ];
      break;
    }
    case "nernst-ghk-membrane": {
      const rtOverF = (8.314462618 * values.temperature * 1000) / 96485.33212;
      const eK = rtOverF * Math.log(values.kOut / values.kIn);
      const eNa = rtOverF * Math.log(values.naOut / values.naIn);
      const vGhk =
        rtOverF *
        Math.log(
          (values.kOut + values.pNaRatio * values.naOut) /
            (values.kIn + values.pNaRatio * values.naIn),
        );
      result = [
        { label: "Thermal voltage scale RT/F", value: rtOverF, unit: "mV" },
        { label: "Potassium Nernst potential EK", value: eK, unit: "mV" },
        { label: "Sodium Nernst potential ENa", value: eNa, unit: "mV" },
        {
          label: "GHK steady-state membrane potential Vm",
          value: vGhk,
          unit: "mV",
        },
      ];
      break;
    }
    case "dlvo-colloid-stability": {
      const kbtJ = 1.380649e-23 * 298.15;
      const eps0 = 8.8541878128e-12;
      const epsR = 78.4;
      const debyeNm = 0.304 / Math.sqrt(values.ionicStrength);
      const radiusM = values.radius * 1e-9;
      const psiV = values.zetaPotential * 1e-3;
      const uElKbt =
        (2 *
          Math.PI *
          eps0 *
          epsR *
          radiusM *
          psiV *
          psiV *
          Math.exp(-values.separation / debyeNm)) /
        kbtJ;
      const uVdwKbt =
        (-values.hamaker * 1e-20 * values.radius) /
        (12 * values.separation * kbtJ);
      result = [
        { label: "Aqueous Debye length κ⁻¹", value: debyeNm, unit: "nm" },
        {
          label: "Electrostatic repulsion Uel",
          value: uElKbt,
          unit: "kBT",
        },
        {
          label: "van der Waals attraction UvdW",
          value: uVdwKbt,
          unit: "kBT",
        },
        {
          label: "Net DLVO potential Unet",
          value: uElKbt + uVdwKbt,
          unit: "kBT",
        },
      ];
      break;
    }
    case "scaffold-porosity-modulus": {
      if (values.porosity >= 1) {
        throw new Error("Scaffold porosity φ must be strictly less than 1.");
      }
      const e0 = values.solidModulus * (1 - values.porosity) ** 2;
      const eScaf = e0 * Math.exp(-values.decayRate * values.timeDays);
      const eTotal = eScaf + values.tissueModulus;
      const darcyVelocityMmS =
        ((values.permeability * 1e-12 * values.pressureDrop) /
          (values.viscosity * 1e-3 * values.thickness * 1e-3)) *
        1e3;
      result = [
        { label: "Initial scaffold modulus E0", value: e0, unit: "MPa" },
        {
          label: "Degraded scaffold modulus Escaf(t)",
          value: eScaf,
          unit: "MPa",
        },
        {
          label: "Parallel composite modulus Etotal",
          value: eTotal,
          unit: "MPa",
        },
        {
          label: "Darcy superficial velocity vD",
          value: darcyVelocityMmS,
          unit: "mm/s",
        },
      ];
      if (values.decayRate > 0) {
        result.push({
          label: "Scaffold modulus half-life",
          value: Math.LN2 / values.decayRate,
          unit: "days",
        });
      }
      break;
    }
    case "dose-response-hill-binding": {
      const theta =
        values.ligand === 0
          ? 0
          : values.ligand >= values.kd
            ? 1 / (1 + (values.kd / values.ligand) ** values.hillN)
            : (values.ligand / values.kd) ** values.hillN /
              (1 + (values.ligand / values.kd) ** values.hillN);
      const pKd = -Math.log10(values.kd * 1e-9);
      const spanRatio = 81 ** (1 / values.hillN);
      result = [
        {
          label: "Fractional receptor occupancy θ",
          value: theta * 100,
          unit: "%",
        },
        {
          label: "Synthetic assay response E",
          value: values.eMax * theta,
          unit: "%",
        },
        { label: "Affinity index pKd", value: pKd, unit: "" },
        { label: "Dynamic-range ratio EC90/EC10", value: spanRatio, unit: "" },
      ];
      break;
    }
    case "cell-population-doublings-passage": {
      const ratio = values.finalCells / values.initialCells;
      const deltaPdl = Math.log2(ratio);
      const mu = Math.log(ratio) / values.elapsedHours;
      const splitRatio = values.finalCells / values.targetSeed;
      result = [
        { label: "Population doublings ΔPDL", value: deltaPdl, unit: "" },
        {
          label: "Updated cumulative PDL",
          value: values.priorPdl + deltaPdl,
          unit: "",
        },
        { label: "Specific growth rate μ", value: mu, unit: "1/h" },
      ];
      if (values.finalCells > values.initialCells) {
        result.push({
          label: "Population doubling time td",
          value: values.elapsedHours / deltaPdl,
          unit: "h",
        });
      }
      result.push({
        label: "Next-passage split ratio Nf/Nseed",
        value: splitRatio,
        unit: "",
      });
      break;
    }
    case "hardy-weinberg-chi-square": {
      for (const id of ["nAA", "nAa", "naa"] as const) {
        if (!Number.isInteger(values[id])) {
          throw new Error(
            `${tool.fields.find((field) => field.id === id)!.label} must be an integer.`,
          );
        }
      }
      const total = values.nAA + values.nAa + values.naa;
      if (total <= 0) {
        throw new Error("Total observed individuals N must be greater than 0.");
      }
      const p = (2 * values.nAA + values.nAa) / (2 * total);
      const q = 1 - p;
      const eAA = total * p * p;
      const eAa = 2 * total * p * q;
      const eaa = total * q * q;
      result = [
        { label: "Major/reference allele frequency p", value: p, unit: "" },
        { label: "Alternate allele frequency q", value: q, unit: "" },
        { label: "Expected homozygotes E(AA)", value: eAA, unit: "" },
        { label: "Expected heterozygotes E(Aa)", value: eAa, unit: "" },
        { label: "Expected homozygotes E(aa)", value: eaa, unit: "" },
        {
          label: "Observed heterozygosity Hobs",
          value: values.nAa / total,
          unit: "",
        },
        { label: "Expected heterozygosity Hexp", value: 2 * p * q, unit: "" },
      ];
      if (p > 0 && q > 0) {
        const chiSq =
          (values.nAA - eAA) ** 2 / eAA +
          (values.nAa - eAa) ** 2 / eAa +
          (values.naa - eaa) ** 2 / eaa;
        result.push({
          label: "Pearson χ² statistic (1 df)",
          value: chiSq,
          unit: "",
        });
      }
      break;
    }
    case "qpcr-amplification-efficiency": {
      const ampFactor = 10 ** (-1 / values.slope);
      const efficiency = ampFactor - 1;
      const log10Copies =
        Math.log10(values.initialCopies) + values.ct * (-1 / values.slope);
      if (!Number.isFinite(log10Copies) || log10Copies > 308) {
        throw new Error(
          "Projected copy number N(Ct) exceeds the calculator’s numeric range. Use smaller Ct or N₀ values.",
        );
      }
      const copiesAtCt = values.initialCopies * ampFactor ** values.ct;
      const foldChange = ampFactor ** -values.deltaDeltaCt;
      if (!Number.isFinite(copiesAtCt) || !Number.isFinite(foldChange)) {
        throw new Error(
          "These inputs exceed the calculator’s numeric range. Use smaller values.",
        );
      }
      result = [
        {
          label: "Amplification efficiency E (%)",
          value: efficiency * 100,
          unit: "%",
        },
        {
          label: "Amplification efficiency E (decimal)",
          value: efficiency,
          unit: "",
        },
        {
          label: "Per-cycle amplification factor (1 + E)",
          value: ampFactor,
          unit: "",
        },
        { label: "Copy number N(Ct)", value: copiesAtCt, unit: "copies" },
        {
          label: "Log₁₀ copy number log₁₀ N(Ct)",
          value: log10Copies,
          unit: "log₁₀ copies",
        },
        {
          label: "Relative fold-change (1 + E)^(−ΔΔCt)",
          value: foldChange,
          unit: "×",
        },
      ];
      break;
    }
    case "viral-vector-moi-poisson": {
      if (!Number.isInteger(values.targetK)) {
        throw new Error(
          "Target copy threshold k must be an integer between 1 and 100.",
        );
      }
      const p0 = Math.exp(-values.moi);
      const pTransduced = -Math.expm1(-values.moi);
      const p1 = values.moi * p0;
      const pMulti = Math.max(0, pTransduced - p1);
      let pK = 0;
      if (values.moi > 0) {
        let logFact = 0;
        for (let i = 2; i <= values.targetK; i += 1) {
          logFact += Math.log(i);
        }
        pK = Math.exp(
          values.targetK * Math.log(values.moi) - values.moi - logFact,
        );
      }
      result = [
        { label: "Zero-copy fraction P(0)", value: p0 * 100, unit: "%" },
        {
          label: "Transduced fraction 1 − e^(−MOI)",
          value: pTransduced * 100,
          unit: "%",
        },
        { label: "Single-copy fraction P(1)", value: p1 * 100, unit: "%" },
        {
          label: "Multi-copy fraction P(≥2)",
          value: pMulti * 100,
          unit: "%",
        },
        { label: "Exact k-copy fraction P(k)", value: pK * 100, unit: "%" },
        {
          label: "Expected transduced cells",
          value: values.cellCount * pTransduced,
          unit: "cells",
        },
        {
          label: "Expected multi-copy cells",
          value: values.cellCount * pMulti,
          unit: "cells",
        },
        {
          label: "Expected exact k-copy cells",
          value: values.cellCount * pK,
          unit: "cells",
        },
      ];
      break;
    }
    case "nanocarrier-two-compartment-pk": {
      const c1 =
        values.ampA * Math.exp(-values.alpha * values.timeH) +
        values.ampB * Math.exp(-values.beta * values.timeH);
      const auc = values.ampA / values.alpha + values.ampB / values.beta;
      const tHalfBeta = Math.LN2 / values.beta;
      const floryRadius = values.monomerLength * values.degreeN ** 0.6;
      const brushRatio = floryRadius / values.graftSpacing;
      result = [
        { label: "Synthetic concentration C₁(t)", value: c1, unit: "mg/L" },
        {
          label: "Total synthetic exposure AUC₀→∞",
          value: auc,
          unit: "mg·h/L",
        },
        { label: "Terminal half-life t₁/₂,β", value: tHalfBeta, unit: "h" },
        {
          label: "Flory radius RF = a N^(3/5)",
          value: floryRadius,
          unit: "nm",
        },
        {
          label: "PEG brush ratio RF/D (>1 brush)",
          value: brushRatio,
          unit: "",
        },
      ];
      break;
    }
    case "microfluidic-poiseuille-peclet": {
      const hM = values.heightUm * 1e-6;
      const wM = values.widthUm * 1e-6;
      const lM = values.lengthMm * 1e-3;
      const qM3S = (values.flowRateUlMin * 1e-9) / 60;
      const muPaS = values.viscosityMPaS * 1e-3;
      const dM2S = values.diffusivityUm2S * 1e-12;
      const rhSi = (12 * muPaS * lM) / (wM * hM * hM * hM);
      const rhKpaSPerUl = rhSi / 1e12;
      const deltaPKpa = (rhSi * qM3S) / 1000;
      const uMS = qM3S / (wM * hM);
      const uMmS = uMS * 1000;
      const tauWPa = (6 * muPaS * qM3S) / (wM * hM * hM);
      const dhM = (2 * wM * hM) / (wM + hM);
      const re = (1000 * uMS * dhM) / muPaS;
      const pe = (uMS * wM) / dM2S;
      const lMixMm = pe * values.widthUm * 1e-3;
      result = [
        {
          label: "Slit hydraulic resistance Rh",
          value: rhKpaSPerUl,
          unit: "kPa·s/μL",
        },
        { label: "Pressure drop ΔP", value: deltaPKpa, unit: "kPa" },
        { label: "Mean channel velocity U", value: uMmS, unit: "mm/s" },
        { label: "Wall shear stress τw", value: tauWPa, unit: "Pa" },
        { label: "Reynolds number Re (aqueous)", value: re, unit: "" },
        { label: "Péclet number Pe = U w/D", value: pe, unit: "" },
        {
          label: "Diffusive mixing length Lmix = Pe·w",
          value: lMixMm,
          unit: "mm",
        },
      ];
      break;
    }
    case "bioinformatics-fba-hill-fdr": {
      if (!Number.isInteger(values.rankK)) {
        throw new Error("Sorted p-value rank k must be an integer at least 1.");
      }
      if (!Number.isInteger(values.totalHypothesesM)) {
        throw new Error("Total hypotheses m must be an integer at least 1.");
      }
      if (values.rankK > values.totalHypothesesM) {
        throw new Error(
          "Sorted p-value rank k cannot exceed total hypotheses m.",
        );
      }
      let theta = 0;
      if (values.activatorNm > 0) {
        if (values.activatorNm >= values.kdNm) {
          theta = 1 / (1 + (values.kdNm / values.activatorNm) ** values.hillN);
        } else {
          const rn = (values.activatorNm / values.kdNm) ** values.hillN;
          theta = rn / (1 + rn);
        }
      }
      const exprV = values.vMax * theta;
      const sensitivity = values.hillN * (1 - theta);
      const switchSpanLog2 = Math.log2(81) / values.hillN;
      const eValue = values.searchSpaceM * 1e6 * 2 ** -values.bitScore;
      if (!Number.isFinite(eValue)) {
        throw new Error(
          "Karlin–Altschul E-value exceeds the calculator’s numeric range. Use a smaller search space.",
        );
      }
      if (eValue === 0) {
        throw new Error(
          "Karlin–Altschul E-value underflows to zero in double precision. Use a smaller bit-score or larger search space.",
        );
      }
      const pBh = (values.rankK / values.totalHypothesesM) * values.fdrAlpha;
      result = [
        { label: "Hill occupancy θ", value: theta * 100, unit: "%" },
        { label: "Predicted expression V", value: exprV, unit: "a.u." },
        {
          label: "Local Hill sensitivity n(1 − θ)",
          value: sensitivity,
          unit: "",
        },
        {
          label: "Switch span log₂(EC₉₀/EC₁₀)",
          value: switchSpanLog2,
          unit: "log₂-fold",
        },
        { label: "Karlin–Altschul E-value", value: eValue, unit: "" },
        {
          label: "Benjamini–Hochberg threshold pBH",
          value: pBh,
          unit: "",
        },
      ];
      break;
    }
    case "synbio-rbs-toggle-burden": {
      let phi = 1;
      if (values.R > 0) {
        if (values.R >= values.K) {
          const inv = (values.K / values.R) ** values.n;
          phi = inv / (1 + inv);
        } else {
          phi = 1 / (1 + (values.R / values.K) ** values.n);
        }
      }
      const activityFrac = values.fLeak + (1 - values.fLeak) * phi;
      const yUnburdened = values.vMax * activityFrac;
      if (!Number.isFinite(activityFrac) || activityFrac <= 0) {
        throw new Error(
          "Fold-repression exceeds the calculator’s numeric range when basal leak f_leak = 0 and R/K is extreme.",
        );
      }
      const fc = 1 / activityFrac;
      const burdenDenom = 1 + values.bLoad;
      const gEff = values.g0 / burdenDenom;
      const yEff = yUnburdened / burdenDenom;
      const growthPenaltyPct = (values.bLoad / burdenDenom) * 100;
      result = [
        {
          label: "Repressed steady-state output Y_unburdened",
          value: yUnburdened,
          unit: "a.u./min",
        },
        { label: "Fold-repression FC", value: fc, unit: "×" },
        {
          label: "Burden-attenuated growth rate g_eff",
          value: gEff,
          unit: "h⁻¹",
        },
        {
          label: "Burden-adjusted circuit output Y_eff",
          value: yEff,
          unit: "a.u./min",
        },
        {
          label: "Fractional growth penalty",
          value: growthPenaltyPct,
          unit: "%",
        },
      ];
      break;
    }
    case "protein-folding-spr-library": {
      const rKjPerMolK = 8.314462618e-3;
      const tK = values.tempC + 273.15;
      const tMeltK = values.tMeltC + 273.15;
      const dGFold = -values.dH * (1 - tK / tMeltK);
      const arg = dGFold / (rKjPerMolK * tK);
      const fFoldPct =
        arg > 700 ? 0 : arg < -700 ? 100 : 100 / (1 + Math.exp(arg));
      const kDNm = (values.kOff / values.kOn) * 1e9;
      if (!Number.isFinite(kDNm) || kDNm <= 0) {
        throw new Error(
          "SPR dissociation constant K_D exceeds the calculator’s numeric range. Adjust k_on or k_off.",
        );
      }
      let thetaPct = 0;
      if (values.ligandNm > 0) {
        if (values.ligandNm >= kDNm) {
          thetaPct = 100 / (1 + kDNm / values.ligandNm);
        } else {
          const ratio = values.ligandNm / kDNm;
          thetaPct = (100 * ratio) / (1 + ratio);
        }
      }
      const pCovPct = -Math.expm1(-values.screenedN / values.libraryL) * 100;
      result = [
        {
          label: "Two-state Gibbs folding energy ΔG_fold(T)",
          value: dGFold,
          unit: "kJ/mol",
        },
        { label: "Folded protein fraction f_fold", value: fFoldPct, unit: "%" },
        { label: "SPR dissociation constant K_D", value: kDNm, unit: "nM" },
        {
          label: "Equilibrium ligand occupancy θ",
          value: thetaPct,
          unit: "%",
        },
        {
          label: "Poisson library coverage P_cov",
          value: pCovPct,
          unit: "%",
        },
      ];
      break;
    }
    case "imaging-ct-mri-ultrasound-snr": {
      const hu =
        1000 * ((values.muTissueCm - values.muWaterCm) / values.muWaterCm);
      const muL = values.muTissueCm * values.pathCm;
      if (!Number.isFinite(muL)) {
        throw new Error(
          "Optical depth μ_t·L exceeds the calculator’s numeric range. Adjust μ_t or path length L.",
        );
      }
      const xrayTransPct = 100 * Math.exp(-muL);
      const ratioTrT1 = values.trMs / values.t1Ms;
      if (!Number.isFinite(ratioTrT1) || ratioTrT1 <= 0) {
        throw new Error(
          "TR / T₁ ratio underflows or exceeds the calculator’s numeric range. Adjust TR or T₁.",
        );
      }
      const oneMinusE1 = -Math.expm1(-ratioTrT1);
      if (!Number.isFinite(oneMinusE1) || oneMinusE1 <= 0) {
        throw new Error(
          "TR / T₁ ratio underflows in double precision. Increase TR or decrease T₁.",
        );
      }
      const e1 = Math.exp(-ratioTrT1);
      const ernstRad = 2 * Math.asin(Math.sqrt(Math.min(1, oneMinusE1 / 2)));
      const ernstDeg = (ernstRad * 180) / Math.PI;
      const alphaRad = (values.flipDeg * Math.PI) / 180;
      const sinAlpha =
        values.flipDeg === 0 || values.flipDeg === 180 ? 0 : Math.sin(alphaRad);
      const sinHalf = Math.sin(alphaRad / 2);
      const spgrDenom = oneMinusE1 + 2 * e1 * sinHalf * sinHalf;
      const spgrSignal = (oneMinusE1 * sinAlpha) / spgrDenom;
      const zMax = Math.max(values.z1Mrayl, values.z2Mrayl);
      const u1 = values.z1Mrayl / zMax;
      const u2 = values.z2Mrayl / zMax;
      const ampRefl = (u2 - u1) / (u2 + u1);
      const reflPct = 100 * ampRefl * ampRefl;
      const transPct = (400 * u1 * u2) / ((u1 + u2) * (u1 + u2));
      result = [
        { label: "CT Hounsfield Unit HU", value: hu, unit: "HU" },
        {
          label: "X-ray Beer–Lambert transmission I/I₀",
          value: xrayTransPct,
          unit: "%",
        },
        { label: "MRI SPGR Ernst angle α_E", value: ernstDeg, unit: "°" },
        {
          label: "Relative SPGR signal S(α)/M₀",
          value: spgrSignal,
          unit: "",
        },
        {
          label: "Ultrasound intensity reflection R",
          value: reflPct,
          unit: "%",
        },
        {
          label: "Ultrasound intensity transmission T",
          value: transPct,
          unit: "%",
        },
      ];
      break;
    }
    case "epigenetics-methylation-gompertz-clock": {
      const betaBulk =
        values.fracCellType1 * values.betaType1 +
        (1 - values.fracCellType1) * values.betaType2;
      const confoundShift = betaBulk - values.betaType1;
      const logPm = Math.log1p(values.maintenanceFidelity - 1);
      const driftExponent = values.divisions * logPm;
      if (!Number.isFinite(driftExponent)) {
        throw new Error(
          "Maintenance drift exponent exceeds the calculator’s numeric range. Reduce divisions n.",
        );
      }
      const betaDrift = values.beta0 * Math.exp(driftExponent);
      const maintenanceLoss = values.beta0 - betaDrift;
      const mrdtYr = Math.LN2 / values.gompertzRatePerYr;
      if (!Number.isFinite(mrdtYr) || mrdtYr <= 0) {
        throw new Error(
          "Gompertz MRDT exceeds the calculator’s numeric range. Increase mortality slope γ.",
        );
      }
      result = [
        {
          label: "Observed bulk methylation β_bulk",
          value: betaBulk,
          unit: "",
        },
        {
          label: "Confounding shift vs. pure cell type 1 (β_bulk − β₁)",
          value: confoundShift,
          unit: "",
        },
        {
          label: "Post-drift methylation β(n) = β₀ p_mⁿ",
          value: betaDrift,
          unit: "",
        },
        {
          label: "Cumulative maintenance loss β₀ − β(n)",
          value: maintenanceLoss,
          unit: "",
        },
        {
          label: "Gompertz Mortality Rate Doubling Time (MRDT)",
          value: mrdtYr,
          unit: "yr",
        },
      ];
      break;
    }
    case "cryo-vitrification-warming-osmotic": {
      if (values.vB >= 1) {
        throw new Error(
          "Osmotically inactive volume fraction V_b must be strictly less than 1.",
        );
      }
      const rhoCp = 2.5;
      const vRel =
        values.vB + (1 - values.vB) * (values.m0Osm / values.mExtOsm);
      const deltaVPct = (vRel - 1) * 100;
      const coolMargin = values.coolRateCMin / values.ccrCMin;
      const warmRateCMin = (60 * values.sarWcm3) / rhoCp;
      const warmMargin = warmRateCMin / values.cwrCMin;
      const deltaTRad =
        (values.sarWcm3 * values.radiusMm * values.radiusMm) /
        (6 * values.kGlassWmK);
      const rLimit40Mm = Math.sqrt((240 * values.kGlassWmK) / values.sarWcm3);
      result = [
        {
          label: "Relative equilibrium cell volume V/V₀",
          value: vRel,
          unit: "",
        },
        { label: "Osmotic volume change ΔV/V₀", value: deltaVPct, unit: "%" },
        {
          label: "Cooling vitrification margin B_c/CCR",
          value: coolMargin,
          unit: "×",
        },
        {
          label: "Adiabatic nanowarming rate B_w",
          value: warmRateCMin,
          unit: "°C/min",
        },
        {
          label: "Warming vitrification margin B_w/CWR",
          value: warmMargin,
          unit: "×",
        },
        {
          label: "Spherical conduction gradient ΔT_rad",
          value: deltaTRad,
          unit: "K",
        },
        {
          label: "Radius at 40 K screening gradient R_40",
          value: rLimit40Mm,
          unit: "mm",
        },
      ];
      break;
    }
    default:
      throw new Error(`Unknown regenerative study tool: ${tool.id}`);
  }
  return assertFiniteStudyToolResult(result);
}

export function buildCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;
  return buildRegenerativeCurve(tool, v);
}

export const regenerativeCategoryModule: StudyToolCategoryModule = {
  category: "regenerative",
  specs,
  calculate,
  buildCurve,
};
