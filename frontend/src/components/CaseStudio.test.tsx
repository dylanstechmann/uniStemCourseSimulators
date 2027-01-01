import {
  act,
  fireEvent,
  render,
  screen,
  waitFor,
} from "@testing-library/react";
import userEvent from "@testing-library/user-event";
import { afterEach, describe, expect, it, vi } from "vitest";
import { api, ApiError } from "../api";
import type { CaseDraft, CaseStudy, Course } from "../types";
import { CaseStudio } from "./CaseStudio";

afterEach(() => {
  vi.useRealTimers();
  vi.restoreAllMocks();
});

const study: CaseStudy = {
  id: "cell-biology:case",
  prompt: "Design a matched-control experiment.",
  mode: "self-assessment",
  objective_ids: [],
  criteria: [{ id: "control", criterion: "Uses a matched delivery control" }],
  limitations: ["An ungraded checklist."],
  case_sha256: "a".repeat(64),
};
const course = {
  id: "cell-biology",
  version: "0.61.0",
  case_studies: [study],
} as Course;
const draft: CaseDraft = {
  id: "draft-one",
  course_id: course.id,
  case_id: study.id,
  content_version: course.version,
  case_sha256: study.case_sha256,
  case_snapshot: study,
  response: "A saved response",
  checked_criteria: ["control"],
  revision: 1,
  updated_at: "2026-10-11T12:00:00Z",
};

describe("case studio", () => {
  it("shows the authored prompt to public readers without fetching private drafts", () => {
    const load = vi.spyOn(api, "caseDrafts");
    render(<CaseStudio course={course} enrolled={false} enabled={false} />);
    expect(screen.getByText(study.prompt)).toBeInTheDocument();
    expect(
      screen.getByRole("textbox", { name: "Your response" }),
    ).toBeDisabled();
    expect(screen.queryByRole("button", { name: "Save draft" })).toBeNull();
    expect(load).not.toHaveBeenCalled();
  });

  it("loads and saves a version-bound response and self-checks", async () => {
    vi.spyOn(api, "caseDrafts").mockResolvedValue([draft]);
    const save = vi.spyOn(api, "saveCaseDraft").mockResolvedValue({
      ...draft,
      revision: 2,
      response: "A saved response with new evidence",
      checked_criteria: [],
    });
    const user = userEvent.setup();
    render(<CaseStudio course={course} enrolled enabled />);
    const response = await screen.findByRole("textbox", {
      name: "Your response",
    });
    expect(response).toHaveValue(draft.response);
    expect(screen.getByRole("checkbox")).toBeChecked();
    expect(screen.getByRole("button", { name: "Save draft" })).toBeDisabled();
    await user.type(response, " with new evidence");
    await user.click(screen.getByRole("checkbox"));
    await user.click(screen.getByRole("button", { name: "Save draft" }));
    await screen.findByText(
      "Draft saved. Checklist marks record your own self-check.",
    );
    expect(save).toHaveBeenCalledWith(course.id, study.id, {
      content_version: course.version,
      case_sha256: study.case_sha256,
      response: "A saved response with new evidence",
      checked_criteria: [],
      expected_revision: 1,
    });
    expect(screen.getByText(/revision 2/)).toBeInTheDocument();
    expect(screen.getByRole("button", { name: "Save draft" })).toBeDisabled();
  });

  it("retains unsaved text on conflict and waits for an explicit replacement", async () => {
    vi.spyOn(api, "caseDrafts")
      .mockResolvedValueOnce([draft])
      .mockResolvedValueOnce([
        { ...draft, response: "Other tab saved this", revision: 2 },
      ]);
    vi.spyOn(api, "saveCaseDraft").mockRejectedValue(
      new ApiError("The saved draft changed", 409),
    );
    const user = userEvent.setup();
    render(<CaseStudio course={course} enrolled enabled />);
    const response = await screen.findByRole("textbox", {
      name: "Your response",
    });
    await user.clear(response);
    await user.type(response, "My unsaved text");
    await user.click(screen.getByRole("button", { name: "Save draft" }));
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Your editor text is retained",
    );
    expect(response).toHaveValue("My unsaved text");
    expect(screen.getByRole("button", { name: "Save draft" })).toBeDisabled();
    await user.click(
      screen.getByRole("button", { name: "Replace editor with saved draft" }),
    );
    await waitFor(() =>
      expect(screen.getByRole("textbox")).toHaveValue("Other tab saved this"),
    );
  });

  it("keeps earlier prompts and text readable without treating markup as HTML", async () => {
    vi.spyOn(api, "caseDrafts").mockResolvedValue([
      {
        ...draft,
        case_sha256: "b".repeat(64),
        response: "<img src=x onerror=alert(1)>",
        case_snapshot: { ...study, prompt: "Earlier authored prompt" },
      },
    ]);
    render(<CaseStudio course={course} enrolled enabled />);
    expect(
      await screen.findByRole("region", { name: "Earlier case drafts" }),
    ).toBeInTheDocument();
    expect(screen.getByText("Earlier authored prompt")).toBeInTheDocument();
    expect(
      screen.getByText("<img src=x onerror=alert(1)>"),
    ).toBeInTheDocument();
    expect(screen.queryByRole("img")).toBeNull();
    expect(screen.getByRole("textbox")).toHaveValue("");
  });

  it("disables archived responses and current responses awaiting enrollment upgrade", async () => {
    vi.spyOn(api, "caseDrafts").mockResolvedValue([draft]);
    const { rerender } = render(
      <CaseStudio course={course} enrolled enabled={false} archived />,
    );
    expect(await screen.findByRole("textbox")).toHaveValue(draft.response);
    expect(screen.getByRole("textbox")).toBeDisabled();
    expect(
      screen.getByText(/archived case and its saved response are read-only/),
    ).toBeInTheDocument();
    rerender(<CaseStudio course={course} enrolled enabled={false} />);
    expect(screen.getByText(/Update your enrollment/)).toBeInTheDocument();
    expect(screen.getByRole("checkbox")).toBeDisabled();
  });

  it("does not enable editing after a draft-load failure and can retry", async () => {
    vi.spyOn(api, "caseDrafts")
      .mockRejectedValueOnce(new Error("Network unavailable"))
      .mockResolvedValueOnce([]);
    const user = userEvent.setup();
    render(<CaseStudio course={course} enrolled enabled />);
    expect(await screen.findByRole("alert")).toHaveTextContent(
      "Saving is disabled",
    );
    expect(screen.queryByRole("button", { name: "Save draft" })).toBeNull();
    await user.click(
      screen.getByRole("button", { name: "Retry loading drafts" }),
    );
    expect(await screen.findByRole("textbox")).toBeEnabled();
  });

  it("copies formatted Markdown to clipboard with accessible feedback, repeat dedupe, timeout reset, and failure handling", async () => {
    const multiStudy: CaseStudy = {
      ...study,
      criteria: [
        { id: "control", criterion: "Uses a matched delivery control" },
        { id: "viability", criterion: "Reports membrane viability" },
      ],
    };
    const multiCourse = {
      ...course,
      case_studies: [multiStudy],
    } as Course;
    vi.spyOn(api, "caseDrafts").mockResolvedValue([draft]);
    const writeText = vi.fn().mockResolvedValue(undefined);
    const originalClipboard = navigator.clipboard;
    Object.defineProperty(navigator, "clipboard", {
      configurable: true,
      value: { writeText },
    });

    try {
      render(<CaseStudio course={multiCourse} enrolled enabled />);
      await screen.findByRole("textbox", { name: "Your response" });

      const copyBtn = screen.getByRole("button", {
        name: "Copy response (Markdown)",
      });
      const copyControl = copyBtn.closest(".copy-control") as HTMLElement;
      expect(copyBtn).toHaveAttribute("type", "button");
      expect(copyBtn).toBeEnabled();

      vi.useFakeTimers();
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(writeText).toHaveBeenCalledTimes(1);
      const copiedMd = writeText.mock.calls[0][0] as string;
      expect(copiedMd).toContain("`cell-biology` (v0.61.0)");
      expect(copiedMd).toContain(multiStudy.prompt);
      expect(copiedMd).toContain(
        "Ungraded self-check draft — not a score or mastery record",
      );
      expect(copiedMd).toContain("A saved response");
      expect(copiedMd).toContain("- [x] Uses a matched delivery control");
      expect(copiedMd).toContain("- [ ] Reports membrane viability");

      expect(copyBtn).toHaveAttribute("data-copied", "");
      expect(copyBtn).toBeEnabled();
      const status = copyControl.querySelector(".copy-status") as HTMLElement;
      expect(status).toHaveAttribute("aria-live", "polite");
      expect(status).toHaveAttribute("aria-atomic", "true");
      expect(status.querySelector('[role="status"], [aria-live]')).toBeNull();
      expect(copyBtn.contains(status)).toBe(false);
      expect(status.textContent).toBe("Copied response");

      // Repeat click before timeout resets timer and appends \u00A0
      act(() => {
        vi.advanceTimersByTime(1000);
      });
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(status.textContent).toBe("Copied response\u00A0");

      act(() => {
        vi.advanceTimersByTime(2000);
      });
      expect(status.textContent).toBe("");
      expect(status).toHaveAttribute("data-state", "idle");
      expect(copyBtn).not.toHaveAttribute("data-copied");

      // Clipboard rejection shows failed state without disabling button
      writeText.mockRejectedValueOnce(new Error("Permission denied"));
      await act(async () => {
        fireEvent.click(copyBtn);
      });
      expect(copyBtn).toHaveAttribute("data-failed", "");
      expect(copyBtn).toBeEnabled();
      expect(status.textContent).toBe("Copy failed");
    } finally {
      Object.defineProperty(navigator, "clipboard", {
        configurable: true,
        value: originalClipboard,
      });
    }
  });

  it("downloads draft Markdown cleanly with placeholder text for empty responses and defers Blob URL revocation", async () => {
    const createObjectURL = vi.fn().mockReturnValue("blob:mock-case-draft");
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
      // Public reader (not enrolled): Save draft stays absent, export works with placeholder response
      render(<CaseStudio course={course} enrolled={false} enabled={false} />);
      expect(screen.queryByRole("button", { name: "Save draft" })).toBeNull();

      const downloadBtn = screen.getByRole("button", {
        name: "Download draft (.md)",
      });
      const downloadControl = downloadBtn.closest(
        ".copy-control",
      ) as HTMLElement;
      expect(downloadBtn).toHaveAttribute("type", "button");

      vi.useFakeTimers();
      act(() => {
        fireEvent.click(downloadBtn);
      });

      expect(createObjectURL).toHaveBeenCalledTimes(1);
      expect(anchorClick).toHaveBeenCalledTimes(1);
      expect(revokeObjectURL).not.toHaveBeenCalled();
      expect(capturedDownload).toBe("cell-biology-case-draft.md");

      const status = downloadControl.querySelector(
        ".copy-status",
      ) as HTMLElement;
      expect(status).toHaveAttribute("aria-live", "polite");
      expect(status).toHaveAttribute("aria-atomic", "true");
      expect(status.querySelector('[role="status"], [aria-live]')).toBeNull();
      expect(status.textContent).toBe("Downloaded draft as Markdown.");

      act(() => {
        vi.advanceTimersByTime(10_000);
      });
      expect(revokeObjectURL).toHaveBeenCalledWith("blob:mock-case-draft");
      vi.useRealTimers();

      const blob = createObjectURL.mock.calls[0][0] as Blob;
      expect(blob).toBeInstanceOf(Blob);
      expect(blob.type).toContain("text/markdown");
      const md = await new Promise<string>((resolve, reject) => {
        const reader = new FileReader();
        reader.onload = () => resolve(String(reader.result));
        reader.onerror = () => reject(reader.error);
        reader.readAsText(blob);
      });
      expect(md).toContain("_No response written yet._");
      expect(md).toContain("- [ ] Uses a matched delivery control");
      expect(md).toContain(
        "Ungraded self-check draft — not a score or mastery record",
      );
    } finally {
      vi.useRealTimers();
      URL.createObjectURL = originalCreateObjectURL;
      URL.revokeObjectURL = originalRevokeObjectURL;
    }
  });

  it("reports failed download status when URL.createObjectURL throws during draft Markdown download", () => {
    const warnSpy = vi.spyOn(console, "warn").mockImplementation(() => {});
    const originalCreateObjectURL = URL.createObjectURL;
    URL.createObjectURL = vi.fn(() => {
      throw new Error("Blob URL creation blocked");
    });

    try {
      render(<CaseStudio course={course} enrolled={false} enabled={false} />);
      const downloadBtn = screen.getByRole("button", {
        name: "Download draft (.md)",
      });
      const downloadControl = downloadBtn.closest(
        ".copy-control",
      ) as HTMLElement;

      fireEvent.click(downloadBtn);

      const status = downloadControl.querySelector(
        ".copy-status",
      ) as HTMLElement;
      expect(status).toHaveAttribute("data-state", "failed");
      expect(status.textContent).toBe("Download failed");
      expect(warnSpy).toHaveBeenCalledWith(
        "Case draft Markdown download failed (cell-biology-case-draft.md)",
        "Error",
      );
    } finally {
      URL.createObjectURL = originalCreateObjectURL;
    }
  });

  it("sanitizes non-prefixed case IDs containing colons and slashes into portable filenames", () => {
    const createObjectURL = vi.fn().mockReturnValue("blob:mock-sanitized");
    const revokeObjectURL = vi.fn();
    const originalCreateObjectURL = URL.createObjectURL;
    const originalRevokeObjectURL = URL.revokeObjectURL;
    URL.createObjectURL = createObjectURL;
    URL.revokeObjectURL = revokeObjectURL;
    vi.spyOn(HTMLAnchorElement.prototype, "click").mockImplementation(() => {});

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

    const specialStudy: CaseStudy = {
      ...study,
      id: "week-2:controls/v1?",
    };
    const specialCourse = {
      ...course,
      case_studies: [specialStudy],
    } as Course;

    try {
      render(
        <CaseStudio course={specialCourse} enrolled={false} enabled={false} />,
      );
      fireEvent.click(
        screen.getByRole("button", { name: "Download draft (.md)" }),
      );
      expect(capturedDownload).toBe("cell-biology-week-2-controls-v1-draft.md");
    } finally {
      URL.createObjectURL = originalCreateObjectURL;
      URL.revokeObjectURL = originalRevokeObjectURL;
    }
  });
});
