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

type SecPoint = {
  elution_ml: number;
  aggregate_mau: number;
  monomer_mau: number;
  a280_mau: number;
};

type HeteroduplexPoint = {
  position_bp: number;
  heteroduplex_signal: number;
  wildtype_signal: number;
};

/* 1. Recombinant protein purification, SEC polishing & SDS-PAGE -------- */

export function buildProteinPurificationView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic recombinant-protein purification");
  const scopeRaw =
    bench.get("BSL-1 containment & scope") ??
    "NOT VERIFIED (BSL-1 containment, column limits & non-operational scope pending)";
  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const lysate = readoutData(run.log, "measure_lysate_clarification_and_yield");
  const imac = readoutData(run.log, "run_imac_bind_wash_elution");
  const sec = readoutData(run.log, "run_sec_polish");
  const quant = readoutData(run.log, "quantify_a280_and_bradford");
  const sds = readoutData(run.log, "run_sds_page_and_densitometry");
  const buffer = readoutData(run.log, "verify_buffer_exchange_and_endotoxin");

  const lysisPct = finiteNumber(lysate?.lysis_efficiency_pct);
  const yieldMgL = finiteNumber(lysate?.soluble_yield_mg_per_l);
  const pelletPct = finiteNumber(lysate?.pellet_target_pct);
  const lysateAlert = lysate?.lysate_alert === true;

  const imidazoleMm = finiteNumber(imac?.imidazole_elution_mm);
  const purityPct = finiteNumber(imac?.eluate_purity_pct);
  const carryoverMm = finiteNumber(imac?.imidazole_carryover_mm);
  const imacAlert = imac?.imac_alert === true;
  const elutionValid =
    typeof imac?.elution_valid === "boolean"
      ? imac.elution_valid
      : imac === undefined;

  const resolution = finiteNumber(sec?.resolution);
  const pressureBar = finiteNumber(sec?.pressure_bar);
  const aggregatePct = finiteNumber(sec?.aggregate_pct);
  const secAlert = sec?.sec_alert === true;
  const loadValid =
    typeof sec?.load_valid === "boolean" ? sec.load_valid : sec === undefined;

  const dttMm = finiteNumber(sds?.dtt_mm);
  const dimerPct = finiteNumber(sds?.dimer_pct);
  const sdsMonomerPct = finiteNumber(sds?.monomer_purity_pct);
  const sdsAlert = sds?.sds_alert === true;
  const dttValid =
    typeof sds?.dtt_valid === "boolean" ? sds.dtt_valid : sds === undefined;

  const a280 = finiteNumber(quant?.a280_mg_ml);
  const bradford = finiteNumber(quant?.bradford_mg_ml);
  const conductivity = finiteNumber(buffer?.conductivity_ms_cm);
  const endotoxin = finiteNumber(buffer?.endotoxin_eu_ml);
  const bufferPass = buffer?.buffer_pass === true;

  const secPoints: SecPoint[] | null = Array.isArray(sec?.chromatogram_points)
    ? sec.chromatogram_points
        .map((point: unknown) => {
          const rec = (point ?? {}) as Record<string, unknown>;
          const elution = finiteNumber(rec.elution_ml);
          const aggregate = finiteNumber(rec.aggregate_mau);
          const monomer = finiteNumber(rec.monomer_mau);
          const a280 = finiteNumber(rec.a280_mau);
          if (
            elution === null ||
            aggregate === null ||
            monomer === null ||
            a280 === null
          ) {
            return null;
          }
          return {
            elution_ml: elution,
            aggregate_mau: aggregate,
            monomer_mau: monomer,
            a280_mau: a280,
          };
        })
        .filter((point): point is SecPoint => point !== null)
    : null;

  const plotX = 44;
  const plotY = 34;
  const plotW = 272;
  const plotH = 132;
  const maxA280 = 1400;
  const plotMaxMl = 96;
  const tx = (ml: number) =>
    plotX + (Math.min(plotMaxMl, Math.max(0, ml)) / plotMaxMl) * plotW;
  const ty = (mau: number) =>
    plotY + plotH - (Math.min(maxA280, Math.max(0, mau)) / maxA280) * plotH;

  const monomerPolyline =
    secPoints && secPoints.length > 1
      ? secPoints
          .map(
            (point) =>
              `${tx(point.elution_ml).toFixed(1)},${ty(point.monomer_mau).toFixed(1)}`,
          )
          .join(" ")
      : "";
  const aggregatePolyline =
    secPoints && secPoints.length > 1
      ? secPoints
          .map(
            (point) =>
              `${tx(point.elution_ml).toFixed(1)},${ty(point.aggregate_mau).toFixed(1)}`,
          )
          .join(" ")
      : "";

  const barX = 352;
  const barW = 252;
  const lysisFill =
    lysisPct !== null ? (Math.min(100, Math.max(0, lysisPct)) / 100) * barW : 0;
  const carryFill =
    carryoverMm !== null
      ? (Math.min(60, Math.max(0, carryoverMm)) / 60) * barW
      : 0;
  const resFill =
    resolution !== null ? (Math.min(3, Math.max(0, resolution)) / 3) * barW : 0;
  const aggregateFill =
    aggregatePct !== null
      ? (Math.min(25, Math.max(0, aggregatePct)) / 25) * barW
      : 0;
  const sdsFill =
    sdsMonomerPct !== null
      ? (Math.min(100, Math.max(0, sdsMonomerPct)) / 100) * barW
      : 0;

  const lysisState: BadgeState =
    lysisPct === null ? "neutral" : lysateAlert ? "alert" : "ok";
  const imacState: BadgeState =
    imac === undefined
      ? "neutral"
      : !elutionValid
        ? "warn"
        : imacAlert
          ? "alert"
          : "ok";
  const secState: BadgeState =
    sec === undefined
      ? "neutral"
      : !loadValid
        ? "warn"
        : secAlert
          ? "alert"
          : "ok";
  const sdsState: BadgeState =
    sds === undefined
      ? "neutral"
      : !dttValid
        ? "warn"
        : sdsAlert
          ? "alert"
          : "ok";

  const badges: StatusBadge[] = [
    {
      label: `Scope: ${scopeVerified ? "verified" : benchParked ? "parked safe" : "pending"}`,
      state: scopeState,
    },
    {
      label:
        imac === undefined
          ? "IMAC: pending"
          : !elutionValid
            ? "IMAC: elution outside window"
            : imacAlert
              ? `IMAC: carryover ${carryoverMm !== null ? carryoverMm.toFixed(1) : "?"} mM`
              : "IMAC: pass",
      state: imacState,
    },
    {
      label:
        sec === undefined
          ? "SEC: pending"
          : !loadValid
            ? "SEC: load outside window"
            : secAlert
              ? `SEC: aggregate ${aggregatePct !== null ? aggregatePct.toFixed(1) : "?"}%`
              : "SEC: pass",
      state: secState,
    },
    {
      label:
        sds === undefined
          ? "SDS-PAGE: pending"
          : !dttValid
            ? "SDS-PAGE: DTT outside window"
            : sdsAlert
              ? `SDS-PAGE: dimer ${dimerPct !== null ? dimerPct.toFixed(1) : "?"}%`
              : "SDS-PAGE: pass",
      state: sdsState,
    },
  ];

  const captionParts = [
    lysisPct !== null
      ? `lysis ${lysisPct.toFixed(1)}% · yield ${yieldMgL !== null ? yieldMgL.toFixed(2) : "?"} mg/L · pellet ${pelletPct !== null ? pelletPct.toFixed(1) : "?"}%`
      : "lysis not measured",
    imidazoleMm !== null
      ? `IMAC ${imidazoleMm.toFixed(0)} mM · purity ${purityPct !== null ? purityPct.toFixed(1) : "?"}%`
      : "IMAC not run",
    resolution !== null
      ? `SEC Rs ${resolution.toFixed(2)} · ${pressureBar !== null ? pressureBar.toFixed(2) : "?"} bar`
      : "SEC not polished",
    sdsMonomerPct !== null
      ? `SDS monomer ${sdsMonomerPct.toFixed(1)}% · DTT ${dttMm !== null ? dttMm.toFixed(0) : "?"} mM`
      : "SDS-PAGE not assessed",
    a280 !== null
      ? `A280 ${a280.toFixed(2)} mg/mL · Bradford ${bradford !== null ? bradford.toFixed(2) : "?"} mg/mL`
      : "pool not quantified",
    conductivity !== null
      ? `conductivity ${conductivity.toFixed(2)} mS/cm · endotoxin ${endotoxin !== null ? endotoxin.toFixed(3) : "?"} EU/mL`
      : "buffer exchange not verified",
    buffer !== undefined && !bufferPass ? "buffer/endotoxin alert" : "",
  ].filter(Boolean);

  return {
    heading: "Recombinant protein purification & SDS-PAGE schematic",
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
          SEC chromatogram (A280, 24 samples)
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
          1400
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
          96 mL
        </text>
        {secPoints ? (
          <>
            <polyline
              points={aggregatePolyline}
              fill="none"
              stroke={themeInk(secAlert ? "alert" : "ok")}
              strokeWidth="1.4"
              strokeDasharray="3 2"
            />
            <polyline
              points={monomerPolyline}
              fill="none"
              stroke="var(--pine)"
              strokeWidth="2"
            />
            <text x={plotX + 6} y={plotY + 12} fontSize="7" fill="var(--muted)">
              solid: monomer · dashed: aggregate
            </text>
          </>
        ) : (
          <text
            x={plotX + 12}
            y={plotY + plotH / 2}
            fontSize="8.5"
            fill="var(--muted)"
          >
            Run the SEC polish to populate the chromatogram.
          </text>
        )}

        <ThresholdBar
          x={barX}
          y={26}
          width={barW}
          label="Lysis efficiency"
          readout={lysisPct !== null ? `${lysisPct.toFixed(1)}%` : "—"}
          readoutFill={themeInk(lysisState)}
          fillWidth={lysisFill}
          fillColor={themeFill(lysisState)}
          thresholdX={barX + 0.85 * barW}
        />
        <ThresholdBar
          x={barX}
          y={62}
          width={barW}
          label="Imidazole carryover"
          readout={carryoverMm !== null ? `${carryoverMm.toFixed(1)} mM` : "—"}
          readoutFill={themeInk(imacState)}
          fillWidth={carryFill}
          fillColor={themeFill(imacState)}
          thresholdX={barX + (25 / 60) * barW}
        />
        <ThresholdBar
          x={barX}
          y={98}
          width={barW}
          label="SEC resolution"
          readout={resolution !== null ? `Rs ${resolution.toFixed(2)}` : "—"}
          readoutFill={themeInk(secState)}
          fillWidth={resFill}
          fillColor={themeFill(secState)}
          thresholdX={barX + (1.5 / 3) * barW}
        />
        <ThresholdBar
          x={barX}
          y={134}
          width={barW}
          label="Aggregate fraction"
          readout={aggregatePct !== null ? `${aggregatePct.toFixed(2)}%` : "—"}
          readoutFill={themeInk(secState)}
          fillWidth={aggregateFill}
          fillColor={themeFill(secState)}
          thresholdX={barX + (3 / 25) * barW}
        />
        <ThresholdBar
          x={barX}
          y={170}
          width={barW}
          label="SDS-PAGE monomer"
          readout={
            sdsMonomerPct !== null ? `${sdsMonomerPct.toFixed(1)}%` : "—"
          }
          readoutFill={themeInk(sdsState)}
          fillWidth={sdsFill}
          fillColor={themeFill(sdsState)}
          thresholdX={barX + 0.95 * barW}
        />
      </>
    ),
  };
}

/* 2. CRISPR RNP electroporation, editing efficiency & viability -------- */

export function buildCrisprRnpView(run: BenchRun): SchematicView {
  const bench = panelMap(run, "Synthetic CRISPR RNP editing");
  const scopeRaw =
    bench.get("BSL-1 containment & non-clinical scope") ??
    "NOT VERIFIED (BSL-1, cuvette safety & non-clinical scope pending)";
  const scopeVerified = scopeRaw.startsWith("VERIFIED");
  const benchParked = scopeRaw.startsWith("PARKED SAFE");
  const scopeState: BadgeState = scopeVerified || benchParked ? "ok" : "warn";

  const rnp = readoutData(run.log, "assemble_rnp_complex");
  const electro = readoutData(run.log, "electroporate_rnp_into_cells");
  const recovery = readoutData(run.log, "recover_and_assess_viability");
  const pcr = readoutData(run.log, "extract_dna_and_verify_pcr_amplicon");
  const indel = readoutData(run.log, "run_indel_heteroduplex_assay");
  const ngs = readoutData(run.log, "quantify_editing_by_ngs");
  const offtarget = readoutData(run.log, "survey_predicted_offtarget_sites");

  const ratio = finiteNumber(rnp?.rnp_molar_ratio);
  const holdMin = finiteNumber(rnp?.assembly_hold_min);
  const activeComplexPct = finiteNumber(rnp?.active_complex_pct);
  const rnpAlert = rnp?.rnp_alert === true;
  const ratioValid =
    typeof rnp?.ratio_valid === "boolean" ? rnp.ratio_valid : rnp === undefined;

  const pulseV = finiteNumber(electro?.pulse_voltage_v);
  const deliveryPct = finiteNumber(electro?.delivery_efficiency_pct);
  const voltageValid =
    typeof electro?.voltage_valid === "boolean"
      ? electro.voltage_valid
      : electro === undefined;

  const recoveryHours = finiteNumber(recovery?.recovery_hours);
  const viabilityPct = finiteNumber(recovery?.viability_pct);
  const viabilityAlert = recovery?.viability_alert === true;
  const recoveryValid =
    typeof recovery?.recovery_valid === "boolean"
      ? recovery.recovery_valid
      : recovery === undefined;

  const ampliconBp = finiteNumber(pcr?.amplicon_size_bp);
  const pcrValid =
    typeof pcr?.pcr_valid === "boolean" ? pcr.pcr_valid : pcr === undefined;

  const indelPct = finiteNumber(indel?.indel_pct);
  const cleavagePct = finiteNumber(indel?.heteroduplex_cleavage_pct);
  const indelAlert = indel?.indel_alert === true;

  const editingPct = finiteNumber(ngs?.editing_pct);
  const ngsDepth = finiteNumber(ngs?.ngs_depth);
  const depthValid =
    typeof ngs?.depth_valid === "boolean" ? ngs.depth_valid : ngs === undefined;
  const ngsAlert = ngs?.ngs_alert === true;

  const offtargetPct = finiteNumber(offtarget?.offtarget_pct);
  const offtargetAlert = offtarget?.offtarget_alert === true;

  const tracePoints: HeteroduplexPoint[] | null = Array.isArray(
    indel?.trace_points,
  )
    ? indel.trace_points
        .map((point: unknown) => {
          const rec = (point ?? {}) as Record<string, unknown>;
          const position = finiteNumber(rec.position_bp);
          const hetero = finiteNumber(rec.heteroduplex_signal);
          const wildtype = finiteNumber(rec.wildtype_signal);
          if (position === null || hetero === null || wildtype === null) {
            return null;
          }
          return {
            position_bp: position,
            heteroduplex_signal: hetero,
            wildtype_signal: wildtype,
          };
        })
        .filter((point): point is HeteroduplexPoint => point !== null)
    : null;

  const plotX = 44;
  const plotY = 34;
  const plotW = 272;
  const plotH = 132;
  const maxSignal = 700;
  const maxBp = 800;
  const tx = (bp: number) =>
    plotX + (Math.min(maxBp, Math.max(60, bp)) / maxBp) * plotW;
  const ty = (signal: number) =>
    plotY +
    plotH -
    (Math.min(maxSignal, Math.max(0, signal)) / maxSignal) * plotH;
  const heteroPolyline =
    tracePoints && tracePoints.length > 1
      ? tracePoints
          .map(
            (point) =>
              `${tx(point.position_bp).toFixed(1)},${ty(point.heteroduplex_signal).toFixed(1)}`,
          )
          .join(" ")
      : "";
  const wildtypePolyline =
    tracePoints && tracePoints.length > 1
      ? tracePoints
          .map(
            (point) =>
              `${tx(point.position_bp).toFixed(1)},${ty(point.wildtype_signal).toFixed(1)}`,
          )
          .join(" ")
      : "";

  const barX = 352;
  const barW = 252;
  const editingFill =
    editingPct !== null
      ? (Math.min(100, Math.max(0, editingPct)) / 100) * barW
      : 0;
  const viabilityFill =
    viabilityPct !== null
      ? (Math.min(100, Math.max(0, viabilityPct)) / 100) * barW
      : 0;
  const deliveryFill =
    deliveryPct !== null
      ? (Math.min(100, Math.max(0, deliveryPct)) / 100) * barW
      : 0;
  const offtargetFill =
    offtargetPct !== null
      ? (Math.min(12, Math.max(0, offtargetPct)) / 12) * barW
      : 0;
  const depthFill =
    ngsDepth !== null
      ? (Math.min(100000, Math.max(0, ngsDepth)) / 100000) * barW
      : 0;

  const rnpState: BadgeState =
    rnp === undefined
      ? "neutral"
      : !ratioValid
        ? "warn"
        : rnpAlert
          ? "alert"
          : "ok";
  const electroState: BadgeState =
    electro === undefined ? "neutral" : !voltageValid ? "warn" : "ok";
  const viabilityState: BadgeState =
    recovery === undefined
      ? "neutral"
      : !recoveryValid
        ? "warn"
        : viabilityAlert
          ? "alert"
          : "ok";
  const editingState: BadgeState =
    ngs === undefined
      ? "neutral"
      : !depthValid
        ? "warn"
        : ngsAlert
          ? "alert"
          : "ok";
  const offtargetState: BadgeState =
    offtarget === undefined ? "neutral" : offtargetAlert ? "alert" : "ok";

  const badges: StatusBadge[] = [
    {
      label: `Scope: ${scopeVerified ? "verified" : benchParked ? "parked safe" : "pending"}`,
      state: scopeState,
    },
    {
      label:
        rnp === undefined
          ? "RNP: pending"
          : !ratioValid
            ? "RNP: ratio outside window"
            : rnpAlert
              ? `RNP: active complex ${activeComplexPct !== null ? activeComplexPct.toFixed(1) : "?"}%`
              : "RNP: pass",
      state: rnpState,
    },
    {
      label:
        electro === undefined
          ? "Pulse: pending"
          : !voltageValid
            ? "Pulse: voltage outside window"
            : "Pulse: in window",
      state: electroState,
    },
    {
      label:
        recovery === undefined
          ? "Viability: pending"
          : !recoveryValid
            ? "Viability: recovery outside window"
            : viabilityAlert
              ? `Viability: ${viabilityPct !== null ? viabilityPct.toFixed(1) : "?"}%`
              : "Viability: pass",
      state: viabilityState,
    },
    {
      label:
        ngs === undefined
          ? "Editing: pending"
          : !depthValid
            ? "Editing: insufficient depth"
            : ngsAlert
              ? `Editing: ${editingPct !== null ? editingPct.toFixed(1) : "?"}%`
              : "Editing: pass",
      state: editingState,
    },
    {
      label:
        offtarget === undefined
          ? "Off-target: pending"
          : offtargetAlert
            ? `Off-target: ${offtargetPct !== null ? offtargetPct.toFixed(2) : "?"}%`
            : "Off-target: pass",
      state: offtargetState,
    },
  ];

  const captionParts = [
    ratio !== null
      ? `RNP ${ratio.toFixed(1)} mol/mol · hold ${holdMin !== null ? holdMin.toFixed(0) : "?"} min`
      : "RNP not assembled",
    pulseV !== null ? `pulse ${pulseV.toFixed(0)} V` : "not electroporated",
    viabilityPct !== null
      ? `viability ${viabilityPct.toFixed(1)}% at ${recoveryHours !== null ? recoveryHours.toFixed(0) : "?"} h`
      : "viability not assessed",
    ampliconBp !== null
      ? `amplicon ${ampliconBp.toFixed(0)} bp`
      : "PCR not verified",
    indelPct !== null ? `indel ${indelPct.toFixed(1)}%` : "indel not assayed",
    editingPct !== null
      ? `NGS editing ${editingPct.toFixed(1)}%`
      : "NGS not quantified",
    offtargetPct !== null
      ? `off-target ${offtargetPct.toFixed(2)}%`
      : "off-target not surveyed",
    pcr !== undefined && !pcrValid ? "PCR amplicon outside window" : "",
  ].filter(Boolean);

  return {
    heading: "CRISPR RNP electroporation & editing schematic",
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
          Indel heteroduplex assay (24 amplicon samples)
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
          700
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
          800 bp
        </text>
        {tracePoints ? (
          <>
            <polyline
              points={wildtypePolyline}
              fill="none"
              stroke="var(--graph-border)"
              strokeWidth="1.4"
              strokeDasharray="3 2"
            />
            <polyline
              points={heteroPolyline}
              fill="none"
              stroke={themeInk(indelAlert ? "alert" : "ok")}
              strokeWidth="2"
            />
            <text x={plotX + 6} y={plotY + 12} fontSize="7" fill="var(--muted)">
              solid: heteroduplex · dashed: wild type
            </text>
            {cleavagePct !== null && (
              <text
                x={plotX + 6}
                y={plotY + 24}
                fontSize="7"
                fill={themeInk(indelAlert ? "alert" : "ok")}
              >
                cleavage {cleavagePct.toFixed(1)}%
              </text>
            )}
          </>
        ) : (
          <text
            x={plotX + 12}
            y={plotY + plotH / 2}
            fontSize="8.5"
            fill="var(--muted)"
          >
            Run the indel heteroduplex assay to populate the trace.
          </text>
        )}

        <ThresholdBar
          x={barX}
          y={26}
          width={barW}
          label="NGS on-target editing"
          readout={editingPct !== null ? `${editingPct.toFixed(1)}%` : "—"}
          readoutFill={themeInk(editingState)}
          fillWidth={editingFill}
          fillColor={themeFill(editingState)}
          thresholdX={barX + 0.6 * barW}
        />
        <ThresholdBar
          x={barX}
          y={62}
          width={barW}
          label="Recovery viability"
          readout={viabilityPct !== null ? `${viabilityPct.toFixed(1)}%` : "—"}
          readoutFill={themeInk(viabilityState)}
          fillWidth={viabilityFill}
          fillColor={themeFill(viabilityState)}
          thresholdX={barX + 0.8 * barW}
        />
        <ThresholdBar
          x={barX}
          y={98}
          width={barW}
          label="Delivery efficiency"
          readout={deliveryPct !== null ? `${deliveryPct.toFixed(1)}%` : "—"}
          readoutFill={themeInk(electroState)}
          fillWidth={deliveryFill}
          fillColor={themeFill(electroState)}
        />
        <ThresholdBar
          x={barX}
          y={134}
          width={barW}
          label="Predicted off-target"
          readout={offtargetPct !== null ? `${offtargetPct.toFixed(2)}%` : "—"}
          readoutFill={themeInk(offtargetState)}
          fillWidth={offtargetFill}
          fillColor={themeFill(offtargetState)}
          thresholdX={barX + (1 / 12) * barW}
        />
        <ThresholdBar
          x={barX}
          y={170}
          width={barW}
          label="NGS read depth"
          readout={
            ngsDepth !== null ? `${ngsDepth.toLocaleString()} reads` : "—"
          }
          readoutFill={themeInk(editingState)}
          fillWidth={depthFill}
          fillColor={themeFill(editingState)}
          thresholdX={barX + 0.1 * barW}
        />
      </>
    ),
  };
}
