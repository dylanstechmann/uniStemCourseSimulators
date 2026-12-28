import { describe, expect, it } from "vitest";
import {
  DEFAULT_FLASHCARD_LIMITATIONS,
  escapeTsvField,
  formatCardsAsAnkiTsv,
  formatCardsAsJson,
  sanitizeSpreadsheetCell,
  type ExportableFlashcard,
} from "./flashcardExport";

function makeCard(
  overrides: Partial<ExportableFlashcard> = {},
): ExportableFlashcard {
  return {
    card_id: "cb-card-1",
    course_id: "cell-biology",
    course_title: "Foundations of Cell and Molecular Biology",
    lesson_id: "cell-biology-1",
    lesson_title: "What counts as evidence",
    front: "What distinguishes a positive control from a negative control?",
    back: "A positive control verifies assay sensitivity; a negative control checks baseline noise.",
    learning_objective_ids: ["cb-lo-1", "CB LO/2"],
    bucket: "due",
    schedule: null,
    ...overrides,
  };
}

describe("sanitizeSpreadsheetCell (Review Focus #1)", () => {
  it("neutralizes spreadsheet formula-injection prefixes", () => {
    expect(sanitizeSpreadsheetCell("=CMD|' /C calc'!A0")).toBe(
      "'=CMD|' /C calc'!A0",
    );
    expect(sanitizeSpreadsheetCell("+1+1")).toBe("'+1+1");
    expect(sanitizeSpreadsheetCell("-@SUM(A1:A5)")).toBe("'-@SUM(A1:A5)");
    expect(sanitizeSpreadsheetCell("@evil")).toBe("'@evil");
    expect(sanitizeSpreadsheetCell("\t=HYPERLINK()")).toBe("'\t=HYPERLINK()");
    expect(sanitizeSpreadsheetCell("\r=1+1")).toBe("'\r=1+1");
    expect(sanitizeSpreadsheetCell("  =SUM(A1)")).toBe("'  =SUM(A1)");
    expect(sanitizeSpreadsheetCell("-$A$1")).toBe("'-$A$1");
  });

  it("preserves valid signed numbers, scientific notation, and KaTeX math strings", () => {
    expect(sanitizeSpreadsheetCell("-2.98e-8")).toBe("-2.98e-8");
    expect(sanitizeSpreadsheetCell("+3.14E+2")).toBe("+3.14E+2");
    expect(sanitizeSpreadsheetCell("-42")).toBe("-42");
    expect(sanitizeSpreadsheetCell("-$E=mc^2$")).toBe("-$E=mc^2$");
    expect(sanitizeSpreadsheetCell("$E=mc^2$")).toBe("$E=mc^2$");
    expect(
      sanitizeSpreadsheetCell("$$\\Delta G = \\Delta H - T\\Delta S$$"),
    ).toBe("$$\\Delta G = \\Delta H - T\\Delta S$$");
    expect(sanitizeSpreadsheetCell("$\\Delta G < 0$ is spontaneous")).toBe(
      "$\\Delta G < 0$ is spontaneous",
    );
    expect(sanitizeSpreadsheetCell("")).toBe("");
  });
});

describe("escapeTsvField", () => {
  it("normalizes CRLF/CR, replaces embedded tabs with spaces and newlines with <br> after formula sanitization", () => {
    expect(escapeTsvField("Line 1\r\nLine 2\rLine 3\nLine 4")).toBe(
      "Line 1<br>Line 2<br>Line 3<br>Line 4",
    );
    expect(escapeTsvField("Column A\tColumn B")).toBe("Column A Column B");
    expect(escapeTsvField("\t=CMD\tpayload\nnext")).toBe(
      "' =CMD payload<br>next",
    );
    expect(escapeTsvField("\r\n=1+1")).toBe("'<br>=1+1");
    expect(escapeTsvField("-2.98e-8")).toBe("-2.98e-8");
    expect(escapeTsvField("-$E=mc^2$")).toBe("-$E=mc^2$");
  });
});

describe("formatCardsAsAnkiTsv", () => {
  it("emits Anki header comments, limitations disclaimer, strictly 3-column rows, and slugified tags", () => {
    const cards: ExportableFlashcard[] = [
      makeCard({
        front: "Compute $\\Delta G$\tfor $-2.98e-8$?",
        back: "Line one\r\nLine two\n=CMD|' /C calc'!A0",
      }),
      makeCard({
        card_id: "cb-card-2",
        front: "=CMD",
        back: "-2.98e-8",
        learning_objective_ids: ["cell-biology", "LO.3: Kinetics"],
      }),
      makeCard({
        card_id: "cb-card-3",
        front: "-$E=mc^2$",
        back: "+1+1",
        learning_objective_ids: [],
      }),
    ];

    const tsv = formatCardsAsAnkiTsv(cards, {
      scope_label: "Cell Biology",
    });

    const lines = tsv.trimEnd().split("\n");
    expect(lines[0]).toBe("#separator:tab");
    expect(lines[1]).toBe("#html:true");
    expect(lines[2]).toBe("#tags column:3");
    expect(lines[3]).toBe("#notetype:Basic");
    expect(lines[4]).toBe("#source: uniStemCourseSimulators — Cell Biology");
    expect(lines[5]).toBe(`#limitations: ${DEFAULT_FLASHCARD_LIMITATIONS}`);
    expect(lines[5]).toMatch(/synthetic/i);
    expect(lines[5]).toMatch(/unreviewed/i);
    expect(lines[5]).toMatch(/formative-only/i);

    const dataRows = lines.slice(6);
    expect(dataRows).toHaveLength(3);

    for (const row of dataRows) {
      expect(row.split("\t")).toHaveLength(3);
    }

    expect(dataRows[0]).toBe(
      "Compute $\\Delta G$ for $-2.98e-8$?\tLine one<br>Line two<br>=CMD|' /C calc'!A0\tcell-biology cell-biology-1 cb-lo-1 cb-lo-2",
    );
    expect(dataRows[1]).toBe(
      "'=CMD\t-2.98e-8\tcell-biology cell-biology-1 lo-3-kinetics",
    );
    expect(dataRows[2]).toBe("-$E=mc^2$\t'+1+1\tcell-biology cell-biology-1");
  });

  it("keeps multiline source and limitations single-line in TSV header comments", () => {
    const tsv = formatCardsAsAnkiTsv([makeCard()], {
      scope_label: "Scope\nInjected",
      limitations: "Line A\r\nLine B\tTab",
    });
    const lines = tsv.trimEnd().split("\n");
    expect(lines).toHaveLength(7);
    expect(lines[4]).toBe("#source: uniStemCourseSimulators — Scope Injected");
    expect(lines[5]).toBe("#limitations: Line A Line B Tab");
  });
});

describe("formatCardsAsJson", () => {
  it("outputs schema-versioned UTF-8 JSON with scope_label, limitations, card_count, and cards", () => {
    const card = makeCard({ front: "Front $E=mc^2$", back: "-2.98e-8" });
    const raw = formatCardsAsJson([card], {
      scope_label: "Daily review (all enrolled courses)",
      exported_at: "2026-12-28T05:00:00.000Z",
    });

    const parsed = JSON.parse(raw) as {
      schema_version: string;
      exported_at: string;
      scope_label: string;
      limitations: string;
      card_count: number;
      cards: ExportableFlashcard[];
    };

    expect(parsed.schema_version).toBe("flashcard-export-v1");
    expect(parsed.exported_at).toBe("2026-12-28T05:00:00.000Z");
    expect(parsed.scope_label).toBe("Daily review (all enrolled courses)");
    expect(parsed.limitations).toBe(DEFAULT_FLASHCARD_LIMITATIONS);
    expect(parsed.card_count).toBe(1);
    expect(parsed.cards).toEqual([card]);
  });
});
