/**
 * Deterministic unit-conversion grammar for static-demo formative checks.
 * Mirrors backend/courselab/units.py with explicit atoms, dimensional exponents,
 * and contextual unit boundaries.
 */

export class UnitParseError extends Error {
  constructor(message: string) {
    super(message);
    this.name = "UnitParseError";
  }
}

export interface ParsedUnit {
  scale: number;
  dimensions: readonly [number, number, number, number, number, number, number];
  context: string | null;
}

const ZERO_DIMS: readonly [
  number,
  number,
  number,
  number,
  number,
  number,
  number,
] = [0, 0, 0, 0, 0, 0, 0];

type DimKey =
  | "length"
  | "mass"
  | "time"
  | "current"
  | "temperature"
  | "amount"
  | "luminous_intensity";

function dims(
  powers: Partial<Record<DimKey, number>> = {},
): readonly [number, number, number, number, number, number, number] {
  return [
    powers.length ?? 0,
    powers.mass ?? 0,
    powers.time ?? 0,
    powers.current ?? 0,
    powers.temperature ?? 0,
    powers.amount ?? 0,
    powers.luminous_intensity ?? 0,
  ];
}

function atom(
  scale: number,
  powers: Partial<Record<DimKey, number>> = {},
  context: string | null = null,
): ParsedUnit {
  return { scale, dimensions: dims(powers), context };
}

const ATOMS: Record<string, ParsedUnit> = {
  "1": atom(1),
  fraction: atom(1),
  ratio: atom(1),
  dimensionless: atom(1),
  "%": atom(0.01),
  pp: atom(1, {}, "percentage-point"),
  rad: atom(1),
  m: atom(1, { length: 1 }),
  km: atom(1000, { length: 1 }),
  cm: atom(0.01, { length: 1 }),
  mm: atom(0.001, { length: 1 }),
  μm: atom(1e-6, { length: 1 }),
  nm: atom(1e-9, { length: 1 }),
  kg: atom(1, { mass: 1 }),
  g: atom(0.001, { mass: 1 }),
  mg: atom(1e-6, { mass: 1 }),
  μg: atom(1e-9, { mass: 1 }),
  s: atom(1, { time: 1 }),
  ms: atom(0.001, { time: 1 }),
  μs: atom(1e-6, { time: 1 }),
  min: atom(60, { time: 1 }),
  h: atom(3600, { time: 1 }),
  A: atom(1, { current: 1 }),
  mA: atom(0.001, { current: 1 }),
  μA: atom(1e-6, { current: 1 }),
  nA: atom(1e-9, { current: 1 }),
  pA: atom(1e-12, { current: 1 }),
  K: atom(1, { temperature: 1 }),
  mol: atom(1, { amount: 1 }),
  U: atom(1 / 60_000_000, { amount: 1, time: -1 }),
  molATP: atom(1, { amount: 1 }, "ATP amount"),
  mmol: atom(0.001, { amount: 1 }),
  μmol: atom(1e-6, { amount: 1 }),
  nmol: atom(1e-9, { amount: 1 }),
  L: atom(0.001, { length: 3 }),
  mL: atom(1e-6, { length: 3 }),
  μL: atom(1e-9, { length: 3 }),
  M: atom(1000, { amount: 1, length: -3 }),
  mM: atom(1, { amount: 1, length: -3 }),
  μM: atom(0.001, { amount: 1, length: -3 }),
  nM: atom(1e-6, { amount: 1, length: -3 }),
  Hz: atom(1, { time: -1 }),
  kHz: atom(1000, { time: -1 }),
  N: atom(1, { length: 1, mass: 1, time: -2 }),
  kN: atom(1000, { length: 1, mass: 1, time: -2 }),
  J: atom(1, { length: 2, mass: 1, time: -2 }),
  kJ: atom(1000, { length: 2, mass: 1, time: -2 }),
  μJ: atom(1e-6, { length: 2, mass: 1, time: -2 }),
  W: atom(1, { length: 2, mass: 1, time: -3 }),
  kW: atom(1000, { length: 2, mass: 1, time: -3 }),
  Pa: atom(1, { length: -1, mass: 1, time: -2 }),
  kPa: atom(1000, { length: -1, mass: 1, time: -2 }),
  MPa: atom(1e6, { length: -1, mass: 1, time: -2 }),
  GPa: atom(1e9, { length: -1, mass: 1, time: -2 }),
  C: atom(1, { time: 1, current: 1 }),
  pC: atom(1e-12, { time: 1, current: 1 }),
  Bq: atom(1, { time: -1 }),
  cps: atom(1, { time: -1 }),
  cpm: atom(1 / 60, { time: -1 }),
  eV: atom(1.602176634e-19, { length: 2, mass: 1, time: -2 }),
  keV: atom(1.602176634e-16, { length: 2, mass: 1, time: -2 }),
  MeV: atom(1.602176634e-13, { length: 2, mass: 1, time: -2 }),
  T: atom(1, { mass: 1, time: -2, current: -1 }),
  mT: atom(0.001, { mass: 1, time: -2, current: -1 }),
  μT: atom(1e-6, { mass: 1, time: -2, current: -1 }),
  nT: atom(1e-9, { mass: 1, time: -2, current: -1 }),
  V: atom(1, { length: 2, mass: 1, time: -3, current: -1 }),
  mV: atom(0.001, { length: 2, mass: 1, time: -3, current: -1 }),
  MV: atom(1e6, { length: 2, mass: 1, time: -3, current: -1 }),
  Ω: atom(1, { length: 2, mass: 1, time: -3, current: -2 }),
  pH: atom(1, {}, "pH"),
  units: atom(1, {}, "assay-unit"),
  fold: atom(1, {}, "fold-change"),
};

for (const [alias, canonical] of Object.entries({
  um: "μm",
  ug: "μg",
  us: "μs",
  uA: "μA",
  umol: "μmol",
  uL: "μL",
  uM: "μM",
  uJ: "μJ",
  uT: "μT",
})) {
  ATOMS[alias] = ATOMS[canonical];
}

const SUPERSCRIPT_MAP: Record<string, string> = {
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
};

const TOKEN_RE = /[A-Za-zμ]+|Ω|%|1|[()+*/·^+-]|\d+/g;

function normalizeUnitText(raw: string): string {
  const replaced = raw
    .replace(/µ/g, "μ")
    .replace(/⋅/g, "·")
    .replace(/\bmol\s+ATP\b/g, "molATP")
    .replace(/([⁺⁻]?)([⁰¹²³⁴⁵⁶⁷⁸⁹]+)/g, (_m, sign: string, digits: string) => {
      const s = sign === "⁻" ? "-" : sign === "⁺" ? "+" : "";
      const plain = Array.from(digits, (c) => SUPERSCRIPT_MAP[c] ?? c).join("");
      return `^${s}${plain}`;
    });
  return replaced.replace(/\s+/g, "");
}

class UnitParser {
  readonly tokens: string[];
  private pos = 0;
  private depth = 0;

  constructor(value: string) {
    const normalized = normalizeUnitText(value);
    if (normalized.length > 80) {
      throw new UnitParseError("Unit expression is too long");
    }
    const tokens = normalized.match(TOKEN_RE) ?? [];
    if (tokens.join("") !== normalized || tokens.length > 48) {
      throw new UnitParseError("Malformed unit expression");
    }
    this.tokens = tokens;
  }

  peek(): string | undefined {
    return this.tokens[this.pos];
  }

  take(): string {
    const tok = this.peek();
    if (tok === undefined) {
      throw new UnitParseError("Incomplete unit expression");
    }
    this.pos += 1;
    return tok;
  }

  expression(): ParsedUnit {
    let result = this.factor();
    while (this.peek() === "*" || this.peek() === "·" || this.peek() === "/") {
      const op = this.take();
      const other = this.factor();
      if (result.context !== null || other.context !== null) {
        throw new UnitParseError("Contextual units cannot be composed");
      }
      const scale =
        op === "/" ? result.scale / other.scale : result.scale * other.scale;
      const nextDims = result.dimensions.map((d, i) =>
        op === "/" ? d - other.dimensions[i] : d + other.dimensions[i],
      ) as unknown as ParsedUnit["dimensions"];
      if (!Number.isFinite(scale) || nextDims.some((p) => Math.abs(p) > 24)) {
        throw new UnitParseError("Unit scale or dimension out of range");
      }
      result = { scale, dimensions: nextDims, context: null };
    }
    return result;
  }

  factor(): ParsedUnit {
    let result: ParsedUnit;
    if (this.peek() === "(") {
      this.depth += 1;
      if (this.depth > 4) {
        throw new UnitParseError("Unit nesting depth exceeded");
      }
      this.take();
      try {
        result = this.expression();
        if (this.take() !== ")") {
          throw new UnitParseError("Unbalanced unit parentheses");
        }
      } finally {
        this.depth -= 1;
      }
    } else {
      const sym = this.take();
      const found = ATOMS[sym];
      if (!found) {
        throw new UnitParseError(`Unsupported unit symbol: ${sym}`);
      }
      result = found;
    }
    if (this.peek() === "^") {
      this.take();
      if (result.context !== null) {
        throw new UnitParseError("Contextual units cannot have exponents");
      }
      let sign = 1;
      if (this.peek() === "+" || this.peek() === "-") {
        sign = this.take() === "-" ? -1 : 1;
      }
      const rawExp = this.take();
      if (!/^\d{1,2}$/.test(rawExp)) {
        throw new UnitParseError("Invalid unit exponent");
      }
      const exponent = sign * Number(rawExp);
      if (Math.abs(exponent) > 12) {
        throw new UnitParseError("Unit exponent out of range");
      }
      const scale = Math.pow(result.scale, exponent);
      const nextDims = result.dimensions.map(
        (p) => p * exponent,
      ) as unknown as ParsedUnit["dimensions"];
      if (!Number.isFinite(scale) || nextDims.some((p) => Math.abs(p) > 24)) {
        throw new UnitParseError("Unit exponent overflow");
      }
      result = { scale, dimensions: nextDims, context: null };
    }
    return result;
  }
}

export function parseUnit(value?: string | null): ParsedUnit {
  if (!value || !value.trim()) {
    return { scale: 1, dimensions: ZERO_DIMS, context: null };
  }
  const parser = new UnitParser(value);
  const result = parser.expression();
  if (parser.peek() !== undefined) {
    throw new UnitParseError("Unexpected token in unit expression");
  }
  if (
    result.context === null &&
    result.dimensions[2] === -1 &&
    result.dimensions.every((d, idx) => (idx === 2 ? d === -1 : d === 0)) &&
    parser.tokens.includes("rad")
  ) {
    return { ...result, context: "angular-frequency" };
  }
  return result;
}

export function unitsCompatible(a: ParsedUnit, b: ParsedUnit): boolean {
  return (
    a.context === b.context &&
    a.dimensions.every((dim, index) => dim === b.dimensions[index])
  );
}
