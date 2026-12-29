import { Suspense, useMemo } from "react";
import Markdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";
import { LazyMathMarkdown as MathMarkdown } from "./LazyMathMarkdown";

const CODE = /(```[\s\S]*?```|`[^`\n]*`)/g;
const MATH = /\$|\\\(|\\\[/;

export const markdownComponents: Components = {
  pre: ({ children, ...props }) => (
    <pre {...props} tabIndex={0}>
      {children}
    </pre>
  ),
  span: ({ className, children, ...props }) => {
    const isDisplayMath =
      typeof className === "string" &&
      className.split(/\s+/).includes("katex-display");
    return (
      <span
        {...props}
        className={className}
        tabIndex={isDisplayMath ? 0 : props.tabIndex}
      >
        {children}
      </span>
    );
  },
  table: ({ children, ...props }) => (
    <div
      className="table-scroll"
      role="region"
      aria-label="Data table"
      tabIndex={0}
    >
      <table {...props}>{children}</table>
    </div>
  ),
  th: ({ children, ...props }) => (
    <th scope="col" {...props}>
      {children}
    </th>
  ),
  td: ({ node, children, ...props }) =>
    node?.position?.start.column === 3 || node?.position?.start.column === 1 ? (
      <th scope="row" {...props}>
        {children}
      </th>
    ) : (
      <td {...props}>{children}</td>
    ),
};

/**
 * Rewrites the LaTeX delimiters used in course readings—\( \) for inline math, \[ \] on their own
 * lines for display math, and standalone single-line $$...$$ display equations—into the dollar
 * forms that remark-math parses as inline or display math. Code spans and blocks are left
 * untouched, so math delimiters in example programs stay literal.
 */
export function normalizeMathDelimiters(markdown: string): string {
  return markdown
    .split(CODE)
    .map((part, index) =>
      index % 2 === 1
        ? part
        : part
            .replace(
              /^([ \t]*)\\\[([\s\S]*?)\\\][ \t]*$/gm,
              (_match, indent: string, body: string) =>
                `${indent}$$\n${indent}${body.trim()}\n${indent}$$`,
            )
            .replace(
              /^([ \t]*)\$\$([^\n$]+?)\$\$[ \t]*$/gm,
              (match, indent: string, body: string, offset: number) => {
                if (offset === 0 && index > 0) return match;
                const trimmed = body.trim();
                if (!trimmed) return match;
                return `${indent}$$\n${indent}${trimmed}\n${indent}$$`;
              },
            )
            .replace(
              /\\\(([\s\S]*?)\\\)/g,
              (_match, body: string) => `$${body}$`,
            ),
    )
    .join("");
}

/** True when prose outside code contains math delimiters, so the KaTeX chunk is worth loading. */
export function containsMath(markdown: string): boolean {
  return markdown
    .split(CODE)
    .some((part, index) => index % 2 === 0 && MATH.test(part));
}

function stripInlineMarkdown(raw: string): string {
  return raw
    .replace(/!\[([^\]]*)\]\([^)]*\)/g, "$1")
    .replace(/\[([^\]]+)\]\([^)]*\)/g, "$1")
    .replace(/`([^`]*)`/g, "$1")
    .replace(/(\*\*|__)(.*?)\1/g, "$2")
    .replace(/\*([^*]+)\*/g, "$1")
    .replace(/(^|[\s(])_([^_]+)_(?=[\s).,;:!?]|$)/g, "$1$2")
    .replace(/~~([^~]+)~~/g, "$1")
    .replace(/\\([\\`*_{}[\]()#+\-.!])/g, "$1")
    .trim();
}

function slugifyHeading(text: string): string {
  const slug = text
    .toLowerCase()
    .normalize("NFKD")
    .replace(/[\u0300-\u036f]/g, "")
    .replace(/[^a-z0-9]+/g, "-")
    .replace(/^-+|-+$/g, "");
  return slug || "section";
}

function extractHeadingEntries(
  markdown: string,
  prefix: string,
): { id: string; text: string; line: number }[] {
  const lines = markdown.split(/\r?\n/);
  const entries: { id: string; text: string; line: number }[] = [];
  const usedIds = new Set<string>();
  let fenceChar: "`" | "~" | null = null;
  let fenceLen = 0;

  for (let idx = 0; idx < lines.length; idx += 1) {
    const line = lines[idx];
    const fenceMatch = line.match(/^[ ]{0,3}(`{3,}|~{3,})/);
    if (fenceMatch) {
      const marker = fenceMatch[1];
      const char = marker[0] as "`" | "~";
      if (fenceChar === null) {
        fenceChar = char;
        fenceLen = marker.length;
        continue;
      }
      if (
        char === fenceChar &&
        marker.length >= fenceLen &&
        /^[ ]{0,3}(?:`{3,}|~{3,})[ \t]*$/.test(line)
      ) {
        fenceChar = null;
        fenceLen = 0;
        continue;
      }
    }
    if (fenceChar !== null) continue;

    const headingMatch = line.match(
      /^[ ]{0,3}##[ \t]+(.+?)(?:[ \t]+#+[ \t]*)?$/,
    );
    if (!headingMatch) continue;
    const text = stripInlineMarkdown(headingMatch[1]);
    if (!text) continue;

    const baseSlug = slugifyHeading(text);
    let id = `${prefix}-${baseSlug}`;
    let suffix = 2;
    while (usedIds.has(id)) {
      id = `${prefix}-${baseSlug}-${suffix}`;
      suffix += 1;
    }
    usedIds.add(id);
    entries.push({ id, text, line: idx + 1 });
  }

  return entries;
}

/**
 * Extracts level-2 (`## `) Markdown headings outside fenced code blocks with deterministic,
 * collision-safe slug IDs matching the `h2` renderer when `headingIdPrefix` is provided.
 */
export function extractLessonHeadings(
  markdown: string,
  prefix: string,
): { id: string; text: string }[] {
  return extractHeadingEntries(markdown, prefix).map(({ id, text }) => ({
    id,
    text,
  }));
}

type HeadingTag = "h1" | "h2" | "h3" | "h4" | "h5" | "h6";

function shiftedHeadingTag(baseLevel: number, offset: number): HeadingTag {
  const level = Math.min(6, Math.max(1, baseLevel + offset));
  return `h${level}` as HeadingTag;
}

function createMarkdownComponents(
  sourceMarkdown: string,
  renderedMarkdown: string,
  headingIdPrefix?: string,
  headingOffset = 0,
): Components {
  if (!headingIdPrefix && headingOffset === 0) {
    return markdownComponents;
  }
  const lineToId = new Map<number, string>();
  if (headingIdPrefix) {
    const sourceEntries = extractHeadingEntries(
      sourceMarkdown,
      headingIdPrefix,
    );
    const renderedEntries = extractHeadingEntries(
      renderedMarkdown,
      headingIdPrefix,
    );
    renderedEntries.forEach((entry, index) => {
      lineToId.set(entry.line, sourceEntries[index]?.id ?? entry.id);
    });
  }
  const headingOverrides: Partial<Components> = {};
  if (headingOffset !== 0) {
    const levels: [HeadingTag, number][] = [
      ["h1", 1],
      ["h2", 2],
      ["h3", 3],
      ["h4", 4],
      ["h5", 5],
      ["h6", 6],
    ];
    for (const [sourceTag, baseLevel] of levels) {
      const TargetTag = shiftedHeadingTag(baseLevel, headingOffset);
      headingOverrides[sourceTag] = ({ node, children, ...props }) => {
        const line =
          sourceTag === "h2" ? node?.position?.start.line : undefined;
        const id = line !== undefined ? lineToId.get(line) : undefined;
        return (
          <TargetTag
            {...props}
            id={id ?? props.id}
            tabIndex={id ? -1 : props.tabIndex}
          >
            {children}
          </TargetTag>
        );
      };
    }
  } else if (headingIdPrefix) {
    headingOverrides.h2 = ({ node, children, ...props }) => {
      const line = node?.position?.start.line;
      const id = line !== undefined ? lineToId.get(line) : undefined;
      return (
        <h2 {...props} id={id ?? props.id} tabIndex={id ? -1 : props.tabIndex}>
          {children}
        </h2>
      );
    };
  }
  return {
    ...markdownComponents,
    ...headingOverrides,
  };
}

function PlainMarkdown({
  children,
  components = markdownComponents,
}: {
  children: string;
  components?: Components;
}) {
  return (
    <Markdown skipHtml remarkPlugins={[remarkGfm]} components={components}>
      {children}
    </Markdown>
  );
}

export function MarkdownReader({
  children,
  headingIdPrefix,
  headingOffset,
  demoteHeadings = false,
}: {
  children: string;
  headingIdPrefix?: string;
  headingOffset?: number;
  demoteHeadings?: boolean;
}) {
  const effectiveOffset = headingOffset ?? (demoteHeadings ? 2 : 0);
  const hasMath = containsMath(children);
  const normalized = useMemo(
    () => (hasMath ? normalizeMathDelimiters(children) : children),
    [children, hasMath],
  );
  const plainComponents = useMemo(
    () =>
      createMarkdownComponents(
        children,
        children,
        headingIdPrefix,
        effectiveOffset,
      ),
    [children, headingIdPrefix, effectiveOffset],
  );
  const mathComponents = useMemo(
    () =>
      createMarkdownComponents(
        children,
        normalized,
        headingIdPrefix,
        effectiveOffset,
      ),
    [children, normalized, headingIdPrefix, effectiveOffset],
  );
  return (
    <div className="markdown">
      {hasMath ? (
        <Suspense
          fallback={
            <PlainMarkdown components={plainComponents}>
              {children}
            </PlainMarkdown>
          }
        >
          <MathMarkdown components={mathComponents}>{normalized}</MathMarkdown>
        </Suspense>
      ) : (
        <PlainMarkdown components={plainComponents}>{children}</PlainMarkdown>
      )}
    </div>
  );
}
