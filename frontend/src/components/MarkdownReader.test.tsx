import { act, render, screen, waitFor, within } from "@testing-library/react";
import { readFileSync } from "node:fs";
import { resolve } from "node:path";
import katex from "katex";
import { beforeAll, describe, expect, it, vi } from "vitest";
import {
  MarkdownReader,
  containsMath,
  extractLessonHeadings,
  normalizeMathDelimiters,
} from "./MarkdownReader";

describe("MarkdownReader content boundary", () => {
  beforeAll(async () => {
    await import("./MathMarkdown");
  }, 30_000);
  it("renders instructional Markdown without executing raw HTML or unsafe links", () => {
    const { container } = render(
      <MarkdownReader>
        {
          '## Experimental controls\n\nUse a [reference](https://example.edu).\n\n<script>window.stolen = true</script>\n\n<img src=x onerror="alert(1)">\n\n[unsafe](javascript:alert(1))'
        }
      </MarkdownReader>,
    );
    expect(
      screen.getByRole("heading", { name: "Experimental controls" }),
    ).toBeInTheDocument();
    expect(screen.getByRole("link", { name: "reference" })).toHaveAttribute(
      "href",
      "https://example.edu",
    );
    expect(container.querySelector("script")).toBeNull();
    expect(container.querySelector("[onerror]")).toBeNull();
    expect(container.querySelector('a[href^="javascript:"]')).toBeNull();
  });

  it("renders Markdown tables with header cells and escaped pipes", () => {
    render(
      <MarkdownReader>
        {
          "| Hypothesis | P(unaffected \\| genotype) |\n| --- | ---: |\n| D/d | 0.10 |\n| d/d | 1 |"
        }
      </MarkdownReader>,
    );
    const region = screen.getByRole("region", { name: "Data table" });
    expect(region).toHaveAttribute("tabindex", "0");
    const table = within(region).getByRole("table");
    expect(
      within(table)
        .getAllByRole("columnheader")
        .map((cell) => cell.textContent),
    ).toEqual(["Hypothesis", "P(unaffected | genotype)"]);
    expect(within(table).getAllByRole("row")).toHaveLength(3);
    expect(
      within(table)
        .getAllByRole("rowheader")
        .map((cell) => cell.textContent),
    ).toEqual(["D/d", "d/d"]);
    expect(
      within(table).getByRole("cell", { name: "0.10" }),
    ).toBeInTheDocument();
  });

  it("makes scrollable code blocks keyboard focusable", () => {
    const { container } = render(
      <MarkdownReader>
        {"```csv\ncondition,measurement\ncontrol,12\n```"}
      </MarkdownReader>,
    );
    expect(container.querySelector("pre")).toHaveAttribute("tabindex", "0");
  });

  it("renders inline and display LaTeX with KaTeX and keeps a MathML copy", async () => {
    const { container } = render(
      <MarkdownReader>
        {
          "Inline \\(K_m\\) and dollar $x^2$ forms.\n\n\\[\n\\frac{dC}{dt}=-kC\n\\]\n\nAfter."
        }
      </MarkdownReader>,
    );
    // Wait for the lazy math renderer, including its transitive imports, before checking the DOM.
    await act(() => vi.dynamicImportSettled());
    await waitFor(() =>
      expect(container.querySelectorAll(".katex")).toHaveLength(3),
    );
    const displayBlocks = container.querySelectorAll(".katex-display");
    expect(displayBlocks).toHaveLength(1);
    expect(displayBlocks[0]).toHaveAttribute("tabindex", "0");
    expect(container.querySelectorAll("math")).toHaveLength(3);
    // The TeX source survives only in the MathML annotation, not in the visible rendering.
    const visible = Array.from(container.querySelectorAll(".katex-html"))
      .map((node) => node.textContent)
      .join(" ");
    expect(visible).not.toContain("\\frac");
    expect(container.textContent).not.toContain("\\(");
    expect(container.querySelector(".katex-error")).toBeNull();
  });

  it("parses the Bioreactors critical-radius formula with single TeX slashes", () => {
    const markdown = readFileSync(
      resolve(
        process.cwd(),
        "../content/courses/bioreactors/modules/02-oxygen-transfer-and-consumption.md",
      ),
      "utf8",
    );
    const match = markdown.match(
      /R_\{\\mathrm\{crit\}\}\s*=\s*([^\n]+?),\s*$/m,
    );
    expect(match).not.toBeNull();
    const formula = match?.[1].trim();
    expect(formula).toBe(
      "\\sqrt{\\frac{6 D\\,(c_{\\mathrm{bulk}} - c_{\\mathrm{min}})}{\\text{uptake}}}",
    );
    const rendered = katex.renderToString(formula ?? "", {
      displayMode: true,
      throwOnError: true,
    });
    expect(rendered).toContain("katex");
    expect(rendered).not.toContain("katex-error");
  });

  it("leaves delimiters inside code untouched", () => {
    expect(
      normalizeMathDelimiters(
        "Use `print(\\(x\\))` and \\(y\\).\n\n```\n\\[ z \\]\n```",
      ),
    ).toBe("Use `print(\\(x\\))` and $y$.\n\n```\n\\[ z \\]\n```");
    expect(normalizeMathDelimiters("  \\[\n  a=b\n  \\]")).toBe(
      "  $$\n  a=b\n  $$",
    );
    expect(normalizeMathDelimiters("$$E = mc^2$$")).toBe("$$\nE = mc^2\n$$");
    expect(normalizeMathDelimiters("  $$E = mc^2$$  ")).toBe(
      "  $$\n  E = mc^2\n  $$",
    );
    expect(
      normalizeMathDelimiters(
        "Use `$$code$$` inline.\n\n```\n$$fenced$$\n```\n\n$$E = mc^2$$",
      ),
    ).toBe(
      "Use `$$code$$` inline.\n\n```\n$$fenced$$\n```\n\n$$\nE = mc^2\n$$",
    );
    expect(normalizeMathDelimiters("`code` $$not-standalone$$")).toBe(
      "`code` $$not-standalone$$",
    );
    expect(containsMath("Plain text with `$HOME` in code.")).toBe(false);
    expect(containsMath("Rate \\(k\\).")).toBe(true);
  });

  it("renders standalone single-line $$...$$ equations as focusable display blocks while keeping code literal", async () => {
    const { container } = render(
      <MarkdownReader>
        {
          "Energy relation:\n\n$$E = mc^2$$\n\nLiteral `$$code$$` inline.\n\n```\n$$fenced$$\n```"
        }
      </MarkdownReader>,
    );
    await act(() => vi.dynamicImportSettled());
    await waitFor(() =>
      expect(container.querySelectorAll(".katex-display")).toHaveLength(1),
    );
    const displayBlock = container.querySelector(".katex-display");
    expect(displayBlock).toHaveAttribute("tabindex", "0");
    expect(container.querySelectorAll("math")).toHaveLength(1);
    expect(container.querySelector(".katex-error")).toBeNull();
    const inlineCode = Array.from(container.querySelectorAll("p code")).map(
      (node) => node.textContent,
    );
    expect(inlineCode).toContain("$$code$$");
    expect(container.querySelector("pre")?.textContent).toContain("$$fenced$$");
  });

  it("extracts level-2 headings outside fenced code blocks with collision-safe IDs matching rendered h2 nodes", async () => {
    const markdown = [
      "## Experimental setup",
      "",
      "Intro with equation:",
      "",
      "$$E = mc^2$$",
      "",
      "```markdown",
      "## Not a heading inside backticks",
      "```",
      "",
      "~~~",
      "## Not a heading inside tildes",
      "~~~",
      "",
      "### Level 3 subheading ignored",
      "",
      "## Experimental setup",
      "",
      "## Using **bold** and `code`",
    ].join("\n");

    const headings = extractLessonHeadings(markdown, "lesson-1-h");
    expect(headings).toEqual([
      { id: "lesson-1-h-experimental-setup", text: "Experimental setup" },
      { id: "lesson-1-h-experimental-setup-2", text: "Experimental setup" },
      { id: "lesson-1-h-using-bold-and-code", text: "Using bold and code" },
    ]);

    const { container } = render(
      <MarkdownReader headingIdPrefix="lesson-1-h">{markdown}</MarkdownReader>,
    );
    await act(() => vi.dynamicImportSettled());
    await waitFor(() =>
      expect(container.querySelectorAll(".katex-display")).toHaveLength(1),
    );
    expect(container.querySelector(".katex-display")).toHaveAttribute(
      "tabindex",
      "0",
    );

    const renderedH2s = Array.from(container.querySelectorAll("h2"));
    expect(renderedH2s.map((node) => node.id)).toEqual(
      headings.map((h) => h.id),
    );
    for (const h2 of renderedH2s) {
      expect(h2).toHaveAttribute("tabindex", "-1");
    }
  });

  it("demotes Markdown headings by headingOffset and clamps at h6", () => {
    const markdown = [
      "# Course Title",
      "",
      "## Prerequisites",
      "",
      "##### Deep detail",
    ].join("\n");

    const { container, rerender } = render(
      <MarkdownReader headingOffset={2}>{markdown}</MarkdownReader>,
    );
    expect(container.querySelector("h1")).toBeNull();
    expect(container.querySelector("h2")).toBeNull();
    expect(
      screen.getByRole("heading", { name: "Course Title", level: 3 }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Prerequisites", level: 4 }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Deep detail", level: 6 }),
    ).toBeInTheDocument();

    rerender(<MarkdownReader>{markdown}</MarkdownReader>);
    expect(
      screen.getByRole("heading", { name: "Course Title", level: 1 }),
    ).toBeInTheDocument();
    expect(
      screen.getByRole("heading", { name: "Prerequisites", level: 2 }),
    ).toBeInTheDocument();
  });
});
