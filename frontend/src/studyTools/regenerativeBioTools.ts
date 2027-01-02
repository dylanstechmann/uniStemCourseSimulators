import { buildRegenerativeBioCurve } from "../studyToolCurves/regenerativeBioCurves";
import { parseValues, type StudyToolCurve } from "../studyToolCurves/shared";
import {
  assertFiniteStudyToolResult,
  boundedField,
  hydrateCategoryTools,
  nonNegField,
  parseStudyToolInput,
  posField,
  resultRow,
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
      posField("temperature", "Temperature T (K)", "300", 1000),
      posField("persistenceLength", "Persistence length Lp (nm)", "50"),
      posField("contourLength", "Contour length Lc (nm)", "1000"),
      nonNegField("extension", "End-to-end extension z (nm)", "500"),
    ],
  },
  {
    id: "nernst-ghk-membrane",
    equationTex:
      "\\begin{gathered} E_{\\text{ion}} = \\frac{RT}{F}\\ln\\!\\left(\\frac{[\\text{ion}]_o}{[\\text{ion}]_i}\\right) \\\\ V_m = \\frac{RT}{F}\\ln\\!\\left(\\frac{[\\mathrm{K}^+]_o + (P_{\\mathrm{Na}}/P_{\\mathrm{K}})[\\mathrm{Na}^+]_o}{[\\mathrm{K}^+]_i + (P_{\\mathrm{Na}}/P_{\\mathrm{K}})[\\mathrm{Na}^+]_i}\\right) \\end{gathered}",
    assumptions:
      "Monovalent constant-field teaching model for K⁺ and Na⁺ only; omits Cl⁻, divalent ions, electrogenic pump currents, and activity corrections. Synthetic biophysical calculation only — not clinical electrophysiology or drug dosing.",
    fields: [
      posField("temperature", "Temperature T (K)", "310.15", 400),
      posField("kOut", "Extracellular [K⁺]o (mM)", "5"),
      posField("kIn", "Intracellular [K⁺]i (mM)", "140"),
      posField("naOut", "Extracellular [Na⁺]o (mM)", "145"),
      posField("naIn", "Intracellular [Na⁺]i (mM)", "12"),
      nonNegField("pNaRatio", "Relative permeability PNa/PK", "0.04"),
    ],
  },
  {
    id: "hardy-weinberg-chi-square",
    equationTex:
      "\\begin{gathered} p = \\frac{2 n_{AA} + n_{Aa}}{2N}, \\quad q = 1 - p \\\\ E = (N p^2,\\; 2 N p q,\\; N q^2), \\quad \\chi^2 = \\sum \\frac{(O - E)^2}{E} \\end{gathered}",
    assumptions:
      "Single biallelic autosomal locus with integer genotype counts summing to N > 0 under random mating without selection, drift, mutation, or migration. Pearson χ² (1 df) is omitted for monomorphic samples (p = 0 or 1); expected counts below 5 invalidate the asymptotic χ² approximation.",
    fields: [
      nonNegField("nAA", "Observed homozygotes nAA", "45"),
      nonNegField("nAa", "Observed heterozygotes nAa", "40"),
      nonNegField("naa", "Observed homozygotes naa", "15"),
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
      posField("initialCopies", "Initial template copies N₀", "1000"),
      nonNegField("ct", "Evaluation cycle Ct", "20", 50),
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
    id: "bioinformatics-fba-hill-fdr",
    equationTex:
      "\\begin{gathered} \\theta = \\frac{x^n}{K^n + x^n}, \\quad V = V_{\\max}\\,\\theta, \\quad s = n(1 - \\theta), \\quad \\log_2\\!\\left(\\frac{\\mathrm{EC}_{90}}{\\mathrm{EC}_{10}}\\right) = \\frac{\\log_2 81}{n} \\\\ E = (M N)\\,2^{-S'}, \\quad p_{\\mathrm{BH}} = \\frac{k}{m}\\,\\alpha \\end{gathered}",
    assumptions:
      "Equilibrium cooperative Hill activation without basal leak or transcription-factor depletion; Karlin–Altschul E-value uses effective search space M·N (entered in ×10⁶ residue-pairs) and alignment bit-score S′; Benjamini–Hochberg step-up threshold controls FDR at level α under independent or positively regression-dependent (PRDS) test statistics. Limitations: omits stochastic transcriptional bursting, chromatin accessibility, compositional sequence bias, and arbitrary multi-test dependence. Synthetic computational-biology teaching model only — non-operational, not clinical genomic variant calling or diagnostic reporting.",
    fields: [
      nonNegField("activatorNm", "Activator concentration x (nM)", "60"),
      posField("kdNm", "Dissociation constant K (nM)", "50"),
      posField("hillN", "Hill coefficient n", "3", 20),
      posField("vMax", "Max expression Vmax (a.u.)", "100"),
      posField(
        "searchSpaceM",
        "Database search space M·N (×10⁶ residues²)",
        "100",
      ),
      nonNegField("bitScore", "Alignment bit-score S′ (bits)", "36", 900),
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
      posField("fdrAlpha", "Target FDR α (0–1)", "0.05", 1),
    ],
  },
  {
    id: "synbio-rbs-toggle-burden",
    equationTex:
      "\\begin{gathered} Y_{\\mathrm{unburdened}} = V_{\\max}\\!\\left(f_{\\mathrm{leak}} + \\frac{1 - f_{\\mathrm{leak}}}{1 + (R/K)^n}\\right), \\quad \\mathrm{FC} = \\frac{V_{\\max}}{Y_{\\mathrm{unburdened}}} \\\\ g_{\\mathrm{eff}} = \\frac{g_0}{1 + b_{\\mathrm{load}}}, \\quad Y_{\\mathrm{eff}} = \\frac{Y_{\\mathrm{unburdened}}}{1 + b_{\\mathrm{load}}}, \\quad \\Delta g_{\\%} = \\frac{100\\,b_{\\mathrm{load}}}{1 + b_{\\mathrm{load}}} \\end{gathered}",
    assumptions:
      "Steady-state cooperative Hill repression with constant basal leak fraction f_leak ∈ [0, 1] and lumped ribosomal-competition burden factor 1/(1 + b_load) attenuating both host growth rate g_0 and translational circuit output identically. Limitations: omits stochastic gene-expression noise, repressor dilution/degradation feedback, retroactivity from downstream load, plasmid copy-number variation, and multi-gene toggle bistability dynamics. Synthetic biological-circuit teaching model only — non-operational, not wet-lab strain design, biosafety risk assessment, or biomanufacturing release qualification.",
    fields: [
      nonNegField("R", "Repressor concentration R (nM)", "80"),
      posField("K", "Dissociation constant K (nM)", "40"),
      posField("n", "Hill coefficient n", "2.0", 20),
      posField("vMax", "Max promoter rate V_max (a.u./min)", "100"),
      nonNegField("fLeak", "Basal leak fraction f_leak (0–1)", "0.05", 1),
      nonNegField("bLoad", "Ribosomal burden load b_load (≥ 0)", "0.25"),
      posField("g0", "Baseline host growth rate g_0 (h⁻¹)", "1.2"),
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
      nonNegField("tMeltC", "Melting temperature T_m (°C)", "62", 150),
      posField("dH", "Unfolding enthalpy ΔH_m at T_m (kJ/mol)", "250"),
      posField("kOn", "SPR association rate k_on (M⁻¹s⁻¹)", "100000"),
      posField("kOff", "SPR dissociation rate k_off (s⁻¹)", "0.001"),
      nonNegField("ligandNm", "Free ligand concentration [L] (nM)", "25"),
      nonNegField("screenedN", "Screened variants N", "3000"),
      posField("libraryL", "Library diversity L", "1000"),
    ],
  },
  {
    id: "epigenetics-methylation-gompertz-clock",
    equationTex:
      "\\begin{gathered} \\beta_{\\mathrm{bulk}} = f_1 \\beta_1 + (1 - f_1)\\beta_2, \\quad \\Delta\\beta = \\beta_{\\mathrm{bulk}} - \\beta_1 \\\\ \\beta(n) = \\beta_0\\,p_m^{\\,n}, \\quad \\mathrm{MRDT} = \\frac{\\ln 2}{\\gamma} \\end{gathered}",
    assumptions:
      "Linear two-compartment bulk tissue CpG methylation mixing β_bulk = f₁ β₁ + (1 − f₁) β₂ illustrating cell-type-composition confounding Δβ = β_bulk − β₁ relative to pure cell type 1; uncompensated geometric maintenance-fidelity drift β(n) = β₀ p_mⁿ across n mitotic divisions; and parametric Gompertz exponential hazard doubling MRDT = ln(2)/γ in adult demographic regimes. Limitations: omits multi-cell-type tissue heterogeneity beyond two compartments, copy-number and array-probe technical bias, de novo DNMT3A/3B remethylation and active TET demethylation steady states, age-independent Makeham background mortality, and late-life mortality deceleration. Synthetic epigenetics and geroscience teaching model only — non-operational, not clinical biological-age diagnostics, longevity intervention guidance, or medical prognosis.",
    fields: [
      nonNegField("fracCellType1", "Cell-type-1 fraction f₁ (0–1)", "0.60", 1),
      nonNegField(
        "betaType1",
        "Cell-type-1 CpG methylation β₁ (0–1)",
        "0.85",
        1,
      ),
      nonNegField(
        "betaType2",
        "Cell-type-2 CpG methylation β₂ (0–1)",
        "0.25",
        1,
      ),
      posField(
        "maintenanceFidelity",
        "Per-division maintenance fidelity p_m (0–1)",
        "0.995",
        1,
      ),
      nonNegField("divisions", "Mitotic divisions n", "50"),
      nonNegField("beta0", "Initial methylated fraction β₀ (0–1)", "0.90", 1),
      posField(
        "gompertzRatePerYr",
        "Gompertz mortality slope γ (yr⁻¹)",
        "0.085",
      ),
    ],
  },
  {
    id: "neuro-hodgkin-huxley-cable-length",
    equationTex:
      "\\begin{gathered} \\lambda = \\sqrt{\\frac{r_m}{r_i}} = \\sqrt{\\frac{R_m d}{4 R_i}}, \\quad \\tau_m = R_m C_m, \\quad \\frac{V(x)}{V_0} = e^{-x/\\lambda} \\\\ v_u = k_u\\sqrt{d}, \\quad v_m = k_m d, \\quad \\frac{v_m}{v_u} = \\frac{k_m}{k_u}\\sqrt{d} \\end{gathered}",
    assumptions:
      "Passive infinite uniform cylindrical cable (Rall theory) with membrane resistance per length r_m = R_m/(πd), axial resistance per length r_i = 4R_i/(πd²), length constant λ = √(r_m/r_i) = √(R_m d/(4 R_i)), membrane time constant τ_m = R_m C_m, steady-state electrotonic decay V(x)/V₀ = exp(−x/λ), and classical square-root unmyelinated vs. linear myelinated conduction velocity scaling. Limitations: omits active voltage-gated Na⁺/K⁺ Hodgkin–Huxley channel conductances, synaptic shunting, dendritic branching and spine neck resistance, sealed/killed finite boundary reflections, internodal saltatory spacing, and temperature Q₁₀ kinetics. Synthetic quantitative-neuroscience teaching model only — non-operational, not clinical neurophysiology, neural-implant stimulation safety, or diagnostic EMG/NCV sign-off.",
    fields: [
      posField(
        "rMemOhmCm2",
        "Specific membrane resistance R_m (Ω·cm²)",
        "20000",
      ),
      posField(
        "cMemUfCm2",
        "Specific membrane capacitance C_m (μF/cm²)",
        "1.0",
      ),
      posField(
        "rAxialOhmCm",
        "Axial cytoplasmic resistivity R_i (Ω·cm)",
        "150",
      ),
      posField("diameterUm", "Neurite diameter d (μm)", "2.0"),
      nonNegField("distanceUm", "Axial distance x (μm)", "500"),
      posField("unmyelCoeff", "Unmyelinated scaling k_u (m/(s·μm¹ᐟ²))", "1.0"),
      posField("myelCoeff", "Myelinated scaling k_m (m/(s·μm))", "6.0"),
    ],
  },
  {
    id: "flow-cytometry-compensation-poisson",
    equationTex:
      "\\begin{gathered} \\mathrm{SI} = \\frac{\\mathrm{MFI}_+ - \\mathrm{MFI}_-}{2\\,r\\mathrm{SD}}, \\quad I_{2,\\mathrm{comp}} = I_2 - s_{12} I_1 \\\\ P(0) = e^{-\\lambda}, \\quad P(1) = \\lambda e^{-\\lambda}, \\quad P(\\ge 2) = 1 - (1 + \\lambda)e^{-\\lambda}, \\quad P(\\ge 2 \\mid \\ge 1) = \\frac{P(\\ge 2)}{1 - e^{-\\lambda}} \\end{gathered}",
    assumptions:
      "Single-fluorophore resolution stain index SI = (MFI₊ − MFI₋)/(2 rSD), unidirectional linear two-channel spillover subtraction I₂,comp = I₂ − s₁₂ I₁ (signed compensated values can become negative when photon-counting variance exceeds weak signal), and independent Poisson cell encapsulation into uniform microfluidic droplets at mean loading λ cells/droplet (occupied multiplet rate approaches 0% continuously as λ → 0). Limitations: omits full multi-channel matrix inversion and spillover spreading error (SSE), spectral unmixing autofluorescence vectors, cell clumping/doublet adhesion prior to encapsulation, inertial ordering super-Poisson loading, and sorting drop-delay drift. Synthetic flow-cytometry and single-cell omics teaching model only — non-operational, not clinical immunophenotyping, diagnostic gating, or FACS instrument calibration.",
    fields: [
      nonNegField("posMfi", "Positive population MFI₊ (a.u.)", "12000"),
      nonNegField("negMfi", "Negative population MFI₋ (a.u.)", "400"),
      posField("negRsd", "Negative robust SD rSD (a.u.)", "250"),
      nonNegField(
        "spilloverFrac",
        "Spillover fraction s₁₂ (Ch1→Ch2, 0–1)",
        "0.18",
        1,
      ),
      nonNegField("rawCh1", "Observed raw Ch1 intensity I₁ (a.u.)", "10000"),
      nonNegField("rawCh2", "Observed raw Ch2 intensity I₂ (a.u.)", "2600"),
      nonNegField(
        "lambda",
        "Droplet cell loading λ (cells/droplet)",
        "0.10",
        20,
      ),
      boundedField("totalDroplets", "Total droplets N_drop", "100000", 1),
    ],
  },
];

const specs: StudyTool[] = hydrateCategoryTools("regenerative", categorySpecs);

function calculate(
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
        resultRow("Thermal energy scale kBT", kbt, "pN·nm"),
        resultRow("Fractional extension z/Lc", x),
        resultRow("Entropic stretching force F", force, "pN"),
        resultRow("Low-force entropic stiffness keff", kEff, "pN/nm"),
        resultRow("Kuhn length b", 2 * values.persistenceLength, "nm"),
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
        resultRow("Thermal voltage scale RT/F", rtOverF, "mV"),
        resultRow("Potassium Nernst potential EK", eK, "mV"),
        resultRow("Sodium Nernst potential ENa", eNa, "mV"),
        resultRow("GHK steady-state membrane potential Vm", vGhk, "mV"),
      ];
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
        resultRow("Major/reference allele frequency p", p),
        resultRow("Alternate allele frequency q", q),
        resultRow("Expected homozygotes E(AA)", eAA),
        resultRow("Expected heterozygotes E(Aa)", eAa),
        resultRow("Expected homozygotes E(aa)", eaa),
        resultRow("Observed heterozygosity Hobs", values.nAa / total),
        resultRow("Expected heterozygosity Hexp", 2 * p * q),
      ];
      if (p > 0 && q > 0) {
        const chiSq =
          (values.nAA - eAA) ** 2 / eAA +
          (values.nAa - eAa) ** 2 / eAa +
          (values.naa - eaa) ** 2 / eaa;
        result.push(resultRow("Pearson χ² statistic (1 df)", chiSq));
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
        resultRow("Amplification efficiency E (%)", efficiency * 100, "%"),
        resultRow("Amplification efficiency E (decimal)", efficiency),
        resultRow("Per-cycle amplification factor (1 + E)", ampFactor),
        resultRow("Copy number N(Ct)", copiesAtCt, "copies"),
        resultRow("Log₁₀ copy number log₁₀ N(Ct)", log10Copies, "log₁₀ copies"),
        resultRow("Relative fold-change (1 + E)^(−ΔΔCt)", foldChange, "×"),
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
        resultRow("Hill occupancy θ", theta * 100, "%"),
        resultRow("Predicted expression V", exprV, "a.u."),
        resultRow("Local Hill sensitivity n(1 − θ)", sensitivity),
        resultRow("Switch span log₂(EC₉₀/EC₁₀)", switchSpanLog2, "log₂-fold"),
        resultRow("Karlin–Altschul E-value", eValue),
        resultRow("Benjamini–Hochberg threshold pBH", pBh),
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
        resultRow(
          "Repressed steady-state output Y_unburdened",
          yUnburdened,
          "a.u./min",
        ),
        resultRow("Fold-repression FC", fc, "×"),
        resultRow("Burden-attenuated growth rate g_eff", gEff, "h⁻¹"),
        resultRow("Burden-adjusted circuit output Y_eff", yEff, "a.u./min"),
        resultRow("Fractional growth penalty", growthPenaltyPct, "%"),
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
        resultRow(
          "Two-state Gibbs folding energy ΔG_fold(T)",
          dGFold,
          "kJ/mol",
        ),
        resultRow("Folded protein fraction f_fold", fFoldPct, "%"),
        resultRow("SPR dissociation constant K_D", kDNm, "nM"),
        resultRow("Equilibrium ligand occupancy θ", thetaPct, "%"),
        resultRow("Poisson library coverage P_cov", pCovPct, "%"),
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
        resultRow("Observed bulk methylation β_bulk", betaBulk),
        resultRow(
          "Confounding shift vs. pure cell type 1 (β_bulk − β₁)",
          confoundShift,
        ),
        resultRow("Post-drift methylation β(n) = β₀ p_mⁿ", betaDrift),
        resultRow("Cumulative maintenance loss β₀ − β(n)", maintenanceLoss),
        resultRow("Gompertz Mortality Rate Doubling Time (MRDT)", mrdtYr, "yr"),
      ];
      break;
    }
    case "neuro-hodgkin-huxley-cable-length": {
      const resistRatio = values.rMemOhmCm2 / values.rAxialOhmCm;
      if (!Number.isFinite(resistRatio) || resistRatio <= 0) {
        throw new Error(
          "Passive cable length constant λ exceeds the calculator’s numeric range. Adjust R_m, R_i, or diameter d.",
        );
      }
      const lambdaUm =
        50 * Math.sqrt(resistRatio) * Math.sqrt(values.diameterUm);
      const tauMs = values.rMemOhmCm2 * values.cMemUfCm2 * 1e-3;
      if (
        !Number.isFinite(lambdaUm) ||
        lambdaUm <= 0 ||
        !Number.isFinite(tauMs) ||
        tauMs <= 0
      ) {
        throw new Error(
          "Cable length λ or membrane time constant τ_m exceeds the calculator’s numeric range.",
        );
      }
      const electrotonicX = values.distanceUm / lambdaUm;
      if (!Number.isFinite(electrotonicX)) {
        throw new Error(
          "Electrotonic distance x/λ exceeds the calculator’s numeric range.",
        );
      }
      const attenuationPct = 100 * Math.exp(-electrotonicX);
      const vUnmyel = values.unmyelCoeff * Math.sqrt(values.diameterUm);
      const vMyel = values.myelCoeff * values.diameterUm;
      if (
        !Number.isFinite(vUnmyel) ||
        vUnmyel <= 0 ||
        !Number.isFinite(vMyel)
      ) {
        throw new Error(
          "Conduction velocity scaling exceeds the calculator’s numeric range.",
        );
      }
      const vRatio = vMyel / vUnmyel;
      result = [
        resultRow("Passive cable length constant λ", lambdaUm, "μm"),
        resultRow("Membrane time constant τ_m", tauMs, "ms"),
        resultRow("Electrotonic distance x/λ", electrotonicX),
        resultRow(
          "Steady-state voltage attenuation V(x)/V₀",
          attenuationPct,
          "%",
        ),
        resultRow("Unmyelinated conduction velocity v_u", vUnmyel, "m/s"),
        resultRow("Myelinated conduction velocity v_m", vMyel, "m/s"),
        resultRow("Myelination velocity ratio v_m/v_u", vRatio, "×"),
      ];
      break;
    }
    case "flow-cytometry-compensation-poisson": {
      const stainIndex = (values.posMfi - values.negMfi) / (2 * values.negRsd);
      const compCh2 = values.rawCh2 - values.spilloverFrac * values.rawCh1;
      const lam = values.lambda;
      const p0 = Math.exp(-lam);
      const p1 = lam * p0;
      const pOcc = -Math.expm1(-lam);
      const pMulti =
        lam < 1e-4
          ? 0.5 * lam * lam * (1 - (2 * lam) / 3 + (lam * lam) / 4)
          : Math.max(0, pOcc - p1);
      const pMultiGivenOcc =
        lam === 0
          ? 0
          : lam < 1e-4
            ? (0.5 * lam * (1 - (2 * lam) / 3 + (lam * lam) / 4)) /
              (1 - 0.5 * lam + (lam * lam) / 6)
            : pMulti / pOcc;
      const expectedSinglets = values.totalDroplets * p1;
      result = [
        resultRow("Stain index SI", stainIndex),
        resultRow("Compensated Ch2 intensity I₂,comp", compCh2, "a.u."),
        resultRow("Poisson empty droplet fraction P(0)", p0 * 100, "%"),
        resultRow("Poisson singlet fraction P(1)", p1 * 100, "%"),
        resultRow("Poisson multiplet fraction P(≥2)", pMulti * 100, "%"),
        resultRow(
          "Multiplet rate among occupied droplets P(≥2 | ≥1)",
          pMultiGivenOcc * 100,
          "%",
        ),
        resultRow("Expected captured singlets", expectedSinglets, "cells"),
      ];
      break;
    }
    default:
      throw new Error(`Unknown regenerative-bio study tool: ${tool.id}`);
  }
  return assertFiniteStudyToolResult(result);
}

function buildCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;
  return buildRegenerativeBioCurve(tool, v);
}

export const regenerativeBioSubmodule: StudyToolCategoryModule = {
  category: "regenerative",
  specs,
  calculate,
  buildCurve,
};
