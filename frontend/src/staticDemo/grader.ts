/**
 * Deterministic client-side formative practice grader for static GitHub Pages demo mode.
 * Supports all 8 authored question types without a backend server.
 */

import {
  countLexicalSignificantFigures,
  normalizeNumericInput,
} from "../questionValidation";
import type { Attempt, Feedback } from "../types";
import { parseUnit, unitsCompatible } from "./units";

export interface StaticGradingKey {
  id: string;
  type:
    | "single_choice"
    | "multiple_select"
    | "numeric"
    | "symbolic"
    | "structured"
    | "data_interpretation"
    | "graph"
    | "file_upload";
  points: number;
  objective_ids: string[];
  options?: string[];
  response_fields?: {
    id: string;
    type: "single_choice" | "numeric";
    prompt: string;
    options?: string[];
    unit?: string | null;
    points: number;
  }[];
  graph_spec?: {
    x_axis: { label: string; minimum: number; maximum: number };
    y_axis: { label: string; minimum: number; maximum: number };
    points: { id: string; label: string }[];
  };
  check: Record<string, unknown>;
  feedback?: {
    hint?: string | null;
    misconception?: string | null;
    lesson_ids?: string[];
  };
}

const NUMBER_WITH_UNIT_RE =
  /^([+-]?(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?)\s*((?:(?:[A-Za-zμµΩω°%]|1\/[A-Za-z])[A-Za-z0-9μµΩω°%·/⁻¹²³^*(). _-]*)?)$/;

interface InternalGradeResult {
  score: number;
  max_score: number;
  correct: boolean;
  feedback: Feedback;
}

function roundScore(value: number, maxScore: number): number {
  if (value <= 0) return 0;
  const rounded = Math.round(value * 10000) / 10000;
  if (Math.abs(rounded - maxScore) <= 1e-6) return maxScore;
  return Math.min(maxScore, rounded);
}

function defaultLessonId(key: StaticGradingKey): string | null {
  return key.feedback?.lesson_ids?.[0] ?? null;
}

function gradeNumericValue(
  rawResponse: string | number,
  explicitUnit: string | undefined,
  spec: Record<string, unknown>,
  points: number,
  hint: string | null | undefined,
  misconception: string | null | undefined,
  lessonId: string | null,
): InternalGradeResult {
  const expected = Number(spec.answer);
  const absTol = Number(spec.tolerance ?? 0);
  const relTol = Number(spec.relative_tolerance ?? 0);
  const expectedUnitRaw = typeof spec.unit === "string" ? spec.unit.trim() : "";
  const unitRequired = Boolean(spec.unit_required) && Boolean(expectedUnitRaw);
  const requiredSigFigs =
    typeof spec.significant_figures === "number"
      ? spec.significant_figures
      : null;

  const rawText = String(rawResponse).trim();
  const normalized = normalizeNumericInput(rawText);
  const match = NUMBER_WITH_UNIT_RE.exec(normalized);
  if (!match) {
    return {
      score: 0,
      max_score: points,
      correct: false,
      feedback: {
        diagnosis: "malformed_response",
        hint: hint ?? undefined,
        misconception: misconception ?? null,
        next_step: "Enter a finite numeric value with the expected units.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  }
  const value = Number(match[1]);
  if (!Number.isFinite(value)) {
    return {
      score: 0,
      max_score: points,
      correct: false,
      feedback: {
        diagnosis: "malformed_response",
        hint: hint ?? undefined,
        misconception: misconception ?? null,
        next_step: "Enter a finite numeric value.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  }

  const inlineUnit = (match[2] ?? "").trim();
  const suppliedUnit = inlineUnit || (explicitUnit ?? "").trim();
  let convertedValue = value;

  if (expectedUnitRaw) {
    if (!suppliedUnit) {
      if (unitRequired) {
        return {
          score: 0,
          max_score: points,
          correct: false,
          feedback: {
            diagnosis: "unit_mistake",
            hint: hint ?? undefined,
            misconception: misconception ?? null,
            next_step: `Include compatible units (expected ${expectedUnitRaw}).`,
            lesson_id: lessonId,
            reasoning_assessed: false,
            provisional: true,
          },
        };
      }
    } else if (
      suppliedUnit.replace(/µ/g, "μ").replace(/\s+/g, "") !==
      expectedUnitRaw.replace(/µ/g, "μ").replace(/\s+/g, "")
    ) {
      try {
        const expectedParsed = parseUnit(expectedUnitRaw);
        const suppliedParsed = parseUnit(suppliedUnit);
        if (!unitsCompatible(expectedParsed, suppliedParsed)) {
          return {
            score: 0,
            max_score: points,
            correct: false,
            feedback: {
              diagnosis: "unit_mistake",
              hint: hint ?? undefined,
              misconception: misconception ?? null,
              next_step: `Check unit dimensions: supplied "${suppliedUnit}", expected "${expectedUnitRaw}".`,
              lesson_id: lessonId,
              reasoning_assessed: false,
              provisional: true,
            },
          };
        }
        convertedValue = (value * suppliedParsed.scale) / expectedParsed.scale;
      } catch {
        // Non-SI contextual unit label: require normalized string match.
        return {
          score: 0,
          max_score: points,
          correct: false,
          feedback: {
            diagnosis: "unit_mistake",
            hint: hint ?? undefined,
            misconception: misconception ?? null,
            next_step: `Use the expected unit "${expectedUnitRaw}".`,
            lesson_id: lessonId,
            reasoning_assessed: false,
            provisional: true,
          },
        };
      }
    }
  }

  const allowedDelta = Math.max(absTol, Math.abs(expected) * relTol) + 1e-12;
  const withinTolerance = Math.abs(convertedValue - expected) <= allowedDelta;
  if (!withinTolerance) {
    return {
      score: 0,
      max_score: points,
      correct: false,
      feedback: {
        diagnosis: "numerical_mismatch",
        hint: hint ?? undefined,
        misconception: misconception ?? null,
        next_step:
          "Re-check the calculation, unit conversion, and sign against the lesson derivation.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  }

  if (requiredSigFigs !== null && requiredSigFigs > 0) {
    const sigFigs = countLexicalSignificantFigures(rawText, true);
    if (sigFigs < requiredSigFigs) {
      return {
        score: 0,
        max_score: points,
        correct: false,
        feedback: {
          diagnosis: "significant_figures_mistake",
          hint: hint ?? undefined,
          misconception: misconception ?? null,
          next_step: `Report at least ${requiredSigFigs} significant figures.`,
          lesson_id: lessonId,
          reasoning_assessed: false,
          provisional: true,
        },
      };
    }
  }

  return {
    score: points,
    max_score: points,
    correct: true,
    feedback: {
      diagnosis: "correct_result_reasoning_not_assessed",
      misconception: null,
      next_step:
        "Your numeric answer matched the deterministic check. Verify your derivation and assumptions.",
      lesson_id: lessonId,
      reasoning_assessed: false,
      provisional: true,
    },
  };
}

// --- Safe recursive-descent arithmetic evaluator for bounded symbolic items ---

type SymToken =
  | { kind: "num"; value: number }
  | { kind: "id"; name: string }
  | { kind: "op"; value: string };

function tokenizeSymbolic(expr: string): SymToken[] {
  const cleaned = expr
    .replace(/[\u00a0\u202f]/g, " ")
    .replace(/[\u2212\u2013\u2014]/g, "-")
    .replace(/[×·⋅]/g, "*")
    .replace(/\*\*/g, "^")
    .trim();
  const tokens: SymToken[] = [];
  let i = 0;
  while (i < cleaned.length) {
    const ch = cleaned[i];
    if (/\s/.test(ch)) {
      i += 1;
      continue;
    }
    if (/[0-9.]/.test(ch)) {
      const slice = cleaned.slice(i);
      const m = /^(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?/.exec(slice);
      if (!m) throw new Error("Invalid number");
      const val = Number(m[0]);
      if (!Number.isFinite(val)) throw new Error("Non-finite number");
      tokens.push({ kind: "num", value: val });
      i += m[0].length;
      continue;
    }
    if (/[A-Za-z_]/.test(ch)) {
      const slice = cleaned.slice(i);
      const m = /^[A-Za-z_][A-Za-z0-9_]*/.exec(slice);
      if (!m) throw new Error("Invalid identifier");
      tokens.push({ kind: "id", name: m[0] });
      i += m[0].length;
      continue;
    }
    if ("+-*/^()".includes(ch)) {
      tokens.push({ kind: "op", value: ch });
      i += 1;
      continue;
    }
    throw new Error(`Unsupported character: ${ch}`);
  }
  return tokens;
}

type ExprNode =
  | { kind: "num"; value: number }
  | { kind: "var"; name: string }
  | { kind: "neg"; inner: ExprNode }
  | {
      kind: "bin";
      op: "+" | "-" | "*" | "/" | "^";
      left: ExprNode;
      right: ExprNode;
    };

function parseSymbolicAst(expr: string, allowedVars: Set<string>): ExprNode {
  const tokens = tokenizeSymbolic(expr);
  if (tokens.length === 0) throw new Error("Empty expression");
  let pos = 0;

  const peek = () => tokens[pos];
  const take = () => tokens[pos++];

  function parseAddSub(): ExprNode {
    let node = parseMulDiv();
    while (
      peek()?.kind === "op" &&
      (peek() as { value: string }).value.match(/^[+-]$/)
    ) {
      const op = (take() as { value: "+" | "-" }).value;
      node = { kind: "bin", op, left: node, right: parseMulDiv() };
    }
    return node;
  }

  function startsImplicitFactor(tok: SymToken | undefined): boolean {
    if (!tok) return false;
    return (
      tok.kind === "id" ||
      tok.kind === "num" ||
      (tok.kind === "op" && tok.value === "(")
    );
  }

  function parseMulDiv(): ExprNode {
    let node = parseUnary();
    while (true) {
      const next = peek();
      if (next?.kind === "op" && (next.value === "*" || next.value === "/")) {
        take();
        node = {
          kind: "bin",
          op: next.value,
          left: node,
          right: parseUnary(),
        };
      } else if (startsImplicitFactor(next)) {
        node = { kind: "bin", op: "*", left: node, right: parseUnary() };
      } else {
        break;
      }
    }
    return node;
  }

  function parseUnary(): ExprNode {
    const next = peek();
    if (next?.kind === "op" && next.value === "+") {
      take();
      return parseUnary();
    }
    if (next?.kind === "op" && next.value === "-") {
      take();
      return { kind: "neg", inner: parseUnary() };
    }
    return parsePow();
  }

  function parsePow(): ExprNode {
    const base = parsePrimary();
    const next = peek();
    if (next?.kind === "op" && next.value === "^") {
      take();
      return { kind: "bin", op: "^", left: base, right: parseUnary() };
    }
    return base;
  }

  function parsePrimary(): ExprNode {
    const tok = take();
    if (!tok) throw new Error("Unexpected end of expression");
    if (tok.kind === "num") return { kind: "num", value: tok.value };
    if (tok.kind === "id") {
      if (allowedVars.size > 0 && !allowedVars.has(tok.name)) {
        throw new Error(`Undeclared symbol: ${tok.name}`);
      }
      return { kind: "var", name: tok.name };
    }
    if (tok.kind === "op" && tok.value === "(") {
      const inner = parseAddSub();
      const close = take();
      if (!close || close.kind !== "op" || close.value !== ")") {
        throw new Error("Unbalanced parentheses");
      }
      return inner;
    }
    throw new Error("Unexpected token");
  }

  const ast = parseAddSub();
  if (pos !== tokens.length) throw new Error("Trailing tokens");
  return ast;
}

function evalAst(node: ExprNode, env: Record<string, number>): number {
  switch (node.kind) {
    case "num":
      return node.value;
    case "var":
      return env[node.name];
    case "neg":
      return -evalAst(node.inner, env);
    case "bin": {
      const l = evalAst(node.left, env);
      const r = evalAst(node.right, env);
      if (node.op === "+") return l + r;
      if (node.op === "-") return l - r;
      if (node.op === "*") return l * r;
      if (node.op === "/") return l / r;
      return Math.pow(l, r);
    }
  }
}

function gradeSymbolic(
  response: unknown,
  key: StaticGradingKey,
): InternalGradeResult {
  const points = key.points;
  const lessonId = defaultLessonId(key);
  const expectedExpr = String(key.check.expression ?? "");
  const variables = Array.isArray(key.check.variables)
    ? key.check.variables.map(String)
    : [];
  const allowed = new Set(variables);

  if (typeof response !== "string" || !response.trim()) {
    return {
      score: 0,
      max_score: points,
      correct: false,
      feedback: {
        diagnosis: "malformed_response",
        hint: key.feedback?.hint ?? undefined,
        misconception: key.feedback?.misconception ?? null,
        next_step:
          "Enter an algebraic expression using the declared variables.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  }

  let expectedAst: ExprNode;
  let learnerAst: ExprNode;
  try {
    expectedAst = parseSymbolicAst(expectedExpr, allowed);
    learnerAst = parseSymbolicAst(response, allowed);
  } catch (err) {
    return {
      score: 0,
      max_score: points,
      correct: false,
      feedback: {
        diagnosis: "malformed_response",
        hint: key.feedback?.hint ?? undefined,
        misconception: key.feedback?.misconception ?? null,
        next_step:
          err instanceof Error
            ? `Expression syntax issue: ${err.message}.`
            : "Check expression syntax and declared variable symbols.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  }

  // Deterministic positive probe samples (prime-spaced to avoid pole collisions).
  const bases = [1.37, 2.19, 3.71, 5.13, 7.29, 11.41, 13.83];
  let checkedPoints = 0;
  let allMatch = true;
  for (let sampleIdx = 0; sampleIdx < bases.length; sampleIdx += 1) {
    const env: Record<string, number> = {};
    variables.forEach((v, varIdx) => {
      env[v] =
        bases[(sampleIdx + varIdx * 2) % bases.length] +
        varIdx * 0.61 +
        sampleIdx * 0.17;
    });
    const expVal = evalAst(expectedAst, env);
    const gotVal = evalAst(learnerAst, env);
    if (!Number.isFinite(expVal)) continue;
    checkedPoints += 1;
    if (!Number.isFinite(gotVal)) {
      allMatch = false;
      break;
    }
    const tol = Math.max(1e-7, Math.abs(expVal) * 1e-6);
    if (Math.abs(gotVal - expVal) > tol) {
      allMatch = false;
      break;
    }
  }

  const correct = checkedPoints > 0 && allMatch;
  return {
    score: correct ? points : 0,
    max_score: points,
    correct,
    feedback: {
      diagnosis: correct
        ? "correct_result_reasoning_not_assessed"
        : "symbolic_mismatch",
      hint: correct ? undefined : (key.feedback?.hint ?? undefined),
      misconception: correct ? null : (key.feedback?.misconception ?? null),
      next_step: correct
        ? "Your algebraic expression matched the deterministic equivalence check."
        : "Re-check signs, grouping parentheses, and factor cancellation in your derivation.",
      lesson_id: lessonId,
      reasoning_assessed: false,
      provisional: true,
    },
  };
}

function gradeFielded(
  response: unknown,
  key: StaticGradingKey,
): InternalGradeResult {
  const structured = key.type === "structured";
  const fields = key.response_fields ?? [];
  const fieldSpecs = Array.isArray(key.check.field_specs)
    ? (key.check.field_specs as Record<string, unknown>[])
    : [];
  const rubricList = Array.isArray(key.check.rubric)
    ? (key.check.rubric as { id: string; criterion: string }[])
    : [];
  const rubricById = new Map(rubricList.map((r) => [r.id, r.criterion]));
  const specById = new Map(fieldSpecs.map((s) => [String(s.id), s]));
  const lessonId = defaultLessonId(key);

  if (!response || typeof response !== "object" || Array.isArray(response)) {
    return {
      score: 0,
      max_score: key.points,
      correct: false,
      feedback: {
        diagnosis: "malformed_response",
        hint: key.feedback?.hint ?? undefined,
        misconception: key.feedback?.misconception ?? null,
        next_step: "Complete each response field before submitting.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  }

  const record = response as Record<string, string>;
  const components: NonNullable<Feedback["components"]> = [];
  let sum = 0;

  for (const field of fields) {
    const spec = specById.get(field.id) ?? {};
    const label = structured
      ? (rubricById.get(field.id) ?? field.prompt)
      : field.prompt;
    const rawVal = record[field.id];
    if (rawVal === undefined || String(rawVal).trim() === "") {
      components.push({
        field_id: field.id,
        label,
        score: 0,
        max_score: field.points,
        diagnosis: "missing_response",
      });
      continue;
    }
    if (field.type === "single_choice") {
      const ok = Number(rawVal) === Number(spec.answer);
      const pts = ok ? field.points : 0;
      sum += pts;
      components.push({
        field_id: field.id,
        label,
        score: pts,
        max_score: field.points,
        diagnosis: ok
          ? "correct_result_reasoning_not_assessed"
          : "incorrect_selection",
      });
    } else {
      const res = gradeNumericValue(
        rawVal,
        undefined,
        spec,
        field.points,
        key.feedback?.hint,
        key.feedback?.misconception,
        lessonId,
      );
      sum += res.score;
      components.push({
        field_id: field.id,
        label,
        score: res.score,
        max_score: field.points,
        diagnosis: res.feedback.diagnosis,
      });
    }
  }

  const score = roundScore(sum, key.points);
  const correct = Math.abs(score - key.points) <= 1e-6;
  const diagnosis = correct
    ? structured
      ? "structured_rubric_complete"
      : "correct_result_reasoning_not_assessed"
    : score > 0
      ? structured
        ? "structured_rubric_partial"
        : "data_interpretation_partial"
      : structured
        ? "structured_rubric_incorrect"
        : "data_interpretation_incorrect";

  return {
    score,
    max_score: key.points,
    correct,
    feedback: {
      diagnosis,
      hint: correct ? undefined : (key.feedback?.hint ?? undefined),
      misconception: correct ? null : (key.feedback?.misconception ?? null),
      next_step: correct
        ? "Each field met its deterministic check. Free-form reasoning was not assessed."
        : "Review the per-field results below and revise any missed items.",
      lesson_id: lessonId,
      reasoning_assessed: false,
      provisional: true,
      components,
    },
  };
}

function gradeGraph(
  response: unknown,
  key: StaticGradingKey,
): InternalGradeResult {
  const lessonId = defaultLessonId(key);
  const pointsSpec = Array.isArray(key.check.points)
    ? (key.check.points as {
        id: string;
        x: number;
        y: number;
        x_tolerance?: number;
        y_tolerance?: number;
      }[])
    : [];
  const rubricList = Array.isArray(key.check.rubric)
    ? (key.check.rubric as { id: string; criterion: string; points: number }[])
    : [];
  const rubricById = new Map(rubricList.map((r) => [r.id, r]));

  if (!response || typeof response !== "object" || Array.isArray(response)) {
    return {
      score: 0,
      max_score: key.points,
      correct: false,
      feedback: {
        diagnosis: "malformed_response",
        hint: key.feedback?.hint ?? undefined,
        misconception: key.feedback?.misconception ?? null,
        next_step: "Enter x and y coordinates for each group.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  }
  const record = response as Record<string, string>;
  const components: NonNullable<Feedback["components"]> = [];
  let total = 0;
  const fallbackCoordPoints =
    pointsSpec.length > 0 ? key.points / (pointsSpec.length * 2) : 0;

  for (const pt of pointsSpec) {
    for (const axis of ["x", "y"] as const) {
      const fid = `${pt.id}_${axis}`;
      const rub = rubricById.get(fid);
      const maxPts = rub ? Number(rub.points) : fallbackCoordPoints;
      const label = rub?.criterion ?? `${pt.id} ${axis}`;
      const raw = record[fid];
      if (raw === undefined || String(raw).trim() === "") {
        components.push({
          field_id: fid,
          label,
          score: 0,
          max_score: maxPts,
          diagnosis: "missing_response",
        });
        continue;
      }
      const num = Number(normalizeNumericInput(String(raw).trim()));
      const expected = axis === "x" ? pt.x : pt.y;
      const tol = Number(
        axis === "x" ? (pt.x_tolerance ?? 0) : (pt.y_tolerance ?? 0),
      );
      const ok =
        Number.isFinite(num) && Math.abs(num - expected) <= tol + 1e-12;
      const earned = ok ? maxPts : 0;
      total += earned;
      components.push({
        field_id: fid,
        label,
        score: earned,
        max_score: maxPts,
        diagnosis: ok
          ? "correct_result_reasoning_not_assessed"
          : "numerical_mismatch",
      });
    }
  }
  const score = roundScore(total, key.points);
  const correct = Math.abs(score - key.points) <= 1e-6;
  return {
    score,
    max_score: key.points,
    correct,
    feedback: {
      diagnosis: correct
        ? "correct_result_reasoning_not_assessed"
        : score > 0
          ? "graph_partial"
          : "graph_incorrect",
      hint: correct ? undefined : (key.feedback?.hint ?? undefined),
      misconception: correct ? null : (key.feedback?.misconception ?? null),
      next_step: correct
        ? "All plotted coordinates matched the replicate summaries."
        : "Check the replicate means and axis coordinates for the missed points.",
      lesson_id: lessonId,
      reasoning_assessed: false,
      provisional: true,
      components,
    },
  };
}

function parseSimpleCsv(text: string): string[][] {
  const rows: string[][] = [];
  let row: string[] = [];
  let field = "";
  let inQuotes = false;
  for (let i = 0; i < text.length; i += 1) {
    const ch = text[i];
    if (inQuotes) {
      if (ch === '"' && text[i + 1] === '"') {
        field += '"';
        i += 1;
      } else if (ch === '"') {
        inQuotes = false;
      } else {
        field += ch;
      }
    } else if (ch === '"') {
      inQuotes = true;
    } else if (ch === ",") {
      row.push(field.trim());
      field = "";
    } else if (ch === "\n") {
      row.push(field.trim());
      if (row.some((c) => c !== "")) rows.push(row);
      row = [];
      field = "";
    } else if (ch !== "\r") {
      field += ch;
    }
  }
  if (field !== "" || row.length > 0) {
    row.push(field.trim());
    if (row.some((c) => c !== "")) rows.push(row);
  }
  return rows;
}

function gradeCsvUpload(
  response: unknown,
  key: StaticGradingKey,
): InternalGradeResult {
  const lessonId = defaultLessonId(key);
  const validation = key.check.validation_spec as
    | {
        key_column: string;
        columns: string[];
        checks: {
          id: string;
          row_id: string;
          column: string;
          answer: number;
          unit?: string;
          tolerance?: number;
          relative_tolerance?: number;
          unit_required?: boolean;
        }[];
      }
    | undefined;
  const rubricList = Array.isArray(key.check.rubric)
    ? (key.check.rubric as { id: string; criterion: string; points: number }[])
    : [];
  const rubricById = new Map(rubricList.map((r) => [r.id, r]));

  const b64 =
    response &&
    typeof response === "object" &&
    !Array.isArray(response) &&
    typeof (response as Record<string, unknown>).content_base64 === "string"
      ? ((response as Record<string, unknown>).content_base64 as string)
      : null;

  if (!b64 || !validation) {
    return {
      score: 0,
      max_score: key.points,
      correct: false,
      feedback: {
        diagnosis: "malformed_response",
        hint: key.feedback?.hint ?? undefined,
        misconception: key.feedback?.misconception ?? null,
        next_step:
          "Upload a valid UTF-8 CSV file matching the required columns.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  }

  let csvText: string;
  try {
    const bin = atob(b64);
    const bytes = Uint8Array.from(bin, (c) => c.charCodeAt(0));
    csvText = new TextDecoder("utf-8", { fatal: true }).decode(bytes);
  } catch {
    return {
      score: 0,
      max_score: key.points,
      correct: false,
      feedback: {
        diagnosis: "malformed_response",
        hint: key.feedback?.hint ?? undefined,
        misconception: key.feedback?.misconception ?? null,
        next_step: "Ensure the uploaded CSV is valid UTF-8 text.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  }

  const parsed = parseSimpleCsv(csvText);
  if (parsed.length < 2) {
    return {
      score: 0,
      max_score: key.points,
      correct: false,
      feedback: {
        diagnosis: "malformed_response",
        hint: key.feedback?.hint ?? undefined,
        misconception: key.feedback?.misconception ?? null,
        next_step: "CSV must include a header row and data rows.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  }

  const header = parsed[0];
  const keyColIdx = header.indexOf(validation.key_column);
  const rowsByKey = new Map<string, string[]>();
  if (keyColIdx >= 0) {
    for (const row of parsed.slice(1)) {
      if (row[keyColIdx] !== undefined) {
        rowsByKey.set(row[keyColIdx], row);
      }
    }
  }

  const components: NonNullable<Feedback["components"]> = [];
  let total = 0;
  for (const check of validation.checks) {
    const rub = rubricById.get(check.id);
    const maxPts = rub
      ? Number(rub.points)
      : key.points / validation.checks.length;
    const label = rub?.criterion ?? `${check.row_id} · ${check.column}`;
    const colIdx = header.indexOf(check.column);
    const targetRow = rowsByKey.get(check.row_id);
    if (colIdx < 0 || !targetRow || targetRow[colIdx] === undefined) {
      components.push({
        field_id: check.id,
        label,
        score: 0,
        max_score: maxPts,
        diagnosis: "missing_response",
      });
      continue;
    }
    const res = gradeNumericValue(
      targetRow[colIdx],
      undefined,
      check as unknown as Record<string, unknown>,
      maxPts,
      key.feedback?.hint,
      key.feedback?.misconception,
      lessonId,
    );
    total += res.score;
    components.push({
      field_id: check.id,
      label,
      score: res.score,
      max_score: maxPts,
      diagnosis: res.feedback.diagnosis,
    });
  }

  const score = roundScore(total, key.points);
  const correct = Math.abs(score - key.points) <= 1e-6;
  return {
    score,
    max_score: key.points,
    correct,
    feedback: {
      diagnosis: correct
        ? "correct_result_reasoning_not_assessed"
        : score > 0
          ? "csv_upload_partial"
          : "csv_upload_incorrect",
      hint: correct ? undefined : (key.feedback?.hint ?? undefined),
      misconception: correct ? null : (key.feedback?.misconception ?? null),
      next_step: correct
        ? "Uploaded CSV cells matched the deterministic numeric table checks."
        : "Compare each missed cell in your CSV against the replicate calculation.",
      lesson_id: lessonId,
      reasoning_assessed: false,
      provisional: true,
      components,
    },
  };
}

export function gradeStaticAttempt({
  attemptId,
  courseId,
  contentVersion,
  key,
  response,
  unit,
  createdAt,
}: {
  attemptId: string;
  courseId: string;
  contentVersion: string;
  key: StaticGradingKey;
  response: string | number | number[] | Record<string, string>;
  unit?: string;
  createdAt: string;
}): Attempt {
  let result: InternalGradeResult;
  const lessonId = defaultLessonId(key);

  if (key.type === "single_choice") {
    const expected = Number(key.check.answer);
    const ok = typeof response === "number" && response === expected;
    result = {
      score: ok ? key.points : 0,
      max_score: key.points,
      correct: ok,
      feedback: {
        diagnosis: ok
          ? "correct_result_reasoning_not_assessed"
          : "incorrect_selection",
        hint: ok ? undefined : (key.feedback?.hint ?? undefined),
        misconception: ok ? null : (key.feedback?.misconception ?? null),
        next_step: ok
          ? "Your choice matched the formative check. Confirm why the other choices fail."
          : "Review the lesson reading and hint, then try again.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  } else if (key.type === "multiple_select") {
    const expectedSet = new Set(
      Array.isArray(key.check.answer) ? key.check.answer.map(Number) : [],
    );
    const chosenSet = new Set(
      Array.isArray(response) ? response.map(Number) : [],
    );
    let correctHits = 0;
    let wrongHits = 0;
    for (const idx of chosenSet) {
      if (expectedSet.has(idx)) correctHits += 1;
      else wrongHits += 1;
    }
    const exactMatch =
      correctHits === expectedSet.size &&
      wrongHits === 0 &&
      expectedSet.size > 0;
    let score = exactMatch ? key.points : 0;
    if (
      !exactMatch &&
      key.check.partial_credit === "correct-minus-incorrect-clamped-v1" &&
      expectedSet.size > 0
    ) {
      score = roundScore(
        key.points * Math.max(0, (correctHits - wrongHits) / expectedSet.size),
        key.points,
      );
    }
    result = {
      score,
      max_score: key.points,
      correct: exactMatch,
      feedback: {
        diagnosis: exactMatch
          ? "correct_result_reasoning_not_assessed"
          : score > 0
            ? "partial_selection"
            : "incorrect_selection",
        hint: exactMatch ? undefined : (key.feedback?.hint ?? undefined),
        misconception: exactMatch
          ? null
          : (key.feedback?.misconception ?? null),
        next_step: exactMatch
          ? "All required options were selected without distractors."
          : "Check each statement individually against the lesson definitions.",
        lesson_id: lessonId,
        reasoning_assessed: false,
        provisional: true,
      },
    };
  } else if (key.type === "numeric") {
    result = gradeNumericValue(
      typeof response === "string" || typeof response === "number"
        ? response
        : "",
      unit,
      key.check,
      key.points,
      key.feedback?.hint,
      key.feedback?.misconception,
      lessonId,
    );
  } else if (key.type === "data_interpretation") {
    if (key.response_fields && key.response_fields.length > 0) {
      result = gradeFielded(response, key);
    } else {
      result = gradeNumericValue(
        typeof response === "string" || typeof response === "number"
          ? response
          : "",
        unit,
        key.check,
        key.points,
        key.feedback?.hint,
        key.feedback?.misconception,
        lessonId,
      );
    }
  } else if (key.type === "structured") {
    result = gradeFielded(response, key);
  } else if (key.type === "symbolic") {
    result = gradeSymbolic(response, key);
  } else if (key.type === "graph") {
    result = gradeGraph(response, key);
  } else {
    result = gradeCsvUpload(response, key);
  }

  return {
    id: attemptId,
    course_id: courseId,
    question_id: key.id,
    content_version: contentVersion,
    response: {
      response,
      ...(unit ? { unit } : {}),
    },
    score: result.score,
    effective_score: result.score,
    max_score: result.max_score,
    appeal: null,
    result: {
      score: result.score,
      max_score: result.max_score,
      correct: result.correct,
      assessment_role: "formative",
      grading_policy_version: "practice-v11",
      feedback: result.feedback,
    },
    objective_ids: key.objective_ids,
    created_at: createdAt,
  };
}
