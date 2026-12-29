import { afterEach, describe, expect, it, vi } from "vitest";
import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
} from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { api } from "../api";
import type { CourseSummary, NotebookPage } from "../types";
import { NotebookView } from "./NotebookView";

afterEach(() => {
  vi.useRealTimers();
  vi.restoreAllMocks();
});

const course: CourseSummary = {
  id: "cell-biology",
  title: "Foundations of Cell Biology",
  description: "A partial course.",
  domain: "Life sciences",
  level: "Year 1",
  maturity: "partial",
  version: "0.1.0",
  lesson_count: 1,
  limitations: [],
};

const page: NotebookPage = {
  items: [
    {
      course_id: course.id,
      course_title: course.title,
      lesson_id: "lesson-one",
      lesson_title: "Membranes and transport",
      body: "Use the matched vehicle control.\n<script>kept as plain text</script>",
      updated_at: "2026-10-11T12:00:00Z",
    },
  ],
  total: 1,
  offset: 0,
  limit: 50,
};

describe("cross-course notebook", () => {
  it("shows saved note text with a link back to its lesson and filters by search", async () => {
    const user = userEvent.setup();
    const request = vi.spyOn(api, "notebook").mockResolvedValue(page);
    render(
      <NotebookView hasSession courses={[course]} needsVersionReview={false} />,
    );

    expect(
      await screen.findByRole("link", { name: "Membranes and transport" }),
    ).toHaveAttribute("href", "#/course/cell-biology/lesson/lesson-one");
    // Keep the newline: the default normalizer would collapse it before matching.
    expect(
      screen.getByText(page.items[0].body, { normalizer: (text) => text }),
    ).toBeInTheDocument();
    expect(document.querySelector(".notebook-body script")).toBeNull();
    expect(screen.getByText("1 saved note")).toBeInTheDocument();

    await user.type(
      screen.getByRole("searchbox", { name: "Search saved note text" }),
      "vehicle",
    );
    await waitFor(() =>
      expect(request).toHaveBeenLastCalledWith("vehicle", undefined, 0, {
        signal: expect.any(AbortSignal),
      }),
    );
  });

  it("recovers from an empty course filter and clears both filters together", async () => {
    const user = userEvent.setup();
    const request = vi
      .spyOn(api, "notebook")
      .mockImplementation(async (query, courseId) =>
        query.trim() || courseId ? { ...page, items: [], total: 0 } : page,
      );
    render(
      <NotebookView hasSession courses={[course]} needsVersionReview={false} />,
    );
    await screen.findByText("1 saved note");
    const courseFilter = screen.getByRole("combobox", { name: "Course" });
    const search = screen.getByRole("searchbox");
    await user.selectOptions(courseFilter, course.id);
    expect(
      await screen.findByText(/No notes match the current filters/),
    ).toBeInTheDocument();
    await user.type(search, "missing");
    await waitFor(() =>
      expect(request).toHaveBeenLastCalledWith("missing", course.id, 0, {
        signal: expect.any(AbortSignal),
      }),
    );
    await user.click(screen.getByRole("button", { name: "Clear filters" }));
    expect(search).toHaveFocus();
    expect(await screen.findByText("1 saved note")).toBeInTheDocument();
    expect(search).toHaveValue("");
    expect(courseFilter).toHaveValue("");
    expect(request).toHaveBeenLastCalledWith("", undefined, 0, {
      signal: expect.any(AbortSignal),
    });
    expect(screen.queryByRole("button", { name: "Clear filters" })).toBeNull();
  });

  it("treats a whitespace-only search as unfiltered and offers no clear button", async () => {
    const user = userEvent.setup();
    const request = vi.spyOn(api, "notebook").mockResolvedValue(page);
    render(
      <NotebookView hasSession courses={[course]} needsVersionReview={false} />,
    );
    await screen.findByText("1 saved note");
    const search = screen.getByRole("searchbox");
    await user.type(search, "   ");
    await waitFor(() =>
      expect(request).toHaveBeenLastCalledWith("   ", undefined, 0, {
        signal: expect.any(AbortSignal),
      }),
    );
    expect(screen.getByText("1 saved note")).toBeInTheDocument();
    expect(screen.queryByText(/No notes match/)).toBeNull();
    expect(screen.queryByRole("button", { name: "Clear filters" })).toBeNull();
  });

  it("asks public readers to start a private session without requesting notes", () => {
    const request = vi.spyOn(api, "notebook");
    render(
      <NotebookView
        hasSession={false}
        courses={[]}
        needsVersionReview={false}
      />,
    );
    expect(
      screen.getByRole("link", { name: "Start a guest session or sign in" }),
    ).toHaveAttribute("href", "#/account");
    expect(request).not.toHaveBeenCalled();
  });

  it("returns to the last available page when notes disappear during pagination", async () => {
    const user = userEvent.setup();
    const firstPage = {
      ...page,
      items: Array.from({ length: page.limit }, (_, index) => ({
        ...page.items[0],
        lesson_id: `note-${index + 1}`,
        lesson_title: `Lesson ${index + 1}`,
      })),
    };
    const request = vi
      .spyOn(api, "notebook")
      .mockResolvedValueOnce({ ...firstPage, total: 51 })
      .mockResolvedValueOnce({ ...page, items: [], total: 50, offset: 50 })
      .mockResolvedValueOnce({ ...firstPage, total: 50 });
    render(
      <NotebookView hasSession courses={[course]} needsVersionReview={false} />,
    );

    await user.click(await screen.findByRole("button", { name: "More notes" }));

    expect(await screen.findByText("50 saved notes")).toBeInTheDocument();
    expect(screen.getByRole("link", { name: "Lesson 50" })).toBeInTheDocument();
    expect(request.mock.calls).toEqual([
      ["", undefined, 0, { signal: expect.any(AbortSignal) }],
      ["", undefined, 50, { signal: expect.any(AbortSignal) }],
      ["", undefined, 0, { signal: expect.any(AbortSignal) }],
    ]);
  });

  it("downloads visible notes as UTF-8 Markdown with filter metadata and announces status", async () => {
    const user = userEvent.setup();
    const createObjectURL = vi.fn().mockReturnValue("blob:mock-notes");
    const revokeObjectURL = vi.fn();
    const originalCreateObjectURL = URL.createObjectURL;
    const originalRevokeObjectURL = URL.revokeObjectURL;
    URL.createObjectURL = createObjectURL;
    URL.revokeObjectURL = revokeObjectURL;
    const anchorClick = vi
      .spyOn(HTMLAnchorElement.prototype, "click")
      .mockImplementation(() => {});

    let capturedDownload = "";
    const originalAppend = document.body.append.bind(document.body);
    vi.spyOn(document.body, "append").mockImplementation((...nodes) => {
      for (const node of nodes) {
        if (node instanceof HTMLAnchorElement) {
          capturedDownload = node.download;
        }
      }
      return originalAppend(...nodes);
    });

    try {
      vi.spyOn(api, "notebook").mockResolvedValue(page);
      render(
        <NotebookView
          hasSession
          courses={[course]}
          needsVersionReview={false}
        />,
      );
      await screen.findByText("1 saved note");

      await user.selectOptions(
        screen.getByRole("combobox", { name: "Course" }),
        course.id,
      );
      await user.type(
        screen.getByRole("searchbox", { name: "Search saved note text" }),
        "vehicle",
      );
      await screen.findByText("1 matching note");

      const downloadBtn = screen.getByRole("button", {
        name: "Download notes (.md)",
      });
      const actionsBox = downloadBtn.closest(
        ".notebook-actions",
      ) as HTMLElement;
      expect(downloadBtn).toHaveAttribute("type", "button");

      vi.useFakeTimers();
      act(() => {
        fireEvent.click(downloadBtn);
      });

      expect(createObjectURL).toHaveBeenCalledTimes(1);
      expect(anchorClick).toHaveBeenCalledTimes(1);
      expect(revokeObjectURL).not.toHaveBeenCalled();
      expect(capturedDownload).toBe("uni-stem-study-notes.md");

      const status = actionsBox.querySelector(".copy-status") as HTMLElement;
      expect(status).toHaveAttribute("aria-live", "polite");
      expect(status).toHaveAttribute("aria-atomic", "true");
      expect(status.querySelector('[role="status"], [aria-live]')).toBeNull();
      expect(status.textContent).toBe("Downloaded 1 note as Markdown.");

      // Repeat click appends \u00A0 so screen readers re-announce
      act(() => {
        fireEvent.click(downloadBtn);
      });
      expect(status.textContent).toBe("Downloaded 1 note as Markdown.\u00A0");

      act(() => {
        vi.advanceTimersByTime(10_000);
      });
      expect(revokeObjectURL).toHaveBeenCalledWith("blob:mock-notes");
      vi.useRealTimers();

      const blob = createObjectURL.mock.calls[0][0] as Blob;
      expect(blob).toBeInstanceOf(Blob);
      expect(blob.type).toContain("text/markdown");
      const text = await new Promise<string>((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(String(reader.result));
        reader.onerror = () => reject(reader.error);
        reader.readAsText(blob);
      });
      expect(text).toContain("# uniStemCourseSimulators — Private Study Notes");
      expect(text).toContain("search “vehicle”");
      expect(text).toContain(`course “${course.title}”`);
      expect(text).toContain(course.title);
      expect(text).toContain("Membranes and transport");
      expect(text).toContain("2026-10-11T12:00:00Z");
      expect(text).toContain("Use the matched vehicle control.");
    } finally {
      vi.useRealTimers();
      URL.createObjectURL = originalCreateObjectURL;
      URL.revokeObjectURL = originalRevokeObjectURL;
    }
  });

  it("hides the Markdown download button when there are no visible notes", async () => {
    vi.spyOn(api, "notebook").mockResolvedValue({
      ...page,
      items: [],
      total: 0,
    });
    render(
      <NotebookView hasSession courses={[course]} needsVersionReview={false} />,
    );
    await screen.findByText("0 saved notes");
    expect(
      screen.queryByRole("button", { name: "Download notes (.md)" }),
    ).toBeNull();
  });

  it("reports failed download status when URL.createObjectURL throws during notes Markdown download", async () => {
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});
    const originalCreateObjectURL = URL.createObjectURL;
    URL.createObjectURL = vi.fn(() => {
      throw new Error("Blob URL creation blocked");
    });

    try {
      vi.spyOn(api, "notebook").mockResolvedValue(page);
      render(
        <NotebookView
          hasSession
          courses={[course]}
          needsVersionReview={false}
        />,
      );
      await screen.findByText("1 saved note");

      const downloadBtn = screen.getByRole("button", {
        name: "Download notes (.md)",
      });
      const actionsBox = downloadBtn.closest(
        ".notebook-actions",
      ) as HTMLElement;

      fireEvent.click(downloadBtn);

      const status = actionsBox.querySelector(".copy-status") as HTMLElement;
      expect(status).toHaveAttribute("data-state", "failed");
      expect(status.textContent).toBe("Download failed");
      expect(warnSpy).toHaveBeenCalledWith(
        "Study notes Markdown download failed (uni-stem-study-notes.md)",
        "Error",
      );
    } finally {
      URL.createObjectURL = originalCreateObjectURL;
    }
  });

  it("clarifies Download visible notes when paginated, restores focus after pagination, and aborts superseded requests", async () => {
    const user = userEvent.setup();
    const firstPage = {
      ...page,
      items: Array.from({ length: page.limit }, (_, index) => ({
        ...page.items[0],
        lesson_id: `note-${index + 1}`,
        lesson_title: `Lesson ${index + 1}`,
      })),
      total: 65,
      offset: 0,
    };
    const secondPage = {
      ...page,
      items: Array.from({ length: 15 }, (_, index) => ({
        ...page.items[0],
        lesson_id: `note-${index + 51}`,
        lesson_title: `Lesson ${index + 51}`,
      })),
      total: 65,
      offset: 50,
    };
    const signals: AbortSignal[] = [];
    vi.spyOn(api, "notebook").mockImplementation(
      async (_q, _cid, offset, options) => {
        if (options?.signal) signals.push(options.signal);
        return offset === 50 ? secondPage : firstPage;
      },
    );

    render(
      <NotebookView hasSession courses={[course]} needsVersionReview={false} />,
    );
    expect(
      await screen.findByRole("button", {
        name: "Download visible notes (.md)",
      }),
    ).toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: "More notes" }));
    const countHeading = await screen.findByText("65 saved notes");
    await waitFor(() => expect(countHeading).toHaveFocus());
    expect(signals.length).toBeGreaterThanOrEqual(2);
    expect(signals[0].aborted).toBe(true);
  });
});
