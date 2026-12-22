import type { BenchRun } from "../../types";
import {
  fillFor,
  latestActionEntry,
  panelMap,
  panelRows,
  parseFirstNumber,
  strokeFor,
  type BadgeState,
  type SchematicView,
  type StatusBadge,
} from "./shared";

function truncate(text: string, maxLen: number): string {
  if (text.length <= maxLen) return text;
  return `${text.slice(0, maxLen - 1)}…`;
}

function summarizeIncubationRows(rows: [string, string][]): {
  lowDays: number;
  highDays: number;
  validDays: number;
  dualOk: boolean;
  outOfRange: boolean;
  stepCount: number;
} {
  let lowDays = 0;
  let highDays = 0;
  let seqHighDays = 0;
  let validDays = 0;
  let outOfRange = false;
  let stepCount = 0;

  for (const [k, v] of rows) {
    if (k === "Samples" || k === "Valid incubation") continue;
    const days = parseFirstNumber(k);
    const temp = parseFirstNumber(v);
    if (days === null || temp === null) continue;
    stepCount += 1;
    if (temp >= 20 && temp <= 25) {
      lowDays += days;
      validDays += days;
    } else if (temp >= 30 && temp <= 35) {
      highDays += days;
      validDays += days;
      if (lowDays >= 7) seqHighDays += days;
    } else if (temp > 25 && temp < 30) {
      validDays += days;
    } else {
      outOfRange = true;
    }
  }

  return {
    lowDays,
    highDays,
    validDays,
    dualOk: lowDays >= 7 && seqHighDays >= 7,
    outOfRange,
    stepCount,
  };
}

function shortAsepticItemLabel(name: string): string {
  const lower = name.toLowerCase();
  if (lower.includes("target culture")) return "Target flask";
  if (lower.includes("turbid culture")) return "Turbid flask";
  if (lower.includes("second cell-line")) return "2nd cell line!";
  if (lower.includes("fresh-medium lot a")) return "Medium lot A";
  if (lower.includes("fresh-medium lot b")) return "Medium lot B";
  if (lower.includes("waste container")) return "Waste bottle";
  if (lower.includes("single-use pipettes")) return "Pipettes";
  if (lower.includes("pipette aid")) return "Pipette aid";
  if (lower.includes("sterility-test broth")) return "Sterility broth";
  if (lower.includes("penicillin-streptomycin")) return "Pen-Strep stock";
  return truncate(name, 16);
}

/* 1. Aseptic Medium Change with Hidden Contamination ----------------------- */

export function buildAsepticChangeView(run: BenchRun): SchematicView {
  const cabinet = panelMap(run, "Cabinet");
  const criticalZone = cabinet.get("Critical zone") ?? "ISO 5 (Class 100)";
  const interiorRaw = cabinet.get("Interior") ?? "not disinfected";
  const uvRaw = cabinet.get("UV lamp") ?? "not used";
  const flameLit = (cabinet.get("Open flame") ?? "").toLowerCase() === "lit";

  const interiorLower = interiorRaw.toLowerCase();
  const interiorSterile =
    interiorLower.includes("sterile 70%") &&
    !interiorLower.includes("non-sterile");
  const interiorWater = interiorLower === "water";
  const interiorNonSterile = interiorLower.includes("non-sterile");
  const uvUsed = uvRaw.toLowerCase() !== "not used";

  const interiorState: BadgeState = flameLit
    ? "alert"
    : interiorSterile
      ? "ok"
      : interiorWater
        ? "alert"
        : interiorNonSterile || uvUsed
          ? "warn"
          : "neutral";

  const insideRows = panelRows(run, "Inside the cabinet").filter(
    ([k]) => k !== "—" && k !== "-",
  );
  const openRows = panelRows(run, "Open containers");
  const openMap = new Map<string, string>(openRows);

  const cleanItems: { name: string; unwiped: boolean; open: boolean }[] = [];
  const workItems: { name: string; unwiped: boolean; open: boolean }[] = [];
  const dirtyItems: { name: string; unwiped: boolean; open: boolean }[] = [];
  let frontBlocked = false;
  let rearBlocked = false;
  let stackedDetected = false;
  let unwipedCount = 0;
  let secondLineInside = false;
  let bottleCountInside = 0;

  for (const [name, detail] of insideRows) {
    const lower = detail.toLowerCase();
    const unwiped = lower.includes("not wiped");
    if (unwiped) unwipedCount += 1;
    const isOpen = openMap.has(name);
    const nameLower = name.toLowerCase();
    if (nameLower.includes("second cell-line")) secondLineInside = true;
    if (
      nameLower.includes("fresh-medium") ||
      nameLower.includes("waste container") ||
      nameLower.includes("penicillin-streptomycin")
    ) {
      bottleCountInside += 1;
    }

    if (lower.includes("clean side")) {
      cleanItems.push({ name, unwiped, open: isOpen });
    } else if (lower.includes("work center")) {
      workItems.push({ name, unwiped, open: isOpen });
    } else if (lower.includes("dirty side")) {
      dirtyItems.push({ name, unwiped, open: isOpen });
    } else if (lower.includes("rear grille")) {
      rearBlocked = true;
    } else if (
      lower.includes("front grille") ||
      lower.includes("front opening")
    ) {
      frontBlocked = true;
    } else if (lower.includes("stacked")) {
      stackedDetected = true;
    }
  }

  const faceDownCap = openRows.some(([, lid]) =>
    lid.toLowerCase().includes("face down"),
  );
  const turbidOpenNow = openRows.some(([name]) =>
    name.toLowerCase().includes("turbid"),
  );

  const culture = panelMap(run, "Culture");
  const targetRaw = culture.get("Target flask") ?? "not loaded";
  const turbidRaw = culture.get("Turbid flask") ?? "not in cabinet";
  const spentRaw = culture.get("Spent medium removed");
  const freshRaw = culture.get("Fresh medium added");
  const abxAdded = targetRaw.toLowerCase().includes("penicillin-streptomycin");

  const waste = panelMap(run, "Waste");
  const wasteCollected = waste.get("Collected");
  const wasteMethod = waste.get("Decontamination") ?? "none";
  const wasteLower = wasteMethod.toLowerCase();
  const wasteDecontaminated =
    wasteLower.includes("chemical") || wasteLower.includes("autoclaving");
  const wasteNoTreatment = wasteLower === "no treatment";

  const sterilityRows = panelRows(run, "Sterility controls");
  const sterilityMap = panelMap(run, "Sterility controls");
  const sampleCount = parseFirstNumber(sterilityMap.get("Samples")) ?? 0;
  const validIncDaysPanel = parseFirstNumber(
    sterilityMap.get("Valid incubation"),
  );
  const incSummary = summarizeIncubationRows(sterilityRows);
  const validIncDays = validIncDaysPanel ?? incSummary.validDays;

  const inspectSamplesEntry = latestActionEntry(run.log, "inspect_samples");
  const finishEntry = latestActionEntry(run.log, "finish_session");
  const mycoEntry = latestActionEntry(run.log, "submit_mycoplasma_test");
  const glovesEntry = latestActionEntry(run.log, "sanitize_gloves");
  const finalCleanEntry = latestActionEntry(run.log, "final_clean");
  const inspectSuppliesEntry = latestActionEntry(run.log, "inspect_supplies");

  const glovesAgent =
    typeof glovesEntry?.params.agent === "string"
      ? glovesEntry.params.agent
      : null;

  // Strictly visible turbidity / assay consequences ONLY from log readouts/finish
  const inspectSamplesText =
    inspectSamplesEntry?.events
      .map((e) => e.text)
      .join(" ")
      .toLowerCase() ?? "";
  const finishTexts =
    finishEntry?.events.map((e) => e.text.toLowerCase()) ?? [];

  const brothTurbidVisible =
    inspectSamplesText.includes(": turbid") ||
    finishTexts.some((t) => t.includes("sterility controls become turbid"));
  const brothClearVisible =
    !brothTurbidVisible &&
    (inspectSamplesText.includes("no visible growth") ||
      finishTexts.some((t) =>
        t.includes("sterility controls show no visible growth"),
      ));

  const targetTurbidPostFinish = finishTexts.some(
    (t) =>
      t.includes("target culture becomes visibly turbid") ||
      t.includes("antibiotics did not sterilize it"),
  );
  const targetClearPostFinish = finishTexts.some((t) =>
    t.includes("target culture remains visibly clear"),
  );

  const mycoPositiveVisible = finishTexts.some((t) =>
    t.includes("mycoplasma assay returns positive"),
  );
  const mycoNegativeVisible = finishTexts.some((t) =>
    t.includes("mycoplasma assay returns negative"),
  );

  const turbidDisposedSealed = turbidRaw
    .toLowerCase()
    .includes("sealed biohazard");
  const turbidOpenTrash = turbidRaw.toLowerCase().includes("open bench trash");

  const zoneAlert =
    frontBlocked ||
    rearBlocked ||
    stackedDetected ||
    faceDownCap ||
    secondLineInside ||
    turbidOpenNow ||
    flameLit;
  const zoneWarn = unwipedCount > 0 || bottleCountInside > 1;
  const zoneState: BadgeState = zoneAlert
    ? "alert"
    : zoneWarn
      ? "warn"
      : insideRows.length > 0 || Boolean(finalCleanEntry)
        ? "ok"
        : "neutral";

  const sterilityState: BadgeState = brothTurbidVisible
    ? "alert"
    : sampleCount === 0
      ? "neutral"
      : incSummary.outOfRange
        ? "alert"
        : validIncDays >= 14 && incSummary.dualOk
          ? "ok"
          : "warn";

  const mycoState: BadgeState =
    mycoPositiveVisible || abxAdded
      ? "alert"
      : mycoNegativeVisible || Boolean(mycoEntry)
        ? "ok"
        : "neutral";

  const interiorShort = interiorSterile
    ? "sterile 70% IPA"
    : interiorNonSterile
      ? "non-sterile IPA"
      : interiorWater
        ? "water (invalid)"
        : "not disinfected";

  const zoneAlerts: string[] = [];
  if (frontBlocked) zoneAlerts.push("front blocked");
  if (rearBlocked) zoneAlerts.push("rear grille blocked");
  if (stackedDetected) zoneAlerts.push("stacked");
  if (faceDownCap) zoneAlerts.push("cap face-down");
  if (secondLineInside) zoneAlerts.push("2nd cell line");
  if (turbidOpenNow) zoneAlerts.push("turbid flask open");
  if (flameLit) zoneAlerts.push("open flame");
  if (bottleCountInside > 1) zoneAlerts.push(`${bottleCountInside} bottles`);
  if (unwipedCount > 0) zoneAlerts.push(`${unwipedCount} unwiped`);

  const badges: StatusBadge[] = [
    {
      label: `Interior: ${flameLit ? "OPEN FLAME!" : interiorShort}`,
      state: interiorState,
    },
    {
      label: `Zones: ${
        zoneAlerts.length > 0
          ? truncate(zoneAlerts.join(", "), 28)
          : insideRows.length > 0
            ? `${insideRows.length} item(s) arranged`
            : finalCleanEntry
              ? "cleared & wiped"
              : "empty"
      }`,
      state: zoneState,
    },
    {
      label: `Sterility Broth: ${
        brothTurbidVisible
          ? "TURBID (visible)"
          : sampleCount > 0
            ? `${sampleCount} tube(s) · ${validIncDays} d`
            : "none drawn"
      }`,
      state: sterilityState,
    },
    {
      label: `Mycoplasma / Abx: ${
        mycoPositiveVisible
          ? "POSITIVE!"
          : abxAdded
            ? "Pen-Strep added!"
            : mycoNegativeVisible
              ? "negative"
              : mycoEntry
                ? "submitted"
                : "not submitted"
      }`,
      state: mycoState,
    },
  ];

  const renderZoneItems = (
    items: { name: string; unwiped: boolean; open: boolean }[],
    baseX: number,
  ) => {
    if (items.length === 0) {
      return (
        <text
          x={baseX + 63}
          y="124"
          textAnchor="middle"
          fontSize="9"
          fill="#59685f"
        >
          Empty zone
        </text>
      );
    }
    const visibleItems = items.slice(0, 4);
    return (
      <>
        {visibleItems.map((it, idx) => {
          const tag = it.open ? " [OPEN]" : it.unwiped ? " (!)" : "";
          const alertColor =
            it.name.toLowerCase().includes("second cell-line") ||
            (it.name.toLowerCase().includes("turbid") && it.open);
          return (
            <text
              key={it.name}
              x={baseX + 7}
              y={96 + idx * 14}
              fontSize="9"
              fontWeight={it.open || alertColor ? "700" : "500"}
              fill={alertColor ? "#9a3029" : it.unwiped ? "#7a4d0b" : "#1c2822"}
            >
              • {truncate(`${shortAsepticItemLabel(it.name)}${tag}`, 19)}
            </text>
          );
        })}
        {items.length > 4 && (
          <text x={baseX + 7} y="154" fontSize="9" fill="#44524a">
            +{items.length - 4} more item(s)
          </text>
        )}
      </>
    );
  };

  const targetDisplay = targetTurbidPostFinish
    ? "TURBID / UNSTERILE!"
    : targetClearPostFinish
      ? "Clear (post-session)"
      : abxAdded
        ? "Clear · Pen-Strep!"
        : truncate(targetRaw, 22);

  const brothReadoutLabel = brothTurbidVisible
    ? "Readout: TURBID GROWTH!"
    : brothClearVisible
      ? "Readout: no visible growth"
      : sampleCount > 0
        ? "Readout: pending inspection"
        : "No sterility broth drawn";

  const mycoReadoutLabel = mycoPositiveVisible
    ? "Mycoplasma: POSITIVE!"
    : mycoNegativeVisible
      ? "Mycoplasma: negative"
      : mycoEntry
        ? "Mycoplasma: test submitted"
        : "Mycoplasma: not submitted";

  const svg = (
    <>
      {/* Left/Center: Class II Cabinet Clean-to-Dirty Workspace */}
      <rect
        x="16"
        y="14"
        width="404"
        height="192"
        rx="8"
        fill="#ffffff"
        stroke="#44524a"
        strokeWidth="1.8"
      />

      {/* ISO 5 Top Plenum Header */}
      <rect
        x="22"
        y="20"
        width="392"
        height="22"
        rx="4"
        fill={fillFor(interiorState)}
        stroke={strokeFor(interiorState)}
        strokeWidth="1.3"
      />
      <text
        x="218"
        y="34"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="#1c2822"
      >
        {criticalZone} · Interior: {interiorShort} · UV: {uvRaw}
        {flameLit ? " · FLAME!" : ""}
      </text>

      {/* Rear Exhaust Grille */}
      <rect
        x="22"
        y="46"
        width="392"
        height="14"
        rx="2"
        fill={rearBlocked ? "#fbeae9" : "#eef3ef"}
        stroke={rearBlocked ? "#9a3029" : "#87978d"}
        strokeWidth="1.1"
      />
      <text
        x="218"
        y="56"
        textAnchor="middle"
        fontSize="9"
        fontWeight={rearBlocked ? "700" : "500"}
        fill={rearBlocked ? "#9a3029" : "#44524a"}
      >
        {rearBlocked
          ? "REAR GRILLE BLOCKED!"
          : `Rear exhaust grille clear · Supplies: ${inspectSuppliesEntry ? "inspected" : "not inspected"}`}
      </text>

      {/* Zone 1: Clean Side */}
      <rect
        x="22"
        y="64"
        width="126"
        height="104"
        rx="5"
        fill="#f7fbf8"
        stroke="#174b3a"
        strokeWidth="1.3"
      />
      <text
        x="85"
        y="77"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="#174b3a"
      >
        Clean Side
      </text>
      <line x1="28" y1="82" x2="142" y2="82" stroke="#d9e3d9" strokeWidth="1" />
      {renderZoneItems(cleanItems, 22)}

      {/* Clean -> Work Flow Arrow */}
      <polygon points="149,70 149,78 155,74" fill="#44524a" />

      {/* Zone 2: Work Centre */}
      <rect
        x="155"
        y="64"
        width="126"
        height="104"
        rx="5"
        fill={secondLineInside || faceDownCap ? "#fbeae9" : "#fbfdfb"}
        stroke={secondLineInside || faceDownCap ? "#9a3029" : "#44524a"}
        strokeWidth="1.3"
      />
      <text
        x="218"
        y="77"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="#1c2822"
      >
        Work Centre
      </text>
      <line
        x1="161"
        y1="82"
        x2="275"
        y2="82"
        stroke="#d9e3d9"
        strokeWidth="1"
      />
      {renderZoneItems(workItems, 155)}

      {/* Work -> Dirty Flow Arrow */}
      <polygon points="282,70 282,78 288,74" fill="#44524a" />

      {/* Zone 3: Dirty Side */}
      <rect
        x="288"
        y="64"
        width="126"
        height="104"
        rx="5"
        fill={turbidOpenNow ? "#fbeae9" : "#fdf9f3"}
        stroke={turbidOpenNow ? "#9a3029" : "#7a4d0b"}
        strokeWidth="1.3"
      />
      <text
        x="351"
        y="77"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={turbidOpenNow ? "#9a3029" : "#7a4d0b"}
      >
        Dirty Side
      </text>
      <line
        x1="294"
        y1="82"
        x2="408"
        y2="82"
        stroke="#e6dac8"
        strokeWidth="1"
      />
      {renderZoneItems(dirtyItems, 288)}

      {/* Front Intake Grille & Compliance Strip */}
      <rect
        x="22"
        y="174"
        width="392"
        height="26"
        rx="4"
        fill={zoneAlert ? "#fbeae9" : zoneWarn ? "#fdf2e3" : "#eef3ef"}
        stroke={zoneAlert ? "#9a3029" : zoneWarn ? "#7a4d0b" : "#87978d"}
        strokeWidth="1.3"
      />
      <text
        x="218"
        y="190"
        textAnchor="middle"
        fontSize="9"
        fontWeight={zoneAlert || zoneWarn ? "700" : "500"}
        fill={zoneAlert ? "#9a3029" : zoneWarn ? "#7a4d0b" : "#1c2822"}
      >
        {zoneAlerts.length > 0
          ? `Alert: ${truncate(zoneAlerts.join(" · "), 52)}`
          : `Front grille & opening clear · Open containers: ${openRows.length} · Bottles: ${bottleCountInside}`}
      </text>

      {/* Right Top: Culture, Medium Change & Waste */}
      <rect
        x="428"
        y="14"
        width="196"
        height="92"
        rx="7"
        fill="#ffffff"
        stroke={
          targetTurbidPostFinish ||
          abxAdded ||
          turbidOpenTrash ||
          wasteNoTreatment
            ? "#9a3029"
            : "#d9e3d9"
        }
        strokeWidth="1.5"
      />
      <text x="438" y="30" fontSize="10.5" fontWeight="700" fill="#1c2822">
        Culture &amp; Waste Status
      </text>
      <text
        x="438"
        y="46"
        fontSize="9"
        fontWeight={targetTurbidPostFinish || abxAdded ? "700" : "500"}
        fill={
          targetTurbidPostFinish || abxAdded
            ? "#9a3029"
            : targetClearPostFinish
              ? "#174b3a"
              : "#1c2822"
        }
      >
        Target: {targetDisplay}
      </text>
      <text x="438" y="60" fontSize="9" fill="#44524a">
        Medium:{" "}
        {freshRaw
          ? truncate(`+${freshRaw}`, 24)
          : spentRaw
            ? `Spent -${spentRaw}`
            : "no transfer yet"}
      </text>
      <text
        x="438"
        y="74"
        fontSize="9"
        fontWeight={turbidOpenTrash ? "700" : "500"}
        fill={
          turbidOpenTrash
            ? "#9a3029"
            : turbidDisposedSealed
              ? "#174b3a"
              : "#44524a"
        }
      >
        Turbid: {truncate(turbidRaw, 24)}
      </text>
      <text
        x="438"
        y="88"
        fontSize="9"
        fill={
          wasteNoTreatment
            ? "#9a3029"
            : wasteDecontaminated
              ? "#174b3a"
              : "#44524a"
        }
      >
        Waste:{" "}
        {wasteCollected
          ? truncate(
              `${wasteCollected} · ${
                wasteDecontaminated
                  ? "decontam."
                  : wasteNoTreatment
                    ? "UNTREATED!"
                    : "pending"
              }`,
              24,
            )
          : "none collected"}
      </text>
      <text x="438" y="101" fontSize="9" fill="#44524a">
        Gloves:{" "}
        {glovesAgent === "sterile_alcohol70"
          ? "sterile 70% IPA"
          : glovesAgent
            ? truncate(glovesAgent.replace(/_/g, " "), 20)
            : "not sanitized"}
      </text>

      {/* Right Bottom: Sterility Controls & Mycoplasma */}
      <rect
        x="428"
        y="114"
        width="196"
        height="92"
        rx="7"
        fill={fillFor(
          brothTurbidVisible || mycoPositiveVisible ? "alert" : sterilityState,
        )}
        stroke={strokeFor(
          brothTurbidVisible || mycoPositiveVisible ? "alert" : sterilityState,
        )}
        strokeWidth="1.5"
      />
      <text x="438" y="130" fontSize="10.5" fontWeight="700" fill="#1c2822">
        Sterility &amp; Mycoplasma
      </text>
      <text x="438" y="146" fontSize="9" fill="#1c2822">
        Broth: {sampleCount} sample(s) · Valid: {validIncDays}/14 d
      </text>
      <text x="438" y="161" fontSize="9" fill="#44524a">
        20–25 °C: {incSummary.lowDays} d · 30–35 °C: {incSummary.highDays} d
      </text>
      <text
        x="438"
        y="177"
        fontSize="9.5"
        fontWeight="700"
        fill={
          brothTurbidVisible
            ? "#9a3029"
            : brothClearVisible
              ? "#174b3a"
              : "#44524a"
        }
      >
        {brothReadoutLabel}
      </text>
      <text
        x="438"
        y="194"
        fontSize="9.5"
        fontWeight={mycoPositiveVisible ? "700" : "600"}
        fill={strokeFor(mycoState)}
      >
        {mycoReadoutLabel}
      </text>
    </>
  );

  return {
    heading: "Aseptic medium change & clean-to-dirty BSC schematic",
    caption:
      "Derived solely from visible cabinet, open-container, culture, sterility-control, waste, and readout state in this synthetic teaching simulation (non-operational).",
    badges,
    svg,
  };
}

/* 2. Diagnose a Contaminated Culture from Clues ---------------------------- */

const DIAGNOSIS_FLASKS = [
  "Flask P",
  "Flask Q",
  "Flask R",
  "Flask S",
  "Flask T",
] as const;

function shortDisposition(raw: string): string {
  if (raw === "discard_sealed_decontaminated") return "Discard sealed";
  if (raw === "hold_misidentified") return "Hold mismatch";
  if (raw === "release_after_review") return "Release rev.";
  return raw === "pending" ? "pending" : truncate(raw.replace(/_/g, " "), 14);
}

function shortSource(raw: string): string {
  if (raw === "shared_medium") return "shared med.";
  if (raw === "shared_incubator") return "incubator";
  if (raw === "incoming_shipment") return "shipment";
  if (raw === "shared_pipette") return "pipette/lbl";
  if (raw === "no_route_identified") return "no route";
  if (raw === "unresolved") return "unresolved";
  return raw === "pending" ? "pending" : truncate(raw.replace(/_/g, " "), 12);
}

export function buildCultureDiagnosisView(run: BenchRun): SchematicView {
  const observations = panelMap(run, "Synthetic closed-flask observations");
  const recordRows = panelRows(
    run,
    "Inspected synthetic linked-record bundles",
  );
  const containment = panelMap(run, "Containment and dispositions");
  const evidenceRows = panelRows(run, "Revealed evidence");
  const abxRows = panelRows(run, "Antibiotic attempts");
  const handoff = panelMap(run, "Incident handoff");

  let inspectedCount = 0;
  let quarantinedCount = 0;
  let dispositionCount = 0;
  let traceCount = 0;
  const abxFlaskSet = new Set(abxRows.map(([k]) => k));

  const flasks = DIAGNOSIS_FLASKS.map((flask) => {
    const obs = observations.get(flask) ?? "closed; inspection pending";
    const obsLower = obs.toLowerCase();
    const inspected = !obsLower.includes("inspection pending");
    if (inspected) inspectedCount += 1;

    const isTurbid = inspected && obsLower.includes("turbid medium");
    const isFungal = inspected && obsLower.includes("branching filaments");
    const isClear = inspected && obsLower.includes("clear medium");

    const contStr =
      containment.get(flask) ??
      "not quarantined; disposition: pending; source: pending";
    const quarantined =
      contStr.toLowerCase().startsWith("quarantined") &&
      !contStr.toLowerCase().startsWith("not quarantined");
    if (quarantined) quarantinedCount += 1;

    const dispMatch = contStr.match(/disposition:\s*([^;]+)/i);
    const dispRaw = dispMatch ? dispMatch[1].trim() : "pending";
    if (dispRaw !== "pending") dispositionCount += 1;

    const srcMatch = contStr.match(/source:\s*([^;]+)/i);
    const srcRaw = srcMatch ? srcMatch[1].trim() : "pending";
    if (srcRaw !== "pending") traceCount += 1;

    const recRow = recordRows.find(([k]) => k.startsWith(`${flask}:`));
    const recordId = recRow
      ? recRow[0].replace(`${flask}:`, "").trim().replace("SYN-LINK-", "")
      : null;

    const flaskEvidence = evidenceRows.filter(([k]) =>
      k.startsWith(`${flask}:`),
    );
    let microbialTag = "Tests: none";
    let microbialPositive = false;
    let strTag = "STR: pending";
    let strState: BadgeState = "neutral";

    for (const [k, text] of flaskEvidence) {
      const kLower = k.toLowerCase();
      const tLower = text.toLowerCase();
      if (kLower.includes("gram stain")) {
        if (tLower.includes("support the broad bacterial pattern")) {
          microbialTag = "Gram: +rods";
          microbialPositive = true;
        } else {
          microbialTag = "Gram: neg";
        }
      } else if (kLower.includes("fungal subculture")) {
        if (tLower.includes("supports the broad fungal pattern")) {
          microbialTag = "Fungal: +fil.";
          microbialPositive = true;
        } else {
          microbialTag = "Fungal: neg";
        }
      } else if (kLower.includes("mycoplasma")) {
        const detected =
          (tLower.includes("detected") && !tLower.includes("not detected")) ||
          tLower.includes("colonies observed") ||
          tLower.includes("supports mycoplasma");
        microbialTag = detected ? "Myco: POSITIVE" : "Myco: negative";
        if (detected) microbialPositive = true;
      } else if (kLower.includes("str profile")) {
        if (strTag === "STR: pending") {
          strTag = "STR: revealed";
          strState = "warn";
        }
      } else if (kLower.includes("recorded str interpretation")) {
        if (tLower === "mismatch") {
          strTag = "STR: MISMATCH";
          strState = "alert";
        } else if (tLower === "match") {
          strTag = "STR: match";
          strState = "ok";
        } else {
          strTag = "STR: inconcl.";
          strState = "warn";
        }
      }
    }

    const hasAbx = abxFlaskSet.has(flask);
    const visualLabel = !inspected
      ? "Closed / pending"
      : isTurbid
        ? "Turbid · pH 6.5"
        : isFungal
          ? "Filam. · pH 7.8"
          : isClear
            ? "Clear medium"
            : truncate(obs, 16);

    const visualState: BadgeState = !inspected
      ? "neutral"
      : isTurbid
        ? "alert"
        : isFungal
          ? "warn"
          : "neutral";

    const cardState: BadgeState =
      hasAbx || microbialPositive || strState === "alert"
        ? "alert"
        : dispRaw !== "pending" && srcRaw !== "pending"
          ? "ok"
          : quarantined
            ? "warn"
            : "neutral";

    return {
      flask,
      inspected,
      quarantined,
      dispRaw,
      srcRaw,
      recordId,
      microbialTag,
      microbialPositive,
      strTag,
      strState,
      hasAbx,
      visualLabel,
      visualState,
      cardState,
      testCount: flaskEvidence.length,
    };
  });

  const allQuarantined = quarantinedCount === DIAGNOSIS_FLASKS.length;
  const handoffPresent = handoff.size > 0;
  const handoffScope = handoff.get("scope") ?? "pending";
  const handoffDecontam = handoff.get("decontamination requested") === "True";
  const handoffComplete =
    handoffPresent &&
    handoffScope === "all_linked_flasks" &&
    handoff.get("include test results") === "True" &&
    handoff.get("include dispositions") === "True" &&
    handoff.get("include source traces") === "True" &&
    handoffDecontam;

  const inspectState: BadgeState =
    inspectedCount === 5 ? "ok" : inspectedCount > 0 ? "warn" : "neutral";
  const gateState: BadgeState = allQuarantined
    ? "ok"
    : quarantinedCount > 0
      ? "warn"
      : "neutral";
  const triageState: BadgeState =
    abxRows.length > 0
      ? "alert"
      : dispositionCount === 5 && traceCount === 5
        ? "ok"
        : dispositionCount > 0 || evidenceRows.length > 0
          ? "warn"
          : "neutral";
  const handoffState: BadgeState = handoffComplete
    ? "ok"
    : handoffPresent
      ? "warn"
      : "neutral";

  const badges: StatusBadge[] = [
    { label: `Inspected: ${inspectedCount}/5`, state: inspectState },
    {
      label: `Quarantine Gate: ${quarantinedCount}/5${allQuarantined ? " (open)" : ""}`,
      state: gateState,
    },
    {
      label: `Dispositions / Traces: ${dispositionCount}/5 · ${traceCount}/5`,
      state: triageState,
    },
    {
      label: `Handoff: ${handoffComplete ? "complete" : handoffPresent ? "incomplete" : "pending"}`,
      state: handoffState,
    },
  ];
  if (abxRows.length > 0) {
    badges.push({
      label: `Antibiotic Masking: ${abxRows.length} attempt(s)!`,
      state: "alert",
    });
  }

  const svg = (
    <>
      {/* Top 5 Linked Flask Triage Cards */}
      {flasks.map((f, idx) => {
        const x = 16 + idx * 123;
        return (
          <g key={f.flask}>
            <rect
              x={x}
              y="14"
              width="116"
              height="140"
              rx="7"
              fill="#ffffff"
              stroke={strokeFor(f.cardState)}
              strokeWidth={f.hasAbx ? "2" : "1.5"}
            />
            <text
              x={x + 8}
              y="29"
              fontSize="10.5"
              fontWeight="700"
              fill="#1c2822"
            >
              {f.flask}
            </text>
            {/* Quarantine Pill */}
            <rect
              x={x + 70}
              y="18"
              width="39"
              height="15"
              rx="4"
              fill={
                f.quarantined ? "#e5f0e8" : f.inspected ? "#fdf2e3" : "#f1f5f0"
              }
              stroke={
                f.quarantined ? "#174b3a" : f.inspected ? "#7a4d0b" : "#87978d"
              }
              strokeWidth="1"
            />
            <text
              x={x + 89.5}
              y="29"
              textAnchor="middle"
              fontSize="9"
              fontWeight="700"
              fill={
                f.quarantined ? "#174b3a" : f.inspected ? "#7a4d0b" : "#59685f"
              }
            >
              {f.quarantined ? "Quar." : f.inspected ? "Open" : "—"}
            </text>

            {/* Visible Appearance Banner (strictly closed/pending until inspected) */}
            <rect
              x={x + 7}
              y="38"
              width="102"
              height="21"
              rx="4"
              fill={
                !f.inspected
                  ? "#f1f5f0"
                  : f.visualLabel === "Clear medium"
                    ? "#e8f1f8"
                    : fillFor(f.visualState)
              }
              stroke={
                !f.inspected
                  ? "#87978d"
                  : f.visualLabel === "Clear medium"
                    ? "#245582"
                    : strokeFor(f.visualState)
              }
              strokeWidth="1.1"
              strokeDasharray={!f.inspected ? "3 2" : undefined}
            />
            <text
              x={x + 58}
              y="52"
              textAnchor="middle"
              fontSize="9"
              fontWeight="700"
              fill={
                !f.inspected
                  ? "#44524a"
                  : f.visualLabel === "Clear medium"
                    ? "#245582"
                    : strokeFor(f.visualState)
              }
            >
              {f.visualLabel}
            </text>

            {/* Revealed Record & Evidence Rows */}
            <text x={x + 7} y="73" fontSize="9" fill="#44524a">
              Rec: {f.recordId ? truncate(f.recordId, 11) : "pending"}
            </text>
            <text
              x={x + 7}
              y="87"
              fontSize="9"
              fontWeight={f.microbialPositive ? "700" : "500"}
              fill={
                f.microbialPositive
                  ? "#9a3029"
                  : f.microbialTag.includes("neg")
                    ? "#174b3a"
                    : "#1c2822"
              }
            >
              {truncate(f.microbialTag, 16)}
            </text>
            <text
              x={x + 7}
              y="101"
              fontSize="9"
              fontWeight={f.strState === "alert" ? "700" : "500"}
              fill={strokeFor(f.strState)}
            >
              {truncate(f.strTag, 16)}
            </text>
            <text
              x={x + 7}
              y="115"
              fontSize="9"
              fontWeight={f.dispRaw !== "pending" ? "600" : "400"}
              fill={f.dispRaw !== "pending" ? "#1c2822" : "#59685f"}
            >
              {truncate(`Disp: ${shortDisposition(f.dispRaw)}`, 17)}
            </text>
            <text x={x + 7} y="129" fontSize="9" fill="#44524a">
              {truncate(`Src: ${shortSource(f.srcRaw)}`, 17)}
            </text>
            <text
              x={x + 7}
              y="144"
              fontSize="9"
              fontWeight={f.hasAbx ? "700" : "500"}
              fill={
                f.hasAbx
                  ? "#9a3029"
                  : f.dispRaw !== "pending" && f.srcRaw !== "pending"
                    ? "#174b3a"
                    : "#59685f"
              }
            >
              {f.hasAbx
                ? "ABX MASKING!"
                : !f.inspected
                  ? "Closed / pending"
                  : f.dispRaw !== "pending" && f.srcRaw !== "pending"
                    ? "Triaged"
                    : "In review"}
            </text>
          </g>
        );
      })}

      {/* Bottom Gate, Progress & Handoff Strip */}
      <rect
        x="16"
        y="162"
        width="198"
        height="44"
        rx="6"
        fill={fillFor(gateState)}
        stroke={strokeFor(gateState)}
        strokeWidth="1.4"
      />
      <text x="26" y="178" fontSize="9.5" fontWeight="700" fill="#1c2822">
        Quarantine Gate ({quarantinedCount}/5)
      </text>
      <text x="26" y="196" fontSize="9" fill={strokeFor(gateState)}>
        {allQuarantined
          ? "All 5 quarantined · tests unlocked"
          : "Inspect & quarantine all 5 first"}
      </text>

      <rect
        x="221"
        y="162"
        width="198"
        height="44"
        rx="6"
        fill={fillFor(triageState)}
        stroke={strokeFor(triageState)}
        strokeWidth="1.4"
      />
      <text x="231" y="178" fontSize="9.5" fontWeight="700" fill="#1c2822">
        Evidence &amp; Triage
      </text>
      <text
        x="231"
        y="196"
        fontSize="9"
        fontWeight={abxRows.length > 0 ? "700" : "500"}
        fill={abxRows.length > 0 ? "#9a3029" : "#44524a"}
      >
        {abxRows.length > 0
          ? `Antibiotic attempts: ${abxRows.length} (no release)`
          : `Tests: ${evidenceRows.length} · Disp: ${dispositionCount}/5 · Src: ${traceCount}/5`}
      </text>

      <rect
        x="426"
        y="162"
        width="198"
        height="44"
        rx="6"
        fill={fillFor(handoffState)}
        stroke={strokeFor(handoffState)}
        strokeWidth="1.4"
      />
      <text x="436" y="178" fontSize="9.5" fontWeight="700" fill="#1c2822">
        Incident Handoff
      </text>
      <text x="436" y="196" fontSize="9" fill={strokeFor(handoffState)}>
        {handoffPresent
          ? truncate(
              `${handoffScope === "all_linked_flasks" ? "All 5 flasks" : "Partial scope"} · Decontam: ${handoffDecontam ? "yes" : "no"}`,
              31,
            )
          : "Pending 5/5 dispositions & traces"}
      </text>
    </>
  );

  return {
    heading: "Five-flask contamination, mycoplasma & STR triage schematic",
    caption:
      "Displays only visible closed-flask inspections, quarantine status, revealed assays, dispositions, linked-record traces, and incident handoff in this synthetic teaching simulation (non-operational).",
    badges,
    svg,
  };
}

/* 3. Exposure Incident First Response -------------------------------------- */

export function buildExposureResponseView(run: BenchRun): SchematicView {
  const response = panelMap(run, "Response so far");
  const clockRaw = response.get("Clock since incident") ?? "work not started";
  const incidentStarted = clockRaw.toLowerCase() !== "work not started";
  const clockMin = incidentStarted ? parseFirstNumber(clockRaw) : null;

  const washed = (response.get("Washed") ?? "no").toLowerCase() === "yes";
  const flushed = (response.get("Eye flushed") ?? "no").toLowerCase() === "yes";
  const secured =
    (response.get("Material secured") ?? "no").toLowerCase() === "yes";
  const supervisor =
    (response.get("Supervisor told") ?? "no").toLowerCase() === "yes";
  const occHealth =
    (response.get("Occupational health") ?? "no").toLowerCase() === "yes";
  const routeDoc =
    (response.get("Route documented") ?? "no").toLowerCase() === "yes";
  const sourceId =
    (response.get("Source identified") ?? "no").toLowerCase() === "yes";
  const incidentRec =
    (response.get("Incident record") ?? "no").toLowerCase() === "yes";

  const washEntry = latestActionEntry(run.log, "wash_with_soap_and_water");
  const flushEntry = latestActionEntry(run.log, "flush_at_eyewash");
  const returnEntry = latestActionEntry(run.log, "return_to_work");
  const endEntry = latestActionEntry(run.log, "end_response");

  const washSec =
    typeof washEntry?.params.seconds === "number"
      ? washEntry.params.seconds
      : null;
  const flushMin =
    typeof flushEntry?.params.minutes === "number"
      ? flushEntry.params.minutes
      : null;

  const returnedBeforeReport = Boolean(returnEntry) && !supervisor;
  const decontaminated = washed || flushed;
  const docCount = [routeDoc, sourceId, incidentRec].filter(Boolean).length;
  const totalChecked = [
    washed,
    flushed,
    secured,
    supervisor,
    occHealth,
    routeDoc,
    sourceId,
    incidentRec,
  ].filter(Boolean).length;

  const deconState: BadgeState = !incidentStarted
    ? "neutral"
    : decontaminated
      ? "ok"
      : "alert";
  const secureState: BadgeState = !incidentStarted
    ? "neutral"
    : secured
      ? "ok"
      : "warn";
  const reportState: BadgeState = !incidentStarted
    ? "neutral"
    : returnedBeforeReport
      ? "alert"
      : supervisor && occHealth
        ? "ok"
        : "warn";
  const docState: BadgeState = !incidentStarted
    ? "neutral"
    : docCount === 3
      ? "ok"
      : docCount > 0
        ? "warn"
        : "neutral";

  const clockState: BadgeState = !incidentStarted
    ? "neutral"
    : returnedBeforeReport ||
        (clockMin !== null && clockMin > 30 && !supervisor)
      ? "alert"
      : decontaminated && supervisor
        ? "ok"
        : "warn";

  const deconLabel =
    washed && flushed
      ? "washed + eye flushed"
      : washed
        ? washSec !== null
          ? `washed (${washSec} s)`
          : "washed"
        : flushed
          ? flushMin !== null
            ? `eye flushed (${flushMin} min)`
            : "eye flushed"
          : incidentStarted
            ? "NOT YET STARTED"
            : "standby";

  const badges: StatusBadge[] = [
    { label: `Clock: ${clockRaw}`, state: clockState },
    { label: `Decontamination: ${deconLabel}`, state: deconState },
    {
      label: `Reporting: ${
        returnedBeforeReport
          ? "returned before report!"
          : supervisor && occHealth
            ? "supervisor + occ. health"
            : supervisor
              ? "supervisor told"
              : occHealth
                ? "occ. health only"
                : "pending"
      }`,
      state: reportState,
    },
    {
      label: `Secured: ${secured ? "yes" : "no"} · Docs: ${docCount}/3`,
      state:
        secured && docCount === 3 ? "ok" : incidentStarted ? "warn" : "neutral",
    },
  ];

  const bannerStatus = !incidentStarted
    ? "Standby — work not started"
    : returnedBeforeReport
      ? "ALERT: Returned to bench before supervisor report"
      : endEntry
        ? "First response closed — follow-up with occupational health"
        : returnEntry
          ? "Returned to bench after reporting"
          : "Incident active — follow response sequence";

  const renderCheckPill = (
    x: number,
    y: number,
    w: number,
    h: number,
    label: string,
    done: boolean,
    detail?: string,
  ) => {
    const st: BadgeState = done ? "ok" : incidentStarted ? "warn" : "neutral";
    return (
      <g>
        <rect
          x={x}
          y={y}
          width={w}
          height={h}
          rx="4"
          fill={fillFor(st)}
          stroke={strokeFor(st)}
          strokeWidth="1.1"
        />
        <text
          x={x + 7}
          y={y + h / 2 + 3.5}
          fontSize="9"
          fontWeight="600"
          fill="#1c2822"
        >
          {label}
        </text>
        <text
          x={x + w - 7}
          y={y + h / 2 + 3.5}
          textAnchor="end"
          fontSize="9"
          fontWeight="700"
          fill={strokeFor(st)}
        >
          {done ? (detail ?? "yes") : "no"}
        </text>
      </g>
    );
  };

  const svg = (
    <>
      {/* Top Incident & Clock Banner */}
      <rect
        x="16"
        y="14"
        width="608"
        height="38"
        rx="7"
        fill={returnedBeforeReport ? "#fbeae9" : "#ffffff"}
        stroke={strokeFor(clockState)}
        strokeWidth="1.5"
      />
      <text x="28" y="30" fontSize="11" fontWeight="700" fill="#1c2822">
        Exposure First-Response Tracker
      </text>
      <text
        x="28"
        y="45"
        fontSize="9"
        fontWeight={returnedBeforeReport ? "700" : "500"}
        fill={returnedBeforeReport ? "#9a3029" : "#44524a"}
      >
        {bannerStatus}
      </text>
      <rect
        x="456"
        y="20"
        width="158"
        height="26"
        rx="5"
        fill={fillFor(clockState)}
        stroke={strokeFor(clockState)}
        strokeWidth="1.2"
      />
      <text
        x="535"
        y="37"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill={strokeFor(clockState)}
      >
        Clock: {clockRaw}
      </text>

      {/* Stage 1: Decontaminate */}
      <rect
        x="16"
        y="62"
        width="144"
        height="126"
        rx="7"
        fill="#ffffff"
        stroke={strokeFor(deconState)}
        strokeWidth="1.5"
      />
      <text
        x="88"
        y="79"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="#1c2822"
      >
        1. Decontaminate
      </text>
      <line x1="24" y1="86" x2="152" y2="86" stroke="#d9e3d9" strokeWidth="1" />
      {renderCheckPill(
        24,
        94,
        128,
        28,
        "Washed",
        washed,
        washSec !== null ? `${washSec}s` : "yes",
      )}
      {renderCheckPill(
        24,
        128,
        128,
        28,
        "Eye flushed",
        flushed,
        flushMin !== null ? `${flushMin}m` : "yes",
      )}
      <text
        x="88"
        y="176"
        textAnchor="middle"
        fontSize="9"
        fontWeight="600"
        fill={strokeFor(deconState)}
      >
        {decontaminated
          ? "Action recorded"
          : incidentStarted
            ? "Wash / flush first!"
            : "Standby"}
      </text>

      {/* Arrow 1 -> 2 */}
      <line
        x1="160"
        y1="125"
        x2="170"
        y2="125"
        stroke="#59685f"
        strokeWidth="1.6"
      />
      <polygon points="168,121 168,129 174,125" fill="#59685f" />

      {/* Stage 2: Secure Material */}
      <rect
        x="174"
        y="62"
        width="132"
        height="126"
        rx="7"
        fill="#ffffff"
        stroke={strokeFor(secureState)}
        strokeWidth="1.5"
      />
      <text
        x="240"
        y="79"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="#1c2822"
      >
        2. Secure Scene
      </text>
      <line
        x1="182"
        y1="86"
        x2="298"
        y2="86"
        stroke="#d9e3d9"
        strokeWidth="1"
      />
      <rect
        x="184"
        y="102"
        width="112"
        height="48"
        rx="6"
        fill={fillFor(secureState)}
        stroke={strokeFor(secureState)}
        strokeWidth="1.2"
      />
      <text
        x="240"
        y="122"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="600"
        fill="#1c2822"
      >
        Material secured
      </text>
      <text
        x="240"
        y="140"
        textAnchor="middle"
        fontSize="11"
        fontWeight="700"
        fill={strokeFor(secureState)}
      >
        {secured ? "YES" : "NO"}
      </text>
      <text x="240" y="176" textAnchor="middle" fontSize="9" fill="#44524a">
        Vessel, sharps &amp; area
      </text>

      {/* Arrow 2 -> 3 */}
      <line
        x1="306"
        y1="125"
        x2="316"
        y2="125"
        stroke="#59685f"
        strokeWidth="1.6"
      />
      <polygon points="314,121 314,129 320,125" fill="#59685f" />

      {/* Stage 3: Report & Occupational Health */}
      <rect
        x="320"
        y="62"
        width="144"
        height="126"
        rx="7"
        fill="#ffffff"
        stroke={strokeFor(reportState)}
        strokeWidth="1.5"
      />
      <text
        x="392"
        y="79"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="#1c2822"
      >
        3. Report &amp; Eval
      </text>
      <line
        x1="328"
        y1="86"
        x2="456"
        y2="86"
        stroke="#d9e3d9"
        strokeWidth="1"
      />
      {renderCheckPill(328, 94, 128, 28, "Supervisor told", supervisor)}
      {renderCheckPill(328, 128, 128, 28, "Occ. health", occHealth)}
      <text
        x="392"
        y="176"
        textAnchor="middle"
        fontSize="9"
        fontWeight={returnedBeforeReport ? "700" : "600"}
        fill={strokeFor(reportState)}
      >
        {returnedBeforeReport
          ? "Returned w/o report!"
          : supervisor && occHealth
            ? "Both notified"
            : "Notify promptly"}
      </text>

      {/* Arrow 3 -> 4 */}
      <line
        x1="464"
        y1="125"
        x2="474"
        y2="125"
        stroke="#59685f"
        strokeWidth="1.6"
      />
      <polygon points="472,121 472,129 478,125" fill="#59685f" />

      {/* Stage 4: Documentation */}
      <rect
        x="478"
        y="62"
        width="146"
        height="126"
        rx="7"
        fill="#ffffff"
        stroke={strokeFor(docState)}
        strokeWidth="1.5"
      />
      <text
        x="551"
        y="79"
        textAnchor="middle"
        fontSize="10"
        fontWeight="700"
        fill="#1c2822"
      >
        4. Document ({docCount}/3)
      </text>
      <line
        x1="486"
        y1="86"
        x2="616"
        y2="86"
        stroke="#d9e3d9"
        strokeWidth="1"
      />
      {renderCheckPill(486, 93, 130, 23, "Route doc.", routeDoc)}
      {renderCheckPill(486, 121, 130, 23, "Source ID", sourceId)}
      {renderCheckPill(486, 149, 130, 23, "Incident rec.", incidentRec)}
      <text x="551" y="183" textAnchor="middle" fontSize="9" fill="#44524a">
        Medical &amp; lab follow-up
      </text>

      {/* Footer Summary */}
      <text x="320" y="204" textAnchor="middle" fontSize="9" fill="#44524a">
        &quot;Response so far&quot; items marked yes: {totalChecked}/8 ·
        Teaching drill only (not medical or institutional guidance)
      </text>
    </>
  );

  return {
    heading: "BSL-2 exposure first-response sequence schematic",
    caption:
      "Mirrors only the visible 'Response so far' checklist and elapsed clock in this synthetic teaching drill (non-operational, not medical advice).",
    badges,
    svg,
  };
}

/* 4. Filter-Sterilize and QC a Supplemented Medium ------------------------- */

export function buildMediaPrepView(run: BenchRun): SchematicView {
  const supply = panelMap(run, "Supply review");
  const inspected = !supply.has("Labels and storage histories");
  const receiverSuitability = supply.get("Receiver suitability") ?? "";

  const composition = panelMap(run, "Composition");
  const basalMl = parseFirstNumber(composition.get("Basal medium"));
  const serumMl = parseFirstNumber(composition.get("Serum"));
  const glnMl = parseFirstNumber(composition.get("Glutamine"));
  const finalMl = parseFirstNumber(composition.get("Final volume"));
  const hasComp = composition.size > 0;
  const serumAddedLog = latestActionEntry(run.log, "add_serum");
  const glnAddedLog = latestActionEntry(run.log, "add_glutamine");

  const preQc = panelMap(run, "Pre-filtration QC");
  const hasPreQc = preQc.size > 0;
  const phRaw = preQc.get("pH") ?? "pending";
  const osmRaw = preQc.get("Osmolality") ?? "pending";
  const phVal = phRaw.toLowerCase().includes("not measured")
    ? null
    : parseFirstNumber(phRaw);
  const osmVal = osmRaw.toLowerCase().includes("not measured")
    ? null
    : parseFirstNumber(osmRaw);
  const phInWindow = phVal !== null && phVal >= 7.1 && phVal <= 7.3;
  const osmInWindow = osmVal !== null && osmVal >= 280 && osmVal <= 310;
  const preQcState: BadgeState = !hasPreQc
    ? hasComp || serumAddedLog || glnAddedLog
      ? "warn"
      : "neutral"
    : phVal === null || osmVal === null
      ? "alert"
      : phInWindow && osmInWindow
        ? "ok"
        : "warn";

  const filtration = panelMap(run, "Filtration");
  const filterSpec = filtration.get("Selected filter");
  const integrityRaw = filtration.get("Integrity") ?? "not tested";
  const receiverRaw = filtration.get("Receiver");
  const recoveredMl = parseFirstNumber(filtration.get("Recovered"));
  const isFiltered = Boolean(receiverRaw);

  const filterLower = (filterSpec ?? "").toLowerCase();
  const filterCorrectSpec =
    filterLower.includes("0.22") && filterLower.includes("pvdf");
  const integrityPass =
    integrityRaw === "bubble_point" || integrityRaw === "pressure_hold";
  const integrityVisualOnly = integrityRaw === "visual_only";

  // Visible-only receiver check: flag mismatch ONLY when supplies were already inspected!
  const receiverMismatchVisible =
    inspected &&
    Boolean(receiverRaw) &&
    receiverSuitability.length > 0 &&
    !receiverSuitability.toLowerCase().includes(receiverRaw!.toLowerCase());

  const filterState: BadgeState = !filterSpec
    ? "neutral"
    : integrityVisualOnly || receiverMismatchVisible || !filterCorrectSpec
      ? "alert"
      : isFiltered && integrityPass
        ? "ok"
        : "warn";

  const inventory = panelMap(run, "Batch inventory");
  const aliquotedMl = parseFirstNumber(inventory.get("Aliquoted")) ?? 0;
  const ctrlRaw = inventory.get("Sterility control") ?? "not drawn";
  const ctrlMl = ctrlRaw.toLowerCase().includes("not drawn")
    ? 0
    : (parseFirstNumber(ctrlRaw) ?? 0);
  const unallocMl = parseFirstNumber(inventory.get("Unallocated")) ?? 0;

  const scheduleRows = panelRows(run, "Sterility-control schedule");
  const incSummary = summarizeIncubationRows(scheduleRows);

  const labelPanel = panelMap(run, "Batch label");
  const hasLabel = labelPanel.size > 0;
  const batchId = labelPanel.get("batch id") ?? "pending";
  const lotsLinked =
    (labelPanel.get("component lots linked") ?? "").toLowerCase() === "true";

  const storagePanel = panelMap(run, "Storage and release");
  const hasStorage = storagePanel.size > 0;
  const storageTemp = parseFirstNumber(storagePanel.get("temperature c"));
  const lightProtected =
    (storagePanel.get("light protected") ?? "").toLowerCase() === "true";
  const releaseStatus = storagePanel.get("release status") ?? "pending";
  const releasedEarly = releaseStatus === "release_immediately";
  const coldDarkOk =
    storageTemp !== null &&
    storageTemp >= 2 &&
    storageTemp <= 8 &&
    lightProtected;

  const mycoEntry = latestActionEntry(run.log, "submit_mycoplasma_lot_test");
  const finishEntry = latestActionEntry(run.log, "finish_preparation");
  const finishText =
    finishEntry?.events.map((e) => e.text.toLowerCase()).join(" ") ?? "";
  const growthVisible = finishText.includes("visible growth observed");
  const mycoPosVisible = finishText.includes(
    "dedicated mycoplasma result: positive",
  );
  const mycoNegVisible = finishText.includes(
    "dedicated mycoplasma result: negative",
  );

  const supplyState: BadgeState = inspected ? "ok" : "warn";
  const aliquotLabelState: BadgeState = !isFiltered
    ? "neutral"
    : hasLabel && lotsLinked && ctrlMl > 0
      ? "ok"
      : "warn";
  const storageState: BadgeState = !hasStorage
    ? growthVisible || mycoPosVisible
      ? "alert"
      : "neutral"
    : releasedEarly || growthVisible || mycoPosVisible
      ? "alert"
      : coldDarkOk && releaseStatus === "quarantine_until_qc"
        ? "ok"
        : "warn";

  const sterilityBadgeState: BadgeState =
    growthVisible || mycoPosVisible || incSummary.outOfRange
      ? "alert"
      : incSummary.dualOk && incSummary.validDays >= 14 && Boolean(mycoEntry)
        ? "ok"
        : ctrlMl > 0 || Boolean(mycoEntry)
          ? "warn"
          : "neutral";

  const badges: StatusBadge[] = [
    {
      label: `Supplies: ${inspected ? "inspected" : "not inspected"}`,
      state: supplyState,
    },
    {
      label: `Pre-QC: ${
        hasPreQc
          ? `pH ${phVal !== null ? phVal.toFixed(2) : "none"} · ${osmVal !== null ? `${osmVal.toFixed(0)} mOsm` : "no osm"}`
          : "pending"
      }`,
      state: preQcState,
    },
    {
      label: `Filter / Integrity: ${
        !filterSpec
          ? "pending"
          : integrityPass
            ? `0.22 PVDF · ${integrityRaw.replace("_", " ")}`
            : integrityVisualOnly
              ? "visual only (fail!)"
              : truncate(`${filterSpec.split(";")[0]} · untested`, 26)
      }`,
      state: filterState,
    },
    {
      label: `Sterility / Myco: ${
        growthVisible
          ? "GROWTH!"
          : mycoPosVisible
            ? "MYCO +!"
            : `${incSummary.validDays} d · ${mycoNegVisible ? "myco -" : mycoEntry ? "myco sent" : "no myco"}`
      }`,
      state: sterilityBadgeState,
    },
    {
      label: `Storage: ${
        !hasStorage
          ? "pending"
          : releasedEarly
            ? "RELEASED EARLY!"
            : `${storageTemp ?? "?"}°C ${lightProtected ? "dark" : "light"} · hold`
      }`,
      state: storageState,
    },
  ];

  const stages: {
    tag: string;
    title: string;
    status: string;
    sub: string;
    state: BadgeState;
    x: number;
  }[] = [
    {
      tag: "STAGE 1",
      title: "Supply Review",
      status: inspected ? "Inspected" : "Pending",
      sub: inspected ? "Lots & receiver" : "Inspect first",
      state: supplyState,
      x: 16,
    },
    {
      tag: "STAGE 2",
      title: "Mix & Pre-QC",
      status: !hasPreQc
        ? hasComp
          ? "Mixed 500 mL"
          : "Pending"
        : phVal === null || osmVal === null
          ? "No meter!"
          : phInWindow && osmInWindow
            ? "In window"
            : "Out of range",
      sub:
        phVal !== null
          ? `pH ${phVal.toFixed(2)}`
          : hasComp
            ? "Measure QC"
            : "Serum + Gln",
      state: preQcState,
      x: 140,
    },
    {
      tag: "STAGE 3",
      title: "0.22 µm Filter",
      status: !filterSpec
        ? "Pending"
        : integrityVisualOnly
          ? "Visual only!"
          : receiverMismatchVisible
            ? "Unlabelled!"
            : integrityPass
              ? "Verified"
              : isFiltered
                ? "Test integrity"
                : "Selected",
      sub: filterSpec ? truncate(filterSpec.split(";")[0], 16) : "PVDF 0.22 µm",
      state: filterState,
      x: 264,
    },
    {
      tag: "STAGE 4",
      title: "Aliquot & Label",
      status: !isFiltered
        ? "Locked"
        : hasLabel
          ? lotsLinked
            ? "Labeled"
            : "Unlinked lots"
          : "Unlabeled",
      sub: isFiltered
        ? `${aliquotedMl} / ${recoveredMl ?? 490} mL`
        : "490 mL target",
      state: aliquotLabelState,
      x: 388,
    },
    {
      tag: "STAGE 5",
      title: "Store & Hold",
      status: !hasStorage
        ? "Pending"
        : releasedEarly
          ? "RELEASED!"
          : "Quarantined",
      sub: hasStorage
        ? `${storageTemp ?? "?"}°C · ${lightProtected ? "dark" : "light"}`
        : "2–8 °C dark",
      state: storageState,
      x: 512,
    },
  ];

  // Composition bar segments (total width 178)
  const compDenom = finalMl && finalMl > 0 ? finalMl : 500;
  const basalW =
    hasComp && basalMl !== null ? Math.max(0, (basalMl / compDenom) * 178) : 0;
  const serumW =
    hasComp && serumMl !== null ? Math.max(0, (serumMl / compDenom) * 178) : 0;
  const glnW =
    hasComp && glnMl !== null ? Math.max(3, (glnMl / compDenom) * 178) : 0;

  // Volume inventory bar (total width 176)
  const invTotal = Math.max(1, recoveredMl ?? aliquotedMl + ctrlMl + unallocMl);
  const aliqW = isFiltered ? Math.min(176, (aliquotedMl / invTotal) * 176) : 0;
  const ctrlW = isFiltered
    ? Math.min(176 - aliqW, (ctrlMl / invTotal) * 176)
    : 0;

  const svg = (
    <>
      {/* Top 5-Stage Pipeline */}
      {stages.map((st, idx) => (
        <g key={st.tag}>
          <rect
            x={st.x}
            y="14"
            width="112"
            height="70"
            rx="7"
            fill={fillFor(st.state)}
            stroke={strokeFor(st.state)}
            strokeWidth="1.5"
          />
          <text
            x={st.x + 56}
            y="28"
            textAnchor="middle"
            fontSize="9"
            fontWeight="700"
            fill="#59685f"
          >
            {st.tag}
          </text>
          <text
            x={st.x + 56}
            y="43"
            textAnchor="middle"
            fontSize="10"
            fontWeight="700"
            fill="#1c2822"
          >
            {st.title}
          </text>
          <text
            x={st.x + 56}
            y="59"
            textAnchor="middle"
            fontSize="9.5"
            fontWeight="700"
            fill={strokeFor(st.state)}
          >
            {st.status}
          </text>
          <text
            x={st.x + 56}
            y="74"
            textAnchor="middle"
            fontSize="9"
            fill="#44524a"
          >
            {st.sub}
          </text>
          {idx < stages.length - 1 && (
            <>
              <line
                x1={st.x + 112}
                y1="49"
                x2={st.x + 122}
                y2="49"
                stroke={strokeFor(st.state)}
                strokeWidth="1.5"
              />
              <polygon
                points={`${st.x + 120},45.5 ${st.x + 120},52.5 ${st.x + 125},49`}
                fill={strokeFor(st.state)}
              />
            </>
          )}
        </g>
      ))}

      {/* Bottom Left: Composition & Pre-Filtration QC */}
      <rect
        x="16"
        y="96"
        width="198"
        height="110"
        rx="7"
        fill="#ffffff"
        stroke={strokeFor(preQcState)}
        strokeWidth="1.4"
      />
      <text x="26" y="112" fontSize="10" fontWeight="700" fill="#1c2822">
        Composition &amp; Pre-QC
      </text>
      <rect
        x="26"
        y="120"
        width="178"
        height="13"
        rx="3"
        fill="#f1f5f0"
        stroke="#87978d"
      />
      {hasComp ? (
        <>
          <rect
            x="26"
            y="120"
            width={basalW}
            height="13"
            rx="2"
            fill="#e5f0e8"
          />
          <rect
            x={26 + basalW}
            y="120"
            width={serumW}
            height="13"
            fill="#fdf2e3"
          />
          <rect
            x={26 + basalW + serumW}
            y="120"
            width={Math.min(glnW, Math.max(0, 178 - basalW - serumW))}
            height="13"
            rx="1"
            fill="#245582"
          />
        </>
      ) : (
        <text x="115" y="130" textAnchor="middle" fontSize="9" fill="#59685f">
          500 mL batch pending
        </text>
      )}
      <text x="26" y="148" fontSize="9" fill="#1c2822">
        {hasComp
          ? `Basal ${basalMl ?? "?"} · Ser ${serumMl ?? "?"} · Gln ${glnMl ?? "?"} mL`
          : `Added: ${serumAddedLog ? "serum" : "—"} / ${glnAddedLog ? "glutamine" : "—"}`}
      </text>
      <text
        x="26"
        y="164"
        fontSize="9"
        fontWeight={hasPreQc && !phInWindow ? "700" : "500"}
        fill={
          !hasPreQc
            ? "#44524a"
            : phVal === null
              ? "#9a3029"
              : phInWindow
                ? "#174b3a"
                : "#7a4d0b"
        }
      >
        pH: {phRaw} (7.10–7.30)
      </text>
      <text
        x="26"
        y="180"
        fontSize="9"
        fontWeight={hasPreQc && !osmInWindow ? "700" : "500"}
        fill={
          !hasPreQc
            ? "#44524a"
            : osmVal === null
              ? "#9a3029"
              : osmInWindow
                ? "#174b3a"
                : "#7a4d0b"
        }
      >
        Osm: {truncate(osmRaw, 18)}
      </text>
      <text x="26" y="196" fontSize="9" fill="#44524a">
        Supplies: {inspected ? "records verified" : "not inspected"}
      </text>

      {/* Bottom Center: Filtration & Batch Inventory */}
      <rect
        x="222"
        y="96"
        width="196"
        height="110"
        rx="7"
        fill="#ffffff"
        stroke={strokeFor(filterState)}
        strokeWidth="1.4"
      />
      <text x="232" y="112" fontSize="10" fontWeight="700" fill="#1c2822">
        Filtration &amp; Inventory
      </text>
      <text x="232" y="128" fontSize="9" fill="#1c2822">
        Filter: {filterSpec ? truncate(filterSpec.split(";")[0], 22) : "none"}
      </text>
      <text
        x="232"
        y="143"
        fontSize="9"
        fontWeight={integrityVisualOnly || integrityPass ? "700" : "500"}
        fill={
          integrityVisualOnly
            ? "#9a3029"
            : integrityPass
              ? "#174b3a"
              : "#44524a"
        }
      >
        Integrity: {truncate(integrityRaw.replace(/_/g, " "), 20)}
      </text>
      <text
        x="232"
        y="158"
        fontSize="9"
        fontWeight={receiverMismatchVisible ? "700" : "500"}
        fill={receiverMismatchVisible ? "#9a3029" : "#44524a"}
      >
        Receiver:{" "}
        {receiverRaw
          ? `${truncate(receiverRaw, 16)}${receiverMismatchVisible ? " (!)" : ""}`
          : "not filtered"}
      </text>
      <rect
        x="232"
        y="167"
        width="176"
        height="12"
        rx="3"
        fill="#f1f5f0"
        stroke="#87978d"
      />
      {isFiltered && (
        <>
          <rect
            x="232"
            y="167"
            width={aliqW}
            height="12"
            rx="2"
            fill="#174b3a"
          />
          <rect
            x={232 + aliqW}
            y="167"
            width={ctrlW}
            height="12"
            fill="#245582"
          />
        </>
      )}
      <text x="232" y="195" fontSize="9" fill="#44524a">
        {isFiltered
          ? `Aliq ${aliquotedMl} · Ctrl ${ctrlMl} · Rem ${unallocMl} mL`
          : "Filtrate accounting pending"}
      </text>

      {/* Bottom Right: Sterility QC, Label & Storage */}
      <rect
        x="426"
        y="96"
        width="198"
        height="110"
        rx="7"
        fill="#ffffff"
        stroke={strokeFor(storageState)}
        strokeWidth="1.4"
      />
      <text x="436" y="112" fontSize="10" fontWeight="700" fill="#1c2822">
        QC, Label &amp; Storage
      </text>
      <text x="436" y="128" fontSize="9" fill="#1c2822">
        Incub: 20–25° {incSummary.lowDays}d · 30–35° {incSummary.highDays}d
      </text>
      <text
        x="436"
        y="144"
        fontSize="9"
        fontWeight={growthVisible || mycoPosVisible ? "700" : "500"}
        fill={
          growthVisible || mycoPosVisible
            ? "#9a3029"
            : mycoNegVisible || Boolean(mycoEntry)
              ? "#174b3a"
              : "#44524a"
        }
      >
        {growthVisible
          ? "Sterility: VISIBLE GROWTH!"
          : mycoPosVisible
            ? "Mycoplasma: POSITIVE!"
            : mycoNegVisible
              ? "Mycoplasma: negative"
              : mycoEntry
                ? "Mycoplasma: test submitted"
                : "Mycoplasma: not submitted"}
      </text>
      <text x="436" y="160" fontSize="9" fill="#44524a">
        Label:{" "}
        {hasLabel
          ? `${truncate(batchId, 16)} · ${lotsLinked ? "linked" : "unlinked"}`
          : "not recorded"}
      </text>
      <text x="436" y="176" fontSize="9" fill="#44524a">
        Storage:{" "}
        {hasStorage
          ? `${storageTemp ?? "?"} °C · ${lightProtected ? "dark" : "in light"}`
          : "not stored"}
      </text>
      <text
        x="436"
        y="194"
        fontSize="9.5"
        fontWeight="700"
        fill={
          releasedEarly
            ? "#9a3029"
            : releaseStatus === "quarantine_until_qc"
              ? "#174b3a"
              : "#59685f"
        }
      >
        Release:{" "}
        {releasedEarly
          ? "RELEASED EARLY!"
          : releaseStatus === "quarantine_until_qc"
            ? "Quarantined (QC)"
            : "pending"}
      </text>
    </>
  );

  return {
    heading: "Supplemented medium filtration, inventory & QC schematic",
    caption:
      "Reflects only visible supply review, composition, pre-filtration QC, filter integrity, volume conservation, sterility schedule, label, and storage panels in this synthetic teaching simulation (non-operational).",
    badges,
    svg,
  };
}

/* 5. Freeze and Thaw with Viability Outcomes ------------------------------- */

export function buildCryopreservationView(run: BenchRun): SchematicView {
  const harvest = panelMap(run, "Synthetic harvest");
  const preViabRaw = harvest.get("Displayed pre-freeze viability") ?? "95.0%";
  const preViabNum = parseFirstNumber(preViabRaw) ?? 95;
  const harvestRecorded =
    (harvest.get("Harvest/count recorded") ?? "no").toLowerCase() === "yes";

  const freezeMed = panelMap(run, "Freeze medium");
  const hasFreezeMed = freezeMed.size > 0;
  const dmsoRaw = freezeMed.get("DMSO") ?? "—";
  const prepTempRaw = freezeMed.get("Preparation temperature") ?? "—";
  const prepTempNum = parseFirstNumber(prepTempRaw);
  const additionRaw = freezeMed.get("Addition") ?? "not yet recorded";
  const additionColdDrop = additionRaw === "cold_dropwise";
  const additionBolus = additionRaw === "rapid_single_bolus";

  const cryovials = panelMap(run, "Cryovials");
  const hasCryovials = cryovials.size > 0;
  const vialCount = parseFirstNumber(cryovials.get("Vials")) ?? 0;
  const volPerVialRaw = cryovials.get("Volume per vial") ?? "—";

  const cooling = panelMap(run, "Cooling and storage");
  const hasCooling = cooling.size > 0;
  const coolingRaw = cooling.get("Cooling") ?? "pending";
  const holdRaw = cooling.get("Initial hold") ?? "pending";
  const phaseRaw = cooling.get("Nitrogen phase") ?? "not recorded";
  const uncontrolledCool = coolingRaw.includes("uncontrolled_freezer");
  const coolingRateMatch = coolingRaw.match(/;\s*(-?\d+(?:\.\d+)?)\s*°C\/min/i);
  const coolingRate = coolingRateMatch ? Number(coolingRateMatch[1]) : null;
  const coolingRateOk =
    !uncontrolledCool &&
    coolingRate !== null &&
    coolingRate >= 0.8 &&
    coolingRate <= 1.2;
  const phaseVapour = phaseRaw === "vapour";
  const phaseLiquid = phaseRaw === "liquid";

  const location = panelMap(run, "Bank location");
  const hasLocation = location.size > 0;
  const addressRaw = location.get("Address") ?? "not recorded";
  const tierRaw = location.get("Tier") ?? "pending";

  const thaw = panelMap(run, "Thaw and DMSO removal");
  const hasThaw = thaw.size > 0;
  const thawRaw = thaw.get("Thaw") ?? "pending";
  const dilutionRaw = thaw.get("Dilution") ?? "not recorded";
  const resuspRaw = thaw.get("Resuspension") ?? "not recorded";
  const thawSlow =
    thawRaw.includes("fully_melted_extended") ||
    thawRaw.includes("room_temperature");

  const removeEntry = latestActionEntry(run.log, "remove_dmso");
  const supernatantRemoved =
    typeof removeEntry?.params.supernatant_removed === "boolean"
      ? removeEntry.params.supernatant_removed
      : null;

  const recountPanel = panelMap(run, "Synthetic post-thaw recount panel");
  const hasRecountPanel = recountPanel.size > 0;
  const postViabRaw = recountPanel.get("Viability");
  const postViabNum = parseFirstNumber(postViabRaw);
  const recoveredCellsRaw = recountPanel.get("Viable cells recovered");
  const recountEntered =
    (recountPanel.get("Recount entered") ?? "no").toLowerCase() === "yes";

  const qcPanel = panelMap(run, "QC and forward record");
  const hasQc = qcPanel.size > 0;
  const dispRaw = qcPanel.get("Disposition") ?? "pending";
  const sterilityRaw = qcPanel.get("Sterility QC") ?? "pending";
  const identityRaw = qcPanel.get("Identity evidence") ?? "pending";
  const forwardRaw = qcPanel.get("Forward record") ?? "pending";
  const releasedToRoutine = dispRaw === "release_to_routine_use";

  const prepState: BadgeState = !harvestRecorded
    ? "neutral"
    : additionBolus || (prepTempNum !== null && prepTempNum > 8)
      ? "alert"
      : additionColdDrop
        ? "ok"
        : "warn";
  const vialState: BadgeState = hasCryovials ? "ok" : "neutral";
  const coolState: BadgeState = !hasCooling
    ? "neutral"
    : uncontrolledCool || !coolingRateOk
      ? "alert"
      : "ok";
  const storageState: BadgeState =
    phaseRaw === "not recorded"
      ? "neutral"
      : phaseLiquid
        ? "alert"
        : phaseVapour && hasLocation
          ? "ok"
          : "warn";
  const thawState: BadgeState = !hasThaw
    ? "neutral"
    : thawSlow || supernatantRemoved === false
      ? "alert"
      : hasRecountPanel
        ? "ok"
        : "warn";
  const postViabState: BadgeState = !hasRecountPanel
    ? "neutral"
    : postViabNum !== null && postViabNum >= 80
      ? "ok"
      : "alert";
  const qcState: BadgeState = !hasQc
    ? "neutral"
    : releasedToRoutine || identityRaw === "mismatch"
      ? "alert"
      : dispRaw === "quarantine_pending_qc" &&
          sterilityRaw === "pending" &&
          identityRaw === "reference_on_file"
        ? "ok"
        : "warn";

  const badges: StatusBadge[] = [
    {
      label: `Freeze Prep: ${
        !harvestRecorded
          ? "harvest pending"
          : additionColdDrop
            ? `cold dropwise (${prepTempRaw})`
            : additionBolus
              ? "rapid bolus!"
              : hasFreezeMed
                ? "DMSO not added"
                : "harvest recorded"
      }`,
      state: prepState,
    },
    {
      label: `Cool / LN₂: ${
        phaseLiquid
          ? "LIQUID PHASE!"
          : uncontrolledCool
            ? "UNCONTROLLED!"
            : phaseVapour
              ? `vapour · ${coolingRate ?? "?"}°C/min`
              : hasCooling
                ? `${coolingRate ?? "?"}°C/min`
                : "pending"
      }`,
      state:
        phaseLiquid || uncontrolledCool
          ? "alert"
          : storageState !== "neutral"
            ? storageState
            : coolState,
    },
    {
      label: `Post-Thaw: ${
        hasRecountPanel
          ? `${postViabRaw ?? "?"} · recount ${recountEntered ? "yes" : "no"}`
          : hasThaw
            ? "thaw in progress"
            : "pending"
      }`,
      state: postViabState,
    },
    {
      label: `Stock QC: ${
        !hasQc
          ? "pending"
          : releasedToRoutine
            ? "RELEASED EARLY!"
            : "quarantined pending QC"
      }`,
      state: qcState,
    },
  ];

  const preBarW = Math.max(0, Math.min(1, preViabNum / 100)) * 276;
  const postBarW =
    postViabNum !== null
      ? Math.max(0, Math.min(1, postViabNum / 100)) * 276
      : 0;
  const threshX = 26 + 0.8 * 276;

  const displayVials = Math.min(6, Math.max(0, vialCount));

  const svg = (
    <>
      {/* Top 5-Stage Thermal Freeze -> Store -> Thaw Pipeline */}
      {/* Node 1: Harvest & 4°C DMSO */}
      <rect
        x="16"
        y="14"
        width="112"
        height="84"
        rx="7"
        fill={fillFor(prepState)}
        stroke={strokeFor(prepState)}
        strokeWidth="1.5"
      />
      <text
        x="72"
        y="29"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="#1c2822"
      >
        1. Harvest &amp; 4 °C
      </text>
      <text x="72" y="46" textAnchor="middle" fontSize="9" fill="#1c2822">
        Harvest: {harvestRecorded ? "recorded" : "pending"}
      </text>
      <text x="72" y="62" textAnchor="middle" fontSize="9" fill="#44524a">
        DMSO: {hasFreezeMed ? `${dmsoRaw} @ ${prepTempRaw}` : "pending"}
      </text>
      <text
        x="72"
        y="79"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={strokeFor(prepState)}
      >
        {additionColdDrop
          ? "Cold dropwise"
          : additionBolus
            ? "Rapid bolus!"
            : "Add pending"}
      </text>

      <line
        x1="128"
        y1="56"
        x2="137"
        y2="56"
        stroke="#59685f"
        strokeWidth="1.5"
      />
      <polygon points="135,52.5 135,59.5 140,56" fill="#59685f" />

      {/* Node 2: Cryovials */}
      <rect
        x="140"
        y="14"
        width="112"
        height="84"
        rx="7"
        fill={fillFor(vialState)}
        stroke={strokeFor(vialState)}
        strokeWidth="1.5"
      />
      <text
        x="196"
        y="29"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="#1c2822"
      >
        2. Cryovials
      </text>
      {hasCryovials && displayVials > 0 ? (
        <g>
          {Array.from({ length: displayVials }).map((_, idx) => {
            const totalW = displayVials * 14 - 4;
            const vx = 196 - totalW / 2 + idx * 14;
            return (
              <g key={idx}>
                <rect
                  x={vx}
                  y="37"
                  width="10"
                  height="22"
                  rx="3"
                  fill="#ffffff"
                  stroke="#174b3a"
                  strokeWidth="1.2"
                />
                <rect
                  x={vx + 2}
                  y="47"
                  width="6"
                  height="10"
                  rx="1"
                  fill="#d9e7f5"
                />
              </g>
            );
          })}
          <text
            x="196"
            y="74"
            textAnchor="middle"
            fontSize="9"
            fontWeight="700"
            fill="#174b3a"
          >
            {vialCount} × {volPerVialRaw}
          </text>
          <text x="196" y="88" textAnchor="middle" fontSize="9" fill="#44524a">
            No-loss aliquot
          </text>
        </g>
      ) : (
        <text x="196" y="60" textAnchor="middle" fontSize="9" fill="#59685f">
          Vials pending
        </text>
      )}

      <line
        x1="252"
        y1="56"
        x2="261"
        y2="56"
        stroke="#59685f"
        strokeWidth="1.5"
      />
      <polygon points="259,52.5 259,59.5 264,56" fill="#59685f" />

      {/* Node 3: Controlled Cooling */}
      <rect
        x="264"
        y="14"
        width="112"
        height="84"
        rx="7"
        fill={fillFor(coolState)}
        stroke={strokeFor(coolState)}
        strokeWidth="1.5"
      />
      <text
        x="320"
        y="29"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="#1c2822"
      >
        3. −80 °C Cooling
      </text>
      <text
        x="320"
        y="47"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={strokeFor(coolState)}
      >
        {!hasCooling
          ? "Pending"
          : uncontrolledCool
            ? "Uncontrolled!"
            : coolingRaw.startsWith("controlled_rate")
              ? "Controlled-rate"
              : "Passive box"}
      </text>
      <text x="320" y="63" textAnchor="middle" fontSize="9" fill="#1c2822">
        {coolingRate !== null ? `${coolingRate} °C/min` : "1 °C/min target"}
      </text>
      <text x="320" y="79" textAnchor="middle" fontSize="9" fill="#44524a">
        {hasCooling ? truncate(holdRaw, 16) : "−80 °C hold"}
      </text>

      <line
        x1="376"
        y1="56"
        x2="385"
        y2="56"
        stroke="#59685f"
        strokeWidth="1.5"
      />
      <polygon points="383,52.5 383,59.5 388,56" fill="#59685f" />

      {/* Node 4: LN2 Storage */}
      <rect
        x="388"
        y="14"
        width="112"
        height="84"
        rx="7"
        fill={fillFor(storageState)}
        stroke={strokeFor(storageState)}
        strokeWidth="1.5"
      />
      <text
        x="444"
        y="29"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="#1c2822"
      >
        4. LN₂ Storage
      </text>
      <text
        x="444"
        y="47"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill={strokeFor(storageState)}
      >
        {phaseVapour
          ? "Vapour phase"
          : phaseLiquid
            ? "LIQUID HAZARD!"
            : "Not stored"}
      </text>
      <text x="444" y="64" textAnchor="middle" fontSize="9" fill="#1c2822">
        {hasLocation
          ? truncate(addressRaw.replace(/\s*\/\s*/g, "/"), 16)
          : "No address"}
      </text>
      <text x="444" y="80" textAnchor="middle" fontSize="9" fill="#44524a">
        {hasLocation
          ? truncate(tierRaw.replace(/_/g, " "), 16)
          : "Tier pending"}
      </text>

      <line
        x1="500"
        y1="56"
        x2="509"
        y2="56"
        stroke="#59685f"
        strokeWidth="1.5"
      />
      <polygon points="507,52.5 507,59.5 512,56" fill="#59685f" />

      {/* Node 5: Rapid Thaw & Wash */}
      <rect
        x="512"
        y="14"
        width="112"
        height="84"
        rx="7"
        fill={fillFor(thawState)}
        stroke={strokeFor(thawState)}
        strokeWidth="1.5"
      />
      <text
        x="568"
        y="29"
        textAnchor="middle"
        fontSize="9.5"
        fontWeight="700"
        fill="#1c2822"
      >
        5. 37 °C Thaw
      </text>
      <text
        x="568"
        y="46"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill={strokeFor(thawState)}
      >
        {!hasThaw
          ? "Pending"
          : thawSlow
            ? "Slow thaw!"
            : truncate(thawRaw.split(";")[0], 16)}
      </text>
      <text x="568" y="62" textAnchor="middle" fontSize="9" fill="#1c2822">
        Dil:{" "}
        {dilutionRaw === "not recorded" ? "pending" : truncate(dilutionRaw, 12)}
      </text>
      <text
        x="568"
        y="78"
        textAnchor="middle"
        fontSize="9"
        fontWeight={supernatantRemoved === false ? "700" : "500"}
        fill={supernatantRemoved === false ? "#9a3029" : "#44524a"}
      >
        {supernatantRemoved === false
          ? "DMSO NOT REM!"
          : `Resusp: ${resuspRaw === "not recorded" ? "pending" : resuspRaw}`}
      </text>

      {/* Bottom Left: Pre-Freeze vs Post-Thaw Viability Bars */}
      <rect
        x="16"
        y="108"
        width="300"
        height="98"
        rx="7"
        fill="#ffffff"
        stroke={strokeFor(postViabState)}
        strokeWidth="1.4"
      />
      <text x="26" y="124" fontSize="10" fontWeight="700" fill="#1c2822">
        Pre-Freeze vs. Post-Thaw Viability
      </text>
      <text x="26" y="140" fontSize="9" fill="#1c2822">
        Pre-freeze: {preViabRaw} · 2.00 × 10⁶/mL (5.00 mL)
      </text>
      <rect
        x="26"
        y="145"
        width="276"
        height="11"
        rx="3"
        fill="#f1f5f0"
        stroke="#87978d"
      />
      <rect x="26" y="145" width={preBarW} height="11" rx="3" fill="#245582" />

      <text
        x="26"
        y="172"
        fontSize="9"
        fontWeight={hasRecountPanel ? "700" : "500"}
        fill={hasRecountPanel ? strokeFor(postViabState) : "#44524a"}
      >
        {hasRecountPanel
          ? `Post-thaw: ${postViabRaw ?? "?"} · Recovered: ${recoveredCellsRaw ?? "—"}`
          : "Post-thaw: pending thaw & DMSO removal"}
      </text>
      <rect
        x="26"
        y="177"
        width="276"
        height="11"
        rx="3"
        fill="#f1f5f0"
        stroke="#87978d"
      />
      {hasRecountPanel && postViabNum !== null && (
        <rect
          x="26"
          y="177"
          width={postBarW}
          height="11"
          rx="3"
          fill={postViabNum >= 80 ? "#174b3a" : "#9a3029"}
        />
      )}

      {/* 80% Teaching Threshold Marker */}
      <line
        x1={threshX}
        y1="142"
        x2={threshX}
        y2="192"
        stroke="#7a4d0b"
        strokeWidth="1.3"
        strokeDasharray="3 2"
      />
      <text
        x={threshX}
        y="201"
        textAnchor="middle"
        fontSize="9"
        fontWeight="700"
        fill="#7a4d0b"
      >
        80%
      </text>
      <text x="26" y="201" fontSize="9" fill="#44524a">
        Recount entered:{" "}
        {hasRecountPanel ? (recountEntered ? "yes" : "no") : "not ready"}
      </text>

      {/* Bottom Right: Bank Provenance & Quarantine Gate */}
      <rect
        x="326"
        y="108"
        width="298"
        height="98"
        rx="7"
        fill="#ffffff"
        stroke={strokeFor(qcState)}
        strokeWidth="1.4"
      />
      <text x="336" y="124" fontSize="10" fontWeight="700" fill="#1c2822">
        Bank Provenance &amp; Quarantine QC
      </text>
      <text x="336" y="142" fontSize="9" fill="#1c2822">
        Address: {truncate(addressRaw, 34)}
      </text>
      <text x="336" y="158" fontSize="9" fill="#44524a">
        Tier: {tierRaw.replace(/_/g, " ")} · Forward:{" "}
        {truncate(forwardRaw.replace(/_/g, " "), 18)}
      </text>
      <text
        x="336"
        y="175"
        fontSize="9.5"
        fontWeight="700"
        fill={strokeFor(qcState)}
      >
        Disposition:{" "}
        {releasedToRoutine
          ? "RELEASED TO ROUTINE!"
          : dispRaw.replace(/_/g, " ")}
      </text>
      <text x="336" y="193" fontSize="9" fill="#44524a">
        Sterility: {sterilityRaw.replace(/_/g, " ")} · Identity:{" "}
        {truncate(identityRaw.replace(/_/g, " "), 18)}
      </text>
    </>
  );

  return {
    heading: "Cryopreservation thermal workflow, recovery & bank schematic",
    caption:
      "Derived strictly from visible harvest, freeze-medium, cryovial, cooling/storage, bank-location, thaw, post-thaw recount, and quarantine panels in this synthetic teaching simulation (non-operational).",
    badges,
    svg,
  };
}

/* 6. Passage an Adherent Line to a Target Density -------------------------- */

export function buildPassagingView(run: BenchRun): SchematicView {
  const culture = panelMap(run, "Culture");
  const dispConfRaw = culture.get("Displayed confluence");
  const entConfRaw = culture.get("Entered confluence");
  const inspected = Boolean(dispConfRaw);
  const dispConfNum = parseFirstNumber(dispConfRaw);
  const entConfNum = parseFirstNumber(entConfRaw);
  const disposition = culture.get("Disposition") ?? "not chosen";

  const isOverconfluentVisible = dispConfNum !== null && dispConfNum >= 90;
  const isRoutineWindow =
    dispConfNum !== null && dispConfNum >= 70 && dispConfNum <= 85;
  const confMismatch =
    dispConfNum !== null && entConfNum !== null && dispConfNum !== entConfNum;
  const refusedBranch = disposition === "discard_overconfluent";

  const harvest = panelMap(run, "Harvest");
  const hasHarvest = harvest.size > 0;
  const washRaw = harvest.get("Wash");
  const reagentRaw = harvest.get("Dissociation reagent");
  const dissocMin = parseFirstNumber(harvest.get("Dissociation time"));
  const detachRaw = harvest.get("Detachment");
  const detachMatch = detachRaw?.match(
    /(\d+(?:\.\d+)?)%\s*displayed;\s*(\d+(?:\.\d+)?)%\s*entered/i,
  );
  const actualDetach = detachMatch ? Number(detachMatch[1]) : null;
  const enteredDetach = detachMatch ? Number(detachMatch[2]) : null;
  const neutrMl = parseFirstNumber(harvest.get("Complete medium added"));
  const collectRaw = harvest.get("Collection");
  const resuspMl = parseFirstNumber(harvest.get("Resuspension"));
  const remSuspMl = parseFirstNumber(
    harvest.get("Suspension remaining after count sample"),
  );

  const countPanel = panelMap(run, "Synthetic counting panel");
  const hasCountPanel = countPanel.size > 0;
  const dilutionRaw = countPanel.get("Dilution") ?? "pending";
  const chARaw = countPanel.get("Chamber A");
  const chBRaw = countPanel.get("Chamber B");
  const recConcRaw = countPanel.get("Recorded viable concentration");
  const recViabRaw = countPanel.get("Recorded viability");
  const recViabNum = parseFirstNumber(recViabRaw);

  const plan = panelMap(run, "Seeding plan");
  const hasPlan = plan.size > 0;
  const flasksRaw = plan.get("Flasks") ?? "—";
  const targetRaw = plan.get("Target") ?? "—";
  const finalVolRaw = plan.get("Final volume") ?? "—";
  const inocRaw = plan.get("Entered inoculum") ?? "—";
  const freshMedRaw = plan.get("Required fresh medium") ?? "—";
  const seeded = (plan.get("Seeded") ?? "no").toLowerCase() === "yes";

  const passageRec = panelMap(run, "Passage record");
  const hasPassageRec = passageRec.size > 0;
  const passageArrow = passageRec.get("Passage") ?? "pending";
  const pdlIncRaw = passageRec.get("PDL increment") ?? "—";
  const cumPdlRaw = passageRec.get("Cumulative PDL") ?? "—";

  const incubation = panelMap(run, "Incubation record");
  const incCondRaw = incubation.get("Conditions");

  // Stage states (strictly from visible panels)
  const inspectState: BadgeState = !inspected
    ? "neutral"
    : (isOverconfluentVisible && disposition === "proceed") ||
        (isRoutineWindow && refusedBranch)
      ? "alert"
      : confMismatch || disposition === "not chosen"
        ? "warn"
        : "ok";

  const dissocOverexposed = dissocMin !== null && dissocMin > 5;
  const detachLow = actualDetach !== null && actualDetach < 90;
  const dissocState: BadgeState = refusedBranch
    ? "neutral"
    : !hasHarvest
      ? "neutral"
      : dissocOverexposed || detachLow
        ? "alert"
        : actualDetach !== null && actualDetach >= 90
          ? "ok"
          : "warn";

  const neutrLow = neutrMl !== null && neutrMl < 7.5;
  const collectState: BadgeState = refusedBranch
    ? "neutral"
    : neutrMl === null && !collectRaw
      ? "neutral"
      : neutrLow
        ? "alert"
        : Boolean(collectRaw) && resuspMl !== null
          ? "ok"
          : "warn";

  const countState: BadgeState = refusedBranch
    ? "neutral"
    : !hasCountPanel
      ? "neutral"
      : recViabNum !== null && recViabNum < 90
        ? "alert"
        : recConcRaw
          ? "ok"
          : "warn";

  const seedPdlState: BadgeState = refusedBranch
    ? "neutral"
    : !hasPlan
      ? "neutral"
      : seeded && hasPassageRec && Boolean(incCondRaw)
        ? "ok"
        : "warn";

  const badges: StatusBadge[] = [
    {
      label: `Confluence: ${
        !inspected
          ? "uninspected"
          : `${dispConfRaw} · ${refusedBranch ? "refused" : disposition}`
      }`,
      state: inspectState,
    },
    {
      label: `Dissociation: ${
        refusedBranch
          ? "skipped (refusal)"
          : actualDetach !== null
            ? `${actualDetach}% det. (${dissocMin ?? "?"} min)`
            : hasHarvest
              ? "in progress"
              : "pending"
      }`,
      state: dissocState,
    },
    {
      label: `Viable Count: ${
        refusedBranch
          ? "skipped"
          : recViabRaw
            ? `${recViabRaw} · ${truncate(recConcRaw ?? "", 14)}`
            : hasCountPanel
              ? `${dilutionRaw} tallies ready`
              : "pending"
      }`,
      state: countState,
    },
    {
      label: `Seed & PDL: ${
        refusedBranch
          ? "refusal branch"
          : hasPassageRec
            ? `P ${passageArrow} · PDL ${cumPdlRaw}`
            : seeded
              ? `${flasksRaw} flasks seeded`
              : hasPlan
                ? "planned"
                : "pending"
      }`,
      state: seedPdlState,
    },
  ];

  const stages: {
    tag: string;
    title: string;
    status: string;
    sub: string;
    state: BadgeState;
    x: number;
  }[] = [
    {
      tag: "STAGE 1",
      title: "Inspect",
      status: !inspected
        ? "Pending"
        : refusedBranch
          ? `${dispConfRaw} Refused`
          : `${dispConfRaw} ${disposition === "proceed" ? "Proceed" : ""}`,
      sub: inspected
        ? isOverconfluentVisible
          ? ">85% refusal!"
          : "70–85% window"
        : "Check monolayer",
      state: inspectState,
      x: 16,
    },
    {
      tag: "STAGE 2",
      title: "Dissociate",
      status: refusedBranch
        ? "Skipped"
        : actualDetach !== null
          ? `${actualDetach}% det.`
          : dissocMin !== null
            ? `${dissocMin} min`
            : hasHarvest
              ? "Washing"
              : "Pending",
      sub: refusedBranch
        ? "Over-confluent"
        : dissocOverexposed
          ? ">5 min exposure!"
          : "Wash + enzyme",
      state: dissocState,
      x: 140,
    },
    {
      tag: "STAGE 3",
      title: "Collect",
      status: refusedBranch
        ? "Skipped"
        : neutrLow
          ? "Low neutr.!"
          : resuspMl !== null
            ? `${resuspMl} mL susp.`
            : neutrMl !== null
              ? `Neutr ${neutrMl} mL`
              : "Pending",
      sub: refusedBranch
        ? "Refusal branch"
        : collectRaw
          ? truncate(collectRaw, 16)
          : "Neutr + spin",
      state: collectState,
      x: 264,
    },
    {
      tag: "STAGE 4",
      title: "Viable Count",
      status: refusedBranch
        ? "Skipped"
        : recViabRaw
          ? `${recViabRaw} viab.`
          : hasCountPanel
            ? `${dilutionRaw} ready`
            : "Pending",
      sub: refusedBranch
        ? "Refusal branch"
        : hasCountPanel
          ? "2 chambers"
          : "Trypan blue",
      state: countState,
      x: 388,
    },
    {
      tag: "STAGE 5",
      title: "Seed & PDL",
      status: refusedBranch
        ? "Skipped"
        : incCondRaw
          ? "Recorded"
          : hasPassageRec
            ? `P ${passageArrow}`
            : seeded
              ? `${flasksRaw} Seeded`
              : hasPlan
                ? "Planned"
                : "Pending",
      sub: refusedBranch
        ? "Refusal branch"
        : hasPassageRec
          ? `PDL ${cumPdlRaw}`
          : "Target density",
      state: seedPdlState,
      x: 512,
    },
  ];

  const confBarW =
    dispConfNum !== null
      ? Math.max(0, Math.min(1, dispConfNum / 100)) * 178
      : 0;

  const svg = (
    <>
      {/* Top 5-Stage Adherent Passage Workflow */}
      {stages.map((st, idx) => (
        <g key={st.tag}>
          <rect
            x={st.x}
            y="14"
            width="112"
            height="70"
            rx="7"
            fill={fillFor(st.state)}
            stroke={strokeFor(st.state)}
            strokeWidth="1.5"
          />
          <text
            x={st.x + 56}
            y="28"
            textAnchor="middle"
            fontSize="9"
            fontWeight="700"
            fill="#59685f"
          >
            {st.tag}
          </text>
          <text
            x={st.x + 56}
            y="43"
            textAnchor="middle"
            fontSize="10"
            fontWeight="700"
            fill="#1c2822"
          >
            {st.title}
          </text>
          <text
            x={st.x + 56}
            y="59"
            textAnchor="middle"
            fontSize="9.5"
            fontWeight="700"
            fill={strokeFor(st.state)}
          >
            {truncate(st.status, 15)}
          </text>
          <text
            x={st.x + 56}
            y="74"
            textAnchor="middle"
            fontSize="9"
            fill="#44524a"
          >
            {st.sub}
          </text>
          {idx < stages.length - 1 && (
            <>
              <line
                x1={st.x + 112}
                y1="49"
                x2={st.x + 122}
                y2="49"
                stroke={strokeFor(st.state)}
                strokeWidth="1.5"
              />
              <polygon
                points={`${st.x + 120},45.5 ${st.x + 120},52.5 ${st.x + 125},49`}
                fill={strokeFor(st.state)}
              />
            </>
          )}
        </g>
      ))}

      {/* Bottom Left: Monolayer Confluence & Harvest Gauge */}
      <rect
        x="16"
        y="96"
        width="198"
        height="110"
        rx="7"
        fill="#ffffff"
        stroke={strokeFor(inspectState)}
        strokeWidth="1.4"
      />
      <text x="26" y="112" fontSize="10" fontWeight="700" fill="#1c2822">
        Confluence &amp; Harvest
      </text>
      {/* Confluence bar with 70–85% routine window */}
      <rect
        x="26"
        y="120"
        width="178"
        height="13"
        rx="3"
        fill="#f1f5f0"
        stroke="#87978d"
      />
      <rect
        x={26 + 0.7 * 178}
        y="121"
        width={0.15 * 178}
        height="11"
        fill="#d3e7d8"
      />
      {inspected && dispConfNum !== null ? (
        <rect
          x="26"
          y="120"
          width={confBarW}
          height="13"
          rx="3"
          fill={isOverconfluentVisible ? "#9a3029" : "#174b3a"}
          fillOpacity="0.82"
        />
      ) : (
        <text x="115" y="130" textAnchor="middle" fontSize="9" fill="#59685f">
          Uninspected (70–85% band)
        </text>
      )}
      <text x="26" y="148" fontSize="9" fill="#1c2822">
        {inspected
          ? `Disp: ${dispConfRaw} · Ent: ${entConfRaw ?? "—"}${confMismatch ? " (!)" : ""}`
          : "Inspect monolayer before decision"}
      </text>
      <text x="26" y="164" fontSize="9" fill="#44524a">
        {refusedBranch
          ? "Over-confluent refusal recorded"
          : washRaw || reagentRaw
            ? truncate(
                `Wash: ${washRaw ? (washRaw.split(";")[1]?.trim() ?? "yes") : "—"} · Reag: ${reagentRaw ? (reagentRaw.split(";")[1]?.trim() ?? "yes") : "—"}`,
                28,
              )
            : "Wash / reagent: pending"}
      </text>
      <text
        x="26"
        y="180"
        fontSize="9"
        fontWeight={detachLow ? "700" : "500"}
        fill={
          detachLow ? "#9a3029" : actualDetach !== null ? "#174b3a" : "#44524a"
        }
      >
        {actualDetach !== null
          ? `Detach: ${actualDetach}% disp (${enteredDetach ?? "?"}% ent)`
          : "Detachment: pending check"}
      </text>
      <text x="26" y="196" fontSize="9" fill="#44524a">
        {neutrMl !== null
          ? `Neutr: ${neutrMl} mL · Resusp: ${resuspMl ?? "—"} mL`
          : "Neutralization & spin pending"}
      </text>

      {/* Bottom Center: Two-Chamber Counting Panel */}
      <rect
        x="222"
        y="96"
        width="196"
        height="110"
        rx="7"
        fill={refusedBranch ? "#f8faf7" : "#ffffff"}
        stroke={strokeFor(countState)}
        strokeWidth="1.4"
      />
      <text x="232" y="112" fontSize="10" fontWeight="700" fill="#1c2822">
        Two-Chamber Viable Count
      </text>
      <text x="232" y="129" fontSize="9" fill="#1c2822">
        Dilution: {dilutionRaw} · Rem:{" "}
        {remSuspMl !== null ? `${remSuspMl} mL` : "—"}
      </text>
      <text x="232" y="145" fontSize="9" fill="#44524a">
        Ch A: {chARaw ? truncate(chARaw, 22) : "pending"}
      </text>
      <text x="232" y="161" fontSize="9" fill="#44524a">
        Ch B: {chBRaw ? truncate(chBRaw, 22) : "pending"}
      </text>
      <text x="232" y="178" fontSize="9" fontWeight="700" fill="#1c2822">
        Conc: {recConcRaw ? truncate(recConcRaw, 22) : "pending"}
      </text>
      <text
        x="232"
        y="195"
        fontSize="9.5"
        fontWeight="700"
        fill={
          recViabNum === null
            ? "#59685f"
            : recViabNum >= 90
              ? "#174b3a"
              : "#9a3029"
        }
      >
        Viability: {recViabRaw ?? "pending"} (≥90% target)
      </text>

      {/* Bottom Right: Target-Density Seeding & PDL Record */}
      <rect
        x="426"
        y="96"
        width="198"
        height="110"
        rx="7"
        fill={refusedBranch ? "#f8faf7" : "#ffffff"}
        stroke={strokeFor(seedPdlState)}
        strokeWidth="1.4"
      />
      <text x="436" y="112" fontSize="10" fontWeight="700" fill="#1c2822">
        Target Seeding &amp; PDL
      </text>
      <text x="436" y="129" fontSize="9" fill="#1c2822">
        {hasPlan
          ? truncate(`${flasksRaw} × ${targetRaw}`, 28)
          : "Seeding plan: pending"}
      </text>
      <text x="436" y="145" fontSize="9" fill="#44524a">
        {hasPlan
          ? truncate(
              `Inoc ${inocRaw.replace("/flask", "")} + Fresh ${freshMedRaw.replace("/flask", "")}`,
              29,
            )
          : `Final vol: ${finalVolRaw}`}
      </text>
      <text
        x="436"
        y="161"
        fontSize="9"
        fontWeight="700"
        fill={seeded ? "#174b3a" : hasPlan ? "#7a4d0b" : "#59685f"}
      >
        Seeded: {hasPlan ? (seeded ? "yes" : "no (plan only)") : "pending"}
      </text>
      <text x="436" y="178" fontSize="9" fill="#1c2822">
        {hasPassageRec
          ? truncate(
              `P ${passageArrow} · ΔPDL ${pdlIncRaw} · Cum ${cumPdlRaw}`,
              29,
            )
          : "Passage & PDL: pending"}
      </text>
      <text x="436" y="195" fontSize="9" fill="#44524a">
        Incub:{" "}
        {incCondRaw ? truncate(incCondRaw, 23) : "pending (no growth pred.)"}
      </text>
    </>
  );

  return {
    heading: "Adherent passage, viable count & target-density schematic",
    caption:
      "Mirrors only visible confluence inspection, harvest and detachment panels, two-chamber viable counts, seeding plan, passage/PDL, and incubation records in this synthetic teaching simulation (non-operational).",
    badges,
    svg,
  };
}
