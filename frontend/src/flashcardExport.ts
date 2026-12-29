import { downloadTextFile } from "./downloadFile";
import { sanitizeSpreadsheetCell } from "./spreadsheetSanitize";
import type { CardSchedule } from "./types";

const LEADING_ANKI_DIRECTIVE_RE = /^([\s\u0085\uFEFF]*)#/;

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

function escapeHtmlForAnki(value: string): string {
  return value
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;");
}

export function escapeTsvField(
  value: string,
  options?: { isFirstColumn?: boolean },
): string {
  const normalized = sanitizeSpreadsheetCell(value, {
    allowSignedNumber: true,
    allowSignedKatex: true,
  })
    .replace(/\r\n?/g, "\n")
    .replace(/\t/g, " ");
  const htmlSafe = escapeHtmlForAnki(normalized).replace(/\n/g, "<br>");
  if (options?.isFirstColumn) {
    return htmlSafe.replace(LEADING_ANKI_DIRECTIVE_RE, "$1&#35;");
  }
  return htmlSafe;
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
    const row = `${escapeTsvField(card.front, { isFirstColumn: true })}\t${escapeTsvField(card.back)}\t${formatCardTags(card)}`;
    lines.push(row.replace(LEADING_ANKI_DIRECTIVE_RE, "$1&#35;"));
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
