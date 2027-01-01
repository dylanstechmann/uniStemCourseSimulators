import type { BenchRun } from "../../types";
import { ThresholdBar } from "./primitives";
import {
  finiteNumber,
  panelMap,
  readoutData,
  themeFill,
  themeInk,
  type BadgeState,
  type SchematicView,
  type StatusBadge,
} from "./shared";

type ExpansionPoint = {
  day: number;
  viable_fold: number;
  exhausted_fraction_pct: number;
};

export function buildCellTherapyManufacturingView(
  run: BenchRun,
): SchematicView {
  const bench = panelMap(run, "Synthetic CAR-T manufacturing");
  const scopeRaw =
    bench.get("Scope, gowning & waste segregation") ??
    "NOT VERIFIED (scope, gowning & teaching-cell boundary pending)";
  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const activation = readoutData(run.log, "thaw_and_activate_t_cells");
  const transduce = readoutData(run.log, "transduce_with_model_vector");
  const expansion = readoutData(run.log, "expand_in_instrumented_bioreactor");
  const count = readoutData(run.log, "sample_and_count_viability");
  const flow = readoutData(run.log, "measure_car_expression_by_flow");
  const release = readoutData(run.log, "run_release_awareness_panel");
  const identity = readoutData(
    run.log,
    "audit_chain_of_identity_and_traceability",
  );

  const beadRatio = finiteNumber(activation?.bead_to_cell_ratio);
  const activationPct = finiteNumber(activation?.activation_pct);
  const activationAlert = activation?.activation_alert === true;
  const activationValid =
    typeof activation?.activation_valid === "boolean"
      ? activation.activation_valid
      : activation === undefined;

  const moi = finiteNumber(transduce?.moi);
  const transductionPct = finiteNumber(transduce?.transduction_pct);
  const transduceAlert = transduce?.transduce_alert === true;
  const moiValid =
    typeof transduce?.moi_valid === "boolean"
      ? transduce.moi_valid
      : transduce === undefined;

  const expansionDays = finiteNumber(expansion?.expansion_days);
  const expansionFold = finiteNumber(expansion?.expansion_fold);
  const viabilityPct = finiteNumber(expansion?.viability_pct);
  const exhaustedPct = finiteNumber(expansion?.exhausted_fraction_pct);
  const expansionAlert = expansion?.expansion_alert === true;
  const daysValid =
    typeof expansion?.days_valid === "boolean"
      ? expansion.days_valid
      : expansion === undefined;

  const carExpressionPct = finiteNumber(flow?.car_expression_pct);
  const carAlert = flow?.car_alert === true;

  const sterilityPositive = release?.sterility_positive === true;
  const endotoxinEuMl = finiteNumber(release?.endotoxin_eu_ml);
  const releasePass = release?.release_pass === true;
  const oosFields = Array.isArray(release?.oos_fields)
    ? release.oos_fields.filter(
        (field): field is string => typeof field === "string",
      )
    : [];

  const viableCells = finiteNumber(count?.viable_cells);
  const identityRecords = finiteNumber(identity?.records_audited);
  const identityPass = identity?.identity_pass === true;

  const curvePoints: ExpansionPoint[] | null = Array.isArray(
    expansion?.expansion_curve_points,
  )
    ? expansion.expansion_curve_points
        .map((point: unknown) => {
          const rec = (point ?? {}) as Record<string, unknown>;
          const day = finiteNumber(rec.day);
          const fold = finiteNumber(rec.viable_fold);
          const exhausted = finiteNumber(rec.exhausted_fraction_pct);
          if (day === null || fold === null || exhausted === null) {
            return null;
          }
          return {
            day,
            viable_fold: fold,
            exhausted_fraction_pct: exhausted,
          };
        })
        .filter((point): point is ExpansionPoint => point !== null)
    : null;

  const plotX = 44;
  const plotY = 34;
  const plotW = 272;
  const plotH = 132;
  const maxFold = 250;
  const maxDay = 21;
  const tx = (day: number) =>
    plotX + (Math.min(maxDay, Math.max(0, day)) / maxDay) * plotW;
  const ty = (fold: number) =>
    plotY + plotH - (Math.min(maxFold, Math.max(0, fold)) / maxFold) * plotH;
  const foldPolyline =
    curvePoints && curvePoints.length > 1
      ? curvePoints
          .map(
            (point) =>
              `${tx(point.day).toFixed(1)},${ty(point.viable_fold).toFixed(1)}`,
          )
          .join(" ")
      : "";
  const exhaustionPolyline =
    curvePoints && curvePoints.length > 1
      ? curvePoints
          .map(
            (point) =>
              `${tx(point.day).toFixed(1)},${ty(
                (point.exhausted_fraction_pct / 65) * maxFold,
              ).toFixed(1)}`,
          )
          .join(" ")
      : "";

  const barX = 352;
  const barW = 252;
  const foldFill =
    expansionFold !== null
      ? (Math.min(maxFold, Math.max(0, expansionFold)) / maxFold) * barW
      : 0;
  const viabilityFill =
    viabilityPct !== null
      ? (Math.min(100, Math.max(0, viabilityPct)) / 100) * barW
      : 0;
  const carFill =
    carExpressionPct !== null
      ? (Math.min(100, Math.max(0, carExpressionPct)) / 100) * barW
      : 0;
  const exhaustedFill =
    exhaustedPct !== null
      ? (Math.min(65, Math.max(0, exhaustedPct)) / 65) * barW
      : 0;
  const endotoxinFill =
    endotoxinEuMl !== null
      ? (Math.min(3, Math.max(0, endotoxinEuMl)) / 3) * barW
      : 0;

  const activationState: BadgeState =
    activation === undefined
      ? "neutral"
      : !activationValid
        ? "warn"
        : activationAlert
          ? "alert"
          : "ok";
  const transduceState: BadgeState =
    transduce === undefined
      ? "neutral"
      : !moiValid
        ? "warn"
        : transduceAlert
          ? "alert"
          : "ok";
  const expansionState: BadgeState =
    expansion === undefined
      ? "neutral"
      : !daysValid
        ? "warn"
        : expansionAlert
          ? "alert"
          : "ok";
  const carState: BadgeState =
    flow === undefined ? "neutral" : carAlert ? "alert" : "ok";
  const releaseState: BadgeState =
    release === undefined ? "neutral" : releasePass ? "ok" : "alert";

  const badges: StatusBadge[] = [
    {
      label: `Scope: ${scopeVerified ? "verified" : benchParked ? "parked safe" : "pending"}`,
      state: scopeState,
    },
    {
      label:
        activation === undefined
          ? "Activation: pending"
          : !activationValid
            ? "Activation: bead ratio outside window"
            : activationAlert
              ? `Activation: ${activationPct !== null ? activationPct.toFixed(1) : "?"}%`
              : "Activation: pass",
      state: activationState,
    },
    {
      label:
        transduce === undefined
          ? "Transduction: pending"
          : !moiValid
            ? "Transduction: MOI outside window"
            : transduceAlert
              ? `Transduction: CAR ${transductionPct !== null ? transductionPct.toFixed(1) : "?"}%`
              : "Transduction: pass",
      state: transduceState,
    },
    {
      label:
        expansion === undefined
          ? "Expansion: pending"
          : !daysValid
            ? "Expansion: duration outside window"
            : expansionAlert
              ? `Expansion: ${expansionFold !== null ? expansionFold.toFixed(0) : "?"}×`
              : "Expansion: pass",
      state: expansionState,
    },
    {
      label:
        flow === undefined
          ? "CAR flow: pending"
          : carAlert
            ? `CAR flow: ${carExpressionPct !== null ? carExpressionPct.toFixed(1) : "?"}%`
            : "CAR flow: pass",
      state: carState,
    },
    {
      label:
        release === undefined
          ? "Release: pending"
          : releasePass
            ? "Release: pass"
            : `Release: OOS (${oosFields.join(", ") || "panel"})`,
      state: releaseState,
    },
  ];

  const captionParts = [
    beadRatio !== null
      ? `beads ${beadRatio.toFixed(2)}/cell · activation ${activationPct !== null ? activationPct.toFixed(1) : "?"}%`
      : "activation not run",
    moi !== null ? `MOI ${moi.toFixed(1)}` : "transduction not run",
    expansionFold !== null
      ? `expansion ${expansionFold.toFixed(1)}× over ${expansionDays !== null ? expansionDays.toFixed(0) : "?"} d`
      : "expansion not run",
    viableCells !== null
      ? `${viableCells.toLocaleString()} viable cells`
      : "count not sampled",
    carExpressionPct !== null
      ? `CAR ${carExpressionPct.toFixed(1)}%`
      : "CAR not measured",
    endotoxinEuMl !== null
      ? `endotoxin ${endotoxinEuMl.toFixed(2)} EU/mL`
      : "release not run",
    identityRecords !== null
      ? `${identityRecords} identity records · ${identityPass ? "intact" : "broken"}`
      : "identity not audited",
    oosFields.length > 0 ? `OOS: ${oosFields.join(", ")}` : "",
  ].filter(Boolean);

  return {
    heading: "CAR-T manufacturing & release-awareness schematic",
    caption: `${captionParts.join(" · ")}.`,
    badges,
    svg: (
      <>
        <text
          x={plotX}
          y={20}
          fontSize="9"
          fontWeight="700"
          fill="var(--graph-text)"
        >
          Bioreactor expansion (viable fold & exhaustion, 24 samples)
        </text>
        <line
          x1={plotX}
          y1={plotY + plotH}
          x2={plotX + plotW}
          y2={plotY + plotH}
          stroke="var(--graph-border)"
          strokeWidth="1"
        />
        <line
          x1={plotX}
          y1={plotY}
          x2={plotX}
          y2={plotY + plotH}
          stroke="var(--graph-border)"
          strokeWidth="1"
        />
        <text
          x={plotX - 2}
          y={plotY + 6}
          textAnchor="end"
          fontSize="7"
          fill="var(--muted)"
        >
          250×
        </text>
        <text
          x={plotX - 2}
          y={plotY + plotH}
          textAnchor="end"
          fontSize="7"
          fill="var(--muted)"
        >
          0
        </text>
        <text
          x={plotX + plotW}
          y={plotY + plotH + 12}
          textAnchor="end"
          fontSize="7"
          fill="var(--muted)"
        >
          21 d
        </text>
        {curvePoints ? (
          <>
            <polyline
              points={exhaustionPolyline}
              fill="none"
              stroke="var(--warn-ink)"
              strokeWidth="1.3"
              strokeDasharray="3 2"
            />
            <polyline
              points={foldPolyline}
              fill="none"
              stroke={themeInk(expansionAlert ? "alert" : "ok")}
              strokeWidth="2"
            />
            <text x={plotX + 6} y={plotY + 12} fontSize="7" fill="var(--muted)">
              solid: viable fold · dashed: exhausted fraction
            </text>
          </>
        ) : (
          <text
            x={plotX + 12}
            y={plotY + plotH / 2}
            fontSize="8.5"
            fill="var(--muted)"
          >
            Run the bioreactor expansion to populate the growth curve.
          </text>
        )}

        <ThresholdBar
          x={barX}
          y={26}
          width={barW}
          label="Expansion fold"
          readout={
            expansionFold !== null ? `${expansionFold.toFixed(0)}×` : "—"
          }
          readoutFill={themeInk(expansionState)}
          fillWidth={foldFill}
          fillColor={themeFill(expansionState)}
          thresholdX={barX + (50 / maxFold) * barW}
        />
        <ThresholdBar
          x={barX}
          y={62}
          width={barW}
          label="Harvest viability"
          readout={viabilityPct !== null ? `${viabilityPct.toFixed(1)}%` : "—"}
          readoutFill={themeInk(expansionState)}
          fillWidth={viabilityFill}
          fillColor={themeFill(expansionState)}
          thresholdX={barX + 0.8 * barW}
        />
        <ThresholdBar
          x={barX}
          y={98}
          width={barW}
          label="CAR expression"
          readout={
            carExpressionPct !== null ? `${carExpressionPct.toFixed(1)}%` : "—"
          }
          readoutFill={themeInk(carState)}
          fillWidth={carFill}
          fillColor={themeFill(carState)}
          thresholdX={barX + 0.4 * barW}
        />
        <ThresholdBar
          x={barX}
          y={134}
          width={barW}
          label="Exhausted phenotype"
          readout={exhaustedPct !== null ? `${exhaustedPct.toFixed(1)}%` : "—"}
          readoutFill={themeInk(expansionState)}
          fillWidth={exhaustedFill}
          fillColor={themeFill(expansionState)}
          thresholdX={barX + (20 / 65) * barW}
        />
        <ThresholdBar
          x={barX}
          y={170}
          width={barW}
          label="Release endotoxin"
          readout={
            endotoxinEuMl !== null ? `${endotoxinEuMl.toFixed(2)} EU/mL` : "—"
          }
          readoutFill={themeInk(releaseState)}
          fillWidth={endotoxinFill}
          fillColor={themeFill(releaseState)}
          thresholdX={barX + (0.5 / 3) * barW}
        />
        {sterilityPositive && (
          <text
            x={plotX + 6}
            y={plotY + plotH + 30}
            fontSize="8"
            fontWeight="700"
            fill="var(--alert-ink)"
          >
            Sterility POSITIVE — hold batch.
          </text>
        )}
      </>
    ),
  };
}
