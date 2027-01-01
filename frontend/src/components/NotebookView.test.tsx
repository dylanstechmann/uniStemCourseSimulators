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

    const { container } = render(
      <NotebookView hasSession courses={[course]} needsVersionReview={false} />,
    );
    const liveRegion = container.querySelector(
      '.notebook-toolbar [aria-live="polite"]',
    ) as HTMLElement;
    expect(liveRegion).not.toBeNull();
    expect(
      await screen.findByRole("button", {
        name: "Download visible notes (.md)",
      }),
    ).toBeInTheDocument();
    expect(
      screen.getByText("Showing 1–50 of 65 saved notes"),
    ).toBeInTheDocument();

    await user.click(screen.getByRole("button", { name: "More notes" }));
    const countHeading = await screen.findByText(
      "Showing 51–65 of 65 saved notes",
    );
    await waitFor(() => expect(countHeading).toHaveFocus());
    // The same aria-live="polite" wrapper remained mounted across the loading transition
    expect(
      container.querySelector('.notebook-toolbar [aria-live="polite"]'),
    ).toBe(liveRegion);
    expect(signals.length).toBeGreaterThanOrEqual(2);
    expect(signals[0].aborted).toBe(true);

    // Changing search query while pagination is pending resets pendingPaginationFocusRef so focus stays in search
    fireEvent.click(screen.getByRole("button", { name: "Previous notes" }));
    const searchInput = screen.getByRole("searchbox", {
      name: "Search saved note text",
    });
    searchInput.focus();
    fireEvent.change(searchInput, { target: { value: "vehicle" } });
    expect(
      await screen.findByText("Showing 1–50 of 65 matching notes"),
    ).toBeInTheDocument();
    expect(searchInput).toHaveFocus();
  });

  it("keeps Try again mounted with aria-disabled and Retrying…, suppresses duplicate clicks, and manages focus safely across repeat failures and recovery", async () => {
    const user = userEvent.setup();
    let rejectSecond!: (reason: Error) => void;
    let resolveThird!: (value: NotebookPage) => void;
    let resolveFourth!: (value: NotebookPage) => void;
    const requestSpy = vi
      .spyOn(api, "notebook")
      .mockRejectedValueOnce(new Error("Notes service unavailable"))
      .mockImplementationOnce(
        () =>
          new Promise<NotebookPage>((_resolve, reject) => {
            rejectSecond = reject;
          }),
      )
      .mockImplementationOnce(
        () =>
          new Promise<NotebookPage>((resolve) => {
            resolveThird = resolve;
          }),
      )
      .mockRejectedValueOnce(new Error("Search timeout"))
      .mockImplementationOnce(
        () =>
          new Promise<NotebookPage>((resolve) => {
            resolveFourth = resolve;
          }),
      );

    render(
      <NotebookView hasSession courses={[course]} needsVersionReview={false} />,
    );

    const alert = await screen.findByRole("alert");
    expect(alert).toHaveTextContent("Notes service unavailable");
    const retryButton = screen.getByRole("button", { name: "Try again" });
    expect(alert.contains(retryButton)).toBe(false);
    retryButton.focus();
    expect(retryButton).toHaveFocus();

    // Clicking Try again triggers immediate retry, keeps button mounted with aria-disabled="true" & Retrying…, and suppresses duplicate clicks
    await user.click(retryButton);
    expect(requestSpy).toHaveBeenCalledTimes(2);
    expect(retryButton).toBeInTheDocument();
    expect(retryButton).toHaveAttribute("aria-disabled", "true");
    expect(retryButton).toHaveTextContent("Retrying…");
    expect(retryButton).toHaveFocus();

    await user.click(retryButton);
    expect(requestSpy).toHaveBeenCalledTimes(2);

    // Repeat failure keeps focus on the mounted Retry button and updates the alert
    await act(async () => {
      rejectSecond(new Error("Still offline"));
    });
    expect(screen.getByRole("alert")).toHaveTextContent("Still offline");
    expect(retryButton).toHaveAttribute("aria-disabled", "false");
    expect(retryButton).toHaveTextContent("Try again");
    expect(retryButton).toHaveFocus();

    // Successful retry restores focus to the results count heading
    await user.click(retryButton);
    expect(requestSpy).toHaveBeenCalledTimes(3);
    expect(retryButton).toHaveAttribute("aria-disabled", "true");
    await act(async () => {
      resolveThird(page);
    });
    const resultsCount = await screen.findByText("1 saved note");
    await waitFor(() => expect(resultsCount).toHaveFocus());
    expect(screen.queryByRole("alert")).toBeNull();

    // If user moves focus elsewhere during a pending retry, focus is NOT stolen on resolution
    const searchInput = screen.getByRole("searchbox", {
      name: "Search saved note text",
    });
    await user.type(searchInput, "vehicle");
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Search timeout",
    );
    const secondRetryButton = screen.getByRole("button", { name: "Try again" });
    await user.click(secondRetryButton);
    expect(requestSpy).toHaveBeenCalledTimes(5);
    searchInput.focus();
    expect(searchInput).toHaveFocus();

    await act(async () => {
      resolveFourth(page);
    });
    expect(await screen.findByText("1 matching note")).toBeInTheDocument();
    expect(searchInput).toHaveFocus();
  });
});
