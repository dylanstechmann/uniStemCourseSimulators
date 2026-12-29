import type { BenchRun } from "../../types";
import {
  adaptiveThemeStroke,
  booleanField,
  latestActionEntry,
  numericField,
  panelMap,
  parseRegexNumber,
  stringField,
  themeFill,
  themeInk,
  type BadgeState,
  type SchematicView,
  type StatusBadge,
} from "./shared";

function numberArrayField(
  data: Record<string, unknown> | undefined,
  key: string,
): number[] {
  const value = data?.[key];
  if (!Array.isArray(value)) return [];
  return value.filter(
    (item): item is number => typeof item === "number" && Number.isFinite(item),
  );
}

function stringArrayField(
  data: Record<string, unknown> | undefined,
  key: string,
): string[] {
  const value = data?.[key];
  if (!Array.isArray(value)) return [];
  return value.filter((item): item is string => typeof item === "string");
}

function numberRecordField(
  data: Record<string, unknown> | undefined,
  key: string,
): Record<string, number> {
  const value = data?.[key];
  if (!value || typeof value !== "object" || Array.isArray(value)) return {};
  const out: Record<string, number> = {};
  for (const [k, v] of Object.entries(value as Record<string, unknown>)) {
    if (typeof v === "number" && Number.isFinite(v)) {
      out[k] = v;
    }
  }
  return out;
}

function fmtSci(value: number): string {
  if (value === 0) return "0";
  const abs = Math.abs(value);
  if (abs >= 0.01 && abs < 1000) return value.toFixed(2);
  return value.toExponential(1);
}

function fmtPval(p: number): string {
  if (p < 0.001) return p.toExponential(1);
  return p.toFixed(3);
}

/* 1. AFM Nanoindentation & Cell-Traction Mechanobiology Triage -------------- */

export function buildAfmMechanobiologyView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic AFM & cell-traction bench");
  const thermalRow =
    bench.get("Optical lever & thermal tune") ?? "not aligned / not tuned";
  const glassRow =
    bench.get("Hard-glass InvOLS check") ?? "unverified (preset 42.0 nm/V)";
  const baselineRow = bench.get("Baseline Hertz indentation") ?? "not measured";
  const tfmRow = bench.get("Cell traction (TFM beads)") ?? "not measured";
  const recalRow = bench.get("Glass InvOLS recalibration") ?? "not run";
  const depthRow = bench.get("Depth probe (200 vs 1200 nm)") ?? "not run";
  const hystRow = bench.get("Retract hysteresis & BSA") ?? "not run";
  const piezoRow =
    bench.get("Z-piezo head & SLD laser") ?? "idle (head staged above dish)";

  const thermalEvent = latestActionEntry(
    run.log,
    "align_laser_and_thermal_tune",
  )?.events.find((e) => e.kind === "readout");
  const glassEvent = latestActionEntry(
    run.log,
    "verify_invols_on_glass",
  )?.events.find((e) => e.kind === "readout");
  const baselineEvent = latestActionEntry(
    run.log,
    "measure_cell_gel_indentation",
  )?.events.find((e) => e.kind === "readout");
  const tfmEvent = latestActionEntry(
    run.log,
    "measure_cell_traction_tfm",
  )?.events.find((e) => e.kind === "readout");
  const recalEvent = latestActionEntry(
    run.log,
    "recalibrate_invols_on_glass",
  )?.events.find((e) => e.kind === "readout");
  const depthEvent = latestActionEntry(
    run.log,
    "run_depth_dependence_probe",
  )?.events.find((e) => e.kind === "readout");
  const hystEvent = latestActionEntry(
    run.log,
    "inspect_retract_hysteresis_and_bsa_passivation",
  )?.events.find((e) => e.kind === "readout");
  const parkEvent = latestActionEntry(
    run.log,
    "retract_and_park_piezo_head",
  )?.events.find((e) => e.kind === "info");

  const thermalTuned =
    thermalRow !== "not aligned / not tuned" || Boolean(thermalEvent);
  const glassVerified =
    !glassRow.startsWith("unverified") || Boolean(glassEvent);
  const recalRun = recalRow !== "not run" || Boolean(recalEvent);
  const recalCorrected =
    recalRun &&
    (booleanField(recalEvent?.data, "invols_miscalibration_corrected") ===
      true ||
      recalRow.includes("(recovered)"));

  const kcApp =
    numericField(recalEvent?.data, "calibrated_kc_n_m") ??
    numericField(thermalEvent?.data, "apparent_kc_n_m") ??
    parseRegexNumber(thermalRow, /k_c\s+(\d+(?:\.\d+)?)/);
  const kcOffSpec =
    !recalCorrected &&
    thermalTuned &&
    (booleanField(thermalEvent?.data, "kc_in_spec") === false ||
      thermalRow.includes("off spec"));

  const measuredGlassInvols =
    numericField(recalEvent?.data, "calibrated_invols_nm_v") ??
    numericField(glassEvent?.data, "measured_glass_invols_nm_v") ??
    parseRegexNumber(glassRow, /(\d+(?:\.\d+)?)\s*nm\/V/);
  const glassRatio =
    numericField(recalEvent?.data, "correction_ratio") ??
    numericField(glassEvent?.data, "invols_ratio") ??
    parseRegexNumber(glassRow, /\((\d+(?:\.\d+)?)×/);
  const glassMismatch =
    !recalCorrected &&
    glassVerified &&
    (booleanField(glassEvent?.data, "invols_matched") === false ||
      glassRow.includes("mismatch"));

  const baselineMeasured =
    baselineRow !== "not measured" || Boolean(baselineEvent);
  const eApp =
    numericField(baselineEvent?.data, "apparent_modulus_kpa") ??
    parseRegexNumber(baselineRow, /E_app\s+(\d+(?:\.\d+)?)/);
  const depthNm =
    numericField(baselineEvent?.data, "indentation_nm") ??
    parseRegexNumber(baselineRow, /at\s+(\d+(?:\.\d+)?)\s*nm/);
  const hertzR2 =
    numericField(baselineEvent?.data, "hertz_r2") ??
    parseRegexNumber(baselineRow, /R²\s+(\d+(?:\.\d+)?)/);
  const excessiveDepth =
    baselineMeasured &&
    (booleanField(baselineEvent?.data, "excessive_depth") === true ||
      (depthNm !== null && depthNm > 1000));
  const depthInBand =
    baselineMeasured &&
    (booleanField(baselineEvent?.data, "depth_in_band") ??
      (depthNm !== null ? depthNm >= 400 && depthNm <= 800 : true));
  const eElevated = baselineMeasured && eApp !== null && eApp > 4.2 * 1.25;
  const r2Poor = baselineMeasured && hertzR2 !== null && hertzR2 < 0.94;

  const tfmMeasured = tfmRow !== "not measured" || Boolean(tfmEvent);
  const tRms =
    numericField(tfmEvent?.data, "rms_traction_pa") ??
    parseRegexNumber(tfmRow, /T_rms\s+(\d+(?:\.\d+)?)/);
  const uRms =
    numericField(tfmEvent?.data, "rms_bead_disp_um") ??
    parseRegexNumber(tfmRow, /u_rms\s+(\d+(?:\.\d+)?)/);
  const beadsClamped =
    tfmMeasured &&
    (booleanField(tfmEvent?.data, "beads_clamped") === true ||
      tfmRow.includes("clamped"));
  const tractionElevated =
    tfmMeasured &&
    !beadsClamped &&
    (booleanField(tfmEvent?.data, "traction_elevated") === true ||
      tfmRow.includes("inflated"));

  const recalVerifE =
    numericField(recalEvent?.data, "verification_e_app_kpa") ??
    parseRegexNumber(recalRow, /E_app\s+(\d+(?:\.\d+)?)/);

  const depthProbeRun = depthRow !== "not run" || Boolean(depthEvent);
  const e200 =
    numericField(depthEvent?.data, "e_app_200_kpa") ??
    parseRegexNumber(depthRow, /E200\s+(\d+(?:\.\d+)?)/);
  const e1200 =
    numericField(depthEvent?.data, "e_app_1200_kpa") ??
    parseRegexNumber(depthRow, /E1200\s+(\d+(?:\.\d+)?)/);
  const stiffRatio =
    numericField(depthEvent?.data, "stiffening_ratio") ??
    parseRegexNumber(depthRow, /\((\d+(?:\.\d+)?)×/);
  const gelThicknessUm =
    numericField(depthEvent?.data, "measured_gel_thickness_um") ??
    parseRegexNumber(depthRow, /h\s+(\d+(?:\.\d+)?)\s*µm/);
  const deltaOverH =
    numericField(depthEvent?.data, "delta_over_h_1200") ??
    parseRegexNumber(depthRow, /δ\/h\s+(\d+(?:\.\d+)?)/);
  const bottomingDetected =
    depthProbeRun &&
    (booleanField(depthEvent?.data, "bottoming_detected") === true ||
      (stiffRatio !== null &&
        stiffRatio >= 1.25 &&
        deltaOverH !== null &&
        deltaOverH > 0.15));

  const hystRun = hystRow !== "not run" || Boolean(hystEvent);
  const prePulloff =
    numericField(hystEvent?.data, "pre_bsa_pulloff_nn") ??
    parseRegexNumber(hystRow, /pull-off\s+(-?\d+(?:\.\d+)?)/);
  const preHyst =
    numericField(hystEvent?.data, "pre_bsa_hysteresis_pct") ??
    parseRegexNumber(hystRow, /hyst\s+(\d+(?:\.\d+)?)%/);
  const postBsaE =
    numericField(hystEvent?.data, "post_bsa_e_app_kpa") ??
    parseRegexNumber(hystRow, /BSA E_app\s+(\d+(?:\.\d+)?)/);
  const adhesionCleared =
    hystRun &&
    (booleanField(hystEvent?.data, "adhesion_cleared") === true ||
      hystRow.includes("(cleared)"));
  const adhesionFlagged =
    hystRun &&
    (booleanField(hystEvent?.data, "adhesion_flagged") === true ||
      adhesionCleared ||
      (prePulloff !== null && Math.abs(prePulloff) >= 0.5) ||
      (preHyst !== null && preHyst >= 18));

  const piezoParked =
    booleanField(parkEvent?.data, "piezo_parked") === true ||
    piezoRow.startsWith("parked");
  const piezoActive =
    !piezoParked &&
    (piezoRow.startsWith("active") ||
      thermalTuned ||
      glassVerified ||
      baselineMeasured ||
      tfmMeasured ||
      recalRun ||
      depthProbeRun ||
      hystRun);

  const leverState: BadgeState =
    kcOffSpec || glassMismatch
      ? "alert"
      : thermalTuned && glassVerified
        ? "ok"
        : thermalTuned || glassVerified
          ? "warn"
          : "neutral";
  const hertzState: BadgeState = !baselineMeasured
    ? "neutral"
    : excessiveDepth || r2Poor || eElevated
      ? "alert"
      : !depthInBand
        ? "warn"
        : "ok";
  const tfmState: BadgeState = !tfmMeasured
    ? "neutral"
    : beadsClamped || tractionElevated
      ? "alert"
      : "ok";
  const probesDone =
    (recalRun ? 1 : 0) + (depthProbeRun ? 1 : 0) + (hystRun ? 1 : 0);
  const probeState: BadgeState =
    probesDone === 0
      ? "neutral"
      : recalCorrected || bottomingDetected || adhesionFlagged
        ? "alert"
        : "ok";
  const piezoState: BadgeState = piezoParked
    ? "ok"
    : piezoActive
      ? "warn"
      : "neutral";

  const badges: StatusBadge[] = [
    {
      label:
        kcOffSpec || glassMismatch
          ? `Lever/InvOLS: k_c ${kcApp !== null ? `${kcApp.toFixed(3)} N/m` : "off-spec"} · ${measuredGlassInvols !== null ? `${measuredGlassInvols.toFixed(1)} nm/V` : "mismatch"} (MISMATCH)`
          : recalCorrected
            ? `Lever/InvOLS: ${measuredGlassInvols !== null ? `${measuredGlassInvols.toFixed(1)} nm/V` : "recal"} · k_c ${kcApp !== null ? `${kcApp.toFixed(3)} N/m` : "0.045"} (RECAL OK)`
            : thermalTuned && glassVerified
              ? `Lever/InvOLS: k_c ${kcApp !== null ? `${kcApp.toFixed(3)} N/m` : "0.045"} · ${measuredGlassInvols !== null ? `${measuredGlassInvols.toFixed(1)} nm/V` : "42.0 nm/V"}`
              : thermalTuned
                ? `Lever: k_c ${kcApp !== null ? `${kcApp.toFixed(3)} N/m` : "tuned"} · Glass pending`
                : "Lever/InvOLS: not aligned",
      state: leverState,
    },
    {
      label: !baselineMeasured
        ? "Hertz E_app: not measured"
        : excessiveDepth
          ? `Hertz: E_app ${eApp !== null ? `${eApp.toFixed(2)} kPa` : "—"} @ ${depthNm !== null ? `${depthNm.toFixed(0)} nm` : ">1000 nm"} (OVER-DEPTH)`
          : eElevated || r2Poor
            ? `Hertz: E_app ${eApp !== null ? `${eApp.toFixed(2)} kPa` : "high"} · R² ${hertzR2 !== null ? hertzR2.toFixed(3) : "—"} (${r2Poor ? "NON-HERTZIAN" : "ELEVATED"})`
            : `Hertz: E_app ${eApp !== null ? `${eApp.toFixed(2)} kPa` : "4.2"} @ ${depthNm !== null ? `${depthNm.toFixed(0)} nm` : "600 nm"} · R² ${hertzR2 !== null ? hertzR2.toFixed(3) : "—"}`,
      state: hertzState,
    },
    {
      label: !tfmMeasured
        ? "TFM beads: not measured"
        : beadsClamped
          ? `TFM: u_rms ${uRms !== null ? `${uRms.toFixed(2)} µm` : "<0.35"} · T_rms ${tRms !== null ? `${tRms.toFixed(0)} Pa` : "—"} (CLAMPED)`
          : tractionElevated
            ? `TFM: T_rms ${tRms !== null ? `${tRms.toFixed(0)} Pa` : "high"} · u_rms ${uRms !== null ? `${uRms.toFixed(2)} µm` : "0.50"} (INFLATED)`
            : `TFM: T_rms ${tRms !== null ? `${tRms.toFixed(0)} Pa` : "340 Pa"} · u_rms ${uRms !== null ? `${uRms.toFixed(2)} µm` : "0.50 µm"}`,
      state: tfmState,
    },
    {
      label:
        probesDone === 0
          ? "Probes: recal / depth / BSA pending"
          : bottomingDetected
            ? `Depth 200→1200: ${stiffRatio !== null ? `${stiffRatio.toFixed(2)}×` : ">1.25×"} · δ/h ${deltaOverH !== null ? deltaOverH.toFixed(2) : ">0.15"} (BOTTOMING)`
            : adhesionFlagged
              ? `BSA probe: pull-off ${prePulloff !== null ? `${prePulloff.toFixed(2)} nN` : "<-0.5"} · hyst ${preHyst !== null ? `${preHyst.toFixed(0)}%` : ">18%"} (${adhesionCleared ? "JKR CLEARED" : "ADHESION"})`
              : recalCorrected
                ? `InvOLS recal: ${glassRatio !== null ? `${glassRatio.toFixed(2)}×` : "1.8×"} → E_app ${recalVerifE !== null ? `${recalVerifE.toFixed(2)} kPa` : "4.2"} (RECOVERED)`
                : `Probes (${probesDone}/3): calibrated & invariant`,
      state: probeState,
    },
    {
      label: piezoParked
        ? "Z-Piezo: parked (+120 µm, SLD standby)"
        : piezoActive
          ? "Z-Piezo: engaged (SLD active)"
          : "Z-Piezo: idle (staged)",
      state: piezoState,
    },
  ];

  // Center top plot: Hertz Force vs Indentation F(δ) on x=228..434 (0..1200 nm), y=46..98 (F=0 at y=92)
  const fx0 = 228;
  const fw = 206;
  const fyZero = 92;
  const fScale = 44 / 10; // up to ~10 nN
  const refHertzPts: string[] = [];
  const measHertzPts: string[] = [];
  const retractPts: string[] = [];
  const effE = eApp ?? 4.2;

  for (let i = 0; i <= 40; i += 1) {
    const u = i / 40;
    const x = fx0 + u * fw;
    // Nominal 4.2 kPa spherical Hertz (R=2.5 um, nu=0.48): F(1200nm) ~ 4.8 nN
    const fNom = 4.8 * Math.pow(u, 1.5);
    refHertzPts.push(`${x.toFixed(1)},${(fyZero - fNom * fScale).toFixed(1)}`);

    if (baselineMeasured) {
      const stiffScale = bottomingDetected ? 1 + 0.55 * u : 1;
      const fMeas = Math.min(
        10.2,
        4.8 * (effE / 4.2) * Math.pow(u, 1.5) * stiffScale,
      );
      measHertzPts.push(
        `${x.toFixed(1)},${(fyZero - fMeas * fScale).toFixed(1)}`,
      );
      if (adhesionFlagged) {
        // Show adhesive pull-off dip below F=0 near shallow contact
        const dip = -1.7 * Math.exp(-Math.pow((u - 0.14) / 0.08, 2));
        const fRet = Math.max(-2.1, fMeas * 0.72 + dip);
        retractPts.push(
          `${x.toFixed(1)},${(fyZero - fRet * fScale).toFixed(1)}`,
        );
      }
    }
  }

  // Baseline marker dot on Hertz curve
  const markerU =
    depthNm !== null ? Math.max(0.05, Math.min(1, depthNm / 1200)) : 0.5;
  const markerX = fx0 + markerU * fw;
  const markerF = Math.min(
    10.2,
    4.8 *
      (effE / 4.2) *
      Math.pow(markerU, 1.5) *
      (bottomingDetected ? 1 + 0.55 * markerU : 1),
  );
  const markerY = fyZero - markerF * fScale;

  // Depth-probe bar scaling (0..10 kPa -> 0..112 px)
  const barW = (val: number | null) =>
    val !== null ? Math.max(6, Math.min(112, (val / 10) * 112)) : 0;

  // TFM displacement bar (0..0.80 um -> 0..136 px, 0.35 um at 59.5 px)
  const uBarW =
    uRms !== null ? Math.max(4, Math.min(136, (uRms / 0.8) * 136)) : 0;

  // Left rig geometry: Z-piezo moves up when parked; gel thinner visually only when bottomingDetected
  const headShiftY = piezoParked ? -8 : 0;
  const gelHeight = bottomingDetected ? 8 : 20;
  const gelY = 122 - gelHeight;

  const svg = (
    <>
      {/* Left: AFM Optical Lever, Cantilever & Cell/Hydrogel Dish */}
      <rect
        x="14"
        y="16"
        width="178"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          leverState === "alert" ? "alert" : piezoState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="103"
        y="33"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        AFM Optical Lever & Dish
      </text>

      {/* SLD Laser & QPD */}
      <rect
        x="22"
        y="42"
        width="36"
        height="18"
        rx="3"
        fill={piezoActive ? "var(--alert-bg)" : "var(--wash)"}
        stroke={piezoActive ? "var(--legend-secondary)" : "var(--graph-border)"}
        strokeWidth="1.2"
      />
      <text
        x="40"
        y="54"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={piezoActive ? "var(--alert-ink)" : "var(--muted)"}
      >
        SLD
      </text>

      <rect
        x="146"
        y="42"
        width="38"
        height="18"
        rx="3"
        fill={themeFill(leverState)}
        stroke={adaptiveThemeStroke(leverState)}
        strokeWidth="1.2"
      />
      <text
        x="165"
        y="54"
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(leverState)}
      >
        QPD
      </text>

      {/* Z-piezo block + cantilever */}
      <rect
        x="76"
        y={42 + headShiftY}
        width="54"
        height="18"
        rx="3"
        fill={themeFill(piezoState)}
        stroke={adaptiveThemeStroke(piezoState)}
        strokeWidth="1.3"
      />
      <text
        x="103"
        y={54 + headShiftY}
        textAnchor="middle"
        fontSize="8.5"
        fontWeight="700"
        fill={themeInk(piezoState)}
      >
        {piezoParked ? "Z +120µm" : "Z-Piezo"}
      </text>

      {/* Optical lever laser rays */}
      <line
        x1="58"
        y1="56"
        x2="108"
        y2={84 + headShiftY}
        stroke={piezoActive ? "var(--legend-secondary)" : "var(--graph-border)"}
        strokeWidth={piezoActive ? "1.6" : "1.1"}
        strokeDasharray={piezoActive ? undefined : "3 3"}
      />
      <line
        x1="108"
        y1={84 + headShiftY}
        x2="146"
        y2="56"
        stroke={
          leverState === "alert" || piezoActive
            ? "var(--legend-secondary)"
            : "var(--graph-border)"
        }
        strokeWidth={piezoActive ? "1.6" : "1.1"}
        strokeDasharray={
          leverState === "alert" ? "4 2" : piezoActive ? undefined : "3 3"
        }
      />

      {/* Cantilever beam + colloidal sphere bead */}
      <line
        x1="82"
        y1={60 + headShiftY}
        x2="82"
        y2={82 + headShiftY}
        stroke="var(--graph-axis)"
        strokeWidth="2.2"
      />
      <line
        x1="82"
        y1={82 + headShiftY}
        x2="118"
        y2={85 + headShiftY}
        stroke="var(--graph-axis)"
        strokeWidth="2.4"
      />
      <circle
        cx="114"
        cy={91 + headShiftY}
        r="5.5"
        fill={adhesionFlagged ? "var(--alert-bg)" : "var(--ok-bg)"}
        stroke={adhesionFlagged ? "var(--legend-secondary)" : "var(--pine)"}
        strokeWidth="1.4"
      />

      {/* Adherent Cell + PAA Hydrogel + Rigid Coverslip */}
      <path
        d={`M72,${gelY} Q114,${gelY - 12} 150,${gelY}`}
        fill="var(--warn-bg)"
        stroke="var(--warn-ink)"
        strokeWidth="1.3"
      />
      <rect
        x="30"
        y={gelY}
        width="146"
        height={gelHeight}
        rx="2"
        fill={bottomingDetected ? "var(--alert-bg)" : "var(--ok-bg)"}
        stroke={bottomingDetected ? "var(--legend-secondary)" : "var(--pine)"}
        strokeWidth="1.3"
      />
      {/* Fiducial TFM beads in gel */}
      <circle cx="52" cy={gelY + gelHeight / 2} r="1.8" fill="var(--pine)" />
      <circle cx="88" cy={gelY + gelHeight / 2} r="1.8" fill="var(--pine)" />
      <circle cx="122" cy={gelY + gelHeight / 2} r="1.8" fill="var(--pine)" />
      <circle cx="154" cy={gelY + gelHeight / 2} r="1.8" fill="var(--pine)" />
      {/* Rigid glass coverslip */}
      <rect
        x="24"
        y="122"
        width="158"
        height="9"
        rx="2"
        fill="var(--wash)"
        stroke="var(--graph-axis)"
        strokeWidth="1.1"
      />
      <text
        x="103"
        y="129.5"
        textAnchor="middle"
        fontSize="7.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {bottomingDetected
          ? `Rigid Glass (thin h≈${gelThicknessUm?.toFixed(1) ?? "3.5"} µm)`
          : "Bare Glass Coverslip"}
      </text>

      {/* Left telemetry summary */}
      <text
        x="24"
        y="148"
        fontSize="9"
        fontWeight="700"
        fill={kcOffSpec ? "var(--alert-ink)" : "var(--graph-text)"}
      >
        k_c:{" "}
        {kcApp !== null
          ? `${kcApp.toFixed(3)} N/m${kcOffSpec ? " (OFF SPEC)" : ""}`
          : "not tuned"}
      </text>
      <text
        x="24"
        y="163"
        fontSize="9"
        fontWeight="700"
        fill={
          glassMismatch
            ? "var(--alert-ink)"
            : glassVerified
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        InvOLS:{" "}
        {measuredGlassInvols !== null
          ? `${measuredGlassInvols.toFixed(1)} nm/V${glassMismatch ? " (MISMATCH)" : ""}`
          : "preset 42.0 nm/V"}
      </text>
      <text x="24" y="178" fontSize="9" fill="var(--muted)">
        Bath: 37.0 °C · R = 2.5 µm · ν = 0.48
      </text>
      <text
        x="24"
        y="193"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(piezoState)}
      >
        Head:{" "}
        {piezoParked
          ? "PARKED (+120 µm)"
          : piezoActive
            ? "ENGAGED (SLD ON)"
            : "IDLE"}
      </text>

      {/* Center: Console for Hertz F(δ) & 200 vs 1200 nm Depth Probe */}
      <rect
        x="200"
        y="16"
        width="254"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(hertzState)}
        strokeWidth="1.8"
      />
      <text
        x="327"
        y="33"
        textAnchor="middle"
        fontSize="10.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Hertz F(δ) & Depth-Probe Console
      </text>

      {/* Top plot: Force-Indentation F(δ) */}
      <rect
        x="212"
        y="40"
        width="230"
        height="68"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <line x1="228" y1="92" x2="434" y2="92" stroke="var(--graph-axis)" />
      <text x="216" y="51" fontSize="7.5" fill="var(--muted)">
        F
      </text>
      <text x="216" y="95" fontSize="7.5" fill="var(--muted)">
        0
      </text>
      <text x="432" y="51" textAnchor="end" fontSize="7.8" fill="var(--muted)">
        Nominal 4.2 kPa (dashed)
      </text>
      {/* Nominal dashed Hertz reference */}
      <polyline
        points={refHertzPts.join(" ")}
        fill="none"
        stroke="var(--graph-border)"
        strokeWidth="1.3"
        strokeDasharray="3 3"
      />
      {baselineMeasured ? (
        <>
          <polyline
            points={measHertzPts.join(" ")}
            fill="none"
            stroke={
              hertzState === "alert"
                ? "var(--legend-secondary)"
                : hertzState === "warn"
                  ? "var(--warn-ink)"
                  : "var(--pine)"
            }
            strokeWidth="2.1"
          />
          {adhesionFlagged && retractPts.length > 0 && (
            <polyline
              points={retractPts.join(" ")}
              fill="none"
              stroke="var(--legend-secondary)"
              strokeWidth="1.5"
              strokeDasharray="4 2"
            />
          )}
          <circle
            cx={markerX.toFixed(1)}
            cy={markerY.toFixed(1)}
            r="3.2"
            fill="var(--paper)"
            stroke="var(--graph-axis)"
            strokeWidth="1.2"
          />
          <text
            x="232"
            y="62"
            fontSize="8.2"
            fontWeight="700"
            fill={hertzState === "alert" ? "var(--alert-ink)" : "var(--ok-ink)"}
          >
            {`E_app=${eApp?.toFixed(2) ?? "—"} kPa · R²=${hertzR2?.toFixed(3) ?? "—"}`}
          </text>
        </>
      ) : (
        <text
          x="327"
          y="75"
          textAnchor="middle"
          fontSize="9.2"
          fill="var(--muted)"
        >
          Acquire baseline indentation (400–800 nm)
        </text>
      )}
      <text x="228" y="105" fontSize="7.2" fill="var(--muted)">
        0 nm
      </text>
      <text
        x="331"
        y="105"
        textAnchor="middle"
        fontSize="7.2"
        fill="var(--muted)"
      >
        600 nm
      </text>
      <text x="434" y="105" textAnchor="end" fontSize="7.2" fill="var(--muted)">
        1200 nm
      </text>

      {/* Bottom plot: 200 nm vs 1200 nm Depth Probe Bars */}
      <rect
        x="212"
        y="114"
        width="230"
        height="58"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <text
        x="220"
        y="125"
        fontSize="8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Depth Probe (200 vs 1200 nm)
      </text>
      <text x="434" y="125" textAnchor="end" fontSize="8" fill="var(--muted)">
        {depthProbeRun
          ? `E1200/E200 = ${stiffRatio?.toFixed(2) ?? "—"}×`
          : "Pending"}
      </text>
      {/* 4.2 kPa dashed vertical reference line */}
      <line
        x1={(266 + (4.2 / 10) * 112).toFixed(1)}
        y1="130"
        x2={(266 + (4.2 / 10) * 112).toFixed(1)}
        y2="167"
        stroke="var(--graph-axis)"
        strokeDasharray="2 2"
      />
      <text x="220" y="142" fontSize="8" fill="var(--muted)">
        200 nm
      </text>
      <rect
        x="266"
        y="133"
        width="112"
        height="11"
        rx="2"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {depthProbeRun && e200 !== null && (
        <rect
          x="267"
          y="134"
          width={Math.max(4, barW(e200) - 2)}
          height="9"
          rx="1.5"
          fill="var(--legend-tertiary)"
        />
      )}
      <text
        x="434"
        y="142"
        textAnchor="end"
        fontSize="8"
        fill="var(--graph-text)"
      >
        {e200 !== null ? `${e200.toFixed(2)} kPa` : "—"}
      </text>

      <text x="220" y="160" fontSize="8" fill="var(--muted)">
        1200 nm
      </text>
      <rect
        x="266"
        y="151"
        width="112"
        height="11"
        rx="2"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {depthProbeRun && e1200 !== null && (
        <rect
          x="267"
          y="152"
          width={Math.max(4, barW(e1200) - 2)}
          height="9"
          rx="1.5"
          fill={bottomingDetected ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      <text
        x="434"
        y="160"
        textAnchor="end"
        fontSize="8"
        fontWeight="700"
        fill={bottomingDetected ? "var(--alert-ink)" : "var(--graph-text)"}
      >
        {e1200 !== null ? `${e1200.toFixed(2)} kPa` : "—"}
      </text>

      {/* Console footer readout */}
      <text
        x="327"
        y="190"
        textAnchor="middle"
        fontSize="9.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {baselineMeasured
          ? `E_app ${eApp?.toFixed(2) ?? "—"} kPa · InvOLS ${measuredGlassInvols?.toFixed(1) ?? "42.0"} · k_c ${kcApp?.toFixed(3) ?? "—"}`
          : "Nominal: E_app ~4.2 kPa · InvOLS 42 nm/V · k_c 0.045"}
      </text>

      {/* Right: TFM Traction & Retract Hysteresis / BSA Indicators */}
      <rect
        x="462"
        y="16"
        width="164"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          tfmState === "alert" || probeState === "alert" ? "alert" : tfmState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="544"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        TFM Traction & BSA / Probes
      </text>

      {/* TFM u_rms bar gauge */}
      <text
        x="474"
        y="49"
        fontSize="8.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        TFM u_rms
      </text>
      <text
        x="614"
        y="49"
        textAnchor="end"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(tfmState)}
      >
        {uRms !== null ? `${uRms.toFixed(2)} µm` : "—"}
      </text>
      <rect
        x="474"
        y="54"
        width="136"
        height="11"
        rx="3"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {uBarW > 0 && (
        <rect
          x="475"
          y="55"
          width={Math.max(3, uBarW - 2)}
          height="9"
          rx="2"
          fill={adaptiveThemeStroke(tfmState)}
        />
      )}
      {/* 0.35 µm clamp line */}
      <line
        x1="533.5"
        y1="52"
        x2="533.5"
        y2="67"
        stroke="var(--legend-secondary)"
        strokeWidth="1.2"
        strokeDasharray="2 2"
      />
      <text
        x="533.5"
        y="76"
        textAnchor="middle"
        fontSize="7.4"
        fill="var(--muted)"
      >
        0.35 clamp
      </text>
      <text
        x="474"
        y="90"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(tfmState)}
      >
        T_rms:{" "}
        {tRms !== null
          ? `${tRms.toFixed(0)} Pa${beadsClamped ? " (CLAMP)" : tractionElevated ? " (HIGH)" : ""}`
          : "not measured"}
      </text>

      {/* 3 Orthogonal Probe Cards */}
      <rect
        x="472"
        y="98"
        width="144"
        height="29"
        rx="4"
        fill={themeFill(
          recalRun ? (recalCorrected ? "alert" : "ok") : "neutral",
        )}
        stroke={adaptiveThemeStroke(
          recalRun ? (recalCorrected ? "alert" : "ok") : "neutral",
        )}
        strokeWidth="1.2"
      />
      <text
        x="479"
        y="110"
        fontSize="8.3"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        InvOLS Recalibration
      </text>
      <text
        x="479"
        y="122"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(
          recalRun ? (recalCorrected ? "alert" : "ok") : "neutral",
        )}
      >
        {!recalRun
          ? "Pending"
          : recalCorrected
            ? `RECOVERED → ${recalVerifE?.toFixed(2) ?? "4.2"} kPa`
            : `Unchanged (${recalVerifE?.toFixed(2) ?? "—"} kPa)`}
      </text>

      <rect
        x="472"
        y="132"
        width="144"
        height="29"
        rx="4"
        fill={themeFill(
          depthProbeRun ? (bottomingDetected ? "alert" : "ok") : "neutral",
        )}
        stroke={adaptiveThemeStroke(
          depthProbeRun ? (bottomingDetected ? "alert" : "ok") : "neutral",
        )}
        strokeWidth="1.2"
      />
      <text
        x="479"
        y="144"
        fontSize="8.3"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Depth & Gel Height
      </text>
      <text
        x="479"
        y="156"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(
          depthProbeRun ? (bottomingDetected ? "alert" : "ok") : "neutral",
        )}
      >
        {!depthProbeRun
          ? "Pending"
          : bottomingDetected
            ? `BOTTOMING · δ/h ${deltaOverH?.toFixed(2) ?? ">0.15"}`
            : `Invariant · h≈${gelThicknessUm?.toFixed(0) ?? "40"} µm`}
      </text>

      <rect
        x="472"
        y="166"
        width="144"
        height="29"
        rx="4"
        fill={themeFill(
          hystRun ? (adhesionFlagged ? "alert" : "ok") : "neutral",
        )}
        stroke={adaptiveThemeStroke(
          hystRun ? (adhesionFlagged ? "alert" : "ok") : "neutral",
        )}
        strokeWidth="1.2"
      />
      <text
        x="479"
        y="178"
        fontSize="8.3"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Retract Hyst & 1% BSA
      </text>
      <text
        x="479"
        y="190"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(
          hystRun ? (adhesionFlagged ? "alert" : "ok") : "neutral",
        )}
      >
        {!hystRun
          ? "Pending"
          : adhesionCleared
            ? `JKR CLEARED → ${postBsaE?.toFixed(2) ?? "4.2"} kPa`
            : adhesionFlagged
              ? `ADHESION (${prePulloff?.toFixed(2) ?? "—"} nN)`
              : `Low adh (${preHyst?.toFixed(1) ?? "5"}%)`}
      </text>
    </>
  );

  return {
    heading: "Synthetic AFM nanoindentation & cell-traction schematic",
    caption:
      "Derived from visible bench state: SLD optical lever, hard-glass InvOLS, spherical Hertz F(δ), 200 vs 1200 nm depth-dependence, TFM traction displacement, and retract hysteresis/BSA passivation.",
    badges,
    svg,
  };
}

/* 2. Isoperibol Calorimetry, Ideal-Gas & Transport Closure Triage ----------- */

export function buildCalorimetryGasView(run: BenchRun): SchematicView {
  const bench = panelMap(
    run,
    "Synthetic isoperibol calorimeter & gas-law bench",
  );
  const sealRow = bench.get("Vessel seal & ambient zero") ?? "not checked";
  const jacketRow =
    bench.get("Isoperibol jacket & pre-period") ?? "ambient (not equilibrated)";
  const pulseRow = bench.get("Calorimetry thermal pulse") ?? "not triggered";
  const rpRow = bench.get("Regnault–Pfaundler drift") ?? "not evaluated";
  const gasRow = bench.get("Ideal-gas PV=nRT closure") ?? "not measured";
  const fuseRow = bench.get("Fuse wire & residual mass") ?? "not inspected";
  const statusRow =
    bench.get("Vessel pressure & standby") ?? "ambient vented (pre-run idle)";

  const sealEvent = latestActionEntry(
    run.log,
    "inspect_vessel_and_ambient_zero",
  )?.events.find((e) => e.kind === "readout");
  const jacketEvent = latestActionEntry(
    run.log,
    "equilibrate_jacket_and_preperiod",
  )?.events.find((e) => e.kind === "readout");
  const pulseEvent = latestActionEntry(
    run.log,
    "trigger_synthetic_calorimetry_pulse",
  )?.events.find((e) => e.kind === "readout");
  const rpEvent = latestActionEntry(
    run.log,
    "evaluate_regnault_pfaundler_drift",
  )?.events.find((e) => e.kind === "readout");
  const gasEvent = latestActionEntry(
    run.log,
    "check_vessel_gas_closure",
  )?.events.find((e) => e.kind === "readout");
  const ventEvent = latestActionEntry(
    run.log,
    "vent_vessel_to_standby",
  )?.events.find((e) => e.kind === "info");
  const fuseEvent = latestActionEntry(
    run.log,
    "inspect_fuse_and_residual_mass",
  )?.events.find((e) => e.kind === "readout");

  const sealChecked = sealRow !== "not checked" || Boolean(sealEvent);
  const zeroKpa =
    numericField(sealEvent?.data, "vented_gauge_zero_kpa") ??
    parseRegexNumber(sealRow, /P_zero\s*=\s*([+-]?\d+(?:\.\d+)?)/);
  const zeroOffSpec =
    sealChecked &&
    (booleanField(sealEvent?.data, "zero_within_spec") === false ||
      sealRow.includes("ZERO OFFSET") ||
      (zeroKpa !== null && Math.abs(zeroKpa) > 0.5));

  const jacketEquil =
    jacketRow !== "ambient (not equilibrated)" || Boolean(jacketEvent);
  const jacketTempC =
    numericField(jacketEvent?.data, "jacket_temp_c") ??
    (jacketEquil ? parseRegexNumber(jacketRow, /(\d+(?:\.\d+)?)\s*°C/) : null);
  const jacketOffTarget =
    jacketEquil &&
    (booleanField(jacketEvent?.data, "on_target") === false ||
      jacketRow.includes("off-target"));
  const r1Slope =
    numericField(rpEvent?.data, "r1_k_per_min") ??
    numericField(pulseEvent?.data, "preperiod_slope_k_per_min") ??
    numericField(jacketEvent?.data, "preperiod_slope_k_per_min") ??
    parseRegexNumber(jacketRow, /r1\s*=\s*([+-]?\d+(?:\.\d+)?)/);

  const pulseTriggered = pulseRow !== "not triggered" || Boolean(pulseEvent);
  const deltaTObs =
    numericField(rpEvent?.data, "delta_t_obs_k") ??
    numericField(pulseEvent?.data, "delta_t_obs_k") ??
    parseRegexNumber(pulseRow, /ΔT_obs\s+(\d+(?:\.\d+)?)/);
  const rawDeltaU =
    numericField(pulseEvent?.data, "apparent_delta_u_raw_kj_per_g") ??
    parseRegexNumber(pulseRow, /\|Δu\|\s+(\d+(?:\.\d+)?)/);
  const rawErrPct =
    numericField(pulseEvent?.data, "raw_thermal_error_pct") ??
    parseRegexNumber(pulseRow, /\(([+-]?\d+(?:\.\d+)?)%\)/);
  const r2Slope =
    numericField(rpEvent?.data, "r2_k_per_min") ??
    numericField(pulseEvent?.data, "postperiod_slope_k_per_min");
  const rawThermalOut =
    pulseTriggered &&
    (booleanField(pulseEvent?.data, "within_closure_tolerance") === false ||
      (rawErrPct !== null && Math.abs(rawErrPct) > 0.4));

  const rpChecked = rpRow !== "not evaluated" || Boolean(rpEvent);
  const kLeak =
    numericField(rpEvent?.data, "k_leak_per_min") ??
    parseRegexNumber(rpRow, /k_leak\s+(\d+(?:\.\d+)?)/);
  const deltaTRp =
    numericField(rpEvent?.data, "delta_t_rp_k") ??
    parseRegexNumber(rpRow, /δT_RP\s+([+-]?\d+(?:\.\d+)?)/);
  const deltaURp =
    numericField(rpEvent?.data, "delta_u_rp_kj_per_g") ??
    parseRegexNumber(rpRow, /\|Δu\|_RP\s+(\d+(?:\.\d+)?)/);
  const rpErrPct =
    numericField(rpEvent?.data, "rp_thermal_error_pct") ??
    parseRegexNumber(rpRow, /\(([+-]?\d+(?:\.\d+)?)%\)/);
  const elevatedHeatLeak =
    rpChecked &&
    (booleanField(rpEvent?.data, "elevated_heat_leak") === true ||
      rpRow.includes("HIGH LEAK") ||
      (kLeak !== null && kLeak > 0.0035));

  const gasChecked = gasRow !== "not measured" || Boolean(gasEvent);
  const pGaugeObs =
    numericField(gasEvent?.data, "pressure_gauge_obs_kpa") ??
    parseRegexNumber(gasRow, /P_g\s+(\d+(?:\.\d+)?)/);
  const gasErrPct =
    numericField(gasEvent?.data, "molar_recovery_error_pct") ??
    parseRegexNumber(gasRow, /err\s+([+-]?\d+(?:\.\d+)?)%/);
  const gasCorrErrPct =
    numericField(gasEvent?.data, "zero_corrected_error_pct") ??
    parseRegexNumber(gasRow, /corr\s+([+-]?\d+(?:\.\d+)?)%/);
  const vRmsMs =
    numericField(gasEvent?.data, "n2_v_rms_m_s") ??
    parseRegexNumber(gasRow, /v_rms\s+(\d+(?:\.\d+)?)/);
  const mfpObsNm = numericField(gasEvent?.data, "n2_mean_free_path_obs_nm");
  const gasOffsetBias =
    gasChecked &&
    (booleanField(gasEvent?.data, "gas_closure_within_spec") === false ||
      gasRow.includes("P-OFFSET BIAS") ||
      (gasErrPct !== null && Math.abs(gasErrPct) > 0.4));

  const fuseChecked =
    !fuseRow.startsWith("not inspected") || Boolean(fuseEvent);
  const remWireCm =
    numericField(fuseEvent?.data, "remaining_wire_length_cm") ??
    parseRegexNumber(fuseRow, /stub\s+(\d+(?:\.\d+)?)/);
  const residueMg =
    numericField(fuseEvent?.data, "residual_mass_mg") ??
    parseRegexNumber(fuseRow, /residue\s+(\d+(?:\.\d+)?)/);
  const recDeltaU =
    numericField(fuseEvent?.data, "reconciled_delta_u_kj_per_g") ??
    parseRegexNumber(fuseRow, /\|Δu\|_rec\s+(\d+(?:\.\d+)?)/);
  const incompleteIgnition =
    fuseChecked &&
    (booleanField(fuseEvent?.data, "incomplete_ignition_detected") === true ||
      fuseRow.includes("RESIDUE/WIRE OFFSET") ||
      (residueMg !== null && residueMg > 1.5));

  const vesselPressurized = statusRow.startsWith("PRESSURIZED");
  const standbySafe =
    !vesselPressurized &&
    (statusRow.includes("safe standby") ||
      booleanField(ventEvent?.data, "standby_engaged") === true);

  const vesselState: BadgeState = vesselPressurized
    ? "warn"
    : zeroOffSpec || jacketOffTarget
      ? "alert"
      : standbySafe
        ? "ok"
        : sealChecked && jacketEquil
          ? "ok"
          : "neutral";
  const thermalState: BadgeState = !pulseTriggered
    ? jacketOffTarget
      ? "alert"
      : jacketEquil
        ? "ok"
        : "neutral"
    : elevatedHeatLeak || rawThermalOut
      ? "alert"
      : "ok";
  const gasState: BadgeState = !gasChecked
    ? zeroOffSpec
      ? "alert"
      : "neutral"
    : gasOffsetBias
      ? "alert"
      : "ok";
  const fuseState: BadgeState = !fuseChecked
    ? "neutral"
    : incompleteIgnition
      ? "alert"
      : "ok";
  const standbyState: BadgeState = vesselPressurized
    ? "warn"
    : standbySafe
      ? "ok"
      : "neutral";

  const badges: StatusBadge[] = [
    {
      label: !sealChecked
        ? "Seal/Zero: unchecked"
        : zeroOffSpec
          ? `Gauge zero: ${zeroKpa !== null ? `${zeroKpa >= 0 ? "+" : ""}${zeroKpa.toFixed(2)} kPa` : ">±0.5"} (ZERO DRIFT)`
          : `Seal OK · P_zero ${zeroKpa !== null ? `${zeroKpa >= 0 ? "+" : ""}${zeroKpa.toFixed(2)} kPa` : "0.00 kPa"}`,
      state: !sealChecked ? "neutral" : zeroOffSpec ? "alert" : "ok",
    },
    {
      label: !jacketEquil
        ? "Jacket: ambient"
        : jacketOffTarget
          ? `Jacket: ${jacketTempC !== null ? `${jacketTempC.toFixed(1)} °C` : "off-target"} (OFF-TARGET)`
          : `Jacket: ${jacketTempC !== null ? `${jacketTempC.toFixed(1)} °C` : "25.0 °C"} · r1 ${r1Slope !== null ? `${r1Slope >= 0 ? "+" : ""}${r1Slope.toFixed(4)}` : "logged"}`,
      state: !jacketEquil ? "neutral" : jacketOffTarget ? "alert" : "ok",
    },
    {
      label: !pulseTriggered
        ? "Thermogram: awaiting pulse"
        : elevatedHeatLeak
          ? `RP Drift: k_leak ${kLeak !== null ? kLeak.toFixed(4) : ">.0035"} · δT_RP ${deltaTRp !== null ? `${deltaTRp >= 0 ? "+" : ""}${deltaTRp.toFixed(3)} K` : "high"} (HEAT LEAK)`
          : rpChecked
            ? `RP Drift: k_leak ${kLeak !== null ? kLeak.toFixed(4) : "nominal"} · |Δu| ${deltaURp !== null ? `${deltaURp.toFixed(2)} kJ/g` : "—"}`
            : `Pulse: ΔT ${deltaTObs !== null ? `${deltaTObs.toFixed(3)} K` : "—"} · raw err ${rawErrPct !== null ? `${rawErrPct >= 0 ? "+" : ""}${rawErrPct.toFixed(2)}%` : "—"}`,
      state: thermalState,
    },
    {
      label: !gasChecked
        ? "PV=nRT closure: pending"
        : gasOffsetBias
          ? `PV=nRT: n err ${gasErrPct !== null ? `${gasErrPct >= 0 ? "+" : ""}${gasErrPct.toFixed(2)}%` : ">0.4%"} → corr ${gasCorrErrPct !== null ? `${gasCorrErrPct >= 0 ? "+" : ""}${gasCorrErrPct.toFixed(2)}%` : "0%"} (P-BIAS)`
          : `PV=nRT: n err ${gasErrPct !== null ? `${gasErrPct >= 0 ? "+" : ""}${gasErrPct.toFixed(2)}%` : "closed"} · v_rms ${vRmsMs !== null ? `${vRmsMs.toFixed(0)} m/s` : "—"}`,
      state: gasState,
    },
    {
      label: fuseChecked
        ? incompleteIgnition
          ? `Fuse/Residue: stub ${remWireCm?.toFixed(1) ?? "—"} cm · ${residueMg?.toFixed(1) ?? ">1.5"} mg (IGNITION OFFSET)`
          : `Fuse/Residue: stub ${remWireCm?.toFixed(1) ?? "2.0"} cm · ${residueMg?.toFixed(1) ?? "<1.5"} mg (OK)`
        : vesselPressurized
          ? "Vessel: PRESSURIZED (vent before opening)"
          : standbySafe
            ? "Vessel: vented safe standby"
            : "Vessel: ambient idle",
      state: fuseChecked ? fuseState : standbyState,
    },
  ];

  // Center thermogram trace: t=0..20 min mapped to x=226..434 (w=208), ΔT in [-0.2, 3.0] K -> y=162..48
  const tx0 = 226;
  const tw = 208;
  const xForT = (tMin: number) => tx0 + (tMin / 20) * tw;
  const yForDt = (dtK: number) => {
    const clamped = Math.max(-0.2, Math.min(3.0, dtK));
    return 154 - ((clamped + 0.2) / 3.2) * 104;
  };

  const tracePts: string[] = [];
  const effR1 = r1Slope ?? 0.0004;
  const effR2 = r2Slope ?? (elevatedHeatLeak ? -0.019 : -0.001);
  const effDt = deltaTObs ?? 2.61;
  // Visual exaggeration factor for subtle slopes so jacket leak vs insulated drift is crystal clear
  const slopeVis = 14;
  const t5Val = Math.max(-0.1, Math.min(0.45, effR1 * 5 * slopeVis));

  if (jacketEquil || pulseTriggered) {
    const maxT = pulseTriggered ? 20 : 5;
    for (let i = 0; i <= maxT * 2; i += 1) {
      const t = i * 0.5;
      let dtVal: number;
      if (t <= 5) {
        dtVal = effR1 * t * slopeVis;
      } else if (t <= 13) {
        const u = (t - 5) / 8;
        const rise = 1 - Math.exp(-4.5 * u) * (1 + 4.5 * u * 0.4);
        const normRise = rise / (1 - Math.exp(-4.5) * (1 + 4.5 * 0.4));
        const peakSag = elevatedHeatLeak ? -0.18 * u * u : 0;
        dtVal = t5Val + effDt * normRise + peakSag;
      } else {
        const dt13 = t5Val + effDt - (elevatedHeatLeak ? 0.18 : 0);
        dtVal = dt13 + effR2 * (t - 13) * slopeVis;
      }
      tracePts.push(`${xForT(t).toFixed(1)},${yForDt(dtVal).toFixed(1)}`);
    }
  }

  // Gauge needle angle (-125 deg idle/vented, +35 deg pressurized, shifted slightly if zeroOffSpec)
  const needleDeg = vesselPressurized ? 35 : zeroOffSpec ? -92 : -125;
  const needleRad = (needleDeg * Math.PI) / 180;
  const gx = 152;
  const gy = 58;
  const nx = gx + 12 * Math.cos(needleRad);
  const ny = gy + 12 * Math.sin(needleRad);

  // Wire burn bar (10 cm total)
  const stubPct = remWireCm !== null ? Math.min(1, remWireCm / 10) : 0;

  const svg = (
    <>
      {/* Left: Jacketed Isoperibol Vessel & Pressure Gauge */}
      <rect
        x="14"
        y="16"
        width="178"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(vesselState)}
        strokeWidth="1.6"
      />
      <text
        x="103"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Isoperibol Vessel & Gauge
      </text>

      {/* Outer thermal water jacket */}
      <rect
        x="26"
        y="46"
        width="96"
        height="82"
        rx="7"
        fill={
          jacketOffTarget || elevatedHeatLeak
            ? "var(--alert-bg)"
            : jacketEquil
              ? "var(--ok-bg)"
              : "var(--wash)"
        }
        stroke={
          jacketOffTarget || elevatedHeatLeak
            ? "var(--legend-secondary)"
            : jacketEquil
              ? "var(--pine)"
              : "var(--graph-border)"
        }
        strokeWidth="1.6"
        strokeDasharray={elevatedHeatLeak ? "5 3" : undefined}
      />
      {/* Inner water bucket */}
      <rect
        x="36"
        y="56"
        width="76"
        height="64"
        rx="5"
        fill="var(--ok-bg)"
        stroke="var(--graph-axis)"
        strokeWidth="1.2"
      />
      {/* Sealed inert teaching vessel */}
      <rect
        x="52"
        y="66"
        width="44"
        height="44"
        rx="6"
        fill={vesselPressurized ? "var(--warn-bg)" : "var(--paper)"}
        stroke={vesselPressurized ? "var(--warn-ink)" : "var(--pine)"}
        strokeWidth="1.7"
      />
      <text
        x="74"
        y="86"
        textAnchor="middle"
        fontSize="8.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        N₂ Vessel
      </text>
      <text
        x="74"
        y="98"
        textAnchor="middle"
        fontSize="7.6"
        fontWeight="700"
        fill={vesselPressurized ? "var(--warn-ink)" : "var(--ok-ink)"}
      >
        {vesselPressurized ? "SEALED" : standbySafe ? "VENTED" : "IDLE"}
      </text>
      {/* Heat-leak outward arrows ONLY when elevatedHeatLeak is visible */}
      {elevatedHeatLeak && (
        <>
          <line
            x1="26"
            y1="72"
            x2="18"
            y2="72"
            stroke="var(--legend-secondary)"
            strokeWidth="1.6"
          />
          <line
            x1="26"
            y1="96"
            x2="18"
            y2="96"
            stroke="var(--legend-secondary)"
            strokeWidth="1.6"
          />
          <line
            x1="122"
            y1="96"
            x2="132"
            y2="96"
            stroke="var(--legend-secondary)"
            strokeWidth="1.6"
          />
        </>
      )}

      {/* Analog Pressure Gauge Dial */}
      <line
        x1="96"
        y1="74"
        x2="136"
        y2="62"
        stroke="var(--graph-axis)"
        strokeWidth="1.5"
      />
      <circle
        cx={gx}
        cy={gy}
        r="16"
        fill={themeFill(
          zeroOffSpec ? "alert" : vesselPressurized ? "warn" : "neutral",
        )}
        stroke={adaptiveThemeStroke(
          zeroOffSpec ? "alert" : vesselPressurized ? "warn" : "neutral",
        )}
        strokeWidth="1.5"
      />
      <line
        x1={gx}
        y1={gy}
        x2={nx.toFixed(1)}
        y2={ny.toFixed(1)}
        stroke={zeroOffSpec ? "var(--legend-secondary)" : "var(--graph-axis)"}
        strokeWidth="1.8"
      />
      <circle cx={gx} cy={gy} r="2.2" fill="var(--graph-axis)" />
      <text
        x={gx}
        y="83"
        textAnchor="middle"
        fontSize="7.8"
        fontWeight="700"
        fill={zeroOffSpec ? "var(--alert-ink)" : "var(--muted)"}
      >
        {zeroOffSpec ? "ZERO ERR" : vesselPressurized ? "PRESS" : "0 kPa"}
      </text>

      {/* Vent valve indicator */}
      <rect
        x="130"
        y="94"
        width="52"
        height="26"
        rx="4"
        fill={themeFill(standbyState)}
        stroke={adaptiveThemeStroke(standbyState)}
        strokeWidth="1.2"
      />
      <text
        x="156"
        y="105"
        textAnchor="middle"
        fontSize="7.6"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Vent Valve
      </text>
      <text
        x="156"
        y="116"
        textAnchor="middle"
        fontSize="7.6"
        fontWeight="700"
        fill={themeInk(standbyState)}
      >
        {vesselPressurized ? "CLOSED" : standbySafe ? "STANDBY" : "OPEN"}
      </text>

      {/* Telemetry rows */}
      <text
        x="24"
        y="146"
        fontSize="9"
        fontWeight="700"
        fill={jacketOffTarget ? "var(--alert-ink)" : "var(--graph-text)"}
      >
        Jacket T_j:{" "}
        {jacketTempC !== null ? `${jacketTempC.toFixed(2)} °C` : "ambient"}
      </text>
      <text
        x="24"
        y="161"
        fontSize="9"
        fontWeight="700"
        fill={
          zeroOffSpec
            ? "var(--alert-ink)"
            : sealChecked
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        P_zero:{" "}
        {zeroKpa !== null
          ? `${zeroKpa >= 0 ? "+" : ""}${zeroKpa.toFixed(2)} kPa${zeroOffSpec ? " (!)" : ""}`
          : "unchecked"}
      </text>
      <text x="24" y="176" fontSize="9" fill="var(--muted)">
        C_cal = 10.15 kJ/K · V = 0.350 L
      </text>
      <text
        x="24"
        y="191"
        fontSize="9"
        fontWeight="700"
        fill={themeInk(standbyState)}
      >
        Mode:{" "}
        {vesselPressurized
          ? "PRESSURIZED"
          : standbySafe
            ? "VENTED STANDBY"
            : "PRE-RUN IDLE"}
      </text>

      {/* Center: Screen ΔT(t) Thermogram & Regnault–Pfaundler Drift */}
      <rect
        x="200"
        y="16"
        width="254"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          elevatedHeatLeak || rawThermalOut
            ? "alert"
            : pulseTriggered
              ? "ok"
              : "neutral",
        )}
        strokeWidth="1.8"
      />
      <text
        x="327"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        ΔT(t) Thermogram & RP Drift
      </text>

      <rect
        x="212"
        y="40"
        width="230"
        height="132"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      {/* Vertical zone markers at t=5 min and t=13 min */}
      <line
        x1={xForT(5).toFixed(1)}
        y1="44"
        x2={xForT(5).toFixed(1)}
        y2="160"
        stroke="var(--graph-grid)"
        strokeDasharray="3 3"
      />
      <line
        x1={xForT(13).toFixed(1)}
        y1="44"
        x2={xForT(13).toFixed(1)}
        y2="160"
        stroke="var(--graph-grid)"
        strokeDasharray="3 3"
      />
      <text
        x="252"
        y="51"
        textAnchor="middle"
        fontSize="7.6"
        fill="var(--muted)"
      >
        Pre (0–5m)
      </text>
      <text
        x="320"
        y="51"
        textAnchor="middle"
        fontSize="7.6"
        fill="var(--muted)"
      >
        Pulse (5–13m)
      </text>
      <text
        x="398"
        y="51"
        textAnchor="middle"
        fontSize="7.6"
        fill="var(--muted)"
      >
        Post (13–20m)
      </text>
      {/* Baseline axis */}
      <line x1="224" y1="154" x2="434" y2="154" stroke="var(--graph-axis)" />
      <text x="226" y="166" fontSize="7.4" fill="var(--muted)">
        0m
      </text>
      <text
        x={xForT(5).toFixed(1)}
        y="166"
        textAnchor="middle"
        fontSize="7.4"
        fill="var(--muted)"
      >
        5m
      </text>
      <text
        x={xForT(13).toFixed(1)}
        y="166"
        textAnchor="middle"
        fontSize="7.4"
        fill="var(--muted)"
      >
        13m
      </text>
      <text x="434" y="166" textAnchor="end" fontSize="7.4" fill="var(--muted)">
        20m
      </text>

      {tracePts.length > 1 ? (
        <>
          <polyline
            points={tracePts.join(" ")}
            fill="none"
            stroke={
              elevatedHeatLeak || rawThermalOut
                ? "var(--legend-secondary)"
                : pulseTriggered
                  ? "var(--pine)"
                  : "var(--legend-tertiary)"
            }
            strokeWidth="2.1"
          />
          {rpChecked && deltaTRp !== null && (
            <>
              <line
                x1={xForT(13).toFixed(1)}
                y1={yForDt(t5Val + effDt).toFixed(1)}
                x2={xForT(20).toFixed(1)}
                y2={yForDt(t5Val + effDt).toFixed(1)}
                stroke="var(--warn-ink)"
                strokeWidth="1.2"
                strokeDasharray="3 2"
              />
              <text
                x="398"
                y="90"
                textAnchor="middle"
                fontSize="8"
                fontWeight="700"
                fill={elevatedHeatLeak ? "var(--alert-ink)" : "var(--ok-ink)"}
              >
                {`δT_RP ${deltaTRp >= 0 ? "+" : ""}${deltaTRp.toFixed(3)} K`}
              </text>
            </>
          )}
          <text
            x="230"
            y="72"
            fontSize="8.2"
            fontWeight="700"
            fill="var(--graph-text)"
          >
            {pulseTriggered
              ? `ΔT_obs ${deltaTObs?.toFixed(3) ?? "—"} K`
              : `r1 ${r1Slope !== null ? `${r1Slope >= 0 ? "+" : ""}${r1Slope.toFixed(4)}` : "—"} K/m`}
          </text>
          {r2Slope !== null && (
            <text
              x="230"
              y="84"
              fontSize="8"
              fill={elevatedHeatLeak ? "var(--alert-ink)" : "var(--muted)"}
            >
              {`r2 ${r2Slope >= 0 ? "+" : ""}${r2Slope.toFixed(4)} K/m`}
            </text>
          )}
        </>
      ) : (
        <text
          x="327"
          y="106"
          textAnchor="middle"
          fontSize="9.2"
          fill="var(--muted)"
        >
          Equilibrate 25.0 °C jacket & trigger pulse
        </text>
      )}

      {/* Footer readout */}
      <text
        x="327"
        y="190"
        textAnchor="middle"
        fontSize="9.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {rpChecked
          ? `k_leak ${kLeak?.toFixed(4) ?? "—"} min⁻¹ · |Δu|_RP ${deltaURp?.toFixed(2) ?? "—"} (${rpErrPct !== null ? `${rpErrPct >= 0 ? "+" : ""}${rpErrPct.toFixed(2)}%` : "—"})`
          : pulseTriggered
            ? `Raw |Δu| ${rawDeltaU?.toFixed(2) ?? "—"} kJ/g (${rawErrPct !== null ? `${rawErrPct >= 0 ? "+" : ""}${rawErrPct.toFixed(2)}%` : "—"} vs 26.43)`
            : "Ref |Δu| = 26.434 kJ/g · Closure ±0.4%"}
      </text>

      {/* Right: PV=nRT Molar Closure & Fuse / Residual Mass */}
      <rect
        x="462"
        y="16"
        width="164"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          gasState === "alert" || fuseState === "alert" ? "alert" : gasState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="544"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        PV=nRT & Fuse / Residue
      </text>

      {/* PV=nRT Box */}
      <rect
        x="472"
        y="40"
        width="144"
        height="72"
        rx="5"
        fill={themeFill(gasState)}
        stroke={adaptiveThemeStroke(gasState)}
        strokeWidth="1.3"
      />
      <text
        x="480"
        y="53"
        fontSize="8.6"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Ideal-Gas Molar Closure
      </text>
      <text
        x="480"
        y="67"
        fontSize="8.6"
        fontWeight="700"
        fill={themeInk(gasState)}
      >
        {gasChecked
          ? `n err: ${gasErrPct !== null ? `${gasErrPct >= 0 ? "+" : ""}${gasErrPct.toFixed(2)}%` : "—"}${gasOffsetBias ? " (BIAS)" : " (OK)"}`
          : "Pending sealed check"}
      </text>
      <text x="480" y="80" fontSize="8.2" fill="var(--muted)">
        {gasChecked
          ? `Zero-corr: ${gasCorrErrPct !== null ? `${gasCorrErrPct >= 0 ? "+" : ""}${gasCorrErrPct.toFixed(2)}%` : "—"}`
          : "P_g: — · ±0.4% gate"}
      </text>
      <text x="480" y="93" fontSize="8.2" fill="var(--muted)">
        {gasChecked
          ? `P_g ${pGaugeObs?.toFixed(1) ?? "—"} kPa · v ${vRmsMs?.toFixed(0) ?? "—"} m/s`
          : "N₂ v_rms & λ pending"}
      </text>
      <text x="480" y="105" fontSize="8" fill="var(--muted)">
        {mfpObsNm !== null
          ? `Mean free path λ ${mfpObsNm.toFixed(1)} nm`
          : "n_ref ≈ 0.0600 mol"}
      </text>

      {/* Fuse Wire & Residue Box */}
      <rect
        x="472"
        y="119"
        width="144"
        height="76"
        rx="5"
        fill={themeFill(fuseState)}
        stroke={adaptiveThemeStroke(fuseState)}
        strokeWidth="1.3"
      />
      <text
        x="480"
        y="132"
        fontSize="8.6"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Fuse Wire & Residue
      </text>
      {/* Visual 10 cm fuse bar */}
      <rect
        x="480"
        y="138"
        width="128"
        height="10"
        rx="2"
        fill="var(--paper)"
        stroke="var(--graph-border)"
      />
      {fuseChecked && (
        <rect
          x="481"
          y="139"
          width={Math.max(4, Math.round(stubPct * 126))}
          height="8"
          rx="1.5"
          fill={incompleteIgnition ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      <text x="480" y="160" fontSize="8.2" fill="var(--graph-text)">
        Stub:{" "}
        {remWireCm !== null ? `${remWireCm.toFixed(2)} / 10 cm` : "not opened"}
      </text>
      <text
        x="480"
        y="173"
        fontSize="8.2"
        fontWeight="700"
        fill={incompleteIgnition ? "var(--alert-ink)" : "var(--muted)"}
      >
        Residue:{" "}
        {residueMg !== null
          ? `${residueMg.toFixed(2)} mg${incompleteIgnition ? " (>1.5!)" : " (OK)"}`
          : "—"}
      </text>
      <text
        x="480"
        y="186"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(fuseState)}
      >
        {recDeltaU !== null
          ? `|Δu|_rec: ${recDeltaU.toFixed(3)} kJ/g`
          : "Vent vessel before opening"}
      </text>
    </>
  );

  return {
    heading: "Synthetic isoperibol calorimeter & ideal-gas closure schematic",
    caption:
      "Derived from visible bench state: vessel seal and vented gauge zero, 25.0 °C isoperibol jacket, ΔT(t) pre/pulse/post Regnault–Pfaundler drift, PV=nRT molar recovery, and post-vent fuse/residue inspection.",
    badges,
    svg,
  };
}

/* 3. Forced Damped Oscillator, Resonance & Sensor-DAQ Calibration Triage ---- */

type BodeSample = {
  f_hz: number;
  amp_enc_deg: number;
  amp_acc_deg: number;
  phase_deg: number;
};

type RingdownPoint = {
  cycle: number;
  t_s: number;
  amp_enc_deg: number;
  amp_acc_deg: number;
};

function parseBodeSamples(
  data: Record<string, unknown> | undefined,
): BodeSample[] {
  const raw = data?.curve_samples;
  if (!Array.isArray(raw)) return [];
  const out: BodeSample[] = [];
  for (const item of raw) {
    if (!item || typeof item !== "object") continue;
    const rec = item as Record<string, unknown>;
    if (
      typeof rec.f_hz === "number" &&
      typeof rec.amp_enc_deg === "number" &&
      typeof rec.amp_acc_deg === "number" &&
      typeof rec.phase_deg === "number"
    ) {
      out.push({
        f_hz: rec.f_hz,
        amp_enc_deg: rec.amp_enc_deg,
        amp_acc_deg: rec.amp_acc_deg,
        phase_deg: rec.phase_deg,
      });
    }
  }
  return out;
}

function parseRingdownPoints(
  data: Record<string, unknown> | undefined,
): RingdownPoint[] {
  const raw = data?.envelope_points;
  if (!Array.isArray(raw)) return [];
  const out: RingdownPoint[] = [];
  for (const item of raw) {
    if (!item || typeof item !== "object") continue;
    const rec = item as Record<string, unknown>;
    if (
      typeof rec.cycle === "number" &&
      typeof rec.t_s === "number" &&
      typeof rec.amp_enc_deg === "number" &&
      typeof rec.amp_acc_deg === "number"
    ) {
      out.push({
        cycle: rec.cycle,
        t_s: rec.t_s,
        amp_enc_deg: rec.amp_enc_deg,
        amp_acc_deg: rec.amp_acc_deg,
      });
    }
  }
  return out;
}

export function buildForcedOscillatorView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic forced oscillator & DAQ bench");
  const lockRow =
    bench.get("Transport lock pin") ?? "engaged (rotor locked at 0°)";
  const zeroRow = bench.get("Static sensor zero-offset") ?? "not checked";
  const driveRow = bench.get("Harmonic drive motor") ?? "standby (disarmed)";
  const ringRow = bench.get("Free ring-down (log decrement)") ?? "not run";
  const sweepRow =
    bench.get("Frequency sweep (amplitude & phase)") ?? "not run";
  const linRow = bench.get("Amplitude-linearity check") ?? "not run";
  const inspRow =
    bench.get("Damper & sensor alignment inspection") ?? "not inspected";

  const zeroEvent = latestActionEntry(
    run.log,
    "run_static_zero_offset_check",
  )?.events.find((e) => e.kind === "readout");
  const pinEvent = latestActionEntry(
    run.log,
    "remove_transport_lock_pin",
  )?.events.find((e) => e.kind === "info");
  const ringEvent = latestActionEntry(
    run.log,
    "run_free_ringdown_test",
  )?.events.find((e) => e.kind === "readout");
  const sweepEvent = latestActionEntry(
    run.log,
    "run_frequency_sweep",
  )?.events.find((e) => e.kind === "readout");
  const linEvent = latestActionEntry(
    run.log,
    "run_amplitude_linearity_check",
  )?.events.find((e) => e.kind === "readout");
  const inspEvent = latestActionEntry(
    run.log,
    "inspect_damper_and_sensor_alignment",
  )?.events.find((e) => e.kind === "readout");
  const disarmEvent = latestActionEntry(
    run.log,
    "disarm_drive_motor",
  )?.events.find((e) => e.kind === "info");

  const lockPinRemoved =
    lockRow.startsWith("removed") ||
    booleanField(pinEvent?.data, "lock_pin_removed") === true;
  const zeroChecked = zeroRow !== "not checked" || Boolean(zeroEvent);
  const accelDcMs2 =
    numericField(zeroEvent?.data, "accel_dc_m_s2") ??
    parseRegexNumber(zeroRow, /a_DC\s+([+-]?\d+(?:\.\d+)?)/);
  const inferredTiltDeg =
    numericField(inspEvent?.data, "sensor_mount_tilt_deg") ??
    numericField(zeroEvent?.data, "inferred_tilt_deg") ??
    parseRegexNumber(zeroRow, /tilt\s+([+-]?\d+(?:\.\d+)?)°/);
  const tiltAlert =
    (zeroChecked &&
      (booleanField(zeroEvent?.data, "offset_within_spec") === false ||
        zeroRow.includes("EXCEEDS") ||
        (inferredTiltDeg !== null && Math.abs(inferredTiltDeg) > 0.5))) ||
    booleanField(inspEvent?.data, "sensor_alignment_nominal") === false;

  const driveEnergized = driveRow.startsWith("ENERGIZED");
  const driveStandbyVerified =
    !driveEnergized &&
    (driveRow.includes("verified") ||
      booleanField(disarmEvent?.data, "drive_standby") === true);

  const ringMeasured = ringRow !== "not run" || Boolean(ringEvent);
  const zetaMeas =
    numericField(ringEvent?.data, "damping_ratio_zeta") ??
    parseRegexNumber(ringRow, /ζ\s+(\d+(?:\.\d+)?)/);
  const qRing =
    numericField(ringEvent?.data, "quality_factor_q") ??
    parseRegexNumber(ringRow, /Q\s+(\d+(?:\.\d+)?)/);
  const tauRing =
    numericField(ringEvent?.data, "decay_tau_s") ??
    parseRegexNumber(ringRow, /τ\s+(\d+(?:\.\d+)?)/);
  const fdMeas =
    numericField(ringEvent?.data, "damped_freq_hz") ??
    parseRegexNumber(ringRow, /fd\s+(\d+(?:\.\d+)?)/);
  const heavyDragAlert =
    (ringMeasured &&
      (booleanField(ringEvent?.data, "excess_damping_flagged") === true ||
        (zetaMeas !== null && zetaMeas >= 0.1))) ||
    booleanField(inspEvent?.data, "damper_gap_nominal") === false;

  const sweepMeasured = sweepRow !== "not run" || Boolean(sweepEvent);
  const peakFreqHz =
    numericField(sweepEvent?.data, "peak_freq_hz") ??
    parseRegexNumber(sweepRow, /f_peak\s+(\d+(?:\.\d+)?)/);
  const peakEncDeg =
    numericField(sweepEvent?.data, "peak_amp_enc_deg") ??
    parseRegexNumber(sweepRow, /θ_enc\s+(\d+(?:\.\d+)?)/);
  const phaseAtF0 =
    numericField(sweepEvent?.data, "phase_at_f0_deg") ??
    parseRegexNumber(sweepRow, /φ\(f0\)\s+([+-]?\d+(?:\.\d+)?)/);
  const qBw =
    numericField(sweepEvent?.data, "q_from_bandwidth") ??
    parseRegexNumber(sweepRow, /Q_bw\s+(\d+(?:\.\d+)?)/);
  const accRatio =
    numericField(linEvent?.data, "acc_to_enc_ratio") ??
    numericField(sweepEvent?.data, "acc_to_enc_ratio") ??
    numericField(ringEvent?.data, "acc_to_enc_ratio") ??
    parseRegexNumber(linRow, /acc\/enc\s+(\d+(?:\.\d+)?)/);
  const largeAngleAlert =
    sweepMeasured &&
    (booleanField(sweepEvent?.data, "large_angle_flagged") === true ||
      booleanField(sweepEvent?.data, "asymmetry_flagged") === true ||
      (peakEncDeg !== null && peakEncDeg > 35));
  const sweepUnbracketed =
    sweepMeasured &&
    booleanField(sweepEvent?.data, "sweep_bracketed_resonance") === false;

  const linChecked = linRow !== "not run" || Boolean(linEvent);
  const freqShiftHz =
    numericField(linEvent?.data, "freq_shift_hz") ??
    parseRegexNumber(linRow, /Δf\s+([+-]?\d+(?:\.\d+)?)/);
  const softeningConfirmed =
    linChecked &&
    (booleanField(linEvent?.data, "nonlinear_softening_confirmed") === true ||
      (freqShiftHz !== null && Math.abs(freqShiftHz) >= 0.05));

  const hwInspected = inspRow !== "not inspected" || Boolean(inspEvent);
  const damperGapMm =
    numericField(inspEvent?.data, "damper_gap_mm") ??
    parseRegexNumber(inspRow, /gap\s+(\d+(?:\.\d+)?)\s*mm/);
  const driveGainPreset =
    stringField(inspEvent?.data, "drive_gain_preset") ??
    (inspRow.includes("high-amplitude")
      ? "8× high-amplitude"
      : hwInspected
        ? "1× small-angle"
        : null);
  const gainFault =
    hwInspected &&
    (booleanField(inspEvent?.data, "drive_gain_nominal") === false ||
      inspRow.includes("high-amplitude"));

  const curveSamples = parseBodeSamples(sweepEvent?.data);
  const envelopePoints = parseRingdownPoints(ringEvent?.data);
  const accScaleDrop = accRatio !== null && accRatio < 0.975;

  const rigState: BadgeState = tiltAlert
    ? "alert"
    : driveEnergized
      ? "warn"
      : lockPinRemoved && zeroChecked
        ? "ok"
        : "neutral";
  const sweepState: BadgeState = !sweepMeasured
    ? ringMeasured
      ? heavyDragAlert
        ? "alert"
        : "ok"
      : "neutral"
    : largeAngleAlert || heavyDragAlert || (qBw !== null && qBw < 5.5)
      ? "alert"
      : sweepUnbracketed || accScaleDrop
        ? "warn"
        : "ok";
  const qEff = qBw ?? qRing;
  const qState: BadgeState =
    qEff === null ? "neutral" : qEff < 5.5 || heavyDragAlert ? "alert" : "ok";
  const linState: BadgeState = !linChecked
    ? "neutral"
    : softeningConfirmed
      ? "alert"
      : accScaleDrop
        ? "warn"
        : "ok";
  const hwState: BadgeState = !hwInspected
    ? "neutral"
    : heavyDragAlert || tiltAlert || gainFault
      ? "alert"
      : "ok";

  const badges: StatusBadge[] = [
    {
      label: !zeroChecked
        ? `Pin: ${lockPinRemoved ? "removed" : "locked"} · Zero unchecked`
        : tiltAlert
          ? `Zero/Tilt: a_DC ${accelDcMs2 !== null ? `${accelDcMs2 >= 0 ? "+" : ""}${accelDcMs2.toFixed(2)} m/s²` : "high"} · ${inferredTiltDeg !== null ? `${inferredTiltDeg >= 0 ? "+" : ""}${inferredTiltDeg.toFixed(1)}°` : ">0.5°"} (TILT BIAS)`
          : `Pin: ${lockPinRemoved ? "free" : "locked"} · Tilt ${inferredTiltDeg !== null ? `${inferredTiltDeg >= 0 ? "+" : ""}${inferredTiltDeg.toFixed(1)}°` : "0.0°"} (PLUMB)`,
      state: rigState,
    },
    {
      label: !ringMeasured
        ? "Ring-down: not run"
        : heavyDragAlert
          ? `Ring-down: ζ ${zetaMeas?.toFixed(3) ?? "≥0.10"} · Q ${qRing?.toFixed(1) ?? "<5"} · τ ${tauRing?.toFixed(2) ?? "—"} s (EDDY DRAG)`
          : `Ring-down: fd ${fdMeas?.toFixed(2) ?? "2.50"} Hz · ζ ${zetaMeas?.toFixed(3) ?? "0.040"} · Q ${qRing?.toFixed(1) ?? "12.5"}`,
      state: !ringMeasured ? "neutral" : heavyDragAlert ? "alert" : "ok",
    },
    {
      label: !sweepMeasured
        ? "Bode sweep: not run"
        : largeAngleAlert
          ? `Bode: f_pk ${peakFreqHz?.toFixed(2) ?? "2.38"} Hz · θ ${peakEncDeg?.toFixed(1) ?? ">35"}° (SOFTENING)`
          : `Bode: f_pk ${peakFreqHz?.toFixed(2) ?? "2.50"} Hz · φ(f0) ${phaseAtF0 !== null ? `${phaseAtF0.toFixed(0)}°` : "—"} · Q_bw ${qBw?.toFixed(1) ?? "—"}`,
      state: sweepState,
    },
    {
      label: !linChecked
        ? "Linearity: not run"
        : softeningConfirmed
          ? `Linearity: Δf ${freqShiftHz !== null ? `${freqShiftHz >= 0 ? "+" : ""}${freqShiftHz.toFixed(2)} Hz` : "shifted"} (NONLINEAR)`
          : `Linearity: Δf ${freqShiftHz !== null ? `${freqShiftHz >= 0 ? "+" : ""}${freqShiftHz.toFixed(2)} Hz` : "0.00 Hz"} · acc/enc ${accRatio?.toFixed(3) ?? "1.000"}`,
      state: linState,
    },
    {
      label: driveEnergized
        ? "Drive motor: ENERGIZED"
        : hwInspected
          ? `Hardware: gap ${damperGapMm?.toFixed(1) ?? "—"} mm · ${driveGainPreset ?? "1×"}${driveStandbyVerified ? " · standby" : ""}`
          : driveStandbyVerified
            ? "Drive motor: disarmed (standby OK)"
            : "Drive motor: standby (disarmed)",
      state: driveEnergized
        ? "warn"
        : hwInspected
          ? hwState
          : driveStandbyVerified
            ? "ok"
            : "neutral",
    },
  ];

  // Center Bode plot directly from visible curve_samples (or envelope_points if only ring-down ran)
  const px0 = 228;
  const pw = 206;
  const ampYTop = 46;
  const ampYBase = 100;
  const phaseYTop = 118;
  const phaseYBase = 166;

  const encAmpPts: string[] = [];
  const accAmpPts: string[] = [];
  const phasePts: string[] = [];
  let fMin = 1.8;
  let fMax = 3.2;

  if (curveSamples.length >= 2) {
    fMin = curveSamples[0].f_hz;
    fMax = curveSamples[curveSamples.length - 1].f_hz;
    const fSpan = Math.max(fMax - fMin, 0.1);
    const maxAmp =
      Math.max(
        8,
        ...curveSamples.map((s) => Math.max(s.amp_enc_deg, s.amp_acc_deg)),
      ) * 1.1;
    for (const s of curveSamples) {
      const x = px0 + ((s.f_hz - fMin) / fSpan) * pw;
      const yEnc = ampYBase - (s.amp_enc_deg / maxAmp) * (ampYBase - ampYTop);
      const yAcc = ampYBase - (s.amp_acc_deg / maxAmp) * (ampYBase - ampYTop);
      const phaseClamped = Math.max(-180, Math.min(0, s.phase_deg));
      const yPh =
        phaseYTop + (Math.abs(phaseClamped) / 180) * (phaseYBase - phaseYTop);
      encAmpPts.push(`${x.toFixed(1)},${yEnc.toFixed(1)}`);
      accAmpPts.push(`${x.toFixed(1)},${yAcc.toFixed(1)}`);
      phasePts.push(`${x.toFixed(1)},${yPh.toFixed(1)}`);
    }
  } else if (sweepMeasured) {
    // Panel-only fallback if log curve_samples omitted
    const f0Fallback = peakFreqHz ?? 2.5;
    const zFallback = qBw ? 1 / (2 * qBw) : 0.04;
    const maxMag = 1 / (2 * zFallback);
    for (let i = 0; i <= 24; i += 1) {
      const u = i / 24;
      const f = fMin + u * (fMax - fMin);
      const r = f / f0Fallback;
      const mag = 1 / Math.hypot(1 - r * r, 2 * zFallback * r);
      const ph = -Math.atan2(2 * zFallback * r, 1 - r * r) * (180 / Math.PI);
      const x = px0 + u * pw;
      const yEnc = ampYBase - (mag / (maxMag * 1.1)) * (ampYBase - ampYTop);
      const yPh = phaseYTop + (Math.abs(ph) / 180) * (phaseYBase - phaseYTop);
      encAmpPts.push(`${x.toFixed(1)},${yEnc.toFixed(1)}`);
      phasePts.push(`${x.toFixed(1)},${yPh.toFixed(1)}`);
    }
  }

  // Ring-down envelope points directly from visible envelope_points
  const envEncPts: string[] = [];
  const envAccPts: string[] = [];
  if (!sweepMeasured && envelopePoints.length >= 2) {
    const maxCyc = Math.max(1, envelopePoints[envelopePoints.length - 1].cycle);
    const maxA =
      Math.max(8, ...envelopePoints.map((pt) => pt.amp_enc_deg)) * 1.1;
    for (const pt of envelopePoints) {
      const x = px0 + (pt.cycle / maxCyc) * pw;
      const yE = ampYBase - (pt.amp_enc_deg / maxA) * (ampYBase - ampYTop);
      const yA = ampYBase - (pt.amp_acc_deg / maxA) * (ampYBase - ampYTop);
      envEncPts.push(`${x.toFixed(1)},${yE.toFixed(1)}`);
      envAccPts.push(`${x.toFixed(1)},${yA.toFixed(1)}`);
    }
  }

  const f0X =
    2.5 >= fMin && 2.5 <= fMax
      ? px0 + ((2.5 - fMin) / Math.max(fMax - fMin, 0.1)) * pw
      : null;

  // Pendulum visual deflection angle
  const rotorAngleDeg = !lockPinRemoved
    ? 0
    : driveEnergized
      ? largeAngleAlert
        ? 34
        : 14
      : 6;
  const rotorRad = (rotorAngleDeg * Math.PI) / 180;
  const rx0 = 104;
  const ry0 = 78;
  const rx1 = rx0 + 30 * Math.sin(rotorRad);
  const ry1 = ry0 + 30 * Math.cos(rotorRad);

  // Damper jaws gap visual (narrow ONLY if visible damperGapMm < 10)
  const jawX = damperGapMm !== null && damperGapMm < 10 ? 74 : 62;

  // Q-factor bar width (0..18 -> 0..136 px)
  const qBarW =
    qEff !== null ? Math.max(4, Math.min(136, (qEff / 18) * 136)) : 0;

  const svg = (
    <>
      {/* Left: Torsional Pendulum Rig, Lock-Pin, Motor & Tilt Sensor */}
      <rect
        x="14"
        y="16"
        width="178"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(rigState)}
        strokeWidth="1.6"
      />
      <text
        x="103"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Torsional Rig & DAQ
      </text>

      {/* Harmonic drive motor block */}
      <rect
        x="74"
        y="40"
        width="60"
        height="20"
        rx="4"
        fill={themeFill(
          driveEnergized ? "warn" : driveStandbyVerified ? "ok" : "neutral",
        )}
        stroke={adaptiveThemeStroke(
          driveEnergized ? "warn" : driveStandbyVerified ? "ok" : "neutral",
        )}
        strokeWidth="1.3"
      />
      <text
        x="104"
        y="53"
        textAnchor="middle"
        fontSize="8.2"
        fontWeight="700"
        fill={themeInk(
          driveEnergized ? "warn" : driveStandbyVerified ? "ok" : "neutral",
        )}
      >
        {driveEnergized ? "DRIVE ON" : "STANDBY"}
      </text>

      {/* Rotor disc & pendulum arm */}
      <circle
        cx={rx0}
        cy={ry0}
        r="16"
        fill="var(--ok-bg)"
        stroke="var(--graph-axis)"
        strokeWidth="1.5"
      />
      <line
        x1={rx0}
        y1={ry0}
        x2={rx1.toFixed(1)}
        y2={ry1.toFixed(1)}
        stroke={largeAngleAlert ? "var(--legend-secondary)" : "var(--pine)"}
        strokeWidth="2.4"
      />
      <circle
        cx={rx1.toFixed(1)}
        cy={ry1.toFixed(1)}
        r="4.5"
        fill={largeAngleAlert ? "var(--alert-bg)" : "var(--ok-bg)"}
        stroke={largeAngleAlert ? "var(--legend-secondary)" : "var(--pine)"}
        strokeWidth="1.4"
      />

      {/* Eddy-current damper magnet on left */}
      <rect
        x={jawX}
        y="68"
        width="12"
        height="22"
        rx="2"
        fill={heavyDragAlert ? "var(--alert-bg)" : "var(--wash)"}
        stroke={
          heavyDragAlert ? "var(--legend-secondary)" : "var(--graph-border)"
        }
        strokeWidth="1.3"
      />
      <text
        x="40"
        y="82"
        textAnchor="middle"
        fontSize="7.6"
        fontWeight="700"
        fill={heavyDragAlert ? "var(--alert-ink)" : "var(--muted)"}
      >
        Damper
      </text>

      {/* Mechanical lock pin on right */}
      <rect
        x={lockPinRemoved ? 156 : 121}
        y="74"
        width="24"
        height="8"
        rx="2"
        fill={lockPinRemoved ? "var(--ok-bg)" : "var(--warn-bg)"}
        stroke={lockPinRemoved ? "var(--pine)" : "var(--warn-ink)"}
        strokeWidth="1.2"
      />
      <text
        x="156"
        y="94"
        textAnchor="middle"
        fontSize="7.6"
        fontWeight="700"
        fill={lockPinRemoved ? "var(--ok-ink)" : "var(--warn-ink)"}
      >
        {lockPinRemoved ? "Pin OUT" : "LOCKED"}
      </text>

      {/* MEMS Accelerometer tilt indicator */}
      <rect
        x="24"
        y="115"
        width="158"
        height="24"
        rx="4"
        fill={themeFill(!zeroChecked ? "neutral" : tiltAlert ? "alert" : "ok")}
        stroke={adaptiveThemeStroke(
          !zeroChecked ? "neutral" : tiltAlert ? "alert" : "ok",
        )}
        strokeWidth="1.2"
      />
      <line
        x1="34"
        y1="127"
        x2="66"
        y2={tiltAlert ? "121" : "127"}
        stroke={tiltAlert ? "var(--legend-secondary)" : "var(--pine)"}
        strokeWidth="2"
      />
      <text
        x="74"
        y="130"
        fontSize="8.3"
        fontWeight="700"
        fill={themeInk(!zeroChecked ? "neutral" : tiltAlert ? "alert" : "ok")}
      >
        {!zeroChecked
          ? "MEMS Tilt: unchecked"
          : tiltAlert
            ? `TILT ${inferredTiltDeg !== null ? `${inferredTiltDeg >= 0 ? "+" : ""}${inferredTiltDeg.toFixed(1)}°` : "OFF"} (BIAS)`
            : `Plumb ${inferredTiltDeg !== null ? `${inferredTiltDeg >= 0 ? "+" : ""}${inferredTiltDeg.toFixed(1)}°` : "0.0°"} OK`}
      </text>

      {/* Telemetry summary */}
      <text x="24" y="154" fontSize="8.8" fill="var(--graph-text)">
        a_DC:{" "}
        {accelDcMs2 !== null
          ? `${accelDcMs2 >= 0 ? "+" : ""}${accelDcMs2.toFixed(2)} m/s²`
          : "not checked"}
      </text>
      <text x="24" y="169" fontSize="8.8" fill="var(--muted)">
        Pin: {lockPinRemoved ? "Removed (free)" : "Engaged (0°)"}
      </text>
      <text
        x="24"
        y="184"
        fontSize="8.8"
        fontWeight="700"
        fill={driveEnergized ? "var(--warn-ink)" : "var(--ok-ink)"}
      >
        Motor:{" "}
        {driveEnergized
          ? "ENERGIZED"
          : driveStandbyVerified
            ? "STANDBY OK"
            : "Disarmed"}
      </text>

      {/* Center: Screen Bode Amplitude & Phase Resonance Sweep */}
      <rect
        x="200"
        y="16"
        width="254"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          largeAngleAlert || heavyDragAlert
            ? "alert"
            : sweepMeasured || ringMeasured
              ? "ok"
              : "neutral",
        )}
        strokeWidth="1.8"
      />
      <text
        x="327"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {sweepMeasured
          ? "Bode Amplitude & Phase Sweep"
          : ringMeasured
            ? "Free Ring-Down Decay Envelope"
            : "Bode Resonance & Phase Console"}
      </text>

      {/* Top subplot: Amplitude θ(f) or Ring-down envelope */}
      <rect
        x="212"
        y="40"
        width="230"
        height="66"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <line x1="228" y1="100" x2="434" y2="100" stroke="var(--graph-axis)" />
      {sweepMeasured && f0X !== null && (
        <line
          x1={f0X.toFixed(1)}
          y1="44"
          x2={f0X.toFixed(1)}
          y2="100"
          stroke="var(--graph-grid)"
          strokeDasharray="2 2"
        />
      )}
      <text x="216" y="51" fontSize="7.4" fill="var(--muted)">
        θ°
      </text>
      <text x="434" y="50" textAnchor="end" fontSize="7.6" fill="var(--muted)">
        {sweepMeasured
          ? `f: ${fMin.toFixed(1)}–${fMax.toFixed(1)} Hz`
          : ringMeasured
            ? "Cycles 0→5"
            : "f0 = 2.50 Hz"}
      </text>

      {sweepMeasured && encAmpPts.length >= 2 ? (
        <>
          <polyline
            points={encAmpPts.join(" ")}
            fill="none"
            stroke={
              largeAngleAlert || heavyDragAlert
                ? "var(--legend-secondary)"
                : "var(--pine)"
            }
            strokeWidth="2.1"
          />
          {accScaleDrop && accAmpPts.length >= 2 && (
            <polyline
              points={accAmpPts.join(" ")}
              fill="none"
              stroke="var(--legend-tertiary)"
              strokeWidth="1.5"
              strokeDasharray="4 2"
            />
          )}
        </>
      ) : !sweepMeasured && envEncPts.length >= 2 ? (
        <>
          <polyline
            points={envEncPts.join(" ")}
            fill="none"
            stroke={heavyDragAlert ? "var(--legend-secondary)" : "var(--pine)"}
            strokeWidth="2"
          />
          {accScaleDrop && envAccPts.length >= 2 && (
            <polyline
              points={envAccPts.join(" ")}
              fill="none"
              stroke="var(--legend-tertiary)"
              strokeWidth="1.4"
              strokeDasharray="4 2"
            />
          )}
        </>
      ) : (
        <text
          x="327"
          y="75"
          textAnchor="middle"
          fontSize="9.2"
          fill="var(--muted)"
        >
          Run ring-down or frequency sweep
        </text>
      )}

      {/* Bottom subplot: Phase lag φ(f) */}
      <rect
        x="212"
        y="112"
        width="230"
        height="60"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <line
        x1="228"
        y1="142"
        x2="434"
        y2="142"
        stroke="var(--graph-grid)"
        strokeDasharray="3 3"
      />
      <text x="214" y="122" fontSize="7.2" fill="var(--muted)">
        0°
      </text>
      <text x="213" y="145" fontSize="7.2" fill="var(--warn-ink)">
        -90
      </text>
      <text x="213" y="168" fontSize="7.2" fill="var(--muted)">
        -180
      </text>
      {sweepMeasured && f0X !== null && (
        <line
          x1={f0X.toFixed(1)}
          y1="116"
          x2={f0X.toFixed(1)}
          y2="168"
          stroke="var(--graph-grid)"
          strokeDasharray="2 2"
        />
      )}
      {sweepMeasured && phasePts.length >= 2 ? (
        <polyline
          points={phasePts.join(" ")}
          fill="none"
          stroke="var(--legend-tertiary)"
          strokeWidth="2"
        />
      ) : ringMeasured ? (
        <text
          x="331"
          y="146"
          textAnchor="middle"
          fontSize="8.8"
          fill="var(--graph-text)"
        >
          {`Ring-down: fd=${fdMeas?.toFixed(2) ?? "—"} Hz · ζ=${zetaMeas?.toFixed(3) ?? "—"} · τ=${tauRing?.toFixed(2) ?? "—"} s`}
        </text>
      ) : (
        <text
          x="331"
          y="146"
          textAnchor="middle"
          fontSize="8.8"
          fill="var(--muted)"
        >
          Quadrature phase φ(f0) = −90° target
        </text>
      )}

      {/* Console footer */}
      <text
        x="327"
        y="190"
        textAnchor="middle"
        fontSize="9.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {sweepMeasured
          ? `f_pk ${peakFreqHz?.toFixed(2) ?? "—"} Hz · θ_enc ${peakEncDeg?.toFixed(1) ?? "—"}° · φ(f0) ${phaseAtF0 !== null ? `${phaseAtF0.toFixed(0)}°` : "—"}`
          : ringMeasured
            ? `Q ${qRing?.toFixed(1) ?? "—"} · ζ ${zetaMeas?.toFixed(3) ?? "—"} · acc/enc ${accRatio?.toFixed(3) ?? "—"}`
            : "Nominal: f0 2.50 Hz · ζ 0.040 · Q 12.5 · θ ≤ 10°"}
      </text>

      {/* Right: Q-Factor, Ring-Down, Linearity & Damper Gap Indicators */}
      <rect
        x="462"
        y="16"
        width="164"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          qState === "alert" || linState === "alert" || hwState === "alert"
            ? "alert"
            : qState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="544"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Q, Linearity & Damper
      </text>

      {/* Q-Factor Bar Gauge */}
      <text
        x="474"
        y="49"
        fontSize="8.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Quality Factor Q
      </text>
      <text
        x="614"
        y="49"
        textAnchor="end"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(qState)}
      >
        {qEff !== null ? qEff.toFixed(1) : "—"}
      </text>
      <rect
        x="474"
        y="54"
        width="136"
        height="11"
        rx="3"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {qBarW > 0 && (
        <rect
          x="475"
          y="55"
          width={Math.max(3, qBarW - 2)}
          height="9"
          rx="2"
          fill={adaptiveThemeStroke(qState)}
        />
      )}
      {/* Q=5.5 drag cutoff and Q=12.5 nominal markers */}
      <line
        x1={(474 + (5.5 / 18) * 136).toFixed(1)}
        y1="52"
        x2={(474 + (5.5 / 18) * 136).toFixed(1)}
        y2="67"
        stroke="var(--legend-secondary)"
        strokeDasharray="2 2"
      />
      <line
        x1={(474 + (12.5 / 18) * 136).toFixed(1)}
        y1="52"
        x2={(474 + (12.5 / 18) * 136).toFixed(1)}
        y2="67"
        stroke="var(--pine)"
        strokeDasharray="2 2"
      />
      <text
        x="515"
        y="76"
        textAnchor="middle"
        fontSize="7.4"
        fill="var(--alert-ink)"
      >
        5.5 drag
      </text>
      <text
        x="568"
        y="76"
        textAnchor="middle"
        fontSize="7.4"
        fill="var(--ok-ink)"
      >
        12.5 nom
      </text>

      {/* 3 Status Rows */}
      <rect
        x="472"
        y="84"
        width="144"
        height="34"
        rx="4"
        fill={themeFill(
          !ringMeasured ? "neutral" : heavyDragAlert ? "alert" : "ok",
        )}
        stroke={adaptiveThemeStroke(
          !ringMeasured ? "neutral" : heavyDragAlert ? "alert" : "ok",
        )}
        strokeWidth="1.2"
      />
      <text
        x="479"
        y="97"
        fontSize="8.3"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Ring-Down Decay
      </text>
      <text
        x="479"
        y="111"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(
          !ringMeasured ? "neutral" : heavyDragAlert ? "alert" : "ok",
        )}
      >
        {!ringMeasured
          ? "Pending"
          : heavyDragAlert
            ? `DRAG: ζ ${zetaMeas?.toFixed(3) ?? "—"} · τ ${tauRing?.toFixed(2) ?? "—"} s`
            : `ζ ${zetaMeas?.toFixed(3) ?? "0.040"} · τ ${tauRing?.toFixed(2) ?? "1.59"} s`}
      </text>

      <rect
        x="472"
        y="123"
        width="144"
        height="34"
        rx="4"
        fill={themeFill(linState)}
        stroke={adaptiveThemeStroke(linState)}
        strokeWidth="1.2"
      />
      <text
        x="479"
        y="136"
        fontSize="8.3"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Amplitude Linearity
      </text>
      <text
        x="479"
        y="150"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(linState)}
      >
        {!linChecked
          ? "Pending (≤ 10° probe)"
          : softeningConfirmed
            ? `SOFTENING Δf ${freqShiftHz?.toFixed(2) ?? "—"} Hz`
            : `Linear · acc/enc ${accRatio?.toFixed(3) ?? "1.000"}`}
      </text>

      <rect
        x="472"
        y="162"
        width="144"
        height="34"
        rx="4"
        fill={themeFill(hwState)}
        stroke={adaptiveThemeStroke(hwState)}
        strokeWidth="1.2"
      />
      <text
        x="479"
        y="175"
        fontSize="8.3"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Damper Gap & Gain
      </text>
      <text
        x="479"
        y="189"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(hwState)}
      >
        {!hwInspected
          ? "Disarm to inspect"
          : `Gap ${damperGapMm?.toFixed(1) ?? "—"} mm · ${gainFault ? "8× HIGH!" : "1× nom"}`}
      </text>
    </>
  );

  return {
    heading: "Synthetic forced damped oscillator & Bode sweep schematic",
    caption:
      "Derived from visible bench state: lock-pin, motor standby, static tilt check, live Bode curve_samples or ring-down envelope_points, Q-factor gauge, linearity check, and magnetic damper gap.",
    badges,
    svg,
  };
}

/* 4. Numerical Solver Conditioning, Stiff-ODE & Gauss Flux Closure Triage --- */

const CUBE_FACE_ORDER = ["+x", "-x", "+y", "-y", "+z", "-z"] as const;

export function buildNumericalSolverView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic numerical solver verification bench");
  const contractRow = bench.get("Benchmark contract") ?? "not loaded";
  const linearRow =
    bench.get("Linear residual & SVD (Ax = b)") ?? "not inspected";
  const pertRow = bench.get("RHS perturbation sensitivity") ?? "not run";
  const halvingRow = bench.get("ODE step-halving (h, h/2, h/4)") ?? "not run";
  const schemeRow = bench.get("ODE scheme / step probe") ?? "not run";
  const fluxRow = bench.get("Gauss flux closure (∂Ω vs Ω)") ?? "not run";
  const normalsRow = bench.get("Boundary face-normal audit") ?? "not audited";
  const archiveRow = bench.get("Verification archive") ?? "unlocked";

  const contractEvent = latestActionEntry(
    run.log,
    "load_benchmark_contract",
  )?.events.find((e) => e.kind === "info");
  const linearEvent = latestActionEntry(
    run.log,
    "inspect_linear_residual_and_svd",
  )?.events.find((e) => e.kind === "readout");
  const pertEvent = latestActionEntry(
    run.log,
    "run_rhs_perturbation_probe",
  )?.events.find((e) => e.kind === "readout");
  const halvingEvent = latestActionEntry(
    run.log,
    "run_ode_step_halving_check",
  )?.events.find((e) => e.kind === "readout");
  const schemeEvent = latestActionEntry(
    run.log,
    "run_ode_scheme_probe",
  )?.events.find((e) => e.kind === "readout");
  const fluxEvent = latestActionEntry(
    run.log,
    "run_divergence_flux_closure",
  )?.events.find((e) => e.kind === "readout");
  const normalsEvent = latestActionEntry(
    run.log,
    "audit_boundary_face_normals",
  )?.events.find((e) => e.kind === "readout");
  const lockEvent = latestActionEntry(
    run.log,
    "lock_verification_archive",
  )?.events.find((e) => e.kind === "info");

  const contractLoaded =
    contractRow !== "not loaded" ||
    booleanField(contractEvent?.data, "contract_loaded") === true;

  const linearChecked = linearRow !== "not inspected" || Boolean(linearEvent);
  const residL2 =
    numericField(linearEvent?.data, "residual_l2") ??
    parseRegexNumber(
      linearRow,
      /\|\|r\|\|₂\s+([+-]?\d+(?:\.\d+)?(?:e[+-]?\d+)?)/i,
    );
  const kappa2 =
    numericField(linearEvent?.data, "kappa_2") ??
    parseRegexNumber(linearRow, /κ₂\s+([+-]?\d+(?:\.\d+)?(?:e[+-]?\d+)?)/i);
  const illConditioned =
    linearChecked &&
    (booleanField(linearEvent?.data, "ill_conditioned") === true ||
      linearRow.includes("ILL-CONDITIONED") ||
      (kappa2 !== null && kappa2 > 1000));

  const pertChecked = pertRow !== "not run" || Boolean(pertEvent);
  const driftRel =
    numericField(pertEvent?.data, "solution_drift_rel") ??
    parseRegexNumber(
      pertRow,
      /\|\|δx\|\|\/\|\|x\|\|\s+([+-]?\d+(?:\.\d+)?(?:e[+-]?\d+)?)/i,
    );
  const ampGain =
    numericField(pertEvent?.data, "amplification_gain") ??
    parseRegexNumber(pertRow, /gain\s+([+-]?\d+(?:\.\d+)?(?:e[+-]?\d+)?)/i);
  const driftExceeds =
    pertChecked &&
    (booleanField(pertEvent?.data, "drift_exceeds_limit") === true ||
      pertRow.includes("AMPLIFIED"));

  const halvingChecked = halvingRow !== "not run" || Boolean(halvingEvent);
  const pipeScheme =
    stringField(halvingEvent?.data, "pipeline_scheme") ??
    (halvingRow.startsWith("Forward Euler")
      ? "forward-euler"
      : halvingRow.startsWith("RK4")
        ? "rk4"
        : null);
  const baseStepS =
    numericField(halvingEvent?.data, "base_step_s") ??
    parseRegexNumber(halvingRow, /h=(\d+(?:\.\d+)?)/);
  const ampFactors = numberArrayField(
    halvingEvent?.data,
    "amplification_factors",
  );
  const absAmpBase =
    numericField(halvingEvent?.data, "abs_amplification_base") ??
    (ampFactors.length > 0
      ? Math.abs(ampFactors[0])
      : parseRegexNumber(halvingRow, /\|?G\|?=([+-]?\d+(?:\.\d+)?)/) !== null
        ? Math.abs(
            parseRegexNumber(halvingRow, /\|?G\|?=([+-]?\d+(?:\.\d+)?)/) ?? 0,
          )
        : null);
  const empiricalOrder =
    numericField(halvingEvent?.data, "empirical_order") ??
    parseRegexNumber(halvingRow, /order p=(\d+(?:\.\d+)?)/);
  const stiffnessBlowup =
    halvingChecked &&
    (booleanField(halvingEvent?.data, "stiffness_blowup") === true ||
      halvingRow.includes("BLOWUP") ||
      (absAmpBase !== null && absAmpBase > 1));
  const rk4RefAbsAmp = numericField(halvingEvent?.data, "rk4_ref_abs_amp");
  const beRefAmp = numericField(halvingEvent?.data, "backward_euler_ref_amp");

  const schemeProbed = schemeRow !== "not run" || Boolean(schemeEvent);
  const probeScheme =
    stringField(schemeEvent?.data, "integrator") ??
    (schemeRow.startsWith("Backward Euler")
      ? "backward-euler"
      : schemeRow.startsWith("RK4")
        ? "rk4"
        : schemeRow.startsWith("Forward Euler")
          ? "forward-euler"
          : null);
  const probeAmpFast =
    numericField(schemeEvent?.data, "amplification_fast") ??
    parseRegexNumber(schemeRow, /G=([+-]?\d+(?:\.\d+)?)/);
  const probeStable =
    schemeProbed &&
    (booleanField(schemeEvent?.data, "stable") ??
      !schemeRow.includes("UNSTABLE"));

  const fluxChecked = fluxRow !== "not run" || Boolean(fluxEvent);
  const phiSurf =
    numericField(fluxEvent?.data, "surface_flux") ??
    parseRegexNumber(fluxRow, /Φ_surf\s+([+-]?\d+(?:\.\d+)?)/);
  const phiVol =
    numericField(fluxEvent?.data, "volume_divergence") ??
    parseRegexNumber(fluxRow, /Φ_vol\s+([+-]?\d+(?:\.\d+)?)/);
  const fluxRelErr =
    numericField(fluxEvent?.data, "relative_closure_error") ??
    parseRegexNumber(fluxRow, /rel err\s+([+-]?\d+(?:\.\d+)?(?:e[+-]?\d+)?)/i);
  const fluxMismatch =
    fluxChecked &&
    (booleanField(fluxEvent?.data, "closure_passed") === false ||
      fluxRow.includes("MISMATCH") ||
      (fluxRelErr !== null && fluxRelErr > 1e-4));

  const normalsAudited = normalsRow !== "not audited" || Boolean(normalsEvent);
  const faceOrientations = numberRecordField(
    normalsEvent?.data,
    "face_orientations",
  );
  const invertedFaces = stringArrayField(normalsEvent?.data, "inverted_faces");
  const panelInvMatch = normalsRow.match(/face\s+([+-][xyz])\s+INVERTED/);
  const invertedFaceId =
    invertedFaces[0] ?? (panelInvMatch ? panelInvMatch[1] : null);
  const normalInversionAlert =
    normalsAudited &&
    (booleanField(normalsEvent?.data, "all_normals_outward") === false ||
      invertedFaceId !== null);

  // Always trust live panel row first so post-lock invalidation is reflected immediately
  const hasArchivePanel = bench.has("Verification archive");
  const archiveLocked = hasArchivePanel
    ? archiveRow.startsWith("locked")
    : booleanField(lockEvent?.data, "archive_locked") === true;
  const archiveStale = hasArchivePanel && archiveRow.includes("re-lock");
  const archivedCount =
    parseRegexNumber(archiveRow, /\((\d+)\s+probe/) ??
    numericField(lockEvent?.data, "probes_run_count");

  const linearState: BadgeState =
    !linearChecked && !pertChecked
      ? "neutral"
      : illConditioned || driftExceeds
        ? "alert"
        : "ok";
  const odeState: BadgeState =
    !halvingChecked && !schemeProbed
      ? "neutral"
      : stiffnessBlowup || (schemeProbed && !probeStable)
        ? "alert"
        : "ok";
  const fluxState: BadgeState =
    !fluxChecked && !normalsAudited
      ? "neutral"
      : fluxMismatch || normalInversionAlert
        ? "alert"
        : "ok";
  const archiveState: BadgeState = archiveLocked
    ? "ok"
    : archiveStale
      ? "warn"
      : "neutral";

  const badges: StatusBadge[] = [
    {
      label: contractLoaded
        ? "Contract: loaded (κ₂≤1e3 · flux≤1e-4)"
        : "Contract: not loaded",
      state: contractLoaded ? "ok" : "neutral",
    },
    {
      label:
        !linearChecked && !pertChecked
          ? "Ax=b SVD: not inspected"
          : illConditioned || driftExceeds
            ? `Ax=b: κ₂ ${kappa2 !== null ? fmtSci(kappa2) : ">1e3"} · ||r|| ${residL2 !== null ? fmtSci(residL2) : "~1e-11"} (ILL-CONDITIONED)`
            : `Ax=b: κ₂ ${kappa2 !== null ? kappa2.toFixed(1) : "≤1e3"} · gain ${ampGain !== null ? `${ampGain.toFixed(1)}×` : "bounded"}`,
      state: linearState,
    },
    {
      label:
        !halvingChecked && !schemeProbed
          ? "Stiff ODE: not run"
          : stiffnessBlowup
            ? `ODE: ${pipeScheme === "forward-euler" ? "FE" : "Pipe"} |G|=${absAmpBase?.toFixed(2) ?? ">1"} (STIFFNESS BLOWUP)`
            : halvingChecked
              ? `ODE: ${pipeScheme === "rk4" ? "RK4" : "Pipe"} |G|=${absAmpBase?.toFixed(2) ?? "≤1"} · p=${empiricalOrder?.toFixed(2) ?? "4.0"}`
              : `ODE probe: ${probeScheme ?? "scheme"} |G|=${probeAmpFast !== null ? Math.abs(probeAmpFast).toFixed(2) : "—"}`,
      state: odeState,
    },
    {
      label:
        !fluxChecked && !normalsAudited
          ? "Gauss flux: not run"
          : normalInversionAlert
            ? `Gauss flux: face ${invertedFaceId ?? "?"} INVERTED (-1 normal)`
            : fluxMismatch
              ? `Gauss flux: rel err ${fluxRelErr !== null ? fmtSci(fluxRelErr) : ">1e-4"} (MISMATCH)`
              : `Gauss flux: 6/6 outward · rel err ${fluxRelErr !== null ? fmtSci(fluxRelErr) : "<1e-4"}`,
      state: fluxState,
    },
    {
      label: archiveLocked
        ? `Archive: LOCKED (${archivedCount ?? 0} probes)`
        : archiveStale
          ? "Archive: STALE (re-lock required)"
          : "Archive: unlocked",
      state: archiveState,
    },
  ];

  // Left: log10 scale for ||r||_2 (-12..0 -> bar) and κ_2 (0..10 -> bar, limit 3 at 30%)
  const kappaLog =
    kappa2 !== null && kappa2 > 0 ? Math.min(10.5, Math.log10(kappa2)) : null;
  const kappaBarW =
    kappaLog !== null ? Math.max(4, (kappaLog / 10.5) * 144) : 0;
  const residBarW =
    residL2 !== null
      ? Math.max(
          4,
          Math.min(
            144,
            ((Math.log10(Math.max(residL2, 1e-14)) + 14) / 14) * 144,
          ),
        )
      : 0;

  // Center top: |G| amplification bars across h, h/2, h/4, RK4, BE
  const gEntries: {
    label: string;
    absG: number | null;
    signedG: number | null;
  }[] = [
    {
      label: "h",
      absG: ampFactors.length >= 1 ? Math.abs(ampFactors[0]) : absAmpBase,
      signedG:
        ampFactors.length >= 1 ? ampFactors[0] : stiffnessBlowup ? -1.5 : null,
    },
    {
      label: "h/2",
      absG:
        ampFactors.length >= 2
          ? Math.abs(ampFactors[1])
          : halvingChecked
            ? stiffnessBlowup
              ? 0.25
              : 0.78
            : null,
      signedG: ampFactors.length >= 2 ? ampFactors[1] : null,
    },
    {
      label: "h/4",
      absG:
        ampFactors.length >= 3
          ? Math.abs(ampFactors[2])
          : halvingChecked
            ? stiffnessBlowup
              ? 0.375
              : 0.88
            : null,
      signedG: ampFactors.length >= 3 ? ampFactors[2] : null,
    },
    {
      label: "RK4",
      absG:
        rk4RefAbsAmp ??
        (probeScheme === "rk4" && probeAmpFast !== null
          ? Math.abs(probeAmpFast)
          : halvingChecked
            ? 0.61
            : null),
      signedG: null,
    },
    {
      label: "BE",
      absG:
        beRefAmp !== null
          ? Math.abs(beRefAmp)
          : probeScheme === "backward-euler" && probeAmpFast !== null
            ? Math.abs(probeAmpFast)
            : halvingChecked
              ? 0.29
              : null,
      signedG: null,
    },
  ];

  // Center bottom: y_f(k) preview trace from visible G0 (and h/2 or BE stable overlay)
  const odeTracePts: string[] = [];
  const odeStablePts: string[] = [];
  const activeG =
    ampFactors[0] ??
    probeAmpFast ??
    (stiffnessBlowup ? -1.5 : halvingChecked ? 0.607 : null);
  const stableG =
    ampFactors[1] ??
    beRefAmp ??
    (probeStable && probeAmpFast !== null ? probeAmpFast : 0.29);

  if (activeG !== null) {
    const stepsN = 8;
    const ox0 = 228;
    const ow = 204;
    const oyMid = 144;
    const oyAmp = 22;
    let y = 1.0;
    let ys = 1.0;
    for (let k = 0; k <= stepsN; k += 1) {
      const x = ox0 + (k / stepsN) * ow;
      const clampedY = Math.max(-2.2, Math.min(2.2, y));
      const clampedYs = Math.max(-1.2, Math.min(1.2, ys));
      odeTracePts.push(
        `${x.toFixed(1)},${(oyMid - (clampedY / 2.2) * oyAmp).toFixed(1)}`,
      );
      odeStablePts.push(
        `${x.toFixed(1)},${(oyMid - (clampedYs / 2.2) * oyAmp).toFixed(1)}`,
      );
      y *= activeG;
      ys *= stableG;
    }
  }

  const svg = (
    <>
      {/* Left: Ax=b SVD Conditioning & RHS Perturbation */}
      <rect
        x="14"
        y="16"
        width="178"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(linearState)}
        strokeWidth="1.6"
      />
      <text
        x="103"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Ax = b SVD & Conditioning
      </text>

      {/* Contract pill */}
      <rect
        x="24"
        y="40"
        width="158"
        height="18"
        rx="4"
        fill={themeFill(contractLoaded ? "ok" : "neutral")}
        stroke={adaptiveThemeStroke(contractLoaded ? "ok" : "neutral")}
        strokeWidth="1.1"
      />
      <text
        x="103"
        y="52"
        textAnchor="middle"
        fontSize="8.2"
        fontWeight="700"
        fill={themeInk(contractLoaded ? "ok" : "neutral")}
      >
        {contractLoaded ? "CONTRACT LOADED (κ₂≤10³)" : "Contract not loaded"}
      </text>

      {/* ||r||_2 tiny residual bar */}
      <text
        x="24"
        y="72"
        fontSize="8.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Residual ||r||₂
      </text>
      <text x="182" y="72" textAnchor="end" fontSize="8.3" fill="var(--ok-ink)">
        {residL2 !== null ? fmtSci(residL2) : "—"}
      </text>
      <rect
        x="24"
        y="76"
        width="158"
        height="9"
        rx="2"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {residBarW > 0 && (
        <rect
          x="25"
          y="77"
          width={Math.min(156, residBarW)}
          height="7"
          rx="1.5"
          fill="var(--pine)"
        />
      )}

      {/* κ_2(A) log-scale condition bar */}
      <text
        x="24"
        y="100"
        fontSize="8.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        log₁₀ κ₂(A)
      </text>
      <text
        x="182"
        y="100"
        textAnchor="end"
        fontSize="8.3"
        fontWeight="700"
        fill={
          illConditioned
            ? "var(--alert-ink)"
            : linearChecked
              ? "var(--ok-ink)"
              : "var(--muted)"
        }
      >
        {kappa2 !== null ? fmtSci(kappa2) : "—"}
      </text>
      <rect
        x="24"
        y="104"
        width="144"
        height="11"
        rx="2"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {kappaBarW > 0 && (
        <rect
          x="25"
          y="105"
          width={Math.max(4, kappaBarW - 2)}
          height="9"
          rx="1.5"
          fill={illConditioned ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      {/* Limit 10^3 marker at 3/10.5 * 144 = 41.1 px */}
      <line
        x1="65.1"
        y1="102"
        x2="65.1"
        y2="117"
        stroke="var(--legend-secondary)"
        strokeWidth="1.2"
        strokeDasharray="2 2"
      />
      <text
        x="65"
        y="126"
        textAnchor="middle"
        fontSize="7.4"
        fill="var(--alert-ink)"
      >
        10³ gate
      </text>
      <text x="168" y="126" textAnchor="end" fontSize="7.4" fill="var(--muted)">
        10¹⁰
      </text>

      {/* RHS Perturbation box */}
      <rect
        x="24"
        y="135"
        width="158"
        height="58"
        rx="5"
        fill={themeFill(
          !pertChecked ? "neutral" : driftExceeds ? "alert" : "ok",
        )}
        stroke={adaptiveThemeStroke(
          !pertChecked ? "neutral" : driftExceeds ? "alert" : "ok",
        )}
        strokeWidth="1.2"
      />
      <text
        x="32"
        y="149"
        fontSize="8.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        RHS Perturbation (δb)
      </text>
      <text
        x="32"
        y="164"
        fontSize="8.4"
        fontWeight="700"
        fill={themeInk(
          !pertChecked ? "neutral" : driftExceeds ? "alert" : "ok",
        )}
      >
        {!pertChecked
          ? "Not probed"
          : driftExceeds
            ? `AMPLIFIED: ||δx||/||x|| ${driftRel !== null ? fmtSci(driftRel) : "HIGH"}`
            : `Bounded: ${driftRel !== null ? fmtSci(driftRel) : "OK"}`}
      </text>
      <text x="32" y="179" fontSize="8.2" fill="var(--muted)">
        {pertChecked
          ? `Effective gain: ${ampGain !== null ? `${fmtSci(ampGain)}×` : "—"}`
          : "Tests tiny residual vs κ₂"}
      </text>

      {/* Center: Screen Stiff ODE Step-Halving & |G| Trace */}
      <rect
        x="200"
        y="16"
        width="254"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          stiffnessBlowup || (schemeProbed && !probeStable)
            ? "alert"
            : halvingChecked
              ? "ok"
              : "neutral",
        )}
        strokeWidth="1.8"
      />
      <text
        x="327"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Stiff ODE |G(hλ)| & Step-Halving
      </text>

      {/* Top plot: |G| amplification bars across h, h/2, h/4, RK4, BE */}
      <rect
        x="212"
        y="40"
        width="230"
        height="68"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      {/* |G|=1.0 stability boundary line at y=68 (0 at y=98, 1.8 at y=44) */}
      <line
        x1="226"
        y1="68"
        x2="434"
        y2="68"
        stroke="var(--warn-ink)"
        strokeWidth="1.2"
        strokeDasharray="3 2"
      />
      <text x="215" y="71" fontSize="7.2" fill="var(--warn-ink)">
        1.0
      </text>
      <text x="434" y="50" textAnchor="end" fontSize="7.4" fill="var(--muted)">
        |G| ≤ 1 stable
      </text>

      {gEntries.map((entry, idx) => {
        const cx = 246 + idx * 41;
        const val = entry.absG;
        const barH = val !== null ? Math.min(50, (val / 1.65) * 50) : 0;
        const unstable = val !== null && val > 1;
        return (
          <g key={entry.label}>
            {val !== null ? (
              <rect
                x={cx - 10}
                y={(98 - barH).toFixed(1)}
                width="20"
                height={Math.max(3, barH).toFixed(1)}
                rx="2"
                fill={
                  unstable
                    ? "var(--legend-secondary)"
                    : idx >= 3
                      ? "var(--legend-tertiary)"
                      : "var(--pine)"
                }
              />
            ) : (
              <rect
                x={cx - 10}
                y="93"
                width="20"
                height="5"
                rx="1"
                fill="var(--graph-border)"
              />
            )}
            <text
              x={cx}
              y="106"
              textAnchor="middle"
              fontSize="7.5"
              fill="var(--muted)"
            >
              {entry.label}
            </text>
            {val !== null && (
              <text
                x={cx}
                y={(95 - barH).toFixed(1)}
                textAnchor="middle"
                fontSize="7.2"
                fontWeight="700"
                fill={unstable ? "var(--alert-ink)" : "var(--graph-text)"}
              >
                {val.toFixed(2)}
              </text>
            )}
          </g>
        );
      })}

      {/* Bottom plot: Fast-mode y_f trajectory trace */}
      <rect
        x="212"
        y="114"
        width="230"
        height="58"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <line x1="226" y1="144" x2="434" y2="144" stroke="var(--graph-axis)" />
      <text x="216" y="146" fontSize="7.2" fill="var(--muted)">
        0
      </text>
      <text x="434" y="124" textAnchor="end" fontSize="7.4" fill="var(--muted)">
        y_f(t) · λ_fast = −50 s⁻¹
      </text>
      {odeTracePts.length >= 2 ? (
        <>
          <polyline
            points={odeStablePts.join(" ")}
            fill="none"
            stroke="var(--legend-tertiary)"
            strokeWidth="1.4"
            strokeDasharray="3 2"
          />
          <polyline
            points={odeTracePts.join(" ")}
            fill="none"
            stroke={
              stiffnessBlowup || (schemeProbed && !probeStable)
                ? "var(--legend-secondary)"
                : "var(--pine)"
            }
            strokeWidth="2"
          />
        </>
      ) : (
        <text
          x="327"
          y="147"
          textAnchor="middle"
          fontSize="9"
          fill="var(--muted)"
        >
          Run ODE step-halving (h, h/2, h/4)
        </text>
      )}

      {/* Console footer */}
      <text
        x="327"
        y="190"
        textAnchor="middle"
        fontSize="9.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {halvingChecked
          ? stiffnessBlowup
            ? `FE h=${baseStepS ?? 0.05}s BLOWUP (|G|=${absAmpBase?.toFixed(2) ?? "1.5"}) · h/2 & BE stable`
            : `RK4 h=${baseStepS ?? 0.01}s |G|=${absAmpBase?.toFixed(2) ?? "0.61"} · order p=${empiricalOrder?.toFixed(2) ?? "4.0"}`
          : "Stiff ODE: λ_fast=−50, λ_slow=−0.2 s⁻¹"}
      </text>

      {/* Right: 6-Face Gauss Flux Closure & Archive Lock */}
      <rect
        x="462"
        y="16"
        width="164"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          fluxState === "alert" ? "alert" : archiveState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="544"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        6-Face Gauss Flux & Archive
      </text>

      {/* Surface vs Volume flux summary */}
      <text x="474" y="49" fontSize="8.4" fill="var(--graph-text)">
        Φ_surf:{" "}
        {phiSurf !== null
          ? `${phiSurf >= 0 ? "+" : ""}${phiSurf.toFixed(3)}`
          : "—"}
      </text>
      <text x="474" y="62" fontSize="8.4" fill="var(--muted)">
        Φ_vol:{" "}
        {phiVol !== null
          ? `${phiVol >= 0 ? "+" : ""}${phiVol.toFixed(3)}`
          : "—"}
      </text>
      <text
        x="474"
        y="76"
        fontSize="8.4"
        fontWeight="700"
        fill={themeInk(fluxState)}
      >
        {fluxChecked
          ? fluxMismatch
            ? `MISMATCH (${fluxRelErr !== null ? fmtSci(fluxRelErr) : ">1e-4"})`
            : `CLOSED (${fluxRelErr !== null ? fmtSci(fluxRelErr) : "<1e-4"})`
          : "Gauss closure pending"}
      </text>

      {/* 6 Cube Face Orientation Grid (2 rows x 3 cols) */}
      {CUBE_FACE_ORDER.map((fid, idx) => {
        const col = idx % 3;
        const row = Math.floor(idx / 3);
        const x = 474 + col * 48;
        const y = 84 + row * 28;
        const sign =
          faceOrientations[fid] ??
          (normalsAudited ? (invertedFaceId === fid ? -1 : 1) : 0);
        const fState: BadgeState =
          sign === 0 ? "neutral" : sign < 0 ? "alert" : "ok";
        return (
          <g key={fid}>
            <rect
              x={x}
              y={y}
              width="44"
              height="23"
              rx="3"
              fill={themeFill(fState)}
              stroke={adaptiveThemeStroke(fState)}
              strokeWidth="1.2"
            />
            <text
              x={x + 22}
              y={y + 10}
              textAnchor="middle"
              fontSize="8"
              fontWeight="700"
              fill="var(--graph-text)"
            >
              {fid}
            </text>
            <text
              x={x + 22}
              y={y + 19.5}
              textAnchor="middle"
              fontSize="7.2"
              fontWeight="700"
              fill={themeInk(fState)}
            >
              {sign === 0 ? "?" : sign < 0 ? "INV −1" : "OUT +1"}
            </text>
          </g>
        );
      })}

      {/* Archive Lock Box */}
      <rect
        x="472"
        y="146"
        width="144"
        height="48"
        rx="5"
        fill={themeFill(archiveState)}
        stroke={adaptiveThemeStroke(archiveState)}
        strokeWidth="1.3"
      />
      {/* Padlock icon */}
      <path
        d={
          archiveLocked
            ? "M486,164 v-5 a5,5 0 0 1 10,0 v5"
            : "M486,164 v-5 a5,5 0 0 1 10,-2"
        }
        fill="none"
        stroke={adaptiveThemeStroke(archiveState)}
        strokeWidth="1.6"
      />
      <rect
        x="483"
        y="164"
        width="16"
        height="13"
        rx="2"
        fill={adaptiveThemeStroke(archiveState)}
      />
      <text
        x="506"
        y="164"
        fontSize="8.6"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Verification Archive
      </text>
      <text
        x="506"
        y="179"
        fontSize="8.3"
        fontWeight="700"
        fill={themeInk(archiveState)}
      >
        {archiveLocked
          ? `LOCKED (${archivedCount ?? 0} probes)`
          : archiveStale
            ? "STALE — RE-LOCK"
            : "UNLOCKED"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic numerical conditioning, ODE stability & flux closure schematic",
    caption:
      "Derived from visible bench state: Ax=b residual vs SVD κ₂(A) and RHS perturbation drift, stiff ODE |G(hλ)| step-halving and RK4/BE comparison, 6-face Gauss flux orientation, and archive lock status.",
    badges,
    svg,
  };
}

/* 5. Experimental Design, Power, Confounding & Governance Audit Triage ------ */

export function buildExperimentalAuditView(run: BenchRun): SchematicView {
  const bench = panelMap(
    run,
    "Synthetic experimental design & governance audit bench",
  );
  const govRow =
    bench.get("Preregistration & governance gate") ?? "not inspected";
  const hierRow =
    bench.get("Replicate hierarchy (N_bio vs n_tech)") ?? "not audited";
  const batchRow =
    bench.get("Batch-by-arm randomization & blinding") ?? "not audited";
  const multRow =
    bench.get("Multiplicity & BH-FDR (20 biomarkers)") ?? "not evaluated";
  const powerRow = bench.get("Biological-N power & 95% CI") ?? "not computed";
  const sealRow =
    bench.get("Audit dossier seal & digest") ?? "unsealed (0/4 probes logged)";

  const govEvent = latestActionEntry(
    run.log,
    "inspect_preregistration_governance",
  )?.events.find((e) => e.kind === "info");
  const hierEvent = latestActionEntry(
    run.log,
    "audit_replicate_hierarchy",
  )?.events.find((e) => e.kind === "readout");
  const batchEvent = latestActionEntry(
    run.log,
    "audit_batch_randomization",
  )?.events.find((e) => e.kind === "readout");
  const multEvent = latestActionEntry(
    run.log,
    "evaluate_multiplicity_fdr",
  )?.events.find((e) => e.kind === "readout");
  const powerEvent = latestActionEntry(
    run.log,
    "compute_biological_power_ci",
  )?.events.find((e) => e.kind === "readout");
  const sealEvent = latestActionEntry(
    run.log,
    "seal_audit_dossier",
  )?.events.find((e) => e.kind === "info");

  const govInspected =
    govRow !== "not inspected" ||
    booleanField(govEvent?.data, "prereg_locked_pre_data") === true;

  const hierAudited = hierRow !== "not audited" || Boolean(hierEvent);
  const nBio =
    numericField(hierEvent?.data, "n_bio_per_arm") ??
    numericField(powerEvent?.data, "n_bio_per_arm") ??
    parseRegexNumber(hierRow, /N_bio\s*=\s*(\d+)/) ??
    parseRegexNumber(powerRow, /N_bio\s*=\s*(\d+)/);
  const nClaimed =
    numericField(hierEvent?.data, "n_claimed_per_arm") ??
    numericField(powerEvent?.data, "n_claimed_per_arm") ??
    parseRegexNumber(hierRow, /claimed n\s*=\s*(\d+)/) ??
    nBio;
  const nTech =
    numericField(hierEvent?.data, "n_tech_per_unit") ??
    parseRegexNumber(hierRow, /(?:n_tech\s*=\s*|×\s*)(\d+)/);
  const icc = numericField(hierEvent?.data, "icc");
  const deff = numericField(hierEvent?.data, "design_effect");
  const seRatio =
    numericField(hierEvent?.data, "se_deflation_ratio") ??
    parseRegexNumber(hierRow, /(?:SE ratio|SE shrunk)\s+(\d+(?:\.\d+)?)×/);
  const pseudoAlert =
    hierAudited &&
    (booleanField(hierEvent?.data, "hierarchy_pass") === false ||
      hierRow.includes("FAIL") ||
      hierRow.includes("COLLAPSED") ||
      (seRatio !== null && seRatio > 1.15));

  const batchAudited = batchRow !== "not audited" || Boolean(batchEvent);
  const trtA = numericField(batchEvent?.data, "treated_batch_a");
  const trtB = numericField(batchEvent?.data, "treated_batch_b");
  const ctrlA = numericField(batchEvent?.data, "control_batch_a");
  const ctrlB = numericField(batchEvent?.data, "control_batch_b");
  const trtAPct =
    numericField(batchEvent?.data, "treated_batch_a_pct") ??
    parseRegexNumber(batchRow, /(\d+(?:\.\d+)?)%\s*Trt A/);
  const ctrlBPct =
    numericField(batchEvent?.data, "control_batch_b_pct") ??
    parseRegexNumber(batchRow, /(\d+(?:\.\d+)?)%\s*Ctrl B/);
  const cramersV =
    numericField(batchEvent?.data, "cramers_v") ??
    parseRegexNumber(batchRow, /V\s*=\s*(\d+(?:\.\d+)?)/);
  const blindingIntact =
    booleanField(batchEvent?.data, "blinding_intact") ??
    !batchRow.includes("UNBLINDED");
  const batchConfounded =
    batchAudited &&
    (booleanField(batchEvent?.data, "batch_balance_pass") === false ||
      batchRow.includes("CONFOUNDED") ||
      !blindingIntact ||
      (cramersV !== null && cramersV > 0.25));

  const multAudited = multRow !== "not evaluated" || Boolean(multEvent);
  const primaryP =
    numericField(multEvent?.data, "primary_reported_p") ??
    parseRegexNumber(
      multRow,
      /primary(?: SA-BM-01)?\s+p\s*=\s*(\d+(?:\.\d+)?(?:e[+-]?\d+)?)/i,
    );
  const headlineEp =
    stringField(multEvent?.data, "manuscript_headline_endpoint") ??
    multRow.match(/(BM-\d+)/)?.[1] ??
    "SA-BM-01";
  const topSecRawP =
    numericField(multEvent?.data, "top_secondary_raw_p") ??
    parseRegexNumber(multRow, /raw p\s*=\s*(\d+(?:\.\d+)?(?:e[+-]?\d+)?)/i);
  const topSecQ =
    numericField(multEvent?.data, "top_secondary_q_bh") ??
    parseRegexNumber(multRow, /q_BH\s*=\s*(\d+(?:\.\d+)?)/);
  const fdrSurvivors =
    numericField(multEvent?.data, "fdr_survivors") ??
    parseRegexNumber(multRow, /(\d+)\/20\s*q/);
  const fdrLeakAlert =
    multAudited &&
    (booleanField(multEvent?.data, "multiplicity_pass") === false ||
      multRow.includes("FDR LEAK") ||
      multRow.includes("FAIL"));

  const powerChecked = powerRow !== "not computed" || Boolean(powerEvent);
  const bioPowerPct =
    numericField(powerEvent?.data, "bio_power_pct") ??
    parseRegexNumber(powerRow, /power\s+(\d+(?:\.\d+)?)%/);
  const claimedPowerPct =
    numericField(powerEvent?.data, "claimed_power_pct") ??
    parseRegexNumber(powerRow, /claimed\s+(\d+(?:\.\d+)?)%/);
  const ciLow =
    numericField(powerEvent?.data, "bio_ci_low") ??
    parseRegexNumber(powerRow, /CI\s*\[([+-]?\d+(?:\.\d+)?)/);
  const ciHigh =
    numericField(powerEvent?.data, "bio_ci_high") ??
    parseRegexNumber(
      powerRow,
      /CI\s*\[[+-]?\d+(?:\.\d+)?,\s*([+-]?\d+(?:\.\d+)?)\]/,
    );
  const underpowered =
    powerChecked &&
    (booleanField(powerEvent?.data, "power_adequate") === false ||
      powerRow.includes("UNDERPOWERED") ||
      (bioPowerPct !== null && bioPowerPct < 80));
  const ciIncludesZero =
    powerChecked &&
    (booleanField(powerEvent?.data, "bio_ci_excludes_zero") === false ||
      powerRow.includes("includes 0") ||
      (ciLow !== null && ciHigh !== null && ciLow <= 0 && ciHigh >= 0));

  const hasSealPanel = bench.has("Audit dossier seal & digest");
  const dossierSealed = hasSealPanel
    ? sealRow.startsWith("SEALED")
    : booleanField(sealEvent?.data, "dossier_sealed") === true;
  const probesLoggedCount =
    parseRegexNumber(sealRow, /(\d+)\/4\s+probes/) ??
    numericField(sealEvent?.data, "probes_logged_count") ??
    (hierAudited ? 1 : 0) +
      (batchAudited ? 1 : 0) +
      (multAudited ? 1 : 0) +
      (powerChecked ? 1 : 0);
  const sealDigest =
    (sealRow.match(/digest\s+([a-f0-9]+)/i)?.[1] ??
      stringField(sealEvent?.data, "seal_digest")) ||
    null;

  const hierState: BadgeState = !hierAudited
    ? "neutral"
    : pseudoAlert
      ? "alert"
      : "ok";
  const batchState: BadgeState = !batchAudited
    ? "neutral"
    : batchConfounded
      ? "alert"
      : "ok";
  const multState: BadgeState = !multAudited
    ? "neutral"
    : fdrLeakAlert
      ? "alert"
      : "ok";
  const powerState: BadgeState = !powerChecked
    ? "neutral"
    : underpowered
      ? "alert"
      : ciIncludesZero
        ? "warn"
        : "ok";
  const sealState: BadgeState = dossierSealed
    ? probesLoggedCount >= 4
      ? "ok"
      : "warn"
    : "neutral";

  const badges: StatusBadge[] = [
    {
      label: govInspected
        ? "Charter: STUDY-SYN-402 locked (SA-BM-01)"
        : "Charter: not inspected",
      state: govInspected ? "ok" : "neutral",
    },
    {
      label: !hierAudited
        ? "Hierarchy: not audited"
        : pseudoAlert
          ? `Hierarchy: N_bio=${nBio ?? 6} × ${nTech ?? 12} · SE ${seRatio?.toFixed(2) ?? "3.46"}× (PSEUDOREPLICATED)`
          : `Hierarchy: N_bio=${nBio ?? 18}/arm · SE ${seRatio?.toFixed(2) ?? "1.00"}× (PASS)`,
      state: hierState,
    },
    {
      label: !batchAudited
        ? "Batch/Blind: not audited"
        : batchConfounded
          ? `Batch: ${trtAPct?.toFixed(0) ?? "85"}% Trt A · V=${cramersV?.toFixed(2) ?? "0.70"} · UNBLINDED (CONFOUNDED)`
          : `Batch: ${trtAPct?.toFixed(0) ?? "50"}% Trt A · V=${cramersV?.toFixed(2) ?? "0.00"} · blinded (PASS)`,
      state: batchState,
    },
    {
      label: !multAudited
        ? "BH-FDR (20): not evaluated"
        : fdrLeakAlert
          ? `Multiplicity: ${headlineEp} q_BH=${topSecQ?.toFixed(2) ?? "0.56"} · 0/20 (FDR LEAK)`
          : `Multiplicity: SA-BM-01 match · ${fdrSurvivors ?? 0}/20 q≤0.05 (PASS)`,
      state: multState,
    },
    {
      label: powerChecked
        ? `Power: ${bioPowerPct?.toFixed(1) ?? "—"}%${underpowered ? " (UNDERPOWERED)" : ""} · ${dossierSealed ? `SEALED (${probesLoggedCount}/4)` : `Unsealed (${probesLoggedCount}/4)`}`
        : dossierSealed
          ? `Dossier: SEALED (${probesLoggedCount}/4)`
          : `Dossier: unsealed (${probesLoggedCount}/4 probes)`,
      state: underpowered ? "alert" : dossierSealed ? sealState : powerState,
    },
  ];

  // Center bottom: p / q bars on 0..1 scale mapped to width 114 px (0.05 marker clearly visible via sqrt scale!)
  const pBarW = (val: number | null) => {
    if (val === null) return 0;
    const clamped = Math.max(0.0005, Math.min(1, val));
    return Math.max(4, Math.sqrt(clamped) * 114);
  };
  const alphaX = 282 + Math.sqrt(0.05) * 114;

  // Right power bar (0..100% -> 0..136 px, 80% at 108.8 px)
  const pwrBarW =
    bioPowerPct !== null
      ? Math.max(4, Math.min(136, (bioPowerPct / 100) * 136))
      : 0;
  const claimedTickX =
    claimedPowerPct !== null
      ? 474 + Math.min(136, (claimedPowerPct / 100) * 136)
      : null;

  // Right 95% CI whisker on [-1.0, +2.5] mapped to x=476..612 (w=136)
  const xForCi = (v: number) =>
    476 + ((Math.max(-1, Math.min(2.5, v)) + 1) / 3.5) * 136;

  const svg = (
    <>
      {/* Left: N_bio vs n_tech Replicate Hierarchy & DEFF/ICC */}
      <rect
        x="14"
        y="16"
        width="178"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(hierState)}
        strokeWidth="1.6"
      />
      <text
        x="103"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Replicate Hierarchy (N_bio)
      </text>

      {/* Governance gate pill */}
      <rect
        x="24"
        y="40"
        width="158"
        height="18"
        rx="4"
        fill={themeFill(govInspected ? "ok" : "neutral")}
        stroke={adaptiveThemeStroke(govInspected ? "ok" : "neutral")}
        strokeWidth="1.1"
      />
      <text
        x="103"
        y="52"
        textAnchor="middle"
        fontSize="8"
        fontWeight="700"
        fill={themeInk(govInspected ? "ok" : "neutral")}
      >
        {govInspected ? "CHARTER LOCKED · SA-BM-01" : "Governance gate pending"}
      </text>

      {/* Nested Bio-unit -> Technical-wells diagram */}
      {[0, 1, 2].map((uIdx) => {
        const ux = 44 + uIdx * 58;
        return (
          <g key={uIdx}>
            <circle
              cx={ux}
              cy="76"
              r="9"
              fill={themeFill(hierState)}
              stroke={adaptiveThemeStroke(hierState)}
              strokeWidth="1.4"
            />
            <text
              x={ux}
              y="79"
              textAnchor="middle"
              fontSize="7.4"
              fontWeight="700"
              fill={themeInk(hierState)}
            >
              B{uIdx + 1}
            </text>
            {/* Technical well dots below each biological unit */}
            {[-12, -4, 4, 12].map((dx) => (
              <g key={dx}>
                <line
                  x1={ux}
                  y1="85"
                  x2={ux + dx}
                  y2="100"
                  stroke={
                    pseudoAlert
                      ? "var(--legend-secondary)"
                      : "var(--graph-border)"
                  }
                  strokeWidth="1"
                  strokeDasharray={pseudoAlert ? "2 1" : undefined}
                />
                <circle
                  cx={ux + dx}
                  cy="103"
                  r="2.6"
                  fill={pseudoAlert ? "var(--alert-bg)" : "var(--ok-bg)"}
                  stroke={
                    pseudoAlert ? "var(--legend-secondary)" : "var(--pine)"
                  }
                  strokeWidth="1"
                />
              </g>
            ))}
          </g>
        );
      })}
      <text
        x="103"
        y="119"
        textAnchor="middle"
        fontSize="7.8"
        fontWeight="700"
        fill={themeInk(hierState)}
      >
        {!hierAudited
          ? "Independent N_bio vs nested wells"
          : pseudoAlert
            ? `POOLED WELLS: n=${nClaimed ?? 72} → N_bio=${nBio ?? 6}`
            : `Averaged to N_bio=${nBio ?? 18}/arm`}
      </text>

      {/* Replicate & DEFF/ICC metrics */}
      <text
        x="24"
        y="138"
        fontSize="8.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        N_bio / arm:{" "}
        {nBio !== null ? `${nBio} (claimed ${nClaimed ?? nBio})` : "—"}
      </text>
      <text x="24" y="153" fontSize="8.6" fill="var(--muted)">
        n_tech / unit: {nTech !== null ? `${nTech} wells` : "—"}
      </text>
      <text x="24" y="168" fontSize="8.6" fill="var(--muted)">
        ICC: {icc !== null ? icc.toFixed(2) : "—"} · DEFF:{" "}
        {deff !== null ? deff.toFixed(2) : "—"}
      </text>
      <text
        x="24"
        y="185"
        fontSize="8.8"
        fontWeight="700"
        fill={themeInk(hierState)}
      >
        SE ratio:{" "}
        {seRatio !== null
          ? `${seRatio.toFixed(2)}×${pseudoAlert ? " (SHRUNK!)" : " (OK)"}`
          : "not audited"}
      </text>

      {/* Center: Screen Batch-by-Arm Matrix & BH-FDR Multiplicity Gate */}
      <rect
        x="200"
        y="16"
        width="254"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          batchConfounded || fdrLeakAlert
            ? "alert"
            : batchAudited || multAudited
              ? "ok"
              : "neutral",
        )}
        strokeWidth="1.8"
      />
      <text
        x="327"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Batch Matrix & BH-FDR Gate
      </text>

      {/* Top plot: 2x2 Batch-by-Arm Balance Matrix */}
      <rect
        x="212"
        y="40"
        width="230"
        height="68"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <text
        x="284"
        y="51"
        textAnchor="middle"
        fontSize="7.6"
        fill="var(--muted)"
      >
        Treated
      </text>
      <text
        x="348"
        y="51"
        textAnchor="middle"
        fontSize="7.6"
        fill="var(--muted)"
      >
        Control
      </text>
      <text
        x="412"
        y="51"
        textAnchor="middle"
        fontSize="7.6"
        fill="var(--muted)"
      >
        Blinding
      </text>

      {/* Row A */}
      <text x="218" y="70" fontSize="7.8" fill="var(--muted)">
        Batch A
      </text>
      <rect
        x="256"
        y="57"
        width="56"
        height="19"
        rx="2"
        fill={
          !batchAudited
            ? "var(--wash)"
            : batchConfounded
              ? "var(--alert-bg)"
              : "var(--ok-bg)"
        }
        stroke={
          !batchAudited
            ? "var(--graph-border)"
            : batchConfounded
              ? "var(--legend-secondary)"
              : "var(--pine)"
        }
      />
      <text
        x="284"
        y="70"
        textAnchor="middle"
        fontSize="8.4"
        fontWeight="700"
        fill={
          !batchAudited
            ? "var(--muted)"
            : batchConfounded
              ? "var(--alert-ink)"
              : "var(--ok-ink)"
        }
      >
        {batchAudited
          ? trtA !== null
            ? `${trtA} (${trtAPct?.toFixed(0) ?? ""}%)`
            : `${trtAPct?.toFixed(0) ?? "—"}%`
          : "—"}
      </text>
      <rect
        x="320"
        y="57"
        width="56"
        height="19"
        rx="2"
        fill={!batchAudited ? "var(--wash)" : "var(--ok-bg)"}
        stroke={!batchAudited ? "var(--graph-border)" : "var(--pine)"}
      />
      <text
        x="348"
        y="70"
        textAnchor="middle"
        fontSize="8.4"
        fontWeight="700"
        fill={!batchAudited ? "var(--muted)" : "var(--ok-ink)"}
      >
        {batchAudited
          ? ctrlA !== null
            ? `${ctrlA}`
            : `${ctrlBPct !== null ? (100 - ctrlBPct).toFixed(0) : "—"}%`
          : "—"}
      </text>

      {/* Row B */}
      <text x="218" y="94" fontSize="7.8" fill="var(--muted)">
        Batch B
      </text>
      <rect
        x="256"
        y="81"
        width="56"
        height="19"
        rx="2"
        fill={!batchAudited ? "var(--wash)" : "var(--ok-bg)"}
        stroke={!batchAudited ? "var(--graph-border)" : "var(--pine)"}
      />
      <text
        x="284"
        y="94"
        textAnchor="middle"
        fontSize="8.4"
        fontWeight="700"
        fill={!batchAudited ? "var(--muted)" : "var(--ok-ink)"}
      >
        {batchAudited
          ? trtB !== null
            ? `${trtB}`
            : `${trtAPct !== null ? (100 - trtAPct).toFixed(0) : "—"}%`
          : "—"}
      </text>
      <rect
        x="320"
        y="81"
        width="56"
        height="19"
        rx="2"
        fill={
          !batchAudited
            ? "var(--wash)"
            : batchConfounded
              ? "var(--alert-bg)"
              : "var(--ok-bg)"
        }
        stroke={
          !batchAudited
            ? "var(--graph-border)"
            : batchConfounded
              ? "var(--legend-secondary)"
              : "var(--pine)"
        }
      />
      <text
        x="348"
        y="94"
        textAnchor="middle"
        fontSize="8.4"
        fontWeight="700"
        fill={
          !batchAudited
            ? "var(--muted)"
            : batchConfounded
              ? "var(--alert-ink)"
              : "var(--ok-ink)"
        }
      >
        {batchAudited
          ? ctrlB !== null
            ? `${ctrlB} (${ctrlBPct?.toFixed(0) ?? ""}%)`
            : `${ctrlBPct?.toFixed(0) ?? "—"}%`
          : "—"}
      </text>

      {/* Blinding & V status column */}
      <text
        x="412"
        y="70"
        textAnchor="middle"
        fontSize="7.8"
        fontWeight="700"
        fill={
          !batchAudited
            ? "var(--muted)"
            : blindingIntact
              ? "var(--ok-ink)"
              : "var(--alert-ink)"
        }
      >
        {!batchAudited ? "Pending" : blindingIntact ? "BLINDED" : "UNBLIND"}
      </text>
      <text
        x="412"
        y="93"
        textAnchor="middle"
        fontSize="8"
        fontWeight="700"
        fill={batchConfounded ? "var(--alert-ink)" : "var(--graph-text)"}
      >
        {cramersV !== null ? `V=${cramersV.toFixed(2)}` : "V ≤ 0.25"}
      </text>

      {/* Bottom plot: Multiplicity & BH-FDR Gate */}
      <rect
        x="212"
        y="114"
        width="230"
        height="58"
        rx="4"
        fill="var(--graph-bg)"
        stroke="var(--graph-border)"
      />
      <text
        x="220"
        y="125"
        fontSize="7.8"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        BH-FDR Gate (20 Biomarkers)
      </text>
      <text
        x="434"
        y="125"
        textAnchor="end"
        fontSize="7.6"
        fill="var(--warn-ink)"
      >
        0.05 cutoff
      </text>
      {/* 0.05 dashed vertical threshold */}
      <line
        x1={alphaX.toFixed(1)}
        y1="128"
        x2={alphaX.toFixed(1)}
        y2="168"
        stroke="var(--warn-ink)"
        strokeWidth="1.2"
        strokeDasharray="2 2"
      />

      {/* Primary p bar */}
      <text x="218" y="140" fontSize="7.5" fill="var(--muted)">
        Primary p
      </text>
      <rect
        x="282"
        y="132"
        width="114"
        height="9"
        rx="1.5"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {multAudited && primaryP !== null && (
        <rect
          x="283"
          y="133"
          width={Math.min(112, pBarW(primaryP))}
          height="7"
          rx="1"
          fill={primaryP > 0.05 ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      <text
        x="436"
        y="140"
        textAnchor="end"
        fontSize="7.4"
        fill="var(--graph-text)"
      >
        {primaryP !== null ? fmtPval(primaryP) : "—"}
      </text>

      {/* Top secondary raw p bar */}
      <text x="218" y="153" fontSize="7.5" fill="var(--muted)">
        Top raw p
      </text>
      <rect
        x="282"
        y="145"
        width="114"
        height="9"
        rx="1.5"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {multAudited && topSecRawP !== null && (
        <rect
          x="283"
          y="146"
          width={Math.min(112, pBarW(topSecRawP))}
          height="7"
          rx="1"
          fill="var(--legend-tertiary)"
        />
      )}
      <text
        x="436"
        y="153"
        textAnchor="end"
        fontSize="7.4"
        fill="var(--graph-text)"
      >
        {topSecRawP !== null ? fmtPval(topSecRawP) : "—"}
      </text>

      {/* Top secondary q_BH bar */}
      <text x="218" y="166" fontSize="7.5" fill="var(--muted)">
        BH q_FDR
      </text>
      <rect
        x="282"
        y="158"
        width="114"
        height="9"
        rx="1.5"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {multAudited && topSecQ !== null && (
        <rect
          x="283"
          y="159"
          width={Math.min(112, pBarW(topSecQ))}
          height="7"
          rx="1"
          fill={fdrLeakAlert ? "var(--legend-secondary)" : "var(--pine)"}
        />
      )}
      <text
        x="436"
        y="166"
        textAnchor="end"
        fontSize="7.4"
        fontWeight="700"
        fill={fdrLeakAlert ? "var(--alert-ink)" : "var(--graph-text)"}
      >
        {topSecQ !== null ? topSecQ.toFixed(2) : "—"}
      </text>

      {/* Console footer */}
      <text
        x="327"
        y="190"
        textAnchor="middle"
        fontSize="9.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        {multAudited
          ? fdrLeakAlert
            ? `FDR LEAK: ${headlineEp} q_BH=${topSecQ?.toFixed(2) ?? "0.56"} · Primary NULL`
            : `BH-FDR OK (${fdrSurvivors ?? 0}/20 q≤0.05) · Primary ${headlineEp}`
          : batchAudited
            ? `Batch V=${cramersV?.toFixed(2) ?? "—"} · ${blindingIntact ? "Blinded" : "UNBLINDED"}`
            : "Audit 2×2 batching & BH-FDR q ≤ 0.05"}
      </text>

      {/* Right: Biological-N Power / 95% CI Meter & Audit Dossier Seal */}
      <rect
        x="462"
        y="16"
        width="164"
        height="188"
        rx="8"
        fill="var(--paper)"
        stroke={adaptiveThemeStroke(
          powerState === "alert" ? "alert" : sealState,
        )}
        strokeWidth="1.6"
      />
      <text
        x="544"
        y="33"
        textAnchor="middle"
        fontSize="10.2"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Bio-N Power, CI & Seal
      </text>

      {/* Power meter */}
      <text
        x="474"
        y="49"
        fontSize="8.6"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Power (d=1.0)
      </text>
      <text
        x="614"
        y="49"
        textAnchor="end"
        fontSize="8.6"
        fontWeight="700"
        fill={themeInk(powerState)}
      >
        {bioPowerPct !== null ? `${bioPowerPct.toFixed(1)}%` : "—"}
      </text>
      <rect
        x="474"
        y="54"
        width="136"
        height="11"
        rx="3"
        fill="var(--wash)"
        stroke="var(--graph-border)"
      />
      {pwrBarW > 0 && (
        <rect
          x="475"
          y="55"
          width={Math.max(3, pwrBarW - 2)}
          height="9"
          rx="2"
          fill={adaptiveThemeStroke(powerState)}
        />
      )}
      {/* 80% power target dashed line */}
      <line
        x1="582.8"
        y1="52"
        x2="582.8"
        y2="67"
        stroke="var(--pine)"
        strokeWidth="1.3"
        strokeDasharray="2 2"
      />
      {claimedTickX !== null && underpowered && (
        <line
          x1={claimedTickX.toFixed(1)}
          y1="52"
          x2={claimedTickX.toFixed(1)}
          y2="67"
          stroke="var(--legend-secondary)"
          strokeWidth="1.4"
        />
      )}
      <text
        x="582.8"
        y="76"
        textAnchor="middle"
        fontSize="7.4"
        fill="var(--ok-ink)"
      >
        80% gate
      </text>

      {/* 95% CI Forest Whisker */}
      <text
        x="474"
        y="92"
        fontSize="8.5"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        True Bio 95% CI
      </text>
      <line
        x1="476"
        y1="110"
        x2="612"
        y2="110"
        stroke="var(--graph-border)"
        strokeWidth="1.2"
      />
      {/* Null 0 vertical reference */}
      <line
        x1={xForCi(0).toFixed(1)}
        y1="98"
        x2={xForCi(0).toFixed(1)}
        y2="122"
        stroke="var(--legend-secondary)"
        strokeWidth="1.2"
        strokeDasharray="2 2"
      />
      <text
        x={xForCi(0).toFixed(1)}
        y="131"
        textAnchor="middle"
        fontSize="7.4"
        fill="var(--alert-ink)"
      >
        0
      </text>
      {powerChecked && ciLow !== null && ciHigh !== null ? (
        <>
          <line
            x1={xForCi(ciLow).toFixed(1)}
            y1="110"
            x2={xForCi(ciHigh).toFixed(1)}
            y2="110"
            stroke={adaptiveThemeStroke(powerState)}
            strokeWidth="2.4"
          />
          <circle
            cx={xForCi((ciLow + ciHigh) / 2).toFixed(1)}
            cy="110"
            r="3.2"
            fill={adaptiveThemeStroke(powerState)}
          />
          <text
            x="612"
            y="131"
            textAnchor="end"
            fontSize="7.8"
            fontWeight="700"
            fill={themeInk(powerState)}
          >
            {`[${ciLow >= 0 ? "+" : ""}${ciLow.toFixed(2)}, ${ciHigh >= 0 ? "+" : ""}${ciHigh.toFixed(2)}]`}
          </text>
        </>
      ) : (
        <text
          x="556"
          y="113"
          textAnchor="middle"
          fontSize="8"
          fill="var(--muted)"
        >
          Not computed
        </text>
      )}

      {/* Audit Dossier Seal Badge */}
      <rect
        x="472"
        y="142"
        width="144"
        height="52"
        rx="5"
        fill={themeFill(sealState)}
        stroke={adaptiveThemeStroke(sealState)}
        strokeWidth="1.3"
      />
      {/* Shield / Seal icon */}
      <path
        d="M490,152 l9,3 v8 c0,6 -4,10 -9,12 c-5,-2 -9,-6 -9,-12 v-8 z"
        fill={dossierSealed ? adaptiveThemeStroke(sealState) : "var(--paper)"}
        stroke={adaptiveThemeStroke(sealState)}
        strokeWidth="1.4"
      />
      <text
        x="506"
        y="159"
        fontSize="8.6"
        fontWeight="700"
        fill="var(--graph-text)"
      >
        Audit Dossier Seal
      </text>
      <text
        x="506"
        y="173"
        fontSize="8.2"
        fontWeight="700"
        fill={themeInk(sealState)}
      >
        {dossierSealed
          ? `SEALED (${probesLoggedCount}/4)`
          : `UNSEALED (${probesLoggedCount}/4)`}
      </text>
      <text x="506" y="186" fontSize="7.5" fill="var(--muted)">
        {sealDigest
          ? `sha256:${sealDigest.slice(0, 8)}`
          : "Seal after 4/4 probes"}
      </text>
    </>
  );

  return {
    heading:
      "Synthetic experimental design, power & governance audit schematic",
    caption:
      "Derived from visible bench state: preregistration charter lock, N_bio vs n_tech replicate hierarchy and DEFF/ICC, 2×2 batch-by-arm blinding matrix, BH-FDR multiplicity gate, biological-N power/CI, and audit dossier seal.",
    badges,
    svg,
  };
}
