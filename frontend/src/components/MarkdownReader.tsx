import { lazy, Suspense } from "react";
import Markdown, { type Components } from "react-markdown";
import remarkGfm from "remark-gfm";

const MathMarkdown = lazy(() => import("./MathMarkdown"));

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

function PlainMarkdown({ children }: { children: string }) {
  return (
    <Markdown
      skipHtml
      remarkPlugins={[remarkGfm]}
      components={markdownComponents}
    >
      {children}
    </Markdown>
  );
}

export function MarkdownReader({ children }: { children: string }) {
  return (
    <div className="markdown">
      {containsMath(children) ? (
        <Suspense fallback={<PlainMarkdown>{children}</PlainMarkdown>}>
          <MathMarkdown>{normalizeMathDelimiters(children)}</MathMarkdown>
        </Suspense>
      ) : (
        <PlainMarkdown>{children}</PlainMarkdown>
      )}
    </div>
  );
}
