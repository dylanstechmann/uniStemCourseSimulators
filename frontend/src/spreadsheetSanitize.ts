const NEGATIVE_NUMBER_RE = /^-(?:\d+\.?\d*|\.\d+)(?:[eE][+-]?\d+)?$/;
const NEGATIVE_KATEX_RE = /^-(?:\$(?!\$)[^$\r\n]+\$|\$\$[^$\r\n]+\$\$)$/;
const FORMULA_TRIGGER_CHARS = new Set(["=", "+", "-", "@"]);

export interface SanitizeSpreadsheetCellOptions {
  allowSignedNumber?: boolean;
  allowSignedKatex?: boolean;
}

export function sanitizeSpreadsheetCell(
  value: string,
  options: SanitizeSpreadsheetCellOptions = {},
): string {
  if (!value) return value;

  const { allowSignedNumber = true, allowSignedKatex = false } = options;
  const first = value[0];
  if (first === "\t" || first === "\r") {
    return `'${value}`;
  }

  const spaceTrimmed = value.replace(/^ +| +$/g, "");
  if (!spaceTrimmed) return value;

  if (
    allowSignedNumber &&
    NEGATIVE_NUMBER_RE.test(spaceTrimmed) &&
    Number.isFinite(Number(spaceTrimmed))
  ) {
    return value;
  }

  if (allowSignedKatex && NEGATIVE_KATEX_RE.test(spaceTrimmed)) {
    return value;
  }

  const unwrapped = value.replace(/^[\s"']+/, "");
  const unwrappedFirst = unwrapped[0];
  if (
    FORMULA_TRIGGER_CHARS.has(first) ||
    (unwrappedFirst !== undefined && FORMULA_TRIGGER_CHARS.has(unwrappedFirst))
  ) {
    return `'${value}`;
  }

  return value;
}
