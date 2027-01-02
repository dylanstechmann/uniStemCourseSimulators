import { buildRegenerativeDeliveryTissueCurve } from "../studyToolCurves/regenerativeDeliveryTissueCurves";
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
    id: "dlvo-colloid-stability",
    equationTex:
      "\\begin{gathered} \\kappa^{-1} = \\frac{0.304}{\\sqrt{I}}\\;\\text{nm}, \\quad U_{\\text{vdW}} = -\\frac{A_H R}{12 h} \\\\ U_{\\text{el}} = 2\\pi\\varepsilon_0\\varepsilon_r R \\psi_0^2 e^{-\\kappa h} \\end{gathered}",
    assumptions:
      "Derjaguin and linear Debye–Hückel aqueous 298.15 K (εr = 78.4) teaching model for identical spheres with h ≪ R and moderate surface potential. Omits steric PEG brushes, hydration forces, multivalent counterions, and protein corona effects. Teaching model only — not formulation stability, therapeutic delivery, or human-dosing guidance.",
    fields: [
      posField("radius", "Particle radius R (nm)", "50"),
      posField("separation", "Surface-to-surface separation h (nm)", "2"),
      posField("ionicStrength", "1:1 electrolyte ionic strength I (M)", "0.01"),
      boundedField(
        "zetaPotential",
        "Surface / zeta potential ψ₀ (mV)",
        "-30",
        -200,
        200,
      ),
      nonNegField("hamaker", "Hamaker constant AH (×10⁻²⁰ J)", "1"),
    ],
  },
  {
    id: "scaffold-porosity-modulus",
    equationTex:
      "\\begin{gathered} E_0 = E_s(1 - \\phi)^2, \\quad E_{\\text{scaf}}(t) = E_0 e^{-k_d t} \\\\ E_{\\text{total}} = E_{\\text{scaf}}(t) + E_{\\text{tissue}}, \\quad v_D = \\frac{k_0 \\Delta P}{\\mu L} \\end{gathered}",
    assumptions:
      "Open-cell Gibson–Ashby bending scaling (prefactor 1), first-order bulk stiffness decay, Voigt parallel tissue sharing, and creeping-flow Darcy perfusion. Half-life is omitted when kd = 0. Synthetic teaching model only — not an implant specification, fabrication protocol, or clinical performance claim.",
    fields: [
      posField("solidModulus", "Solid strut modulus Es (MPa)", "100"),
      nonNegField("porosity", "Scaffold porosity φ (0 to <1)", "0.8", 0.999),
      nonNegField(
        "decayRate",
        "First-order degradation rate kd (1/day)",
        "0.02",
      ),
      nonNegField("timeDays", "Elapsed degradation time t (days)", "28"),
      nonNegField(
        "tissueModulus",
        "Ingrown tissue modulus Etissue (MPa)",
        "1.5",
      ),
      nonNegField("permeability", "Darcy permeability k0 (×10⁻¹² m²)", "5"),
      nonNegField(
        "pressureDrop",
        "Trans-scaffold pressure drop ΔP (Pa)",
        "200",
      ),
      posField("viscosity", "Fluid viscosity μ (mPa·s)", "1"),
      posField("thickness", "Scaffold thickness L (mm)", "2"),
    ],
  },
  {
    id: "dose-response-hill-binding",
    equationTex:
      "\\begin{gathered} \\theta = \\frac{[L]^{n_H}}{K_d^{n_H} + [L]^{n_H}} \\\\ \\mathrm{p}K_d = -\\log_{10}(K_d\\;\\text{[M]}), \\quad \\frac{\\mathrm{EC}_{90}}{\\mathrm{EC}_{10}} = 81^{1/n_H} \\end{gathered}",
    assumptions:
      "Equilibrium reversible Hill–Langmuir receptor–ligand binding teaching model for synthetic in-vitro assays only. Excludes ligand depletion, receptor reserve, pharmacokinetics, toxicity, and human or clinical dosing.",
    fields: [
      nonNegField("ligand", "Ligand concentration [L] (nM)", "100"),
      posField("kd", "Apparent dissociation constant Kd (nM)", "50"),
      boundedField("hillN", "Hill coefficient nH", "1", 0.1, 10),
      posField(
        "eMax",
        "Maximal synthetic assay response Emax (%)",
        "100",
        1000,
      ),
    ],
  },
  {
    id: "cell-population-doublings-passage",
    equationTex:
      "\\begin{gathered} \\Delta\\mathrm{PDL} = \\log_2\\!\\left(\\frac{N_f}{N_0}\\right), \\quad \\mu = \\frac{\\ln(N_f / N_0)}{\\Delta t} \\\\ t_d = \\frac{\\ln 2}{\\mu}, \\quad \\text{split} = \\frac{N_f}{N_{\\text{seed}}} \\end{gathered}",
    assumptions:
      "Balanced exponential growth accounting over one synthetic passage interval; ignores lag phase, contact inhibition, apoptosis, and viability loss. Doubling time is omitted when Nf ≤ N0. Teaching bookkeeping only — not a laboratory release record or cell-bank certification.",
    fields: [
      posField("initialCells", "Initial seeded cells N0 (×10⁵)", "2"),
      posField("finalCells", "Harvested cells Nf (×10⁵)", "16"),
      posField("elapsedHours", "Culture interval Δt (h)", "72"),
      nonNegField("priorPdl", "Prior cumulative PDL", "10"),
      posField("targetSeed", "Next-passage target seed Nseed (×10⁵)", "2"),
    ],
  },
  {
    id: "viral-vector-moi-poisson",
    equationTex:
      "\\begin{gathered} P(0) = e^{-\\mathrm{MOI}}, \\quad P(\\ge 1) = 1 - e^{-\\mathrm{MOI}}, \\quad P(1) = \\mathrm{MOI}\\,e^{-\\mathrm{MOI}} \\\\ P(\\ge 2) = 1 - (1 + \\mathrm{MOI})e^{-\\mathrm{MOI}}, \\quad P(k) = \\frac{\\mathrm{MOI}^k e^{-\\mathrm{MOI}}}{k!} \\end{gathered}",
    assumptions:
      "Synthetic Poisson teaching model assuming independent, well-mixed, equally susceptible cells without receptor saturation, superinfection exclusion, or vector cytotoxicity. Strictly non-clinical and non-operational — does not supply gene-therapy dosing, clinical vector copy-number release limits, or biosafety protocols.",
    fields: [
      nonNegField("moi", "Multiplicity of infection (MOI)", "1.5", 100),
      boundedField("cellCount", "Cell count Ncells", "1e6", 1),
      boundedField(
        "targetK",
        "Target copy threshold k (integer ≥ 1)",
        "1",
        1,
        100,
      ),
    ],
  },
  {
    id: "nanocarrier-two-compartment-pk",
    equationTex:
      "\\begin{gathered} C_1(t) = A e^{-\\alpha t} + B e^{-\\beta t}, \\quad \\mathrm{AUC}_{0\\to\\infty} = \\frac{A}{\\alpha} + \\frac{B}{\\beta}, \\quad t_{1/2,\\beta} = \\frac{\\ln 2}{\\beta} \\\\ R_F = a N^{3/5}, \\quad \\text{Brush ratio} = \\frac{R_F}{D} \\end{gathered}",
    assumptions:
      "Strictly synthetic teaching two-compartment mass-balance and Flory good-solvent polymer scaling model (RF = a N^(3/5); RF/D > 1 indicates the brush regime in Flory scaling). Omits nonlinear clearance, tissue biodistribution, and biological variability — NOT clinical pharmacokinetics, human dosing, or therapeutic guidance.",
    fields: [
      nonNegField("ampA", "Distribution coefficient A (mg/L)", "60"),
      posField("alpha", "Distribution rate α (1/h)", "1.2"),
      nonNegField("ampB", "Terminal coefficient B (mg/L)", "40"),
      posField("beta", "Terminal elimination rate β (1/h)", "0.15"),
      nonNegField("timeH", "Evaluation time t (h)", "4"),
      posField("monomerLength", "Monomer length a (nm)", "0.35"),
      boundedField("degreeN", "Degree of polymerization N", "45", 1),
      posField("graftSpacing", "Grafting spacing D (nm)", "2.0"),
    ],
  },
  {
    id: "microfluidic-poiseuille-peclet",
    equationTex:
      "\\begin{gathered} R_h = \\frac{12\\mu L}{w h^3}, \\quad \\Delta P = R_h Q, \\quad U = \\frac{Q}{w h}, \\quad \\tau_w = \\frac{6\\mu Q}{w h^2} \\\\ D_h = \\frac{2 w h}{w + h}, \\quad \\mathrm{Re} = \\frac{\\rho U D_h}{\\mu}, \\quad \\mathrm{Pe} = \\frac{U w}{D}, \\quad L_{\\mathrm{mix}} = \\mathrm{Pe}\\,w \\end{gathered}",
    assumptions:
      "Steady, fully developed, incompressible, laminar Newtonian aqueous flow (ρ = 1000 kg/m³) in a rigid rectangular microchannel using the wide-slit parallel-plate resistance approximation (most accurate for shallow channels h ≪ w) and cross-width diffusive mixing scaling Lmix = (U w / D)·w for side-by-side co-flow. Limitations: neglects finite-aspect-ratio sidewall drag correction, PDMS elastic channel swelling, entrance/fitting losses, non-Newtonian shear thinning, and Taylor–Aris dispersion. Synthetic microfluidics teaching model only — non-operational, not medical-device fluidic qualification or cleanroom fabrication sign-off.",
    fields: [
      posField("heightUm", "Channel height h (μm)", "50"),
      posField("widthUm", "Channel width w (μm)", "200"),
      posField("lengthMm", "Channel length L (mm)", "20"),
      posField("flowRateUlMin", "Volumetric flow rate Q (μL/min)", "10"),
      posField("viscosityMPaS", "Dynamic viscosity μ (mPa·s)", "1.0"),
      posField("diffusivityUm2S", "Solute diffusivity D (μm²/s)", "500"),
    ],
  },
  {
    id: "imaging-ct-mri-ultrasound-snr",
    equationTex:
      "\\begin{gathered} \\mathrm{HU} = 1000\\,\\frac{\\mu_t - \\mu_w}{\\mu_w}, \\quad \\frac{I}{I_0} = e^{-\\mu_t L}, \\quad E_1 = e^{-\\mathrm{TR}/T_1} \\\\ \\alpha_E = \\arccos(E_1), \\quad \\frac{S(\\alpha)}{M_0} = \\frac{(1 - E_1)\\sin\\alpha}{1 - E_1\\cos\\alpha}, \\quad R = \\left(\\frac{Z_2 - Z_1}{Z_2 + Z_1}\\right)^2, \\quad T = 1 - R \\end{gathered}",
    assumptions:
      "Monoenergetic narrow-beam Beer–Lambert X-ray attenuation in a uniform slab with CT Hounsfield calibration relative to water attenuation μ_w; ideal completely spoiled gradient-echo (SPGR) steady-state MRI signal assuming T_E ≪ T₂* and uniform B₁ flip angle α; and planar normal-incidence acoustic intensity reflection R and transmission T = 1 − R between two lossless semi-infinite media of acoustic impedances Z₁ and Z₂. Limitations: omits polychromatic X-ray beam hardening, Compton scatter, and CT reconstruction kernels; ignores T₂* decay, incomplete RF spoiling, slice-profile variation, and coil receive sensitivity in MRI; and omits frequency-dependent acoustic attenuation, oblique refraction, diffraction, and ultrasound speckle. Synthetic biomedical-imaging teaching model only — non-operational, not clinical radiology diagnosis, CT/MRI scanner protocol authorization, or medical-device dosimetry certification.",
    fields: [
      nonNegField("muTissueCm", "Tissue linear attenuation μ_t (cm⁻¹)", "0.20"),
      posField("muWaterCm", "Water reference attenuation μ_w (cm⁻¹)", "0.19"),
      nonNegField("pathCm", "X-ray path length L (cm)", "10"),
      posField("t1Ms", "Longitudinal relaxation time T₁ (ms)", "1000"),
      posField("trMs", "Repetition time TR (ms)", "20"),
      nonNegField("flipDeg", "RF excitation flip angle α (°)", "15", 180),
      posField("z1Mrayl", "Medium 1 acoustic impedance Z₁ (MRayl)", "1.63"),
      posField("z2Mrayl", "Medium 2 acoustic impedance Z₂ (MRayl)", "7.8"),
    ],
  },
  {
    id: "cryo-vitrification-warming-osmotic",
    equationTex:
      "\\begin{gathered} \\frac{V}{V_0} = V_b + (1 - V_b)\\frac{M_0}{M}, \\quad S_c = \\frac{B_c}{\\mathrm{CCR}}, \\quad B_w = \\frac{60\\,\\dot{q}_v}{\\rho c_p} \\\\ S_w = \\frac{B_w}{\\mathrm{CWR}}, \\quad \\Delta T_{\\mathrm{rad}} = \\frac{\\dot{q}_v R^2}{6 k} \\; (\\rho c_p = 2.5\\,\\mathrm{J/(cm^3\\cdot K)}) \\end{gathered}",
    assumptions:
      "Ideal Boyle–van ’t Hoff osmotic equilibrium for non-permeating solutes (V_b < 1), lumped critical cooling/warming rate ratios, and quasi-steady spherical heat-conduction gradient with fixed aqueous-CPA volumetric heat capacity ρc_p = 2.5 J/(cm³·K) against a synthetic 40 K glassy-fracture screening reference. Limitations: omits coupled Kedem–Katchalsky CPA permeation, temperature-dependent viscosity/conductivity, latent-heat Stefan fronts, and thermo-mechanical stress concentration. Synthetic cryobiology teaching model only — non-operational, not clinical preservation, organ-transplant, or FDA/AATB tissue-bank certification.",
    fields: [
      nonNegField("vB", "Osmotically inactive fraction V_b (0–1)", "0.25", 1),
      posField("m0Osm", "Isotonic osmolality M₀ (mOsm/kg)", "300"),
      posField("mExtOsm", "External osmolality M (mOsm/kg)", "900"),
      posField("coolRateCMin", "Applied cooling rate B_c (°C/min)", "120"),
      posField("ccrCMin", "CPA critical cooling rate CCR (°C/min)", "25"),
      posField("cwrCMin", "CPA critical warming rate CWR (°C/min)", "60"),
      posField("sarWcm3", "Volumetric nanowarming power q_v (W/cm³)", "4.0"),
      posField("radiusMm", "Sample sphere radius R (mm)", "5.0"),
      posField("kGlassWmK", "Vitrified conductivity k (W/(m·K))", "0.5"),
    ],
  },
  {
    id: "pkpd-two-compartment-emax",
    equationTex:
      "\\begin{gathered} k_{10} = \\frac{CL}{V_1}, \\quad k_{12} = \\frac{Q}{V_1}, \\quad k_{21} = \\frac{Q}{V_2}, \\quad \\alpha,\\beta = \\frac{(k_{10} + k_{12} + k_{21}) \\pm \\sqrt{\\Delta}}{2} \\\\ C_1(t) = A e^{-\\alpha t} + B e^{-\\beta t}, \\quad V_{ss} = V_1 + V_2, \\quad \\mathrm{AUC}_{0\\to\\infty} = \\frac{D}{CL}, \\quad E(t) = \\frac{E_{\\max}\\,C_1(t)^n}{EC_{50}^n + C_1(t)^n} \\end{gathered}",
    assumptions:
      "Exact linear two-compartment IV bolus pharmacokinetic solution (central elimination CL from V₁ and reversible intercompartmental clearance Q between V₁ and V₂, yielding exact macro exponents α > k₂₁ > β > 0 and steady-state volume V_ss = V₁ + V₂) coupled to an instantaneous direct-effect Hill E_max pharmacodynamic curve. Limitations: omits oral absorption lag and first-pass metabolism, Michaelis–Menten nonlinear clearance, plasma-protein binding shifts, effect-compartment hysteresis (k_e0), target-mediated drug disposition (TMDD), active metabolites, and inter-individual variability. Synthetic probe teaching model only — non-operational, NOT human clinical pharmacokinetics, therapeutic dosing, or medical guidance.",
    fields: [
      posField("doseMg", "Synthetic IV bolus dose D (mg)", "100"),
      posField("v1L", "Central volume V₁ (L)", "10"),
      posField("clLh", "Elimination clearance CL (L/h)", "2.5"),
      posField("qLh", "Intercompartmental clearance Q (L/h)", "5.0"),
      posField("v2L", "Peripheral volume V₂ (L)", "25"),
      posField("eMaxPct", "Hill maximal effect E_max (%)", "100", 1000),
      posField("ec50MgL", "Half-maximal concentration EC₅₀ (mg/L)", "2.0"),
      boundedField("hillN", "Hill coefficient n", "1.5", 0.1, 10),
      nonNegField("timeH", "Evaluation time t (h)", "6"),
    ],
  },
  {
    id: "hydrogel-flory-rehner-bioink-shear",
    equationTex:
      "\\begin{gathered} Q_v = \\frac{1}{v_{2,s}}, \\quad \\xi = v_{2,s}^{-1/3}\\, l \\sqrt{\\frac{2 C_n M_c}{M_r}}, \\quad C_d = \\max\\!\\left(0,\\; D_p \\ln\\frac{E}{E_c}\\right) \\\\ \\dot{\\gamma}_{w,\\mathrm{app}} = \\frac{4 Q}{\\pi R^3}, \\quad \\dot{\\gamma}_w = \\frac{3n + 1}{4n}\\,\\dot{\\gamma}_{w,\\mathrm{app}}, \\quad \\tau_w = K\\,\\dot{\\gamma}_w^{\\,n}, \\quad v_{\\mathrm{mean}} = \\frac{Q}{\\pi R^2} \\end{gathered}",
    assumptions:
      "Equilibrium Canal–Peppas hydrogel mesh size ξ = v₂,s^(−1/3)·l·√(2 C_n M_c / M_r) (using the two-backbone-bonds-per-repeat-unit convention and volumetric swelling ratio Q_v = 1/v₂,s), Jacobs Beer–Lambert DLP photopolymerization working curve C_d = max(0, D_p ln(E/E_c)) (zero cure below critical gelation exposure E_c), and steady fully developed isothermal laminar power-law (zero-yield-stress Herschel–Bulkley) capillary extrusion through a rigid cylindrical nozzle with Weissenberg–Rabinowitsch wall shear correction γ̇_w = ((3n + 1)/(4n))·(4Q/(πR³)). Limitations: omits Flory–Huggins χ(v₂,s) interaction solving, non-ideal dangling chain ends and entanglements, oxygen inhibition and radical diffusion blurring in DLP curing, finite bioink yield stress τ₀ and wall slip, extensional entry pressure drop in tapered nozzles, and cell-viability exposure-duration coupling. Synthetic polymer and biofabrication teaching model only — non-operational, not clinical bioprinting, implant qualification, or medical-device sterilization sign-off.",
    fields: [
      posField("v2s", "Swollen polymer volume fraction v₂,s (0–1)", "0.08", 1),
      posField("mcGmol", "Crosslink molar mass M_c (g/mol)", "4400"),
      posField("mrGmol", "Repeat-unit molar mass M_r (g/mol)", "44"),
      posField("cN", "Flory characteristic ratio C_n", "4.0"),
      posField("bondLengthNm", "Backbone bond length l (nm)", "0.146"),
      posField("dpUm", "DLP penetration depth D_p (μm)", "120"),
      posField("ecMjCm2", "Critical exposure E_c (mJ/cm²)", "12"),
      posField("doseMjCm2", "Applied exposure dose E (mJ/cm²)", "30"),
      posField("consistencyK", "Bioink consistency K (Pa·sⁿ)", "8.0"),
      posField("flowIndexN", "Power-law flow index n (0 < n ≤ 2)", "0.45", 2),
      posField("flowRateUlS", "Extrusion flow rate Q (μL/s)", "5.0"),
      posField("nozzleRadiusUm", "Nozzle inner radius R (μm)", "200"),
    ],
  },
  {
    id: "bioreactor-kla-otr",
    equationTex:
      "\\begin{gathered} k_L a = C\\left(\\frac{P}{V}\\right)^{\\alpha} v_s^{\\beta}, \\quad \\mathrm{OTR} = 3600\\,k_L a\\,(C^{*} - C_L) \\\\ \\mathrm{OUR} = q_{O_2} X, \\quad X_{\\max} = \\frac{\\mathrm{OTR}}{q_{O_2}}, \\quad \\left(\\frac{P}{V}\\right)_{\\mathrm{crit}} = \\left[\\frac{\\mathrm{OUR}}{3600\\,(C^{*} - C_L)\\,C\\,v_s^{\\beta}}\\right]^{1/\\alpha} \\end{gathered}",
    assumptions:
      "Van ’t Riet style empirical correlation kLa = C (P/V)^α v_s^β for a coalescing air–water system (C = 0.026, α = 0.4, β = 0.5 for P/V in W/m³ and v_s in m/s, giving kLa in s⁻¹), paired with steady-state oxygen transfer OTR = 3600 kLa (C* − C_L) and constant specific oxygen uptake qO2. Limitations: the correlation constants are fluid-, sparger- and scale-specific; the model ignores bubble-size distributions, coalescence inhibitors, headspace aeration, oxygen-enrichment, and transient dissolved-oxygen dynamics, and treats C* as a fixed temperature- and medium-dependent saturation value. Synthetic bioprocess teaching model only — non-operational, not a scale-up guarantee, cGMP process validation, or bioreactor release decision.",
    fields: [
      posField(
        "powerPerVolume",
        "Agitated power per volume P/V (W/m³)",
        "1000",
      ),
      posField(
        "superficialVelocity",
        "Sparger superficial gas velocity v_s (m/s)",
        "0.01",
      ),
      posField("correlationC", "Correlation constant C (s⁻¹)", "0.026"),
      boundedField("exponentPower", "Power exponent α", "0.4", 0.05, 2),
      boundedField("exponentVelocity", "Gas-velocity exponent β", "0.5", 0, 2),
      posField(
        "saturationConc",
        "Saturation DO concentration C* (mmol/L)",
        "0.2",
      ),
      nonNegField(
        "dissolvedConc",
        "Bulk dissolved oxygen C_L (mmol/L)",
        "0.04",
      ),
      posField("specificOur", "Specific oxygen uptake qO2 (mmol/(gDW·h))", "6"),
      posField("cellDensity", "Viable cell density X (gDW/L)", "4"),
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
        resultRow("Aqueous Debye length κ⁻¹", debyeNm, "nm"),
        resultRow("Electrostatic repulsion Uel", uElKbt, "kBT"),
        resultRow("van der Waals attraction UvdW", uVdwKbt, "kBT"),
        resultRow("Net DLVO potential Unet", uElKbt + uVdwKbt, "kBT"),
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
        resultRow("Initial scaffold modulus E0", e0, "MPa"),
        resultRow("Degraded scaffold modulus Escaf(t)", eScaf, "MPa"),
        resultRow("Parallel composite modulus Etotal", eTotal, "MPa"),
        resultRow("Darcy superficial velocity vD", darcyVelocityMmS, "mm/s"),
      ];
      if (values.decayRate > 0) {
        result.push(
          resultRow(
            "Scaffold modulus half-life",
            Math.LN2 / values.decayRate,
            "days",
          ),
        );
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
        resultRow("Fractional receptor occupancy θ", theta * 100, "%"),
        resultRow("Synthetic assay response E", values.eMax * theta, "%"),
        resultRow("Affinity index pKd", pKd),
        resultRow("Dynamic-range ratio EC90/EC10", spanRatio),
      ];
      break;
    }
    case "cell-population-doublings-passage": {
      const ratio = values.finalCells / values.initialCells;
      const deltaPdl = Math.log2(ratio);
      const mu = Math.log(ratio) / values.elapsedHours;
      const splitRatio = values.finalCells / values.targetSeed;
      result = [
        resultRow("Population doublings ΔPDL", deltaPdl),
        resultRow("Updated cumulative PDL", values.priorPdl + deltaPdl),
        resultRow("Specific growth rate μ", mu, "1/h"),
      ];
      if (values.finalCells > values.initialCells) {
        result.push(
          resultRow(
            "Population doubling time td",
            values.elapsedHours / deltaPdl,
            "h",
          ),
        );
      }
      result.push(resultRow("Next-passage split ratio Nf/Nseed", splitRatio));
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
        resultRow("Zero-copy fraction P(0)", p0 * 100, "%"),
        resultRow("Transduced fraction 1 − e^(−MOI)", pTransduced * 100, "%"),
        resultRow("Single-copy fraction P(1)", p1 * 100, "%"),
        resultRow("Multi-copy fraction P(≥2)", pMulti * 100, "%"),
        resultRow("Exact k-copy fraction P(k)", pK * 100, "%"),
        resultRow(
          "Expected transduced cells",
          values.cellCount * pTransduced,
          "cells",
        ),
        resultRow(
          "Expected multi-copy cells",
          values.cellCount * pMulti,
          "cells",
        ),
        resultRow(
          "Expected exact k-copy cells",
          values.cellCount * pK,
          "cells",
        ),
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
        resultRow("Synthetic concentration C₁(t)", c1, "mg/L"),
        resultRow("Total synthetic exposure AUC₀→∞", auc, "mg·h/L"),
        resultRow("Terminal half-life t₁/₂,β", tHalfBeta, "h"),
        resultRow("Flory radius RF = a N^(3/5)", floryRadius, "nm"),
        resultRow("PEG brush ratio RF/D (>1 brush)", brushRatio),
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
        resultRow("Slit hydraulic resistance Rh", rhKpaSPerUl, "kPa·s/μL"),
        resultRow("Pressure drop ΔP", deltaPKpa, "kPa"),
        resultRow("Mean channel velocity U", uMmS, "mm/s"),
        resultRow("Wall shear stress τw", tauWPa, "Pa"),
        resultRow("Reynolds number Re (aqueous)", re),
        resultRow("Péclet number Pe = U w/D", pe),
        resultRow("Diffusive mixing length Lmix = Pe·w", lMixMm, "mm"),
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
        resultRow("CT Hounsfield Unit HU", hu, "HU"),
        resultRow("X-ray Beer–Lambert transmission I/I₀", xrayTransPct, "%"),
        resultRow("MRI SPGR Ernst angle α_E", ernstDeg, "°"),
        resultRow("Relative SPGR signal S(α)/M₀", spgrSignal),
        resultRow("Ultrasound intensity reflection R", reflPct, "%"),
        resultRow("Ultrasound intensity transmission T", transPct, "%"),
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
        resultRow("Relative equilibrium cell volume V/V₀", vRel),
        resultRow("Osmotic volume change ΔV/V₀", deltaVPct, "%"),
        resultRow("Cooling vitrification margin B_c/CCR", coolMargin, "×"),
        resultRow("Adiabatic nanowarming rate B_w", warmRateCMin, "°C/min"),
        resultRow("Warming vitrification margin B_w/CWR", warmMargin, "×"),
        resultRow("Spherical conduction gradient ΔT_rad", deltaTRad, "K"),
        resultRow("Radius at 40 K screening gradient R_40", rLimit40Mm, "mm"),
      ];
      break;
    }
    case "pkpd-two-compartment-emax": {
      const k10 = values.clLh / values.v1L;
      const k12 = values.qLh / values.v1L;
      const k21 = values.qLh / values.v2L;
      const sumK = k10 + k12 + k21;
      const prodK = k10 * k21;
      const disc = (k10 - k21) * (k10 - k21) + k12 * (k12 + 2 * k10 + 2 * k21);
      if (
        !Number.isFinite(sumK) ||
        !Number.isFinite(prodK) ||
        !Number.isFinite(disc) ||
        disc <= 0
      ) {
        throw new Error(
          "Two-compartment rate constants exceed the calculator’s numeric range. Adjust CL, Q, V₁, or V₂.",
        );
      }
      const alpha = 0.5 * (sumK + Math.sqrt(disc));
      const beta = prodK / alpha;
      const diff = alpha - beta;
      if (
        !Number.isFinite(alpha) ||
        !Number.isFinite(beta) ||
        beta <= 0 ||
        !Number.isFinite(diff) ||
        diff <= 0
      ) {
        throw new Error(
          "Macro rate constants α and β underflow or overflow in double precision. Adjust CL, Q, V₁, or V₂.",
        );
      }
      const c0 = values.doseMg / values.v1L;
      const ampA = (c0 * (alpha - k21)) / diff;
      const ampB = (c0 * (k21 - beta)) / diff;
      const c1 =
        ampA * Math.exp(-alpha * values.timeH) +
        ampB * Math.exp(-beta * values.timeH);
      let effectPct = 0;
      if (c1 > 0) {
        if (c1 >= values.ec50MgL) {
          effectPct =
            values.eMaxPct / (1 + (values.ec50MgL / c1) ** values.hillN);
        } else {
          const rn = (c1 / values.ec50MgL) ** values.hillN;
          effectPct = (values.eMaxPct * rn) / (1 + rn);
        }
      }
      const tHalfBeta = Math.LN2 / beta;
      const vSs = values.v1L + values.v2L;
      const aucInf = values.doseMg / values.clLh;
      result = [
        resultRow("Distribution macro rate constant α", alpha, "h⁻¹"),
        resultRow("Terminal macro rate constant β", beta, "h⁻¹"),
        resultRow("Terminal half-life t₁/₂,β", tHalfBeta, "h"),
        resultRow("Steady-state volume V_ss = V₁ + V₂", vSs, "L"),
        resultRow("Total exposure AUC₀→∞ = D/CL", aucInf, "mg·h/L"),
        resultRow("Central concentration C₁(t)", c1, "mg/L"),
        resultRow("Hill pharmacodynamic effect E(t)", effectPct, "%"),
      ];
      break;
    }
    case "hydrogel-flory-rehner-bioink-shear": {
      const qv = 1 / values.v2s;
      const chainRatio = (2 * values.cN * values.mcGmol) / values.mrGmol;
      if (!Number.isFinite(chainRatio) || chainRatio <= 0) {
        throw new Error(
          "Hydrogel chain ratio 2·C_n·M_c/M_r exceeds the calculator’s numeric range.",
        );
      }
      const meshSizeNm =
        values.v2s ** (-1 / 3) * values.bondLengthNm * Math.sqrt(chainRatio);
      const cureDepthUm =
        values.doseMjCm2 > values.ecMjCm2
          ? values.dpUm * Math.log(values.doseMjCm2 / values.ecMjCm2)
          : 0;
      const rM = values.nozzleRadiusUm * 1e-6;
      const qM3S = values.flowRateUlS * 1e-9;
      const meanVelMmS = (qM3S / (Math.PI * rM * rM)) * 1e3;
      const gammaAppS = (4 * qM3S) / (Math.PI * rM * rM * rM);
      const rabinowitsch =
        (3 * values.flowIndexN + 1) / (4 * values.flowIndexN);
      const gammaTrueS = rabinowitsch * gammaAppS;
      const wallShearPa = values.consistencyK * gammaTrueS ** values.flowIndexN;
      result = [
        resultRow("Volumetric swelling ratio Q_v = 1/v₂,s", qv),
        resultRow("Estimated hydrogel mesh size ξ", meshSizeNm, "nm"),
        resultRow("Beer–Lambert DLP cure depth C_d", cureDepthUm, "μm"),
        resultRow("Apparent wall shear rate γ̇_w,app", gammaAppS, "s⁻¹"),
        resultRow("Rabinowitsch true wall shear rate γ̇_w", gammaTrueS, "s⁻¹"),
        resultRow("Power-law nozzle wall shear stress τ_w", wallShearPa, "Pa"),
        resultRow("Mean extrusion velocity v_mean", meanVelMmS, "mm/s"),
      ];
      break;
    }
    case "bioreactor-kla-otr": {
      const klaS =
        values.correlationC *
        values.powerPerVolume ** values.exponentPower *
        values.superficialVelocity ** values.exponentVelocity;
      if (!Number.isFinite(klaS) || klaS <= 0) {
        throw new Error(
          "kLa from the power-per-volume correlation underflows or exceeds the calculator’s numeric range.",
        );
      }
      if (values.dissolvedConc >= values.saturationConc) {
        throw new Error(
          "Bulk dissolved oxygen C_L must stay below the saturation concentration C*.",
        );
      }
      const driving = values.saturationConc - values.dissolvedConc;
      const klaH = klaS * 3600;
      const otr = klaH * driving;
      const our = values.specificOur * values.cellDensity;
      const base =
        our /
        3600 /
        driving /
        values.correlationC /
        values.superficialVelocity ** values.exponentVelocity;
      const pCrit = base ** (1 / values.exponentPower);
      if (!Number.isFinite(otr) || !Number.isFinite(pCrit) || pCrit <= 0) {
        throw new Error(
          "Required agitation P/V exceeds the calculator’s numeric range; adjust the correlation constants or driving force.",
        );
      }
      result = [
        resultRow("Volumetric mass-transfer coefficient kLa (s⁻¹)", klaS),
        resultRow("Volumetric mass-transfer coefficient kLa (h⁻¹)", klaH),
        resultRow("Oxygen transfer rate OTR", otr, "mmol/(L·h)"),
        resultRow("Oxygen uptake rate OUR", our, "mmol/(L·h)"),
        resultRow("OTR / OUR margin", otr / our, "×"),
        resultRow(
          "Maximum sustainable cell density X_max",
          otr / values.specificOur,
          "gDW/L",
        ),
        resultRow("Agitation needed to match OUR", pCrit, "W/m³"),
      ];
      break;
    }
    default:
      throw new Error(
        `Unknown regenerative-delivery-tissue study tool: ${tool.id}`,
      );
  }
  return assertFiniteStudyToolResult(result);
}

function buildCurve(
  tool: StudyTool,
  input: Record<string, string>,
): StudyToolCurve | null {
  const v = parseValues(tool, input);
  if (!v) return null;
  return buildRegenerativeDeliveryTissueCurve(tool, v);
}

export const regenerativeDeliveryTissueSubmodule: StudyToolCategoryModule = {
  category: "regenerative",
  specs,
  calculate,
  buildCurve,
};
