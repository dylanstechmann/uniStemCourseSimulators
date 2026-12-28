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
