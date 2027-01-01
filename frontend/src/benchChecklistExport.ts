import { downloadTextFile } from "./downloadFile";
import type { BenchActionSpec, BenchParam, BenchProtocol } from "./types";

const CHECKLIST_SCOPE_NOTE =
  "Built from the public protocol metadata only. Hidden checkpoints, guided steps and graded consequences are withheld by the server and are not included in this checklist.";

function oneLine(raw: string): string {
  return raw.replace(/[\r\n\t]+/g, " ").trim();
}

function escapeInline(raw: string): string {
  return oneLine(raw).replace(/([\\`*_[\]<>|])/g, "\\$1");
}

function codeSpan(raw: string): string {
  return `\`${oneLine(raw).replace(/`/g, "'")}\``;
}

function sanitizeFilenameBase(raw: string, fallback: string): string {
  return (
    raw.replace(/[^a-zA-Z0-9._-]+/g, "-").replace(/^[.-]+|[.-]+$/g, "") ||
    fallback
  );
}

function describeParam(param: BenchParam): string {
  const parts: string[] = [escapeInline(param.label)];
  if (param.type === "number" || param.type === "integer") {
    const range: string[] = [];
    if (typeof param.min === "number") range.push(`min ${param.min}`);
    if (typeof param.max === "number") range.push(`max ${param.max}`);
    parts.push(
      `(${param.type}${range.length > 0 ? `, ${range.join(", ")}` : ""})`,
    );
    if (param.unit) parts.push(escapeInline(param.unit));
  } else if (param.type === "boolean") {
    parts.push("(yes / no)");
  } else if (param.type === "choice") {
    const options = (param.options ?? []).map((option) =>
      escapeInline(option.label || option.value),
    );
    parts.push(
      options.length > 0 ? `(one of: ${options.join(", ")})` : "(choice)",
    );
  } else {
    parts.push("(short identifier)");
  }
  return `${codeSpan(param.name)} ${parts.join(" ")}`;
}

function describeActionChecklistItem(action: BenchActionSpec): string {
  const label = escapeInline(action.label);
  if (action.params.length === 0) return label;
  const paramLabels = action.params
    .map((param) => escapeInline(param.label))
    .join(", ");
  return `${label} — confirm ${paramLabels}`;
}

export function buildBenchChecklistMarkdown(protocol: BenchProtocol): string {
  const lines: string[] = [
    `# ${escapeInline(protocol.title)} — Pre-Run Checklist`,
    "",
    `- **Protocol ID:** ${codeSpan(protocol.id)}`,
    `- **Protocol version:** ${escapeInline(protocol.version)}`,
    `- **Layer:** ${protocol.layer}`,
    "",
    `> **Scope note:** ${CHECKLIST_SCOPE_NOTE}`,
    "",
    "## Summary",
    "",
    oneLine(protocol.summary),
    "",
    "## Scenario",
    "",
    protocol.scenario.trim(),
    "",
    "## Actions and parameters",
    "",
  ];

  if (protocol.actions.length === 0) {
    lines.push("- _No public actions are listed for this protocol._", "");
  }
  for (const action of protocol.actions) {
    lines.push(
      `### ${escapeInline(action.label)} (${codeSpan(action.name)})`,
      "",
    );
    if (action.params.length === 0) {
      lines.push("- _No parameters._", "");
      continue;
    }
    for (const param of action.params) {
      lines.push(`- ${describeParam(param)}`);
    }
    lines.push("");
  }

  lines.push("## Pre-run checklist", "");
  lines.push(
    "- [ ] Read the scenario, the summary and the limits of this simulation.",
    `- [ ] Confirm bench area, PPE and waste path match protocol layer ${protocol.layer}.`,
  );
  for (const action of protocol.actions) {
    lines.push(`- [ ] ${describeActionChecklistItem(action)}`);
  }
  lines.push(
    "- [ ] Note the replay seed and mode used so this run can be reproduced.",
    "- [ ] Plan how observations and deviations will be recorded in the run log.",
    "",
    "## Limits of this simulation",
    "",
  );
  if (protocol.limitations.length === 0) {
    lines.push("- _No limitations are listed for this protocol._", "");
  } else {
    for (const limitation of protocol.limitations) {
      lines.push(`- ${oneLine(limitation)}`);
    }
    lines.push("");
  }

  lines.push("## Sources", "");
  if (protocol.sources.length === 0) {
    lines.push("- _No sources are listed for this protocol._", "");
  } else {
    for (const source of protocol.sources) {
      lines.push(`- ${codeSpan(source.source_id)} — ${oneLine(source.use)}`);
    }
    lines.push("");
  }

  return `${lines.join("\n").trimEnd()}\n`;
}

export function downloadBenchChecklistMarkdown(
  protocol: Pick<BenchProtocol, "id">,
  markdown: string,
): boolean {
  const safeId = sanitizeFilenameBase(protocol.id, "bench-protocol");
  return downloadTextFile(
    `${safeId}-checklist.md`,
    markdown,
    "text/markdown;charset=utf-8",
    "Bench checklist Markdown download failed:",
  );
}
