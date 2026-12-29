import type { Question } from "./types";

export function isNumericUnitRequired(question: Question): boolean {
  return Boolean(question.unit) && question.unit_required !== false;
}

const SUPERSCRIPT_DIGITS: Record<string, string> = {
  "⁰": "0",
  "¹": "1",
  "²": "2",
  "³": "3",
  "⁴": "4",
  "⁵": "5",
  "⁶": "6",
  "⁷": "7",
  "⁸": "8",
  "⁹": "9",
  "⁻": "-",
  "⁺": "+",
};

// Mirrors backend/courselab/grading.py scientific-notation power patterns.
const MULTIPLICATION_POWER_PATTERN =
  /(?<=[\d.])\s*[×xX*·⋅]\s*10(?!\d)(?:\s*(?:(?:\^|\*\*)\s*([+-]?\d+|[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+)|([⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+)))?/g;
const SPACED_POWER_PATTERN =
  /(?<=[\d.])\s+10(?!\d)\s*(?:(?:\^|\*\*)\s*([+-]?\d+|[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+)|([⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+))/g;
const BARE_POWER_PATTERN =
  /^([+-]?)10(?!\d)\s*(?:(?:\^|\*\*)\s*([+-]?\d+|[⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+)|([⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺]+))/;
const STACKED_POWER_PATTERN = /e([+-]?\d+)e([+-]?\d+)/g;

function plainExponent(exponent: string): string {
  return Array.from(
    exponent,
    (character) => SUPERSCRIPT_DIGITS[character] ?? character,
  ).join("");
}

function combinePowerMatch(
  _match: string,
  caret: string | undefined,
  superscript: string | undefined,
): string {
  return `e${plainExponent(caret ?? superscript ?? "1")}`;
}

function combineStackedPowers(text: string): string {
  let combined = text;
  for (let pass = 0; pass < 8; pass += 1) {
    const next = combined.replace(
      STACKED_POWER_PATTERN,
      (_match, first: string, second: string) =>
        `e${Number(first) + Number(second)}`,
    );
    if (next === combined) break;
    combined = next;
  }
  return combined;
}

export function normalizeNumericInput(text: string): string {
  const normalized = text
    .replace(/[\u00a0\u202f]/g, " ")
    .replace(/[\u2212\u2013\u2014]/g, "-")
    .replace(MULTIPLICATION_POWER_PATTERN, combinePowerMatch)
    .replace(SPACED_POWER_PATTERN, combinePowerMatch)
    .replace(
      BARE_POWER_PATTERN,
      (
        match,
        sign: string,
        caret: string | undefined,
        superscript: string | undefined,
      ) => `${sign}1${combinePowerMatch(match, caret, superscript)}`,
    )
    // Re-run after BARE_POWER_PATTERN so bare-power products fold before
    // stacking (`10^3 × 10^2` -> `1e3 × 10^2` -> `1e3e2`).
    .replace(MULTIPLICATION_POWER_PATTERN, combinePowerMatch);
  return combineStackedPowers(normalized);
}

/**
 * Mirrors backend/courselab/symbolic.py: only arithmetic operators,
 * parentheses, base-10 literals, and declared variable symbols are allowed.
 */
export function checkSymbolicExpressionSyntax(
  expression: string,
  declaredVariables?: string[],
): string | null {
  const trimmed = expression.trim();
  if (!trimmed) return null;

  const warnings: string[] = [];

  let depth = 0;
  let unbalanced = false;
  for (const ch of trimmed) {
    if (ch === "(") {
      depth += 1;
    } else if (ch === ")") {
      depth -= 1;
      if (depth < 0) {
        unbalanced = true;
        break;
      }
    }
  }
  if (depth !== 0) unbalanced = true;
  if (unbalanced) {
    warnings.push(
      "Unbalanced parentheses: check that every '(' has a matching ')'.",
    );
  }

  // Strip base-10 numeric literals including scientific notation so `1e-3` is
  // not flagged as an undeclared `e` identifier, while identifiers like `V_1`
  // or `C_0` remain intact.
  const withoutNumbers = trimmed.replace(
    /(?<![A-Za-z0-9_])(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?/g,
    " ",
  );

  if (/\b[A-Za-z_][A-Za-z0-9_]*\s*\(/.test(withoutNumbers)) {
    warnings.push(
      "Function calls are not supported; use arithmetic expressions only.",
    );
  }

  if (declaredVariables && declaredVariables.length > 0) {
    const declaredSet = new Set(declaredVariables);
    const tokens = withoutNumbers.match(/[A-Za-z_][A-Za-z0-9_]*/g) ?? [];
    const undeclared: string[] = [];
    const seen = new Set<string>();
    for (const token of tokens) {
      if (declaredSet.has(token) || seen.has(token)) {
        continue;
      }
      seen.add(token);
      undeclared.push(token);
    }
    if (undeclared.length > 0) {
      warnings.push(
        `Undeclared ${undeclared.length === 1 ? "symbol" : "symbols"}: ${undeclared.join(", ")}. Declared variables: ${declaredVariables.join(", ")}.`,
      );
    }
  }

  return warnings.length > 0 ? warnings.join(" ") : null;
}

// Mirrors backend/courselab/grading.py NUMBER pattern so compact units
// ("12.5%", "4.0μM", "37.0°C") and spaced units ("4.0 mmol/L", "1.20 1/s",
// "5.0 W⋅m⁻²", "2.0 1/μm") match while malformed multi-number strings
// ("1.20 34") return 0.
const NUMBER_ONLY_PATTERN = /^([+-]?(?:\d+(?:\.\d*)?|\.\d+))(?:[eE][+-]?\d+)?$/;
const NUMBER_WITH_UNIT_PATTERN =
  /^([+-]?(?:\d+(?:\.\d*)?|\.\d+))(?:[eE][+-]?\d+)?\s*(?:(?:[A-Za-zμµΩω°%]|1\/[A-Za-zμµΩ])[A-Za-z0-9μµΩω°%·⋅/⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺^*(). _-]*)?$/;
// Includes exponent in group 1 so overflow values like `1e400 µmol/min` are
// rejected as non-finite while matching NUMBER_WITH_UNIT_PATTERN's unit syntax.
const NUMERIC_PREFIX_WITH_UNIT_PATTERN =
  /^([+-]?(?:\d+(?:\.\d*)?|\.\d+)(?:[eE][+-]?\d+)?)\s*(?:(?:[A-Za-zμµΩω°%]|1\/[A-Za-zμµΩ])[A-Za-z0-9μµΩω°%·⋅/⁰¹²³⁴⁵⁶⁷⁸⁹⁻⁺^*(). _-]*)?$/;

export function hasFiniteNumericValue(
  raw: string,
  allowTrailingUnit: boolean,
): boolean {
  const trimmed = raw.trim();
  if (!trimmed) return false;
  const normalized = normalizeNumericInput(trimmed);
  if (!allowTrailingUnit) {
    return Number.isFinite(Number(normalized));
  }
  const match = NUMERIC_PREFIX_WITH_UNIT_PATTERN.exec(normalized);
  return match !== null && Number.isFinite(Number(match[1]));
}

export function countLexicalSignificantFigures(
  raw: string,
  allowTrailingUnit = false,
): number {
  const trimmed = raw.trim();
  if (!trimmed) return 0;
  const normalized = normalizeNumericInput(trimmed);
  const pattern = allowTrailingUnit
    ? NUMBER_WITH_UNIT_PATTERN
    : NUMBER_ONLY_PATTERN;
  const match = pattern.exec(normalized);
  if (!match) return 0;
  const mantissa = match[1].replace(/^[+-]/, "");
  if (mantissa.includes(".")) {
    const digits = mantissa.replace(".", "").replace(/^0+/, "");
    if (digits) return digits.length;
    const decimalPlaces = mantissa.split(".")[1]?.length ?? 0;
    return decimalPlaces || 1;
  }
  const digits = mantissa.replace(/^0+/, "");
  if (!digits) return 1;
  return digits.replace(/0+$/, "").length;
}
