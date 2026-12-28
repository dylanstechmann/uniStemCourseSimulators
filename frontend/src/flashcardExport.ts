import { downloadTextFile } from "./downloadFile";
import type { CardSchedule } from "./types";

export const DEFAULT_FLASHCARD_LIMITATIONS =
  "Synthetic prototype flashcards (unreviewed, formative-only self-study material; ratings schedule timing and are not accredited coursework, mastery evidence, or a grade).";

export interface ExportableFlashcard {
  card_id: string;
  course_id: string;
  course_title?: string;
  lesson_id: string;
  lesson_title: string;
  front: string;
  back: string;
  learning_objective_ids: string[];
  bucket?: "due" | "new" | "upcoming";
  schedule?: CardSchedule | null;
}

export interface FlashcardExportMeta {
  scope_label: string;
  exported_at?: string;
  limitations?: string;
  source?: string;
}

export interface FlashcardJsonExport {
  schema_version: "flashcard-export-v1";
  exported_at: string;
  scope_label: string;
  limitations: string;
  card_count: number;
  cards: ExportableFlashcard[];
}

const SIGNED_NUMBER_RE = /^[+-]?\d+(?:\.\d+)?(?:[eE][+-]?\d+)?$/;
const SIGNED_KATEX_RE = /^[+-]?(?:\$(?!\$)[^$\r\n]+\$|\$\$[^$\r\n]+\$\$)$/;
const FORMULA_TRIGGER_CHARS = new Set(["=", "+", "-", "@"]);

export function sanitizeSpreadsheetCell(value: string): string {
  if (!value) return value;
  const first = value[0];
  if (first === "\t" || first === "\r") {
    return `'${value}`;
  }

  const trimmed = value.trim();
  if (!trimmed) return value;

  if (SIGNED_NUMBER_RE.test(trimmed) || SIGNED_KATEX_RE.test(trimmed)) {
    return value;
  }

  if (trimmed.startsWith("$") && !FORMULA_TRIGGER_CHARS.has(first)) {
    return value;
  }

  const trimmedFirst = trimmed[0];
  if (
    FORMULA_TRIGGER_CHARS.has(first) ||
    FORMULA_TRIGGER_CHARS.has(trimmedFirst)
  ) {
    return `'${value}`;
  }

  return value;
}

export function escapeTsvField(value: string): string {
  return sanitizeSpreadsheetCell(value)
    .replace(/\r\n?/g, "\n")
    .replace(/\t/g, " ")
    .replace(/\n/g, "<br>");
}

function slugifyTag(raw: string): string {
  return raw
    .trim()
    .toLowerCase()
    .replace(/[^a-z0-9_-]+/g, "-")
    .replace(/^-+|-+$/g, "");
}

function formatCardTags(card: ExportableFlashcard): string {
  const seen = new Set<string>();
  const tags: string[] = [];
  for (const raw of [
    card.course_id,
    card.lesson_id,
    ...card.learning_objective_ids,
  ]) {
    const slug = slugifyTag(raw);
    if (slug && !seen.has(slug)) {
      seen.add(slug);
      tags.push(slug);
    }
  }
  return escapeTsvField(tags.join(" "));
}

function sanitizeHeaderComment(raw: string): string {
  return raw.replace(/[\r\n\t]+/g, " ").trim();
}

function resolveLimitations(limitations?: string): string {
  const custom = limitations?.trim();
  return custom || DEFAULT_FLASHCARD_LIMITATIONS;
}

export function buildFlashcardExportLimitations(
  queueLimitations?: string,
): string {
  const extra = queueLimitations?.trim();
  if (!extra) return DEFAULT_FLASHCARD_LIMITATIONS;
  return `${DEFAULT_FLASHCARD_LIMITATIONS} ${extra}`;
}

export function formatCardsAsAnkiTsv(
  cards: ExportableFlashcard[],
  meta: FlashcardExportMeta,
): string {
  const sourceText = sanitizeHeaderComment(
    meta.source?.trim() || `uniStemCourseSimulators — ${meta.scope_label}`,
  );
  const limitationsText = sanitizeHeaderComment(
    resolveLimitations(meta.limitations),
  );

  const lines: string[] = [
    "#separator:tab",
    "#html:true",
    "#tags column:3",
    "#notetype:Basic",
    `#source: ${sourceText}`,
    `#limitations: ${limitationsText}`,
  ];

  for (const card of cards) {
    lines.push(
      `${escapeTsvField(card.front)}\t${escapeTsvField(card.back)}\t${formatCardTags(card)}`,
    );
  }

  return `${lines.join("\n")}\n`;
}

export function formatCardsAsJson(
  cards: ExportableFlashcard[],
  meta: FlashcardExportMeta,
): string {
  const payload: FlashcardJsonExport = {
    schema_version: "flashcard-export-v1",
    exported_at: meta.exported_at ?? new Date().toISOString(),
    scope_label: meta.scope_label,
    limitations: resolveLimitations(meta.limitations),
    card_count: cards.length,
    cards: cards.map((card) => ({
      card_id: card.card_id,
      course_id: card.course_id,
      ...(card.course_title !== undefined
        ? { course_title: card.course_title }
        : {}),
      lesson_id: card.lesson_id,
      lesson_title: card.lesson_title,
      front: card.front,
      back: card.back,
      learning_objective_ids: [...card.learning_objective_ids],
      ...(card.bucket !== undefined ? { bucket: card.bucket } : {}),
      ...(card.schedule !== undefined ? { schedule: card.schedule } : {}),
    })),
  };

  return `${JSON.stringify(payload, null, 2)}\n`;
}

function sanitizeFilenameBase(raw: string, fallback: string): string {
  return (
    raw
      .trim()
      .toLowerCase()
      .replace(/[^a-z0-9._-]+/g, "-")
      .replace(/^-+|-+$/g, "") || fallback
  );
}

export function downloadFlashcardsTsv(
  filenameBase: string,
  cards: ExportableFlashcard[],
  meta: FlashcardExportMeta,
): boolean {
  const safeBase = sanitizeFilenameBase(filenameBase, "flashcards");
  const content = formatCardsAsAnkiTsv(cards, meta);
  return downloadTextFile(
    `${safeBase}-flashcards.tsv`,
    content,
    "text/tab-separated-values;charset=utf-8",
    "Flashcard Anki TSV export failed",
  );
}

export function downloadFlashcardsJson(
  filenameBase: string,
  cards: ExportableFlashcard[],
  meta: FlashcardExportMeta,
): boolean {
  const safeBase = sanitizeFilenameBase(filenameBase, "flashcards");
  const content = formatCardsAsJson(cards, meta);
  return downloadTextFile(
    `${safeBase}-flashcards.json`,
    content,
    "application/json;charset=utf-8",
    "Flashcard JSON export failed",
  );
}
